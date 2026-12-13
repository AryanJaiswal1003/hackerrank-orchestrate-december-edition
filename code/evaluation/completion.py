"""Independent completion audit for campaign decisions.

The audit reads the original request, contract, raw tool findings, and
serialized candidate. It intentionally does not trust ``obligation_results``
because those are production-agent claims. It checks substantive content and
returns a repair directive that names only incomplete output fields while
protecting independently verified allocations and calculations.
"""

from __future__ import annotations

import json
import re
from decimal import Decimal, InvalidOperation
from typing import Any

from pydantic import BaseModel, ConfigDict

from evaluation.obligation_verifier import verify_obligation
from evaluation.semantic import source_condition_is_addressed


OUTPUT_FIELDS: dict[str, tuple[str, ...]] = {
    "allocate_budget": ("allocations_json", "unallocated_budget_usd", "rationale"),
    "verify_eligibility": ("allocations_json", "decision_metrics_json", "evidence_refs_json"),
    "resolve_financial_terms": ("decision_metrics_json", "rationale", "evidence_refs_json"),
    "project_outcomes": ("decision_metrics_json", "rationale"),
    "compute_metric": ("decision_metrics_json",),
    "retrieve_evidence": ("evidence_refs_json",),
    "inspect_creative": ("creative_recommendations_json",),
    "analyze_comparison": ("comparisons_json",),
    "propose_experiment": ("comparisons_json",),
    "run_counterfactual": ("rationale", "decision_metrics_json"),
    "explain_uncertainty": ("rationale",),
}

PRESERVED_FIELDS = (
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
)

_UNCERTAINTY_WORDS = re.compile(r"\b(pending|unavailable|uncertain|mature|settle|cutoff)\b", re.I)
REPAIRABLE_FIELDS = {"creative_recommendations_json", "comparisons_json", "rationale"}
DECISION_FIELDS = {
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "evidence_refs_json",
}
_DECISION_FAILURE_WORDS = re.compile(
    r"\b(budget|allocation|eligib|metric|financial|term|portfolio|cap|secondary|outcome|"
    r"constraint|infeasible|unsupported|source|temporal|settlement|objective|placement|creative_cta|cta)\b",
    re.I,
)


class CompletionPatch(BaseModel):
    """Model output permitted during bounded repair.

    Deliberately excludes allocations, budgets, metrics, and evidence refs.
    """

    model_config = ConfigDict(extra="forbid")

    creative_recommendations: list[dict[str, Any]] | None = None
    comparisons: list[dict[str, Any]] | None = None
    rationale_addendum: str | None = None


def output_fields_for(obligation_type: str) -> tuple[str, ...]:
    return OUTPUT_FIELDS.get(obligation_type, ("rationale",))


def _json_value(plan: dict[str, Any], field: str, default: Any) -> Any:
    value = plan.get(field)
    if value is None:
        return default
    if field.endswith("_json"):
        try:
            return json.loads(value or "[]")
        except (TypeError, json.JSONDecodeError):
            return default
    return value


def _evidence_refs(plan: dict[str, Any]) -> list[str]:
    refs = _json_value(plan, "evidence_refs_json", [])
    if not isinstance(refs, list):
        return []
    return [str(row.get("source_id")) for row in refs if isinstance(row, dict) and row.get("source_id")]


def _valid_allocations(plan: dict[str, Any], structural: dict[str, Any]) -> tuple[bool, list[str]]:
    allocations = _json_value(plan, "allocations_json", None)
    if not structural.get("passed") or not isinstance(allocations, list):
        return False, []
    valid = [row for row in allocations if isinstance(row, dict) and row.get("ad_variant_id") and row.get("scope")]
    return len(valid) == len(allocations), ["structural"]


