"""Durable full-agent batch execution and release reporting."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import subprocess
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any
from uuid import uuid4

from agent.graph import run_case
from config import Settings, load_settings
from data_access.archive import CampaignArchive
from evaluation.full_verdict import verdict_for_state
from evaluation.usage import summarize_calls
from providers.llm import redact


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


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _atomic_json(path: Path, payload: dict[str, Any]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    temporary.replace(path)


def _normalize_calls(calls: list[dict[str, Any]], case_id: str, run_id: str) -> list[dict[str, Any]]:
    normalized = []
    for call in calls:
        if not isinstance(call, dict):
            continue
        row = dict(call)
        row.setdefault("case_id", case_id)
        row.setdefault("run_id", run_id)
        normalized.append(row)
    return normalized


def _checkpoint(state: dict[str, Any], request: Any, settings: Settings, run_id: str) -> dict[str, Any]:
    case_id = request.case_id
    calls = _normalize_calls(state.get("calls") or [], case_id, run_id)
    verdict = verdict_for_state({**state, "calls": calls}, case_id=case_id)
    return {
        "status": "completed",
        "case_id": case_id,
        "run_id": run_id,
        "request": request.model_dump(mode="json"),
        "model": {
            "llm": settings.llm_model,
            "vision": settings.vision_model,
            "evaluation": settings.eval_model,
        },
        "contract": state.get("contract"),
        "gaps": state.get("gaps"),
        "done": state.get("done"),
        "calls": calls,
        "notes": state.get("notes"),
        "compiled_mode": state.get("compiled_mode"),
        "verification": state.get("verification"),
        "obligation_results": state.get("obligation_results"),
        "completion_audit": state.get("completion_audit"),
        "completion_passed": state.get("completion_passed"),
        "repair_attempts": state.get("repair_attempts", 0),
        "calculations": state.get("calculations"),
        "signed_terms": state.get("signed_terms"),
        "evidence_catalog": state.get("evidence_catalog"),
        "brief": state.get("brief"),
        "account_terms": state.get("account_terms"),
        "decision_inputs_fingerprint": state.get("decision_inputs_fingerprint"),
        "decision_state_dirty": state.get("decision_state_dirty"),
        "creative": state.get("creative"),
        "comparisons": state.get("comparisons"),
        "plan": state.get("plan"),
        "verdict": verdict,
        "recorded_at": _utc_now(),
    }


def _error_checkpoint(request: Any, settings: Settings, run_id: str, exc: BaseException) -> dict[str, Any]:
    message = redact(f"{type(exc).__name__}: {exc}")
    return {
        "status": "error",
        "case_id": request.case_id,
        "run_id": run_id,
        "request": request.model_dump(mode="json"),
        "model": {"llm": settings.llm_model, "vision": settings.vision_model, "evaluation": settings.eval_model},
        "error": message,
        "traceback_tail": redact(traceback.format_exc().splitlines()[-1] if traceback.format_exc() else message),
        "verdict": verdict_for_state({"request": request.model_dump(mode="json"), "error": message}, case_id=request.case_id),
        "recorded_at": _utc_now(),
    }


def _execute_case(dataset_dir: Path, request: Any, settings: Settings, run_id: str) -> dict[str, Any]:
    try:
        with CampaignArchive(dataset_dir) as archive:
            state = run_case(archive, settings, request, run_id=run_id)
        return _checkpoint(state, request, settings, run_id)
    except Exception as exc:  # preserve the failure and let the batch continue
        return _error_checkpoint(request, settings, run_id, exc)


def _write_output(path: Path, rows: list[dict[str, Any]]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def _all_calls(checkpoints: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        call
        for checkpoint in checkpoints
        for call in checkpoint.get("calls") or []
        if isinstance(call, dict)
    ]


def _price_report(
    usage: dict[str, Any],
    input_price: Decimal | None,
    output_price: Decimal | None,
) -> dict[str, Any]:
    if input_price is None or output_price is None:
        return {
            "estimated_total_cost_usd": None,
            "estimated_cost_status": "UNKNOWN: price assumptions were not supplied",
        }
    input_cost = Decimal(usage["prompt_tokens"]) * input_price / Decimal(1_000_000)
    output_cost = Decimal(usage["completion_tokens"]) * output_price / Decimal(1_000_000)
    total = (input_cost + output_cost).quantize(Decimal("0.000001"))
    status = "MEASURED_TOKENS_ONLY" if usage.get("unknown_prompt_token_records") or usage.get("unknown_completion_token_records") else "MEASURED"
    return {
        "input_price_usd_per_1m_tokens": str(input_price),
        "output_price_usd_per_1m_tokens": str(output_price),
        "estimated_input_cost_usd": str(input_cost.quantize(Decimal("0.000001"))),
        "estimated_output_cost_usd": str(output_cost.quantize(Decimal("0.000001"))),
        "estimated_total_cost_usd": str(total),
        "estimated_cost_status": status,
    }


def _known_cost(calls: list[dict[str, Any]], input_price: Decimal | None, output_price: Decimal | None) -> Decimal | None:
    if input_price is None or output_price is None:
        return None
    usage = summarize_calls(calls)
    return (
        Decimal(usage["prompt_tokens"]) * input_price / Decimal(1_000_000)
        + Decimal(usage["completion_tokens"]) * output_price / Decimal(1_000_000)
    )


def _provenance(settings: Settings, dataset_dir: Path, requests_path: Path) -> dict[str, Any]:
    """Return non-secret source, prompt, and runtime fingerprints for resume safety."""

    code_root = Path(__file__).resolve().parents[1]
    files = sorted(
        path
        for path in code_root.rglob("*")
        if path.is_file()
        and (path.suffix.lower() in {".py", ".md"})
        and ".cache" not in path.parts
        and "traces" not in path.parts
    )
    source_hash = hashlib.sha256()
    prompt_hash = hashlib.sha256()
    source_count = 0
    prompt_count = 0
    for path in files:
        relative = path.relative_to(code_root).as_posix()
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if relative.startswith("prompts/"):
            prompt_hash.update(f"{relative}:{digest}\n".encode())
            prompt_count += 1
        else:
            source_hash.update(f"{relative}:{digest}\n".encode())
            source_count += 1
    try:
        git_commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=code_root.parent,
            check=False,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except OSError:
        git_commit = "unavailable"
    config_payload = {
        "llm_provider": settings.llm_provider,
        "llm_model": settings.llm_model,
        "vision_provider": settings.vision_provider,
        "vision_model": settings.vision_model,
        "eval_provider": settings.eval_provider,
        "eval_model": settings.eval_model,
        "max_tool_calls": settings.max_tool_calls,
        "max_repair_attempts": settings.max_repair_attempts,
        "max_request_retries": settings.max_request_retries,
        "request_timeout_seconds": settings.request_timeout_seconds,
        "model_temperature": settings.model_temperature,
        "random_seed": settings.random_seed,
        "dataset_dir": str(dataset_dir.resolve()),
        "requests_path": str(requests_path.resolve()),
        "request_sha256": hashlib.sha256(requests_path.read_bytes()).hexdigest(),
    }
    config_text = json.dumps(config_payload, sort_keys=True, separators=(",", ":"))
    return {
        "git_commit": git_commit,
        "source_sha256": source_hash.hexdigest(),
        "source_file_count": source_count,
        "prompt_sha256": prompt_hash.hexdigest(),
        "prompt_file_count": prompt_count,
        "config_sha256": hashlib.sha256(config_text.encode()).hexdigest(),
        "config": config_payload,
    }


def _evaluation_markdown(run_id: str, checkpoints: list[dict[str, Any]]) -> str:
    lines = [
        "# Full agent-backed scored evaluation",
        "",
        f"Run ID: `{run_id}`",
        "",
        "Each verdict below is produced from the archive-backed structural verifier, the independent obligation audit, the final plan, and the retained execution trace. Structural validity is not treated as overall correctness.",
        "",
    ]
    for checkpoint in sorted(checkpoints, key=lambda row: row.get("case_id", "")):
        verdict = checkpoint.get("verdict") or {}
        lines.extend([
            f"## {checkpoint.get('case_id')}",
            "",
            f"- Overall: **{verdict.get('overall', 'ERROR')}**",
            f"- Structural: `{verdict.get('structural', 'ERROR')}`",
            f"- Source evidence: `{verdict.get('source_evidence', 'UNKNOWN')}`",
            f"- Temporal validity: `{verdict.get('temporal_validity', 'UNKNOWN')}`",
            f"- Semantic completeness: `{verdict.get('semantic_completeness', 'UNKNOWN')}`",
            f"- Numerical correctness: `{verdict.get('numerical_correctness', 'UNKNOWN')}`",
            f"- Eligibility: `{verdict.get('eligibility', 'UNKNOWN')}`",
            f"- Budget reconciliation: `{verdict.get('budget_reconciliation', 'UNKNOWN')}`",
            f"- Financial terms: `{verdict.get('financial_terms', 'UNKNOWN')}`",
            f"- Protected metrics: `{verdict.get('protected_metrics', 'UNKNOWN')}`",
            f"- Creative grounding: `{verdict.get('creative_grounding', 'UNKNOWN')}`",
            f"- Comparison validity: `{verdict.get('comparison_validity', 'UNKNOWN')}`",
            f"- Decision quality: `{verdict.get('decision_quality', 'UNKNOWN')}`",
            f"- Unresolved material obligations: `{verdict.get('unresolved_material_obligations', 0)}`",
            f"- Execution steps: `{', '.join(checkpoint.get('done') or verdict.get('execution_steps') or [])}`",
        ])
        failures = verdict.get("critical_failures") or []
        lines.append(f"- Critical failures: {('; '.join(str(item) for item in failures)) if failures else 'none'}")
        lines.append("- Obligation results:")
        for obligation in verdict.get("obligations") or []:
            refs = ", ".join(str(ref) for ref in obligation.get("verification_refs") or []) or "none"
            lines.append(
                f"  - `{obligation.get('obligation_id')}` `{obligation.get('obligation_type')}`: "
                f"**{obligation.get('status')}**; {obligation.get('reason') or 'verified'}; refs: {refs}"
            )
        lines.append("")
    return "\n".join(lines)


def _usage_markdown(
    run_id: str,
    requests_path: Path,
    checkpoints: list[dict[str, Any]],
    input_price: Decimal | None,
    output_price: Decimal | None,
    settings: Settings,
) -> str:
    calls = _all_calls(checkpoints)
    usage = summarize_calls(calls)
    total_known = usage["prompt_tokens"] + usage["completion_tokens"]
    request_count = len(checkpoints)
    lines = [
        "# Full agent-backed usage report",
        "",
        f"Run ID: `{run_id}`",
        f"Input: `{requests_path}`",
        f"Input SHA-256: `{hashlib.sha256(requests_path.read_bytes()).hexdigest()}`",
        "",
        "## Runtime",
        "",
        f"- Text provider/model: `{settings.llm_provider}` / `{settings.llm_model}`",
        f"- Vision provider/model: `{settings.vision_provider}` / `{settings.vision_model}`",
        f"- Independent evaluator provider/model: `{settings.eval_provider}` / `{settings.eval_model}`",
        f"- Requests: `{request_count}`",
        f"- Logical call records: `{usage['logical_calls']}`",
        f"- Provider attempts: `{usage['attempts']}`",
        f"- Known input tokens: `{usage['prompt_tokens']}`",
        f"- Known output tokens: `{usage['completion_tokens']}`",
        f"- Known total tokens: `{total_known}`",
        f"- Average known tokens per request: `{(total_known / request_count) if request_count else 0:.2f}`",
        f"- Average measured-token cost per request (USD): `{(_known_cost(calls, input_price, output_price) / Decimal(request_count) if request_count and _known_cost(calls, input_price, output_price) is not None else None)}`",
        f"- Cache hits: `{usage['cache_hits']}`",
        f"- Retries: `{usage['retries']}`",
        f"- Errors: `{usage['errors']}`",
        f"- Unknown input-token records: `{usage['unknown_prompt_token_records']}`",
        f"- Unknown output-token records: `{usage['unknown_completion_token_records']}`",
        f"- Duplicate call IDs: `{len(usage['duplicate_call_ids'])}`",
        f"- Duplicate attempt IDs: `{len(usage['duplicate_attempt_ids'])}`",
        f"- Reconciled: `{usage['reconciled']}`",
        "",
        "## Cost assumptions",
        "",
        "The estimate uses the configured provider's measured token usage and the documented standard OpenAI gpt-4o-mini rates supplied to the batch command. Cache-hit records with unknown token usage are retained and excluded from the measured-token estimate rather than guessed.",
        "",
    ]
    lines.extend(f"- {key.replace('_', ' ')}: `{value}`" for key, value in _price_report(usage, input_price, output_price).items())
    lines.extend(["", "## Per-request measured usage and cost", ""])
    by_case: dict[str, list[dict[str, Any]]] = {}
    for call in calls:
        by_case.setdefault(str(call.get("case_id") or "unknown"), []).append(call)
    for case_id in sorted(by_case):
        case_usage = summarize_calls(by_case[case_id])
        case_cost = _known_cost(by_case[case_id], input_price, output_price)
        lines.append(
            f"- `{case_id}` provider roles `text/vision/eval` as applicable; input tokens `{case_usage['prompt_tokens']}`, output tokens `{case_usage['completion_tokens']}`, measured cost USD `{case_cost.quantize(Decimal('0.000001')) if case_cost is not None else 'UNKNOWN'}`"
        )
    lines.extend([
        "",
        "Failed attempts remain represented in the case checkpoints and are counted in the retry/error fields above. No token count or cost was inferred for records where the provider returned no usage metadata.",
        "",
    ])
    return "\n".join(lines)


def run_agent_batch(
    settings: Settings,
    dataset_dir: Path,
    requests_path: Path,
    out_path: Path,
    *,
    run_id: str | None = None,
    resume: bool = False,
    workers: int | None = None,
    input_price_per_million: Decimal | None = Decimal("0.15"),
    output_price_per_million: Decimal | None = Decimal("0.60"),
    promote_release: bool = False,
) -> dict[str, Any]:
    run_id = run_id or f"agent-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{uuid4().hex[:8]}"
    run_dir = settings.trace_path / "scored" / run_id
    case_dir = run_dir / "cases"
    case_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = run_dir / "manifest.json"
    if resume and not manifest_path.exists():
        raise RuntimeError(f"cannot resume missing run manifest: {manifest_path}")
    with CampaignArchive(dataset_dir) as archive:
        requests = archive.load_requests(requests_path)
    request_by_id = {request.case_id: request for request in requests}
    if len(request_by_id) != len(requests):
        raise RuntimeError("request CSV contains duplicate case IDs")
    provenance = _provenance(settings, dataset_dir, requests_path)
    manifest = {
        "run_id": run_id,
        "started_at": _utc_now(),
        "dataset_dir": str(dataset_dir),
        "requests_path": str(requests_path),
        "request_sha256": hashlib.sha256(requests_path.read_bytes()).hexdigest(),
        "model": settings.llm_model,
        "vision_model": settings.vision_model,
        "evaluation_model": settings.eval_model,
        "provenance": provenance,
        "workers": min(max(1, workers or 3), max(1, settings.max_concurrent_requests)),
        "cases": {},
    }
    if manifest_path.exists():
        previous = json.loads(manifest_path.read_text(encoding="utf-8"))
        if previous.get("run_id") != run_id or previous.get("request_sha256") != manifest["request_sha256"]:
            raise RuntimeError("resume manifest does not match run ID or input request file")
        if previous.get("provenance") != provenance:
            raise RuntimeError("resume manifest provenance mismatch: source, prompt, or runtime configuration changed")
        manifest = previous
    completed: dict[str, dict[str, Any]] = {}
    for case_id in request_by_id:
        path = case_dir / f"{case_id}.json"
        if resume and path.exists():
            checkpoint = json.loads(path.read_text(encoding="utf-8"))
            if checkpoint.get("status") == "completed":
                completed[case_id] = checkpoint
                manifest.setdefault("cases", {})[case_id] = {
                    "status": checkpoint.get("status"),
                    "overall": (checkpoint.get("verdict") or {}).get("overall"),
                    "checkpoint": str(path),
                }
    pending = [request for request in requests if request.case_id not in completed]
    worker_count = manifest["workers"]
    _atomic_json(manifest_path, manifest)
    cost_limit_exceeded = False
    for offset in range(0, len(pending), worker_count):
        batch = pending[offset : offset + worker_count]
        with ThreadPoolExecutor(max_workers=worker_count) as pool:
            futures = {
                pool.submit(_execute_case, dataset_dir, request, settings, run_id): request.case_id
                for request in batch
            }
            for future in as_completed(futures):
                case_id = futures[future]
                checkpoint = future.result()
                completed[case_id] = checkpoint
                checkpoint_path = case_dir / f"{case_id}.json"
                _atomic_json(checkpoint_path, checkpoint)
                manifest.setdefault("cases", {})[case_id] = {
                    "status": checkpoint.get("status"),
                    "overall": (checkpoint.get("verdict") or {}).get("overall"),
                    "checkpoint": str(checkpoint_path),
                }
                _atomic_json(manifest_path, manifest)
                print(case_id, checkpoint.get("status"), (checkpoint.get("verdict") or {}).get("overall"), flush=True)
        measured_cost = _known_cost(
            _all_calls(list(completed.values())),
            input_price_per_million,
            output_price_per_million,
        )
        if settings.max_run_cost_usd is not None and measured_cost is not None and measured_cost > settings.max_run_cost_usd:
            cost_limit_exceeded = True
            manifest["cost_limit_exceeded"] = {
                "limit_usd": str(settings.max_run_cost_usd),
                "measured_known_cost_usd": str(measured_cost),
            }
            _atomic_json(manifest_path, manifest)
            break
    checkpoints = [completed[request.case_id] for request in requests if request.case_id in completed]
    errors = [row for row in checkpoints if row.get("status") == "error"]
    rows = [row.get("plan") for row in checkpoints if row.get("status") == "completed" and row.get("plan")]
    complete = (
        not cost_limit_exceeded
        and len(checkpoints) == len(requests)
        and not errors
        and len(rows) == len(requests)
    )
    result = {
        "run_id": run_id,
        "requests": len(requests),
        "completed": len([row for row in checkpoints if row.get("status") == "completed"]),
        "errors": len(errors),
        "cost_limit_exceeded": cost_limit_exceeded,
        "candidate_written": False,
        "release_promoted": False,
        "run_dir": str(run_dir),
    }
    if complete:
        run_output_path = run_dir / "output.csv"
        run_evaluation_path = run_dir / "evaluation.md"
        run_usage_path = run_dir / "usage_report.md"
        _write_output(run_output_path, rows)
        run_evaluation_path.write_text(_evaluation_markdown(run_id, checkpoints), encoding="utf-8", newline="\n")
        run_usage_path.write_text(
            _usage_markdown(run_id, requests_path, checkpoints, input_price_per_million, output_price_per_million, settings),
            encoding="utf-8",
            newline="\n",
        )
        result["candidate_written"] = True
        result["run_output_path"] = str(run_output_path)
        result["run_evaluation_path"] = str(run_evaluation_path)
        result["run_usage_path"] = str(run_usage_path)
        if promote_release:
            _write_output(out_path, rows)
            evaluation_path = settings.eval_report_path / "evaluation.md"
            usage_path = settings.eval_report_path / "usage_report.md"
            evaluation_path.write_text(_evaluation_markdown(run_id, checkpoints), encoding="utf-8", newline="\n")
            usage_path.write_text(
                _usage_markdown(run_id, requests_path, checkpoints, input_price_per_million, output_price_per_million, settings),
                encoding="utf-8",
                newline="\n",
            )
            result["release_promoted"] = True
            result["output_path"] = str(out_path)
            result["evaluation_path"] = str(evaluation_path)
            result["usage_path"] = str(usage_path)
    manifest["finished_at"] = _utc_now()
    manifest["result"] = result
    _atomic_json(manifest_path, manifest)
    print(json.dumps(result))
    return result
