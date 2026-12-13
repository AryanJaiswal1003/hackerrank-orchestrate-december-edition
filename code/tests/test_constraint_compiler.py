from decimal import Decimal

from agent.constraint_compiler import compile_allocation_mode, quote_supported, supported_constraints
from schemas.contract import ConstraintType, DecisionContract, Obligation, SemanticConstraint
from schemas.models import MarketingRequest


def _request(question: str, budget: str = "180") -> MarketingRequest:
    return MarketingRequest(
        case_id="synthetic",
        campaign_id="campaign_x",
        question=question,
        as_of="2026-01-01",
        decision_deadline="2026-01-02",
        budget_usd=Decimal(budget),
        objective="cost_per_outcome",
        success_event="order",
        secondary_metric="return_rate",
        secondary_operator="<=",
        secondary_limit_pct=Decimal("10"),
    )


def _contract(mode: str, constraints: list[SemanticConstraint] | None = None) -> DecisionContract:
    return DecisionContract(
        allocation_mode=mode,
        allow_partial_allocation=True,
        obligations=[
            Obligation(
                obligation_id="1",
                obligation_type="inspect_creative",
                description="Inspect the video",
                source_text="Inspect the video opening.",
            )
        ],
        constraints=constraints or [],
    )


def test_positive_budget_stays_divisible_when_the_model_says_exclusive():
    question = "Choose the better advertisement and inspect the video opening."
    request = _request(question)
    contract = _contract("exclusive_block")
    mode, notes = compile_allocation_mode(request, contract, [])
    assert mode == "continuous"
    assert any("rejected model mode exclusive_block" in note for note in notes)


def test_creative_request_does_not_become_analysis_only():
    question = "Compare the completed test and propose an opening edit."
    request = _request(question, "165")
    mode, _notes = compile_allocation_mode(request, _contract("analysis_only"), [])
    assert mode == "continuous"


def test_zero_budget_is_analysis_only():
    request = _request("Explain the video.", "0")
    mode, notes = compile_allocation_mode(request, _contract("continuous"), [])
    assert mode == "analysis_only"
    assert "budget is zero" in notes


def test_unquoted_exclusive_constraint_is_rejected():
    question = "Split the budget across the eligible placements."
    constraint = SemanticConstraint(
        constraint_id="c1",
        constraint_type=ConstraintType.MUTUAL_EXCLUSION,
        source_text="Book at most one complete reservation.",
    )
    kept, notes = supported_constraints(question, [constraint], {constraint.source_text: True})
    assert kept == []
    assert notes
    mode, _mode_notes = compile_allocation_mode(_request(question), _contract("exclusive_block", [constraint]), kept)
    assert mode == "continuous"


def test_quoted_indivisible_booking_selects_one_block():
    sentence = "Book at most one complete reservation and do not split it."
    question = f"Use the signed price. {sentence}"
    constraint = SemanticConstraint(
        constraint_id="c1",
        constraint_type=ConstraintType.FIXED_BOOKING,
        source_text=sentence,
    )
    assert quote_supported(sentence, question)
    kept, notes = supported_constraints(question, [constraint], {sentence: True})
    assert kept == [constraint]
    assert notes == []
    mode, _mode_notes = compile_allocation_mode(_request(question), _contract("continuous", [constraint]), kept)
    assert mode == "exclusive_block"


def test_a_closed_market_quote_is_not_an_indivisible_booking():
    sentence = "Boston is closed for this buy."
    question = f"Store ops needs a booking today. {sentence}"
    constraint = SemanticConstraint(
        constraint_id="c1",
        constraint_type=ConstraintType.FIXED_BOOKING,
        source_text=sentence,
    )
    kept, notes = supported_constraints(question, [constraint], {sentence: True})
    assert kept == []
    assert any("booking restriction" in note for note in notes)
    mode, _notes = compile_allocation_mode(_request(question), _contract("exclusive_block", [constraint]), kept)
    assert mode == "continuous"


def test_choosing_the_better_ad_does_not_apply_as_exclusion():
    sentence = "Choose the better advertisement for each market."
    question = f"{sentence} Split the remaining budget."
    constraint = SemanticConstraint(
        constraint_id="c1",
        constraint_type=ConstraintType.MUTUAL_EXCLUSION,
        source_text=sentence,
    )
    kept, notes = supported_constraints(question, [constraint], {sentence: True})
    assert kept == []
    assert any("booking restriction" in note for note in notes)
    mode, _mode_notes = compile_allocation_mode(_request(question), _contract("exclusive_block", [constraint]), kept)
    assert mode == "continuous"
