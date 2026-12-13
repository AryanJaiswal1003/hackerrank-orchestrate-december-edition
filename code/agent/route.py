"""Which tool runs next, preserving extracted obligations and obvious media asks."""

from __future__ import annotations

import re

_EVIDENCE = {
    "retrieve_evidence",
    "compute_metric",
    "allocate_budget",
    "verify_eligibility",
    "project_outcomes",
    "resolve_financial_terms",
    "run_counterfactual",
    "explain_uncertainty",
}


def next_tool(contract: dict, done: list[str], question: str = "") -> str:
    types = {item.get("obligation_type") for item in contract.get("obligations", [])}
    finished = set(done)
    needs_rollout = contract.get("allocation_mode") in {"continuous", "exclusive_block"}
    if "retrieve" not in finished and (types & _EVIDENCE or needs_rollout):
        return "retrieve"
    media_request = bool(
        re.search(
            r"\b(creative|copy|image|video|visual|opening|hook|frame|timestamp|headline|cta|"
            r"message|wording|scene|media|what should we keep visible)\b",
            str(question or ""),
            re.I,
        )
    )
    if ("inspect_creative" in types or "propose_experiment" in types or media_request) and "creative" not in finished:
        return "creative"
    if types & {"analyze_comparison", "propose_experiment"} and "experiment" not in finished:
        return "experiment"
    if "solve" not in finished:
        return "solve"
    if "evaluate" not in finished:
        return "evaluate"
    return "__end__"
