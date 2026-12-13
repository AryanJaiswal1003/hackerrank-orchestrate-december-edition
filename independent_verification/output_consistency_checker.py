"""Check challenge rows and reconcile recognized numerical statements."""

from dataclasses import asdict, dataclass
from decimal import Decimal
import json
import re
from .reference_optimizer import exact, passes


@dataclass(frozen=True)
class Issue:
    code: str
    severity: str
    area: str
    detail: str

    def as_dict(self):
        return asdict(self)


ARRAY_FIELDS = ("allocations_json", "decision_metrics_json", "creative_recommendations_json",
                "comparisons_json", "evidence_refs_json")
NUMBER = r"-?(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?"
SUMMARY_PATTERNS = {
    "spend": rf"(?:\b(?:allocated|spent|rollout spend(?: is|=)?)\s*\$?({NUMBER})(?![\d.])(?:\s*(?:USD|dollars?))?|\$?({NUMBER})\s+(?:was\s+)?(?:spent|allocated)\b)",
    "remaining": rf"\b(?:unallocated|remaining budget(?: is|=)?)\s*\$?({NUMBER})(?![\d.])(?:\s*(?:USD|dollars?))?|\$({NUMBER})\s+(?:remaining|unallocated|unused)\b",
    "placements": r"\bto\s+(\d+)\s+placements?\b",
}
SUMMARY = {key: re.compile(pattern, re.I) for key, pattern in SUMMARY_PATTERNS.items()}
NUMERIC_TOKEN = re.compile(rf"\$\s*{NUMBER}|\b{NUMBER}\s*(?:%|USD\b|outcomes?\b|dollars?\b)", re.I)


def normalize_row(row):
    result = dict(row)
    for field in ARRAY_FIELDS:
        value = result[field]
        if isinstance(value, str):
            value = json.loads(value, parse_float=Decimal)
        if not isinstance(value, list) or any(not isinstance(x, dict) for x in value):
            raise ValueError(f"{field} must be an array of objects")
        result[field] = value
    if not isinstance(result["rationale"], str):
        raise ValueError("Rationale must be text")
    return result


def placement_key(row):
    return row["ad_variant_id"], row["scope"]["scope_id"]


def amount_map(plan):
    found = {}
    for row in plan["allocations_json"]:
        key = placement_key(row)
        amount = exact(row["allocation_usd"])
        if amount <= 0 or key in found:
            raise ValueError("Allocation rows must be positive and unique by placement")
        found[key] = amount
    return found


def displayed_number_matches(actual, expected):
    """Compare against rounding to the supplied textual precision, capped at 2 decimals minimum."""
    try:
        supplied = exact(actual)
        places = max(2, -Decimal(str(actual)).as_tuple().exponent)
        return abs(supplied - expected) <= exact(10) ** (-places) / 2
    except (ArithmeticError, ValueError, TypeError):
        return False


def _rationale(text, expected):
    issues = []
    # Clauses with an experiment entity concern test spend. Mixed or conditional clauses need review.
    parts = re.split(r"(?<!\d)\.\s+|(?<=\d)\.\s+|[;\n]", text)
    for part in parts:
        if not part.strip():
            continue
        if re.search(r"\b(if|would|could|hypothetical|assuming|projected|per arm|experiment|test|trial)\b", part, re.I):
            if any(pattern.search(part) for pattern in SUMMARY.values()) or NUMERIC_TOKEN.search(part):
                issues.append(Issue("rationale_numeric_review", "review", "explanation", part.strip()))
            continue
        covered = []
        for label, pattern in SUMMARY.items():
            for match in pattern.finditer(part):
                if re.search(r"\b(?:per|across)\s+(?:market|ad|outcome)\b", part, re.I):
                    continue
                amount = next(group for group in match.groups() if group is not None)
                covered.append(match.span())
                if exact(amount.replace(",", "")) != expected[label]:
                    issues.append(Issue("rationale_total_mismatch", "partial", "explanation",
                                        f"{label} claims {amount} but output gives {expected[label]}"))
        for match in NUMERIC_TOKEN.finditer(part):
            if not any(start <= match.start() and match.end() <= end for start, end in covered):
                issues.append(Issue("rationale_numeric_review", "review", "explanation", match.group()))
    return issues


