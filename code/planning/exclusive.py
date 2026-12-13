"""Whole-block allocation from verified signed terms and existing placement evidence."""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction
from itertools import combinations
from typing import Optional

from optimization.discrete import BlockChoice, choose_exclusive_block, net_value_of_block, projected_whole_outcomes
from optimization.continuous import ContinuousCandidate, allocate_continuous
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
            # A validated signed contribution is already the applicable
            # per-unit economics; subtracting the request's informational
            # incentive again would double-count it.
            net = net_value_of_block(projected, term.unit_contribution_usd, Decimal("0"), price)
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


def joint_exclusive_choice(
    request: MarketingRequest,
    placements: list[Placement],
    terms: list[SignedTerm],
    *,
    max_selected_options: int | None = None,
    portfolio_cap_usd: Decimal | None = None,
    block_choices: list[BlockChoice] | None = None,
):
    """Optimize indivisible options and residual continuous spend jointly.

    Every feasible subset of signed blocks is considered (subject to an
    optional maximum-selection rule, shared resources, budget, scope caps and
    a global portfolio cap).  The residual continuous allocation is solved for
    each subset, so a block is never ranked in isolation from the rest of the
    portfolio.  A multi-placement bundle must provide explicit
    ``allocation_amounts``; silently assigning a bundle's total to one member
    would make the structured output false.
    """

    by_key = {(term.ad_id, term.scope_id): term for term in terms}
    if block_choices is None:
        block_allocation, notes, blocks = exclusive_choice(request, placements, terms)
        del block_allocation  # the blocks are re-ranked jointly below
    else:
        notes, blocks = [], list(block_choices)
    rates: dict[str, Fraction] = {}
    candidates: list[ContinuousCandidate] = []
    scope_caps: dict[str, Optional[Decimal]] = {}
    for placement in placements:
        if (
            placement.eligible != 1
            or placement.primary_status != "confirmed"
            or not placement.outcome_count
            or placement.secondary_status != "confirmed"
            or placement.spend_usd <= 0
        ):
            continue
        key = f"{placement.ad_id}|{placement.scope_id}"
        term = by_key.get((placement.ad_id, placement.scope_id))
        if request.objective == "net_value":
            unit = term.unit_contribution_usd if term and term.unit_contribution_usd is not None else None
            if unit is None:
                unit = request.outcome_value_usd
                if unit is not None:
                    unit -= request.incentive_cost_usd or Decimal("0")
            if unit is None:
                continue
            rate = Fraction(unit) * Fraction(placement.outcome_count) / Fraction(placement.spend_usd)
        else:
            rate = Fraction(placement.outcome_count) / Fraction(placement.spend_usd)
        upper = request.budget_usd
        if placement.scope_cap_usd is not None:
            upper = min(upper, placement.scope_cap_usd)
        if placement.ad_cap_usd is not None:
            upper = min(upper, placement.ad_cap_usd)
        if upper <= 0 or rate <= 0:
            continue
        rates[key] = rate
        scope_caps[placement.scope_id] = placement.scope_cap_usd
        candidates.append(
            ContinuousCandidate(
                key=key,
                marginal_per_dollar=rate,
                scope_key=placement.scope_id,
                upper_usd=upper,
            )
        )

    def block_rows(block) -> dict[str, Decimal] | None:
        if block.allocation_amounts:
            rows = {key: amount for key, amount in block.allocation_amounts}
            if any(amount <= 0 for amount in rows.values()) or sum(rows.values(), Decimal("0")) != block.block_price_usd:
                return None
            if set(rows) != set(block.member_keys):
                return None
            return rows
        if len(block.member_keys) != 1:
            return None
        return {block.member_keys[0]: block.block_price_usd}

    all_block_keys = {key for block in blocks for key in block.member_keys}
    max_blocks = len(blocks) if max_selected_options is None else max(0, min(max_selected_options, len(blocks)))
    choices: list[tuple[tuple, tuple, dict, Decimal, Fraction, Decimal | None]] = []
    for count in range(max_blocks + 1):
        for selected in combinations(blocks, count):
            selected_rows: dict[str, Decimal] = {}
            selected_resources: set[str] = set()
            valid = True
            for block in selected:
                rows = block_rows(block)
                if rows is None or set(rows) & set(selected_rows):
                    valid = False
                    break
                if selected_resources & set(block.resources):
                    valid = False
                    break
                selected_rows.update(rows)
                selected_resources.update(block.resources)
            if not valid:
                continue
            fixed_price = sum((block.block_price_usd for block in selected), Decimal("0"))
            if fixed_price > request.budget_usd:
                continue
            if portfolio_cap_usd is not None and fixed_price > portfolio_cap_usd:
                continue
            residual_caps = dict(scope_caps)
            for key, amount in selected_rows.items():
                if "|" not in key:
                    valid = False
                    break
                _ad_id, block_scope = key.split("|", 1)
                if residual_caps.get(block_scope) is not None:
                    residual_caps[block_scope] = max(Decimal("0"), residual_caps[block_scope] - amount)
            if not valid:
                continue
            residual_candidates = [
                candidate
                for candidate in candidates
                if candidate.key not in all_block_keys
            ]
            residual = allocate_continuous(
                residual_candidates,
                request.budget_usd - fixed_price,
                residual_caps,
                portfolio_cap_usd=(
                    None if portfolio_cap_usd is None
                    else max(Decimal("0"), portfolio_cap_usd - fixed_price)
                ),
            )
            total_spend = fixed_price + sum(residual.amounts_usd.values(), Decimal("0"))
            total_outcomes = Fraction(0)
            for block in selected:
                total_outcomes += Fraction(block.projected_outcomes)
            for key, amount in residual.amounts_usd.items():
                total_outcomes += Fraction(amount) * rates[key]
            total_net = sum(
                (block.net_value_usd or Decimal("0") for block in selected),
                Decimal("0"),
            )
            if request.objective == "net_value":
                total_net += sum(
                    (Decimal(amount) * Decimal(rates[key].numerator) / Decimal(rates[key].denominator)
                     for key, amount in residual.amounts_usd.items()),
                )
                if any(block.net_value_usd is None for block in selected):
                    continue
            selected_key = ",".join(sorted(block.key for block in selected))
            if request.objective == "cost_per_outcome":
                if total_outcomes <= 0:
                    continue
                score = (Fraction(total_spend) / total_outcomes, -total_outcomes, selected_key)
            elif request.objective == "max_confirmed_outcomes":
                score = (-total_outcomes, total_spend, selected_key)
            else:
                if total_net <= 0:
                    continue
                score = (-Fraction(total_net), total_spend, selected_key)
            choices.append((score, selected, residual.amounts_usd, total_spend, total_outcomes, total_net))
    if not choices:
        return [], notes + ["no jointly feasible block or continuous option"], blocks
    _score, selected, residual_amounts, _spent, _outcomes, _net = min(choices, key=lambda row: row[0])
    allocations: list[Allocation] = []
    for block in selected:
        rows = block_rows(block)
        assert rows is not None
        for key, amount in sorted(rows.items()):
            ad_id, scope_id = key.split("|", 1)
            allocations.append(Allocation(ad_variant_id=ad_id, scope_id=scope_id, allocation_usd=amount))
    for key, amount in sorted(residual_amounts.items()):
        ad_id, scope_id = key.split("|", 1)
        allocations.append(Allocation(ad_variant_id=ad_id, scope_id=scope_id, allocation_usd=amount))
    return allocations, notes + ["joint_block_continuous_optimizer"], blocks
