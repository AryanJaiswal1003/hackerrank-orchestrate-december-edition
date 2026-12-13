from evaluation.calibration import run_calibration
from evaluation.comparison_taxonomy import (
    COMPLETED_EXPERIMENT,
    PROPOSED_EXPERIMENT,
    classify_comparison,
    validate_output_row,
    validate_proposed_contract,
)
from evaluation.semantic import explanation_is_substantive, is_question_echo
from computation.counterfactual import one_outcome_reversal
from schemas.models import DecisionMetric, MarketingRequest, MetricValue, Plan, SecondaryMetricValue
from decimal import Decimal


def test_paraphrase_passes_but_literal_request_echo_fails():
    question = "Explain why the remaining budget is unallocated."
    assert is_question_echo(question, question)
    assert explanation_is_substantive(
        question,
        "The signed booking cannot consume the remaining funds, so the balance stays unallocated.",
        evidence_refs=["term_1"],
    )[0]
    assert not explanation_is_substantive(question, question, evidence_refs=["term_1"])[0]


def test_completed_experiment_requires_recorded_identity():
    row = {
        "status": "analyzed",
        "comparison_id": None,
        "arms": ["A", "B"],
        "varied": ["opening"],
        "held_fixed": ["audience"],
        "finding": "B has lower cost.",
    }
    assert not validate_output_row(row, COMPLETED_EXPERIMENT)[0]


def test_proposed_experiment_has_meaningful_switch_rule():
    request = {
        "question": "Propose a future test.",
        "objective": "cost_per_outcome",
        "secondary_metric": "failure_rate",
    }
    invalid = {"decision_rule": "Switch if B wins."}
    assert not validate_proposed_contract(invalid, request)[0]
    valid = {
        "status": "proposed",
        "comparison_id": None,
        "arms": ["current", "edit"],
        "varied": ["opening"],
        "held_fixed": ["audience", "offer"],
        "decision_rule": "Switch if cost_per_outcome is lower and failure_rate stays at or below the limit.",
        "primary_metric": "cost_per_outcome",
        "protected_metric": "failure_rate",
    }
    assert validate_output_row(valid, PROPOSED_EXPERIMENT)[0]
    assert validate_proposed_contract(valid, request)[0]


def test_calibration_has_no_false_positive_or_false_negative():
    result = run_calibration()
    assert result["passed"], result


def test_taxonomy_does_not_force_historical_comparison_into_experiment():
    kinds = classify_comparison("Compare the historical cost per outcome for the two placements.", [])
    assert "historical_placement" in kinds
    assert "completed_experiment" not in kinds


def test_taxonomy_does_not_treat_completed_business_outcome_as_experiment():
    kinds = classify_comparison("Count the first completed trade-in estimate for a supported device.", [])
    assert "completed_experiment" not in kinds


def test_taxonomy_recognizes_an_actual_completed_test():
    kinds = classify_comparison("Explain what the completed A/B test showed.", [])
    assert "completed_experiment" in kinds


def test_counterfactual_recomputes_one_outcome_reversal():
    request = MarketingRequest(
        case_id="case",
        campaign_id="campaign",
        question="Reverse one credited order.",
        as_of="2026-12-13",
        decision_deadline="2026-12-13",
        budget_usd=Decimal("100"),
        objective="net_value",
        success_event="order",
        outcome_value_usd=Decimal("30"),
        incentive_cost_usd=Decimal("5"),
        secondary_metric="returns",
        secondary_operator="<=",
        secondary_limit_pct=Decimal("10"),
    )
    plan = Plan(
        case_id="case",
        allocations=[],
        unallocated_budget_usd=Decimal("100"),
        decision_metrics=[
            DecisionMetric(
                ad_variant_id="ad",
                scope_id="scope",
                primary=MetricValue(name="net_value", value=250, unit="USD", status="confirmed"),
                secondary=SecondaryMetricValue(
                    name="returns", value=5, unit="percent", status="confirmed",
                    operator="<=", limit=10, meets_limit=True,
                ),
                qualifying_outcomes=10,
                spend_usd=Decimal("50"),
            )
        ],
        evidence_refs=[],
        rationale="",
    )
    result = one_outcome_reversal(plan, request)
    assert result[0]["operation"] == "counterfactual_one_outcome_reversed"
    assert result[0]["delta_usd"] == -25.0
    assert result[0]["result"] == 225.0


def test_counterfactual_recomputes_one_additional_secondary_event():
    request = MarketingRequest(
        case_id="case",
        campaign_id="campaign",
        question="Stress-test the reviewed return rate by counting one additional return.",
        as_of="2026-12-13",
        decision_deadline="2026-12-13",
        budget_usd=Decimal("100"),
        objective="cost_per_outcome",
        success_event="kept_order",
        secondary_metric="return_rate",
        secondary_operator="<=",
        secondary_limit_pct=Decimal("10"),
    )
    plan = Plan(
        case_id="case",
        allocations=[],
        unallocated_budget_usd=Decimal("100"),
        decision_metrics=[
            DecisionMetric(
                ad_variant_id="ad",
                scope_id="scope",
                primary=MetricValue(name="cost_per_outcome", value=5, unit="USD", status="confirmed"),
                secondary=SecondaryMetricValue(
                    name="return_rate", value=6.25, unit="percent", status="confirmed",
                    operator="<=", limit=10, meets_limit=True, numerator=1, denominator=16,
                ),
                qualifying_outcomes=10,
                spend_usd=Decimal("50"),
            )
        ],
        evidence_refs=[],
        rationale="",
    )
    result = one_outcome_reversal(plan, request)
    secondary = next(row for row in result if row["operation"] == "counterfactual_one_additional_secondary_event")
    assert secondary["result"] == 12.5
    assert secondary["status"] == "hypothetical"
