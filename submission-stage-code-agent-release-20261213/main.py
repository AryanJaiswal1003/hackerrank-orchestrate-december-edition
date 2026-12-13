"""Run the deterministic planner or the complete agent-backed batch."""

from __future__ import annotations

import argparse
import csv
import sys
from decimal import Decimal
from pathlib import Path

from config import load_settings
from data_access.archive import CampaignArchive
from evaluation.structural import verify_plan
from planning.baseline import build_plan, plan_csv_fields

HEADER = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]


def run(dataset_dir: Path, requests_path: Path, out_path: Path | None) -> int:
    failures = 0
    rows = []
    with CampaignArchive(dataset_dir) as archive:
        requests = archive.load_requests(requests_path)
        for request in requests:
            plan = build_plan(archive, request)
            verification = verify_plan(archive, request, plan)
            if not verification.passed:
                failures += 1
                print(f"{request.case_id} FAIL {verification.failures}", file=sys.stderr)
            rows.append(plan_csv_fields(plan))
    print(f"requests={len(rows)} structural_failures={failures}")
    if out_path is not None:
        with out_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"wrote={out_path}")
    return 1 if failures else 0


def main() -> None:
    settings = load_settings()
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path, default=settings.dataset_path)
    parser.add_argument("--requests", type=Path, default=settings.dataset_path / "sample_marketing_requests.csv")
    parser.add_argument("--agent-batch", type=Path, default=None, help="run every request through the complete agent pipeline")
    parser.add_argument("--case", action="append", default=[])
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--workers", type=int, default=None)
    parser.add_argument("--input-price-per-million", type=Decimal, default=Decimal("0.15"))
    parser.add_argument("--output-price-per-million", type=Decimal, default=Decimal("0.60"))
    parser.add_argument("--promote-release", action="store_true", help="promote a complete agent batch into root release artifacts")
    parser.add_argument("--sample-eval", action="store_true")
    args = parser.parse_args()
    if args.sample_eval:
        from evaluation.run_sample import run_sample_evaluation
        summary = run_sample_evaluation(settings, args.dataset)
        sys.exit(0 if summary["cases"] == 37 else 1)
    if args.agent_batch is not None:
        if args.out is None:
            parser.error("--agent-batch requires --out so deterministic and agent-backed outputs cannot be confused")
        from evaluation.run_agent_batch import run_agent_batch
        result = run_agent_batch(
            settings,
            args.dataset,
            args.agent_batch,
            args.out,
            run_id=args.run_id,
            resume=args.resume,
            workers=args.workers,
            input_price_per_million=args.input_price_per_million,
            output_price_per_million=args.output_price_per_million,
            promote_release=args.promote_release,
        )
        sys.exit(0 if result["candidate_written"] else 1)
    if args.case:
        sys.exit(run_agent(settings, args.dataset, args.requests, args.case))
    sys.exit(run(args.dataset, args.requests, args.out))


def run_agent(settings, dataset_dir: Path, requests_path: Path, case_ids: list[str]) -> int:
    import json

    from agent.graph import run_case

    settings.trace_path.mkdir(parents=True, exist_ok=True)
    failures = 0
    with CampaignArchive(dataset_dir) as archive:
        requests = {row.case_id: row for row in archive.load_requests(requests_path)}
        for case_id in case_ids:
            request = requests.get(case_id)
            if request is None:
                scored = archive.load_requests(dataset_dir / "marketing_requests.csv")
                request = next((row for row in scored if row.case_id == case_id), None)
            if request is None:
                print(f"{case_id} missing")
                failures += 1
                continue
            state = run_case(archive, settings, request)
            trace = {
                "case_id": case_id,
                "model": settings.llm_model,
                "contract": state.get("contract"),
                "gaps": state.get("gaps"),
                "done": state.get("done"),
                "calls": state.get("calls"),
                "notes": state.get("notes"),
                "verification": state.get("verification"),
                "creative": state.get("creative"),
                "comparisons": [
                    {"comparison_id": row.get("comparison_id"), "arms": row.get("arms")}
                    for row in state.get("comparisons") or []
                ],
                "allocations_json": (state.get("plan") or {}).get("allocations_json"),
                "unallocated_budget_usd": (state.get("plan") or {}).get("unallocated_budget_usd"),
            }
            path = settings.trace_path / f"{case_id}.json"
            path.write_text(json.dumps(trace, indent=2), encoding="utf-8")
            verification = state.get("verification") or {}
            print(
                case_id,
                "mode", (state.get("contract") or {}).get("allocation_mode"),
                "tools", state.get("done"),
                "structural", verification.get("passed"),
                "trace", path.name,
            )
            if not verification.get("passed"):
                failures += 1
                print(verification.get("failures"))
    return 1 if failures else 0


if __name__ == "__main__":
    main()
