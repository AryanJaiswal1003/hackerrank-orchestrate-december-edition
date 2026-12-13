"""LangGraph run for one request. Tool nodes run only when the contract requires them."""

from __future__ import annotations

from decimal import Decimal
import re
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from agent.constraint_compiler import compile_allocation_mode, supported_constraints
from agent.briefs import retrieve_account_conditions, retrieve_campaign_brief
from agent.experiments import completed_comparisons, placement_comparison, proposed_comparisons, segment_cta_rates
from agent.interpret import check_completeness, interpret_request, read_signed_terms, validate_constraint_effects
from agent.media import inspect_case_media
from agent.obligations import settle_obligations
from agent.route import next_tool
from config import Settings
from computation.counterfactual import one_outcome_reversal
from data_access.archive import CampaignArchive
from evaluation.completion import (
    CompletionPatch,
    apply_repair_patch,
    audit_completion,
    repair_directive,
    repair_requires_replan,
)
from evaluation.structural import verify_plan
from evaluation.synthesis import synthesize_missing_content
from planning.baseline import build_placements, build_plan, plan_csv_fields
from planning.exclusive import accept_term, joint_exclusive_choice
from providers.llm import complete_structured_call
from schemas.contract import ConstraintType, DecisionContract
from schemas.contract import SignedTerm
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
    signed_terms: list[dict]
    compiled_mode: str
    obligation_results: list[dict]
    completion_audit: dict
    repair_directive: str
    completion_passed: bool
    repair_attempts: int
    plan: dict
    verification: dict
    notes: list[str]
    evidence_catalog: list[str]
    brief: dict
    account_terms: list[dict]
    decision_inputs_fingerprint: str
    decision_state_dirty: bool


