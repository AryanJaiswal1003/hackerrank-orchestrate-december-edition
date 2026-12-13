"""Exclusive whole-block allocation.

The caller supplies the signed block price. This module does not read request
text and does not decide which requests use this mode.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional


def projected_whole_outcomes(block_price_usd: Decimal, outcomes: int, historical_spend_usd: Decimal) -> int:
    """floor(block_price × historical outcomes / historical spend)."""
    if outcomes < 0 or block_price_usd < 0 or historical_spend_usd <= 0:
        raise ValueError("whole-outcome projection needs a positive historical spend")
    price_cents = int((block_price_usd * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    spend_cents = int((historical_spend_usd * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    return (price_cents * outcomes) // spend_cents


@dataclass(frozen=True)
class BlockChoice:
    key: str
    block_price_usd: Decimal
    projected_outcomes: int
    net_value_usd: Optional[Decimal]
    members: tuple[str, ...] = ()
    resources: tuple[str, ...] = ()
    allocation_amounts: tuple[tuple[str, Decimal], ...] = ()

    @property
    def member_keys(self) -> tuple[str, ...]:
        return self.members or (self.key,)


def choose_exclusive_block(
    blocks: list[BlockChoice],
    *,
    objective: str,
) -> Optional[BlockChoice]:
    """Pick one block. Return None when no block is worth buying."""
    if objective == "net_value":
        viable = [block for block in blocks if block.net_value_usd is not None and block.net_value_usd > 0]
        if not viable:
            return None
        return max(viable, key=lambda block: (block.net_value_usd, -block.block_price_usd, block.key))
    if objective == "max_confirmed_outcomes":
        viable = [block for block in blocks if block.projected_outcomes > 0]
        if not viable:
            return None
        return max(viable, key=lambda block: (block.projected_outcomes, -block.block_price_usd, block.key))
    if objective == "cost_per_outcome":
        viable = [block for block in blocks if block.projected_outcomes > 0]
        if not viable:
            return None
        # CPA is the requested objective: minimize total reservation price per
        # projected qualifying outcome, with deterministic price/key tie-breaks.
        return min(
            viable,
            key=lambda block: (
                block.block_price_usd / Decimal(block.projected_outcomes),
                block.block_price_usd,
                block.key,
            ),
        )
    raise ValueError(f"unsupported objective: {objective}")


def net_value_of_block(
    projected_outcomes: int,
    unit_value_usd: Decimal,
    incentive_usd: Decimal,
    block_price_usd: Decimal,
) -> Decimal:
    contribution = Decimal(projected_outcomes) * (unit_value_usd - incentive_usd)
    return (contribution - block_price_usd).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
