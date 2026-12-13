# Independent release audit

## Evidence boundary

The reported benchmark figures are claims from the primary agent; they are not independently verified here. This checkout remains at `44cc3a7d4938176de59dc28420d9ce95839f380a`. Its agent, evaluator, and evaluation report starter files are empty. I cannot attest to implementation behavior, the 500 planner outputs, the 64 tests, or the claimed repair results from this workspace.

In particular, `37/37` agreement is not sufficient release evidence by itself. The repository supplies 37 worked requests and plans, so the benchmark split and whether the checks were independent must be disclosed. “Structurally valid deterministic outputs” establish neither full-agent execution nor evaluator correctness.

## Execution integrity: prove the production path

Deterministic planning can be a sound design choice. It is not proof that model interpretation, dynamic orchestration, retrieval, media inspection, repair, and evaluation actually ran. Require one traceable run manifest and stage evidence for the exact output being released.

| Stage | Minimum evidence to retain | Independent check |
| --- | --- | --- |
| Language-model interpretation | Provider and exact model/deployment ID; request/response IDs; prompt/schema versions or hashes; case-to-call mapping; raw structured response; input/output usage; retries and failures. | Reconcile each interpreted obligation to source text and response. If calls are batched, prove all included case IDs and map each result back to one case. |
| Dynamic orchestration/tool selection | Agent/step IDs, selected tool, selection reason or route, arguments, result IDs, timestamps, retries, and handoffs. | Replay representative synthetic cases requiring different tools; verify route choices follow evidence needs rather than a fixed post-hoc log. |
| Source retrieval | Case/scope/delivery/arm IDs; query or query-template hash and bound parameters; cutoff; returned source IDs; row counts; retrieval snapshot/version. | Re-run read-only retrieval for sampled cases and confirm keys, eligibility, and report times. No uncited evidence should enter the plan. |
| Actual media inspection | Asset ID/path and digest; model/viewer call ID; inspected image or video frame and original timestamp; observation; related approval record. | Open the exact asset/frame independently. Check that recommendations refer to what viewers actually see and follow the production rule. CTA engagement is not a qualifying outcome. |
| Constraint compilation | Obligation IDs, source spans, normalized facts/operators/dates, applicable/N/A/unknown states and reason, hard/soft designation, compiled constraint IDs. | Every material request clause must map to a constraint, evidence requirement, or justified non-applicability. Verify compiled values against source and request fields. |
| Optimization | Solver and version, objective, variable/option definitions, constraints, status, objective value, tolerances/gap, selected variables and spend. Preserve the exact problem snapshot or a reproducible hash. | Recompute feasibility independently. Brute-force small synthetic discrete instances and check objective/feasible alternatives. Confirm bundle binaries and shared caps were represented. |
| Independent evaluation | Evaluator version and run ID; one result per case; checks, evidence sources, reason, and facet-level failures. | Run deterministic arithmetic/eligibility checks independently of the agent. Confirm evaluator did not consume target answers or share a self-approval prompt with the planner. |
| Targeted repair | Initial plan ID; unresolved obligation IDs; repair request/response; changed fields and allocations; repaired plan ID. | Compare before/after, then rerun the **entire** validator and optimizer/feasibility checks. Do not treat repair-call success as proof of a valid final plan. |
| Final serialization | Writer version; final run ID; output path; row/header/encoding checks; output SHA-256; proof no subsequent edit or row patch occurred. | Reparse CSV and JSON, check exact case coverage, and hash the archived/output copy against the manifest. |
| Token and cost accounting | Per-provider/model calls and request IDs; input/output tokens; multimodal, evaluator, and repair calls; retries; cache hits; price source/version and cost estimate. | Sum raw provider usage for the same run. Reconcile per-model and total counts, costs, and per-request averages; account for failures and retries. |

### Run-to-artifact binding procedure

