from decimal import Decimal

import pytest

from optimization.discrete import (
    choose_exclusive_block,
    net_value_of_block,
    projected_whole_outcomes,
    BlockChoice,
)


def test_projection_floors_instead_of_rounding():
    assert projected_whole_outcomes(Decimal("100"), 2, Decimal("30")) == 6
    assert projected_whole_outcomes(Decimal("10"), 1, Decimal("30")) == 0


def test_net_value_subtracts_incentive_once_and_then_the_block_price():
    assert net_value_of_block(4, Decimal("10"), Decimal("0.50"), Decimal("25")) == Decimal("13.00")


def test_exclusive_net_value_skips_non_positive_blocks():
    blocks = [
        BlockChoice("a", Decimal("40"), 2, Decimal("-1.00")),
        BlockChoice("b", Decimal("30"), 3, Decimal("0.00")),
    ]
    assert choose_exclusive_block(blocks, objective="net_value") is None


def test_exclusive_count_picks_one_whole_block():
    blocks = [
        BlockChoice("a", Decimal("50"), 7, None),
        BlockChoice("b", Decimal("40"), 9, None),
    ]
    chosen = choose_exclusive_block(blocks, objective="max_confirmed_outcomes")
    assert chosen is not None
    assert chosen.key == "b"
    assert chosen.block_price_usd == Decimal("40")


def test_unknown_objective_is_rejected():
    with pytest.raises(ValueError):
        choose_exclusive_block([], objective="brand_lift")
