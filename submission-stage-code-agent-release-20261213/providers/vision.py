"""Vision completions. The configured vision model is gpt-4o-mini unless the env file changes it."""

from __future__ import annotations

import base64
from typing import Any, Optional

from config import Settings
from providers.llm import _complete


def complete_vision(
    settings: Settings,
    prompt: str,
    image_bytes: bytes,
    *,
    media_type: str = "image/png",
    max_tokens: Optional[int] = 32,
    call_metadata: dict[str, Any] | None = None,
) -> str:
    encoded = base64.standard_b64encode(image_bytes).decode("ascii")
    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:{media_type};base64,{encoded}"}},
            ],
        }
    ]
    response = _complete(
        settings,
        messages,
        role="vision",
        max_tokens=max_tokens,
        call_metadata=call_metadata,
    )
    if call_metadata is not None:
        usage = getattr(response, "usage", None)
        call_metadata["prompt_tokens"] = getattr(usage, "prompt_tokens", None)
        call_metadata["completion_tokens"] = getattr(usage, "completion_tokens", None)
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("vision model returned empty content")
    return content
