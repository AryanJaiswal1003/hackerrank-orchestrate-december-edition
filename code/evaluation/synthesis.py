"""Targeted, evidence-backed completion synthesis.

This module fills only fields named by the independent audit. It never
regenerates allocations or replaces serialized metrics; explanations are
assembled from those records and from recorded calculations.
"""

from __future__ import annotations

import json
import re
from typing import Any


def synthesize_missing_content(state: dict[str, Any], audit: dict[str, Any]) -> dict[str, Any]:
    plan = state.get("plan") or {}
    missing = audit.get("missing_content") or []
    fields = {field for item in missing for field in item.get("output_fields") or []}
    result: dict[str, Any] = {}
    if "comparisons_json" in fields:
        existing = _json_value(plan.get("comparisons_json"), [])
        if not existing:
            existing = [row for row in state.get("comparisons") or [] if isinstance(row, dict)]
        if existing:
            result["comparisons"] = existing
    if "creative_recommendations_json" in fields:
        observations = [
            row for row in state.get("creative") or []
            if isinstance(row, dict) and row.get("description")
        ]
        result["creative_recommendations"] = [
            {
                "ad_variant_id": row.get("ad_id"),
                "element": row.get("modality", "creative"),
                "proposed_change": row.get("description"),
                "reference": (
                    f"{row.get('timestamp_seconds')}s {row.get('path')}"
                    if row.get("timestamp_seconds") is not None
                    else row.get("path")
                ),
            }
            for row in observations
        ]
    if "rationale" in fields:
        addenda = [
            _rationale_for(item, state)
            for item in missing
            if "rationale" in item.get("output_fields")
            or item.get("obligation_type") == "unresolved_gap"
        ]
        addenda = [item for item in addenda if item]
        if addenda:
            result["rationale_addendum"] = " ".join(dict.fromkeys(addenda))
    return result


def _json_value(raw: Any, default: Any) -> Any:
    try:
        value = json.loads(raw or "[]")
    except (TypeError, json.JSONDecodeError):
        return default
    return value


def _metric_rows(plan: dict[str, Any]) -> list[dict[str, Any]]:
    rows = _json_value(plan.get("decision_metrics_json"), [])
    return [row for row in rows if isinstance(row, dict)] if isinstance(rows, list) else []


def _refs_suffix(plan: dict[str, Any], calculations: list[dict[str, Any]] | None = None) -> str:
    refs = _json_value(plan.get("evidence_refs_json"), [])
    ref_ids = [
        str(row.get("source_id")) for row in refs
        if isinstance(row, dict) and row.get("source_id")
    ]
    ref_ids.extend(
        str(row.get("calculation_id")) for row in calculations or []
        if isinstance(row, dict) and row.get("calculation_id")
    )
    ref_ids = list(dict.fromkeys(ref_ids))
    return f" Supporting records: {', '.join(ref_ids[:8])}." if ref_ids else ""


def _metric_summary(row: dict[str, Any]) -> str:
    scope = (row.get("scope") or {}).get("scope_id")
    primary = row.get("primary") or {}
    secondary = row.get("secondary") or {}
    return (
        f"{row.get('ad_variant_id')} at {scope}: "
        f"{primary.get('name')}={primary.get('value')} ({primary.get('status')}); "
        f"{secondary.get('name')}={secondary.get('value')} ({secondary.get('status')}), "
        f"meets limit={secondary.get('meets_limit')}"
    )


def _comparison_clause(state: dict[str, Any], item: dict[str, Any]) -> str:
    source = str(item.get("source_text") or "")
    if not (
        item.get("obligation_type") == "analyze_comparison"
        or re.search(r"\b(compare|comparison|historical|placement|route|each|both|versus|vs)\b", source, re.I)
    ):
        return ""
    plan = state.get("plan") or {}
    request = state.get("request") or {}
    rows = _metric_rows(plan)
    if len(rows) < 2:
        return ""
    left, right = rows[0], rows[1]
    primary_left = (left.get("primary") or {}).get("value")
    primary_right = (right.get("primary") or {}).get("value")
    objective = str(request.get("objective") or (left.get("primary") or {}).get("name") or "")
    direction = "lower" if objective == "cost_per_outcome" else "higher"
    implication = "The primary values are not directly comparable as a winner because one or both are unavailable."
    if isinstance(primary_left, (int, float)) and isinstance(primary_right, (int, float)):
        if primary_left == primary_right:
            implication = "The primary values are equal, so the records do not establish a primary-metric winner."
        else:
            winner = left if (primary_left < primary_right) == (direction == "lower") else right
            winner_scope = (winner.get("scope") or {}).get("scope_id")
            implication = (
                f"{winner.get('ad_variant_id')} at {winner_scope} is better on the primary metric in these records "
                f"because {direction} {objective} is preferred."
            )
    return (
        "The comparison is observational rather than a causal experiment: "
        f"{_metric_summary(left)}; {_metric_summary(right)}. {implication}"
        + _refs_suffix(plan)
    )


