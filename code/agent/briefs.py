"""Campaign-brief retrieval and source-preserving context extraction.

The brief is participant-facing source material, not a hidden answer key.  This
module retrieves it by the request's campaign_id, keeps the original text and
path, and exposes only conservative section-level context to the semantic
interpreter.  It does not turn every sentence in a brief into a binding solver
constraint.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from data_access.archive import CampaignArchive


_CAMPAIGN_ID = re.compile(r"\bcampaign_\d+\b")
_MONEY = re.compile(r"(?<![A-Za-z])\$?\d[\d,]*(?:\.\d+)?")
_ACCOUNT_WORDS = re.compile(
    r"\b(account|term|contract|offer|restriction|approved|destination|cta|"
    r"eligib|qualif|price|plan|transfer|phone|rate[- ]?card)\b",
    re.I,
)


def _section_key(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", title.casefold()).strip("_")


def _sections(text: str) -> dict[str, str]:
    sections: dict[str, list[str]] = {}
    current = "document"
    sections[current] = []
    for line in text.splitlines():
        heading = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if heading:
            current = _section_key(heading.group(1))
            sections.setdefault(current, [])
            continue
        sections.setdefault(current, []).append(line.rstrip())
    return {
        key: "\n".join(value).strip()
        for key, value in sections.items()
        if "\n".join(value).strip()
    }


def _label_value(text: str, label: str) -> str | None:
    pattern = re.compile(rf"^\s*-\s*\*\*{re.escape(label)}\*\*\s*(.+?)\s*$", re.I)
    for line in text.splitlines():
        match = pattern.match(line)
        if match:
            return match.group(1).strip()
    return None


def _lines_matching(text: str, pattern: re.Pattern[str]) -> list[str]:
    return [line.strip(" -*") for line in text.splitlines() if pattern.search(line)]


def retrieve_campaign_brief(archive: CampaignArchive, campaign_id: str) -> dict[str, Any]:
    """Retrieve the exact brief and conservative, provenance-bearing context."""

    path = archive.brief_path(campaign_id)
    text = archive.brief_text(campaign_id)
    found = _CAMPAIGN_ID.findall(text)
    if found != [campaign_id]:
        raise ValueError(f"brief identity mismatch for {campaign_id}: {found}")
    relative_path = path.relative_to(archive.dataset_dir).as_posix()
    sections = _sections(text)
    success = sections.get("success_criteria", "")
    about = sections.get("what_the_campaign_is_about", "")
    budget = sections.get("budget", "")
    context = {
        "campaign_goal": about,
        "primary_metric": _label_value(success, "Primary metric"),
        "qualifying_outcome": _label_value(success, "Qualifying outcome"),
        "audience_requirements": _lines_matching(
            about,
            re.compile(r"\b(audience|household|adult|shopper|developer|engineer|eligible|owner|team|organization|region|city|country)\b", re.I),
        ),
        "measurement_definitions": _lines_matching(
            success,
            re.compile(r"\b(primary metric|qualifying outcome|divide|count|cohort|settle|window|confirmed|deduplicated|reporting)\b", re.I),
        ),
        "budget_and_deadline": budget,
        "brief_account_conditions": _lines_matching(text, _ACCOUNT_WORDS),
    }
    return {
        "campaign_id": campaign_id,
        "source_id": f"campaign_brief:{campaign_id}",
        "path": relative_path,
        "text": text,
        "sections": sections,
        "context": context,
    }


def classify_account_condition(reason: str) -> str:
    """Classify a limit prose conservatively without treating it as a price."""

    lowered = reason.casefold()
    numeric_term = bool(
        _MONEY.search(reason)
        and re.search(r"\b(signed|contract|contribution|unit|block|rate[- ]?card|term)\b", lowered)
    )
    return "numeric_financial_term" if numeric_term else "qualitative_account_condition"


def retrieve_account_conditions(
    archive: CampaignArchive,
    *,
    case_id: str,
    as_of: str,
) -> list[dict[str, Any]]:
    """Return latest effective ad-limit prose for the request's own scopes."""

    scopes = archive.scopes_for_case(case_id)
    limits = archive.latest_limits([scope.scope_id for scope in scopes], as_of=as_of)
    return [
        {
            "source_id": row.limit_id,
            "ad_id": row.ad_id,
            "scope_id": row.scope_id,
            "effective_on": row.effective_on,
            "reported_on": row.reported_on,
            "reason": row.reason,
            "classification": classify_account_condition(row.reason),
        }
        for row in limits
    ]


def brief_prompt_payload(brief: dict[str, Any]) -> str:
    """Keep the complete retrieved source visible while highlighting context."""

    context = brief.get("context") or {}
    return (
        f"source_id={brief.get('source_id')}\n"
        f"path={brief.get('path')}\n"
        "Extracted context (provenance remains the complete source below):\n"
        f"{context}\n\n"
        "Complete campaign brief source:\n"
        f"{brief.get('text', '')}"
    )
