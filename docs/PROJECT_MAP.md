# Project map and operating guide

This guide organizes the existing project by purpose while preserving the paths used by the agent, challenge inputs, and recorded runs. The original participant-facing documents and data remain in place. The private GitHub publication is a separate checkout at `github-publication/`; it points to Aryan Jaiswal's repository, while the parent checkout still points to the official challenge repository.

## Start here

| What you want | Where to look |
| --- | --- |
| Challenge requirements and output contract | [`problem_statement.md`](../problem_statement.md), [`dataset/output_json.md`](../dataset/output_json.md) |
| Architecture and project summary | [`README.md`](../README.md) in the publication checkout; `github-publication/README.md` from the parent checkout |
| Agent entry point and settings | [`code/main.py`](../code/main.py), [`code/config.py`](../code/config.py), [`.env.example`](../.env.example) |
| Selected scored run and recorded provenance | [`code/traces/scored/agent-release-20261213-v5c/manifest.json`](../code/traces/scored/agent-release-20261213-v5c/manifest.json) |
| Evaluator results and measured usage | [`evaluation.md`](../code/traces/scored/agent-release-20261213-v5c/evaluation.md), [`usage_report.md`](../code/traces/scored/agent-release-20261213-v5c/usage_report.md) |
| Challenge submission instructions | [`SUBMISSION.md`](../SUBMISSION.md), [`agent_trace_instructions.md`](../agent_trace_instructions.md) |
| Independent verification | [`independent_verification/`](../independent_verification/), [`independent_audit/`](../independent_audit/) |

The original `code/README.md` is a historical development document. Its v4 "current" status and some commands predate the selected v5c run; use the v5c manifest and evaluation report for the recorded v5c outcome. The local v5c run reported 500 completed requests, zero runtime errors, 442 PASS, 56 PARTIAL, and 2 FAIL under its internal evaluator. These are not official scores, and unresolved obligations remain.

## Repository layout

| Path | Purpose and handling |
| --- | --- |
| `code/` | Runnable implementation, prompts, tests, evaluation reports, and retained traces. Python modules are grouped by responsibility below. |
| `dataset/` | Participant-provided requests, campaign briefs, SQLite evidence, media, and schema guidance. Treat the original inputs as read-only. |
| `.agents/skills/` | Project-specific development controls and their `SKILL.md` instructions. |
| `independent_verification/` | Independent synthetic optimizer, evidence, counterfactual, output and archive checks. |
| `independent_audit/` | Audit reports, calibration material, synthetic fixtures, and the risk register. Reports describe their own audit point in time; later changes may supersede findings. |
| `code/evaluation/development/` | Historical diagnostic reports, baselines, evaluator comparisons, and GEPA trials. These are evidence and experiments, not the production entry point. |
| `code/traces/` | Agent traces, with `development/`, `archive/`, and `scored/` subdivisions. Scored runs have their own manifest and checkpoints. |
| `release_snapshots/` | Preserved v1 snapshot. Keep snapshots and interrupted checkpoints intact. |
| `development_history/` | Preserved development-session materials; inspect for private content before sharing. |
| `submission-stage-*` | Historical staging copies used to assemble the v1 submission archives. They are not the live source. |
| `output*.csv`, `code*.zip`, `chat_transcript*.zip` | Generated output and preserved candidate archives. These are distinct files, not interchangeable versions. |
| `log.txt` | Append-only development log. It and session traces may contain private context; the GitHub repository is private. |
| `github-publication/` | Separate Git checkout for the user's repository. Do not confuse its `origin` with the parent checkout's official challenge remote. |
| `sync_project_to_github.py` | Local file-copy and credential-screening helper used for the publication sync. It does not change the scoring implementation. |

## Source code map

The flow is: retrieve brief and dated records → interpret the request into a typed contract → compile applicable constraints → gather media and comparison evidence → plan and calculate → verify → repair or produce the decision. `code/main.py` provides a deterministic path and a separate `--agent-batch` path; do not mistake one for the other.

