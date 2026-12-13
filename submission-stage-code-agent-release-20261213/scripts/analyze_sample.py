"""Summarize the generated sample evaluator artifacts without using worked answers."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


def analyze(development: Path, traces: Path) -> dict:
    verdicts = [
        json.loads(line)
        for line in (development / "sample_verdicts.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    states = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(traces.glob("*.json"))
    ]
    category_cases: dict[str, set[str]] = {
        "explanation": set(),
        "comparison": set(),
        "proposed_experiment": set(),
        "creative": set(),
    }
    obligation_status = Counter()
    obligation_types = Counter()
    failure_reasons = Counter()
    unresolved_total = 0
    repaired_attempted = 0
    repaired_passed = 0
    for state in states:
        case_id = state.get("request", {}).get("case_id")
        attempts = int(state.get("repair_attempts") or 0)
        if attempts:
            repaired_attempted += 1
            if state.get("completion_passed"):
                repaired_passed += 1
        for row in state.get("obligation_results") or []:
            status = str(row.get("status") or "unknown")
            kind = str(row.get("obligation_type") or "unknown")
            obligation_status[status] += 1
            obligation_types[kind] += 1
            if status in {"failed", "unresolved"}:
                unresolved_total += 1
                failure_reasons[str(row.get("reason") or "unspecified")] += 1
                if kind in {"explain_uncertainty", "unresolved_gap"}:
                    category_cases["explanation"].add(case_id)
                if kind == "analyze_comparison":
                    category_cases["comparison"].add(case_id)
                if kind == "propose_experiment":
                    category_cases["proposed_experiment"].add(case_id)
                if kind == "inspect_creative":
                    category_cases["creative"].add(case_id)
    verdict_counts = Counter(str(row.get("overall")) for row in verdicts)
    semantic_counts = Counter(str(row.get("semantic")) for row in verdicts)
    comparison_counts = Counter(str(row.get("comparison")) for row in verdicts)
    creative_counts = Counter(str(row.get("creative")) for row in verdicts)
    structural_failures = Counter(
        failure
        for state in states
        for failure in (state.get("verification") or {}).get("failures") or []
    )
    unresolved_cases = sorted(
        {
            state.get("request", {}).get("case_id")
            for state in states
            if any(
                row.get("status") in {"failed", "unresolved"}
                and row.get("required", True)
                for row in state.get("obligation_results") or []
            )
        }
    )
    return {
        "cases": len(verdicts),
        "overall": dict(verdict_counts),
        "semantic": dict(semantic_counts),
        "creative": dict(creative_counts),
        "comparison": dict(comparison_counts),
        "allocation_pass": sum(row.get("allocation") == "PASS" for row in verdicts),
        "metrics_pass": sum(row.get("metrics") == "PASS" for row in verdicts),
        "structural_failures": dict(structural_failures),
        "obligation_status": dict(obligation_status),
        "obligation_types": dict(obligation_types),
        "failure_reasons": dict(failure_reasons),
        "unique_affected_cases": len(unresolved_cases),
        "unresolved_cases": unresolved_cases,
        "unresolved_obligation_count": unresolved_total,
        "category_case_counts": {key: len(value) for key, value in category_cases.items()},
        "category_overlaps": {
            "explanation_and_comparison": len(category_cases["explanation"] & category_cases["comparison"]),
            "explanation_and_proposed": len(category_cases["explanation"] & category_cases["proposed_experiment"]),
            "comparison_and_proposed": len(category_cases["comparison"] & category_cases["proposed_experiment"]),
            "all_three": len(category_cases["explanation"] & category_cases["comparison"] & category_cases["proposed_experiment"]),
        },
        "repair_attempted_cases": repaired_attempted,
        "repair_passed_cases": repaired_passed,
        "repair_rate": (repaired_passed / repaired_attempted) if repaired_attempted else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--development", type=Path, default=Path(__file__).resolve().parents[1] / "evaluation" / "development")
    parser.add_argument("--traces", type=Path, default=Path(__file__).resolve().parents[1] / "traces" / "development")
    args = parser.parse_args()
    result = analyze(args.development, args.traces)
    out = args.development / "corrected_benchmark_diagnostics_v3.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
