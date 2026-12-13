"""Score a finished agent state against the worked sample. This module is not used by production inference."""

from __future__ import annotations

import json
import re
from decimal import Decimal

from evaluation.comparison_taxonomy import (
    COMPLETED_EXPERIMENT,
    PROPOSED_EXPERIMENT,
    classify_comparison,
    is_historical,
    validate_output_row,
    validate_proposed_contract,
)
from evaluation.semantic import explanation_is_substantive

def score_state(state: dict, worked: dict) -> dict:
    structural_ok = bool((state.get("verification") or {}).get("passed"))
    structural = "PASS" if structural_ok else "FAIL"
    plan = state.get("plan") or {}
    allocation = _allocation_verdict(plan, worked)
    metrics = _metric_verdict(plan, worked)
    creative = _creative_verdict(state, plan, worked)
    comparison = _comparison_verdict(state, plan, worked)
    verified_sources = {
        row.get("source_text")
        for row in state.get("obligation_results") or []
        if row.get("status") == "verified"
    }
    open_gaps = [
        gap for gap in state.get("gaps") or []
        if isinstance(gap, dict)
        and gap.get("category", "explanation") != "constraint"
        and gap.get("source_text") not in verified_sources
    ]
    unresolved = [
        row for row in state.get("obligation_results") or []
        if row.get("status") in {"failed", "unresolved"} and row.get("category", "explanation") != "constraint"
    ]
    completion_failed = state.get("completion_passed") is False
    semantic = "PASS" if not completion_failed and not open_gaps and not unresolved else "PARTIAL"
    if not structural_ok or allocation == "FAIL":
        overall = "FAIL"
    elif metrics == "FAIL" or creative == "FAIL" or comparison == "FAIL" or semantic == "PARTIAL":
        overall = "PARTIAL"
    else:
        overall = "PASS"
    calls = state.get("calls") or []
    return {
        "case_id": state.get("request", {}).get("case_id") or worked.get("case_id"),
        "structural": structural,
        "allocation": allocation,
        "metrics": metrics,
        "creative": creative,
        "comparison": comparison,
        "semantic": semantic,
        "overall": overall,
        "unresolved_obligations": len(unresolved),
        "model_calls": len(calls),
        "prompt_tokens": sum(call.get("prompt_tokens") or 0 for call in calls),
        "completion_tokens": sum(call.get("completion_tokens") or 0 for call in calls),
        "tools": state.get("done") or [],
        "allocation_mode": state.get("compiled_mode") or (state.get("contract") or {}).get("allocation_mode"),
        "model_mode": (state.get("contract") or {}).get("allocation_mode"),
        "completion_passed": state.get("completion_passed"),
        "completion_missing": len((state.get("completion_audit") or {}).get("missing_content") or []),
    }


def _allocation_verdict(plan: dict, worked: dict) -> str:
    try:
        got = {
            (row["ad_variant_id"], row["scope"]["scope_id"], Decimal(str(row["allocation_usd"])))
            for row in json.loads(plan.get("allocations_json") or "[]")
        }
        expected = {
            (row["ad_variant_id"], row["scope"]["scope_id"], Decimal(str(row["allocation_usd"])))
            for row in json.loads(worked["allocations_json"])
        }
    except (json.JSONDecodeError, KeyError, TypeError):
        return "ERROR"
    same_budget = Decimal(str(plan.get("unallocated_budget_usd"))) == Decimal(str(worked["unallocated_budget_usd"]))
    return "PASS" if got == expected and same_budget else "FAIL"


def _metric_verdict(plan: dict, worked: dict) -> str:
    try:
        got = _metric_set(json.loads(plan.get("decision_metrics_json") or "[]"))
        expected = _metric_set(json.loads(worked["decision_metrics_json"]))
    except (json.JSONDecodeError, KeyError, TypeError):
        return "ERROR"
    return "PASS" if got == expected else "FAIL"


