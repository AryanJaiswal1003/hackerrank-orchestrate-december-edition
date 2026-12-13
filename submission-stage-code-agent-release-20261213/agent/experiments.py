"""Completed comparisons from ab_tests rows. Prose fields stay whole; they are not split."""

from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from fractions import Fraction
import re

from computation.metrics import cost_per_outcome, percent_rate, round_half_even
from computation.status import CONFIRMED, status_from_measure
from data_access.archive import CampaignArchive
from schemas.models import MarketingRequest


def completed_comparisons(archive: CampaignArchive, request: MarketingRequest) -> list[dict]:
    scopes = archive.scopes_for_case(request.case_id)
    deliveries = archive.deliveries_for_scopes(scope.scope_id for scope in scopes)
    by_id = {row.delivery_id: row for row in deliveries}
    assignments = archive.experiments_as_of(by_id, as_of=request.as_of)
    if not assignments:
        return []
    outcomes = {
        row.delivery_id: row
        for row in archive.latest_outcomes(by_id, event=request.success_event, as_of=request.as_of)
    }
    secondary = {
        row.delivery_id: row
        for row in archive.latest_secondary(by_id, metric=request.secondary_metric, as_of=request.as_of)
    }
    grouped: dict[str, dict] = {}
    arms: dict[tuple[str, str], list] = defaultdict(list)
    for row in assignments:
        grouped.setdefault(row.comparison_id, row)
        arms[(row.comparison_id, row.arm_id)].append(row.delivery_id)
    results = []
    for comparison_id, sample in grouped.items():
        arm_ids = sorted({arm for comp, arm in arms if comp == comparison_id})
        findings = []
        for arm_id in arm_ids:
            findings.append(_arm_result(arm_id, arms[(comparison_id, arm_id)], by_id, outcomes, secondary))
        results.append(
            {
                "status": "analyzed",
                "comparison_type": "completed_experiment",
                "comparison_id": comparison_id,
                "arms": arm_ids,
                "varied": [sample.changed_element],
                "held_fixed": [sample.held_fixed],
                "finding": " ".join(findings),
            }
        )
    return results


def segment_cta_rates(archive: CampaignArchive, request: MarketingRequest) -> list[dict]:
    scopes = archive.scopes_for_case(request.case_id)
    deliveries = archive.deliveries_for_scopes(scope.scope_id for scope in scopes)
    segments = archive.video_segments_as_of((row.delivery_id for row in deliveries), as_of=request.as_of)
    calculations = []
    for segment in segments:
        if not segment.playbacks_at_start:
            continue
        clicks = segment.cta_clicks or 0
        rate = clicks / segment.playbacks_at_start * 100
        calculations.append(
            {
                "calculation_id": segment.segment_report_id,
                "operation": "cta_clicks_per_100_playbacks",
                "inputs": {
                    "cta_clicks": clicks,
                    "playbacks_at_start": segment.playbacks_at_start,
                    "segment_start_ms": segment.segment_start_ms,
                    "segment_end_ms": segment.segment_end_ms,
                },
                "rounding": "half_even",
                "result": float(round_half_even(Fraction(clicks, segment.playbacks_at_start) * 100, 2)),
                "source_ids": [segment.segment_report_id, segment.delivery_id],
                "status": "confirmed",
                "unit": "per_100_playbacks",
            }
        )
    return calculations


def proposed_comparisons(
    request: MarketingRequest | dict,
    obligations: list[dict],
    *,
    available_for_test_usd: Decimal | None = None,
) -> list[dict]:
    """Build a typed proposal from the request, without inventing evidence."""

    request_data = request.model_dump(mode="json") if isinstance(request, MarketingRequest) else dict(request)
    question = str(request_data.get("question") or "")
    objective = str(request_data.get("objective") or "")
    protected = str(request_data.get("secondary_metric") or "")
    limit = request_data.get("secondary_limit_pct")
    source = next((item for item in obligations if item.get("obligation_type") == "propose_experiment"), None)
    if source is None:
        return []
    description = str(source.get("description") or source.get("source_text") or "requested creative change").strip()
    lower = description.lower()
    if any(term in lower for term in ("opening", "hook", "first frame", "intro")):
        changed = "opening scene"
    elif re.search(r"verification[- ]message|message wording|copy wording|\bwording\b|\bsentence\b|\binstruction\b|\bheadline\b|\bcta\b", lower):
        changed = "verification-message wording"
    else:
        changed = description
    arms = ["current version", "requested change"]
    if "creative" in lower or "ad" in lower or "video" in lower:
        arms = ["current creative", "edited creative"]
    held_fixed = [
        "same campaign audience",
        f"same qualifying event ({request_data.get('success_event')})",
        f"same protected metric and limit ({protected} {request_data.get('secondary_operator')} {limit}%)",
    ]
    row: dict = {
        "status": "proposed",
        "comparison_type": "proposed_experiment",
        "comparison_id": None,
        "arms": arms,
        "varied": [changed],
        "held_fixed": held_fixed,
        "changed_factors": [changed],
        "held_fixed_factors": held_fixed,
        "primary_metric": objective,
        "protected_metric": protected,
        "protected_operator": request_data.get("secondary_operator"),
        "protected_threshold": limit,
        "decision_rule": _decision_rule(objective, protected, request_data.get("secondary_operator"), limit),
    }
    if available_for_test_usd is not None:
        row["available_for_test_usd"] = float(available_for_test_usd)
    cost = _explicit_test_cost(question)
    if cost is not None:
        row["estimated_cost_usd"] = float(cost)
        if available_for_test_usd is not None:
            row["fits_budget"] = cost <= available_for_test_usd
    if re.search(r"\bdeadline|by the end|result by\b", question, re.I):
        row["fits_deadline"] = None
        row["timing_status"] = "unresolved: delivery and reporting duration were not supplied"
    return [row]


