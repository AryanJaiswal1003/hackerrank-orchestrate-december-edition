"""Independent counterfactual calculations for one-outcome reversals."""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction
import re

from computation.metrics import cost_per_outcome, round_half_even
from schemas.models import MarketingRequest, Plan


def _asks_for_one_more_secondary_event(question: str) -> bool:
    text = str(question or "")
    asks_change = bool(re.search(
        r"\b(additional|extra|one more|one additional|second\s+(?:return|failure|rejection|substitution|event)|stress[- ]?test|counterfactual)\b",
        text,
        re.I,
    ))
    asks_secondary = bool(re.search(
        r"\b(return|failure|rejection|substitution|uninstall|late|bad|secondary|rate|reviewed\s+sample|fixed\s+cohort)\b",
        text,
        re.I,
    ))
    return asks_change and asks_secondary and _counterfactual_denominator_basis(text) is not None


def _counterfactual_denominator_basis(question: str) -> str | None:
    text = str(question or "")
    if re.search(
        r"\b(same\s+reviewed\s+sample|fixed\s+(?:cohort|denominator)|inside\s+the\s+same\s+reviewed|reviewed\s+\w+\s+rate)\b",
        text, re.I,
    ):
        return "fixed"
    if re.search(
        r"\b(add(?:itional)?\s+(?:reviewed\s+)?(?:case|observation|sample)|new\s+observation|"
        r"growing\s+denominator|denominator\s+(?:also\s+)?increases?)\b",
        text, re.I,
    ):
        return "growing"
    return None


def _asks_for_secondary_tolerance(question: str) -> bool:
    return bool(re.search(
        r"\b(tolerate|how many)\b.{0,45}\b(limit|rate|late|failure|return|rejection|substitution)\b",
        str(question or ""),
        re.I,
    ))


def _secondary_event_reversal(plan: Plan, request: MarketingRequest) -> list[dict]:
    """Record a hypothetical +1 secondary numerator using published counts.

    This is deliberately a calculation, not an observation: it changes only
    the numerator in the supplied cohort and labels the result hypothetical.
    """

    if not _asks_for_one_more_secondary_event(request.question):
        return []
    results: list[dict] = []
    denominator_basis = _counterfactual_denominator_basis(request.question)
    for metric in plan.decision_metrics:
        secondary = metric.secondary
        numerator = secondary.numerator
        denominator = secondary.denominator
        if secondary.status != "confirmed" or numerator is None or denominator in (None, 0):
            continue
        baseline = secondary.value
        denominator_delta = 0 if denominator_basis == "fixed" else 1
        new_rate = Fraction(numerator + 1, denominator + denominator_delta) * 100
        rounded = round_half_even(new_rate, 2)
        delta = None if baseline is None else rounded - Decimal(str(baseline))
        results.append(
            {
                "calculation_id": (
                    f"counterfactual:{metric.ad_variant_id}:{metric.scope_id}:plus_one_secondary_event"
                ),
                "operation": "counterfactual_one_additional_secondary_event",
                "inputs": {
                    "ad_variant_id": metric.ad_variant_id,
                    "scope_id": metric.scope_id,
                    "metric": secondary.name,
                    "numerator": numerator,
                    "denominator": denominator,
                    "baseline_rate_pct": baseline,
                    "operator": secondary.operator,
                    "limit_pct": secondary.limit,
                    "denominator_basis": denominator_basis,
                    "denominator_delta": denominator_delta,
                },
                "rounding": "half_even",
                "result": float(rounded),
                "delta_pct": None if delta is None else float(delta),
                "status": "hypothetical",
                "unit": "percent",
            }
        )
    return results


