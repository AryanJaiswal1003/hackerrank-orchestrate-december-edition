# V3 amendment release audit

This is a development audit for the non-promoted `agent-release-20261213-v3`
candidate. It is not a submission receipt and does not authorize upload.

## Provenance and preservation

- Runtime model: `gpt-4o-mini` for text, vision, and independent evaluation.
- Fresh run: `agent-release-20261213-v3`.
- Source, prompt, and configuration fingerprints are recorded in
  `code/traces/scored/agent-release-20261213-v3/manifest.json`.
- The incompatible pre-fix run `agent-release-20261213-v2` is preserved and
  marked in `code/traces/scored/agent-release-20261213-v2/INCOMPATIBLE_PRE_FIX.md`.
- The v1 candidate remains immutable under
  `release_snapshots/agent-release-20261213-v1/`.
- No scored output was edited by hand and no model or dataset was changed.

## Required gates

| Gate | Result | Evidence |
| --- | --- | --- |
| Existing and new regression tests | 77 passed, 17 warnings | `pytest -q code/tests` |
| Independent evaluator calibration | 21/21 expectations passed | `independent_audit_calibration_v3.json` |
| Synthetic complex-constraint diagnostics | 17/17 passed | `corrected_benchmark_diagnostics_v3.json` |
| Complete-agent representative diagnostics | structural checks passed for `case_36`, `case_50`, and `case_127` | retained case traces and `code/main.py` run output |
| Fresh complete scored batch | 500/500 completed, 0 runtime errors | v3 `manifest.json` |

## Evaluator-v3 comparison

The preserved v1 candidate was re-evaluated with the same evaluator before
comparing it with v3. This is not the original v1 evaluator-v2 result.

| Candidate | PASS | PARTIAL | FAIL | unresolved material obligations |
| --- | ---: | ---: | ---: | ---: |
| v1 under evaluator-v3 | 300 | 197 | 3 | 281 |
| v3 | 444 | 54 | 2 | 60 |

The v3 failures are `case_127` and `case_612`. Both requests ask to reconcile
account terms but do not provide signed contribution, unit-value, or other
numeric financial terms. The evaluator therefore records the financial-term
obligation as unresolved rather than inventing a value or treating a populated
field as proof. Their other comparison and structural checks are retained in
the case reports. The original v1 failures and the v1 evaluator-v2 report are
unchanged in the immutable snapshot.

## Runtime usage

The v3 usage report records 2,458 logical call records, 1,839 provider
attempts, 2,162,719 known input tokens, 552,807 known output tokens, 2,715,526
known total tokens, 619 cache hits, 0 retries, and 0 errors. The measured-token
estimate is USD 0.656092 total, or USD 0.0013121841 per request. Cache-hit
records without usage metadata are explicitly excluded from the estimate
rather than guessed.

## Candidate packaging

The candidate package is built by `code/scripts/package_submission.py` from a
clean temporary staging tree. The read-only preflight passed all 14 checks for
the candidate artifacts. The candidate archive contains 772 members, zero
backslash paths, zero generated CSV members, all 16 repository `SKILL.md`
files, `AGENTS.md`, the v3 reports, and explicit provider/model, per-request
cost, and per-case usage fields. The candidate output CSV has 500 unique case
IDs and the published header. The preserved root v1 `output.csv` was not
overwritten.

After adding the archive-root fallback to `scripts/verify_skills.py`, the
extracted candidate archive also reports skill filesystem `PASS`; Grok remains
`UNVERIFIED` because its CLI is unavailable and Codex selector evidence is not
exposed by that verifier. The final candidate archive has 772 members after
including the release audit and verifier correction.

## External audit limitations

The following requested independent reports were absent from the checkout and
were not fabricated:

- `independent_audit/production_code_review.md`
- `independent_audit/evaluator_false_positive_report.md`
- `independent_audit/solver_verification.md`
- `independent_audit/runtime_trace_audit.md`
- `independent_audit/release_risk_register.md`

The available synthetic fixtures and calibration suite were used instead.
The configured HackerRank Orchestrate MCP server was not exposed as a callable
MCP namespace in this coding session; therefore live MCP identity,
authentication, tools, schemas, participant validation, official scoring, and
runtime-credit capabilities remain unverified. No MCP upload or submission
operation was attempted.
