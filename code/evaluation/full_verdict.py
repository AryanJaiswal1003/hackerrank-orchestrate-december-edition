"""Independent verdict construction for a complete agent-backed run.

This scorer does not compare against worked sample answers. It consumes the
agent's serialized candidate, the archive-backed structural verification, and
the independent obligation audit produced by the graph. Missing material
obligations remain visible as PARTIAL or FAIL; they are never converted into a
PASS because a field happens to be populated.
"""

from __future__ import annotations

from typing import Any


_DECISION_CRITICAL = {
    "allocate_budget",
    "verify_eligibility",
    "compute_metric",
    "project_outcomes",
    "resolve_financial_terms",
    "run_counterfactual",
}
_EVIDENCE_TYPES = {
    "retrieve_evidence",
    "verify_eligibility",
    "inspect_creative",
    "analyze_comparison",
    "propose_experiment",
    "explain_uncertainty",
}
_NUMERIC_TYPES = {
    "allocate_budget",
    "verify_eligibility",
    "compute_metric",
    "project_outcomes",
    "resolve_financial_terms",
    "run_counterfactual",
}
_CREATIVE_TYPES = {"inspect_creative"}
_COMPARISON_TYPES = {"analyze_comparison", "propose_experiment"}
EVALUATOR_VERSION = "evaluator-v3"


def _required(obligations: list[dict[str, Any]], types: set[str] | None = None) -> list[dict[str, Any]]:
    return [
        row
        for row in obligations
        if row.get("required", True)
        and (types is None or row.get("obligation_type") in types)
    ]


def _facet(obligations: list[dict[str, Any]], types: set[str]) -> str:
    relevant = _required(obligations, types)
    if not relevant:
        return "NOT_APPLICABLE"
    if any(row.get("status") == "failed" for row in relevant):
        return "FAIL"
    if any(row.get("status") == "unresolved" for row in relevant):
        return "PARTIAL"
    if all(row.get("status") in {"verified", "not_applicable"} for row in relevant):
        return "PASS"
    return "UNKNOWN"


def verdict_for_state(state: dict[str, Any], *, case_id: str | None = None) -> dict[str, Any]:
    case = case_id or (state.get("request") or {}).get("case_id")
    if state.get("error"):
        return {
            "evaluator_version": EVALUATOR_VERSION,
            "case_id": case,
            "overall": "ERROR",
            "structural": "ERROR",
            "semantic_completeness": "ERROR",
            "decision_quality": "ERROR",
            "critical_failures": [str(state.get("error"))],
            "unresolved_material_obligations": 0,
            "obligations": [],
            "execution_steps": [],
        }
    verification = state.get("verification") or {}
    obligations = [row for row in state.get("obligation_results") or [] if isinstance(row, dict)]
    required = _required(obligations)
    unresolved = [
        row for row in required
        if row.get("status") in {"failed", "unresolved"}
    ]
    structural = "PASS" if verification.get("passed") else "FAIL"
    critical_failures = [str(item) for item in verification.get("failures") or []]
    critical_failures.extend(
        f"{row.get('obligation_id')}: {row.get('reason') or '; '.join(row.get('failure_diagnostics') or [])}"
        for row in unresolved
        if row.get("obligation_type") in _DECISION_CRITICAL
    )
    if structural == "FAIL":
        overall = "FAIL"
    elif any(row.get("obligation_type") in _DECISION_CRITICAL for row in unresolved):
        overall = "FAIL"
    elif unresolved:
        overall = "PARTIAL"
    else:
        overall = "PASS"
    if overall == "PASS":
        decision_quality = "PASS"
    elif overall == "FAIL":
        decision_quality = "FAIL"
    else:
        decision_quality = "PARTIAL"
    references = sorted({
        str(ref)
        for row in obligations
        for ref in row.get("verification_refs") or []
        if ref
    })
    compact_obligations = [
        {
            "obligation_id": row.get("obligation_id"),
            "obligation_type": row.get("obligation_type"),
            "status": row.get("status"),
            "required": row.get("required", True),
            "reason": row.get("reason"),
            "verification_refs": row.get("verification_refs") or [],
            "failure_diagnostics": row.get("failure_diagnostics") or [],
        }
        for row in obligations
    ]
    return {
        "evaluator_version": EVALUATOR_VERSION,
        "case_id": case,
        "overall": overall,
        "structural": structural,
        "source_evidence": _facet(obligations, _EVIDENCE_TYPES),
        "temporal_validity": structural,
        "semantic_completeness": "PASS" if not unresolved else "PARTIAL",
        "numerical_correctness": _facet(obligations, _NUMERIC_TYPES),
        "eligibility": _facet(obligations, {"verify_eligibility"}),
        "budget_reconciliation": structural,
        "financial_terms": _facet(obligations, {"resolve_financial_terms"}),
        "protected_metrics": _facet(obligations, {"verify_eligibility", "compute_metric", "run_counterfactual"}),
        "creative_grounding": _facet(obligations, _CREATIVE_TYPES),
        "comparison_validity": _facet(obligations, _COMPARISON_TYPES),
        "decision_quality": decision_quality,
        "unresolved_material_obligations": len(unresolved),
        "verified_obligations": sum(row.get("status") == "verified" for row in obligations),
        "not_applicable_obligations": sum(
            not row.get("required", True) or row.get("status") == "not_applicable"
            for row in obligations
        ),
        "critical_failures": critical_failures,
        "verification_refs": references,
        "execution_steps": state.get("done") or [],
        "obligations": compact_obligations,
    }
