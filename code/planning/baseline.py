"""CSV-structured plan builder.

This uses the request columns, scope eligibility, published snapshots, and
spend caps. It does not read the question prose. Constraints that exist only
in that prose are reported as unresolved and are not guessed.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from decimal import Decimal
from fractions import Fraction
from typing import Mapping, Optional

from computation.metrics import (
    cost_per_outcome,
    json_number,
    net_per_dollar,
    outcomes_per_dollar,
    percent_rate,
    round_half_even,
    threshold_holds,
)
from computation.status import CONFIRMED, PENDING, UNAVAILABLE, status_from_measure
from data_access.archive import CampaignArchive, DeliveryRecord, ScopeRecord
from optimization.continuous import ContinuousCandidate, allocate_continuous
from planning.eligibility import cta_compatible, placement_is_eligible, required_ctas_from_text
from schemas.models import (
    Allocation,
    DecisionMetric,
    EvidenceRef,
    MarketingRequest,
    MetricValue,
    Plan,
    SecondaryMetricValue,
)

CENT = Decimal("0.01")
KNOWN_OBJECTIVES = {"cost_per_outcome", "net_value", "max_confirmed_outcomes"}


@dataclass
class Placement:
    ad_id: str
    scope_id: str
    eligible: Optional[int]
    scope_cap_usd: Optional[Decimal]
    spend_usd: Decimal
    outcome_count: Optional[int]
    primary_status: str
    numerator: Optional[int]
    denominator: Optional[int]
    secondary_status: str
    ad_cap_usd: Optional[Decimal]
    evidence_ids: list[str] = field(default_factory=list)
    measurement_definitions: list[str] = field(default_factory=list)


def _money_fraction(value: Decimal) -> Fraction:
    return Fraction(value)


def _display_money(value: Fraction) -> float:
    return json_number(round_half_even(value, 2))


def _display_percent(value: Fraction) -> float:
    return json_number(round_half_even(value, 2))


def _json_limit(value: Decimal) -> float | int:
    if value == value.to_integral_value():
        return int(value)
    return float(value)


def _json_usd(value: Decimal) -> float | int:
    quantized = value.quantize(CENT)
    if quantized == quantized.to_integral_value():
        return int(quantized)
    return float(quantized)


def build_placements(archive: CampaignArchive, request: MarketingRequest) -> list[Placement]:
    scopes = archive.scopes_for_case(request.case_id)
    scope_by_id = {scope.scope_id: scope for scope in scopes}
    deliveries = archive.deliveries_for_scopes(scope_by_id)
    grouped: dict[tuple[str, str], list[DeliveryRecord]] = {}
    for delivery in deliveries:
        grouped.setdefault((delivery.ad_id, delivery.scope_id), []).append(delivery)
    delivery_ids = [delivery.delivery_id for delivery in deliveries]
    ads = {row.ad_id: row for row in archive.ads_by_id({delivery.ad_id for delivery in deliveries})}
    outcomes = {
        row.delivery_id: row
        for row in archive.latest_outcomes(
            delivery_ids, event=request.success_event, as_of=request.as_of
        )
    }
    secondary = {
        row.delivery_id: row
        for row in archive.latest_secondary(
            delivery_ids, metric=request.secondary_metric, as_of=request.as_of
        )
    }
    limits = {
        (row.ad_id, row.scope_id): row
        for row in archive.latest_limits(scope_by_id, as_of=request.as_of)
    }
    placements: list[Placement] = []
    for (ad_id, scope_id), rows in sorted(grouped.items()):
        scope = scope_by_id[scope_id]
        ad = ads.get(ad_id)
        required_cta = getattr(scope, "required_cta", None)
        if required_cta is None:
            match = re.search(r"(?:required[_ -]?cta|cta)\s*[:=]\s*([^;|]+)", scope.channel or "", re.I)
            required_cta = match.group(1).strip() if match else None
        limit = limits.get((ad_id, scope_id))
        reason_ctas = required_ctas_from_text(
            limit.reason if limit is not None else None,
            known_ctas=(ad.cta,) if ad is not None and ad.cta else (),
        )
        effective_eligibility = 1 if placement_is_eligible(
            scope.eligible,
            ad.cta if ad else None,
            required_cta,
        ) and all(cta_compatible(ad.cta if ad else None, item) for item in reason_ctas) else 0
        effective_scope = scope
        if effective_eligibility != scope.eligible:
            effective_scope = ScopeRecord(
                **{**scope.__dict__, "eligible": effective_eligibility}
            )
        placements.append(
            _placement(
                ad_id=ad_id,
                scope=effective_scope,
                deliveries=rows,
                outcomes=outcomes,
                secondary=secondary,
                limit=limit,
                as_of=request.as_of,
            )
        )
    return placements


def _placement(*, ad_id, scope: ScopeRecord, deliveries, outcomes, secondary, limit, as_of: str) -> Placement:
    confirmed_spend = Decimal("0")
    confirmed_outcomes = 0
    confirmed_outcome_rows = 0
    pending_outcomes = 0
    evidence: list[str] = []
    definitions: list[str] = []
    numerator = 0
    denominator = 0
    confirmed_secondary = 0
    pending_secondary = 0
    missing_secondary = 0
    for delivery in deliveries:
        evidence.append(delivery.delivery_id)
        outcome = outcomes.get(delivery.delivery_id)
        if outcome is None:
            continue
        evidence.append(outcome.report_id)
        if outcome.measurement_definition:
            definitions.append(outcome.measurement_definition)
        outcome_status = status_from_measure(
            visible=True, measure=outcome.count, settles_on=outcome.settles_on, as_of=as_of
        )
        if outcome_status == CONFIRMED:
            confirmed_spend += delivery.spend_usd
            confirmed_outcomes += outcome.count or 0
            confirmed_outcome_rows += 1
        elif outcome_status == PENDING:
            pending_outcomes += 1
        secondary_row = secondary.get(delivery.delivery_id)
        if secondary_row is None:
            missing_secondary += 1
            continue
        evidence.append(secondary_row.report_id)
        secondary_status = status_from_measure(
            visible=True,
            measure=secondary_row.numerator,
            settles_on=secondary_row.settles_on,
            as_of=as_of,
        )
        if secondary_status == CONFIRMED and outcome_status == CONFIRMED:
            numerator += secondary_row.numerator or 0
            denominator += secondary_row.denominator or 0
            confirmed_secondary += 1
        elif secondary_status == PENDING:
            pending_secondary += 1
    if confirmed_outcome_rows:
        primary_status = CONFIRMED
        outcome_count: Optional[int] = confirmed_outcomes
        spend = confirmed_spend
    elif pending_outcomes:
        primary_status = PENDING
        outcome_count = None
        spend = Decimal("0")
    else:
        primary_status = UNAVAILABLE
        outcome_count = None
        spend = Decimal("0")
    if primary_status != CONFIRMED:
        secondary_status = PENDING if pending_secondary else UNAVAILABLE
        pooled_numerator = None
        pooled_denominator = None
    elif pending_secondary or missing_secondary or confirmed_secondary != confirmed_outcome_rows:
        secondary_status = PENDING if pending_secondary else UNAVAILABLE
        pooled_numerator = None
        pooled_denominator = None
    else:
        secondary_status = CONFIRMED
        pooled_numerator = numerator
        pooled_denominator = denominator
    ad_cap = None if limit is None else limit.max_spend_usd
    if limit is not None:
        evidence.append(limit.limit_id)
        if (
            limit.remaining_capacity is not None
            and outcome_count
            and spend > 0
        ):
            capacity_cap = (Decimal(limit.remaining_capacity) * spend) / Decimal(outcome_count)
            ad_cap = capacity_cap if ad_cap is None else min(ad_cap, capacity_cap)
    return Placement(
        ad_id=ad_id,
        scope_id=scope.scope_id,
        eligible=scope.eligible,
        scope_cap_usd=scope.max_spend_usd,
        spend_usd=spend,
        outcome_count=outcome_count,
        primary_status=primary_status,
        numerator=pooled_numerator,
        denominator=pooled_denominator,
        secondary_status=secondary_status,
        ad_cap_usd=ad_cap,
        evidence_ids=evidence,
        measurement_definitions=definitions,
    )


def _primary_value(
    request: MarketingRequest,
    placement: Placement,
    signed_unit_contribution: Decimal | None = None,
    require_signed_terms: bool = False,
) -> tuple[Optional[float | int], str, str]:
    if placement.primary_status != CONFIRMED or placement.outcome_count is None:
        unit = "count" if request.objective == "max_confirmed_outcomes" else "USD"
        return None, unit, placement.primary_status
    if request.objective == "max_confirmed_outcomes":
        return placement.outcome_count, "count", CONFIRMED
    if request.objective == "net_value":
        if require_signed_terms and signed_unit_contribution is None:
            return None, "USD", UNAVAILABLE
        unit_contribution = (
            signed_unit_contribution
            if signed_unit_contribution is not None
            else request.outcome_value_usd
        )
        if unit_contribution is None:
            return None, "USD", UNAVAILABLE
        net = (
            Fraction(placement.outcome_count) * Fraction(unit_contribution)
            - _money_fraction(placement.spend_usd)
        )
        return _display_money(net), "USD", CONFIRMED
    ratio = cost_per_outcome(_money_fraction(placement.spend_usd), placement.outcome_count)
    if ratio is None:
        return None, "USD", UNAVAILABLE
    return _display_money(ratio), "USD", CONFIRMED


def _marginal(
    request: MarketingRequest,
    placement: Placement,
    signed_unit_contribution: Decimal | None = None,
    require_signed_terms: bool = False,
) -> Optional[Fraction]:
    if placement.primary_status != CONFIRMED or placement.outcome_count is None:
        return None
    spend = _money_fraction(placement.spend_usd)
    if request.objective in {"cost_per_outcome", "max_confirmed_outcomes"}:
        return outcomes_per_dollar(placement.outcome_count, spend)
    if request.objective == "net_value":
        if require_signed_terms and signed_unit_contribution is None:
            return None
        unit_contribution = (
            signed_unit_contribution
            if signed_unit_contribution is not None
            else request.outcome_value_usd
        )
        if unit_contribution is None:
            return None
        return net_per_dollar(
            placement.outcome_count,
            spend,
            Fraction(unit_contribution),
            Fraction(0),
        )
    return None


def _secondary_view(request: MarketingRequest, placement: Placement) -> SecondaryMetricValue:
    rate = None
    meets = None
    if placement.secondary_status == CONFIRMED:
        rate = percent_rate(placement.numerator, placement.denominator)
        meets = threshold_holds(rate, request.secondary_operator, Fraction(request.secondary_limit_pct))
        if rate is None:
            status = UNAVAILABLE
            shown = None
        else:
            status = CONFIRMED
            shown = _display_percent(rate)
    else:
        status = placement.secondary_status
        shown = None
    return SecondaryMetricValue(
        name=request.secondary_metric,
        value=shown,
        unit="percent",
        status=status,
        operator=request.secondary_operator,
        limit=_json_limit(request.secondary_limit_pct),
        meets_limit=meets,
        numerator=placement.numerator if status == CONFIRMED else None,
        denominator=placement.denominator if status == CONFIRMED else None,
    )


def build_plan(
    archive: CampaignArchive,
    request: MarketingRequest,
    *,
    signed_terms: Mapping[tuple[str, str], Decimal] | None = None,
    require_signed_terms: bool = False,
    portfolio_cap_usd: Decimal | None = None,
) -> Plan:
    parse_diagnostics: list[str] = []
    if request.objective not in KNOWN_OBJECTIVES:
        parse_diagnostics.append(f"unsupported_objective:{request.objective}")
    if request.secondary_operator not in {"<=", ">="}:
        parse_diagnostics.append(f"unsupported_operator:{request.secondary_operator}")
    placements = build_placements(archive, request)
    if request.objective == "net_value" and request.outcome_value_usd is None:
        signed_keys = set((signed_terms or {}).keys())
        missing_signed_value = any(
            placement.eligible == 1
            and placement.primary_status == CONFIRMED
            and placement.outcome_count is not None
            and (placement.ad_id, placement.scope_id) not in signed_keys
            for placement in placements
        )
        if missing_signed_value or not signed_keys:
            parse_diagnostics.append("net_value_missing_unit_value")
    decision_metrics: list[DecisionMetric] = []
    candidates: list[ContinuousCandidate] = []
    scope_caps: dict[str, Optional[Decimal]] = {}
    evidence: list[EvidenceRef] = []
    seen_evidence: set[str] = set()
    for placement in placements:
        if placement.eligible != 1:
            continue
        signed_unit = (signed_terms or {}).get((placement.ad_id, placement.scope_id))
        primary_value, unit, primary_status = _primary_value(
            request, placement, signed_unit, require_signed_terms
        )
        secondary_view = _secondary_view(request, placement)
        confirmed_primary = primary_status == CONFIRMED and placement.outcome_count is not None
        decision_metrics.append(
            DecisionMetric(
                ad_variant_id=placement.ad_id,
                scope_id=placement.scope_id,
                primary=MetricValue(
                    name=request.objective,
                    value=primary_value,
                    unit=unit,
                    status=primary_status,
                ),
                secondary=secondary_view,
                qualifying_outcomes=placement.outcome_count if confirmed_primary else None,
                spend_usd=placement.spend_usd if confirmed_primary else None,
            )
        )
        for source_id in placement.evidence_ids:
            if source_id in seen_evidence:
                continue
            seen_evidence.add(source_id)
            evidence.append(EvidenceRef(source_id=source_id, detail=f"Used for {placement.ad_id} at {placement.scope_id}."))
        fundable = (
            placement.eligible == 1
            and secondary_view.meets_limit is True
            and _marginal(request, placement, signed_unit, require_signed_terms) is not None
            and request.objective in KNOWN_OBJECTIVES
        )
        if not fundable:
            continue
        marginal = _marginal(request, placement, signed_unit, require_signed_terms)
        assert marginal is not None
        upper = request.budget_usd if placement.ad_cap_usd is None else min(request.budget_usd, placement.ad_cap_usd)
        if upper <= 0 or marginal <= 0:
            continue
        scope_caps[placement.scope_id] = placement.scope_cap_usd
        candidates.append(
            ContinuousCandidate(
                key=f"{placement.ad_id}|{placement.scope_id}",
                marginal_per_dollar=marginal,
                scope_key=placement.scope_id,
                upper_usd=upper,
            )
        )
    solved = allocate_continuous(
        candidates,
        request.budget_usd,
        scope_caps,
        portfolio_cap_usd=portfolio_cap_usd,
    )
    allocations = [
        Allocation(
            ad_variant_id=key.split("|", 1)[0],
            scope_id=key.split("|", 1)[1],
            allocation_usd=amount,
        )
        for key, amount in sorted(solved.amounts_usd.items())
    ]
    spent = sum((row.allocation_usd for row in allocations), Decimal("0"))
    unallocated = (request.budget_usd - spent).quantize(CENT)
    rationale = (
        f"Objective {request.objective}. "
        f"Allocated {_json_usd(spent)} USD to {len(allocations)} placements using confirmed "
        f"{request.success_event} counts published by {request.as_of}. "
        f"Unallocated {_json_usd(unallocated)} USD."
    )
    if parse_diagnostics:
        rationale = f"{rationale} Unresolved: {', '.join(parse_diagnostics)}."
    return Plan(
        case_id=request.case_id,
        allocations=allocations,
        unallocated_budget_usd=unallocated,
        decision_metrics=decision_metrics,
        evidence_refs=evidence,
        rationale=rationale,
        diagnostics=parse_diagnostics + solved.diagnostics,
    )


def plan_csv_fields(plan: Plan) -> dict[str, object]:
    allocations = [
        {
            "ad_variant_id": row.ad_variant_id,
            "scope": {"scope_id": row.scope_id},
            "allocation_usd": _json_usd(row.allocation_usd),
        }
        for row in plan.allocations
    ]
    metrics = []
    for row in plan.decision_metrics:
        primary = row.primary.model_dump()
        if primary["unit"] == "count" and isinstance(primary["value"], float) and primary["value"].is_integer():
            primary["value"] = int(primary["value"])
        secondary = row.secondary.model_dump()
        limit = secondary["limit"]
        if isinstance(limit, float) and limit.is_integer():
            secondary["limit"] = int(limit)
        metric = {
            "ad_variant_id": row.ad_variant_id,
            "scope": {"scope_id": row.scope_id},
            "primary": primary,
            "secondary": secondary,
        }
        if row.qualifying_outcomes is not None and row.spend_usd is not None:
            metric["qualifying_outcomes"] = row.qualifying_outcomes
            metric["spend_usd"] = _json_usd(row.spend_usd)
        metrics.append(metric)
    return {
        "case_id": plan.case_id,
        "allocations_json": json.dumps(allocations, separators=(",", ":")),
        "unallocated_budget_usd": _json_usd(plan.unallocated_budget_usd),
        "decision_metrics_json": json.dumps(metrics, separators=(",", ":")),
        "creative_recommendations_json": "[]",
        "comparisons_json": "[]",
        "evidence_refs_json": json.dumps(
            [row.model_dump() for row in plan.evidence_refs], separators=(",", ":")
        ),
        "rationale": plan.rationale,
    }
