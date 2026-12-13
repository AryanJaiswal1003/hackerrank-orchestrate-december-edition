"""Synthetic integration diagnostics for constraint and output edge cases."""

from __future__ import annotations

import json
from decimal import Decimal
from fractions import Fraction

from agent.constraint_compiler import compile_allocation_mode, supported_constraints
from computation.metrics import threshold_holds
from evaluation.comparison_taxonomy import validate_output_row, validate_proposed_contract
from evaluation.completion import audit_completion
from optimization.continuous import ContinuousCandidate, allocate_continuous
from optimization.discrete import BlockChoice, choose_exclusive_block, projected_whole_outcomes
from planning.exclusive import accept_term
from schemas.contract import ConstraintType, DecisionContract, SemanticConstraint, SignedTerm
from schemas.models import MarketingRequest


def _request() -> MarketingRequest:
    return MarketingRequest(
        case_id="synthetic_case",
        campaign_id="synthetic_campaign",
        question="Use the current audience and propose a future creative test.",
        as_of="2026-12-13",
        decision_deadline="2026-12-20",
        budget_usd=Decimal("100"),
        objective="cost_per_outcome",
        success_event="fulfilled_order",
        secondary_metric="failure_rate",
        secondary_operator="<=",
        secondary_limit_pct=Decimal("10"),
    )


def run_complex_diagnostics() -> dict[str, bool]:
    request = _request()
    fixed = SemanticConstraint(
        constraint_id="fixed",
        constraint_type=ConstraintType.FIXED_BOOKING,
        source_text="Book one complete reservation; do not split it.",
    )
    contract = DecisionContract(
        allocation_mode="continuous",
        allow_partial_allocation=False,
        obligations=[],
        constraints=[fixed],
    )
    accepted, _notes = supported_constraints(
        "Book one complete reservation; do not split it.",
        [fixed],
        {fixed.source_text: True},
    )
    mode, _mode_notes = compile_allocation_mode(request, contract, accepted)
    continuous = allocate_continuous(
        [
            ContinuousCandidate("a", Fraction(4), "market_a", Decimal("40")),
            ContinuousCandidate("b", Fraction(3), "market_a", Decimal("40")),
            ContinuousCandidate("c", Fraction(5), "market_b", Decimal("100")),
        ],
        Decimal("100"),
        {"market_a": Decimal("50"), "market_b": Decimal("30")},
    )
    proposal = {
        "status": "proposed",
        "comparison_id": None,
        "arms": ["current", "edited"],
        "varied": ["opening scene"],
        "held_fixed": ["audience", "offer", "placement"],
        "decision_rule": "Switch if cost_per_outcome is lower and failure_rate stays at or below the limit.",
        "primary_metric": "cost_per_outcome",
        "protected_metric": "failure_rate",
    }
    audit_state = {
        "request": request.model_dump(mode="json"),
        "contract": {
            "obligations": [
                {"obligation_id": "creative", "obligation_type": "inspect_creative", "source_text": "Inspect the creative."},
                {"obligation_id": "experiment", "obligation_type": "propose_experiment", "source_text": "Propose a future test."},
            ]
        },
        "plan": {
            "creative_recommendations_json": json.dumps([{"proposed_change": "Keep the inspected opening.", "reference": "creative.jpg"}]),
            "comparisons_json": json.dumps([proposal]),
            "evidence_refs_json": json.dumps([{"source_id": "creative.jpg", "detail": "inspected media"}]),
        },
        "creative": [{"description": "Observed opening", "path": "creative.jpg"}],
        "comparisons": [proposal],
        "calls": [],
        "calculations": [],
        "gaps": [],
    }
    audit = audit_completion(audit_state, {"passed": True, "failures": []})
    return {
        "fixed_reservation_mode": mode == "exclusive_block",
        "whole_block_selection": choose_exclusive_block(
            [BlockChoice("small", Decimal("40"), 4, None), BlockChoice("large", Decimal("60"), 7, None)],
            objective="max_confirmed_outcomes",
        ).key == "large",
        "multiple_discrete_candidates": continuous.amounts_usd == {
            "c": Decimal("30.00"),
            "a": Decimal("40.00"),
            "b": Decimal("10.00"),
        },
        "bundle_projection": projected_whole_outcomes(Decimal("50"), 10, Decimal("80")) == 6,
        "portfolio_market_limits": continuous.unallocated_usd == Decimal("20.00"),
        "signed_terms": accept_term(
            SignedTerm(
                ad_id="ad",
                scope_id="scope",
                block_price_usd=Decimal("40"),
                unit_contribution_usd=Decimal("12"),
                source_text="The complete block is $40 and contributes $12 per order.",
            ),
            "The complete block is $40 and contributes $12 per order.",
        )
        is None,
        "whole_outcome_projection": projected_whole_outcomes(Decimal("10"), 1, Decimal("30")) == 0,
        "minimum_evidence": bool(audit["obligations"][0]["verification_refs"]),
        "creative_eligibility": audit["obligations"][0]["status"] == "verified",
        "conditional_experiment": (
            validate_output_row(proposal, "proposed_experiment")[0]
            and validate_proposed_contract(proposal, request.model_dump(mode="json"))[0]
        ),
        "secondary_limit_operator": threshold_holds(Fraction(8), "<=", Fraction(10)) is True,
    }
