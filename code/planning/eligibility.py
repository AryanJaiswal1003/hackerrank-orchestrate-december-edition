"""Hard placement eligibility checks that are independent of performance."""

from __future__ import annotations

import re


def _normalise_cta(value: str | None) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", str(value or "").casefold()))


def cta_compatible(actual_cta: str | None, required_cta: str | None) -> bool:
    """Return false when a placement explicitly requires a different CTA."""

    required = _normalise_cta(required_cta)
    return not required or _normalise_cta(actual_cta) == required


_COMMON_CTA_PHRASES = (
    "request a demo", "book a demo", "schedule a demo", "learn more",
    "sign up", "sign in", "get started", "start free", "contact sales",
    "buy now", "shop now", "download", "apply now", "visit site",
    "see more", "play now", "install",
)


def required_ctas_from_text(reason: str | None, *, known_ctas: tuple[str, ...] = ()) -> tuple[str, ...]:
    """Extract CTA requirements only when limit prose marks CTA context.

    Ad-limit reasons also contain non-CTA creative requirements.  Requiring
    nearby CTA/action/button/destination language avoids treating those
    content requirements as buttons.
    """
    text = str(reason or "")
    if not text:
        return ()
    phrases = tuple(dict.fromkeys(
        phrase.strip() for phrase in (*known_ctas, *_COMMON_CTA_PHRASES)
        if phrase and phrase.strip()
    ))
    found: list[str] = []
    for phrase in phrases:
        escaped = re.escape(phrase)
        forward = re.search(
            rf"\b(?:cta|call[- ]to[- ]action|button|action|destination|landing page)\b"
            rf".{{0,90}}\b(?:requires?|require|must|should|keep|use)\b.{{0,45}}{escaped}\b",
            text, re.I,
        )
        reverse = re.search(
            rf"\b(?:requires?|require|must|should|keep|use)\b.{{0,45}}{escaped}\b.{{0,35}}"
            rf"\b(?:cta|call[- ]to[- ]action|button|action|destination|landing page)\b",
            text, re.I,
        )
        if forward or reverse:
            found.append(phrase)
    return tuple(found)


def placement_is_eligible(scope_eligible: int | None, actual_cta: str | None, required_cta: str | None) -> bool:
    return scope_eligible == 1 and cta_compatible(actual_cta, required_cta)
