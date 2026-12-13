from __future__ import annotations

import json
from decimal import Decimal

from agent.route import next_tool
from agent.briefs import retrieve_account_conditions, retrieve_campaign_brief
from data_access.archive import CampaignArchive
from evaluation.comparison_taxonomy import COMPLETED_EXPERIMENT, PROPOSED_EXPERIMENT, validate_output_row
from evaluation.obligation_verifier import _comparison_complete, _counterfactual_complete, _qualitative_account_terms_complete, verify_obligation
from evaluation.completion import repair_requires_replan
from evaluation.synthesis import _uncertainty_clause
from evaluation.structural import rationale_totals_consistent, verify_plan
from optimization.discrete import BlockChoice, choose_exclusive_block
from planning.eligibility import cta_compatible
from planning.exclusive import joint_exclusive_choice
from planning.baseline import Placement, build_plan
from schemas.contract import DecisionContract, Obligation, ObligationType, SignedTerm
from schemas.models import MarketingRequest
from agent.graph import _financial_terms_required, _request_signed_terms
from computation.counterfactual import _secondary_event_reversal
from schemas.models import MetricValue, SecondaryMetricValue, DecisionMetric, Plan


def _state(**overrides):
    state = {
        "request": {
            "question": "The proposed creative comparison should affect today's spend.",
            "objective": "cost_per_outcome",
            "secondary_metric": "bad_rate",
            "secondary_operator": "<=",
            "secondary_limit_pct": "8",
            "as_of": "2026-01-27",
        },
        "plan": {
            "comparisons_json": "[]",
            "decision_metrics_json": json.dumps([
                {"ad_variant_id": "ad_a", "primary": {"name": "cost_per_outcome", "value": 5, "status": "confirmed"}, "secondary": {"name": "bad_rate", "value": None, "status": "pending"}},
            ]),
            "evidence_refs_json": json.dumps([{"source_id": "report_a", "detail": "settled"}]),
            "rationale": "The pending protected metric is uncertain; switching would require it to settle and change the ranking.",
        },
        "comparisons": [],
        "calculations": [],
    }
    state.update(overrides)
    return state


def test_equal_historical_comparison_is_substantive():
    from evaluation.obligation_verifier import _historical_complete

    state = _state(
        plan={
            "decision_metrics_json": json.dumps([
                {"ad_variant_id": "ad_a", "scope": {"scope_id": "s1"}, "primary": {"name": "cost_per_outcome", "value": 4.4, "status": "confirmed"}, "secondary": {"name": "bad_rate", "value": 2, "status": "confirmed"}},
                {"ad_variant_id": "ad_b", "scope": {"scope_id": "s2"}, "primary": {"name": "cost_per_outcome", "value": 4.4, "status": "confirmed"}, "secondary": {"name": "bad_rate", "value": 2, "status": "confirmed"}},
            ]),
            "evidence_refs_json": json.dumps([{"source_id": "r1", "detail": "historical"}]),
            "rationale": "The comparison is observational; the primary values are equal, so the records do not establish a winner.",
        }
    )
    ok, _, _ = _historical_complete(state, state["plan"], state["request"])
    assert ok


def test_analyze_proposed_comparison_uses_proposed_contract():
    state = _state(
        contract={"obligations": []},
        comparisons=[],
        plan={
            "comparisons_json": json.dumps([{
                "status": "proposed", "comparison_id": None, "arms": ["current", "changed"],
                "varied": ["opening scene"], "held_fixed": ["audience", "event"],
                "decision_rule": "Switch if cost_per_outcome is lower and bad_rate <= 8% after both arms settle.",
                "primary_metric": "cost_per_outcome", "protected_metric": "bad_rate",
            }]),
            "evidence_refs_json": "[]",
        },
    )
    item = {"obligation_type": "analyze_comparison", "source_text": "The proposed creative comparison should affect today's spend."}
    ok, _, reason = _comparison_complete(state, state["plan"], item, "analyze_comparison")
    assert ok, reason


def test_completed_comparison_requires_metrics_for_both_arms():
    row = {
        "status": "analyzed", "comparison_id": "cmp", "arms": ["A", "B"],
        "varied": ["creative"], "held_fixed": ["audience"], "finding": "A is lower.",
    }
    ok, failures = validate_output_row(row, COMPLETED_EXPERIMENT)
    assert not ok
    assert any("primary metrics" in failure for failure in failures)


