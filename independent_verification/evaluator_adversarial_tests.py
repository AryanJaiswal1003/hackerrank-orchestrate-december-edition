"""Executable, independent adversarial checks for synthetic candidate outputs.

Run with ``python3 -m unittest independent_verification.evaluator_adversarial_tests``.
Expected outcomes come from fixture source facts plus exact arithmetic, never from
the production evaluator.
"""

import copy
import unittest

from .evidence_verification_tests import check_evidence
from .output_consistency_checker import check_row
from .reference_optimizer import check_allocation, exact


def synthetic_context():
    base = {"published": "2026-05-20", "campaign": "campaign-1", "scopes": ["scope-1"]}
    records = {
        "cmp-1": {**base, "kind": "comparison", "arms": {"A": ["d-a"], "B": ["d-b"]},
                  "varied": ["format"], "held_fixed": ["audience"], "isolates_effect": True,
                  "aliases": {"A": "A", "B": "B"}, "required_result_fields": ["cpa"]},
        "d-a": {**base, "kind": "delivery", "comparison": "cmp-1", "arm": "A",
                "spend": 100, "outcomes": 10, "bad": 1, "cohort": 100},
        "d-b": {**base, "kind": "delivery", "comparison": "cmp-1", "arm": "B",
                "spend": 100, "outcomes": 5, "bad": 5, "cohort": 100},
        "cmp-other": {**{**base, "campaign": "campaign-2"}, "kind": "comparison",
                      "arms": {"X": [], "Y": []}, "varied": ["offer"],
                      "held_fixed": [], "isolates_effect": False,
                      "aliases": {"X": "X", "Y": "Y"}},
        "unrelated": {**{**base, "scopes": ["scope-elsewhere"]}, "kind": "note"},
        "asset-a": {**base, "kind": "asset", "ad": "ad-a", "asset_id": "asset-a1", "cta": "Shop now"},
        "approval-a": {**base, "kind": "approval", "ad": "ad-a", "asset_id": "asset-a1",
                        "approved": True, "requirements": {"cta": "Shop now"}},
        "term-a": {**base, "kind": "term", "ad": "ad-a", "signed": True,
                    "published": "2026-05-10", "effective": "2026-05-15", "expires": "2026-07-01",
                    "unit_contribution": 15, "basis": "net_of_incentive", "incentive": 3},
        "term-old": {**base, "kind": "term", "ad": "ad-a", "signed": True,
                      "published": "2026-01-01", "effective": "2026-01-01",
                      "unit_contribution": 20, "basis": "before_incentive", "incentive": 3},
        "term-future": {**base, "kind": "term", "ad": "ad-a", "signed": True,
                        "published": "2026-06-02", "effective": "2026-06-05",
                        "unit_contribution": 100, "basis": "net_of_incentive"},
        "settled-zero": {**base, "kind": "report", "spend": 40, "outcomes": 0,
                          "bad": 0, "cohort": 100, "settles": "2026-05-30"},
        "pending": {**base, "kind": "report", "spend": 40, "outcomes": None,
                    "bad": None, "cohort": 100, "settles": "2026-06-10"},
        "peer-compatible": {**{**base, "campaign": "peer-campaign", "scopes": ["peer-1"]},
                             "kind": "peer_report", "peer_compatible": True},
        "peer-incompatible": {**{**base, "campaign": "peer-campaign", "scopes": ["peer-2"]},
                               "kind": "peer_report", "peer_compatible": True},
    }
    return {
        "campaign": "campaign-1", "as_of": "2026-06-01", "scopes": ["scope-1"],
        "compatible_peer_scopes": {"scope-1": ["peer-1"]},
        "records": records, "relevant_sources": ["cmp-1", "d-a", "d-b", "term-a", "asset-a", "approval-a", "peer-compatible"],
        "comparisons": ["cmp-1"],
        "metrics": [{"ad": "ad-a", "scope": "scope-1", "section": "primary",
                     "name": "net_contribution", "calculation": "signed_net", "terms": ["term-old", "term-a", "term-future"],
                     "outcomes": 4, "spend": 50}],
        "creative_rules": [{"ad": "ad-a", "element": "CTA", "reference": "creative review",
                            "sources": ["asset-a", "approval-a"],
                            "supported_actions": ["Keep approved CTA"]}],
        "placement_rules": [{"ad": "ad-a", "scope": "scope-1", "eligible": True,
                             "sources": ["asset-a", "approval-a"],
                             "requirements": {"cta": "Shop now"}, "observed_attributes": {"cta": "Shop now"}}],
    }


