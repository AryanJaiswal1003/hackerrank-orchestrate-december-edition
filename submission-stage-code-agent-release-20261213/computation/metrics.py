"""Deterministic metric arithmetic.

Formulas are generic. Callers supply the counts the request's success event
and secondary metric already identified. This module does not choose which
records qualify.
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_EVEN
from fractions import Fraction
from typing import Optional


def _fraction(numerator: int, denominator: int) -> Fraction:
    if denominator == 0:
        raise ZeroDivisionError("denominator is zero")
    return Fraction(numerator, denominator)


def percent_rate(numerator: Optional[int], denominator: Optional[int]) -> Optional[Fraction]:
    """Numerator / denominator × 100. A missing count or a zero denominator is undefined."""
    if numerator is None or denominator is None or denominator == 0:
        return None
    return _fraction(numerator, denominator) * 100


def cost_per_outcome(spend_usd: Fraction, outcomes: Optional[int]) -> Optional[Fraction]:
    if outcomes is None or outcomes == 0:
        return None
    return spend_usd / outcomes


def outcomes_per_dollar(outcomes: Optional[int], spend_usd: Fraction) -> Optional[Fraction]:
    if outcomes is None or spend_usd == 0:
        return None
    return Fraction(outcomes) / spend_usd


def outcomes_per_hundred(outcomes: Optional[int], spend_usd: Fraction) -> Optional[Fraction]:
    rate = outcomes_per_dollar(outcomes, spend_usd)
    if rate is None:
        return None
    return rate * 100


def threshold_holds(value: Optional[Fraction], operator: str, limit: Fraction) -> Optional[bool]:
    """Apply the request operator. Unknown operators and undefined values return None."""
    if value is None:
        return None
    if operator == "<=":
        return value <= limit
    if operator == ">=":
        return value >= limit
    return None


def net_per_dollar(
    outcomes: Optional[int],
    spend_usd: Fraction,
    unit_value_usd: Fraction,
    incentive_usd: Fraction,
) -> Optional[Fraction]:
    """Marginal net contribution of one more dollar at the historical outcome rate.

    Net for a cohort is outcomes × (unit value − incentive) − spend.
    Per dollar, that is (unit value − incentive) × (outcomes / spend) − 1.
    """
    rate = outcomes_per_dollar(outcomes, spend_usd)
    if rate is None:
        return None
    return (unit_value_usd - incentive_usd) * rate - 1


def apply_count_change(
    numerator: Optional[int],
    denominator: Optional[int],
    numerator_delta: int = 0,
    denominator_delta: int = 0,
) -> tuple[Optional[int], Optional[int]]:
    """Shift a count pair by caller-supplied deltas.

    The caller decides which side of the ratio the scenario changes.
    A negative result is rejected rather than clamped into a fake measurement.
    """
    next_numerator = None if numerator is None else numerator + numerator_delta
    next_denominator = None if denominator is None else denominator + denominator_delta
    if next_numerator is not None and next_numerator < 0:
        raise ValueError("counterfactual numerator is negative")
    if next_denominator is not None and next_denominator < 0:
        raise ValueError("counterfactual denominator is negative")
    if (
        next_numerator is not None
        and next_denominator is not None
        and next_numerator > next_denominator
    ):
        raise ValueError("counterfactual numerator exceeds denominator")
    return next_numerator, next_denominator


def round_half_even(value: Fraction, places: int = 2) -> Decimal:
    """Two-decimal display rounding. Worked plans use half-to-even, not half-up."""
    quantum = Decimal("1").scaleb(-places)
    decimal_value = Decimal(value.numerator) / Decimal(value.denominator)
    return decimal_value.quantize(quantum, rounding=ROUND_HALF_EVEN)


def json_number(value: Decimal) -> float:
    return float(value)
