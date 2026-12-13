# Release risk register

## Go/no-go risks

| Priority | Risk | Evidence | Release action |
| --- | --- | --- | --- |
| **P0** | PASS does not mean the decision is supported or optimal. The verifier accepts fabricated comparisons, irrelevant evidence, unsupported creative claims and unjustified abstention. | Executed false-positive cases; PASS `case_103`, `case_36`, `case_197`, `case_468`. Details in `evaluator_false_positive_report.md`. | Hold release claims of 387 correct PASS decisions. Replace shape/keyword checks with source-bound independent verification and add adversarial calibration gates. |
| **P0** | The solver cannot jointly handle continuous spend, bookings, overlapping bundles and portfolio constraints. It selects at most one discrete block and ignores portfolio constraints. | `agent/graph.py:217–280`; `planning/exclusive.py:30–78`; `optimization/discrete.py:31–47`; independent fixtures `SYN-MIX-001`, `SYN-BUNDLE-002`, `SYN-PORT-003`. | Implement one unified feasible model and validate it against exhaustive synthetic oracles before another scored run. |
| **P0** | Creative-dependent eligibility can be violated while the evaluator passes. | PASS `case_103`: `ad_54` was allocated despite current catalog CTA `Learn More` versus required `Request a demo`. | Bind exact ad, scope, asset, signed approval and CTA requirements into hard allocation constraints and independent checks. |
| **P0** | Signed financial terms can be omitted in continuous mode, and signed net contributions can have incentives deducted twice. | PASS `case_36`; `planning/exclusive.py:57–65`; 2 unresolved financial cases lack `signed_terms` call. | Route term retrieval from obligations, encode gross/net semantics, and test both modes. |
| **P1** | Discrete CPA objective is incorrectly solved as maximum outcome count. | `optimization/discrete.py:42–46`; synthetic $100/10 versus $50/6 yields wrong selection. | Fix objective-specific optimization and add exhaustive grid regression. |
| **P1** | Future `settles_on` dates are ignored when a count is numeric. | `computation/status.py:25–32`; no matching numeric/future rows in this release dataset, so no observed case impact. | Add cutoff to status API; test numeric values that have not settled. |
| **P1** | Counterfactuals assume a fixed denominator and broad “additional” wording can trigger an unrelated one-event calculation. | `computation/counterfactual.py:13–50,75–120`; PASS `case_468`; `SYN-DENOM-014`. | Type the scenario and denominator behavior; bind the evaluation to exact inputs and independently recompute. |
| **P1** | Exclusive solver leaves contradictory baseline rationale; verifier accepts it by keyword. | PASS `case_197`: $142 allocation + $13 remaining, rationale says $155 + $0. | Build rationale from final plan and cross-check every numeric statement. |
| **P1** | Campaign briefs are never loaded in the production graph, so brief-only constraints can disappear. | `agent/graph.py:80–83`; no caller of `CampaignArchive.brief_text`. | Add brief retrieval/citation and required-condition audit. |
| **P1** | Repairs cannot reoptimize allocations when newly found evidence invalidates eligibility. | `evaluation/completion.py:44–58,222–236`; `agent/graph.py:162–171`. | Recompile and globally reoptimize when a decision-critical fact changes; then re-run full validation. |
| **P2** | Trace integrity is internally consistent but not independently provider-verifiable; media cache hits lack artifact provenance and repair patches are not serialized. | 2,230 unique logical IDs, 1,907 unique attempt IDs, 323 cache records with no hash/source-call linkage. | Add provider response IDs, hashes, row hashes, solver certificates, repair diffs and output hash to trace manifest. |
| **P2** | Code archive is not portable across standard POSIX ZIP extraction and contains generated CSVs contrary to local packaging instructions. | 619/624 ZIP member names contain backslashes; it includes `evaluation\development\baselines\output.deterministic.baseline.csv` and `traces\scored\agent-release-20261213\output.csv`. | Rebuild from a clean staging directory with forward-slash member paths and exclude generated submissions from `code.zip`. |
| **P2** | Usage report omits estimated cost per request and does not explicitly name the provider. | `evaluation/usage_report.md` lists model names/tokens and total estimated cost but no per-request estimated cost or explicit provider field; official requirement is in local `SUBMISSION.md:100–106`. | Add provider, per-model usage, cost/request, price assumptions and output/run hash. |

## Submission compliance checklist

### Confirmed in supplied artifacts

- **CSV contract:** Eight-column header matches `problem_statement.md`; 500 valid rows, unique IDs match the official request set, JSON cells parse, LF line endings. The attached output matches the archived production output and every checkpoint plan.
- **Required evaluation report:** `evaluation/evaluation.md` has 500 unique case headings and the same run ID as the manifest and usage report.
- **Scored runtime traces:** 500 checkpoint files are present under the single scored run. The release also retains 37 development traces.
- **Usage accounting:** The report records token totals, average tokens/request, estimated total cost, costs assumptions and unknown cache-token counts. Independent aggregation matches 2,230 call records and 1,907 provider attempts.
- **Dataset and credential exclusion:** No `dataset/` member or `.env` credential file appears in `code.zip`; `.env.example` is present. Do not infer external credential state from this archive.
- **Reproduction materials:** `requirements.txt`, README, entry point, prompts and source modules are present. Offline deterministic sample reproduction passed in the expected `code/` project layout; no live inference reproduction was attempted.

### Gaps or packaging risks against the official local instructions

- **Generated outputs in `code.zip`:** The archive contains the 500-row baseline CSV and a second copy of the scored output CSV. `SUBMISSION.md:15` says to exclude generated submissions from `code.zip`; retain the requested scored traces and reports, and provide the final `output.csv` in its separate upload slot.
- **ZIP path format:** 619 of 624 entries use backslashes. ZIP member paths should be rebuilt with `/` separators; current Linux extraction required manual normalization.
- **Usage report:** Official instructions require provider/model names and estimated total and per-request costs. The report has model names and total cost but no explicit provider field or cost/request field. Derivable cost/request is $0.001594272 from the reported totals, but the report does not state it.
- **Transcript package:** The workspace currently contains `log.txt`, `agent-trace.zip` and a CRC-valid `chat_transcript.zip` whose root members are `log.txt` and `agent-trace.zip`. These were left untouched. They are not among the two attached release files, so this production attachment alone cannot prove that the transcript upload package is the intended final version. `traces/development/*.json` are campaign-agent traces, not a substitute for coding-agent transcripts.
- **Final submission:** No upload or submission was performed. Keep output, code and transcript archives as separate upload artifacts; follow the live challenge page for slots/deadlines.

## Recommended release gate

Before another production release, require all of the following:

1. Synthetic evaluator false-positive suite has zero false positives for missing/fabricated/irrelevant source IDs, arm mismatches, unsupported creative claims, wrong financial arithmetic, false zeroes, unjustified abstention and incorrect objective choice.
2. Exact small-instance exhaustive comparisons pass for continuous, discrete and mixed constraints including market/portfolio caps and overlapping bundles.
3. PASS cases are independently sampled after any evaluator or solver change; do not use case-ID-specific rules or scored answers as expected outputs.
4. Checkpoint-to-CSV hashes, request hashes, usage report totals and every final artifact’s run ID reconcile.
5. A clean staged `code.zip` has portable paths, excludes data, credentials and generated submission CSVs, includes the reports/traces required by the official contract, and passes extraction plus documented reproduction checks.
6. `chat_transcript.zip` opens and contains the append-only `log.txt` and complete relevant coding-agent exports under `agent-trace/`, with redactions recorded.

