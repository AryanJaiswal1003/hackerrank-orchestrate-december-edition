"""Run the independent verification adapters against a scored run."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(ROOT))

from data_access.archive import CampaignArchive
from independent_verification.production_adapter import verify_run


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path, default=Path("dataset"))
    parser.add_argument("--requests", type=Path, default=Path("dataset/marketing_requests.csv"))
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=None, help="Bound the number of production checkpoints inspected")
    args = parser.parse_args()
    with CampaignArchive(args.dataset) as archive:
        requests = archive.load_requests(args.requests)
    report = verify_run(args.dataset, requests, args.run_dir, limit=args.limit)
    for key in ("output_consistency", "brief_retrieval", "funded_placements", "reference_optimizer"):
        report[key] = dict(report[key])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, default=str), encoding="utf-8", newline="\n")
    print(json.dumps({key: report[key] for key in ("cases", "output_consistency", "brief_retrieval", "funded_placements", "reference_optimizer")}, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
