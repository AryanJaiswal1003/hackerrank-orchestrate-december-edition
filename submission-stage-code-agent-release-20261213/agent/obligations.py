"""Mark obligations from what the run actually produced. A constraint does not have to be repeated in the rationale."""

from __future__ import annotations

import json


def mode_honored(mode: str, allocation_count: int, structural_passed: bool) -> bool:
    if not structural_passed:
        return False
    if mode == "exclusive_block":
        return allocation_count <= 1
    if mode == "analysis_only":
        return allocation_count == 0
    if mode == "continuous":
        return True
    return False


def settle_obligations(state: dict, structural: dict) -> list[dict]:
    contract = state.get("contract") or {}
    plan = state.get("plan") or {}
    try:
        allocations = json.loads(plan.get("allocations_json") or "[]")
    except json.JSONDecodeError:
        allocations = []
    honored = mode_honored(contract.get("allocation_mode", ""), len(allocations), bool(structural.get("passed")))
    creative = [row for row in state.get("creative") or [] if row.get("description")]
    comparisons = state.get("comparisons") or []
    analyzed = [row for row in comparisons if row.get("status") == "analyzed"]
    proposed = [row for row in comparisons if row.get("status") == "proposed"]
    results = []
    for item in contract.get("obligations") or []:
        kind = item.get("obligation_type")
        status = "unresolved"
        if kind in {"allocate_budget", "verify_eligibility", "resolve_financial_terms", "project_outcomes", "compute_metric"} and honored:
            status = "verified"
        elif kind == "inspect_creative":
            status = "verified" if creative else "failed"
        elif kind == "analyze_comparison":
            status = "verified" if analyzed else "failed"
        elif kind == "propose_experiment":
            status = "verified" if proposed else "failed"
        elif kind in {"retrieve_evidence", "explain_uncertainty", "run_counterfactual"} and structural.get("passed"):
            status = "satisfied"
        results.append(
            {
                "obligation_id": item.get("obligation_id"),
                "status": status,
                "source_text": item.get("source_text"),
            }
        )
    for gap in state.get("gaps") or []:
        if not isinstance(gap, dict):
            continue
        status = "unresolved"
        if gap.get("category") == "constraint" and honored:
            status = "verified"
        results.append(
            {
                "obligation_id": "gap",
                "status": status,
                "source_text": gap.get("source_text"),
                "category": gap.get("category", "explanation"),
            }
        )
    return results