1. Assign a unique `run_id` before inference. Record source commit plus working-tree digest, code/prompt/contract/evaluator versions, runtime configuration, model IDs, solver settings, and hashes of the exact input files used. Keep the dataset itself out of the package.
2. Propagate `run_id` through all agent, tool, repair, evaluator, and writer records. Map each of the 500 request IDs to its trace or batch record. Log only the fields needed for audit; keep credentials out.
3. Write output once from the final plan set. Hash the resulting bytes. Record that output hash and the same `run_id` in the evaluation and usage reports or a release manifest.
4. Check the evaluation report has exactly one verdict per scored request and was computed from that output hash. Check the usage report covers all model calls made by that run, including evaluator/repair calls when they used models.
5. Independently recompute CSV row/ID/JSON checks and verify hashes across the release directory and ZIPs. Do not hand-edit output after hashing; any correction requires a new run ID, regenerated output, and regenerated reports.
6. Demonstrate the agent path using synthetic canaries and traces: paraphrase an obligation, vary a cutoff, and require an evidence-dependent tool route. Compare with the deterministic planner in a separate mode. A baseline may generate identical answers, but it cannot substitute for evidence that the claimed agent stages executed.

## Mandatory release checklist

| Item | Requirement from local challenge documents |
| --- | --- |
| `output.csv` header | Exactly `case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale` in that order. |
| Scored coverage | Exactly 500 parsed data records, one per scored request, with no missing, duplicate, or extra `case_id`. |
| CSV/JSON validity | UTF-8, LF line endings, compact single-line JSON in populated `_json` cells; each `_json` value is an array of objects. Preserve `null` for pending/undefined and numeric `0` for measured zero. Reconcile allocations plus unallocated budget to the request. |
| Output provenance | Generate through the solution API. Do not hand-edit, patch, fill, or post-process rows to force a match. Fix code/writer and regenerate instead. |
| Evaluator report | `evaluation/evaluation.md` inside `code.zip`: one verdict per scored case, with reason and relevant steps; review evidence retrieval, calculations/reasoning, and final decision. |
| Usage report | `evaluation/usage_report.md` inside `code.zip`, from the exact full-dataset run that produced the submitted CSV: providers/models, calls, input/output and total tokens, averages per request, estimated total/per-request cost, per-model and overall totals. |
| `code.zip` contents | Runnable agent, evaluator, tools, prompts/config templates, dependency declaration, solution README, scored agent traces, and both reports. Preserve paths needed by the documented run command. Put files directly in the ZIP; no nested archive. |
| Reproduction README | Setup and one command to regenerate output; explain comparison use, evaluator review, costs and nondeterminism. |
| Dataset/dependency exclusion | Exclude the supplied dataset, generated submissions, `.git`, installed dependencies/environments, caches, build/editor artifacts, unrelated files, and nested archives from `code.zip`. Keep dependency manifests so setup remains possible. |
| Credential exclusion | No API keys, `.env` credentials, private keys, or other secrets in code, reports, traces, or ZIPs. Inspect trace arguments and outputs too. |
| Development transcript | `chat_transcript.zip` has exactly `log.txt` and `agent-trace.zip` at its root. `log.txt` is append-only, beside `AGENTS.md`, with session start and one correctly structured entry per user turn. Mark summaries, omissions, and redactions. |
| Coding-agent traces | Export relevant sessions for each coding tool under `agent-trace/<tool>/`, preserve structured files where possible, inspect/redact them, and document unavailable or incomplete exports. |
| Scored traces | Include the scored agent traces in `code.zip`; the development-session traces belong in `chat_transcript.zip`. |
| Archive checks | Freshly stage and archive files; list and integrity-test archives; extract `code.zip` to a clean directory and verify documented setup/run paths. |
| Root artifacts and version control | Prepare `code.zip`, `output.csv`, and `chat_transcript.zip` at repository root and keep these generated submission files out of version control. |

## Optional or run-dependent recommendations

- Manual browser upload and MCP-assisted upload are both supported; Orchestrate MCP is optional. Before upload, inspect the live challenge’s slots, formats, deadlines, and warnings. The local docs do not establish current live deadline details.
- The spec encourages improvements such as better retrieval, multimodal inspection, deterministic verification, batching, caching, and token efficiency; these are recommendations, not additional upload artifacts.
- The manifest, stage-level evidence, facet-level evaluator rubric, and independent synthetic canaries above are audit recommendations. They help establish provenance but do not replace any mandatory artifact.
- Submission destinations in the local docs are `code.zip`, `output.csv`, and `chat_transcript.zip`. Do not put the dataset or generated output inside `code.zip`.
