import json

from evaluation.completion import CompletionPatch, apply_repair_patch, audit_completion, output_fields_for, repair_directive
from evaluation.sample_score import score_state
from evaluation.synthesis import synthesize_missing_content


def _state(*, comparisons=None, gaps=None):
    plan = {
        "allocations_json": json.dumps([{"ad_variant_id": "ad_1", "scope": {"scope_id": "scope_1"}, "allocation_usd": 10}]),
        "unallocated_budget_usd": 0,
        "decision_metrics_json": json.dumps([{
            "ad_variant_id": "ad_1",
            "scope": {"scope_id": "scope_1"},
            "primary": {"name": "cost_per_outcome", "value": 2, "unit": "USD", "status": "confirmed"},
            "secondary": {"name": "failure_rate", "value": 2, "unit": "percent", "status": "confirmed", "meets_limit": True},
        }]),
        "creative_recommendations_json": json.dumps([{"proposed_change": "Keep the inspected opening.", "reference": "creative.jpg"}]),
        "comparisons_json": json.dumps(comparisons or []),
        "evidence_refs_json": json.dumps([{"source_id": "delivery_1", "detail": "supports allocation"}]),
        "rationale": "The pending report cannot change today's booking; the evidence is cited.",
    }
    return {
        "request": {"case_id": "case_test", "campaign_id": "campaign_test", "question": "Fund the rollout and inspect the creative.", "as_of": "2026-12-13", "budget_usd": 10, "objective": "cost_per_outcome"},
        "contract": {"obligations": [
            {"obligation_id": "a", "obligation_type": "allocate_budget", "source_text": "Fund the rollout."},
            {"obligation_id": "m", "obligation_type": "compute_metric", "source_text": "Compute cost per outcome."},
            {"obligation_id": "c", "obligation_type": "inspect_creative", "source_text": "Inspect the creative."},
            {"obligation_id": "x", "obligation_type": "propose_experiment", "source_text": "Propose a test."},
            {"obligation_id": "u", "obligation_type": "explain_uncertainty", "source_text": "Explain the pending report."},
        ]},
        "plan": plan,
        "creative": [{"description": "Observed opening", "path": "creative.jpg"}],
        "comparisons": comparisons or [],
        "calculations": [{"calculation_id": "metric_1", "operation": "cost_per_outcome"}],
        "calls": [],
        "gaps": gaps or [],
    }


def test_audit_requires_substantive_proposed_comparison_and_preserves_verified_fields():
    state = _state(comparisons=[{"status": "proposed", "arms": ["A", "B"], "varied": ["opening"], "held_fixed": [], "decision_rule": "switch if B wins"}])
    audit = audit_completion(state, {"passed": True, "failures": []})
    assert not audit["passed"]
    missing = next(item for item in audit["missing_content"] if item["obligation_id"] == "x")
    assert missing["output_fields"] == ["comparisons_json"]
    assert audit["preserved_fields"] == ["allocations_json", "unallocated_budget_usd", "decision_metrics_json"]
    directive = repair_directive(audit, attempts_remaining=1)
    assert "Generate only the missing decision content" in directive
    assert "allocations_json" not in directive.split("- x:", 1)[-1]


def test_audit_reports_unresolved_gaps_and_maps_output_fields():
    state = _state(gaps=[{"source_text": "The missing timing condition.", "omitted_requirement": "State reporting timing."}])
    audit = audit_completion(state, {"passed": True, "failures": []})
    assert not audit["passed"]
    assert any(row["obligation_id"] == "gap" for row in audit["obligations"])
    assert output_fields_for("analyze_comparison") == ("comparisons_json",)
    assert output_fields_for("retrieve_evidence") == ("evidence_refs_json",)


def test_audit_blocks_allocation_when_independent_structural_check_fails():
    state = _state()
    audit = audit_completion(state, {"passed": False, "failures": ["budget_does_not_reconcile"]})
    allocation = next(row for row in audit["obligations"] if row["obligation_id"] == "a")
    assert allocation["status"] == "failed"
    assert not audit["preserved_fields"]


def test_repair_patch_cannot_change_verified_numeric_fields():
    state = _state()
    original = dict(state["plan"])
    audit = {"missing_content": [{"obligation_id": "x", "output_fields": ["comparisons_json"]}]}
    updated = apply_repair_patch(
        state,
        CompletionPatch(comparisons=[{"status": "proposed", "arms": ["A", "B"]}]),
        audit,
    )
    assert updated["plan"]["allocations_json"] == original["allocations_json"]
    assert updated["plan"]["unallocated_budget_usd"] == original["unallocated_budget_usd"]
    assert updated["plan"]["decision_metrics_json"] == original["decision_metrics_json"]
    assert json.loads(updated["plan"]["comparisons_json"])[0]["status"] == "proposed"


def test_unresolved_obligation_blocks_sample_semantic_pass():
    state = _state()
    plan = state["plan"]
    worked = {
        "case_id": "case_test",
        "allocations_json": plan["allocations_json"],
        "unallocated_budget_usd": plan["unallocated_budget_usd"],
        "decision_metrics_json": plan["decision_metrics_json"],
        "creative_recommendations_json": "[]",
        "comparisons_json": "[]",
    }
    scored = score_state(
        {"request": {"case_id": "case_test"}, "verification": {"passed": True}, "plan": plan, "obligation_results": [{"status": "unresolved"}], "calls": []},
        worked,
    )
    assert scored["semantic"] == "PARTIAL"
    assert scored["overall"] == "PARTIAL"


def test_targeted_synthesis_only_fills_missing_rationale():
    state = _state()
    audit = {
        "missing_content": [
            {
                "obligation_id": "u",
                "obligation_type": "explain_uncertainty",
                "output_fields": ["rationale"],
                "source_text": "The pending report cannot change today's booking.",
            }
        ]
    }
    patch = synthesize_missing_content(state, audit)
    assert "rationale_addendum" in patch
    assert "allocations_json" not in patch
    assert "decision_metrics_json" not in patch