def build_agent(archive: CampaignArchive, settings: Settings):
    def interpret(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        contract, usage = interpret_request(
            settings,
            request,
            gaps=state.get("gaps", []),
            campaign_brief=state.get("brief"),
        )
        return {
            "contract": contract.model_dump(mode="json"),
            "interpret_round": state.get("interpret_round", 0) + 1,
            "calls": state.get("calls", []) + [{"purpose": "interpret", **usage}],
        }

    def completeness(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        contract = DecisionContract.model_validate(state["contract"])
        report, usage = check_completeness(
            settings,
            request,
            contract,
            campaign_brief=state.get("brief"),
        )
        gaps = [gap.model_dump() for gap in report.gaps] if not report.complete else []
        return {
            "gaps": gaps,
            "calls": state.get("calls", []) + [{"purpose": "completeness", **usage}],
        }

    def retrieve_brief(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        brief = retrieve_campaign_brief(archive, request.campaign_id)
        account_terms = retrieve_account_conditions(
            archive,
            case_id=request.case_id,
            as_of=request.as_of,
        )
        evidence = {brief["source_id"], brief["path"]}
        evidence.update(row["source_id"] for row in account_terms)
        call_id = f"brief:{request.case_id}:{request.campaign_id}"
        return {
            "brief": brief,
            "account_terms": account_terms,
            "evidence_catalog": sorted(evidence),
            "calls": state.get("calls", []) + [{
                "call_id": call_id,
                "purpose": "campaign_brief",
                "status": "success",
                "cache_hit": False,
                "attempts": [],
                "campaign_id": request.campaign_id,
                "source_id": brief["source_id"],
                "path": brief["path"],
                "used_for": [
                    "semantic_obligation_extraction",
                    "campaign_goal_and_metric_context",
                    "audience_and_measurement_context",
                ],
            }],
            "done": [*state.get("done", []), "retrieve_brief"],
        }

    def retrieve(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        placements = build_placements(archive, request)
        catalog = {
            source_id
            for placement in placements
            for source_id in placement.evidence_ids
        }
        catalog.update({placement.scope_id for placement in placements})
        catalog.update({placement.ad_id for placement in placements})
        account_terms = state.get("account_terms") or retrieve_account_conditions(
            archive,
            case_id=request.case_id,
            as_of=request.as_of,
        )
        import hashlib
        import json
        fingerprint_payload = {
            "brief": (state.get("brief") or {}).get("source_id"),
            "placements": [
                {
                    "ad_id": placement.ad_id,
                    "scope_id": placement.scope_id,
                    "eligible": placement.eligible,
                    "primary_status": placement.primary_status,
                    "secondary_status": placement.secondary_status,
                    "evidence_ids": placement.evidence_ids,
                }
                for placement in placements
            ],
            "account_terms": account_terms,
        }
        fingerprint = hashlib.sha256(
            json.dumps(fingerprint_payload, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        previous = state.get("decision_inputs_fingerprint")
        return {
            "placements_ready": True,
            "account_terms": account_terms,
            "decision_inputs_fingerprint": fingerprint,
            "decision_state_dirty": bool(previous and previous != fingerprint),
            "evidence_catalog": sorted({*catalog, *(
                [state.get("brief", {}).get("source_id"), state.get("brief", {}).get("path")]
                if state.get("brief") else []
            ), *(row["source_id"] for row in account_terms)}),
            "done": [*state.get("done", []), "retrieve"],
        }

    def creative(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        placements = build_placements(archive, request)
        segments = _segment_seconds(archive, request, placements)
        calls = list(state.get("calls", []))
        observations = inspect_case_media(settings, archive, placements, segments, calls)
        return {
            "creative": observations,
            "calls": calls,
            "evidence_catalog": sorted({
                *state.get("evidence_catalog", []),
                *(row.get("path") for row in observations if row.get("path")),
            }),
            "done": [*state.get("done", []), "creative"],
        }

    def experiment(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        analyzed = completed_comparisons(archive, request)
        catalog = set(state.get("evidence_catalog", []))
        catalog.update(row.get("comparison_id") for row in analyzed if row.get("comparison_id"))
        catalog.update(
            ref
            for row in analyzed
            for ref in row.get("evidence_refs", [])
            if ref
        )
        return {
            "comparisons": analyzed,
            "evidence_catalog": sorted(catalog),
            "calculations": [*state.get("calculations", []), *segment_cta_rates(archive, request)],
            "done": [*state.get("done", []), "experiment"],
        }

    def solve(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        contract = DecisionContract.model_validate(state["contract"])
        return _solve_state(archive, settings, request, contract, state, step="solve")

    def evaluate(state: State) -> dict:
        request = MarketingRequest.model_validate(state["request"])
        plan = _plan_from_fields(request, state.get("plan", {}))
        financial_required = _financial_terms_required(
            request,
            state.get("contract") or {},
            state.get("account_terms"),
        )
        portfolio_cap, _portfolio_notes = _portfolio_cap_usd(request, state.get("contract") or {})
        verification = verify_plan(
            archive,
            request,
            plan,
            signed_terms=_signed_term_map(state.get("signed_terms") or []),
            require_signed_terms=financial_required,
            portfolio_cap_usd=portfolio_cap,
        )
        structural = {"passed": verification.passed, "failures": verification.failures}
        completion = audit_completion(state, structural)
        completion["requires_replan"] = repair_requires_replan(state, completion)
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
        if audit.get("requires_replan"):
            attempts = state.get("repair_attempts", 0)
            if attempts >= settings.max_repair_attempts:
                return {
                    "repair_attempts": attempts + 1,
                    "notes": [*state.get("notes", []), "decision_critical_repair_rejected: repair limit reached"],
                    "decision_state_dirty": True,
                    "done": [*state.get("done", []), "repair_rejected"],
                }
            request = MarketingRequest.model_validate(state["request"])
            contract = DecisionContract.model_validate(state["contract"])
            replanned = _replan_state(
                archive,
                settings,
                request,
                contract,
                state,
            )
            return {
                **replanned,
                "repair_attempts": attempts + 1,
                "decision_state_dirty": False,
                "done": [*state.get("done", []), "replan"],
            }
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
        ("retrieve_brief", retrieve_brief),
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
    graph.add_edge(START, "retrieve_brief")
    graph.add_edge("retrieve_brief", "interpret")
    graph.add_edge("interpret", "completeness")
    graph.add_conditional_edges("completeness", _after_completeness)
    graph.add_conditional_edges("retrieve", _after_tool)
    graph.add_conditional_edges("creative", _after_tool)
    graph.add_conditional_edges("experiment", _after_tool)
    graph.add_conditional_edges("solve", _after_tool)
    graph.add_conditional_edges("evaluate", lambda state: _after_evaluate(state, settings))
    graph.add_conditional_edges("repair", lambda state: "evaluate" if state.get("repair_attempts", 0) <= settings.max_repair_attempts else END)
    return graph.compile()


def _add_brief_evidence(
    fields: dict[str, object],
    brief: dict | None,
    account_terms: list[dict] | None = None,
) -> dict[str, object]:
    """Serialize the retrieved brief as a source reference when it informs the plan."""

    if not brief:
        return fields
    import json

    try:
        refs = json.loads(str(fields.get("evidence_refs_json") or "[]"))
    except json.JSONDecodeError:
        refs = []
    if not isinstance(refs, list):
        refs = []
    source_id = str(brief.get("source_id") or "")
    if source_id and not any(isinstance(row, dict) and row.get("source_id") == source_id for row in refs):
        refs.append({
            "source_id": source_id,
            "detail": "Retrieved campaign brief used for campaign goal, qualifying outcome, audience, and measurement context.",
        })
    for term in account_terms or []:
        term_source = str(term.get("source_id") or "")
        if term_source and not any(
            isinstance(row, dict) and row.get("source_id") == term_source
            for row in refs
        ):
            refs.append({
                "source_id": term_source,
                "detail": "Current account-condition record used to distinguish qualitative restrictions from numeric signed terms.",
            })
    fields["evidence_refs_json"] = json.dumps(refs, separators=(",", ":"))
    return fields


def _solve_state(archive, settings, request, contract, state: State, *, step: str) -> dict:
    """Compile and serialize a fresh decision state for initial solve or bounded replan."""

    import json

    plan, notes, calls, calculations, mode, signed_term_records = _solve(
        archive,
        settings,
        request,
        contract,
        state.get("calls", []),
        account_terms=state.get("account_terms"),
    )
    fields = _add_brief_evidence(
        plan_csv_fields(plan),
        state.get("brief"),
        state.get("account_terms"),
    )
    obligation_rows = contract.model_dump(mode="json").get("obligations", [])
    comparisons = list(state.get("comparisons") or [])
    comparisons.extend(
        proposed_comparisons(
            request,
            obligation_rows,
            available_for_test_usd=plan.unallocated_budget_usd,
            archive=archive,
        )
    )
    metrics = json.loads(fields["decision_metrics_json"])
    needs_metric_comparison = any(
        item.get("obligation_type") == "analyze_comparison" for item in obligation_rows
    )
    has_analyzed = any(
        row.get("status") == "analyzed"
        and isinstance(row.get("arms"), list)
        and len(row["arms"]) >= 2
        for row in comparisons
    )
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
        "signed_terms": signed_term_records,
        "compiled_mode": mode,
        "done": [*state.get("done", []), step],
    }


def _replan_state(archive, settings, request, contract, state: State) -> dict:
    return _solve_state(archive, settings, request, contract, state, step="replan")


def _after_completeness(state: State) -> str:
    if state.get("gaps") and state.get("interpret_round", 0) <= 1:
        return "interpret"
    return next_tool(
        state.get("contract", {}),
        state.get("done", []),
        str((state.get("request") or {}).get("question") or ""),
    )


def _after_tool(state: State) -> str:
    return next_tool(
        state.get("contract", {}),
        state.get("done", []),
        str((state.get("request") or {}).get("question") or ""),
    )


def _after_evaluate(state: State, settings: Settings) -> str:
    audit = state.get("completion_audit") or {}
    attempts = state.get("repair_attempts", 0)
    if audit.get("passed") or attempts >= settings.max_repair_attempts:
        return END
    if audit.get("requires_replan") or state.get("decision_state_dirty"):
        return "repair"
    if not audit.get("repairable_missing_fields"):
        return END
    return "repair"


def _signed_term_map(records: list[dict]) -> dict[tuple[str, str], Decimal]:
    result = {}
    for record in records:
        if not isinstance(record, dict) or record.get("unit_contribution_usd") is None:
            continue
        result[(str(record.get("ad_id")), str(record.get("scope_id")))] = Decimal(
            str(record["unit_contribution_usd"])
        )
    return result


def _financial_terms_required(
    request: MarketingRequest,
    contract,
    account_terms: list[dict] | None = None,
) -> bool:
    """Require numeric signed terms only when the request actually asks for them."""

    obligations = contract.obligations if hasattr(contract, "obligations") else contract.get("obligations", [])
    for item in obligations:
        kind = (
            item.get("obligation_type")
            if isinstance(item, dict)
            else getattr(item.obligation_type, "value", item.obligation_type)
        )
        if kind == "resolve_financial_terms":
            requirement_type = (
                item.get("requirement_type")
                if isinstance(item, dict)
                else getattr(item, "requirement_type", None)
            )
            source = (
                item.get("source_text", "")
                if isinstance(item, dict)
                else getattr(item, "source_text", "")
            )
            description = (
                item.get("description", "")
                if isinstance(item, dict)
                else getattr(item, "description", "")
            )
            if _numeric_financial_term_text(requirement_type, f"{source} {description}"):
                return True
            if any(
                isinstance(row, dict) and row.get("classification") == "numeric_financial_term"
                for row in account_terms or []
            ):
                return True
    # A request can state the indivisible booking in a budget/allocation
    # obligation without creating a separate financial-term obligation.  The
    # retrieved numeric signed records are still required by the solver to
    # enforce the hard reservation price and must therefore activate term
    # retrieval independently of the model's obligation label.
    if any(
        isinstance(row, dict) and row.get("classification") == "numeric_financial_term"
        for row in account_terms or []
    ):
        return True
    return bool(
        _numeric_financial_term_text(None, request.question or "")
    )


def _numeric_financial_term_text(requirement_type: str | None, text: str) -> bool:
    if str(requirement_type or "").casefold() in {
        "numeric_financial_term",
        "signed_contribution",
        "unit_contribution",
        "block_price",
    }:
        return True
    return bool(
        re.search(
            r"(?:signed\s+(?:contribution|unit\s+contribution|block\s+price)|"
            r"unit\s+contribution|block\s+price|per\s+(?:qualifying\s+)?unit|"
            r"numeric\s+(?:financial|account)\s+term)",
            text or "",
            re.I,
        )
        and (
            re.search(r"\$\s*\d|\b\d+(?:\.\d+)?\s*(?:usd|dollars?|per\s+month)", text or "", re.I)
            or re.search(r"\b(signed|contractual)\b", text or "", re.I)
        )
    )


def _portfolio_cap_usd(request: MarketingRequest, contract) -> tuple[Decimal | None, list[str]]:
    """Read a sourced global portfolio cap from the typed contract.

    The contract schema has no free-form solver hook.  A cap is therefore
    usable only when the model supplied a confirmed portfolio constraint whose
    quote occurs in the request and whose value contains a monetary amount.
    Unparsed or unsupported constraints are reported instead of silently
    disappearing from the feasible region.
    """
    constraints = contract.constraints if hasattr(contract, "constraints") else contract.get("constraints", [])
    cap: Decimal | None = None
    notes: list[str] = []
    for item in constraints or []:
        kind = item.constraint_type if hasattr(item, "constraint_type") else item.get("constraint_type")
        kind = getattr(kind, "value", kind)
        if kind != ConstraintType.PORTFOLIO.value:
            continue
        source_text = item.source_text if hasattr(item, "source_text") else str(item.get("source_text") or "")
        uncertainty = item.uncertainty_status if hasattr(item, "uncertainty_status") else item.get("uncertainty_status", "confirmed")
        if source_text and source_text not in (request.question or ""):
            notes.append("rejected portfolio constraint: quote is not in the question")
            continue
        if uncertainty != "confirmed":
            notes.append("rejected portfolio constraint: applicability is not confirmed")
            continue
        raw_value = item.value if hasattr(item, "value") else item.get("value")
        raw = str(raw_value or source_text)
        match = re.search(r"(?<![A-Za-z])\$?([0-9][0-9,]*(?:\.\d+)?)", raw)
        if not match:
            notes.append("unresolved portfolio constraint: no monetary cap")
            continue
        parsed = Decimal(match.group(1).replace(",", ""))
        cap = parsed if cap is None else min(cap, parsed)
    return cap, notes


def _request_signed_terms(request: MarketingRequest, placements) -> list:
    """Extract explicitly quoted per-unit terms from the request text.

    This is provenance-preserving parsing, not a case lookup: only a dollar
    amount immediately paired with an ad ID in the signed-term sentence is
    accepted, and the complete source sentence is retained in ``source_text``.
    """

    question = request.question or ""
    matches = re.finditer(
        r"\$(\d+(?:\.\d+)?)(?:\s+per\s+qualifying\s+unit)?\s+for\s+(ad_[A-Za-z0-9_-]+)",
        question,
        re.I,
    )
    values = {match.group(2): Decimal(match.group(1)) for match in matches}
    if not values:
        return []
    source_text = next(
        (
            sentence.strip()
            for sentence in re.split(r"(?<=[.!?])\s+", question)
            if "signed contribution" in sentence.casefold() and "$" in sentence
        ),
        question,
    )
    scope_ids = sorted({placement.scope_id for placement in placements if placement.ad_id in values})
    return [
        SignedTerm(
            ad_id=ad_id,
            scope_id=scope_id,
            unit_contribution_usd=value,
            source_text=source_text,
        )
        for ad_id, value in sorted(values.items())
        for scope_id in scope_ids
        if any(placement.ad_id == ad_id and placement.scope_id == scope_id for placement in placements)
    ]


def _solve(archive, settings, request, contract, calls, *, account_terms=None):
    notes: list[str] = []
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
    portfolio_cap, portfolio_notes = _portfolio_cap_usd(request, contract)
    notes.extend(rejected + mode_notes + portfolio_notes)
    financial_required = _financial_terms_required(request, contract, account_terms)
    accepted_terms = []
    if financial_required:
        placements = build_placements(archive, request)
        packets = _limit_packets(archive, request, placements)
        terms, usage = read_signed_terms(settings, packets)
        for term in terms.terms:
            corpus = next(
                (
                    item["reason"]
                    for item in packets
                    if item["ad_id"] == term.ad_id and item["scope_id"] == term.scope_id
                ),
                "",
            )
            problem = accept_term(term, corpus)
            if problem:
                notes.append(f"{term.ad_id}|{term.scope_id}: {problem}")
            else:
                accepted_terms.append(term)
        request_terms = _request_signed_terms(request, placements)
        for request_term in request_terms:
            existing = next(
                (term for term in accepted_terms if term.ad_id == request_term.ad_id and term.scope_id == request_term.scope_id),
                None,
            )
            if existing is None:
                accepted_terms.append(request_term)
            elif existing.unit_contribution_usd is None:
                accepted_terms.remove(existing)
                accepted_terms.append(existing.model_copy(update={"unit_contribution_usd": request_term.unit_contribution_usd}))
        calls = calls + [
            {
                "purpose": "signed_terms",
                **usage,
                "term_count": len(terms.terms),
                "validated_terms_count": len(accepted_terms),
                "term_records": [
                    {
                        "ad_id": term.ad_id,
                        "scope_id": term.scope_id,
                        "block_price_usd": str(term.block_price_usd) if term.block_price_usd is not None else None,
                        "unit_contribution_usd": str(term.unit_contribution_usd) if term.unit_contribution_usd is not None else None,
                        "source_text": term.source_text,
                    }
                    for term in accepted_terms
                ],
            }
        ]
    signed_term_records = [term.model_dump(mode="json") for term in accepted_terms]
    term_map = _signed_term_map(signed_term_records)
    base = build_plan(
        archive,
        request,
        signed_terms=term_map,
        require_signed_terms=financial_required,
        portfolio_cap_usd=portfolio_cap,
    )
    notes = list(base.diagnostics) + notes + rejected + mode_notes
    if mode == "analysis_only":
        plan = base.model_copy(
            update={
                "allocations": [],
                "unallocated_budget_usd": request.budget_usd.quantize(Decimal("0.01")),
                "diagnostics": notes + ["analysis_only"],
            }
        )
        return plan, plan.diagnostics, calls, [], mode, signed_term_records
    if mode == "exclusive_block":
        placements = build_placements(archive, request)
        maximum = contract.maximum_selected_options
        if maximum is None and any(item.constraint_type == ConstraintType.MUTUAL_EXCLUSION for item in accepted):
            maximum = 1
        allocations, extra, _blocks = joint_exclusive_choice(
            request,
            placements,
            accepted_terms,
            max_selected_options=maximum,
            portfolio_cap_usd=portfolio_cap,
        )
        spent = sum((row.allocation_usd for row in allocations), Decimal("0"))
        remaining = (request.budget_usd - spent).quantize(Decimal("0.01"))
        rationale = (
            f"Objective {request.objective}. "
            f"Allocated {spent} USD to {len(allocations)} placements using confirmed "
            f"{request.success_event} counts published by {request.as_of}. "
            f"Unallocated {remaining} USD."
        )
        plan = base.model_copy(
            update={
                "allocations": allocations,
                "unallocated_budget_usd": remaining,
                "rationale": rationale,
                "diagnostics": notes + extra + ["exclusive_block"],
            }
        )
        placement_by_key = {
            f"{placement.ad_id}|{placement.scope_id}": placement
            for placement in placements
        }
        calculations = []
        for block in _blocks:
            placement = placement_by_key.get(block.key)
            calculations.append(
                {
                    "calculation_id": f"counterfactual:{block.key}",
                    "operation": "counterfactual_whole_block_projection",
                    "inputs": {
                        "historical_spend_usd": str(placement.spend_usd) if placement else None,
                        "historical_confirmed_outcomes": placement.outcome_count if placement else None,
                        "reservation_price": str(block.block_price_usd),
                        "projected_whole_outcomes": block.projected_outcomes,
                    },
                    "rounding": "floor",
                    "result": None if block.net_value_usd is None else str(block.net_value_usd),
                    "status": "projected",
                    "interpretation": "projected whole-block result, not a newly observed outcome",
                    "source_ids": [block.key],
                }
            )
        return plan, plan.diagnostics, calls, calculations, mode, signed_term_records
    notes.append("continuous")
    return base.model_copy(update={"diagnostics": notes}), notes, calls, [], mode, signed_term_records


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