def _decision_rule(objective: str, protected: str, operator: str | None, limit: object) -> str:
    if objective == "cost_per_outcome":
        primary = "lower cost_per_outcome than the current version"
    elif objective == "max_confirmed_outcomes":
        primary = "more confirmed qualifying outcomes at comparable spend than the current version"
    elif objective == "net_value":
        primary = "higher confirmed net value than the current version"
    else:
        primary = f"better {objective} than the current version"
    return f"Switch to the requested change if it achieves {primary} and {protected} {operator} {limit}% after both arms settle."


def _explicit_test_cost(question: str) -> Decimal | None:
    matches = [Decimal(value.replace(",", "")) for value in re.findall(r"\$\s*([0-9]+(?:\.[0-9]+)?)", question)]
    if not matches:
        return None
    if re.search(r"\bper arm|each arm|each version\b", question, re.I) and len(matches) == 1:
        return matches[0] * 2
    fee = sum(matches[2:], Decimal("0")) if len(matches) > 2 else Decimal("0")
    return matches[0] + (matches[1] if len(matches) > 1 else matches[0]) + fee


def _arm_result(arm_id, delivery_ids, deliveries, outcomes, secondary) -> str:
    spend = Decimal("0")
    count = 0
    numerator = 0
    denominator = 0
    confirmed = 0
    for delivery_id in delivery_ids:
        outcome = outcomes.get(delivery_id)
        if outcome is None:
            continue
        if status_from_measure(visible=True, measure=outcome.count, settles_on=outcome.settles_on) != CONFIRMED:
            continue
        spend += deliveries[delivery_id].spend_usd
        count += outcome.count or 0
        confirmed += 1
        row = secondary.get(delivery_id)
        if row is not None and status_from_measure(visible=True, measure=row.numerator, settles_on=row.settles_on) == CONFIRMED:
            numerator += row.numerator or 0
            denominator += row.denominator or 0
    if not confirmed:
        return f"{arm_id} has no confirmed qualifying outcomes by the cutoff."
    ratio = cost_per_outcome(Fraction(spend), count)
    cost = "undefined" if ratio is None else str(round_half_even(ratio, 2))
    rate = percent_rate(numerator, denominator)
    rate_text = "unavailable" if rate is None else str(round_half_even(rate, 2))
    return f"{arm_id}: spend {spend}, qualifying outcomes {count}, cost per outcome {cost}, secondary rate {rate_text}."


def placement_comparison(metrics: list[dict]) -> dict | None:
    """Compare two placements using already calculated metrics. This is not a causal experiment."""
    usable = [row for row in metrics if isinstance(row, dict) and isinstance(row.get("primary"), dict) and isinstance(row.get("secondary"), dict)]
    if len(usable) < 2:
        return None
    left, right = usable[0], usable[1]
    finding = (
        f"{left['ad_variant_id']} primary {left['primary'].get('value')} status {left['primary'].get('status')}, "
        f"secondary {left['secondary'].get('value')} meets_limit {left['secondary'].get('meets_limit')}. "
        f"{right['ad_variant_id']} primary {right['primary'].get('value')} status {right['primary'].get('status')}, "
        f"secondary {right['secondary'].get('value')} meets_limit {right['secondary'].get('meets_limit')}."
    )
    return {
        "status": "analyzed",
        "comparison_type": "historical_placement",
        "comparison_id": None,
        "arms": [
            f"{left['ad_variant_id']} {left['scope']['scope_id']}",
            f"{right['ad_variant_id']} {right['scope']['scope_id']}",
        ],
        "varied": ["advertisement and scope"],
        "held_fixed": ["decision cutoff", "qualifying event", "secondary metric definition"],
        "finding": finding,
    }
