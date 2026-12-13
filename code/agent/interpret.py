"""Model calls that read the question. No case identifiers are special-cased here."""

from __future__ import annotations

from pathlib import Path

from config import REPO_ROOT, Settings
from agent.briefs import brief_prompt_payload
from providers.llm import complete_structured_call
from schemas.contract import CompletenessReport, ConstraintEffects, DecisionContract, SignedTerms
from schemas.models import MarketingRequest

_CONTROLLER = Path(__file__).resolve().parents[1] / "prompts" / "controller.md"


def _instructions() -> str:
    path = _CONTROLLER if _CONTROLLER.exists() else REPO_ROOT / "code" / "prompts" / "controller.md"
    return path.read_text(encoding="utf-8")


def interpret_request(
    settings: Settings,
    request: MarketingRequest,
    *,
    gaps: list,
    campaign_brief: dict | None = None,
) -> tuple[DecisionContract, dict]:
    lines = []
    for gap in gaps or []:
        if isinstance(gap, str):
            lines.append(gap)
        else:
            lines.append(
                f"{gap.get('category', 'explanation')}: {gap.get('omitted_requirement', '')} | {gap.get('source_text', '')}"
            )
    gap_text = "\n".join(lines) if lines else "None."
    brief_text = (
        brief_prompt_payload(campaign_brief)
        if campaign_brief
        else "UNAVAILABLE: retrieve the campaign brief before making a campaign-level claim."
    )
    prompt = (
        f"{_instructions()}\n\n"
        "The applicable campaign brief was retrieved by campaign_id. Use it as source context before extracting obligations. "
        "Preserve its source_id and path when a brief-derived claim is used. Do not turn every brief sentence into a binding "
        "constraint: apply only conditions relevant to this request, and keep request-specific or effective-dated records separate.\n\n"
        f"APPLICABLE CAMPAIGN BRIEF\n{brief_text}\n\n"
        "Return a decision contract. Extract semantic constraints before any mode label. "
        "Every material constraint must include source_text, constraint_type, entity, value, "
        "applicability, effective_date, and uncertainty_status. Use no_rollout only when "
        "the question explicitly says not to fund current rollout. Use fixed_booking, "
        "divisibility, or mutual_exclusion only when the question or retrieved requirement "
        "requires an indivisible or mutually exclusive purchase. allocation_mode is only a "
        "backward-compatible observation; a deterministic compiler will validate it. "
        "The allowed modes are continuous, exclusive_block, or analysis_only. "
        "Create one obligation for every distinct thing the question asks. "
        "A request can allocate and also require a comparison, a creative inspection, a timestamp, "
        "a counterfactual, or a financial term. Do not drop one because another is present. "
        "Quote the question sentence that imposes each obligation in source_text. "
        "Do not invent prices. Classify account-language carefully: a qualitative account condition, offer restriction, approved package, "
        "destination, CTA, or pending rate-card renewal is not a numeric signed financial term. Use resolve_financial_terms only for "
        "an explicit signed contribution, unit contribution, block price, or other numeric contractual amount. Put qualitative account "
        "conditions in a sourced eligibility or uncertainty obligation instead.\n\n"
        f"case_id={request.case_id}\n"
        f"objective={request.objective}\n"
        f"budget_usd={request.budget_usd}\n"
        f"success_event={request.success_event}\n"
        f"secondary_metric={request.secondary_metric} {request.secondary_operator} {request.secondary_limit_pct}\n"
        f"outcome_value_usd={request.outcome_value_usd}\n"
        f"incentive_cost_usd={request.incentive_cost_usd}\n"
        f"as_of={request.as_of}\n"
        f"question={request.question}\n"
        f"Previously omitted requirements:\n{gap_text}"
    )
    # A long but valid multi-obligation request can require more contract
    # space after the campaign brief is included.  Keep the same model and
    # deterministic settings, but avoid treating a truncated JSON contract as
    # a semantic failure.
    return complete_structured_call(settings, prompt, DecisionContract, max_tokens=2400)


def check_completeness(
    settings: Settings,
    request: MarketingRequest,
    contract: DecisionContract,
    *,
    campaign_brief: dict | None = None,
) -> tuple[CompletenessReport, dict]:
    listed = "\n".join(
        f"- {item.obligation_type}: {item.description} | quote: {item.source_text}"
        for item in contract.obligations
    )
    brief_text = brief_prompt_payload(campaign_brief) if campaign_brief else "UNAVAILABLE"
    prompt = (
        "Compare the question with the extracted obligations. "
        "A gap exists when the question asks for work that no obligation covers. "
        "If the question asks for a timestamp, frame, image, video, or opening edit, "
        "complete is false unless an inspect_creative obligation quotes that request. "
        "Quote the omitted sentence as source_text. "
        "Set category to constraint when the omission is a budget, exclusivity, or eligibility limit. "
        "Set category to explanation when the question asks the answer to state a reason, timestamp, or decision rule. "
        "If every request in the question is covered, complete is true and gaps is empty.\n\n"
        f"question={request.question}\n"
        f"applicable_campaign_brief={brief_text}\n"
        f"allocation_mode={contract.allocation_mode}\n"
        f"obligations:\n{listed}"
    )
    return complete_structured_call(settings, prompt, CompletenessReport, role="eval", max_tokens=600)


def read_signed_terms(settings: Settings, packets: list[dict]) -> tuple[SignedTerms, dict]:
    prompt = (
        "Each item is an advertising limit record. "
        "Copy block_price_usd and unit_contribution_usd only when that number appears in reason. "
        "source_text must be a verbatim excerpt of reason that contains the numbers you copy. "
        "Leave a number null when reason does not state it.\n\n"
        f"{packets}"
    )
    return complete_structured_call(settings, prompt, SignedTerms, max_tokens=800)


def validate_constraint_effects(settings: Settings, question: str, constraints: list) -> tuple[ConstraintEffects, dict]:
    quoted = [
        {"constraint_type": item.constraint_type.value, "source_text": item.source_text}
        for item in constraints
    ]
    prompt = (
        "For each quoted sentence, set applies true only when that sentence itself requires the named effect. "
        "fixed_booking and mutual_exclusion apply only when a partial fill is forbidden or one complete reservation must be bought. "
        "Choosing, comparing, or preferring an advertisement does not apply. "
        "no_rollout applies only when today's rollout spend is forbidden. "
        "A creative review or a future test does not forbid today's spend. "
        "Copy source_text unchanged.\n\n"
        f"question={question}\nitems={quoted}"
    )
    return complete_structured_call(settings, prompt, ConstraintEffects, role="eval", max_tokens=500)
