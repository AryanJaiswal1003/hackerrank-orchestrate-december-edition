"""Small deterministic semantic checks shared by completion and calibration."""

from __future__ import annotations

import re


_WORD = re.compile(r"[a-z0-9]+")
_ANSWER_SIGNALS = re.compile(
    r"\b(because|therefore|so|lower|higher|meets|fails|pending|confirmed|projected|unavailable|"
    r"switch|keep|reject|infeasible|budget|cost|metric|evidence|cutoff|settle|mature)\b",
    re.I,
)


def normalise_text(value: str) -> str:
    return " ".join(_WORD.findall(str(value or "").casefold()))


def is_question_echo(question: str, answer: str) -> bool:
    question_norm = normalise_text(question)
    answer_norm = normalise_text(answer)
    if not question_norm or not answer_norm:
        return False
    if answer_norm == question_norm:
        return True
    if answer_norm.startswith(question_norm + " "):
        remainder = answer_norm[len(question_norm) :].strip()
        return len(remainder.split()) <= 3 and not _ANSWER_SIGNALS.search(remainder)
    return False


def explanation_is_substantive(question: str, answer: str, *, evidence_refs: list[str] | None = None) -> tuple[bool, str]:
    text = str(answer or "").strip()
    if not text:
        return False, "answer is empty"
    if is_question_echo(question, text):
        return False, "answer repeats the request instead of answering it"
    if len(normalise_text(text).split()) < 4:
        return False, "answer is too short to establish a decision explanation"
    if not _ANSWER_SIGNALS.search(text) and not evidence_refs:
        return False, "answer contains no decision or evidence signal"
    return True, "substantive paraphrased answer"


def source_condition_is_addressed(source_text: str, answer: str) -> bool:
    """Use semantic condition groups rather than exact source quotation."""

    source = normalise_text(source_text)
    answer_norm = normalise_text(answer)
    if not source or not answer_norm or is_question_echo(source_text, answer):
        return False
    groups = (
        (("timing", "deadline", "settle", "cutoff", "date"), ("timing", "deadline", "settle", "cutoff", "mature", "date", "report")),
        (("unallocated", "remaining", "left", "fund"), ("unallocated", "remaining", "left", "budget", "reserve", "spend")),
        (("reject", "alternative", "infeasible", "unsupported"), ("reject", "infeasible", "unsupported", "cannot", "does not")),
        (("uncertain", "pending", "unknown"), ("uncertain", "pending", "unknown", "unavailable", "not settled")),
    )
    for source_terms, answer_terms in groups:
        if any(term in source for term in source_terms):
            return any(term in answer_norm for term in answer_terms)
    return bool(_ANSWER_SIGNALS.search(answer))