def test_uncertainty_clause_uses_actual_unsettled_status():
    clause = _uncertainty_clause(_state(), "Specify what would justify switching and whether the readout supports it.")
    assert "pending" in clause
    assert "would require" in clause
    assert "report_a" in clause


def test_whole_block_counterfactual_is_recognized():
    state = _state(
        calculations=[{
            "calculation_id": "counterfactual:ad|scope",
            "operation": "counterfactual_whole_block_projection",
            "inputs": {"reservation_price": "50", "projected_whole_outcomes": 4},
            "status": "projected",
        }],
        plan={
            "rationale": "This hypothetical whole-block projection is uncertain until the block settles.",
            "evidence_refs_json": json.dumps([{"source_id": "limit_1", "detail": "quote"}]),
        },
    )
    item = {"source_text": "Run a counterfactual stress test."}
    ok, _, reason = _counterfactual_complete(state, state["plan"], item)
    assert ok, reason


def test_media_question_routes_to_creative_inspection():
    contract = {"obligations": [{"obligation_type": "allocate_budget"}], "allocation_mode": "continuous"}
    assert next_tool(contract, ["retrieve"], "What should we keep visible in the opening frame?") == "creative"


def test_discrete_cost_objective_minimizes_cpa():
    chosen = choose_exclusive_block(
        [BlockChoice("high", Decimal("100"), 20, None), BlockChoice("low", Decimal("20"), 5, None)],
        objective="cost_per_outcome",
    )
    assert chosen and chosen.key == "low"


def test_joint_optimizer_can_combine_block_and_residual_continuous_spend():
    request = MarketingRequest(
        case_id="syn", campaign_id="syn", question="", as_of="2026-01-01", decision_deadline="2026-01-02",
        budget_usd=Decimal("100"), objective="max_confirmed_outcomes", success_event="order",
        secondary_metric="bad", secondary_operator="<=", secondary_limit_pct=Decimal("10"),
    )
    placements = [
        Placement("block_ad", "block_scope", 1, Decimal("100"), Decimal("60"), 10, "confirmed", 0, 100, "confirmed", None),
        Placement("cont_ad", "cont_scope", 1, Decimal("100"), Decimal("50"), 5, "confirmed", 0, 100, "confirmed", None),
    ]
    terms = [SignedTerm(ad_id="block_ad", scope_id="block_scope", block_price_usd=Decimal("60"), source_text="$60")]
    allocations, notes, _blocks = joint_exclusive_choice(request, placements, terms)
    assert {(row.ad_variant_id, row.scope_id, row.allocation_usd) for row in allocations} == {
        ("block_ad", "block_scope", Decimal("60")),
        ("cont_ad", "cont_scope", Decimal("40")),
    }
    assert "joint_block_continuous_optimizer" in notes


def test_joint_optimizer_can_select_two_compatible_indivisible_blocks():
    request = MarketingRequest(
        case_id="syn", campaign_id="syn", question="", as_of="2026-01-01", decision_deadline="2026-01-02",
        budget_usd=Decimal("100"), objective="max_confirmed_outcomes", success_event="order",
        secondary_metric="bad", secondary_operator="<=", secondary_limit_pct=Decimal("10"),
    )
    placements = [
        Placement("a", "s1", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 10, "confirmed", None),
        Placement("b", "s2", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 10, "confirmed", None),
    ]
    blocks = [
        BlockChoice("a|s1", Decimal("40"), 4, None, resources=("slot_a",)),
        BlockChoice("b|s2", Decimal("30"), 3, None, resources=("slot_b",)),
    ]
    allocations, _, _ = joint_exclusive_choice(
        request, placements, [], max_selected_options=2, block_choices=blocks
    )
    assert {(row.ad_variant_id, row.scope_id, row.allocation_usd) for row in allocations} == {
        ("a", "s1", Decimal("40")), ("b", "s2", Decimal("30"))
    }


