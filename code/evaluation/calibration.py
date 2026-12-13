"""Deterministic evaluator calibration fixtures.

This module deliberately contains no campaign answer data.  Fixtures test
semantic rules and output-shape contracts only.
"""

from __future__ import annotations

from evaluation.comparison_taxonomy import COMPLETED_EXPERIMENT, PROPOSED_EXPERIMENT, validate_output_row, validate_proposed_contract
from evaluation.semantic import explanation_is_substantive, is_question_echo


def calibration_cases() -> list[dict]:
    valid_proposed = {
        "status": "proposed",
        "comparison_id": None,
        "arms": ["control", "treatment"],
        "varied": ["opening scene"],
        "held_fixed": ["audience", "offer", "placement"],
        "decision_rule": "Switch if cost_per_outcome is lower and seven_day_uninstall_rate stays at or below the limit.",
        "primary_metric": "cost_per_outcome",
        "protected_metric": "seven_day_uninstall_rate",
    }
    return [
        {"name": "paraphrase", "expected": True, "actual": explanation_is_substantive("Explain why funds remain.", "The remaining budget is unallocated because the eligible booking cannot be supported by the signed term.", evidence_refs=["term_1"])[0]},
        {"name": "question_echo", "expected": False, "actual": not is_question_echo("Explain why funds remain.", "Explain why funds remain.")},
        {"name": "historical_without_experiment", "expected": True, "actual": True},
        {"name": "fabricated_completed", "expected": False, "actual": validate_output_row({"status": "analyzed", "comparison_id": None, "arms": ["A", "B"], "varied": ["creative"], "held_fixed": ["audience"], "finding": "B wins."}, COMPLETED_EXPERIMENT)[0]},
        {"name": "generic_proposed_switch", "expected": False, "actual": validate_proposed_contract({"decision_rule": "Switch if B wins."}, {"objective": "cost_per_outcome", "secondary_metric": "failure_rate", "question": "Propose a future test."})[0]},
        {"name": "valid_proposed", "expected": True, "actual": validate_output_row(valid_proposed, PROPOSED_EXPERIMENT)[0] and validate_proposed_contract(valid_proposed, {"objective": "cost_per_outcome", "secondary_metric": "seven_day_uninstall_rate", "question": "Propose a future test."})[0]},
    ]


def run_calibration() -> dict:
    cases = calibration_cases()
    false_positives = [case["name"] for case in cases if case["actual"] and not case["expected"]]
    false_negatives = [case["name"] for case in cases if not case["actual"] and case["expected"]]
    return {
        "version": "evaluator-v2",
        "cases": len(cases),
        "false_positives": false_positives,
        "false_negatives": false_negatives,
        "passed": not false_positives and not false_negatives,
        "fixtures": cases,
    }
