from evaluation.reward import score_reward
from evaluation.run_sample import trace_payload
from evaluation.usage import summarize_calls


def test_trace_payload_keeps_failed_and_unknown_usage():
    payload = trace_payload(
        {
            "calls": [
                {"purpose": "interpret", "prompt_tokens": 10, "completion_tokens": 2},
                {"purpose": "repair", "prompt_tokens": None, "completion_tokens": None},
            ],
            "compiled_mode": "continuous",
        },
        "case_x",
    )
    assert payload["calls"][1]["prompt_tokens"] is None
    assert len(payload["calls"]) == 2
    assert payload["compiled_mode"] == "continuous"


def test_critical_allocation_failure_overrides_quality():
    result = score_reward({"allocation": "FAIL", "structural": "PASS", "metrics": "PASS", "semantic": "PASS", "overall": "FAIL"})
    assert result["critical"] is True
    assert result["reward"] == -1.0


def test_partial_explanation_does_not_score_as_perfect():
    result = score_reward({"allocation": "PASS", "structural": "PASS", "metrics": "PASS", "semantic": "PARTIAL", "creative": "NOT_APPLICABLE", "comparison": "NOT_APPLICABLE", "overall": "PARTIAL"})
    assert result["critical"] is False
    assert result["reward"] < 1.0


def test_usage_reconciles_retries_cache_hits_and_unknown_tokens():
    result = summarize_calls(
        [
            {
                "call_id": "call_1",
                "status": "success",
                "prompt_tokens": 10,
                "completion_tokens": 2,
                "attempts": [
                    {"attempt_id": "attempt_1", "status": "failed"},
                    {"attempt_id": "attempt_2", "status": "success"},
                ],
            },
            {
                "call_id": "call_2",
                "status": "cache_hit",
                "cache_hit": True,
                "prompt_tokens": None,
                "completion_tokens": None,
                "attempts": [],
            },
        ]
    )
    assert result["logical_calls"] == 2
    assert result["attempts"] == 2
    assert result["retries"] == 1
    assert result["cache_hits"] == 1
    assert result["prompt_tokens"] == 10
    assert result["unknown_prompt_token_records"] == 1
    assert result["reconciled"]