| Group | Modules and responsibilities |
| --- | --- |
| Agent control | `agent/graph.py` coordinates the LangGraph flow; `route.py` selects work; `obligations.py` tracks obligations. |
| Request and evidence | `agent/interpret.py` extracts contracts; `constraint_compiler.py` selects constraint handling; `briefs.py` retrieves campaign briefs and account conditions. |
| Media and experiments | `agent/media.py` inspects media; `experiments.py` handles comparison and segment evidence. |
| Data access | `data_access/archive.py` reads requests and campaign evidence from the dataset. |
| Calculations | `computation/metrics.py`, `status.py`, and `counterfactual.py` handle metrics, measurement maturity, and counterfactual calculations. |
| Planning | `planning/baseline.py` builds candidate plans; `eligibility.py` checks applicability; `exclusive.py` handles exclusive and joint booking decisions. `optimization/continuous.py` and `discrete.py` contain allocation methods. |
| Contracts | `schemas/models.py` defines request and plan models; `schemas/contract.py` defines typed constraints and obligations. |
| Model access | `providers/llm.py`, `vision.py`, and `registry.py` configure provider calls. Defaults are `gpt-4o-mini`; credentials are supplied locally. |
| Evaluation | `evaluation/structural.py` checks structural validity; `completion.py`, `obligation_verifier.py`, and `full_verdict.py` review completion; `comparison_taxonomy.py`, `semantic.py`, and `synthesis.py` handle comparison semantics and explanations. |
| Evaluation execution | `run_agent_batch.py` manages batch checkpoints, reports, and provenance; `run_sample.py`, `sample_score.py`, `compare_benchmarks.py`, and `calibration.py` support development checks. `usage.py`, `reward.py`, and `complex_diagnostics.py` support accounting and diagnostics. |
| Prompts | `prompts/controller.md` and `prompts/evaluator.md` are versioned prompt inputs. |
| Scripts | `scripts/` contains verification, calibration, diagnostics, packaging, and preflight entry points. Some require a dataset, preserved run, or provider access; read each script before running it. |
| Tests | `tests/` contains regression tests by component. `independent_verification/` provides separate synthetic and adversarial checks. |

## Run and verify

From the project root, install the declared dependencies into your own environment and provide credentials locally as needed:

```powershell
python -m pip install -r code/requirements.txt
python -m pytest -q code/tests
python -m unittest discover -s independent_verification -t . -v
```

For an individual model-backed request, when authorized and configured:

```powershell
python code/main.py --case case_01
```

For a new complete-agent batch, use a new run ID and output name:

```powershell
python code/main.py --agent-batch dataset/marketing_requests.csv --out output-new-candidate.csv --run-id my-new-run --workers 2
```

Model calls can incur charges. Do not reuse a run ID with changed source, prompts, inputs, or configuration. Checkpoint resume validates provenance; it is not permission to mix runs. The command above does not automatically promote the candidate.

## Run history and evidence boundaries

- `agent-release-20261213` is the original full run; the v1 snapshot is preserved separately.
- v2 contains interrupted or incompatible work. v3 and v4 are earlier completed candidates.
- v5 was incomplete; v5b and v5c are completed candidates. v5c is the selected locally promoted run, with unresolved obligations documented in its evaluator report.
- v5d was stopped after 17 checkpoints and is not a completed scored candidate.
- The sample and targeted runs are diagnostics, not replacements for the 500-request run.

Do not edit scored CSV rows, substitute traces from different runs, or claim a local evaluator PASS is an official score. Source files and prompts are fingerprinted in run manifests; reorganizing or formatting them can invalidate resume compatibility even if behavior appears unchanged.

On 14 December 2026, a read-only provenance check found that the current parent checkout's aggregate source fingerprint differed from the v5c manifest; its prompt and runtime-configuration fingerprints matched. The reason for the source difference has not been isolated. Treat v5c as historical evidence and do not assume the current checkout can resume that run.

## Git and privacy

The GitHub publication includes challenge inputs and development artifacts in a **private** repository. Review challenge terms and private information before changing visibility. `.env`, keys, caches, and Git internals should stay out of version control. Inspect the active checkout and remote before committing or pushing:

```powershell
git status --short --branch
git remote -v
```

The parent checkout can legitimately show uncommitted implementation work because it is a separate repository from the clean, pushed GitHub publication. Do not push the parent branch to HackerRank's upstream repository.
