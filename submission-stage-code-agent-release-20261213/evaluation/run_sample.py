"""Run every sample request through the production agent and score it. Worked answers stay in this module."""

from __future__ import annotations

import csv
import json
import traceback
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from agent.graph import run_case
from config import Settings, load_settings
from data_access.archive import CampaignArchive
from evaluation.sample_score import score_state
from evaluation.usage import summarize_calls


def run_sample_evaluation(settings: Settings, dataset_dir: Path) -> dict:
    requests_path = dataset_dir / "sample_marketing_requests.csv"
    worked_path = dataset_dir / "sample_output.csv"
    out_dir = Path(__file__).resolve().parents[1] / "evaluation" / "development"
    trace_dir = settings.trace_path / "development"
    out_dir.mkdir(parents=True, exist_ok=True)
    trace_dir.mkdir(parents=True, exist_ok=True)
    with requests_path.open(encoding="utf-8", newline="") as handle:
        case_ids = [row["case_id"] for row in csv.DictReader(handle)]
    worked = {}
    with worked_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            worked[row["case_id"]] = row
    run_id = str(uuid4())
    workers = min(3, settings.max_concurrent_requests)
    states: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(_run_one, dataset_dir, case_id, trace_dir, run_id): case_id for case_id in case_ids
        }
        for future in as_completed(futures):
            case_id = futures[future]
            try:
                states[case_id] = future.result()
                print(case_id, "done", (states[case_id].get("contract") or {}).get("allocation_mode"), flush=True)
            except Exception as exc:
                states[case_id] = {"request": {"case_id": case_id}, "error": traceback.format_exc().splitlines()[-1], "verification": {"passed": False, "failures": [type(exc).__name__]}}
                print(case_id, "ERROR", type(exc).__name__, flush=True)
    verdicts = []
    predictions = []
    for case_id in case_ids:
        state = states[case_id]
        verdict = score_state(state, worked[case_id]) if "error" not in state else {
            "case_id": case_id,
            "overall": "ERROR",
            "structural": "ERROR",
            "allocation": "ERROR",
            "metrics": "ERROR",
            "creative": "ERROR",
            "comparison": "ERROR",
            "semantic": "ERROR",
            "unresolved_obligations": None,
            "model_calls": 0,
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "error": state.get("error"),
        }
        verdicts.append(verdict)
        plan = state.get("plan") or {}
        if plan:
            predictions.append(plan)
    predictions_path = out_dir / "sample_predictions.csv"
    if predictions:
        with predictions_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(predictions[0].keys()), lineterminator="\n")
            writer.writeheader()
            writer.writerows(predictions)
    verdict_path = out_dir / "sample_verdicts.jsonl"
    with verdict_path.open("w", encoding="utf-8", newline="\n") as handle:
        for verdict in verdicts:
            handle.write(json.dumps(verdict) + "\n")
    summary = _summary(verdicts)
    summary["usage"] = summarize_calls(
        [
            call
            for state in states.values()
            for call in state.get("calls") or []
            if isinstance(call, dict)
        ]
    )
    (out_dir / "baseline_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary))
    return summary


def trace_payload(state: dict, case_id: str) -> dict:
    calls = []
    for call in state.get("calls") or []:
        if not isinstance(call, dict):
            continue
        record = dict(call)
        record.setdefault("case_id", case_id)
        record.setdefault("run_id", state.get("run_id"))
        calls.append(record)
    return {
        "request": {"case_id": case_id},
        "run_id": state.get("run_id"),
        "contract": state.get("contract"),
        "gaps": state.get("gaps"),
        "done": state.get("done"),
        "calls": calls,
        "notes": state.get("notes"),
        "compiled_mode": state.get("compiled_mode"),
        "verification": state.get("verification"),
        "obligation_results": state.get("obligation_results"),
        "calculations": state.get("calculations"),
        "creative": state.get("creative"),
        "comparisons": state.get("comparisons"),
        "plan": state.get("plan"),
    }


def _run_one(dataset_dir: Path, case_id: str, trace_dir: Path, run_id: str) -> dict:
    settings = load_settings()
    with CampaignArchive(dataset_dir) as archive:
        request = next(row for row in archive.load_requests(dataset_dir / "sample_marketing_requests.csv") if row.case_id == case_id)
        state = run_case(archive, settings, request, run_id=run_id)
    kept = trace_payload(state, case_id)
    kept["completion_audit"] = state.get("completion_audit")
    kept["completion_passed"] = state.get("completion_passed")
    kept["repair_attempts"] = state.get("repair_attempts", 0)
    (trace_dir / f"{case_id}.json").write_text(json.dumps(kept), encoding="utf-8")
    return kept


def _summary(verdicts: list[dict]) -> dict:
    overall = {}
    for verdict in verdicts:
        overall[verdict["overall"]] = overall.get(verdict["overall"], 0) + 1
    allocation_pass = sum(verdict.get("allocation") == "PASS" for verdict in verdicts)
    return {
        "cases": len(verdicts),
        "overall": overall,
        "allocation_pass": allocation_pass,
        "prompt_tokens": sum(verdict.get("prompt_tokens") or 0 for verdict in verdicts),
        "completion_tokens": sum(verdict.get("completion_tokens") or 0 for verdict in verdicts),
        "model_calls": sum(verdict.get("model_calls") or 0 for verdict in verdicts),
    }
