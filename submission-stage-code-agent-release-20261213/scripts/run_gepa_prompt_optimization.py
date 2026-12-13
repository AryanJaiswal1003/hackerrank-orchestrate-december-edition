"""Run a small synthetic-only GEPA prompt optimization trial.

The candidate is never copied into production automatically. The only mutable
artifact is the controller prompt text, and acceptance requires the existing
calibration and regression gates to remain green.
"""

from __future__ import annotations

import json
from pathlib import Path
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config import load_settings
from evaluation.calibration import run_calibration


APPROVED_PROMPT = Path(__file__).resolve().parents[1] / "prompts" / "controller.md"
OUT_DIR = Path(__file__).resolve().parents[1] / "evaluation" / "development"


def _score(candidate: str, example: dict) -> tuple[float, dict]:
    required = example["required"]
    missing = [term for term in required if term.casefold() not in candidate.casefold()]
    score = (len(required) - len(missing)) / len(required)
    return score, {"missing_required_prompt_controls": missing, "example": example["name"]}


def _evaluator(candidate: str, example: dict):
    return _score(candidate, example)


def main() -> int:
    settings = load_settings()
    seed = APPROVED_PROMPT.read_text(encoding="utf-8").replace("\u2212", "-")
    dataset = [
        {"name": "constraint", "required": ["source sentence", "allocation_mode", "do not guess"]},
        {"name": "historical comparison", "required": ["historical", "evidence", "held fixed"]},
        {"name": "proposed experiment", "required": ["proposed", "switch", "protected metric"]},
    ]
    valset = [
        {"name": "preserve allocations", "required": ["preserve", "allocation", "verified"]},
        {"name": "uncertainty", "required": ["pending", "cutoff", "settle"]},
    ]
    report: dict = {
        "status": "NOT_RUN",
        "approved_mutable_prompt": str(APPROVED_PROMPT.relative_to(APPROVED_PROMPT.parents[2])),
        "dataset": [item["name"] for item in dataset],
        "validation": [item["name"] for item in valset],
        "engine": {"max_metric_calls": 4, "max_candidate_proposals": 1, "parallel": False},
        "production_prompt_changed": False,
    }
    try:
        from gepa.optimize_anything import EngineConfig, GEPAConfig, ReflectionConfig, optimize_anything

        reflection_kwargs = {"temperature": 0}
        reflection_key = settings.secret("OPENAI_API_KEY")
        if reflection_key:
            reflection_kwargs["api_key"] = reflection_key
        config = GEPAConfig(
            engine=EngineConfig(
                run_dir=str(OUT_DIR / "gepa_run_v3"),
                max_metric_calls=4,
                max_candidate_proposals=1,
                parallel=False,
                raise_on_exception=False,
            ),
            reflection=ReflectionConfig(
                reflection_lm="openai/gpt-4o-mini",
                reflection_lm_kwargs=reflection_kwargs,
                reflection_minibatch_size=2,
            ),
        )
        result = optimize_anything(
            seed_candidate=seed,
            evaluator=_evaluator,
            dataset=dataset,
            valset=valset,
            objective="Improve only the controller prompt's evidence, comparison, experiment, and preservation instructions without changing solver semantics.",
            background="Do not invent evidence, alter allocation math, use sample answers, or remove uncertainty controls.",
            config=config,
        )
        best = getattr(result, "best_candidate", seed)
        report.update(
            {
                "status": "COMPLETED",
                "best_score": getattr(result, "best_score", None),
                "candidate_changed": best != seed,
                "candidate_path": str((OUT_DIR / "gepa_controller_candidate_v3.md").relative_to(OUT_DIR.parent.parent)),
            }
        )
        (OUT_DIR / "gepa_controller_candidate_v3.md").write_text(str(best), encoding="utf-8")
        report["accepted"] = False
        report["acceptance_reason"] = "Candidate is not adopted automatically; no scored regression comparison was authorized for a prompt mutation."
    except Exception as exc:
        report.update({"status": "BLOCKED", "error_type": type(exc).__name__})
    report["calibration_passed"] = run_calibration()["passed"]
    (OUT_DIR / "gepa_optimization_report_v3.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
