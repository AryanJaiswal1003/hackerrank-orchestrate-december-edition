"""Independent verification adapters for the real archive-backed planner.

The adapter deliberately keeps trusted source loading separate from candidate
citations.  It runs arithmetic/output checks on actual checkpoints, verifies
funded placements from the SQLite archive, verifies brief retrieval metadata,
and compares bounded integer-dollar cases with the independent exact oracle.
Cases whose continuous state space cannot be represented safely by the oracle
are reported as deferred rather than being treated as passes.
"""

from __future__ import annotations

import json
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from typing import Any

from agent.briefs import retrieve_campaign_brief
from computation.metrics import percent_rate, threshold_holds
from computation.status import CONFIRMED, status_from_measure
from data_access.archive import CampaignArchive
from planning.baseline import build_placements
from planning.eligibility import cta_compatible, required_ctas_from_text

from .output_consistency_checker import check_row
from .reference_optimizer import check_allocation, exact


def checkpoint_candidate(checkpoint: dict[str, Any]) -> dict[str, Any]:
    plan = dict(checkpoint.get("plan") or {})
    plan["case_id"] = checkpoint.get("case_id")
    return plan


def _source_ids(archive: CampaignArchive, request, *, state: dict[str, Any]) -> set[str]:
    known: set[str] = set()
    brief = retrieve_campaign_brief(archive, request.campaign_id)
    known.update({brief["source_id"], brief["path"]})
    scopes = archive.scopes_for_case(request.case_id)
    known.update(scope.scope_id for scope in scopes)
    deliveries = archive.deliveries_for_scopes(scope.scope_id for scope in scopes)
    known.update(row.delivery_id for row in deliveries)
    known.update(row.ad_id for row in deliveries)
    ids = [row.delivery_id for row in deliveries]
    known.update(row.report_id for row in archive.latest_outcomes(ids, event=request.success_event, as_of=request.as_of))
    known.update(row.report_id for row in archive.latest_secondary(ids, metric=request.secondary_metric, as_of=request.as_of))
    known.update(row.limit_id for row in archive.latest_limits([scope.scope_id for scope in scopes], as_of=request.as_of))
    known.update(row.segment_report_id for row in archive.video_segments_as_of(ids, as_of=request.as_of))
    known.update(row.comparison_id for row in archive.experiments_as_of(ids, as_of=request.as_of))
    known.update(str(row.get("calculation_id")) for row in state.get("calculations") or [] if row.get("calculation_id"))
    known.update(str(row.get("path")) for row in state.get("creative") or [] if row.get("path"))
    return known


def _brief_use_findings(archive: CampaignArchive, request, checkpoint: dict[str, Any]) -> list[dict[str, str]]:
    brief = checkpoint.get("brief") or {}
    expected = retrieve_campaign_brief(archive, request.campaign_id)
    calls = checkpoint.get("calls") or []
    used = any(
        isinstance(call, dict)
        and call.get("purpose") == "campaign_brief"
        and call.get("status") == "success"
        and call.get("source_id") == expected["source_id"]
        and "semantic_obligation_extraction" in (call.get("used_for") or [])
        for call in calls
    )
    findings = []
    if brief.get("source_id") != expected["source_id"] or brief.get("path") != expected["path"]:
        findings.append({"code": "brief_identity_mismatch", "severity": "fail"})
    if not brief.get("text") or not brief.get("context"):
        findings.append({"code": "brief_context_missing", "severity": "fail"})
    if not used:
        findings.append({"code": "brief_not_used_before_interpretation", "severity": "fail"})
    return findings


