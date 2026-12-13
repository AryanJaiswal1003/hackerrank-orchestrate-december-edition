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
_NUMERIC_TERM_CUES = re.compile(
    r"(?:signed\s+(?:contribution|unit\s+contribution|block\s+price)|"
    r"unit\s+contribution|block\s+price|numeric\s+(?:financial|account)\s+term)",
    re.I,
)


def _numeric_financial_requirement(
    item: dict[str, Any],
    request: dict[str, Any],
    account_terms: list[dict[str, Any]] | None = None,
) -> bool:
    requirement_type = str(item.get("requirement_type") or "").casefold()
    if requirement_type in {"numeric_financial_term", "signed_contribution", "unit_contribution", "block_price"}:
        return True
    if any(
        isinstance(row, dict) and row.get("classification") == "numeric_financial_term"
        for row in account_terms or []
    ):
        return True
    text = " ".join(
        str(item.get(key) or "")
        for key in ("source_text", "description", "supporting_request_text")
    )
    text = f"{text} {request.get('question') or ''}"
    return bool(
        _NUMERIC_TERM_CUES.search(text)
        and (
            re.search(r"\$\s*\d|\b\d+(?:\.\d+)?\s*(?:usd|dollars?|per\s+month)", text, re.I)
            or re.search(r"\b(signed|contractual)\b", text, re.I)
        )
    )


def _brief_retrieved(state: dict[str, Any], request: dict[str, Any]) -> tuple[bool, list[str]]:
    brief = state.get("brief") or {}
    expected = f"campaign_brief:{request.get('campaign_id')}"
    calls = [row for row in state.get("calls") or [] if isinstance(row, dict)]
    call = next(
        (
            row for row in calls
            if row.get("purpose") == "campaign_brief"
            and row.get("status") == "success"
            and row.get("source_id") == expected
        ),
        None,
    )
    valid = bool(
        call
        and brief.get("campaign_id") == request.get("campaign_id")
        and brief.get("source_id") == expected
        and brief.get("text")
        and brief.get("path")
        and brief.get("context")
    )
    return valid, [expected, str(brief.get("path"))] if valid else []


def _qualitative_account_terms_complete(
    item: dict[str, Any],
    state: dict[str, Any],
    plan: dict[str, Any],
) -> tuple[bool, list[str], str]:
    terms = [row for row in state.get("account_terms") or [] if isinstance(row, dict)]
    refs = _evidence_refs(plan)
    referenced = [row for row in terms if str(row.get("source_id")) in refs]
    rationale = str(plan.get("rationale") or "")
    has_account_language = bool(re.search(r"\b(account|term|offer|approved|package|rate[- ]?card|unpriced|condition|plan|contract|signed)\b", rationale, re.I))
    has_status = bool(re.search(r"\b(pending|qualitative|unpriced|approved|condition|not numeric|no signed|unavailable)\b", rationale, re.I))
    source_text = str(item.get("source_text") or "")
    request_text = str(state.get("request", {}).get("question") or "")
    meaningful_source = bool(re.search(r"\b(account\s+terms?|offer|approved|package|destination|cta|restriction|signed\s+(?:media\s+)?plan|signed\s+quote|contract|financial\s+term)\b", f"{source_text} {request_text}", re.I))
    meaningful = meaningful_source or bool(
        terms
        and re.search(r"\b(commit|budget|booking|reserve|fund)\b", f"{source_text} {request_text}", re.I)
    )
    brief_source = f"campaign_brief:{state.get('request', {}).get('campaign_id')}"
    brief_referenced = brief_source in refs and bool((state.get("brief") or {}).get("text"))
    if not meaningful and not terms:
        return True, [], "not applicable: no numeric or qualitative account condition was requested"
    if meaningful and (referenced or brief_referenced) and has_account_language and has_status:
        refs_out = [str(row["source_id"]) for row in referenced]
        if brief_referenced:
            refs_out.append(brief_source)
        return True, list(dict.fromkeys(refs_out)), "qualitative account conditions were retrieved and documented; no numeric signed term was inferred"
    return False, [str(row["source_id"]) for row in referenced], "qualitative account conditions lack both source-backed references and an explicit status explanation"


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


def _known_evidence(state: dict[str, Any]) -> set[str]:
    known = {str(value) for value in state.get("evidence_catalog") or [] if value}
    for row in state.get("comparisons") or []:
        if not isinstance(row, dict):
            continue
        if row.get("comparison_id"):
            known.add(str(row["comparison_id"]))
        known.update(str(value) for value in row.get("evidence_refs") or [] if value)
    for row in state.get("calculations") or []:
        if not isinstance(row, dict):
            continue
        if row.get("calculation_id"):
            known.add(str(row["calculation_id"]))
        known.update(str(value) for value in row.get("source_ids") or [] if value)
    for row in state.get("creative") or []:
        if isinstance(row, dict) and row.get("path"):
            known.add(str(row["path"]))
    return known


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
        if row.get("ad_variant_id") and str(row.get("ad_variant_id")) not in {str(item.get("ad_id")) for item in observations}:
            return False, [], "creative recommendation cites an uninspected ad"
        reference = str(row.get("reference"))
        if not any(str(observation.get("path")) in reference for observation in observations):
            return False, [], "creative recommendation cites an uninspected media path"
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
    if not re.search(
        r"\b(compare|comparison|versus|vs|while|lower|higher|better|worse|equal|winner|"
        r"placement|ad_variant|observational|causal|does not establish)\b",
        rationale,
        re.I,
    ):
        return False, refs, "rationale does not state the comparison implication"
    ok, reason = explanation_is_substantive(
        str(request.get("question") or ""), rationale, evidence_refs=refs
    )
    return ok, refs, "historical metric comparison is evidence-backed" if ok else reason


