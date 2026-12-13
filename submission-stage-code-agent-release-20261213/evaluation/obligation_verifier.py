"""Type-specific independent obligation verification.

The production contract is useful routing information, but it is not evidence
that an answer is complete. This module verifies each obligation against the
serialized plan and the raw findings available in state.
"""

from __future__ import annotations

import json
import re
from decimal import Decimal, InvalidOperation
from typing import Any

from evaluation.comparison_taxonomy import (
    COMPLETED_EXPERIMENT,
    COUNTERFACTUAL,
    PROPOSED_EXPERIMENT,
    VIDEO_SEGMENT,
    classify_comparison,
    is_historical,
    validate_output_row,
    validate_proposed_contract,
)
from evaluation.semantic import explanation_is_substantive, source_condition_is_addressed


_UNCERTAINTY_WORDS = re.compile(r"\b(pending|unavailable|uncertain|mature|settle|cutoff|unknown)\b", re.I)
_OFFICIAL_OUTPUT_FIELDS = {
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
}
_MEDIA_REQUEST_CUES = re.compile(
    r"\b(creative|copy|image|video|visual|opening|hook|frame|timestamp|headline|cta|"
    r"message|wording|scene|media)\b",
    re.I,
)


def _json_value(plan: dict[str, Any], field: str, default: Any) -> Any:
    value = plan.get(field)
    if value is None:
        return default
    try:
        return json.loads(value or "[]") if field.endswith("_json") else value
    except (TypeError, json.JSONDecodeError):
        return default


def _evidence_refs(plan: dict[str, Any]) -> list[str]:
    refs = _json_value(plan, "evidence_refs_json", [])
    if not isinstance(refs, list):
        return []
    return [str(row.get("source_id")) for row in refs if isinstance(row, dict) and row.get("source_id")]


def _observed_answer(plan: dict[str, Any], fields: tuple[str, ...]) -> str:
    observed = {field: plan.get(field) for field in fields if field in plan}
    return json.dumps(observed, sort_keys=True, default=str)


def _valid_allocations(plan: dict[str, Any], structural: dict[str, Any]) -> tuple[bool, list[str]]:
    allocations = _json_value(plan, "allocations_json", None)
    if not structural.get("passed") or not isinstance(allocations, list):
        return False, []
    valid = [row for row in allocations if isinstance(row, dict) and row.get("ad_variant_id") and row.get("scope")]
    return len(valid) == len(allocations), ["structural"]


def _metric_complete(state: dict[str, Any], plan: dict[str, Any]) -> tuple[bool, list[str], str]:
    metrics = _json_value(plan, "decision_metrics_json", [])
    if not isinstance(metrics, list) or not metrics:
        return False, [], "decision_metrics_json has no metric records"
    valid = [
        row
        for row in metrics
        if isinstance(row, dict)
        and isinstance(row.get("primary"), dict)
        and isinstance(row.get("secondary"), dict)
        and row["primary"].get("name")
        and row["primary"].get("status")
        and row["secondary"].get("name")
        and row["secondary"].get("status")
    ]
    if len(valid) != len(metrics):
        return False, [], "one or more metric records lack names or maturity status"
    calculations = [row for row in state.get("calculations") or [] if isinstance(row, dict)]
    refs = _evidence_refs(plan) + [str(row.get("calculation_id")) for row in calculations if row.get("calculation_id")]
    return True, list(dict.fromkeys(refs)), "metric records have primary and protected values with maturity"


def _creative_complete(state: dict[str, Any], plan: dict[str, Any]) -> tuple[bool, list[str], str]:
    observations = [
        row
        for row in state.get("creative") or []
        if isinstance(row, dict) and row.get("description") and row.get("path")
    ]
    output = _json_value(plan, "creative_recommendations_json", [])
    if not observations or not isinstance(output, list):
        return False, [], "no inspected media observation and grounded recommendation"
    described = [
        row for row in output if isinstance(row, dict) and row.get("proposed_change") and row.get("reference")
    ]
    if not described:
        return False, [], "creative output lacks a proposed change and media reference"
    for row in described:
        reference = str(row.get("reference"))
        if re.search(r"\b\d{1,2}(?:\.\d+)?s\b|\d{2}:\d{2}", reference) and not any(
            str(observation.get("timestamp_seconds")) in reference
            for observation in observations
            if observation.get("timestamp_seconds") is not None
        ):
            return False, [], "creative timestamp is not supported by an inspected media observation"
    return True, [f"media:{row['path']}" for row in observations], "inspected media observation supports a referenced recommendation"


def _creative_request_applies(item: dict[str, Any]) -> bool:
    """Distinguish a media request from a generic publication/eligibility ask."""

    source = str(item.get("source_text") or item.get("description") or "")
    return bool(_MEDIA_REQUEST_CUES.search(source))


