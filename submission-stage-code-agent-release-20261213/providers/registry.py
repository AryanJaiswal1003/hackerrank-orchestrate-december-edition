"""Provider names used by LiteLLM. Prefixes are LiteLLM's provider routes."""

from __future__ import annotations

from dataclasses import dataclass

from config import PROVIDER_SECRET


@dataclass(frozen=True)
class ProviderRoute:
    name: str
    secret_name: str
    model_prefix: str


ROUTES = {
    "openai": ProviderRoute("openai", PROVIDER_SECRET["openai"], ""),
    "xai": ProviderRoute("xai", PROVIDER_SECRET["xai"], "xai/"),
    "anthropic": ProviderRoute("anthropic", PROVIDER_SECRET["anthropic"], "anthropic/"),
    "gemini": ProviderRoute("gemini", PROVIDER_SECRET["gemini"], "gemini/"),
    "openrouter": ProviderRoute("openrouter", PROVIDER_SECRET["openrouter"], "openrouter/"),
    "groq": ProviderRoute("groq", PROVIDER_SECRET["groq"], "groq/"),
}


def route_for(provider: str) -> ProviderRoute:
    try:
        return ROUTES[provider]
    except KeyError as exc:
        raise ValueError(f"unsupported provider: {provider}") from exc


def litellm_model(provider: str, model: str) -> str:
    if not model:
        raise ValueError("model is empty")
    if "/" in model:
        return model
    return f"{route_for(provider).model_prefix}{model}"