def _video_clause(state: dict[str, Any], source: str) -> str:
    if not re.search(r"\b(cta|playback|opening|selector|segment|video)\b", source, re.I):
        return ""
    calculations = [
        row for row in state.get("calculations") or []
        if isinstance(row, dict) and row.get("operation") == "cta_clicks_per_100_playbacks"
    ]
    if len(calculations) < 2:
        return ""
    summaries = []
    for row in calculations[:2]:
        inputs = row.get("inputs") or {}
        summaries.append(
            f"{row.get('calculation_id')} measured {row.get('result')} CTA clicks per 100 playbacks "
            f"for the {inputs.get('segment_start_ms')}–{inputs.get('segment_end_ms')} ms segment"
        )
    return (
        "The inspected video comparison is observational: "
        + "; ".join(summaries)
        + ". These segment rates describe the observed opening/selector performance but do not establish a causal winner."
        + _refs_suffix(state.get("plan") or {}, calculations)
    )


def _pending_clause(state: dict[str, Any], source: str) -> str:
    if not re.search(r"\b(pending|tomorrow|arrive|settle|mature|cutoff|uncertain)\b", source, re.I):
        return ""
    request = state.get("request") or {}
    plan = state.get("plan") or {}
    return (
        f"The pending measurement is not used for today's allocation because this decision uses evidence "
        f"available by {request.get('as_of')}; it must settle before it can change the recommendation."
        + _refs_suffix(plan)
    )


