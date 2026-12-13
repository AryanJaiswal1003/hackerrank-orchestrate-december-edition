"""Compare preserved benchmark runs under the corrected evaluator."""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.sample_score import score_state


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT.parent / "dataset"
DEVELOPMENT = ROOT / "evaluation" / "development"
ARCHIVE = DEVELOPMENT / "archive"
BASELINE_TRACES = ROOT / "traces" / "archive" / "development_v1" / "development"
CURRENT_TRACES = ROOT / "traces" / "development"


def _worked() -> dict[str, dict]:
    with (DATASET / "sample_output.csv").open(encoding="utf-8", newline="") as handle:
        return {row["case_id"]: row for row in csv.DictReader(handle)}


def _summary(rows: list[dict]) -> dict:
    return {
        "cases": len(rows),
        "overall": dict(Counter(row.get("overall") for row in rows)),
        "allocation_pass": sum(row.get("allocation") == "PASS" for row in rows),
        "metrics_pass": sum(row.get("metrics") == "PASS" for row in rows),
        "semantic": dict(Counter(row.get("semantic") for row in rows)),
        "creative": dict(Counter(row.get("creative") for row in rows)),
        "comparison": dict(Counter(row.get("comparison") for row in rows)),
    }


def _reevaluate(folder: Path, worked: dict[str, dict]) -> list[dict]:
    rows = []
    for path in sorted(folder.glob("*.json")):
        state = json.loads(path.read_text(encoding="utf-8"))
        case_id = state.get("request", {}).get("case_id") or path.stem
        if case_id in worked:
            rows.append(score_state(state, worked[case_id]))
    return rows


def main() -> int:
    worked = _worked()
    baseline_original = json.loads(
        (ARCHIVE / "baseline_v1" / "baseline_report.json").read_text(encoding="utf-8")
    )
    baseline_corrected = _reevaluate(BASELINE_TRACES, worked)
    current_corrected = _reevaluate(CURRENT_TRACES, worked)
    result = {
        "evaluator_version": "evaluator-v2",
        "historical_original_baseline": baseline_original,
        "baseline_outputs_under_corrected_evaluator": _summary(baseline_corrected),
        "current_outputs_under_corrected_evaluator": _summary(current_corrected),
        "attribution": {
            "agent_improvement": "not isolated: the current run changed synthesis and trace behavior as well as evaluator rules",
            "evaluator_correction": "observable by re-evaluating preserved baseline traces with evaluator-v2",
            "stricter_discoveries": "typed obligation and semantic checks expose unresolved explanations and unsupported comparison claims",
            "regressions": "must be read from case-level rows; no causal regression is claimed from aggregate scores alone",
            "incomparable_missing_evidence": "baseline traces omit some raw media/state fields, so creative and certain semantic rows are not fully comparable",
        },
    }
    out = DEVELOPMENT / "evaluator_version_comparison_v2.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
