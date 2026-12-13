from decimal import Decimal

from config import REPO_ROOT, merge_env, settings_from_mapping


def test_blank_models_default_to_gpt_4o_mini_and_secrets_are_not_in_the_dump():
    settings = settings_from_mapping(
        {
            "OPENAI_API_KEY": "sk-test-value-not-real",
            "VISION_MODEL": "",
            "LLM_MODEL": "",
        }
    )
    assert settings.llm_model == "gpt-4o-mini"
    assert settings.vision_model == "gpt-4o-mini"
    assert settings.eval_model == "gpt-4o-mini"
    assert settings.has_secret("OPENAI_API_KEY")
    assert "sk-test-value-not-real" not in repr(settings)
    assert "sk-test-value-not-real" not in str(settings.model_dump())


def test_execution_limits_and_paths_come_from_the_mapping():
    settings = settings_from_mapping(
        {
            "MAX_TOOL_CALLS": "7",
            "MAX_REPAIR_ATTEMPTS": "1",
            "REQUEST_TIMEOUT_SECONDS": "15",
            "MODEL_TEMPERATURE": "0",
            "DATASET_PATH": "dataset",
            "GEPA_ENABLED": "false",
        }
    )
    assert settings.max_tool_calls == 7
    assert settings.max_repair_attempts == 1
    assert settings.request_timeout_seconds == 15
    assert settings.model_temperature == 0
    assert settings.dataset_path == REPO_ROOT / "dataset"
    assert settings.gepa_enabled is False
    assert settings.max_run_cost_usd is None


def test_env_example_lists_key_slots_and_the_vision_model():
    example = (REPO_ROOT / ".env.example").read_text(encoding="utf-8")
    for name in (
        "OPENAI_API_KEY=",
        "XAI_API_KEY=",
        "ANTHROPIC_API_KEY=",
        "GEMINI_API_KEY=",
        "OPENROUTER_API_KEY=",
        "GROQ_API_KEY=",
        "VISION_API_KEY=",
        "EVAL_API_KEY=",
    ):
        assert name in example
    assert "VISION_MODEL=gpt-4o-mini" in example
    assert "sk-" not in example


def test_missing_provider_credential_is_reported_without_a_value():
    settings = settings_from_mapping({"LLM_PROVIDER": "openai"})
    assert settings.has_secret("OPENAI_API_KEY") is False
    assert settings.credential_flags()["OPENAI_API_KEY"] is False


def test_a_pasted_env_value_overrides_the_process_and_a_blank_line_does_not():
    merged = merge_env(
        {"OPENAI_API_KEY": "sk-from-file", "XAI_API_KEY": "", "LLM_MODEL": "gpt-4o-mini"},
        {"OPENAI_API_KEY": "sk-from-process", "XAI_API_KEY": "xai-from-process"},
    )
    settings = settings_from_mapping(merged)
    assert settings.secret("OPENAI_API_KEY") == "sk-from-file"
    assert settings.secret("XAI_API_KEY") == "xai-from-process"
    assert settings.llm_model == "gpt-4o-mini"


def test_cost_cap_parses_when_present():
    settings = settings_from_mapping({"MAX_RUN_COST_USD": "2.50", "MAX_OUTPUT_TOKENS": "40"})
    assert settings.max_run_cost_usd == Decimal("2.50")
    assert settings.max_output_tokens == 40
