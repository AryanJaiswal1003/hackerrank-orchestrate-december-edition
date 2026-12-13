"""Runtime configuration.

A non-empty value in .env is the value the app uses. An empty placeholder does not
erase a key already present in the process environment. Secret values are kept
out of repr and model_dump.
"""

from __future__ import annotations

import os
from decimal import Decimal
from pathlib import Path
from typing import Mapping, Optional

from dotenv import dotenv_values
from pydantic import BaseModel, ConfigDict, Field, PrivateAttr

REPO_ROOT = Path(__file__).resolve().parents[1]

SECRET_NAMES = (
    "OPENAI_API_KEY",
    "XAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "GEMINI_API_KEY",
    "OPENROUTER_API_KEY",
    "GROQ_API_KEY",
    "VISION_API_KEY",
    "EVAL_API_KEY",
    "GEPA_REFLECTION_API_KEY",
    "AUDIO_API_KEY",
    "LANGSMITH_API_KEY",
)

# Loaded and reported. No optimizer, tracer, or transcription client reads them yet.
RESERVED_NAMES = (
    "GEPA_ENABLED",
    "GEPA_REFLECTION_PROVIDER",
    "GEPA_REFLECTION_MODEL",
    "GEPA_REFLECTION_API_KEY",
    "GEPA_MAX_METRIC_CALLS",
    "AUDIO_ENABLED",
    "AUDIO_PROVIDER",
    "AUDIO_MODEL",
    "AUDIO_API_KEY",
    "LANGSMITH_TRACING",
    "LANGSMITH_API_KEY",
    "LANGSMITH_PROJECT",
)

PROVIDER_SECRET = {
    "openai": "OPENAI_API_KEY",
    "xai": "XAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "gemini": "GEMINI_API_KEY",
    "openrouter": "OPENROUTER_API_KEY",
    "groq": "GROQ_API_KEY",
}


def _text(source: Mapping[str, str], name: str, default: str = "") -> str:
    return (source.get(name) or default).strip()


def _int(source: Mapping[str, str], name: str, default: int) -> int:
    raw = _text(source, name)
    return default if raw == "" else int(raw)


def _optional_int(source: Mapping[str, str], name: str) -> Optional[int]:
    raw = _text(source, name)
    return None if raw == "" else int(raw)


def _decimal(source: Mapping[str, str], name: str) -> Optional[Decimal]:
    raw = _text(source, name)
    return None if raw == "" else Decimal(raw)


def _bool(source: Mapping[str, str], name: str, default: bool = False) -> bool:
    raw = _text(source, name).lower()
    if raw == "":
        return default
    if raw in {"1", "true", "yes", "on"}:
        return True
    if raw in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"{name} must be true or false")


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid")

    llm_provider: str
    llm_model: str
    llm_base_url: str
    vision_provider: str
    vision_model: str
    vision_base_url: str
    eval_provider: str
    eval_model: str
    eval_base_url: str
    max_tool_calls: int
    max_repair_attempts: int
    max_concurrent_requests: int
    max_request_retries: int
    request_timeout_seconds: int
    model_temperature: float
    max_run_cost_usd: Optional[Decimal]
    max_input_tokens: Optional[int]
    max_output_tokens: Optional[int]
    dataset_path: Path
    output_path: Path
    trace_path: Path
    cache_path: Path
    prompt_path: Path
    eval_report_path: Path
    ffmpeg_path: str
    ffprobe_path: str
    max_video_frames: int
    log_level: str
    random_seed: int
    gepa_enabled: bool = False
    audio_enabled: bool = False
    langsmith_tracing: bool = False
    reserved: dict[str, str] = Field(default_factory=dict)
    _secrets: dict[str, str] = PrivateAttr(default_factory=dict)

    def secret(self, name: str) -> str:
        return self._secrets.get(name, "")

    def has_secret(self, name: str) -> bool:
        return bool(self.secret(name))

    def credential_flags(self) -> dict[str, bool]:
        return {name: self.has_secret(name) for name in SECRET_NAMES}

    def provider_secret_name(self, provider: str) -> str:
        try:
            return PROVIDER_SECRET[provider]
        except KeyError as exc:
            raise ValueError(f"unsupported provider: {provider}") from exc

    def api_key_for(self, provider: str, *, role: str) -> str:
        if role == "vision" and self.has_secret("VISION_API_KEY"):
            return self.secret("VISION_API_KEY")
        if role == "eval" and self.has_secret("EVAL_API_KEY"):
            return self.secret("EVAL_API_KEY")
        return self.secret(self.provider_secret_name(provider))


