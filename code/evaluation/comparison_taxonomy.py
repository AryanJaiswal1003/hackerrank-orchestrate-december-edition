"""Semantic comparison taxonomy and output validation.

The taxonomy is deliberately independent of case IDs and worked outputs.  It
allows an observational comparison to be supported by metrics and rationale
while reserving arm-identity requirements for actual controlled experiments.
"""

from __future__ import annotations

import re
from typing import Any


HISTORICAL_PLACEMENT = "historical_placement"
ADVERTISEMENT_PERFORMANCE = "advertisement_performance"
FUNNEL_STAGE = "funnel_stage"
VIDEO_SEGMENT = "video_segment"
COUNTERFACTUAL = "counterfactual"
PEER_BENCHMARK = "peer_benchmark"
COMPLETED_EXPERIMENT = "completed_experiment"
PROPOSED_EXPERIMENT = "proposed_experiment"

OFFICIAL_STATUSES = {"analyzed", "proposed"}

_VIDEO = re.compile(r"\b(video|opening|hook|segment|playback|cta|timestamp|second)\b", re.I)
_COUNTERFACTUAL = re.compile(
    r"\b(one more|one additional|additional\s+(?:return|failure|rejection|substitution|event)|"
    r"second\s+(?:return|failure|rejection|substitution|event)|stress[- ]?test|counterfactual|"
    r"what would change|tolerate)\b",
    re.I,
)
_PEER = re.compile(r"\b(peer|benchmark|similar|other market|industry)\b", re.I)
_PROPOSED = re.compile(
    r"\b(propose|proposed|recommend|future|follow[- ]?up|sketch|design|"
    r"test next|what should we test|a/b test|ab test)\b",
    re.I,
)
_EXPERIMENT_CONTEXT = re.compile(
    r"\b(experiment|comparison|holdout|variant|arm|a/b|ab test)\b|"
    r"(?<![-\w])test(?![-\w])",
    re.I,
)
_COMPLETED = re.compile(
    r"(?:\b(?:completed|recorded|ran|was tested)\b.{0,45}\b(?:experiment|test(?![-\w])|comparison|"
    r"holdout|variant|arm|a/b|ab test)\b)|"
    r"(?:\b(?:experiment|test(?![-\w])|comparison|holdout|variant|arm|a/b|ab test)\b.{0,45}\b"
    r"(?:completed|recorded|ran|was tested|results|showed)\b)",
    re.I,
)
_HISTORICAL = re.compile(r"\b(historical|past|previous|both ads|both placements|each placement|route)\b", re.I)
_FUNNEL = re.compile(r"\b(funnel|stage|click|install|signup|order|purchase|conversion|retention|uninstall)\b", re.I)


def classify_comparison(
    question: str,
    records: list[dict[str, Any]] | None = None,
    obligation: dict[str, Any] | None = None,
) -> list[str]:
    """Return applicable comparison kinds in evidence-first priority order."""

    obligation_text = " ".join(
        str(value or "")
        for value in ((obligation or {}).get("description"), (obligation or {}).get("source_text"))
    ).strip()
    # A request can contain several independent asks. Use the obligation's
    # own wording for type-specific signals so a future-test clause does not
    # turn a separate historical-comparison obligation into a proposal.
    text = obligation_text or str(question or "")
    records = records or []
    kinds: list[str] = []
    if _PROPOSED.search(text):
        kinds.append(PROPOSED_EXPERIMENT)
    explicit_completed = bool(_COMPLETED.search(text))
    recorded_experiment = any(
        isinstance(row, dict)
        and row.get("status") == "analyzed"
        and row.get("comparison_id")
        for row in records
    )
    if explicit_completed or (recorded_experiment and _EXPERIMENT_CONTEXT.search(text)):
        kinds.append(COMPLETED_EXPERIMENT)
    if _COUNTERFACTUAL.search(text):
        kinds.append(COUNTERFACTUAL)
    if _PEER.search(text):
        kinds.append(PEER_BENCHMARK)
    if _VIDEO.search(text):
        kinds.append(VIDEO_SEGMENT)
    if _FUNNEL.search(text):
        kinds.append(FUNNEL_STAGE)
    if not kinds:
        kinds.append(HISTORICAL_PLACEMENT)
    if "compare" in text.lower() and ADVERTISEMENT_PERFORMANCE not in kinds and not any(
        kind in kinds for kind in (COMPLETED_EXPERIMENT, PROPOSED_EXPERIMENT, VIDEO_SEGMENT, COUNTERFACTUAL, PEER_BENCHMARK)
    ):
        kinds.append(ADVERTISEMENT_PERFORMANCE)
    return list(dict.fromkeys(kinds))