def check_row(candidate, request, *, resolved_rationale_spans=()):
    """Check output arithmetic before source checks. Return normalized row and findings."""
    issues = []
    try:
        plan = normalize_row(candidate)
        allocations = amount_map(plan)
        budget = exact(request["budget"])
        remaining = exact(plan["unallocated_budget_usd"])
    except (KeyError, ValueError, TypeError, ArithmeticError) as exc:
        return None, [Issue("invalid_output", "fail", "decision", type(exc).__name__)]
    if plan.get("case_id") != request["case_id"]:
        issues.append(Issue("case_mismatch", "fail", "decision", "Row identity differs from request"))
    spend = sum(allocations.values())
    if spend + remaining != budget or remaining < 0:
        issues.append(Issue("budget_mismatch", "fail", "decision", "Rollout spend plus remaining must equal budget"))
    text = plan["rationale"]
    for span in resolved_rationale_spans:
        # The evidence checker verifies the same span before handing it off.
        text = text.replace(span, " " * len(span), 1)
    issues.extend(_rationale(text, {"spend": spend, "remaining": remaining, "placements": len(allocations)}))

    seen = set()
    for row in plan["decision_metrics_json"]:
        try:
            key = placement_key(row)
            if key in seen:
                issues.append(Issue("duplicate_metric", "fail", "evidence", str(key)))
            seen.add(key)
            for name in ("primary", "secondary"):
                metric = row.get(name, {})
                if metric.get("status") in {"pending", "unavailable"} and metric.get("value") is not None:
                    issues.append(Issue("unknown_metric_has_value", "fail", "evidence", str(key)))
                if metric.get("status") in {"pending", "unavailable"} and metric.get("meets_limit") is not None:
                    issues.append(Issue("unknown_metric_has_limit_verdict", "fail", "evidence", str(key)))
            primary = row.get("primary", {})
            if primary.get("name") == "cost_per_outcome" and {"spend_usd", "qualifying_outcomes"} <= row.keys():
                count = exact(row["qualifying_outcomes"])
                expected = exact(row["spend_usd"]) / count if count else None
                if not (primary.get("value") is None if expected is None
                        else displayed_number_matches(primary.get("value"), expected)):
                    issues.append(Issue("metric_arithmetic_mismatch", "fail", "evidence", str(key)))
            protected = row.get("secondary", {})
            # Pending/unavailable records legitimately carry null numerator,
            # denominator, operator, or limit fields.  Only recompute a
            # protected rate when the complete numeric tuple is present;
            # otherwise the status/value null checks above are the applicable
            # validation.  Treating nulls as Decimal inputs creates a false
            # invalid_metric failure for otherwise valid pending evidence.
            if (
                {"numerator", "denominator", "operator", "limit"} <= protected.keys()
                and all(protected.get(key) is not None for key in ("numerator", "denominator", "operator", "limit"))
            ):
                n, d = exact(protected["numerator"]), exact(protected["denominator"])
                if not 0 <= n <= d:
                    raise ValueError("invalid count pair")
                rate = 100 * n / d if d else None
                expected = None if rate is None else passes(rate, protected["operator"], protected["limit"])
                if protected.get("meets_limit") is not expected or not (
                        protected.get("value") is None if rate is None
                        else displayed_number_matches(protected.get("value"), rate)):
                    issues.append(Issue("metric_arithmetic_mismatch", "fail", "evidence", str(key)))
        except (KeyError, ValueError, TypeError, ArithmeticError):
            issues.append(Issue("invalid_metric", "fail", "evidence", "Invalid metric record"))

    for comparison in plan["comparisons_json"]:
        if comparison.get("status") != "proposed":
            continue
        try:
            if comparison.get("comparison_id") is not None:
                issues.append(Issue("proposal_has_comparison_id", "fail", "evidence", "Proposal must have a null ID"))
            available = comparison.get("available_for_test_usd")
            cost = comparison.get("estimated_cost_usd")
            if available is not None and exact(available) != remaining:
                issues.append(Issue("test_budget_mismatch", "fail", "explanation", "Test uses budget left after rollout"))
            if cost is not None:
                if exact(cost) < 0 or (available is not None and comparison.get("fits_budget") is not
                                        (exact(cost) <= remaining)):
                    issues.append(Issue("test_cost_mismatch", "fail", "explanation", "Invalid test cost or budget flag"))
        except (ValueError, TypeError, ArithmeticError):
            issues.append(Issue("invalid_test_cost", "fail", "explanation", "Test costs must be numeric"))
    return plan, issues