def _creative_complete(state: dict[str, Any], plan: dict[str, Any]) -> tuple[bool, list[str], str]:
    observations = [row for row in state.get("creative") or [] if isinstance(row, dict)]
    output = _json_value(plan, "creative_recommendations_json", [])
    if not observations or not isinstance(output, list):
        return False, [], "no inspected media observation and grounded recommendation"
    observed = [row for row in observations if row.get("description") and row.get("path")]
    described = [row for row in output if row.get("proposed_change") and row.get("reference")]
    if not observed or not described:
        return False, [], "creative content lacks an observation, proposed change, or reference"
    return True, [f"media:{row['path']}" for row in observed], "actual media observation and referenced recommendation present"


def _comparison_complete(state: dict[str, Any], plan: dict[str, Any], kind: str) -> tuple[bool, list[str], str]:
    output = _json_value(plan, "comparisons_json", [])
    if not isinstance(output, list):
        return False, [], "comparisons_json is not an array"
    status = "analyzed" if kind == "analyze_comparison" else "proposed"
    candidates = [row for row in output if isinstance(row, dict) and row.get("status") == status]
    if not candidates:
        return False, [], "required comparison status is absent"
    for row in candidates:
        if not isinstance(row.get("arms"), list) or len(row["arms"]) < 2:
            return False, [], "comparison does not define meaningful arms"
        if not row.get("varied") or not row.get("held_fixed"):
            return False, [], "comparison does not identify changed and held-fixed factors"
        if kind == "analyze_comparison" and not row.get("finding"):
            return False, [], "completed comparison lacks a substantive finding"
        if kind == "propose_experiment" and not row.get("decision_rule"):
            return False, [], "proposed experiment lacks an actionable switching rule"
    refs = [f"comparison:{row.get('comparison_id')}" for row in candidates if row.get("comparison_id")]
    return True, refs, "comparison structure and decision implication present"


def _metric_complete(state: dict[str, Any], plan: dict[str, Any]) -> tuple[bool, list[str], str]:
    metrics = _json_value(plan, "decision_metrics_json", [])
    calculations = [row for row in state.get("calculations") or [] if isinstance(row, dict)]
    if not isinstance(metrics, list) or not metrics:
        return False, [], "decision_metrics_json has no metric records"
    valid = [
        row for row in metrics
        if isinstance(row, dict)
        and isinstance(row.get("primary"), dict)
        and isinstance(row.get("secondary"), dict)
        and row["primary"].get("status")
        and row["secondary"].get("status")
    ]
    if len(valid) != len(metrics):
        return False, [], "one or more metric records lack primary/secondary status"
    refs = _evidence_refs(plan) + [str(row.get("calculation_id")) for row in calculations if row.get("calculation_id")]
    return True, list(dict.fromkeys(refs)), "metric records and calculation references present"


def _check_obligation(item: dict[str, Any], state: dict[str, Any], structural: dict[str, Any]) -> dict[str, Any]:
    return verify_obligation(
        item,
        state,
        structural,
        output_fields_for(str(item.get("obligation_type") or "")),
    )


def audit_completion(state: dict[str, Any], structural: dict[str, Any]) -> dict[str, Any]:
    """Independently audit every contract obligation and the candidate fields."""

    request = state.get("request") or {}
    contract = state.get("contract") or {}
    required_request_fields = {"case_id", "campaign_id", "question", "as_of", "budget_usd", "objective"}
    context_complete = required_request_fields.issubset(request)
    obligations = [_check_obligation(item, state, structural) for item in contract.get("obligations") or []]
    for gap in state.get("gaps") or []:
        if isinstance(gap, dict):
            rationale = str((state.get("plan") or {}).get("rationale") or "")
            source = gap.get("source_text") or ""
            addressed = bool(source) and source_condition_is_addressed(source, rationale)
            obligations.append({
                "obligation_id": "gap",
                "obligation_type": "unresolved_gap",
                "status": "verified" if addressed or gap.get("category") == "constraint" else "unresolved",
                "required": gap.get("category", "explanation") != "constraint",
                "source_text": source,
                "output_fields": ["rationale"],
                "verification_refs": [],
                "reason": "explanation semantically addresses the requested condition" if addressed else (gap.get("omitted_requirement") or "completeness gap remains"),
                "category": gap.get("category", "explanation"),
            })
    incomplete = [row for row in obligations if row["required"] and row["status"] in {"failed", "unresolved"}]
    missing_content = [
        {
            "obligation_id": row["obligation_id"],
            "obligation_type": row.get("obligation_type"),
            "output_fields": row["output_fields"],
            "source_text": row.get("source_text"),
            "reason": row["reason"],
        }
        for row in incomplete
    ]
    result = {
        "passed": context_complete and not incomplete,
        "context_complete": context_complete,
        "structural_passed": bool(structural.get("passed")),
        "obligations": obligations,
        "missing_content": missing_content,
        "repairable_missing_fields": sorted({
            field
            for row in missing_content
            for field in row["output_fields"]
            if field in REPAIRABLE_FIELDS
        }),
        "preserved_fields": list(PRESERVED_FIELDS) if structural.get("passed") else [],
        "verification_failures": list(structural.get("failures") or []),
    }
    result["requires_replan"] = repair_requires_replan(state, result)
    return result


