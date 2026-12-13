"""Whole-block allocation from verified signed terms and existing placement evidence."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from optimization.discrete import BlockChoice, choose_exclusive_block, net_value_of_block, projected_whole_outcomes
from planning.baseline import Placement
from schemas.contract import SignedTerm
from schemas.models import Allocation, MarketingRequest


def number_supported(value: Decimal, text: str) -> bool:
    rendered = f"{value:.2f}"
    trimmed = rendered.rstrip("0").rstrip(".")
    return rendered in text or trimmed in text


def accept_term(term: SignedTerm, corpus: str) -> Optional[str]:
    if not term.source_text or term.source_text not in corpus:
        return "source text is not in the retrieved limit"
    if term.block_price_usd is not None and not number_supported(term.block_price_usd, term.source_text):
        return "block price is not in the quoted text"
    if term.unit_contribution_usd is not None and not number_supported(term.unit_contribution_usd, term.source_text):
        return "unit contribution is not in the quoted text"
    return None


def exclusive_choice(
    request: MarketingRequest,
    placements: list[Placement],
    terms: list[SignedTerm],
):
    by_key = {(term.ad_id, term.scope_id): term for term in terms}
    blocks: list[BlockChoice] = []
    notes: list[str] = []
    for placement in placements:
        if placement.eligible != 1 or placement.primary_status != "confirmed" or not placement.outcome_count:
            continue
        if placement.secondary_status != "confirmed":
            continue
        term = by_key.get((placement.ad_id, placement.scope_id))
        if term is None or term.block_price_usd is None:
            notes.append(f"{placement.ad_id}|{placement.scope_id}: no verified block price")
            continue
        price = term.block_price_usd
        if price <= 0 or price > request.budget_usd:
            notes.append(f"{placement.ad_id}|{placement.scope_id}: price outside budget")
            continue
        if placement.scope_cap_usd is not None and price > placement.scope_cap_usd:
            notes.append(f"{placement.ad_id}|{placement.scope_id}: price above scope cap")
            continue
        if placement.ad_cap_usd is not None and price > placement.ad_cap_usd:
            notes.append(f"{placement.ad_id}|{placement.scope_id}: price above ad cap")
            continue
        projected = projected_whole_outcomes(price, placement.outcome_count, placement.spend_usd)
        net = None
        if request.objective == "net_value":
            if term.unit_contribution_usd is None:
                notes.append(f"{placement.ad_id}|{placement.scope_id}: no verified unit contribution")
                continue
            incentive = request.incentive_cost_usd or Decimal("0")
            net = net_value_of_block(projected, term.unit_contribution_usd, incentive, price)
        blocks.append(
            BlockChoice(
                key=f"{placement.ad_id}|{placement.scope_id}",
                block_price_usd=price,
                projected_outcomes=projected,
                net_value_usd=net,
            )
        )
    chosen = choose_exclusive_block(blocks, objective=request.objective) if blocks else None
    allocation = None
    if chosen is not None:
        ad_id, scope_id = chosen.key.split("|", 1)
        allocation = Allocation(ad_variant_id=ad_id, scope_id=scope_id, allocation_usd=chosen.block_price_usd)
    return allocation, notes, blocks