def _uncertainty_clause(state: dict[str, Any], source: str) -> str:
    request = state.get("request") or {}
    plan = state.get("plan") or {}
    lower = source.casefold()
    clauses: list[str] = []
    if re.search(r"\b(form|submission|submissions)\b", lower):
        event = request.get("success_event") or "the configured qualifying event"
        clauses.append(
            f"The decision uses the qualifying event {event}, not form submissions; the form-submission story is a different funnel signal and is unavailable as a substitute for the scored outcome."
        )
    calculations = [
        row for row in state.get("calculations") or []
        if isinstance(row, dict)
        and row.get("operation") in {
            "counterfactual_one_additional_secondary_event",
            "secondary_limit_tolerance",
        }
    ]
    if re.search(r"\b(additional|extra|one more|second\s+(?:return|failure|rejection|substitution|event)|stress[- ]?test|counterfactual|return rate|tolerate)\b", lower):
        examples: list[str] = []
        for row in calculations[:2]:
            inputs = row.get("inputs") or {}
            result = row.get("result")
            if row.get("operation") == "secondary_limit_tolerance":
                examples.append(
                    f"{inputs.get('ad_variant_id')} at {inputs.get('scope_id')} has {result} "
                    f"{row.get('interpretation')} under {inputs.get('operator')} {inputs.get('limit_pct')}%"
                )
                continue
            operator = inputs.get("operator")
            limit = inputs.get("limit_pct")
            if operator and limit is not None and result is not None:
                holds = (result <= limit) if operator == "<=" else (result >= limit)
                examples.append(
                    f"{inputs.get('ad_variant_id')} at {inputs.get('scope_id')} would be {result}% "
                    f"against {operator} {limit}% ({'within' if holds else 'outside'} the limit)"
                )
        if examples:
            clauses.append(
                "The one-event change is a hypothetical calculation, not a new observation: "
                + "; ".join(examples)
                + "; the result remains uncertain until the underlying cohort settles."
                + _refs_suffix(plan, calculations)
            )
        else:
            clauses.append(
                "The requested stress test is hypothetical rather than observed; no settled result is asserted until the underlying cohort is complete."
                + _refs_suffix(plan)
            )
    if re.search(r"\b(approval|release)\b", lower):
        clauses.append(
            "Release approval remains conditional: a hypothetical, uncertain, or unsettled rate is not treated as confirmed evidence for approval."
            + _refs_suffix(plan, calculations)
        )
    if re.search(r"\b(timestamp|spending order|remaining delivery|time)\b", lower):
        observations = [
            row for row in state.get("creative") or []
            if isinstance(row, dict) and row.get("timestamp_seconds") is not None
        ]
        if observations and re.search(r"\b(timestamp|second|opening|frame)\b", lower):
            row = observations[0]
            clauses.append(
                f"The inspected media reference is {row.get('path')} at {row.get('timestamp_seconds')} seconds; that is the observed media timestamp."
                + _refs_suffix(plan)
            )
        else:
            clauses.append(
                f"{request.get('as_of')} is the only supplied time anchor; an intraday timestamp for the spending order is unavailable, so no more precise time is asserted."
                + _refs_suffix(plan)
            )
    if re.search(r"\b(block|blocks|exclusion|exclude|archive|area [ab]|cannot get|overseas|unsupported|infeasible)\b", lower):
        notes = [str(note) for note in state.get("notes") or [] if note]
        relevant = [
            note for note in notes
            if "no_remaining_room" in note or "rejected" in note or "ineligible" in note
        ]
        if relevant:
            clauses.append(
                "The recorded blockers are evidence-based rather than inferred: "
                + "; ".join(relevant[:5])
                + ". Those records remain unavailable as support for approval."
                + _refs_suffix(plan)
            )
        else:
            clauses.append(
                "Unavailable or ineligible records are excluded from approval; no unsupported alternative is treated as cleared."
                + _refs_suffix(plan)
            )
    if re.search(r"\b(city|name alone|market label|region label)\b", lower):
        clauses.append(
            "A city or market name alone is not evidence of eligibility or performance; the relevant delivery, scope, and metric records are required, and a missing record is unavailable for approval."
            + _refs_suffix(plan)
        )
    if re.search(r"\b(route|reopen|historical cost|absorb)\b", lower):
        clauses.append(
            "The requested reopening route is conditional rather than certain: it is supported only by the observed historical cost records and available capacity, with no unsupported route treated as cleared."
            + _refs_suffix(plan)
        )
    if re.search(r"\b(fulfilled|settle|judge|evaluate|uninstall)\b", lower):
        clauses.append(
            "The creative edit remains a proposed decision until fulfilled-order and uninstall evidence settles; a final performance conclusion is currently unavailable."
            + _refs_suffix(plan)
        )
    if re.search(r"\b(zero|blank|reporting state|state|confirmed)\b", lower):
        metrics = _metric_rows(plan)
        confirmed_zero = [
            row for row in metrics
            if any(
                metric.get("status") == "confirmed" and metric.get("value") == 0
                for metric in (row.get("primary") or {}, row.get("secondary") or {})
            )
        ]
        unavailable = [
            row for row in metrics
            if any(
                metric.get("status") in {"pending", "unavailable"} or metric.get("value") is None
                for metric in (row.get("primary") or {}, row.get("secondary") or {})
            )
        ]
        clauses.append(
            f"A confirmed zero is a reported numeric zero ({len(confirmed_zero)} matching metric record(s) here); "
            f"a blank, pending, or unavailable value is not treated as zero ({len(unavailable)} record(s) here) and cannot support today's approval."
            + _refs_suffix(plan)
        )
    if re.search(
        r"\b(uncertain|uncertainty|what would change|justify switching|switch|review date|"
        r"supports|readout|proposed|comparison|causal)\b",
        lower,
    ):
        metrics = _metric_rows(plan)
        unsettled = []
        for row in metrics:
            for metric_name in ("primary", "secondary"):
                metric = row.get(metric_name) or {}
                if metric.get("status") in {"pending", "unavailable", "projected"}:
                    unsettled.append(
                        f"{row.get('ad_variant_id')} {metric.get('name')}={metric.get('value')} ({metric.get('status')})"
                    )
        proposed = [
            row for row in state.get("comparisons") or []
            if isinstance(row, dict) and row.get("status") == "proposed"
        ]
        if unsettled:
            clauses.append(
                "The uncertainty is evidence-backed: "
                + "; ".join(unsettled[:4])
                + f" remains unsettled at the {request.get('as_of')} cutoff. A different decision would require those records to settle and either change the primary ranking or change whether the protected metric satisfies its stated limit."
                + _refs_suffix(plan)
            )
        elif proposed:
            clauses.append(
                f"The proposed comparison is hypothetical, not an observed result, at the {request.get('as_of')} cutoff. Switching would require both arms to settle and satisfy the stated primary and protected-metric rule."
                + _refs_suffix(plan)
            )
        else:
            clauses.append(
                f"The available comparison is observational at the {request.get('as_of')} cutoff, so it does not establish a causal effect. A different decision would require a settled comparison that changes the primary ranking while preserving the protected condition."
                + _refs_suffix(plan)
            )
    return " ".join(clauses)


