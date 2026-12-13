"""Independent checks. These re-read the archive and do not trust plan metrics."""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from fractions import Fraction

from computation.metrics import percent_rate, threshold_holds
from computation.status import CONFIRMED, status_from_measure
from data_access.archive import CampaignArchive
from optimization.continuous import to_cents
from planning.baseline import build_plan
from schemas.models import MarketingRequest, Plan


@dataclass
class Verification:
    passed: bool
    failures: list[str] = field(default_factory=list)


def verify_plan(archive: CampaignArchive, request: MarketingRequest, plan: Plan) -> Verification:
    failures: list[str] = []
    if plan.case_id != request.case_id:
        failures.append("case_id_mismatch")
    scopes = {scope.scope_id: scope for scope in archive.scopes_for_case(request.case_id)}
    spent = Decimal("0")
    by_scope: dict[str, Decimal] = {}
    by_ad_scope: dict[tuple[str, str], Decimal] = {}
    funded_keys = set()
    for allocation in plan.allocations:
        if allocation.allocation_usd <= 0:
            failures.append(f"non_positive_allocation:{allocation.ad_variant_id}:{allocation.scope_id}")
        scope = scopes.get(allocation.scope_id)
        if scope is None or scope.case_id != request.case_id:
            failures.append(f"scope_not_in_case:{allocation.scope_id}")
        elif scope.eligible != 1:
            failures.append(f"ineligible_scope:{allocation.scope_id}")
        spent += allocation.allocation_usd
        by_scope[allocation.scope_id] = by_scope.get(allocation.scope_id, Decimal("0")) + allocation.allocation_usd
        key = (allocation.ad_variant_id, allocation.scope_id)
        by_ad_scope[key] = by_ad_scope.get(key, Decimal("0")) + allocation.allocation_usd
        funded_keys.add(key)
    if to_cents(spent + plan.unallocated_budget_usd) != to_cents(request.budget_usd):
        failures.append("budget_does_not_reconcile")
    if plan.unallocated_budget_usd < 0:
        failures.append("negative_unallocated")
    expected_metrics = build_plan(archive, request).decision_metrics
    expected_by_key = {(row.ad_variant_id, row.scope_id): row for row in expected_metrics}
    actual_by_key = {(row.ad_variant_id, row.scope_id): row for row in plan.decision_metrics}
    if set(actual_by_key) != set(expected_by_key):
        failures.append("decision_metric_coverage_mismatch")
    for key, expected in expected_by_key.items():
        actual = actual_by_key.get(key)
        if actual is None:
            continue
        if _metric_fingerprint(actual) != _metric_fingerprint(expected):
            failures.append(f"decision_metric_mismatch:{key[0]}:{key[1]}")
    for scope_id, amount in by_scope.items():
        cap = scopes[scope_id].max_spend_usd if scope_id in scopes else None
        if cap is not None and amount > cap:
            failures.append(f"scope_cap_exceeded:{scope_id}")
    limits = {
        (row.ad_id, row.scope_id): row
        for row in archive.latest_limits(scopes, as_of=request.as_of)
    }
    for (ad_id, scope_id), amount in by_ad_scope.items():
        limit = limits.get((ad_id, scope_id))
        if limit is not None and limit.max_spend_usd is not None and amount > limit.max_spend_usd:
            failures.append(f"ad_cap_exceeded:{ad_id}:{scope_id}")
    funded_deliveries = archive.deliveries_for_scopes(scopes)
    for ad_id, scope_id in funded_keys:
        rows = [row for row in funded_deliveries if row.ad_id == ad_id and row.scope_id == scope_id]
        if not rows:
            failures.append(f"funded_without_delivery:{ad_id}:{scope_id}")
            continue
        ids = [row.delivery_id for row in rows]
        outcome_rows = archive.latest_outcomes(ids, event=request.success_event, as_of=request.as_of)
        secondary_rows = archive.latest_secondary(ids, metric=request.secondary_metric, as_of=request.as_of)
        confirmed_outcomes = [
            row for row in outcome_rows
            if status_from_measure(visible=True, measure=row.count, settles_on=row.settles_on) == CONFIRMED
        ]
        if not confirmed_outcomes or sum(row.count or 0 for row in confirmed_outcomes) <= 0:
            failures.append(f"funded_without_confirmed_outcomes:{ad_id}:{scope_id}")
            continue
        confirmed_ids = {row.delivery_id for row in confirmed_outcomes}
        secondary_for_outcomes = [row for row in secondary_rows if row.delivery_id in confirmed_ids]
        if len(secondary_for_outcomes) != len(confirmed_ids):
            failures.append(f"funded_without_confirmed_secondary:{ad_id}:{scope_id}")
            continue
        if any(
            status_from_measure(visible=True, measure=row.numerator, settles_on=row.settles_on) != CONFIRMED
            for row in secondary_for_outcomes
        ):
            failures.append(f"funded_without_confirmed_secondary:{ad_id}:{scope_id}")
            continue
        rate = percent_rate(
            sum(row.numerator or 0 for row in secondary_for_outcomes),
            sum(row.denominator or 0 for row in secondary_for_outcomes),
        )
        holds = threshold_holds(rate, request.secondary_operator, Fraction(request.secondary_limit_pct))
        if holds is not True:
            failures.append(f"secondary_not_met:{ad_id}:{scope_id}")
    return Verification(passed=not failures, failures=failures)


def _metric_fingerprint(metric) -> tuple:
    return (
        metric.primary.name,
        metric.primary.value,
        metric.primary.unit,
        metric.primary.status,
        metric.secondary.name,
        metric.secondary.value,
        metric.secondary.unit,
        metric.secondary.status,
        metric.secondary.operator,
        metric.secondary.limit,
        metric.secondary.meets_limit,
        metric.qualifying_outcomes,
        metric.spend_usd,
    )
