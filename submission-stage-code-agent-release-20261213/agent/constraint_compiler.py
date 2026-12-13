"""Choose the solver from sourced constraints. The model's allocation_mode is not used."""

from __future__ import annotations

from schemas.contract import ConstraintType, DecisionContract, SemanticConstraint
from schemas.models import MarketingRequest

_INDIVISIBLE_MARKERS = (
    "at most one",
    "no partial",
    "full-budget",
    "complete reservation",
    "complete block",
    "do not split",
    "mutually exclusive",
    "one complete",
)
_NO_ROLLOUT_MARKERS = (
    "do not fund",
    "do not spend",
    "spend nothing",
    "no rollout",
    "without allocating",
)


def quote_confirms(constraint_type: ConstraintType, source_text: str) -> bool:
    text = (source_text or "").lower()
    if constraint_type in _INDIVISIBLE:
        return any(marker in text for marker in _INDIVISIBLE_MARKERS)
    if constraint_type in _NO_ROLLOUT:
        return any(marker in text for marker in _NO_ROLLOUT_MARKERS)
    return False


_INDIVISIBLE = {ConstraintType.FIXED_BOOKING, ConstraintType.MUTUAL_EXCLUSION}
_NO_ROLLOUT = {ConstraintType.NO_ROLLOUT}


def quote_supported(source_text: str, question: str) -> bool:
    text = (source_text or "").strip()
    return bool(text) and text in question


def compile_allocation_mode(
    request: MarketingRequest,
    contract: DecisionContract,
    accepted: list[SemanticConstraint],
) -> tuple[str, list[str]]:
    """accepted contains only constraints whose quote is in the question and whose effect was confirmed."""
    notes: list[str] = []
    suggested = contract.allocation_mode
    if request.budget_usd == 0:
        mode = "analysis_only"
        notes.append("budget is zero")
    elif any(item.constraint_type in _NO_ROLLOUT for item in accepted):
        mode = "analysis_only"
        notes.append("sourced no-rollout constraint")
    elif any(item.constraint_type in _INDIVISIBLE for item in accepted):
        mode = "exclusive_block"
        notes.append("sourced indivisible booking")
    elif request.budget_usd > 0:
        mode = "continuous"
        notes.append("positive budget without a sourced indivisible booking")
    else:
        mode = "analysis_only"
        notes.append("no positive budget")
    if suggested and suggested not in {mode, "unspecified"}:
        notes.append(f"rejected model mode {suggested}")
    return mode, notes


def supported_constraints(
    question: str,
    constraints: list[SemanticConstraint],
    applies: dict[str, bool],
) -> tuple[list[SemanticConstraint], list[str]]:
    kept: list[SemanticConstraint] = []
    notes: list[str] = []
    for item in constraints:
        if item.constraint_type not in _INDIVISIBLE | _NO_ROLLOUT:
            continue
        if not quote_supported(item.source_text, question):
            notes.append(f"rejected {item.constraint_type.value}: quote is not in the question")
            continue
        if not quote_confirms(item.constraint_type, item.source_text):
            notes.append(f"rejected {item.constraint_type.value}: quote does not state that booking restriction")
            continue
        if not applies.get(item.source_text, False):
            notes.append(f"rejected {item.constraint_type.value}: quote does not support that effect")
            continue
        kept.append(item)
    return kept, notes
