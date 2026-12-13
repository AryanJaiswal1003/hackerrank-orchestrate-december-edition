"""Typed request and output records. Field names match the published CSV contracts."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class MarketingRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    case_id: str
    campaign_id: str
    question: str
    as_of: str
    decision_deadline: str
    budget_usd: Decimal
    objective: str
    success_event: str
    outcome_value_usd: Optional[Decimal] = None
    incentive_cost_usd: Optional[Decimal] = None
    secondary_metric: str
    secondary_operator: str
    secondary_limit_pct: Decimal


class Allocation(BaseModel):
    ad_variant_id: str
    scope_id: str
    allocation_usd: Decimal


class MetricValue(BaseModel):
    name: str
    value: Optional[float]
    unit: str
    status: str


class SecondaryMetricValue(MetricValue):
    operator: str
    limit: float
    meets_limit: Optional[bool]
    numerator: Optional[int] = None
    denominator: Optional[int] = None


class DecisionMetric(BaseModel):
    ad_variant_id: str
    scope_id: str
    primary: MetricValue
    secondary: SecondaryMetricValue
    qualifying_outcomes: Optional[int] = None
    spend_usd: Optional[Decimal] = None


class EvidenceRef(BaseModel):
    source_id: str
    detail: str


class Plan(BaseModel):
    case_id: str
    allocations: list[Allocation]
    unallocated_budget_usd: Decimal
    decision_metrics: list[DecisionMetric]
    creative_recommendations: list[dict] = Field(default_factory=list)
    comparisons: list[dict] = Field(default_factory=list)
    evidence_refs: list[EvidenceRef]
    rationale: str
    diagnostics: list[str] = Field(default_factory=list)