def _historical_complete(state: dict[str, Any], plan: dict[str, Any], request: dict[str, Any]) -> tuple[bool, list[str], str]:
    metrics = _json_value(plan, "decision_metrics_json", [])
    refs = _evidence_refs(plan)
    rationale = str(plan.get("rationale") or "")
    if not isinstance(metrics, list) or len(metrics) < 2:
        return False, refs, "historical comparison needs metrics for both entities"
    if not refs:
        return False, [], "historical comparison has no supporting evidence references"
    if not re.search(r"\b(compare|versus|vs|while|lower|higher|better|worse|placement|ad_variant)\b", rationale, re.I):
        return False, refs, "rationale does not state the comparison implication"
    ok, reason = explanation_is_substantive(
        str(request.get("question") or ""), rationale, evidence_refs=refs
    )
    return ok, refs, "historical metric comparison is evidence-backed" if ok else reason


def _counterfactual_complete(state: dict[str, Any], plan: dict[str, Any], item: dict[str, Any]) -> tuple[bool, list[str], str]:
    calculations = [
        row
        for row in state.get("calculations") or []
        if isinstance(row, dict)
        and str(row.get("operation")) in {
            "counterfactual_one_additional_secondary_event",
            "counterfactual_one_outcome_reversed",
            "secondary_limit_tolerance",
        }
    ]
    refs = [str(row.get("calculation_id")) for row in calculations if row.get("calculation_id")]
    if not calculations:
        return False, [], "counterfactual calculation is missing"
    rationale = str(plan.get("rationale") or "")
    if not re.search(r"\b(hypothetical|additional|extra|stress|counterfactual|tolerate|allowed|uncertain)\b", rationale, re.I):
        return False, refs, "rationale does not interpret the hypothetical calculation"
    ok, reason = explanation_is_substantive(
        str(item.get("source_text") or ""), rationale, evidence_refs=refs + _evidence_refs(plan)
    )
    return ok, refs + _evidence_refs(plan), "counterfactual is calculation-backed and labelled hypothetical" if ok else reason


def _video_segment_complete(state: dict[str, Any], plan: dict[str, Any], item: dict[str, Any]) -> tuple[bool, list[str], str]:
    calculations = [
        row for row in state.get("calculations") or []
        if isinstance(row, dict) and row.get("operation") == "cta_clicks_per_100_playbacks"
    ]
    refs = [str(row.get("calculation_id")) for row in calculations if row.get("calculation_id")]
    if len(calculations) < 2:
        return False, refs, "video comparison needs segment calculations for both entities"
    rationale = str(plan.get("rationale") or "")
    if not re.search(r"\b(segment|playback|cta|opening|selector|comparison|observed)\b", rationale, re.I):
        return False, refs, "rationale does not interpret the inspected segment calculations"
    ok, reason = explanation_is_substantive(
        str(item.get("source_text") or ""), rationale, evidence_refs=refs
    )
    return ok, refs, "video segment calculations support the comparison" if ok else reason


def _comparison_complete(
    state: dict[str, Any],
    plan: dict[str, Any],
    item: dict[str, Any],
    kind: str,
) -> tuple[bool, list[str], str]:
    output = _json_value(plan, "comparisons_json", [])
    if not isinstance(output, list):
        return False, [], "comparisons_json is not an array"
    request = state.get("request") or {}
    records = state.get("comparisons") or []
    kinds = classify_comparison(str(request.get("question") or ""), records, item)
    if COUNTERFACTUAL in kinds and COMPLETED_EXPERIMENT not in kinds and PROPOSED_EXPERIMENT not in kinds:
        return _counterfactual_complete(state, plan, item)
    if VIDEO_SEGMENT in kinds and COMPLETED_EXPERIMENT not in kinds and PROPOSED_EXPERIMENT not in kinds:
        return _video_segment_complete(state, plan, item)
    if kind == "analyze_comparison" and is_historical(kinds) and COMPLETED_EXPERIMENT not in kinds:
        return _historical_complete(state, plan, request)
    target = PROPOSED_EXPERIMENT if kind == "propose_experiment" else COMPLETED_EXPERIMENT
    target_status = "proposed" if target == PROPOSED_EXPERIMENT else "analyzed"
    candidates = [row for row in output if isinstance(row, dict) and row.get("status") == target_status]
    if not candidates:
        return False, [], f"required {target} output is absent"
    refs: list[str] = []
    for row in candidates:
        valid, failures = validate_output_row(row, target)
        if target == PROPOSED_EXPERIMENT and valid:
            valid, typed_failures = validate_proposed_contract(row, request)
            failures.extend(typed_failures)
        if not valid:
            return False, refs, "; ".join(failures)
        if row.get("comparison_id"):
            refs.append(f"comparison:{row['comparison_id']}")
    if target == COMPLETED_EXPERIMENT:
        source_ids = {
            str(row.get("comparison_id"))
            for row in records
            if isinstance(row, dict) and row.get("comparison_id")
        }
        output_ids = {
            str(row.get("comparison_id"))
            for row in candidates
            if row.get("comparison_id")
        }
        if source_ids and not source_ids.issubset(output_ids):
            return False, refs, "completed comparison output omits a recorded comparison"
    return True, refs + _evidence_refs(plan), "comparison satisfies its type-specific contract"


