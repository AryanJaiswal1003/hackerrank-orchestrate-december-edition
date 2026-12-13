"""LangGraph run for one request. Tool nodes run only when the contract requires them."""

from __future__ import annotations

from decimal import Decimal
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from agent.constraint_compiler import compile_allocation_mode, supported_constraints
from agent.experiments import completed_comparisons, placement_comparison, proposed_comparisons, segment_cta_rates
from agent.interpret import check_completeness, interpret_request, read_signed_terms, validate_constraint_effects
from agent.media import inspect_case_media
from agent.obligations import settle_obligations
from agent.route import next_tool
from config import Settings
from computation.counterfactual import one_outcome_reversal
from data_access.archive import CampaignArchive
from evaluation.completion import CompletionPatch, apply_repair_patch, audit_completion, repair_directive
from evaluation.structural import verify_plan
from evaluation.synthesis import synthesize_missing_content
from planning.baseline import build_placements, build_plan, plan_csv_fields
from planning.exclusive import accept_term, exclusive_choice
from providers.llm import complete_structured_call
from schemas.contract import DecisionContract
from schemas.models import (
    Allocation,
    DecisionMetric,
    EvidenceRef,
    MarketingRequest,
    MetricValue,
    Plan,
    SecondaryMetricValue,
)


class State(TypedDict, total=False):
    request: dict
    run_id: str | None
    contract: dict
    gaps: list[str]
    interpret_round: int
    done: list[str]
    calls: list[dict]
    placements_ready: bool
    creative: list[dict]
    comparisons: list[dict]
    calculations: list[dict]
    compiled_mode: str
    obligation_results: list[dict]
    completion_audit: dict
    repair_directive: str
    completion_passed: bool
    repair_attempts: int
    plan: dict
    verification: dict
    notes: list[str]