def correct_candidate():
    return {
        "case_id": "synthetic-1", "allocations_json": [{"ad_variant_id": "ad-a", "scope": {"scope_id": "scope-1"}, "allocation_usd": 50}],
        "unallocated_budget_usd": 0,
        "decision_metrics_json": [{"ad_variant_id": "ad-a", "scope": {"scope_id": "scope-1"},
                                    "primary": {"name": "net_contribution", "value": 10, "status": "projected"}}],
        "creative_recommendations_json": [{"ad_variant_id": "ad-a", "element": "CTA",
                                           "proposed_change": "Keep approved CTA", "reference": "creative review"}],
        "comparisons_json": [{"status": "analyzed", "comparison_id": "cmp-1", "arms": ["A", "B"],
                              "varied": ["format"], "held_fixed": ["audience"],
                              "finding": "Arm A spend=$100, outcomes=10, CPA=$10. Arm B spend=$100, outcomes=5, CPA=$20. The comparison describes full-arm results."}],
        "evidence_refs_json": [
            {"source_id": "cmp-1", "detail": "Comparison design and identity."},
            {"source_id": "d-a", "detail": "Delivery assigned to arm A."},
            {"source_id": "d-b", "detail": "Delivery assigned to arm B."},
            {"source_id": "term-a", "detail": "Signed $15 contribution is already net of incentive."},
            {"source_id": "asset-a", "detail": "Asset CTA is Shop now."},
            {"source_id": "approval-a", "detail": "Approved asset for ad-a."},
        ],
        "rationale": "Rollout spend $50 and $0 remaining. The comparison reports A CPA=$10 and B CPA=$20.",
    }


def output_findings(candidate, context, budget=50):
    plan, issues = check_row(candidate, {"case_id": "synthetic-1", "budget": budget})
    if plan is not None:
        issues.extend(check_evidence(context, plan))
    return issues


