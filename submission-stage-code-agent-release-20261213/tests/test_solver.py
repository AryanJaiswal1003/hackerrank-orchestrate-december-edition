from decimal import Decimal
from fractions import Fraction

from optimization.continuous import ContinuousCandidate, allocate_continuous, allocate_linprog


def test_greedy_matches_linprog_under_shared_caps():
    candidates = [
        ContinuousCandidate("a", Fraction(3, 1), "s1", Decimal("40")),
        ContinuousCandidate("b", Fraction(2, 1), "s1", Decimal("40")),
        ContinuousCandidate("c", Fraction(5, 1), "s2", Decimal("100")),
    ]
    caps = {"s1": Decimal("50"), "s2": Decimal("30")}
    greedy = allocate_continuous(candidates, Decimal("100"), caps)
    linear = allocate_linprog(candidates, Decimal("100"), caps)
    assert greedy.amounts_usd == {"c": Decimal("30.00"), "a": Decimal("40.00"), "b": Decimal("10.00")}
    assert greedy.unallocated_usd == Decimal("20.00")
    for key, amount in greedy.amounts_usd.items():
        assert abs(amount - linear.amounts_usd[key]) <= Decimal("0.01")


def test_non_positive_marginal_is_left_unallocated():
    candidates = [ContinuousCandidate("a", Fraction(-1, 2), "s", Decimal("40"))]
    result = allocate_continuous(candidates, Decimal("40"), {"s": Decimal("40")})
    assert result.amounts_usd == {}
    assert result.unallocated_usd == Decimal("40.00")


def test_zero_budget_allocates_nothing():
    candidates = [ContinuousCandidate("a", Fraction(2), "s", Decimal("10"))]
    result = allocate_continuous(candidates, Decimal("0"), {"s": Decimal("10")})
    assert result.amounts_usd == {}
    assert result.unallocated_usd == Decimal("0.00")
