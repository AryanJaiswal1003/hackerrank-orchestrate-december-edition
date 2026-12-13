"""Reconcile model-call traces without inventing missing usage."""

from __future__ import annotations

from collections import Counter
from typing import Any


def summarize_calls(calls: list[dict[str, Any]]) -> dict[str, Any]:
    logical_ids: list[str] = []
    attempt_ids: list[str] = []
    duplicate_logical: list[str] = []
    duplicate_attempts: list[str] = []
    prompt_tokens = 0
    completion_tokens = 0
    unknown_prompt = 0
    unknown_completion = 0
    retries = 0
    cache_hits = 0
    errors = 0
    statuses: Counter[str] = Counter()
    for call in calls:
        if not isinstance(call, dict):
            continue
        call_id = call.get("call_id")
        if call_id:
            if call_id in logical_ids:
                duplicate_logical.append(str(call_id))
            logical_ids.append(str(call_id))
        for attempt in call.get("attempts") or []:
            if not isinstance(attempt, dict) or not attempt.get("attempt_id"):
                continue
            attempt_id = str(attempt["attempt_id"])
            if attempt_id in attempt_ids:
                duplicate_attempts.append(attempt_id)
            attempt_ids.append(attempt_id)
        retries += max(0, len(call.get("attempts") or []) - 1)
        cache_hits += int(bool(call.get("cache_hit")))
        status = str(call.get("status") or "unknown")
        statuses[status] += 1
        if status == "error" or call.get("error"):
            errors += 1
        prompt = call.get("prompt_tokens")
        completion = call.get("completion_tokens")
        if isinstance(prompt, int):
            prompt_tokens += prompt
        else:
            unknown_prompt += 1
        if isinstance(completion, int):
            completion_tokens += completion
        else:
            unknown_completion += 1
    return {
        "logical_calls": len(logical_ids),
        "trace_records": len([call for call in calls if isinstance(call, dict)]),
        "attempts": len(attempt_ids),
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "unknown_prompt_token_records": unknown_prompt,
        "unknown_completion_token_records": unknown_completion,
        "retries": retries,
        "cache_hits": cache_hits,
        "errors": errors,
        "statuses": dict(statuses),
        "duplicate_call_ids": duplicate_logical,
        "duplicate_attempt_ids": duplicate_attempts,
        "reconciled": not duplicate_logical and not duplicate_attempts,
    }
