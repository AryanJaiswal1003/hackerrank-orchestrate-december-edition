"""Completed comparisons from ab_tests rows. Prose fields stay whole; they are not split."""

from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, timedelta
from decimal import Decimal
from fractions import Fraction
from math import ceil
import re

from computation.metrics import cost_per_outcome, percent_rate, round_half_even
from computation.status import CONFIRMED, status_from_measure
from data_access.archive import CampaignArchive
from evaluation.comparison_taxonomy import PROPOSED_EXPERIMENT, classify_comparison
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
        arm_results = []
        for arm_id in arm_ids:
            arm_results.append(
                _arm_result(
                    request,
                    arm_id,
                    arms[(comparison_id, arm_id)],
                    by_id,
                    outcomes,
                    secondary,
                )
            )
        results.append(
            {
                "status": "analyzed",
                "comparison_type": "completed_experiment",
                "comparison_id": comparison_id,
                "arms": arm_ids,
                "varied": [sample.changed_element],
                "held_fixed": [sample.held_fixed],
                "primary_results": [row["primary"] for row in arm_results],
                "secondary_results": [row["secondary"] for row in arm_results],
                "evidence_refs": sorted({ref for row in arm_results for ref in row["source_ids"]}),
                "finding": " ".join(row["finding"] for row in arm_results),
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
    archive: CampaignArchive | None = None,
) -> list[dict]:
    """Build a typed proposal from the request, without inventing evidence."""

    request_data = request.model_dump(mode="json") if isinstance(request, MarketingRequest) else dict(request)
    obligations = [
        item.model_dump(mode="json") if hasattr(item, "model_dump") else dict(item)
        for item in obligations
    ]
    question = str(request_data.get("question") or "")
    objective = str(request_data.get("objective") or "")
    protected = str(request_data.get("secondary_metric") or "")
    limit = request_data.get("secondary_limit_pct")
    source = _proposal_obligation(request_data, obligations)
    if source is None:
        return []
    description = _experiment_description(question, source)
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
        row["rollout_unallocated_usd"] = float(available_for_test_usd)
        row["affordability_basis"] = "separate future-test comparison against the post-rollout balance; not deducted from rollout allocations"
    quote = _signed_quote_timing(archive, request_data) if archive is not None else None
    if quote:
        row.update(quote)
    if row.get("estimated_cost_usd") is not None and available_for_test_usd is not None:
        row["fits_budget"] = Decimal(str(row["estimated_cost_usd"])) <= available_for_test_usd
    cost = _explicit_test_cost(question)
    if row.get("estimated_cost_usd") is None and cost is not None:
        row["estimated_cost_usd"] = float(cost)
        if available_for_test_usd is not None:
            row["fits_budget"] = cost <= available_for_test_usd
    if re.search(r"\bdeadline|by the end|result by\b", question, re.I) and row.get("fits_deadline") is None:
        row["fits_deadline"] = None
        row["timing_status"] = row.get("timing_status") or "unresolved: delivery and reporting duration were not supplied"
    return [row]


def _proposal_obligation(request: dict, obligations: list[dict]) -> dict | None:
    for item in obligations:
        if item.get("obligation_type") == "propose_experiment":
            return item
    question = str(request.get("question") or "")
    for item in obligations:
        if item.get("obligation_type") != "analyze_comparison":
            continue
        if PROPOSED_EXPERIMENT in classify_comparison(question, [], item):
            return item
    return None


def _experiment_description(question: str, source: dict) -> str:
    sentences = [part.strip() for part in re.split(r"(?<=[.!?])\s+", question) if part.strip()]
    candidates = [part for part in sentences if re.search(r"\b(test|experiment|a/b|ab test|arms?)\b", part, re.I)]
    description = candidates[0] if candidates else str(source.get("description") or source.get("source_text") or "requested creative change").strip()
    match = re.search(r"\btest\s+that\s+(.+?)(?:\s+before\s+|\.|$)", description, re.I)
    if match:
        return match.group(1).strip()
    return description


def _signed_quote_timing(archive: CampaignArchive, request: dict) -> dict | None:
    """Extract only explicitly stated quote arithmetic and timing from a source limit record."""

    case_id = str(request.get("case_id") or "")
    as_of = str(request.get("as_of") or "")
    if not case_id or not as_of:
        return None
    scopes = archive.scopes_for_case(case_id)
    question = str(request.get("question") or "")
    mentioned = [scope for scope in scopes if scope.region and re.search(re.escape(scope.region), question, re.I)]
    scope_ids = [scope.scope_id for scope in (mentioned or scopes)]
    limits = archive.latest_limits(scope_ids, as_of=as_of)
    if not limits:
        return None
    # Prefer the quote whose scope is explicitly named in the question.
    limit = next((item for item in limits if item.scope_id in {scope.scope_id for scope in mentioned}), limits[0])
    reason = limit.reason or ""
    arm_match = re.search(r"\$\s*([0-9]+(?:\.[0-9]+)?)\s+for\s+each\s+arm", reason, re.I)
    setup_match = re.search(r"\$\s*([0-9]+(?:\.[0-9]+)?)\s+once", reason, re.I)
    recipients_match = re.search(r"(\d+)\s+distinct\s+eligible\s+recipients", reason, re.I)
    daily_match = re.search(r"(\d+)\s+assigned\s+per\s+arm\s+per\s+day", reason, re.I)
    review_match = re.search(r"(\d+)\s+days?\s+after\s+delivery", reason, re.I)
    if not arm_match or not setup_match:
        return None
    arm_cost = Decimal(arm_match.group(1))
    setup_cost = Decimal(setup_match.group(1))
    total_cost = arm_cost * 2 + setup_cost
    result: dict = {
        "estimated_cost_usd": float(total_cost),
        "cost_inputs": {
            "arm_cost_usd": float(arm_cost),
            "arm_count": 2,
            "one_time_setup_usd": float(setup_cost),
            "source_limit_id": limit.limit_id,
        },
    }
    if recipients_match and daily_match and review_match:
        delivery_days = ceil(int(recipients_match.group(1)) / int(daily_match.group(1)))
        review_days = int(review_match.group(1))
        quoted_text = f"{question} {reason}"
        start = _date_from_question(
            quoted_text,
            r"(?:test\s+slot|start\s+date)\s+is\s+([A-Z][a-z]+\s+\d{1,2})",
            as_of,
        )
        deadline = _date_from_question(
            quoted_text,
            r"\bby\s+([A-Z][a-z]+\s+\d{1,2})",
            as_of,
        )
        if start and deadline:
            result_date = start + timedelta(days=delivery_days + review_days)
            result.update(
                {
                    "delivery_days": delivery_days,
                    "reporting_days": review_days,
                    "estimated_result_date": result_date.isoformat(),
                    "deadline_date": deadline.isoformat(),
                    "fits_deadline": result_date <= deadline,
                    "timing_status": "calculated from signed quote: start date is day zero",
                }
            )
    if "fits_budget" in result:
        result["affordability_status"] = "estimated test cost compared with the separately reported post-rollout balance"
    return result


def _date_from_question(question: str, pattern: str, as_of: str = "") -> date | None:
    match = re.search(pattern, question)
    if not match:
        return None
    year_match = re.search(r"20\d{2}", question)
    if year_match:
        year = int(year_match.group(0))
    else:
        try:
            year = date.fromisoformat(as_of).year
        except ValueError:
            year = 2026
    try:
        return datetime.strptime(f"{match.group(1)} {year}", "%B %d %Y").date()
    except ValueError:
        return None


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


def _arm_result(request, arm_id, delivery_ids, deliveries, outcomes, secondary) -> dict:
    spend = Decimal("0")
    count = 0
    numerator = 0
    denominator = 0
    confirmed = 0
    outcome_statuses = []
    secondary_statuses = []
    source_ids = []
    for delivery_id in delivery_ids:
        outcome = outcomes.get(delivery_id)
        if outcome is None:
            continue
        outcome_status = status_from_measure(
            visible=True, measure=outcome.count, settles_on=outcome.settles_on, as_of=request.as_of
        )
        outcome_statuses.append(outcome_status)
        source_ids.extend([delivery_id, outcome.report_id])
        if outcome_status != CONFIRMED:
            continue
        spend += deliveries[delivery_id].spend_usd
        count += outcome.count or 0
        confirmed += 1
        row = secondary.get(delivery_id)
        if row is not None and status_from_measure(
            visible=True, measure=row.numerator, settles_on=row.settles_on, as_of=request.as_of
        ) == CONFIRMED:
            secondary_statuses.append(CONFIRMED)
            numerator += row.numerator or 0
            denominator += row.denominator or 0
            source_ids.append(row.report_id)
        elif row is not None:
            secondary_statuses.append(
                status_from_measure(
                    visible=True, measure=row.numerator, settles_on=row.settles_on, as_of=request.as_of
                )
            )
    if not confirmed:
        primary_status = "pending" if "pending" in outcome_statuses else "unavailable"
        primary_value = None
        cost = "undefined"
    else:
        primary_status = CONFIRMED
        if request.objective == "max_confirmed_outcomes":
            primary_value = count
            cost = str(count)
        elif request.objective == "net_value" and request.outcome_value_usd is not None:
            primary_value = float(request.outcome_value_usd * count - spend)
            cost = str(round_half_even(Fraction(primary_value), 2))
        else:
            ratio = cost_per_outcome(Fraction(spend), count)
            primary_value = None if ratio is None else float(round_half_even(ratio, 2))
            cost = "undefined" if ratio is None else str(round_half_even(ratio, 2))
    rate = percent_rate(numerator, denominator)
    rate_text = "unavailable" if rate is None else str(round_half_even(rate, 2))
    secondary_status = CONFIRMED if rate is not None and secondary_statuses and all(item == CONFIRMED for item in secondary_statuses) else ("pending" if "pending" in secondary_statuses else "unavailable")
    primary = {
        "arm_id": arm_id,
        "name": request.objective,
        "value": primary_value,
        "unit": "count" if request.objective == "max_confirmed_outcomes" else "USD",
        "status": primary_status,
        "maturity": primary_status,
        "spend_usd": float(spend),
        "qualifying_outcomes": count,
    }
    secondary_result = {
        "arm_id": arm_id,
        "name": request.secondary_metric,
        "value": None if rate is None else float(round_half_even(rate, 2)),
        "unit": "percent",
        "status": secondary_status,
        "maturity": secondary_status,
        "numerator": numerator if rate is not None else None,
        "denominator": denominator if rate is not None else None,
        "operator": request.secondary_operator,
        "limit": float(request.secondary_limit_pct),
    }
    return {
        "primary": primary,
        "secondary": secondary_result,
        "source_ids": sorted(set(source_ids)),
        "finding": f"{arm_id}: spend {spend}, qualifying outcomes {count}, cost per outcome {cost}, secondary rate {rate_text} ({secondary_status}).",
    }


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
