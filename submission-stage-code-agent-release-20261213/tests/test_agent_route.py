from decimal import Decimal

from agent.route import next_tool
from planning.baseline import Placement
from planning.exclusive import accept_term, exclusive_choice, number_supported
from schemas.contract import SignedTerm
from schemas.models import MarketingRequest


def _placement(**kwargs) -> Placement:
    base = dict(
        eligible=1,
        scope_cap_usd=Decimal("100"),
        spend_usd=Decimal("50"),
        outcome_count=10,
        primary_status="confirmed",
        numerator=1,
        denominator=20,
        secondary_status="confirmed",
        ad_cap_usd=Decimal("100"),
    )
    base.update(kwargs)
    return Placement(**base)


def test_tool_order_changes_with_obligations():
    continuous = {"allocation_mode": "continuous", "obligations": [{"obligation_type": "allocate_budget"}]}
    assert next_tool(continuous, []) == "retrieve"
    assert next_tool(continuous, ["retrieve"]) == "solve"
    creative = {
        "allocation_mode": "analysis_only",
        "obligations": [{"obligation_type": "inspect_creative"}, {"obligation_type": "analyze_comparison"}],
    }
    assert next_tool(creative, ["retrieve"]) == "creative"
    assert next_tool(creative, ["retrieve", "creative"]) == "experiment"
    proposed = {"allocation_mode": "analysis_only", "obligations": [{"obligation_type": "propose_experiment"}]}
    assert next_tool(proposed, []) == "creative"
    assert next_tool(creative, ["retrieve", "creative", "experiment", "solve", "evaluate"]) == "__end__"


def test_exclusive_constraint_is_honored_without_repeating_the_question():
    from agent.obligations import mode_honored

    assert mode_honored("exclusive_block", 1, True)
    assert not mode_honored("exclusive_block", 2, True)
    assert mode_honored("analysis_only", 0, True)
    assert not mode_honored("analysis_only", 1, True)


def test_signed_term_must_quote_the_limit_text():
    corpus = "Contribution is $9.20 per qualifying order. Full $135 booking."
    good = SignedTerm(
        ad_id="ad_101",
        scope_id="scope_340",
        block_price_usd=Decimal("135"),
        unit_contribution_usd=Decimal("9.20"),
        source_text="Contribution is $9.20 per qualifying order. Full $135 booking.",
    )
    assert accept_term(good, corpus) is None
    invented = good.model_copy(update={"unit_contribution_usd": Decimal("50")})
    assert accept_term(invented, corpus)


def test_exclusive_choice_keeps_one_positive_block():
    request = MarketingRequest(
        case_id="synthetic",
        campaign_id="campaign_x",
        question="unused",
        as_of="2026-01-01",
        decision_deadline="2026-01-02",
        budget_usd=Decimal("100"),
        objective="net_value",
        success_event="order",
        secondary_metric="return_rate",
        secondary_operator="<=",
        secondary_limit_pct=Decimal("10"),
        incentive_cost_usd=Decimal("0"),
    )
    placements = [
        _placement(ad_id="a", scope_id="s", outcome_count=10, spend_usd=Decimal("50")),
        _placement(ad_id="b", scope_id="s", outcome_count=4, spend_usd=Decimal("50")),
    ]
    terms = [
        SignedTerm(ad_id="a", scope_id="s", block_price_usd=Decimal("100"), unit_contribution_usd=Decimal("20"), source_text="20"),
        SignedTerm(ad_id="b", scope_id="s", block_price_usd=Decimal("100"), unit_contribution_usd=Decimal("1"), source_text="1"),
    ]
    allocation, _notes, _blocks = exclusive_choice(request, placements, terms)
    assert allocation is not None
    assert allocation.ad_variant_id == "a"
    assert allocation.allocation_usd == Decimal("100")
    assert number_supported(Decimal("9.20"), "Contribution is $9.20")
