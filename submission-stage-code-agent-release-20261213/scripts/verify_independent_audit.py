"""Verify the downloaded independent-audit pack without using scored answers."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
AUDIT = ROOT / "independent_audit"


def _read(name: str):
    return json.loads((AUDIT / name).read_text(encoding="utf-8"))


def verify() -> dict[str, object]:
    required = [
        AUDIT / "README.md",
        AUDIT / "synthetic_fixtures.json",
        AUDIT / "evaluator_calibration.json",
        AUDIT / "metamorphic_tests.md",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    fixtures = _read("synthetic_fixtures.json") if not missing else {}
    calibration = _read("evaluator_calibration.json") if not missing else {}
    metamorphic = (AUDIT / "metamorphic_tests.md").read_text(encoding="utf-8") if not missing else ""
    rows = fixtures.get("fixtures") or []
    fixture_ids = [row.get("id") for row in rows if isinstance(row, dict)]
    fixture_id_ok = len(rows) == 22 and len(fixture_ids) == len(set(fixture_ids)) and all(
        str(value).startswith("SYN-") for value in fixture_ids
    )
    verdict_values = set((fixtures.get("verdict_vocabulary") or {}).keys())
    fixture_verdicts_ok = all(
        isinstance(row.get("expected", {}).get("evaluator", {}).get("overall"), str)
        and row["expected"]["evaluator"]["overall"] in verdict_values
        for row in rows
    )
    budget_checks = []
    for row in rows:
        expected = row.get("expected") or {}
        budget = row.get("input", {}).get("budget_usd")
        allocations = expected.get("allocations")
        unallocated = expected.get("unallocated_budget_usd")
        amounts = [
            item.get("allocation_usd")
            for item in allocations or []
            if isinstance(item, dict) and isinstance(item.get("allocation_usd"), (int, float))
        ]
        if budget is not None and unallocated is not None and len(amounts) == len(allocations or []):
            budget_checks.append(abs(sum(amounts) + unallocated - budget) < 1e-9)
    calibration_count = len(calibration.get("calibrations") or [])
    correct_count = len((calibration.get("correct_outputs") or {}).keys())
    metamorphic_count = len(re.findall(r"^\| MT-\d+ ", metamorphic, re.MULTILINE))
    return {
        "files_present": not missing,
        "missing_files": missing,
        "synthetic_fixture_count": len(rows),
        "synthetic_fixture_ids_unique": fixture_id_ok,
        "synthetic_expected_verdicts_valid": fixture_verdicts_ok,
        "synthetic_budget_invariants_checked": len(budget_checks),
        "synthetic_budget_invariants_passed": sum(budget_checks),
        "calibration_correct_output_baselines": correct_count,
        "calibration_adversarial_cases": calibration_count,
        "metamorphic_specification_count": metamorphic_count,
        "critical_pack_ready": (
            not missing
            and fixture_id_ok
            and fixture_verdicts_ok
            and all(budget_checks)
            and correct_count == 9
            and calibration_count == 12
            and metamorphic_count == 27
        ),
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
