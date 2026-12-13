"""Exact tiny-instance tests for objectives, capacities, bundles, and metrics."""

import unittest

from .reference_optimizer import check_allocation, exact, solve


def option(identifier, kind, ad, market, spend, outcomes, *, max_steps=1, eligible=True, **extra):
    member = {"ad": ad, "scope": market, "market": market, "spend": spend,
              "outcomes": outcomes, "eligible": eligible}
    return {"id": identifier, "kind": kind, "max_steps": max_steps, "members": [member], **extra}


class ReferenceOptimizerTests(unittest.TestCase):
    def test_max_outcomes_and_min_cpa_are_distinct(self):
        options = [option("broad", "booking", "broad", "m", 10, 5),
                   option("efficient", "booking", "efficient", "m", 4, 3)]
        problem = {"budget": 10, "options": options, "exclusive_groups": [["broad", "efficient"]]}
        outcomes = solve({**problem, "objective": "max_outcomes"})
        cpa = solve({**problem, "objective": "min_cpa"})
        self.assertEqual((outcomes.outcomes, outcomes.spend), (5, 10))
        self.assertEqual((cpa.outcomes, cpa.spend, cpa.cpa), (3, 4, exact(4) / 3))
        self.assertEqual(check_allocation({**problem, "objective": "min_cpa"},
                                          {("broad", "m"): exact(10)}), "allocation_suboptimal")

    def test_net_contribution_uses_active_terms_and_incentive_basis(self):
        common = {"signed": True, "published": "2026-01-01"}
        terms_a = [{**common, "effective": "2025-01-01", "unit_contribution": 100,
                    "basis": "net_of_incentive"},
                   {**common, "effective": "2026-01-01", "unit_contribution": 15,
                    "basis": "net_of_incentive", "incentive": 3},
                   {**common, "published": "2026-12-01", "effective": "2026-12-01",
                    "unit_contribution": 500, "basis": "net_of_incentive"}]
        terms_b = [{**common, "effective": "2026-01-01", "unit_contribution": 20,
                    "basis": "before_incentive", "incentive": 2}]
        a = option("a", "booking", "a", "m", 50, 4)
        b = option("b", "booking", "b", "m", 30, 3)
        a["members"][0]["terms"], b["members"][0]["terms"] = terms_a, terms_b
        result = solve({"objective": "max_net", "budget": 60, "as_of": "2026-06-01",
                        "options": [a, b], "exclusive_groups": [["a", "b"]]})
        self.assertEqual(result.quantities, (0, 1))
        self.assertEqual(result.net, 24)  # 3 * (20 - 2) - 30

    def test_continuous_binary_overlapping_bundle_portfolio_and_market_caps(self):
        continuous = {"id": "cont-A", "kind": "rollout", "max_steps": 10,
                      "resources": {"portfolio": 10}, "members": [
                          {"ad": "cont", "scope": "A", "market": "A", "spend_per_step": 10,
                           "outcomes_per_step": 2, "eligible": True, "protected": [0, 10]}]}
        ab = {"id": "bundle-AB", "kind": "booking", "resources": {"portfolio": 60, "slot-B": 1},
              "members": [{"ad": "AB", "scope": "A", "market": "A", "spend": 30, "outcomes": 9,
                           "eligible": True, "protected": [0, 10]},
                          {"ad": "AB", "scope": "B", "market": "B", "spend": 30, "outcomes": 8,
                           "eligible": True, "protected": [1, 10]}]}
        bc = {"id": "bundle-BC", "kind": "booking", "resources": {"portfolio": 60, "slot-B": 1},
              "members": [{"ad": "BC", "scope": "B", "market": "B", "spend": 30, "outcomes": 7,
                           "eligible": True, "protected": [0, 10]},
                          {"ad": "BC", "scope": "C", "market": "C", "spend": 30, "outcomes": 11,
                           "eligible": True, "protected": [0, 10]}]}
        problem = {"objective": "max_outcomes", "budget": 100, "as_of": "2026-06-01",
                   "options": [continuous, ab, bc],
                   "resources": {"portfolio": 80, "slot-B": 1},
                   "spend_caps": [{"markets": ["A"], "cap": 50}, {"markets": ["B"], "cap": 30}],
                   "protected_limits": {"B": {"operator": "<=", "percent": 10}}}
        best = solve(problem)
        self.assertLessEqual(best.spend, 100)
        self.assertLessEqual(best.placements.get(("AB", "B"), 0) + best.placements.get(("BC", "B"), 0), 30)
        self.assertLessEqual(sum(best.placements.values()), 80)
        self.assertLessEqual(best.quantities[1] + best.quantities[2], 1)
        expected = check_allocation(problem, best.placements)
        self.assertIsNone(expected)
        self.assertEqual(check_allocation(problem, {}), "unjustified_abstention")

    def test_overlapping_bookings_cannot_both_use_shared_capacity(self):
        left = {"id": "left", "kind": "booking", "resources": {"joint": 1},
                "members": [{"ad": "left", "scope": "a", "market": "a", "spend": 5, "outcomes": 2, "eligible": True}]}
        right = {"id": "right", "kind": "booking", "resources": {"joint": 1},
                 "members": [{"ad": "right", "scope": "b", "market": "b", "spend": 5, "outcomes": 3, "eligible": True}]}
        result = solve({"objective": "max_outcomes", "budget": 10,
                        "options": [left, right], "resources": {"joint": 1}})
        self.assertEqual(result.quantities, (0, 1))

    def test_ineligible_and_unknown_protected_options_are_not_funded(self):
        bad = option("bad", "booking", "bad", "m", 1, 100, eligible=False)
        unknown = option("unknown", "booking", "unknown", "m", 1, 50)
        good = option("good", "booking", "good", "m", 1, 2)
        good["members"][0]["protected"] = [0, 10]
        problem = {"objective": "max_outcomes", "budget": 2, "options": [bad, unknown, good],
                   "protected_limits": {"m": {"operator": "<=", "percent": 5}}}
        result = solve(problem)
        self.assertEqual(result.quantities, (0, 0, 1))

    def test_portfolio_cap_forces_unallocated_budget(self):
        first = option("one", "rollout", "one", "m", 10, 4, max_steps=5,
                       resources={"portfolio": 10})
        result = solve({"objective": "max_outcomes", "budget": 50,
                        "options": [first], "resources": {"portfolio": 20}})
        self.assertEqual((result.spend, result.unallocated, result.outcomes), (20, 30, 8))

    def test_overlapping_market_and_scope_cap_counts_union_once(self):
        one = option("one", "booking", "one", "m", 10, 1)
        problem = {"objective": "max_outcomes", "budget": 10, "options": [one],
                   "spend_caps": [{"markets": ["m"], "scopes": ["m"], "cap": 10}]}
        result = solve(problem)
        self.assertEqual(result.spend, 10)


if __name__ == "__main__":
    unittest.main()
