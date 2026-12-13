"""Run synthetic integration diagnostics for scored edge cases."""

from __future__ import annotations

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.complex_diagnostics import run_complex_diagnostics


def main() -> int:
    result = run_complex_diagnostics()
    out = Path(__file__).resolve().parents[1] / "evaluation" / "development" / "complex_constraint_diagnostics_v1.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0 if all(result.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
