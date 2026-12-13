"""Independent bounded arithmetic for a named hypothetical and its source cohort."""

from fractions import Fraction
from .reference_optimizer import exact, passes


def _integer(value):
    number = exact(value)
    if number.denominator != 1:
        raise ValueError("Counts require integers")
    return int(number)


def _rate_result(n, d, operator, threshold):
    if not 0 <= n <= d:
        raise ValueError("Invalid protected count pair")
    rate = Fraction(100 * n, d) if d else None
    return {"numerator": n, "denominator": d, "value": rate,
            "meets_limit": None if rate is None else passes(rate, operator, threshold)}


def calculate(scenario, facts):
    operation = scenario["operation"]
    if operation in {"additional_spending", "additional_outcomes"}:
        spend = exact(facts["spend"])
        outcomes = _integer(facts["outcomes"])
        if operation == "additional_spending":
            spend += exact(scenario["spend_delta"])
            expected = exact(outcomes) + exact(scenario["spend_delta"]) * exact(facts["outcomes_per_usd"])
            outcomes = int(expected // 1) if scenario.get("round_outcomes") == "floor" else expected
        else:
            outcomes += _integer(scenario["outcome_delta"])
        if spend < 0 or outcomes < 0:
            raise ValueError("Hypothetical implies negative spend or outcomes")
        return {"spend": spend, "outcomes": outcomes, "value": spend / outcomes if outcomes else None}

    if operation not in {"protected_rate", "maximum_tolerable_failures"}:
        raise ValueError("Unknown operation")
    n, d = _integer(facts["bad"]), _integer(facts["cohort"])
    pending = _integer(facts.get("pending", 0))
    _rate_result(n, d, facts["operator"], facts["threshold"])
    policy = scenario["denominator"]
    if policy not in {"fixed", "grows_with_new_failures"}:
        raise ValueError("Denominator policy must be explicit")
    available = min(pending, d - n) if policy == "fixed" else pending

    def evaluate(failures):
        return _rate_result(n + failures, d + (failures if policy != "fixed" else 0),
                            facts["operator"], facts["threshold"])

    if operation == "maximum_tolerable_failures":
        if not 0 <= available <= 100_000:
            raise ValueError("Invalid or unbounded pending cohort")
        admissible = [k for k in range(available + 1) if evaluate(k)["meets_limit"] is True]
        return {"maximum": max(admissible, default=None)}
    failures = _integer(scenario["new_failures"])
    if not 0 <= failures <= available:
        raise ValueError("Hypothetical failures exceed the unresolved cohort")
    return evaluate(failures)


def verify_calculation(scenario, facts, claim):
    """Return stable codes. An unrelated operation cannot satisfy a scenario."""
    keys = ("id", "operation", "source_id")
    if any(claim.get(k) != scenario[k] for k in keys):
        return "counterfactual_operation_mismatch"
    expected = calculate(scenario, facts)
    result = claim.get("result")
    if not isinstance(result, dict) or set(result) != set(expected):
        return "counterfactual_result_mismatch"
    for key, value in expected.items():
        actual = result[key]
        try:
            matches = actual is value if value is None or isinstance(value, bool) else exact(actual) == value
        except (TypeError, ValueError, ZeroDivisionError):
            matches = False
        if not matches:
            return "counterfactual_result_mismatch"
    return None