def _secondary_limit_tolerance(plan: Plan, request: MarketingRequest) -> list[dict]:
    """Calculate the count slack to the requested secondary-rate limit."""

    if not _asks_for_secondary_tolerance(request.question) or _counterfactual_denominator_basis(request.question) != "fixed":
        return []
    results: list[dict] = []
    limit = Fraction(request.secondary_limit_pct)
    for metric in plan.decision_metrics:
        secondary = metric.secondary
        numerator = secondary.numerator
        denominator = secondary.denominator
        if secondary.status != "confirmed" or numerator is None or denominator in (None, 0):
            continue
        threshold_numerator = limit * denominator / 100
        if secondary.operator == "<=":
            allowed = threshold_numerator.numerator // threshold_numerator.denominator
            slack = allowed - numerator
            interpretation = "additional events allowed before the limit"
        elif secondary.operator == ">=":
            required = -(-threshold_numerator.numerator // threshold_numerator.denominator)
            slack = required - numerator
            interpretation = "additional numerator events needed to reach the limit"
        else:
            continue
        results.append(
            {
                "calculation_id": f"counterfactual:{metric.ad_variant_id}:{metric.scope_id}:secondary_limit_tolerance",
                "operation": "secondary_limit_tolerance",
                "inputs": {
                    "ad_variant_id": metric.ad_variant_id,
                    "scope_id": metric.scope_id,
                    "metric": secondary.name,
                    "numerator": numerator,
                    "denominator": denominator,
                    "operator": secondary.operator,
                    "limit_pct": secondary.limit,
                    "threshold_numerator": float(threshold_numerator),
                },
                "rounding": "floor_for_maximum_allowed_count" if secondary.operator == "<=" else "ceiling_for_minimum_required_count",
                "result": slack,
                "interpretation": interpretation,
                "status": "confirmed",
                "unit": "events",
            }
        )
    return results


def one_outcome_reversal(plan: Plan, request: MarketingRequest) -> list[dict]:
    results: list[dict] = [
        *_secondary_event_reversal(plan, request),
        *_secondary_limit_tolerance(plan, request),
    ]
    unit_net = None
    if request.outcome_value_usd is not None:
        unit_net = request.outcome_value_usd - (request.incentive_cost_usd or Decimal("0"))
    for metric in plan.decision_metrics:
        outcomes = metric.qualifying_outcomes
        spend = metric.spend_usd
        if outcomes is None or outcomes <= 0 or spend is None:
            continue
        baseline = metric.primary.value
        if unit_net is not None and metric.primary.name == "net_value" and baseline is not None:
            delta = -unit_net
            result = Decimal(str(baseline)) + delta
            results.append(
                {
                    "calculation_id": f"counterfactual:{metric.ad_variant_id}:{metric.scope_id}:minus_one_outcome",
                    "operation": "counterfactual_one_outcome_reversed",
                    "inputs": {
                        "ad_variant_id": metric.ad_variant_id,
                        "scope_id": metric.scope_id,
                        "confirmed_outcomes": outcomes,
                        "unit_value_usd": str(request.outcome_value_usd),
                        "incentive_cost_usd": str(request.incentive_cost_usd or Decimal("0")),
                        "baseline_net_value_usd": baseline,
                    },
                    "rounding": "half_even",
                    "result": float(round_half_even(Fraction(result), 2)),
                    "delta_usd": float(round_half_even(Fraction(delta), 2)),
                    "status": "confirmed",
                    "unit": "USD",
                }
            )
            continue
        if metric.primary.name == "cost_per_outcome" and baseline is not None:
            old = cost_per_outcome(Fraction(spend), outcomes)
            new = cost_per_outcome(Fraction(spend), outcomes - 1)
            if old is None or new is None:
                continue
            results.append(
                {
                    "calculation_id": f"counterfactual:{metric.ad_variant_id}:{metric.scope_id}:minus_one_outcome",
                    "operation": "counterfactual_one_outcome_reversed",
                    "inputs": {
                        "ad_variant_id": metric.ad_variant_id,
                        "scope_id": metric.scope_id,
                        "confirmed_outcomes": outcomes,
                        "spend_usd": str(spend),
                        "baseline_cost_per_outcome": baseline,
                    },
                    "rounding": "half_even",
                    "result": float(round_half_even(new, 2)),
                    "delta_usd": float(round_half_even(new - old, 2)),
                    "status": "confirmed",
                    "unit": "USD_per_outcome",
                }
            )
    return results