def _metric_set(rows: list[dict]) -> set:
    found = set()
    for row in rows:
        primary = row["primary"]
        secondary = row["secondary"]
        found.add(
            (
                row["ad_variant_id"],
                row["scope"]["scope_id"],
                primary["name"],
                primary.get("value"),
                primary["status"],
                secondary.get("value"),
                secondary["status"],
                secondary.get("meets_limit"),
            )
        )
    return found


def _section_verdict(produced: str | None, worked: str | None, kind: str) -> str:
    try:
        got = json.loads(produced or "[]")
        expected = json.loads(worked or "[]")
    except json.JSONDecodeError:
        return "ERROR"
    if not expected:
        return "NOT_APPLICABLE"
    if kind == "creative":
        described = [row for row in got if (row.get("proposed_change") or row.get("description"))]
        needs_reference = any(row.get("reference") for row in expected)
        has_reference = any(row.get("reference") for row in described)
        return "PASS" if described and (has_reference or not needs_reference) else "FAIL"
    analyzed_expected = [row for row in expected if row.get("status") == "analyzed"]
    proposed_expected = [row for row in expected if row.get("status") == "proposed"]
    for row in analyzed_expected:
        match = next((item for item in got if item.get("comparison_id") == row.get("comparison_id")), None)
        if match is None or set(match.get("arms") or []) != set(row.get("arms") or []) or not match.get("finding"):
            return "FAIL"
    for row in proposed_expected:
        match = next((item for item in got if item.get("status") == "proposed"), None)
        if match is None or not match.get("decision_rule"):
            return "FAIL"
    return "PASS"


def _creative_verdict(state: dict, plan: dict, worked: dict) -> str:
    try:
        expected = json.loads(worked.get("creative_recommendations_json") or "[]")
        got = json.loads(plan.get("creative_recommendations_json") or "[]")
    except json.JSONDecodeError:
        return "ERROR"
    if not expected:
        return "NOT_APPLICABLE"
    observations = [
        row for row in state.get("creative") or []
        if isinstance(row, dict) and row.get("description") and row.get("path")
    ]
    if not observations:
        return "FAIL"
    for row in got:
        if not row.get("proposed_change") or not row.get("reference"):
            continue
        reference = str(row["reference"])
        if re.search(r"\b\d{1,2}(?:\.\d+)?s\b|\b\d{2}:\d{2}\b", reference) and not any(
            str(item.get("timestamp_seconds")) in reference
            for item in observations
            if item.get("timestamp_seconds") is not None
        ) and any(char.isdigit() for char in reference):
            return "FAIL"
        return "PASS"
    return "FAIL"


def _comparison_verdict(state: dict, plan: dict, worked: dict) -> str:
    try:
        expected = json.loads(worked.get("comparisons_json") or "[]")
        got = json.loads(plan.get("comparisons_json") or "[]")
    except json.JSONDecodeError:
        return "ERROR"
    if not expected:
        return "NOT_APPLICABLE"
    request = state.get("request") or {}
    kinds = classify_comparison(str(request.get("question") or ""), state.get("comparisons") or [])
    if any(row.get("status") == "proposed" for row in expected):
        proposed = [row for row in got if isinstance(row, dict) and row.get("status") == "proposed"]
        if not proposed:
            return "FAIL"
        return "PASS" if all(
            validate_output_row(row, PROPOSED_EXPERIMENT)[0]
            and validate_proposed_contract(row, request)[0]
            for row in proposed
        ) else "FAIL"
    if any(row.get("status") == "analyzed" and row.get("comparison_id") for row in expected):
        actual = [row for row in got if isinstance(row, dict) and row.get("status") == "analyzed"]
        if not actual:
            return "FAIL"
        return "PASS" if all(validate_output_row(row, COMPLETED_EXPERIMENT)[0] for row in actual) else "FAIL"
    if is_historical(kinds):
        metrics = json.loads(plan.get("decision_metrics_json") or "[]")
        refs = json.loads(plan.get("evidence_refs_json") or "[]")
        rationale = str(plan.get("rationale") or "")
        ok, _reason = explanation_is_substantive(
            str(request.get("question") or ""), rationale, evidence_refs=refs
        )
        return "PASS" if len(metrics) >= 2 and refs and ok else "FAIL"
    return "FAIL"