def verify_obligation(
    item: dict[str, Any],
    state: dict[str, Any],
    structural: dict[str, Any],
    fields: tuple[str, ...],
) -> dict[str, Any]:
    kind = str(item.get("obligation_type") or "")
    plan = state.get("plan") or {}
    refs: list[str] = []
    reason = ""
    verified = False
    allocations_ok, allocation_refs = _valid_allocations(plan, structural)
    if kind in {"allocate_budget", "verify_eligibility"}:
        verified = allocations_ok
        refs.extend(allocation_refs)
        refs.extend(_evidence_refs(plan))
        reason = (
            "independent structural allocation validation passed"
            if verified
            else "allocation or structural validation failed"
        )
        if kind == "allocate_budget":
            try:
                has_unallocated = Decimal(str(plan.get("unallocated_budget_usd", "0"))) > 0
            except (InvalidOperation, TypeError):
                has_unallocated = True
            if has_unallocated and not re.search(
                r"\b(unallocated|remaining|left|reserve|not spend)\b",
                str(plan.get("rationale") or ""),
                re.I,
            ):
                verified = False
                reason = "unallocated budget is not explained"
        if kind == "verify_eligibility" and not _evidence_refs(plan):
            verified = False
            reason = "eligibility lacks source references"
    elif kind in {"compute_metric", "project_outcomes"}:
        verified, refs, reason = _metric_complete(state, plan)
    elif kind == "retrieve_evidence":
        refs = _evidence_refs(plan)
        verified = bool(refs)
        reason = "evidence references are serialized" if verified else "no evidence references were serialized"
    elif kind == "inspect_creative":
        if not _creative_request_applies(item):
            verified, refs, reason = True, [], "not applicable: source requests publication or eligibility, not media inspection"
        else:
            verified, refs, reason = _creative_complete(state, plan)
    elif kind in {"analyze_comparison", "propose_experiment"}:
        verified, refs, reason = _comparison_complete(state, plan, item, kind)
    elif kind == "resolve_financial_terms":
        refs = _evidence_refs(plan)
        has_term_call = any(call.get("purpose") == "signed_terms" for call in state.get("calls") or [])
        verified = bool(refs) and has_term_call
        reason = (
            "signed-term call and evidence references are present"
            if verified
            else "financial terms lack signed-term verification"
        )
    elif kind == "run_counterfactual":
        found = [
            row
            for row in state.get("calculations") or []
            if isinstance(row, dict) and "counterfactual" in str(row.get("operation", ""))
        ]
        refs = [str(row.get("calculation_id")) for row in found if row.get("calculation_id")]
        verified = bool(found)
        reason = (
            "independent counterfactual calculation is recorded"
            if verified
            else "counterfactual calculation is missing"
        )
    elif kind == "explain_uncertainty":
        rationale = str(plan.get("rationale") or "")
        refs = _evidence_refs(plan)
        semantic_ok, semantic_reason = explanation_is_substantive(
            str(item.get("source_text") or state.get("request", {}).get("question") or ""),
            rationale,
            evidence_refs=refs,
        )
        verified = (
            semantic_ok
            and bool(_UNCERTAINTY_WORDS.search(rationale))
            and bool(refs)
            and source_condition_is_addressed(str(item.get("source_text") or ""), rationale)
        )
        reason = (
            "evidence-backed uncertainty explanation is substantive"
            if verified
            else (
                semantic_reason
                if not semantic_ok
                else "rationale lacks an evidence-backed uncertainty condition"
            )
        )
    else:
        reason = f"no independent verifier exists for obligation type {kind!r}"
    output_fields = [
        field
        for field in item.get("expected_output_fields") or []
        if field in _OFFICIAL_OUTPUT_FIELDS
    ] or list(fields)
    if kind == "inspect_creative" and not _creative_request_applies(item):
        required = False
        status = "not_applicable"
    else:
        required = item.get("required", True)
        status = (
            "verified"
            if verified
            else (
                "failed"
                if structural.get("failures") and kind in {"allocate_budget", "verify_eligibility"}
                else "unresolved"
            )
        )
    if kind == "analyze_comparison" and not verified and "rationale" in reason:
        output_fields = ["rationale"]
    if kind == "analyze_comparison" and not verified and re.search(r"counterfactual|hypothetical", reason, re.I):
        output_fields = ["rationale"]
    answer = _observed_answer(plan, fields)
    return {
        "obligation_id": item.get("obligation_id"),
        "obligation_type": kind,
        "requirement_type": item.get("requirement_type") or kind,
        "status": status,
        "verification_status": status,
        "required": required,
        "source_text": item.get("source_text"),
        "supporting_request_text": item.get("supporting_request_text") or item.get("source_text"),
        "output_fields": output_fields,
        "calculation_dependencies": list(item.get("calculation_dependencies") or []),
        "verification_conditions": list(item.get("verification_conditions") or []),
        "observed_answer": answer,
        "verification_refs": list(dict.fromkeys(refs)),
        "failure_diagnostics": [] if verified else [reason],
        "targeted_repair_operation": item.get("targeted_repair_operation") or f"repair_{kind}",
        "reason": reason,
    }