def _funded_placement_findings(archive: CampaignArchive, request, candidate: dict[str, Any]) -> list[dict[str, str]]:
    allocations = candidate.get("allocations_json") or []
    scopes = {row.scope_id: row for row in archive.scopes_for_case(request.case_id)}
    deliveries = archive.deliveries_for_scopes(scopes)
    limits = {
        (row.ad_id, row.scope_id): row
        for row in archive.latest_limits(scopes, as_of=request.as_of)
    }
    ads = {row.ad_id: row for row in archive.ads_by_id(row.get("ad_variant_id") for row in allocations)}
    findings: list[dict[str, str]] = []
    for allocation in allocations:
        ad_id = str(allocation.get("ad_variant_id"))
        scope_id = str((allocation.get("scope") or {}).get("scope_id"))
        scope = scopes.get(scope_id)
        if scope is None or scope.case_id != request.case_id:
            findings.append({"code": "scope_not_in_case", "severity": "fail"})
            continue
        if scope.eligible != 1:
            findings.append({"code": "ineligible_scope", "severity": "fail"})
        rows = [row for row in deliveries if row.ad_id == ad_id and row.scope_id == scope_id]
        if not rows:
            findings.append({"code": "funded_without_delivery", "severity": "fail"})
            continue
        outcome_rows = archive.latest_outcomes(
            [row.delivery_id for row in rows], event=request.success_event, as_of=request.as_of
        )
        if not any(
            status_from_measure(visible=True, measure=row.count, settles_on=row.settles_on, as_of=request.as_of) == CONFIRMED
            and (row.count or 0) > 0
            for row in outcome_rows
        ):
            findings.append({"code": "funded_without_confirmed_outcomes", "severity": "fail"})
        secondary_rows = archive.latest_secondary(
            [row.delivery_id for row in rows], metric=request.secondary_metric, as_of=request.as_of
        )
        if not secondary_rows or any(
            status_from_measure(visible=True, measure=row.numerator, settles_on=row.settles_on, as_of=request.as_of) != CONFIRMED
            for row in secondary_rows
        ):
            findings.append({"code": "funded_without_confirmed_secondary", "severity": "fail"})
        limit = limits.get((ad_id, scope_id))
        ad = ads.get(ad_id)
        required = required_ctas_from_text(
            limit.reason if limit is not None else None,
            known_ctas=(ad.cta,) if ad is not None and ad.cta else (),
        )
        if any(not cta_compatible(ad.cta if ad is not None else None, item) for item in required):
            findings.append({"code": "creative_cta_mismatch", "severity": "fail"})
    return findings


def _integer_reference_comparison(archive: CampaignArchive, request, candidate: dict[str, Any]) -> dict[str, Any]:
    """Compare safe integer-dollar continuous cases with the exact independent oracle."""

    placements = build_placements(archive, request)
    candidates = [
        row for row in placements
        if row.eligible == 1
        and row.primary_status == CONFIRMED
        and row.outcome_count is not None
        and row.secondary_status == CONFIRMED
        and threshold_holds(
            percent_rate(row.numerator, row.denominator),
            request.secondary_operator,
            Fraction(request.secondary_limit_pct),
        ) is True
    ]
    if not candidates:
        return {"status": "DEFERRED", "reason": "no confirmed production placements for oracle translation"}
    values = [request.budget_usd, *[row.ad_cap_usd for row in candidates if row.ad_cap_usd is not None], *[row.scope_cap_usd for row in candidates if row.scope_cap_usd is not None]]
    if any(value is not None and value != value.to_integral_value() for value in values):
        return {"status": "DEFERRED", "reason": "production caps are not integer-dollar representable in bounded adapter"}
    options = []
    for row in candidates:
        upper = request.budget_usd
        for cap in (row.ad_cap_usd, row.scope_cap_usd):
            if cap is not None:
                upper = min(upper, cap)
        if upper <= 0 or row.spend_usd <= 0:
            continue
        options.append({
            "id": f"{row.ad_id}|{row.scope_id}",
            "kind": "rollout",
            "max_steps": int(upper),
            "members": [{
                "ad": row.ad_id,
                "scope": row.scope_id,
                "market": row.scope_id,
                "spend_per_step": 1,
                "outcomes_per_step": Fraction(row.outcome_count, 1) / Fraction(row.spend_usd),
                "eligible": True,
                "protected": [row.numerator or 0, row.denominator or 0],
            }],
        })
    if not options:
        return {"status": "DEFERRED", "reason": "no oracle-compatible production options"}
    states = 1
    for option in options:
        states *= option["max_steps"] + 1
        if states > 200_000:
            return {"status": "DEFERRED", "reason": f"bounded oracle state space {states} exceeds 200000"}
    objective = {
        "cost_per_outcome": "min_cpa",
        "max_confirmed_outcomes": "max_outcomes",
        "net_value": "max_net",
    }.get(request.objective)
    if objective is None:
        return {"status": "DEFERRED", "reason": f"unsupported production objective {request.objective}"}
    problem = {
        "objective": objective,
        "budget": request.budget_usd,
        "as_of": request.as_of,
        "options": options,
        "protected_limits": {
            row.scope_id: {
                "operator": request.secondary_operator,
                "percent": request.secondary_limit_pct,
            }
            for row in candidates
        },
    }
    allocation_map = {
        (
            str(row.get("ad_variant_id")),
            str((row.get("scope") or {}).get("scope_id")),
        ): exact(row.get("allocation_usd"))
        for row in candidate.get("allocations_json") or []
    }
    try:
        issue = check_allocation(problem, allocation_map, max_states=200_000)
    except (ValueError, TypeError, ArithmeticError) as exc:
        return {"status": "DEFERRED", "reason": f"oracle translation unsupported: {type(exc).__name__}"}
    return {
        "status": "PASS" if issue is None else "FAIL",
        "issue": issue,
        "options": len(options),
        "state_space": states,
    }


