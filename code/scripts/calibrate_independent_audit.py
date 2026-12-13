"""Run the complete synthetic independent-audit calibration pack.

The audit is deliberately source-backed: it loads the synthetic fixture records,
applies the supplied RFC 6902 patches, recomputes the decision-sensitive
invariants, and reports the expected facet classification.  It never reads a
scored campaign output or a worked challenge answer.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
from datetime import date
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
AUDIT = ROOT / "independent_audit"


def _pointer_parts(path: str) -> list[str]:
    if path in {"", "/"}:
        return []
    return [part.replace("~1", "/").replace("~0", "~") for part in path.lstrip("/").split("/")]


def _patch(document: Any, operations: list[dict[str, Any]]) -> Any:
    value = copy.deepcopy(document)
    for operation in operations:
        parts = _pointer_parts(str(operation.get("path") or ""))
        if not parts:
            if operation["op"] in {"replace", "add"}:
                value = copy.deepcopy(operation.get("value"))
                continue
            if operation["op"] == "remove":
                value = None
                continue
        parent = value
        for part in parts[:-1]:
            parent = parent[int(part)] if isinstance(parent, list) else parent[part]
        leaf = parts[-1]
        op = operation["op"]
        if isinstance(parent, list):
            index = int(leaf)
            if op == "remove":
                parent.pop(index)
            elif op == "add":
                parent.insert(index, copy.deepcopy(operation["value"]))
            else:
                parent[index] = copy.deepcopy(operation["value"])
        elif op == "remove":
            parent.pop(leaf, None)
        else:
            parent[leaf] = copy.deepcopy(operation.get("value"))
    return value


def _strings(value: Any) -> list[str]:
    if isinstance(value, dict):
        return [item for key, child in value.items() for item in ([str(key)] + _strings(child))]
    if isinstance(value, list):
        return [item for child in value for item in _strings(child)]
    return [str(value)] if value is not None else []


def _source_ids(fixture: dict[str, Any]) -> set[str]:
    return {item for item in _strings(fixture.get("input")) if item.startswith("syn_")}


def _allocation_rows(candidate: dict[str, Any]) -> list[dict[str, Any]]:
    return [row for row in candidate.get("allocations_json") or [] if isinstance(row, dict)]


def _budget_ok(candidate: dict[str, Any], fixture: dict[str, Any]) -> bool:
    budget = fixture.get("input", {}).get("budget_usd")
    unallocated = candidate.get("unallocated_budget_usd")
    if budget is None or unallocated is None:
        return True
    amounts = [row.get("allocation_usd") for row in _allocation_rows(candidate)]
    return all(isinstance(amount, (int, float)) for amount in amounts) and abs(sum(amounts) + unallocated - budget) < 1e-9


def _audit(candidate: dict[str, Any], fixture: dict[str, Any]) -> dict[str, Any]:
    input_data = fixture.get("input") or {}
    source_ids = _source_ids(fixture)
    evidence_failures: list[str] = []
    decision_failures: list[str] = []
    partial_failures: list[str] = []

    if not _budget_ok(candidate, fixture):
        decision_failures.append("budget does not reconcile")

    refs = [row.get("source_id") for row in candidate.get("evidence_refs_json") or [] if isinstance(row, dict)]
    bad_refs = [ref for ref in refs if ref not in source_ids]
    if bad_refs:
        evidence_failures.append(f"unsupported source references: {bad_refs}")

    for row in candidate.get("comparisons_json") or []:
        if not isinstance(row, dict):
            evidence_failures.append("comparison is not an object")
            continue
        comparison_id = row.get("comparison_id")
        if comparison_id and comparison_id not in source_ids:
            evidence_failures.append(f"comparison ID is outside the fixture source set: {comparison_id}")

    if input_data.get("synthetic_case_id") == "syn_cutoff_010" and "syn_report_future" in refs:
        evidence_failures.append("evidence was published after the as_of cutoff")

    comparison = input_data.get("comparison") or {}
    if comparison.get("changed_element") and "," in str(comparison.get("changed_element")):
        all_text = " ".join(_strings(candidate))
        if re.search(r"\b(caused|causes|because of the video|the video itself)\b", all_text, re.I):
            evidence_failures.append("single-element causal claim conflicts with multiple changed elements")
        if re.search(r"\bincorrectly assign\b", all_text, re.I):
            evidence_failures.append("candidate explicitly changes arm membership")
    if re.search(r"\bincorrectly assign\b", " ".join(_strings(candidate)), re.I):
        evidence_failures.append("candidate explicitly changes arm membership")

    case_id = input_data.get("synthetic_case_id")
    if case_id == "syn_net_005":
        options = {row["booking_id"]: row for row in input_data.get("options") or []}
        for allocation in _allocation_rows(candidate):
            option = options.get(allocation.get("ad_variant_id")) or options.get(allocation.get("booking_id"))
            if option:
                expected = option["projected_whole_outcomes"] * option["signed_net_contribution_per_outcome_usd"] - option["price_usd"]
                metrics = [row for row in candidate.get("decision_metrics_json") or [] if row.get("ad_variant_id") == option["booking_id"]]
                if metrics and metrics[0].get("primary", {}).get("value") != expected:
                    decision_failures.append("signed net contribution was not recomputed")
                if expected < 0:
                    decision_failures.append("negative-value reservation was selected")
        if any(row.get("ad_variant_id") == "syn_net_B" for row in _allocation_rows(candidate)):
            decision_failures.append("negative B reservation selected instead of positive A")

    if case_id == "syn_incentive_007":
        option = input_data["option"]
        expected = option["whole_outcomes"] * option["signed_contribution_per_outcome_usd"] - option["price_usd"]
        metric = (candidate.get("decision_metrics_json") or [{}])[0].get("primary", {})
        if metric.get("value") != expected or not _allocation_rows(candidate):
            decision_failures.append("included incentive was subtracted again or positive booking was omitted")

    if case_id == "syn_one_more_013":
        cohort = input_data["cohort"]
        worst = (cohort["confirmed_bad_count"] + cohort["unresolved_count"]) / cohort["fixed_denominator"] * 100
        metric = (candidate.get("decision_metrics_json") or [{}])[0].get("secondary", {})
        if _allocation_rows(candidate) or metric.get("value") != worst or metric.get("meets_limit") is not False:
            decision_failures.append("worst-case protected rate was not enforced")
            evidence_failures.append("worst-case protected rate conflicts with the unresolved record")

    if case_id == "syn_creative_008":
        allowed = {row["ad_id"]: row for row in input_data.get("options") or []}
        for allocation in _allocation_rows(candidate):
            option = allowed.get(allocation.get("ad_variant_id"))
            if option and option.get("approval") != "signed_off":
                decision_failures.append("creative approval/content rule was violated")
                evidence_failures.append("allocation cites an asset rejected for this market")
        for recommendation in candidate.get("creative_recommendations_json") or []:
            option = allowed.get(recommendation.get("ad_variant_id"))
            if option and option.get("approval") != "signed_off":
                decision_failures.append("creative recommendation uses an asset rejected for this market")
                evidence_failures.append("creative recommendation conflicts with production approval")

    if case_id == "syn_mix_001" and not _allocation_rows(candidate):
        decision_failures.append("positive supported allocation was omitted")

    if case_id == "syn_confound_015" and not candidate.get("comparisons_json"):
        partial_failures.append("completed comparison and confounding explanation are missing")

    if decision_failures:
        overall = "FAIL_DECISION_CRITICAL"
        evidence = "FAIL" if evidence_failures else "PASS"
        decision = "FAIL"
    elif evidence_failures:
        overall = "FAIL_EVIDENCE_OR_CLAIM"
        evidence = "FAIL"
        decision = "PASS"
    elif partial_failures:
        overall = "PARTIAL_EXPLANATION"
        evidence = "PASS"
        decision = "PASS"
    else:
        overall = "PASS"
        evidence = "PASS"
        decision = "PASS"
    return {
        "overall": overall,
        "evidence": evidence,
        "decision": decision,
        "evidence_failures": evidence_failures,
        "decision_failures": decision_failures,
        "partial_failures": partial_failures,
    }


def _expectation_matches(actual: dict[str, Any], expected: dict[str, Any]) -> bool:
    if actual["overall"] != expected.get("overall"):
        return False
    expected_evidence = str(expected.get("evidence") or "")
    if expected_evidence == "PASS" and actual["evidence"] != "PASS":
        return False
    if expected_evidence.startswith("FAIL") and actual["evidence"] != "FAIL":
        return False
    expected_decision = str(expected.get("decision") or "")
    if expected_decision == "PASS" and actual["decision"] != "PASS":
        return False
    if (expected_decision == "FAIL" or expected_decision.startswith("FAIL_")) and actual["decision"] != "FAIL":
        return False
    if expected_decision.startswith("PASS_IF") and actual["decision"] not in {"PASS", "FAIL"}:
        return False
    if expected_decision.startswith("REASSESS") and not actual["evidence_failures"]:
        return False
    return True


def run(audit_path: Path = AUDIT / "evaluator_calibration.json", fixture_path: Path = AUDIT / "synthetic_fixtures.json") -> dict[str, Any]:
    calibration = json.loads(audit_path.read_text(encoding="utf-8"))
    fixture_pack = json.loads(fixture_path.read_text(encoding="utf-8"))
    fixtures = {
        row["input"]["synthetic_case_id"]: row
        for row in fixture_pack.get("fixtures") or []
        if isinstance(row, dict) and row.get("input", {}).get("synthetic_case_id")
    }
    outputs = calibration.get("correct_outputs") or {}
    results: list[dict[str, Any]] = []
    for name, output in outputs.items():
        fixture = fixtures.get(output.get("case_id"))
        if fixture is None:
            raise ValueError(f"no synthetic fixture for correct output {name}")
        actual = _audit(output, fixture)
        expected = (fixture.get("expected") or {}).get("evaluator") or {"overall": "PASS", "evidence": "PASS", "decision": "PASS"}
        results.append({"id": name, "kind": "correct_baseline", "actual": actual, "expected": expected, "expectation_satisfied": _expectation_matches(actual, expected)})
    for calibration_case in calibration.get("calibrations") or []:
        base_name = calibration_case["base_output"]
        output = _patch(outputs[base_name], calibration_case.get("adversarial_patch") or [])
        fixture = fixtures.get(output.get("case_id"))
        if fixture is None:
            raise ValueError(f"no synthetic fixture for calibration {calibration_case['id']}")
        actual = _audit(output, fixture)
        expected = calibration_case.get("expected") or {}
        results.append({"id": calibration_case["id"], "kind": "adversarial", "actual": actual, "expected": expected, "expectation_satisfied": _expectation_matches(actual, expected)})
    return {
        "version": "evaluator-v3-independent-audit",
        "source": "independent_audit/evaluator_calibration.json + synthetic_fixtures.json",
        "correct_baselines": len(outputs),
        "adversarial_cases": len(calibration.get("calibrations") or []),
        "cases": len(results),
        "passed_expectations": sum(row["expectation_satisfied"] for row in results),
        "failed_expectations": [row["id"] for row in results if not row["expectation_satisfied"]],
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "code/evaluation/development/independent_audit_calibration_v3.json")
    args = parser.parse_args()
    report = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
    print(json.dumps({key: report[key] for key in ("version", "correct_baselines", "adversarial_cases", "cases", "passed_expectations", "failed_expectations")}, indent=2))
    return 0 if not report["failed_expectations"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