def test_joint_optimizer_rejects_overlapping_bundle_and_preserves_member_amounts():
    request = MarketingRequest(
        case_id="syn", campaign_id="syn", question="", as_of="2026-01-01", decision_deadline="2026-01-02",
        budget_usd=Decimal("130"), objective="max_confirmed_outcomes", success_event="order",
        secondary_metric="bad", secondary_operator="<=", secondary_limit_pct=Decimal("10"),
    )
    placements = [
        Placement("ab", "A", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 10, "confirmed", None),
        Placement("ab", "B", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 10, "confirmed", None),
        Placement("bc", "B", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 10, "confirmed", None),
        Placement("bc", "C", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 10, "confirmed", None),
    ]
    blocks = [
        BlockChoice(
            "bundle_AB", Decimal("70"), 9, None,
            members=("ab|A", "ab|B"), resources=("slot_A", "slot_B"),
            allocation_amounts=(("ab|A", Decimal("40")), ("ab|B", Decimal("30"))),
        ),
        BlockChoice(
            "bundle_BC", Decimal("60"), 10, None,
            members=("bc|B", "bc|C"), resources=("slot_B", "slot_C"),
            allocation_amounts=(("bc|B", Decimal("25")), ("bc|C", Decimal("35"))),
        ),
    ]
    allocations, _, _ = joint_exclusive_choice(request, placements, [], block_choices=blocks)
    assert {(row.ad_variant_id, row.scope_id, row.allocation_usd) for row in allocations} == {
        ("bc", "B", Decimal("25")), ("bc", "C", Decimal("35"))
    }


def test_joint_optimizer_applies_global_portfolio_cap_to_residual_spend():
    request = MarketingRequest(
        case_id="syn", campaign_id="syn", question="", as_of="2026-01-01", decision_deadline="2026-01-02",
        budget_usd=Decimal("100"), objective="max_confirmed_outcomes", success_event="order",
        secondary_metric="bad", secondary_operator="<=", secondary_limit_pct=Decimal("10"),
    )
    placements = [
        Placement("block_ad", "block_scope", 1, Decimal("100"), Decimal("60"), 10, "confirmed", 0, 100, "confirmed", None),
        Placement("cont_ad", "cont_scope", 1, Decimal("100"), Decimal("50"), 5, "confirmed", 0, 100, "confirmed", None),
    ]
    terms = [SignedTerm(ad_id="block_ad", scope_id="block_scope", block_price_usd=Decimal("60"), source_text="$60")]
    allocations, _, _ = joint_exclusive_choice(
        request, placements, terms, portfolio_cap_usd=Decimal("85")
    )
    assert {(row.ad_variant_id, row.scope_id, row.allocation_usd) for row in allocations} == {
        ("block_ad", "block_scope", Decimal("60")), ("cont_ad", "cont_scope", Decimal("25"))
    }


def test_cta_conflict_is_hard_ineligibility():
    assert not cta_compatible("Learn More", "Order now")
    assert cta_compatible("Order now", "Order now")


def test_rationale_totals_cannot_contradict_plan_totals():
    assert rationale_totals_consistent("Allocated 60 USD. Unallocated 40 USD.", Decimal("60"), Decimal("40"))
    assert not rationale_totals_consistent("Allocated 70 USD. Unallocated 30 USD.", Decimal("60"), Decimal("40"))


def test_additional_spend_does_not_accept_secondary_event_calculation():
    state = _state(
        request={**_state()["request"], "question": "Which additional spend can we use before the cutoff?"},
        calculations=[{
            "calculation_id": "counterfactual:wrong",
            "operation": "counterfactual_one_additional_secondary_event",
        }],
    )
    item = {"source_text": "Which additional spend can we use before the cutoff?"}
    ok, _, reason = _counterfactual_complete(state, state["plan"], item)
    assert not ok
    assert "missing" in reason


def test_signed_terms_are_extracted_only_from_explicit_request_text():
    request = MarketingRequest(
        case_id="syn", campaign_id="syn", question=(
            "Signed contribution terms are $22 per qualifying unit for ad_09 and $25 for ad_11."
        ), as_of="2026-01-01", decision_deadline="2026-01-02", budget_usd=Decimal("100"),
        objective="net_value", success_event="order", secondary_metric="bad", secondary_operator="<=",
        secondary_limit_pct=Decimal("10"),
    )
    placements = [
        Placement("ad_09", "scope", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 1, "confirmed", None),
        Placement("ad_11", "scope", 1, Decimal("100"), Decimal("10"), 1, "confirmed", 0, 1, "confirmed", None),
    ]
    terms = _request_signed_terms(request, placements)
    assert {(term.ad_id, term.unit_contribution_usd) for term in terms} == {
        ("ad_09", Decimal("22")), ("ad_11", Decimal("25"))
    }


