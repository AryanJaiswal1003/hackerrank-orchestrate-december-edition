"""Continuous budget allocation under linear historical rates.

Upper bounds only: total budget, one cap per scope, one cap per ad-in-scope,
and an optional fulfillment cap. For a linear objective those bounds make the
next dollar always belong on the highest remaining marginal value, so the
greedy fill matches the linear program. Mutual exclusion and fixed reservation
prices are not this problem and are refused.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from typing import Optional

from scipy.optimize import linprog


CENT = Decimal("0.01")


def to_cents(value: Decimal) -> int:
    return int((value * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def from_cents(cents: int) -> Decimal:
    return (Decimal(cents) / Decimal(100)).quantize(CENT)


@dataclass(frozen=True)
class ContinuousCandidate:
    key: str
    marginal_per_dollar: Fraction
    scope_key: str
    upper_usd: Decimal


@dataclass
class ContinuousResult:
    amounts_usd: dict[str, Decimal]
    unallocated_usd: Decimal
    solver: str
    diagnostics: list[str] = field(default_factory=list)


def _nonnegative(value: Optional[Decimal], budget: Decimal) -> Decimal:
    if value is None:
        return budget
    if value < 0:
        raise ValueError("upper bound is negative")
    return value


def allocate_continuous(
    candidates: list[ContinuousCandidate],
    budget_usd: Decimal,
    scope_caps_usd: dict[str, Optional[Decimal]],
    *,
    portfolio_cap_usd: Optional[Decimal] = None,
) -> ContinuousResult:
    """Fill the highest positive marginal value first, up to each upper bound."""
    if budget_usd < 0:
        raise ValueError("budget is negative")
    budget_cents = to_cents(budget_usd)
    if portfolio_cap_usd is not None and portfolio_cap_usd < 0:
        raise ValueError("portfolio cap is negative")
    portfolio_left = (
        min(budget_cents, to_cents(portfolio_cap_usd))
        if portfolio_cap_usd is not None else budget_cents
    )
    scope_left = {
        key: to_cents(_nonnegative(cap, budget_usd)) for key, cap in scope_caps_usd.items()
    }
    ordered = sorted(
        candidates,
        key=lambda candidate: (-candidate.marginal_per_dollar, candidate.key),
    )
    amounts = {candidate.key: 0 for candidate in ordered}
    diagnostics: list[str] = []
    for candidate in ordered:
        if candidate.marginal_per_dollar <= 0:
            diagnostics.append(f"{candidate.key}: non_positive_marginal")
            continue
        scope_room = scope_left.get(candidate.scope_key, budget_cents)
        room = min(budget_cents, portfolio_left, scope_room, to_cents(candidate.upper_usd))
        if room <= 0:
            diagnostics.append(f"{candidate.key}: no_remaining_room")
            continue
        amounts[candidate.key] = room
        budget_cents -= room
        portfolio_left -= room
        if candidate.scope_key in scope_left:
            scope_left[candidate.scope_key] -= room
    spent = sum(amounts.values())
    return ContinuousResult(
        amounts_usd={key: from_cents(cents) for key, cents in amounts.items() if cents > 0},
        unallocated_usd=from_cents(to_cents(budget_usd) - spent),
        solver="greedy_linear_upper_bounds",
        diagnostics=diagnostics,
    )


def allocate_linprog(
    candidates: list[ContinuousCandidate],
    budget_usd: Decimal,
    scope_caps_usd: dict[str, Optional[Decimal]],
    *,
    portfolio_cap_usd: Optional[Decimal] = None,
) -> ContinuousResult:
    """Same feasible region, solved with scipy.optimize.linprog.

    Used to check the greedy fill. Returns dollar amounts rounded to cents.
    """
    if not candidates:
        return ContinuousResult({}, budget_usd, solver="scipy.optimize.linprog")
    positive = [candidate for candidate in candidates if candidate.marginal_per_dollar > 0]
    if not positive:
        return ContinuousResult({}, budget_usd, solver="scipy.optimize.linprog")
    cost = [-float(candidate.marginal_per_dollar) for candidate in positive]
    bounds = [(0, float(_nonnegative(candidate.upper_usd, budget_usd))) for candidate in positive]
    rows = [[1.0] * len(positive)]
    limits = [float(budget_usd)]
    if portfolio_cap_usd is not None:
        rows.append([1.0] * len(positive))
        limits.append(float(portfolio_cap_usd))
    scopes = sorted({candidate.scope_key for candidate in positive})
    for scope_key in scopes:
        cap = scope_caps_usd.get(scope_key)
        if cap is None:
            continue
        rows.append([1.0 if candidate.scope_key == scope_key else 0.0 for candidate in positive])
        limits.append(float(cap))
    solved = linprog(cost, A_ub=rows, b_ub=limits, bounds=bounds, method="highs")
    if not solved.success:
        raise RuntimeError(solved.message)
    amounts: dict[str, Decimal] = {}
    for candidate, raw in zip(positive, solved.x):
        cents = to_cents(Decimal(str(raw)))
        if cents > 0:
            amounts[candidate.key] = from_cents(cents)
    spent = sum(amounts.values(), Decimal("0"))
    return ContinuousResult(
        amounts_usd=amounts,
        unallocated_usd=(budget_usd - spent).quantize(CENT),
        solver="scipy.optimize.linprog",
    )