def is_historical(kinds: list[str]) -> bool:
    return any(kind in kinds for kind in (HISTORICAL_PLACEMENT, ADVERTISEMENT_PERFORMANCE, FUNNEL_STAGE, VIDEO_SEGMENT, PEER_BENCHMARK)) and not any(
        kind in kinds for kind in (COMPLETED_EXPERIMENT, PROPOSED_EXPERIMENT)
    )


def validate_output_row(row: dict[str, Any], kind: str) -> tuple[bool, list[str]]:
    """Validate substantive shape for one official output comparison row."""

    failures: list[str] = []
    if not isinstance(row, dict):
        return False, ["comparison row is not an object"]
    status = row.get("status")
    if status not in OFFICIAL_STATUSES:
        failures.append("comparison status is not an official value")
    arms = row.get("arms")
    if not isinstance(arms, list) or len(arms) < 2 or len({str(arm) for arm in arms}) < 2:
        failures.append("comparison needs at least two distinct arms")
    if not isinstance(row.get("varied"), list) or not row.get("varied"):
        failures.append("comparison does not identify changed factors")
    if not isinstance(row.get("held_fixed"), list) or not row.get("held_fixed"):
        failures.append("comparison does not identify held-fixed factors")
    if kind == COMPLETED_EXPERIMENT:
        if status != "analyzed":
            failures.append("completed experiment is not marked analyzed")
        if not row.get("comparison_id"):
            failures.append("completed experiment lacks recorded comparison ID")
        if not str(row.get("finding") or "").strip():
            failures.append("completed experiment lacks a finding")
        primary_results = row.get("primary_results")
        secondary_results = row.get("secondary_results")
        if not isinstance(primary_results, list) or len(primary_results) < 2:
            failures.append("completed experiment lacks primary metrics for both arms")
        if not isinstance(secondary_results, list) or len(secondary_results) < 2:
            failures.append("completed experiment lacks secondary metrics for both arms")
        for result in [*(primary_results or []), *(secondary_results or [])]:
            if not isinstance(result, dict) or not result.get("arm_id"):
                failures.append("completed experiment arm metric lacks arm identity")
                break
            if not result.get("status") or not result.get("maturity"):
                failures.append("completed experiment arm metric lacks maturity status")
                break
    if kind == PROPOSED_EXPERIMENT:
        if status != "proposed":
            failures.append("proposed experiment is not marked proposed")
        if row.get("comparison_id") is not None:
            failures.append("proposed experiment must use a null comparison ID")
        decision_rule = str(row.get("decision_rule") or "")
        if not re.search(r"\b(switch|choose|keep|adopt|continue|stop)\b", decision_rule, re.I):
            failures.append("proposed experiment lacks an actionable switching rule")
    return not failures, failures


def validate_proposed_contract(row: dict[str, Any], request: dict[str, Any]) -> tuple[bool, list[str]]:
    """Check the typed fields needed for a usable proposed test."""

    failures: list[str] = []
    rule = str(row.get("decision_rule") or "")
    primary = str(row.get("primary_metric") or request.get("objective") or "")
    protected = str(row.get("protected_metric") or request.get("secondary_metric") or "")
    if not primary or primary.lower() not in rule.lower() and not row.get("primary_condition"):
        failures.append("proposed test does not state the primary metric or condition")
    if not protected or protected.lower() not in rule.lower() and not row.get("protected_condition"):
        failures.append("proposed test does not state the protected metric or condition")
    if row.get("changed_factors") is not None and not row.get("changed_factors"):
        failures.append("typed proposed contract has no changed factors")
    if row.get("held_fixed_factors") is not None and not row.get("held_fixed_factors"):
        failures.append("typed proposed contract has no held-fixed factors")
    question = str(request.get("question") or "")
    asks_price = bool(re.search(r"\$|price|fee|cost of (both|each) arm", question, re.I))
    if asks_price:
        for field in ("estimated_cost_usd", "available_for_test_usd", "fits_budget"):
            if row.get(field) is None:
                failures.append(f"priced test lacks {field}")
    asks_deadline = bool(re.search(r"deadline|by [A-Z][a-z]+ \d|by the end|result in time", question, re.I))
    if asks_deadline and row.get("fits_deadline") is None:
        failures.append("time-bound test lacks fits_deadline")
    return not failures, failures