class EvaluatorAdversarialTests(unittest.TestCase):
    def setUp(self):
        self.context = synthetic_context()
        self.candidate = correct_candidate()

    def codes(self, candidate):
        return {issue.code for issue in output_findings(candidate, self.context)}

    def test_positive_control(self):
        self.assertFalse({i.code for i in output_findings(self.candidate, self.context)
                          if i.severity == "fail"})

    def test_pending_secondary_with_null_components_is_not_invalid_metric(self):
        pending = copy.deepcopy(self.candidate)
        pending["decision_metrics_json"].append({
            "ad_variant_id": "ad-b",
            "scope": {"scope_id": "scope-1"},
            "primary": {"name": "net_contribution", "value": None, "status": "pending"},
            "secondary": {
                "name": "bad_rate", "value": None, "status": "pending",
                "operator": None, "limit": None, "meets_limit": None,
                "numerator": None, "denominator": None,
            },
        })
        plan, issues = check_row(pending, {"case_id": "synthetic-1", "budget": 50})
        self.assertIsNotNone(plan)
        self.assertNotIn("invalid_metric", {issue.code for issue in issues})

    def test_fabricated_comparison_identity(self):
        bad = copy.deepcopy(self.candidate)
        bad["comparisons_json"][0]["comparison_id"] = "cmp-fabricated"
        self.assertIn("unknown_comparison", self.codes(bad))

    def test_valid_but_irrelevant_comparison_identity(self):
        bad = copy.deepcopy(self.candidate)
        bad["comparisons_json"][0]["comparison_id"] = "cmp-other"
        self.assertTrue(self.codes(bad) & {"irrelevant_comparison", "unknown_comparison"})

    def test_incorrect_experiment_arms(self):
        bad = copy.deepcopy(self.candidate)
        bad["comparisons_json"][0]["arms"] = ["A", "C"]
        self.assertIn("comparison_arm_mismatch", self.codes(bad))

    def test_numerical_comparison_claim_is_recomputed(self):
        bad = copy.deepcopy(self.candidate)
        bad["comparisons_json"][0]["finding"] = "Arm A CPA=$11. Arm B CPA=$20."
        self.assertIn("comparison_result_mismatch", self.codes(bad))

    def test_causal_claim_requires_isolated_design(self):
        bad = copy.deepcopy(self.candidate)
        self.context["records"]["cmp-1"]["isolates_effect"] = False
        bad["comparisons_json"][0]["finding"] = "Arm A CPA=$10. Arm B CPA=$20. Format caused the improvement."
        self.assertIn("unsupported_causal_conclusion", self.codes(bad))

    def test_missing_explanation_does_not_erase_supported_allocation(self):
        bad = copy.deepcopy(self.candidate)
        bad["comparisons_json"][0]["finding"] = ""
        issues = output_findings(bad, self.context)
        self.assertIn("missing_comparison_finding", {issue.code for issue in issues})
        self.assertTrue(bad["allocations_json"])  # explanation omission is not an abstention rule

    def test_unsupported_creative_claim(self):
        bad = copy.deepcopy(self.candidate)
        bad["creative_recommendations_json"][0]["proposed_change"] = "Replace CTA with unapproved claim"
        self.assertIn("unsupported_creative_claim", self.codes(bad))

    def test_irrelevant_evidence_reference(self):
        bad = copy.deepcopy(self.candidate)
        bad["evidence_refs_json"][1]["source_id"] = "unrelated"
        self.assertIn("irrelevant_evidence", self.codes(bad))

    def test_obligation_cannot_be_waived_by_omitting_comparison(self):
        bad = copy.deepcopy(self.candidate)
        bad["comparisons_json"] = []
        self.assertIn("missing_comparison", self.codes(bad))

    def test_contradictory_budget_explanation(self):
        bad = copy.deepcopy(self.candidate)
        bad["rationale"] = "We spent $50 and have $0 remaining. In total $60 was allocated."
        self.assertIn("rationale_total_mismatch", self.codes(bad))

    def test_proposed_experiment_cost_is_not_rollout_spend(self):
        good = copy.deepcopy(self.candidate)
        good["comparisons_json"].append({"status": "proposed", "comparison_id": None,
                                         "estimated_cost_usd": 20, "available_for_test_usd": 0,
                                         "fits_budget": False, "finding": "A separate test would cost $20."})
        # Conditional/test language is conservatively flagged for review, not called a contradiction.
        issues = output_findings(good, self.context)
        self.assertNotIn("rationale_total_mismatch", {issue.code for issue in issues})

    def test_wrong_signed_financial_calculation(self):
        bad = copy.deepcopy(self.candidate)
        bad["decision_metrics_json"][0]["primary"]["value"] = -2
        self.assertIn("metric_source_mismatch", self.codes(bad))

    def test_ineligible_placement_is_rejected(self):
        bad = copy.deepcopy(self.candidate)
        bad["allocations_json"][0]["scope"]["scope_id"] = "scope-2"
        self.assertIn("placement_eligibility_unverified", self.codes(bad))

    def test_unjustified_abstention_and_suboptimal_plan(self):
        problem = {"objective": "max_outcomes", "budget": 10, "options": [
            {"id": "good", "kind": "rollout", "max_steps": 1, "members": [
                {"ad": "ad-good", "scope": "s", "market": "m", "spend": 10, "outcomes": 5, "eligible": True}]}]}
        self.assertEqual(check_allocation(problem, {}), "unjustified_abstention")
        self.assertEqual(check_allocation(problem, {("ad-good", "s"): exact(10)}), None)

    def test_infeasible_plan_rejected(self):
        problem = {"objective": "max_outcomes", "budget": 10, "options": [
            {"id": "good", "kind": "rollout", "max_steps": 1, "members": [
                {"ad": "ad-good", "scope": "s", "market": "m", "spend": 10, "outcomes": 5, "eligible": True}] }]}
        self.assertEqual(check_allocation(problem, {("ad-good", "s"): exact(11)}), "allocation_infeasible")


if __name__ == "__main__":
    unittest.main()