def build_agent(archive: CampaignArchive, settings: Settings):
    def interpret(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        contract, usage = interpret_request(settings, request, gaps=state.get("gaps", []))
        return {
            "contract": contract.model_dump(mode="json"),
            "interpret_round": state.get("interpret_round", 0) + 1,
            "calls": state.get("calls", []) + [{"purpose": "interpret", **usage}],
        }

    def completeness(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        contract = DecisionContract.model_validate(state["contract"])
        report, usage = check_completeness(settings, request, contract)
        gaps = [gap.model_dump() for gap in report.gaps] if not report.complete else []
        return {
            "gaps": gaps,
            "calls": state.get("calls", []) + [{"purpose": "completeness", **usage}],
        }

    def retrieve(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        build_placements(archive, request)
        return {"placements_ready": True, "done": [*state.get("done", []), "retrieve"]}

    def creative(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        placements = build_placements(archive, request)
        segments = _segment_seconds(archive, request, placements)
        calls = list(state.get("calls", []))
        observations = inspect_case_media(settings, archive, placements, segments, calls)
        return {
            "creative": observations,
            "calls": calls,
            "done": [*state.get("done", []), "creative"],
        }

    def experiment(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        analyzed = completed_comparisons(archive, request)
        return {
            "comparisons": analyzed,
            "calculations": [*state.get("calculations", []), *segment_cta_rates(archive, request)],
            "done": [*state.get("done", []), "experiment"],
        }

    def solve(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        contract = DecisionContract.model_validate(state["contract"])
        plan, notes, calls, calculations, mode = _solve(archive, settings, request, contract, state.get("calls", []))
        fields = plan_csv_fields(plan)
        import json
        comparisons = list(state.get("comparisons") or [])
        comparisons.extend(
            proposed_comparisons(
                request,
                state.get("contract", {}).get("obligations", []),
                available_for_test_usd=plan.unallocated_budget_usd,
            )
        )
        metrics = json.loads(fields["decision_metrics_json"])
        needs_metric_comparison = any(
            item.get("obligation_type") == "analyze_comparison" for item in state.get("contract", {}).get("obligations", [])
        )
        has_analyzed = any(row.get("status") == "analyzed" and isinstance(row.get("arms"), list) and len(row["arms"]) >= 2 for row in comparisons)
        if needs_metric_comparison and not has_analyzed:
            derived = placement_comparison(metrics)
            if derived:
                comparisons.append(derived)
        if comparisons:
            fields["comparisons_json"] = json.dumps(comparisons, separators=(",", ":"))
        if state.get("creative"):
            fields["creative_recommendations_json"] = _creative_json(state["creative"])
        calculations.extend(one_outcome_reversal(plan, request))
        return {
            "plan": fields,
            "comparisons": comparisons,
            "notes": notes,
            "calls": calls,
            "calculations": [*state.get("calculations", []), *calculations],
            "compiled_mode": mode,
            "done": [*state.get("done", []), "solve"],
        }

    def evaluate(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        plan = _plan_from_fields(request, state.get("plan", {}))
        verification = verify_plan(archive, request, plan)
        structural = {"passed": verification.passed, "failures": verification.failures}
        completion = audit_completion(state, structural)
        return {
            "verification": structural,
            "obligation_results": completion["obligations"],
            "completion_audit": completion,
            "completion_passed": completion["passed"],
            "repair_directive": repair_directive(
                completion,
                attempts_remaining=max(0, settings.max_repair_attempts - state.get("repair_attempts", 0)),
            ),
            "done": [*state.get("done", []), "evaluate"],
        }

    def repair(state: State) -> dict:
        audit = state.get("completion_audit") or {}
        patch_data = synthesize_missing_content(state, audit)
        patch = CompletionPatch.model_validate(patch_data)
        updated = apply_repair_patch(state, patch, audit)
        return {
            **updated,
            "repair_attempts": state.get("repair_attempts", 0) + 1,
            "done": [*state.get("done", []), "repair"],
        }

    graph = StateGraph(State)
    for name, node in (
        ("interpret", interpret),
        ("completeness", completeness),
        ("retrieve", retrieve),
        ("creative", creative),
        ("experiment", experiment),
        ("solve", solve),
        ("evaluate", evaluate),
        ("repair", repair),
    ):
        graph.add_node(name, node)
    graph.add_edge(START, "interpret")
    graph.add_edge("interpret", "completeness")
    graph.add_conditional_edges("completeness", _after_completeness)
    graph.add_conditional_edges("retrieve", _after_tool)
    graph.add_conditional_edges("creative", _after_tool)
    graph.add_conditional_edges("experiment", _after_tool)
    graph.add_conditional_edges("solve", _after_tool)
    graph.add_conditional_edges("evaluate", lambda state: _after_evaluate(state, settings))
    graph.add_conditional_edges("repair", lambda state: "evaluate" if state.get("repair_attempts", 0) <= settings.max_repair_attempts else END)
    return graph.compile()


def _after_completeness(state: State) -> str:
    if state.get("gaps") and state.get("interpret_round", 0) <= 1:
        return "interpret"
    return next_tool(state.get("contract", {}), state.get("done", []))


def _after_tool(state: State) -> str:
    return next_tool(state.get("contract", {}), state.get("done", []))


def _after_evaluate(state: State, settings: Settings) -> str:
    audit = state.get("completion_audit") or {}
    attempts = state.get("repair_attempts", 0)
    if audit.get("passed") or attempts >= settings.max_repair_attempts:
        return END
    if not audit.get("repairable_missing_fields"):
        return END
    return "repair"


def _solve(archive, settings, request, contract, calls):
    base = build_plan(archive, request)
    notes = list(base.diagnostics)
    candidates = [
        item
        for item in contract.constraints
        if item.constraint_type.value in {"fixed_booking", "mutual_exclusion", "no_rollout"}
    ]
    applies: dict[str, bool] = {}
    if candidates:
        effects, usage = validate_constraint_effects(settings, request.question, candidates)
        calls = calls + [{"purpose": "constraint_validation", **usage}]
        applies = {item.source_text: item.applies for item in effects.effects}
    accepted, rejected = supported_constraints(request.question, candidates, applies)
    mode, mode_notes = compile_allocation_mode(request, contract, accepted)
    notes.extend(rejected + mode_notes)
    if mode == "analysis_only":
        plan = base.model_copy(
            update={
                "allocations": [],
                "unallocated_budget_usd": request.budget_usd.quantize(Decimal("0.01")),
                "diagnostics": notes + ["analysis_only"],
            }
        )
        return plan, plan.diagnostics, calls, [], mode
    if mode == "exclusive_block":
        placements = build_placements(archive, request)
        packets = _limit_packets(archive, request, placements)
        terms, usage = read_signed_terms(settings, packets)
        calls = calls + [{"purpose": "signed_terms", **usage}]
        accepted = []
        for term in terms.terms:
            corpus = next((item["reason"] for item in packets if item["ad_id"] == term.ad_id and item["scope_id"] == term.scope_id), "")
            problem = accept_term(term, corpus)
            if problem:
                notes.append(f"{term.ad_id}: {problem}")
            else:
                accepted.append(term)
        allocation, extra, _blocks = exclusive_choice(request, placements, accepted)
        spent = allocation.allocation_usd if allocation else Decimal("0")
        plan = base.model_copy(
            update={
                "allocations": [allocation] if allocation else [],
                "unallocated_budget_usd": (request.budget_usd - spent).quantize(Decimal("0.01")),
                "diagnostics": notes + extra + ["exclusive_block"],
            }
        )
        calculations = [
            {
                "calculation_id": block.key,
                "operation": "projected_net_contribution",
                "inputs": {
                    "reservation_price": str(block.block_price_usd),
                    "projected_outcomes": block.projected_outcomes,
                },
                "rounding": "floor",
                "result": None if block.net_value_usd is None else str(block.net_value_usd),
                "status": "projected",
            }
            for block in _blocks
        ]
        return plan, plan.diagnostics, calls, calculations, mode
    notes.append("continuous")
    return base.model_copy(update={"diagnostics": notes}), notes, calls, [], mode


def _limit_packets(archive, request, placements) -> list[dict]:
    limits = {
        (row.ad_id, row.scope_id): row
        for row in archive.latest_limits([item.scope_id for item in placements], as_of=request.as_of)
    }
    packets = []
    for placement in placements:
        if placement.eligible != 1:
            continue
        limit = limits.get((placement.ad_id, placement.scope_id))
        if limit is None:
            continue
        packets.append(
            {
                "ad_id": placement.ad_id,
                "scope_id": placement.scope_id,
                "reason": limit.reason,
            }
        )
    return packets


def _segment_seconds(archive, request, placements) -> dict[str, float]:
    scopes = [item.scope_id for item in placements if item.eligible == 1]
    deliveries = archive.deliveries_for_scopes(scopes)
    by_ad: dict[str, list[str]] = {}
    for row in deliveries:
        by_ad.setdefault(row.ad_id, []).append(row.delivery_id)
    found = {}
    for ad_id, delivery_ids in by_ad.items():
        segments = archive.video_segments_as_of(delivery_ids, as_of=request.as_of)
        if not segments:
            continue
        best = max(segments, key=lambda row: (row.cta_clicks or 0, -row.segment_start_ms))
        found[ad_id] = best.segment_start_ms / 1000
    return found


def _creative_json(observations: list[dict]) -> str:
    import json

    rows = []
    for item in observations:
        if "description" not in item:
            continue
        reference = item.get("path", "")
        if "timestamp_seconds" in item:
            reference = f"{item['timestamp_seconds']}s {reference}"
        rows.append(
            {
                "ad_variant_id": item.get("ad_id"),
                "element": item.get("modality", "creative"),
                "proposed_change": item["description"],
                "reference": reference,
            }
        )
    return json.dumps(rows, separators=(",", ":"))


def _plan_from_fields(request: MarketingRequest, fields: dict) -> Plan:
    import json

    allocations = [
        Allocation(
            ad_variant_id=row["ad_variant_id"],
            scope_id=row["scope"]["scope_id"],
            allocation_usd=Decimal(str(row["allocation_usd"])),
        )
        for row in json.loads(fields.get("allocations_json") or "[]")
    ]
    metrics = []
    for row in json.loads(fields.get("decision_metrics_json") or "[]"):
        primary = row.get("primary") or {}
        secondary = row.get("secondary") or {}
        metrics.append(
            DecisionMetric(
                ad_variant_id=row["ad_variant_id"],
                scope_id=row["scope"]["scope_id"],
                primary=MetricValue.model_validate(primary),
                secondary=SecondaryMetricValue.model_validate(secondary),
                qualifying_outcomes=row.get("qualifying_outcomes"),
                spend_usd=row.get("spend_usd"),
            )
        )
    evidence_refs = [
        EvidenceRef.model_validate(row)
        for row in json.loads(fields.get("evidence_refs_json") or "[]")
    ]
    return Plan(
        case_id=request.case_id,
        allocations=allocations,
        unallocated_budget_usd=Decimal(str(fields.get("unallocated_budget_usd", request.budget_usd))),
        decision_metrics=metrics,
        evidence_refs=evidence_refs,
        rationale=fields.get("rationale") or "",
    )


def run_case(
    archive: CampaignArchive,
    settings: Settings,
    request: MarketingRequest,
    *,
    run_id: str | None = None,
) -> dict:
    agent = build_agent(archive, settings)
    return agent.invoke(
        {
            "request": request.model_dump(mode="json"),
            "run_id": run_id,
            "gaps": [],
            "interpret_round": 0,
            "done": [],
            "calls": [],
            "notes": [],
            "repair_attempts": 0,
        }
    )