def repair_requires_replan(state: dict[str, Any], audit: dict[str, Any]) -> bool:
    """Identify repairs that must invalidate and rebuild decision state.

    Narrative-only gaps remain patchable.  Any failed decision field, any
    decision-critical structural failure, or an explicit retrieval fingerprint
    change requires a fresh deterministic compilation and independent audit.
    """

    if state.get("decision_state_dirty"):
        return True
    missing = audit.get("missing_content") or []
    qualitative_term_only = bool(missing) and all(
        item.get("obligation_type") == "resolve_financial_terms"
        and "qualitative account conditions" in str(item.get("reason") or "").casefold()
        and set(item.get("output_fields") or []) <= {"rationale", "evidence_refs_json"}
        for item in missing
    )
    if qualitative_term_only:
        return False
    if any(
        field in DECISION_FIELDS
        for item in missing
        for field in item.get("output_fields") or []
    ):
        return True
    failures = " ".join(str(item) for item in audit.get("verification_failures") or [])
    return bool(
        failures
        and (_DECISION_FAILURE_WORDS.search(failures) or re.search(r"creative_cta|cta_mismatch", failures, re.I))
    )


def repair_directive(audit: dict[str, Any], *, attempts_remaining: int = 0) -> str:
    """Describe only missing content; never invite a repair to rewrite verified fields."""

    missing = audit.get("missing_content") or []
    if not missing:
        return ""
    lines = [
            "Generate only the missing decision content listed below.",
            "When a missing item includes source text, quote that source text and then answer it using only supplied metric values.",
            "Preserve independently verified allocations, unallocated budget, and decision metrics.",
        f"Repair attempts remaining: {attempts_remaining}.",
    ]
    for item in missing:
        fields = ", ".join(item.get("output_fields") or [])
        lines.append(f"- {item.get('obligation_id')}: fill {fields}; {item.get('reason')}")
    return "\n".join(lines)


def apply_repair_patch(state: dict[str, Any], patch: CompletionPatch, audit: dict[str, Any]) -> dict[str, Any]:
    """Merge only allowed missing fields; never touch verified numeric fields."""

    plan = dict(state.get("plan") or {})
    missing = {field for item in audit.get("missing_content") or [] for field in item.get("output_fields") or []}
    if "creative_recommendations_json" in missing and patch.creative_recommendations is not None:
        plan["creative_recommendations_json"] = json.dumps(patch.creative_recommendations, separators=(",", ":"))
    if "comparisons_json" in missing and patch.comparisons is not None:
        plan["comparisons_json"] = json.dumps(patch.comparisons, separators=(",", ":"))
    if "rationale" in missing and patch.rationale_addendum:
        current = str(plan.get("rationale") or "").rstrip()
        addendum = patch.rationale_addendum.strip()
        if addendum not in current:
            plan["rationale"] = f"{current} {addendum}".strip()
    return {"plan": plan}