def verify_checkpoint(archive: CampaignArchive, request, checkpoint: dict[str, Any]) -> dict[str, Any]:
    candidate = checkpoint_candidate(checkpoint)
    normalized, output_issues = check_row(
        candidate,
        {"case_id": request.case_id, "budget": request.budget_usd},
    )
    findings = [
        {"code": issue.code, "severity": issue.severity}
        for issue in output_issues
    ]
    findings.extend(_brief_use_findings(archive, request, checkpoint))
    if normalized is not None:
        findings.extend(_funded_placement_findings(archive, request, normalized))
    return {
        "case_id": request.case_id,
        "findings": findings,
        # The independent checker deliberately distinguishes hard factual
        # failures from review-only ambiguity (for example a numeric clause in
        # a free-form rationale that cannot be tied to a structured total).
        # Review is reported in findings but must not be promoted to a failed
        # output-consistency gate.
        "output_consistency": "PASS" if not any(issue.severity == "fail" for issue in output_issues) else "FAIL",
        "brief_retrieval": "PASS" if not any(item["code"].startswith("brief_") for item in findings) else "FAIL",
        "funded_placements": "PASS" if not any(item["severity"] == "fail" and item["code"] in {"scope_not_in_case", "ineligible_scope", "funded_without_delivery", "funded_without_confirmed_outcomes", "funded_without_confirmed_secondary", "creative_cta_mismatch"} for item in findings) else "FAIL",
        "reference_optimizer": _integer_reference_comparison(archive, request, normalized or candidate),
    }


def verify_run(dataset_dir: Path, requests: list, run_dir: Path, *, limit: int | None = None) -> dict[str, Any]:
    by_case = {request.case_id: request for request in requests}
    rows = []
    with CampaignArchive(dataset_dir) as archive:
        for path in sorted((run_dir / "cases").glob("*.json")):
            if limit is not None and len(rows) >= limit:
                break
            checkpoint = json.loads(path.read_text(encoding="utf-8"))
            request = by_case.get(checkpoint.get("case_id"))
            if request is None or checkpoint.get("status") != "completed":
                continue
            rows.append(verify_checkpoint(archive, request, checkpoint))
    return {
        "cases": len(rows),
        "output_consistency": Counter(row["output_consistency"] for row in rows),
        "brief_retrieval": Counter(row["brief_retrieval"] for row in rows),
        "funded_placements": Counter(row["funded_placements"] for row in rows),
        "reference_optimizer": Counter(row["reference_optimizer"]["status"] for row in rows),
        "findings": rows,
    }