def settings_from_mapping(source: Mapping[str, str], *, root: Path = REPO_ROOT) -> Settings:
    def resolve(name: str, default: str) -> Path:
        raw = _text(source, name, default)
        path = Path(raw)
        return path if path.is_absolute() else root / path

    settings = Settings(
        llm_provider=_text(source, "LLM_PROVIDER", "openai"),
        llm_model=_text(source, "LLM_MODEL", "gpt-4o-mini"),
        llm_base_url=_text(source, "LLM_BASE_URL"),
        vision_provider=_text(source, "VISION_PROVIDER", "openai"),
        vision_model=_text(source, "VISION_MODEL", "gpt-4o-mini"),
        vision_base_url=_text(source, "VISION_BASE_URL"),
        eval_provider=_text(source, "EVAL_PROVIDER", "openai"),
        eval_model=_text(source, "EVAL_MODEL", "gpt-4o-mini"),
        eval_base_url=_text(source, "EVAL_BASE_URL"),
        max_tool_calls=_int(source, "MAX_TOOL_CALLS", 25),
        max_repair_attempts=_int(source, "MAX_REPAIR_ATTEMPTS", 2),
        max_concurrent_requests=_int(source, "MAX_CONCURRENT_REQUESTS", 4),
        max_request_retries=_int(source, "MAX_REQUEST_RETRIES", 3),
        request_timeout_seconds=_int(source, "REQUEST_TIMEOUT_SECONDS", 120),
        model_temperature=float(_text(source, "MODEL_TEMPERATURE", "0") or "0"),
        max_run_cost_usd=_decimal(source, "MAX_RUN_COST_USD"),
        max_input_tokens=_optional_int(source, "MAX_INPUT_TOKENS"),
        max_output_tokens=_optional_int(source, "MAX_OUTPUT_TOKENS"),
        dataset_path=resolve("DATASET_PATH", "dataset"),
        output_path=resolve("OUTPUT_PATH", "output.csv"),
        trace_path=resolve("TRACE_PATH", "code/traces"),
        cache_path=resolve("CACHE_PATH", "code/.cache"),
        prompt_path=resolve("PROMPT_PATH", "code/prompts"),
        eval_report_path=resolve("EVAL_REPORT_PATH", "code/evaluation"),
        ffmpeg_path=_text(source, "FFMPEG_PATH", "ffmpeg"),
        ffprobe_path=_text(source, "FFPROBE_PATH", "ffprobe"),
        max_video_frames=_int(source, "MAX_VIDEO_FRAMES", 12),
        log_level=_text(source, "LOG_LEVEL", "INFO"),
        random_seed=_int(source, "RANDOM_SEED", 42),
        gepa_enabled=_bool(source, "GEPA_ENABLED"),
        audio_enabled=_bool(source, "AUDIO_ENABLED"),
        langsmith_tracing=_bool(source, "LANGSMITH_TRACING"),
        reserved={name: _text(source, name) for name in RESERVED_NAMES},
    )
    settings._secrets = {name: _text(source, name) for name in SECRET_NAMES}
    return settings


def merge_env(file_values: Mapping[str, Optional[str]], environ: Mapping[str, str]) -> dict[str, str]:
    """A non-empty .env value wins. An empty placeholder leaves the process value alone."""
    merged = dict(environ)
    for key, value in file_values.items():
        if value is None:
            continue
        cleaned = str(value).strip()
        if cleaned:
            merged[key] = cleaned
    return merged


def load_settings(env_file: Optional[Path] = None) -> Settings:
    path = env_file or (REPO_ROOT / ".env")
    file_values = dotenv_values(path) if path.exists() else {}
    return settings_from_mapping(merge_env(file_values, os.environ))
