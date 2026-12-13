"""Exact counterfactual arithmetic tests over synthetic counts only."""

import unittest

from .counterfactual_tests import calculate, verify_calculation


class CounterfactualTests(unittest.TestCase):
    def test_fixed_denominator_inclusive_limit_and_pending_record(self):
        scenario = {"operation": "protected_rate", "denominator": "fixed", "new_failures": 1}
        facts = {"bad": 8, "cohort": 100, "pending": 1, "operator": "<=", "threshold": 9}
        result = calculate(scenario, facts)
        self.assertEqual((result["numerator"], result["denominator"], result["value"]), (9, 100, 9))
        self.assertTrue(result["meets_limit"])

    def test_fixed_and_growing_denominator_are_distinct(self):
        facts = {"bad": 8, "cohort": 100, "pending": 1, "operator": "<=", "threshold": "8.95"}
        fixed = calculate({"operation": "protected_rate", "denominator": "fixed", "new_failures": 1}, facts)
        grows = calculate({"operation": "protected_rate", "denominator": "grows_with_new_failures", "new_failures": 1}, facts)
        self.assertFalse(fixed["meets_limit"])
        self.assertTrue(grows["meets_limit"])

    def test_exclusive_threshold_boundary(self):
        facts = {"bad": 8, "cohort": 100, "pending": 1, "operator": "<", "threshold": 8}
        result = calculate({"operation": "protected_rate", "denominator": "fixed", "new_failures": 0}, facts)
        self.assertFalse(result["meets_limit"])

    def test_maximum_tolerable_failures_is_integer_bounded(self):
        facts = {"bad": 7, "cohort": 100, "pending": 4, "operator": "<=", "threshold": 9}
        result = calculate({"operation": "maximum_tolerable_failures", "denominator": "fixed"}, facts)
        self.assertEqual(result["maximum"], 2)

    def test_zero_denominator_is_unknown(self):
        result = calculate({"operation": "protected_rate", "denominator": "fixed", "new_failures": 0},
                           {"bad": 0, "cohort": 0, "pending": 0, "operator": "<=", "threshold": 5})
        self.assertIsNone(result["value"])
        self.assertIsNone(result["meets_limit"])

    def test_additional_spend_is_not_additional_outcome(self):
        scenario = {"id": "cf-spend", "operation": "additional_spending", "source_id": "report-1",
                    "denominator": "fixed", "spend_delta": 20, "round_outcomes": "floor"}
        facts = {"spend": 100, "outcomes": 10, "outcomes_per_usd": "0.1"}
        expected = calculate(scenario, facts)
        self.assertEqual((expected["spend"], expected["outcomes"], expected["value"]), (120, 12, 10))
        claim = {"id": "cf-spend", "operation": "additional_outcomes", "source_id": "report-1", "result": expected}
        self.assertEqual(verify_calculation(scenario, facts, claim), "counterfactual_operation_mismatch")

    def test_noninteger_outcome_count_rejected(self):
        with self.assertRaises(ValueError):
            calculate({"operation": "additional_outcomes", "denominator": "fixed", "outcome_delta": "1.2"},
                      {"spend": 10, "outcomes": 2})

    def test_exact_claim_positive_control(self):
        scenario = {"id": "cf-1", "operation": "maximum_tolerable_failures", "source_id": "report-1", "denominator": "fixed"}
        facts = {"bad": 7, "cohort": 100, "pending": 4, "operator": "<=", "threshold": 9}
        claim = {"id": "cf-1", "operation": scenario["operation"], "source_id": "report-1",
                 "result": calculate(scenario, facts)}
        self.assertIsNone(verify_calculation(scenario, facts, claim))


if __name__ == "__main__":
    unittest.main()
