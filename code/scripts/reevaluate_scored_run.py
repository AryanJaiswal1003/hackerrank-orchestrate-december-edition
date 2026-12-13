"""Re-evaluate retained checkpoints with the current local evaluator version."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from evaluation.completion import audit_completion
from evaluation.full_verdict import verdict_for_state


def reevaluate(run_dir: Path) -> dict:
    cases_dir = run_dir / "cases"
    rows = []
    for path in sorted(cases_dir.glob("*.json")):
        checkpoint = json.loads(path.read_text(encoding="utf-8"))
        if checkpoint.get("status") != "completed":
            rows.append({"case_id": checkpoint.get("case_id"), "overall": "ERROR", "error": checkpoint.get("error")})
            continue
        state = {
            key: checkpoint.get(key)
            for key in (
                "request", "contract", "gaps", "calls", "calculations", "creative",
                "comparisons", "plan", "done", "repair_attempts", "notes", "evidence_catalog", "signed_terms",
                "brief", "account_terms", "decision_inputs_fingerprint", "decision_state_dirty",
            )
        }
        structural = checkpoint.get("verification") or {}
        audit = audit_completion(state, structural)
        state["verification"] = structural
        state["obligation_results"] = audit["obligations"]
        verdict = verdict_for_state(state, case_id=checkpoint.get("case_id"))
        rows.append(verdict)
    counts = Counter(row.get("overall") for row in rows)
    unresolved = sum(int(row.get("unresolved_material_obligations") or 0) for row in rows)
    return {
        "evaluator_version": "evaluator-v3",
        "run_dir": str(run_dir),
        "cases": len(rows),
        "verdict_distribution": dict(sorted(counts.items())),
        "unresolved_material_obligations": unresolved,
        "cases_by_overall": {
            key: sorted(row.get("case_id") for row in rows if row.get("overall") == key)
            for key in sorted(counts)
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = reevaluate(args.run_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