def _unallocated_clause(state: dict[str, Any], source: str) -> str:
    if not re.search(r"\b(unallocated|unused|remaining|balance|room|cap|expand|approval|money|dollars)\b", source, re.I):
        return ""
    plan = state.get("plan") or {}
    amount = plan.get("unallocated_budget_usd")
    if amount is None:
        return ""
    notes = [str(note) for note in state.get("notes") or [] if note]
    capacity = [note for note in notes if "no_remaining_room" in note]
    detail = (
        " Recorded capacity blockers include " + ", ".join(capacity[:5]) + "."
        if capacity
        else " The available records did not provide another eligible, confirmed placement satisfying the protected limit within the observed caps."
    )
    return (
        f"The remaining {amount} USD stays unallocated because the planner found no additional supported placement for it;"
        + detail
        + _refs_suffix(plan)
    )


def _account_terms_clause(state: dict[str, Any], source: str) -> str:
    """Document qualitative account conditions without inventing a numeric term."""

    terms = [row for row in state.get("account_terms") or [] if isinstance(row, dict)]
    account_cues = r"\b(account\s+terms?|offer|approved|package|destination|cta|restriction|rate[- ]?card|signed\s+(?:media\s+)?plan|signed\s+quote|contract|financial\s+term)\b"
    budget_cues = r"\b(commit|budget|booking|reserve|fund)\b"
    if not re.search(account_cues, source, re.I) and not (terms and re.search(budget_cues, source, re.I)):
        return ""
    if not terms:
        brief = state.get("brief") or {}
        source_id = brief.get("source_id")
        if source_id:
            return (
                "The applicable campaign brief was retrieved for the account-plan context, but no numeric signed contribution or block price is present in the supplied records; no numeric term is inferred. "
                f"Supporting records: {source_id}."
            )
        return "The account-condition records were unavailable at the cutoff, so no numeric or qualitative term is inferred."
    selected = terms[:4]
    details = []
    for row in selected:
        reason = re.sub(r"\s+", " ", str(row.get("reason") or "")).strip()
        if reason:
            details.append(f"{row.get('source_id')}: {reason}")
    refs = ", ".join(str(row.get("source_id")) for row in selected if row.get("source_id"))
    numeric_missing = all(row.get("classification") != "numeric_financial_term" for row in terms)
    qualifier = (
        "These are qualitative account conditions, not numeric signed contribution values; no dollar term is inferred."
        if numeric_missing
        else "Only records explicitly classified as numeric signed terms may be used for a financial calculation."
    )
    return (
        "The account terms were reconciled from the latest effective limit records: "
        + "; ".join(details[:3])
        + f". {qualifier} Supporting records: {refs}."
    )


def _rationale_for(item: dict[str, Any], state: dict[str, Any]) -> str:
    source = str(item.get("source_text") or "")
    clauses = [
        _pending_clause(state, source),
        _comparison_clause(state, item),
        _video_clause(state, source),
        _uncertainty_clause(state, source),
        _account_terms_clause(state, source),
        _unallocated_clause(state, source),
    ]
    return " ".join(dict.fromkeys(clause for clause in clauses if clause))
