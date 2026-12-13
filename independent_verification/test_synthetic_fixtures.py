"""Run the machine-readable example values through the reference methods."""

import json
import unittest
from pathlib import Path

from .counterfactual_tests import calculate
from .reference_optimizer import exact, solve


FIXTURE_PATH = Path(__file__).with_name("synthetic_test_fixtures.json")


class SyntheticFixtureFileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixtures = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))

    def test_optimizer_fixture_expectations(self):
        for fixture in self.fixtures["optimizer_fixtures"]:
            problem = {key: value for key, value in fixture.items()
                       if key in {"budget", "as_of", "resources", "spend_caps", "protected_limits", "options", "exclusive_groups"}}
            if fixture["id"] == "objective-routing":
                for objective in ("max_outcomes", "min_cpa"):
                    result = solve({**problem, "objective": objective})
                    self.assertEqual(result.quantities, (1, 0) if objective == "max_outcomes" else (0, 1))
            elif fixture["id"] == "signed-contribution-effective-term":
                result = solve({**problem, "objective": "max_net"})
                self.assertEqual((result.quantities, result.net), ((0, 1), 24))
            else:
                result = solve({**problem, "objective": fixture["objective"]})
                expected = fixture["expected"]
                self.assertEqual(result.quantities, tuple(expected["quantities"].values()))
                self.assertEqual((result.spend, result.outcomes, result.unallocated),
                                 (expected["spend"], expected["outcomes"], expected["unallocated"]))

    def test_counterfactual_fixture_expectations(self):
        for fixture in self.fixtures["counterfactual_fixtures"]:
            operation = fixture["operation"]
            if operation == "additional_spending":
                scenario = {"operation": operation, "denominator": "fixed", **fixture["delta"]}
                facts = fixture["facts"]
                result = calculate(scenario, facts)
                self.assertEqual((result["spend"], result["outcomes"], result["value"]),
                                 (fixture["expected"]["spend"], fixture["expected"]["outcomes"], fixture["expected"]["cpa"]))
            elif operation == "protected_rate":
                scenario = {"operation": operation, "denominator": fixture["denominator"],
                            "new_failures": fixture["new_failures"]}
                result = calculate(scenario, fixture["facts"])
                expected = fixture["expected"]
                for field in ("numerator", "denominator", "meets_limit"):
                    if field in expected:
                        self.assertEqual(result[field], expected[field])
                if "percent" in expected:
                    self.assertEqual(result["value"], exact(expected["percent"]))
            else:
                result = calculate({"operation": operation, "denominator": fixture["denominator"]}, fixture["facts"])
                self.assertEqual(result["maximum"], fixture["expected"]["maximum"])


if __name__ == "__main__":
    unittest.main()