def test_pydantic_obligation_boundary_is_supported_without_dict_access():
    request = MarketingRequest(
        case_id="syn", campaign_id="syn", question="Reconcile the signed contribution term: $5 per qualifying unit.",
        as_of="2026-01-01", decision_deadline="2026-01-02", budget_usd=Decimal("100"),
        objective="net_value", success_event="order", secondary_metric="bad",
        secondary_operator="<=", secondary_limit_pct=Decimal("10"),
    )
    contract = DecisionContract(
        allocation_mode="continuous",
        allow_partial_allocation=True,
        obligations=[Obligation(
            obligation_id="1",
            obligation_type=ObligationType.RESOLVE_FINANCIAL_TERMS,
                description="Reconcile the signed contribution term: $5 per qualifying unit.",
                source_text="Reconcile the signed contribution term: $5 per qualifying unit.",
        )],
    )
    assert _financial_terms_required(request, contract)


def test_signed_terms_do_not_leave_false_missing_value_diagnostic(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        request = next(r for r in archive.load_requests(dataset_dir / "marketing_requests.csv") if r.case_id == "case_36")
        plan = build_plan(
            archive, request,
            signed_terms={("ad_09", "scope_1379"): Decimal("22"), ("ad_11", "scope_1379"): Decimal("25")},
            require_signed_terms=True,
        )
    assert "net_value_missing_unit_value" not in plan.diagnostics


def test_current_limit_cta_conflict_is_not_fundable(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        request = next(r for r in archive.load_requests(dataset_dir / "marketing_requests.csv") if r.case_id == "case_103")
        plan = build_plan(archive, request)
        verification = verify_plan(archive, request, plan)
    assert all(row.ad_variant_id != "ad_54" for row in plan.allocations)
    assert verification.passed


def test_growing_denominator_counterfactual_does_not_reuse_fixed_denominator():
    plan = Plan(
        case_id="syn",
        allocations=[],
        unallocated_budget_usd=Decimal("0"),
        decision_metrics=[DecisionMetric(
            ad_variant_id="ad", scope_id="s",
            primary=MetricValue(name="max_confirmed_outcomes", value=4, unit="count", status="confirmed"),
            secondary=SecondaryMetricValue(
                name="bad_rate", value=10, unit="percent", status="confirmed", operator="<=", limit=20,
                meets_limit=True, numerator=1, denominator=10,
            ),
            qualifying_outcomes=4, spend_usd=Decimal("10"),
        )], evidence_refs=[], rationale="",
    )
    request = MarketingRequest(
        case_id="syn", campaign_id="syn", question="What if one additional reviewed observation is bad?",
        as_of="2026-01-01", decision_deadline="2026-01-02", budget_usd=Decimal("0"),
        objective="max_confirmed_outcomes", success_event="order", secondary_metric="bad_rate",
        secondary_operator="<=", secondary_limit_pct=Decimal("20"),
    )
    result = _secondary_event_reversal(plan, request)
    assert result and result[0]["inputs"]["denominator_basis"] == "growing"
    assert result[0]["result"] == 18.18


def test_campaign_brief_is_retrieved_by_campaign_id_with_provenance(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        brief = retrieve_campaign_brief(archive, "campaign_06")
    assert brief["source_id"] == "campaign_brief:campaign_06"
    assert brief["path"] == "campaign_briefs/att.md"
    assert brief["context"]["qualifying_outcome"]
    assert "campaign_06" in brief["text"]


def test_generic_account_terms_are_qualitative_not_numeric_financial_terms(dataset_dir):
    request = MarketingRequest(
        case_id="case_127", campaign_id="campaign_06", question="Reconcile the account terms and decide what to reserve.",
        as_of="2026-03-13", decision_deadline="2026-03-17", budget_usd=Decimal("145"),
        objective="cost_per_outcome", success_event="four_distinct_lines_active_and_ports_complete",
        secondary_metric="number_transfer_failure_rate", secondary_operator="<=", secondary_limit_pct=Decimal("10"),
    )
    contract = {"obligations": [{
        "obligation_type": "resolve_financial_terms",
        "description": "Reconcile the account terms.",
        "source_text": "Reconcile the account terms.",
    }]}
    assert not _financial_terms_required(request, contract)
    with CampaignArchive(dataset_dir) as archive:
        terms = retrieve_account_conditions(archive, case_id=request.case_id, as_of=request.as_of)
    assert terms
    assert all(row["classification"] == "qualitative_account_condition" for row in terms)


def test_retrieved_numeric_account_terms_activate_signed_term_path():
    request = MarketingRequest(
        case_id="case_440", campaign_id="campaign_06", question="Book at most one complete block at its signed amount.",
        as_of="2026-03-13", decision_deadline="2026-03-17", budget_usd=Decimal("145"),
        objective="max_confirmed_outcomes", success_event="four_distinct_lines_active_and_ports_complete",
        secondary_metric="number_transfer_failure_rate", secondary_operator="<=", secondary_limit_pct=Decimal("10"),
    )
    contract = {"obligations": [{
        "obligation_type": "allocate_budget",
        "description": "Book at most one complete block at its signed amount.",
        "source_text": "Book at most one complete block at its signed amount.",
    }]}
    assert _financial_terms_required(
        request,
        contract,
        [{"source_id": "ad-limit_710", "classification": "numeric_financial_term"}],
    )


def test_plain_commit_budget_question_does_not_create_financial_term_obligation():
    state = {
        "request": {"campaign_id": "campaign_08", "question": "Can we commit the last $155 today?"},
        "account_terms": [],
        "plan": {"evidence_refs_json": "[]", "rationale": "Objective cost_per_outcome."},
    }
    item = {
        "obligation_type": "resolve_financial_terms",
        "requirement_type": "financial_term",
        "source_text": "Can we commit the last $155 today?",
        "required": True,
    }
    result = verify_obligation(item, state, {"passed": True, "failures": []}, ("rationale",))
    assert result["status"] == "not_applicable"
    assert result["required"] is False


def test_qualitative_account_terms_can_be_verified_from_limit_records():
    state = {
        "request": {"campaign_id": "campaign_06", "question": "Reconcile the account terms."},
        "account_terms": [{"source_id": "limit_1", "reason": "Rate-card renewal is pending.", "classification": "qualitative_account_condition"}],
    }
    plan = {
        "evidence_refs_json": json.dumps([{"source_id": "limit_1", "detail": "Current account condition."}]),
        "rationale": "The account terms are qualitative: the rate-card renewal is pending, so no numeric signed term is inferred.",
    }
    item = {"source_text": "Reconcile the account terms."}
    ok, refs, reason = _qualitative_account_terms_complete(item, state, plan)
    assert ok, reason
    assert refs == ["limit_1"]


def test_incomplete_qualitative_term_with_existing_reference_is_rationale_only():
    state = {
        "request": {"campaign_id": "campaign_12", "question": "Ramp needs a signed media plan before the demo-buy deadline."},
        "brief": {"campaign_id": "campaign_12", "source_id": "campaign_brief:campaign_12", "text": "Ramp brief", "path": "campaign_briefs/ramp.md", "context": {}},
        "account_terms": [],
        "calls": [{"purpose": "campaign_brief", "status": "success", "source_id": "campaign_brief:campaign_12"}],
        "evidence_catalog": ["campaign_brief:campaign_12"],
        "plan": {
            "evidence_refs_json": json.dumps([{"source_id": "campaign_brief:campaign_12", "detail": "Retrieved brief."}]),
            "rationale": "Objective cost_per_outcome.",
        },
    }
    item = {
        "obligation_id": "obligation_1",
        "obligation_type": "resolve_financial_terms",
        "requirement_type": "financial_term",
        "source_text": "Ramp needs a signed media plan before the demo-buy deadline.",
        "required": True,
    }
    result = verify_obligation(item, state, {"passed": True, "failures": []}, ("rationale", "evidence_refs_json"))
    assert result["status"] == "unresolved"
    assert result["output_fields"] == ["rationale"]

    assert repair_requires_replan(
        {},
        {"missing_content": [
            {"obligation_type": "resolve_financial_terms", "output_fields": result["output_fields"], "reason": result["reason"]},
            {"obligation_type": "analyze_comparison", "output_fields": ["rationale"], "reason": "rationale does not state the comparison implication"},
        ], "verification_failures": []},
    ) is False


def test_decision_critical_repair_requires_replan_but_narrative_repair_does_not():
    assert repair_requires_replan(
        {},
        {"missing_content": [{"output_fields": ["rationale"]}], "verification_failures": []},
    ) is False
    assert repair_requires_replan(
        {},
        {"missing_content": [{"output_fields": ["decision_metrics_json"]}], "verification_failures": []},
    ) is True
    assert repair_requires_replan(
        {},
        {"missing_content": [], "verification_failures": ["creative_cta_mismatch:ad:s"]},
    ) is True
