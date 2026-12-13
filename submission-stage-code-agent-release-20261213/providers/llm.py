"""Text completions. Retries, timeout, temperature, and token caps come from Settings."""

from __future__ import annotations

import re
from typing import Any, Optional, TypeVar
from uuid import uuid4

from pydantic import BaseModel

from config import Settings
from providers.registry import litellm_model

T = TypeVar("T", bound=BaseModel)
_SECRET = re.compile(r"sk-[A-Za-z0-9*_\-]{6,}[A-Za-z0-9]|Incorrect API key provided: \S+")


class InferenceError(RuntimeError):
    def __init__(self, message: str, *, metadata: dict[str, Any] | None = None):
        super().__init__(message)
        self.metadata = metadata or {}


def redact(text: str) -> str:
    return _SECRET.sub("[redacted]", text)


def complete_text(
    settings: Settings,
    prompt: str,
    *,
    role: str = "llm",
    max_tokens: Optional[int] = None,
) -> str:
    response = _complete(settings, [{"role": "user", "content": prompt}], role=role, max_tokens=max_tokens)
    content = response.choices[0].message.content
    if not content:
        raise InferenceError("model returned empty content")
    return content


def complete_structured(
    settings: Settings,
    prompt: str,
    model_type: type[T],
    *,
    role: str = "llm",
    max_tokens: Optional[int] = None,
) -> T:
    parsed, _usage = complete_structured_call(
        settings, prompt, model_type, role=role, max_tokens=max_tokens
    )
    return parsed


def complete_structured_call(
    settings: Settings,
    prompt: str,
    model_type: type[T],
    *,
    role: str = "llm",
    max_tokens: Optional[int] = None,
) -> tuple[T, dict[str, Optional[int]]]:
    metadata: dict[str, Any] = {}
    response = _complete(
        settings,
        [{"role": "user", "content": prompt}],
        role=role,
        response_format=model_type,
        max_tokens=max_tokens,
        call_metadata=metadata,
    )
    message = response.choices[0].message
    parsed = getattr(message, "parsed", None)
    if not isinstance(parsed, model_type):
        content = message.content or ""
        try:
            parsed = model_type.model_validate_json(content)
        except Exception as exc:
            raise InferenceError(redact(f"structured output failed: {exc}")) from exc
    usage = getattr(response, "usage", None)
    usage = {
        "prompt_tokens": getattr(usage, "prompt_tokens", None),
        "completion_tokens": getattr(usage, "completion_tokens", None),
    }
    usage.update(metadata)
    return parsed, usage


def _complete(
    settings: Settings,
    messages: list[dict[str, Any]],
    *,
    role: str,
    response_format: Any = None,
    max_tokens: Optional[int] = None,
    call_metadata: dict[str, Any] | None = None,
) -> Any:
    import litellm

    litellm.suppress_debug_info = True
    provider, model_name, base_url = _role_target(settings, role)
    api_key = settings.api_key_for(provider, role=role)
    if not api_key:
        raise InferenceError(f"{role} provider {provider} has no credential")
    token_cap = max_tokens if max_tokens is not None else settings.max_output_tokens
    metadata = call_metadata if call_metadata is not None else {}
    metadata.setdefault("call_id", str(uuid4()))
    metadata.setdefault("role", role)
    metadata.setdefault("cache_hit", False)
    metadata.setdefault("attempts", [])
    last_error: Exception | None = None
    attempts = max(1, settings.max_request_retries)
    for attempt in range(1, attempts + 1):
        attempt_id = str(uuid4())
        try:
            kwargs: dict[str, Any] = {
                "model": litellm_model(provider, model_name),
                "messages": messages,
                "api_key": api_key,
                "temperature": settings.model_temperature,
                "timeout": settings.request_timeout_seconds,
                "seed": settings.random_seed,
            }
            if base_url:
                kwargs["base_url"] = base_url
            if token_cap is not None:
                kwargs["max_tokens"] = token_cap
            if response_format is not None:
                kwargs["response_format"] = response_format
            response = litellm.completion(**kwargs)
            metadata["attempt"] = attempt
            metadata["status"] = "success"
            metadata["attempts"].append({"attempt_id": attempt_id, "status": "success"})
            return response
        except Exception as exc:
            last_error = exc
            metadata["attempts"].append(
                {"attempt_id": attempt_id, "status": "failed", "error_type": type(exc).__name__}
            )
    metadata["attempt"] = attempts
    metadata["status"] = "error"
    raise InferenceError(redact(str(last_error)), metadata=metadata) from last_error


def _role_target(settings: Settings, role: str) -> tuple[str, str, str]:
    if role == "vision":
        return settings.vision_provider, settings.vision_model, settings.vision_base_url
    if role == "eval":
        return settings.eval_provider, settings.eval_model, settings.eval_base_url
    if role == "llm":
        return settings.llm_provider, settings.llm_model, settings.llm_base_url
    raise ValueError(f"unsupported role: {role}")
