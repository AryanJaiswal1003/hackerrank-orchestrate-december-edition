# Runtime trace audit

## Artifact integrity and provenance

- The attached CSV has the required eight-column header, 500 data rows, 500 unique case IDs matching `marketing_requests.csv`, and valid JSON in every `_json` field. It uses LF line endings.
- The attached CSV equals the copy stored at `traces/scored/agent-release-20261213/output.csv` byte for byte.
- All 500 per-case checkpoints exist. Every checkpoint plan field exactly matches the corresponding output CSV cell; there are zero mismatches.
- The run manifest, per-case checkpoint `run_id`, evaluation report and usage report identify `agent-release-20261213`. All embedded request records match the workspace request rows after normalizing blank fields to null. The manifest input hash matches the workspace CSV serialized with Windows CRLF.
- Recounting the calls yielded 2,230 logical records, 1,907 provider attempts, 3,082,513 prompt tokens, 557,932 completion tokens, and 323 cache records. The 2,230 `call_id` values and 1,907 `attempt_id` values are unique. All listed attempts are successful; the report records zero retries and errors.
- `evaluation/evaluation.md` contains 500 unique case headings. The usage report and evaluation report use the same run ID. This is consistent with a single production run and not with the separately preserved deterministic baseline.

These artifacts establish internal correspondence. They do **not** independently prove that each call reached the named provider: the trace does not retain provider response IDs, request/response hashes, raw structured responses, or an external usage receipt.

## Execution evidence by stage

| Stage | Evidence in the supplied traces | Audit result and limitation |
| --- | --- | --- |
| Language-model interpretation | 797 `interpret` calls, role `llm`, model listed as `gpt-4o-mini`; contract is included in each checkpoint. | Consistent with model interpretation and one re-interpretation for many requests. Provider response bodies and IDs are absent, so external authenticity cannot be proved. |
| Dynamic tool selection | `done` arrays and call purposes vary with obligations. `agent/route.py:18–32` selects nodes from obligation types. | Routing is real but deterministic; the LLM chooses obligations, not each tool invocation. The selected-node decision itself is not separately logged. |
| Source retrieval | `done` includes `retrieve`; output contains delivery, report and ad-limit IDs. | No query log or retrieved-row snapshot is stored. The `retrieve` node is a deterministic `build_placements` call and does not load campaign briefs. |
| Media inspection | 69 vision provider calls plus 323 cache hits; observations carry media path, SHA-256, description and sometimes timestamp. | The traces show media descriptions and model-call metadata. Vision call IDs are not linked to observation hashes; cache records have no cache key, artifact hash or original call ID. The exact media payload cannot be proved from the archive alone. |
| Constraint compilation | `compiled_mode`, contract constraints and `constraint_validation` calls are recorded. | The chosen mode is reproducible from code for supported markers. Constraint scope and unsupported constraint types are not logged as compiled solver constraints. |
| Optimization | Final allocations, metrics, calculations and structural failures are checkpointed. | The exact decision is trace-linked to output, but neither candidate solver state nor an optimality certificate is retained. The verifier checks feasibility, not optimality. |
| Independent evaluation | `verification`, `completion_audit`, obligation results and final verdict are serialized. | The evaluation is deterministic code, not an independent model judge. Its false positives are reproduced in `evaluator_false_positive_report.md`. |
| Targeted repair | `repair_attempts` and repeated `evaluate` steps appear. | Repair is a deterministic template function (`evaluation/synthesis.py`); it does not make a provider call. The trace does not preserve before/after patch payloads or per-obligation status transitions, so “successful repair” counts cannot be independently reconstructed. It cannot change allocations or metrics. |
| Final serialization | All 500 output rows match checkpoint plan cells. | Confirmed for this run. The manifest and reports lack the final output hash, but row-by-row comparison provides a direct check. |
| Token/cost accounting | Per-call tokens, roles, attempts, cache flags, usage totals and estimated cost are recorded. | Totals reconcile to retained call records. Cache usage is correctly marked unknown and excluded from token cost. There is no per-model token breakdown beyond all calls being assigned one configured model, and no external provider receipt. |

## Genuine execution versus deterministic baseline

The trace is materially stronger than a deterministic-baseline-only artifact: it contains hundreds of structured interpretation/completeness calls, actual vision-role records, constraint validation, per-case contracts, and model-generated checkpoint data. The output exactly corresponds to those case plans. It does not, however, prove provider-side execution cryptographically. For a stronger audit trail, preserve model/provider and version per call, provider response IDs, request/response hashes, cache key and source call ID, retrieved source IDs with row hashes, solver inputs/outputs, repair patches, and a final output SHA-256 in the manifest.

Call volume is uneven: 797 interpretation calls and 797 completeness calls for 500 requests, 232 constraint-validation calls, 12 signed-term calls, 69 vision calls and 323 vision cache hits. Every reported repair is local deterministic synthesis; there are no repair-purpose model calls. Repeated interpretation/completeness is expected from the one bounded gap retry, while repeated repair/evaluation with no change should be measured as an ineffective loop.

## Unresolved trace categories and recurring causes

There are 135 raw unresolved obligation statuses; 119 are required and appear in `completion_audit.missing_content`. The remaining 16 are unresolved statuses with `required=false` and are excluded from overall verdict calculation.

| Category | Raw unresolved | Representative trace and observed cause |
| --- | ---: | --- |
| Comparison analysis | 77 | `case_100`: a proposed comparison question is validated as a completed experiment and fails for no recorded ID. Among required comparison gaps, 33 lack rationale implication, 29 lack recorded ID, and 2 lack two segment calculations. |
| Uncertainty explanation | 43 | `case_122`: the output proposes a test, but a generic source condition does not match the deterministic uncertainty groups. 40 required gaps share this same verifier reason. |
| Creative inspection | 5 | `case_109` and four others have no observations; repair cannot create actual visual evidence. |
| Unresolved requirement | 4 | `case_225` asks for a decision before a booking deadline; the final rationale gives allocation totals but no deadline decision. Other gaps cover a timestamp or a minimum confirmed-outcome threshold. |
| Proposed experiment | 3 | `case_50` lacks cost/remaining-budget/deadline fields; `case_433` has no `fits_deadline`; `case_459` is routed into video-segment comparison validation. |
| Financial verification | 2 | `case_127` and `case_612` have financial-term obligations but no signed-term call because they compiled as continuous. |
| Counterfactual | 1 | `case_54` has a counterfactual obligation but no matching calculation; this is correctly unresolved by the current verifier. |

## Reproducibility

The release dependencies were installed into `/tmp/production-audit-venv`, outside the release. Running tests directly from the archive root produced 51 passed and 13 failed because `config.REPO_ROOT` assumes source is nested under a `code/` folder and therefore looked for `/tmp/dataset` and `/tmp/.env.example`. A temporary expected project layout (`code/` plus read-only link to the supplied dataset) produced 63 passed and one failure: `test_repository_has_all_strict_skills` expects local skill directories not shipped in the solution archive. The sample deterministic command `python code/main.py --requests dataset/sample_marketing_requests.csv` ran offline and reported 37 requests, zero structural failures. No live inference or second 500-request workload was run.

This demonstrates that deterministic sample reproduction works when installed in the expected repository layout. Reproducing agent-backed decisions still requires configured inference access. The provided ZIP itself has nonstandard backslash paths (619 of 624 member names); a POSIX extraction must normalize them or will not reconstruct the module tree. See the release register.

