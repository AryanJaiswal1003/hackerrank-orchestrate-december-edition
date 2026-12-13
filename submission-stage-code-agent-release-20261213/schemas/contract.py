"""Request obligations. The model fills these. Python does not classify the question."""

from __future__ import annotations

from decimal import Decimal
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class ObligationType(str, Enum):
    RETRIEVE_EVIDENCE = "retrieve_evidence"
    COMPUTE_METRIC = "compute_metric"
    ALLOCATE_BUDGET = "allocate_budget"
    VERIFY_ELIGIBILITY = "verify_eligibility"
    INSPECT_CREATIVE = "inspect_creative"
    ANALYZE_COMPARISON = "analyze_comparison"
    PROPOSE_EXPERIMENT = "propose_experiment"
    RUN_COUNTERFACTUAL = "run_counterfactual"
    PROJECT_OUTCOMES = "project_outcomes"
    RESOLVE_FINANCIAL_TERMS = "resolve_financial_terms"
    EXPLAIN_UNCERTAINTY = "explain_uncertainty"


class ConstraintType(str, Enum):
    """Semantic facts that can change the mathematical allocation problem."""

    CURRENT_ROLLOUT = "current_rollout"
    BUDGET = "budget"
    DIVISIBILITY = "divisibility"
    FIXED_BOOKING = "fixed_booking"
    MUTUAL_EXCLUSION = "mutual_exclusion"
    PORTFOLIO = "portfolio"
    CREATIVE = "creative"
    COMPLETED_COMPARISON = "completed_comparison"
    PROPOSED_EXPERIMENT = "proposed_experiment"
    COUNTERFACTUAL = "counterfactual"
    FINANCIAL_TERM = "financial_term"
    NO_ROLLOUT = "no_rollout"


class Obligation(BaseModel):
    obligation_id: str
    obligation_type: ObligationType
    description: str
    source_text: str
    dependencies: list[str] = Field(default_factory=list)
    evidence_required: list[str] = Field(default_factory=list)
    required: bool = True
    status: str = "open"
    requirement_type: Optional[str] = None
    supporting_request_text: Optional[str] = None
    expected_output_fields: list[str] = Field(default_factory=list)
    calculation_dependencies: list[str] = Field(default_factory=list)
    verification_conditions: list[str] = Field(default_factory=list)
    observed_answer: Optional[str] = None
    verification_status: str = "open"
    failure_diagnostics: list[str] = Field(default_factory=list)
    targeted_repair_operation: Optional[str] = None


class SemanticConstraint(BaseModel):
    """An independently checkable request constraint with provenance."""

    constraint_id: str
    constraint_type: ConstraintType
    source_text: str
    entity: Optional[str] = None
    value: Optional[str] = None
    applicability: Optional[str] = None
    effective_date: Optional[str] = None
    uncertainty_status: str = "confirmed"


class DecisionContract(BaseModel):
    allocation_mode: str
    allow_partial_allocation: bool
    maximum_selected_options: Optional[int] = None
    positive_net_value_required: bool = False
    projection_method: Optional[str] = None
    rounding_method: Optional[str] = None
    obligations: list[Obligation]
    constraints: list[SemanticConstraint] = Field(default_factory=list)
    unresolved: list[str] = Field(default_factory=list)
    compiler_notes: list[str] = Field(default_factory=list)


class Gap(BaseModel):
    omitted_requirement: str
    source_text: str
    category: str = "explanation"


class CompletenessReport(BaseModel):
    complete: bool
    gaps: list[Gap] = Field(default_factory=list)


class SignedTerm(BaseModel):
    ad_id: str
    scope_id: str
    block_price_usd: Optional[Decimal] = None
    unit_contribution_usd: Optional[Decimal] = None
    source_text: str


class SignedTerms(BaseModel):
    terms: list[SignedTerm] = Field(default_factory=list)


class ConstraintEffect(BaseModel):
    source_text: str
    applies: bool


class ConstraintEffects(BaseModel):
    effects: list[ConstraintEffect] = Field(default_factory=list)