def _counterfactual_complete(state: dict[str, Any], plan: dict[str, Any], item: dict[str, Any]) -> tuple[bool, list[str], str]:
    source_text = str(item.get("source_text") or state.get("request", {}).get("question") or "")
    needs_block_projection = bool(re.search(r"\b(additional\s+spend|next\s+\$|next\s+dollar|one\s+more\s+block|marginal|whole\s+block)\b", source_text, re.I))
    needs_secondary_change = bool(re.search(r"\b(additional|extra|one\s+more|second)\b.{0,45}\b(return|failure|rejection|substitution|uninstall|rate|reviewed\s+sample)\b", source_text, re.I))
    calculations = [
        row
        for row in state.get("calculations") or []
        if isinstance(row, dict)
        and str(row.get("operation")) in {
            "counterfactual_one_additional_secondary_event",
            "counterfactual_one_outcome_reversed",
            "secondary_limit_tolerance",
            "counterfactual_whole_block_projection",
        }
        and (
            not needs_block_projection
            or str(row.get("operation")) in {"counterfactual_whole_block_projection", "counterfactual_one_outcome_reversed"}
        )
        and (
            not needs_secondary_change
            or str(row.get("operation")) in {"counterfactual_one_additional_secondary_event", "secondary_limit_tolerance"}
        )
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
    if kind == "analyze_comparison" and is_historical(kinds) and COMPLETED_EXPERIMENT not in kinds and PROPOSED_EXPERIMENT not in kinds:
        return _historical_complete(state, plan, request)
    target = (
        PROPOSED_EXPERIMENT
        if kind == "propose_experiment"
        or (PROPOSED_EXPERIMENT in kinds and COMPLETED_EXPERIMENT not in kinds)
        else COMPLETED_EXPERIMENT
    )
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
            source = next(
                (
                    item
                    for item in records
                    if isinstance(item, dict) and str(item.get("comparison_id")) == str(row["comparison_id"])
                ),
                None,
            )
            if source is None:
                return False, refs, "comparison output cites an unavailable comparison ID"
            source_arms = {str(value) for value in source.get("arms") or [] if value}
            output_arms = {str(value) for value in row.get("arms") or [] if value}
            if source_arms and output_arms != source_arms:
                return False, refs, "comparison output arms do not match recorded assignment"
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
        known = _known_evidence(state)
        fabricated = sorted(ref for ref in refs if known and ref not in known)
        brief_ok, brief_refs = _brief_retrieved(state, state.get("request") or {})
        verified = bool(refs) and not fabricated and brief_ok
        refs.extend(brief_refs)
        reason = (
            "evidence references are serialized and source-backed; applicable campaign brief was retrieved and used"
            if verified
            else (
                f"evidence references are not in the retrieved source catalog: {fabricated}"
                if fabricated
                else "applicable campaign brief was not retrieved before semantic extraction"
                if not brief_ok
                else "no evidence references were serialized"
            )
        )
    elif kind == "inspect_creative":
        if not _creative_request_applies(item):
            verified, refs, reason = True, [], "not applicable: source requests publication or eligibility, not media inspection"
        else:
            verified, refs, reason = _creative_complete(state, plan)
    elif kind in {"analyze_comparison", "propose_experiment"}:
        verified, refs, reason = _comparison_complete(state, plan, item, kind)
    elif kind == "resolve_financial_terms":
        refs = _evidence_refs(plan)
        request = state.get("request") or {}
        if _numeric_financial_requirement(item, request, state.get("account_terms")):
            term_calls = [call for call in state.get("calls") or [] if call.get("purpose") == "signed_terms"]
            has_valid_terms = any(
                int(call.get("validated_terms_count") or 0) > 0
                and any(
                    isinstance(record, dict) and record.get("source_text")
                    for record in call.get("term_records") or []
                )
                for call in term_calls
            )
            verified = bool(refs) and has_valid_terms
            reason = (
                "validated signed-term records and evidence references are present"
                if verified
                else "numeric financial terms lack signed-term verification"
            )
        else:
            verified, refs, reason = _qualitative_account_terms_complete(item, state, plan)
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
        context = bool(
            re.search(
                r"\b(pending|unavailable|uncertain|hypothetical|proposed|observational|"
                r"not causal|not settled|unsettled|future)\b",
                rationale,
                re.I,
            )
        )
        condition = bool(
            re.search(
                r"\b(would require|would change|switch|until|after|if|once|condition|"
                r"settle|settled|review)\b",
                rationale,
                re.I,
            )
        )
        verified = (
            semantic_ok
            and bool(_UNCERTAINTY_WORDS.search(rationale))
            and context
            and condition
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
    if kind == "resolve_financial_terms" and not _numeric_financial_requirement(
        item,
        state.get("request") or {},
        state.get("account_terms"),
    ):
        # A qualitative account-condition obligation needs a sourced
        # explanation, not a fabricated numeric metric or a reallocation.
        # Preserve an already serialized source reference even when the
        # qualitative explanation is incomplete.  The missing repair is then
        # narrative-only; requiring evidence_refs_json again would incorrectly
        # promote a non-numeric account condition to a decision-state replan.
        serialized_refs = _evidence_refs(plan)
        output_fields = ["rationale"] if refs or serialized_refs else ["rationale", "evidence_refs_json"]
    if kind == "inspect_creative" and not _creative_request_applies(item):
        required = False
        status = "not_applicable"
    elif kind == "resolve_financial_terms" and reason.startswith("not applicable:"):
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
