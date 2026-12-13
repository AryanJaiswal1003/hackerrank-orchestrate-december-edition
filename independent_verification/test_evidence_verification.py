"""Executable positive and negative checks for synthetic evidence semantics."""

import copy
import unittest

from .evaluator_adversarial_tests import correct_candidate, synthetic_context
from .evidence_verification_tests import _reported, check_evidence, resolve


class EvidenceVerificationTests(unittest.TestCase):
    def setUp(self):
        self.context = synthetic_context()
        self.plan = correct_candidate()

    def codes(self, plan=None):
        return {item.code for item in check_evidence(self.context, plan or self.plan)}

    def test_positive_control_resolves_relevant_pre_cutoff_records(self):
        self.assertEqual(resolve(self.context, "d-a")[1], None)
        self.assertFalse({item.code for item in check_evidence(self.context, self.plan)
                          if item.severity == "fail"})

    def test_comparison_must_belong_to_requested_campaign_and_scope(self):
        self.assertEqual(resolve(self.context, "cmp-other")[1], "irrelevant_evidence")

    def test_peer_evidence_requires_compatible_scope(self):
        self.assertIsNone(resolve(self.context, "peer-compatible")[1])
        self.assertEqual(resolve(self.context, "peer-incompatible")[1], "irrelevant_evidence")

    def test_report_published_after_cutoff_is_rejected(self):
        self.assertEqual(resolve(self.context, "term-future")[1], "post_cutoff_evidence")

    def test_delivery_arm_membership_is_verified_against_source_record(self):
        bad = copy.deepcopy(self.context)
        bad["records"]["d-a"]["arm"] = "B"
        self.assertIn("comparison_delivery_mismatch",
                      {issue.code for issue in check_evidence(bad, self.plan)})
        with self.assertRaises(ValueError):
            from .evidence_verification_tests import _comparison_facts
            _comparison_facts(bad, {**bad["records"]["cmp-1"], "id": "cmp-1"})

    def test_confirmed_zero_is_not_pending(self):
        state, value = _reported({**self.context["records"]["settled-zero"], "as_of": self.context["as_of"]}, "primary")
        self.assertEqual((state, value), ("unavailable", None))

    def test_unsettled_record_stays_pending(self):
        state, value = _reported({**self.context["records"]["pending"], "as_of": self.context["as_of"]}, "primary")
        self.assertEqual((state, value), ("pending", None))

    def test_financial_term_must_be_signed_effective_and_visible(self):
        from .reference_optimizer import active_term
        rows = [self.context["records"][key] for key in ("term-old", "term-a", "term-future")]
        self.assertEqual(active_term(rows, self.context["as_of"])["unit_contribution"], 15)

    def test_placement_requires_verified_eligibility_not_recommendation(self):
        bad = copy.deepcopy(self.plan)
        self.context["placement_rules"][0]["observed_attributes"]["cta"] = "Call now"
        self.assertIn("placement_creative_incompatible", self.codes(bad))

    def test_creative_claim_requires_source_supported_action(self):
        bad = copy.deepcopy(self.plan)
        bad["creative_recommendations_json"][0]["proposed_change"] = "Invent new offer"
        self.assertIn("unsupported_creative_claim", self.codes(bad))


if __name__ == "__main__":
    unittest.main()
