# Bounded v4 independent validation and release acceptance

This report records one bounded independent validation cycle for the
non-promoted `agent-release-20261213-v4` candidate. It is not a submission
receipt and does not authorize upload or final submission.

## Scope and preservation

- v1 remains immutable under `release_snapshots/agent-release-20261213-v1/`.
- The interrupted v2 attempt remains preserved and marked incompatible under
  `code/traces/scored/agent-release-20261213-v2/`.
- v3 remains preserved under
  `code/traces/scored/agent-release-20261213-v3/`; it was not resumed.
- v4 used `gpt-4o-mini` for text, vision, and evaluation, with the same
  request CSV and runtime configuration as v3. Its manifest records a new
  source fingerprint and the v4 run ID.
- No scored CSV was hand-edited. No upload, final submission, MCP operation, or
  release promotion was performed.

## Independent audit findings and disposition

| Priority | Finding reproduced in the current source | Disposition |
| --- | --- | --- |
| P0 | Limit prose could require a CTA different from the catalog CTA; `case_103` funded `ad_54` (`Learn More`) despite a current limit requiring `Request a demo`. | Corrected in `planning/eligibility.py`, `planning/baseline.py`, and the independent structural verifier. v4 allocates `ad_55` instead and verifies the case. |
| P0 | The reservation path enumerated no block or exactly one block and had no joint portfolio/resource feasibility. | Corrected with bounded subset enumeration, explicit bundle member amounts, shared-resource conflicts, maximum-selection rules, residual scope/portfolio caps, and regression coverage. |
| P0/P1 | Signed contribution terms were applied without a false missing-value diagnostic; term applicability and incentive treatment required explicit provenance. | Existing signed-term validation was retained; the false diagnostic was corrected, with regression coverage. Signed terms remain source-backed and the informational incentive is not subtracted twice. |
| P1 | Numeric measures with a future `settles_on` date could be reported as confirmed at an earlier cutoff. | Corrected by making status depend on the request cutoff in planner, experiment, structural, and regression paths. |
| P1 | A growing-denominator counterfactual could be treated as a fixed-denominator event. | Corrected with explicit fixed/growing denominator detection and a synthetic regression. Unspecified denominator semantics remain unresolved rather than guessed. |
| P1 | Rationale totals and structured totals could diverge. | Existing consistency gate retained and exercised by the full structural run and regression suite. |
| P1 | Repair remains narrative-only and campaign briefs are not yet injected into the initial contract prompt. | Not silently claimed as fixed. These remain engineering limitations for a future bounded cycle; v4 does not fabricate brief-derived evidence or reoptimize from an unsupported repair mutation. |
| P2 | Old archive portability, generated CSV leakage, incomplete usage fields, and skill-inventory packaging issues. | Corrected in the candidate packaging/preflight path; current v4 packaging is checked below. |

## Verification gates

- `python -m pytest -q code/tests`: **83 passed**, 17 warnings.
- `python code/scripts/verify_independent_audit.py`: **critical pack ready**;
  22 fixtures, 18/18 budget invariants, 27 metamorphic specifications.
- `python code/scripts/calibrate_independent_audit.py`: **21/21 expected
  outcomes passed** (9 correct baselines + 12 adversarial cases).
- `python code/scripts/run_complex_diagnostics.py`: **17/17 fields true**.
- `python code/scripts/verify_skills.py`: filesystem **PASS**; Grok discovery
  **UNVERIFIED** because the CLI is unavailable; Codex selector evidence is
  **UNVERIFIED** by this repository verifier.
- `python code/main.py --dataset dataset --requests
  dataset/marketing_requests.csv`: **500 requests, 0 structural failures**.
- v4 manifest: **500/500 completed, 0 runtime errors, cost limit false**.

## Same-evaluator release results

| Candidate | PASS | PARTIAL | FAIL | observed critical unresolved cases |
| --- | ---: | ---: | ---: | --- |
| v1 under evaluator-v3 | 300 | 197 | 3 | 3 |
| v3 | 444 | 54 | 2 | `case_127`, `case_612` |
| v4 | 440 | 58 | 2 | `case_127`, `case_612` |

The only structured allocation change from v3 is the source-supported CTA
correction in `case_103`: v3 funded `ad_54` at `scope_1115`; v4 rejects that
placement and funds `ad_55` within its current cap. The v4 `case_75` metric
coverage also changes because the current `ad-limit_641` requires the
`Learn More` action while `ad_55`'s catalog CTA is `Request a demo`.

The two v4 FAILs are not fabricated-evidence or structural failures. Both
requests contain a material request to reconcile account terms, but the
retrieved current limit records contain no signed financial value. The
independent evaluator correctly leaves the financial-term obligation
unresolved and marks the case FAIL. Supplying or inferring a term would
violate evidence integrity. This limitation prevents an overall evaluator
PASS for those cases.

## Runtime and artifact integrity

The v4 usage report records 2,449 logical call records, 1,840 provider
attempts, 2,149,681 known input tokens, 544,707 known output tokens, 609 cache
hits, 0 retries, and 0 errors. The measured-token estimate is USD 0.649276
total, or USD 0.0012985527 per request. Cache-hit records without usage
metadata remain explicitly excluded from the estimate. The v4 report includes
provider/model, per-request cost, per-case usage, duplicate-ID, retry, error,
and reconciliation fields.

The v4 candidate was rebuilt from the v4 run and passed through the read-only
submission preflight. The actual results were **14 checks PASS, 0 blocked**:

- `code-v4-candidate.zip`: 773 members; zero backslash paths, zero generated
  CSV members, and 16 skill members. Its final SHA-256 is recorded by the
  packaging command and handoff below rather than embedded in the archive
  itself (embedding an archive hash would be self-referential).
- `output-v4-candidate.csv`: 1,805,188 bytes, 500 unique case IDs, SHA-256
  `edc43d4f9f67bd3405f7f3f320f14d45a100f25726ccb2894f3873a236cc960c`.
- `chat_transcript-v4-candidate.zip`: 949,336 bytes, exact `log.txt` and
  `agent-trace.zip` roots. Its final SHA-256 is recorded by the packaging
  command and handoff below; ZIP metadata timestamps make this archive hash
  change when it is rebuilt.
- v4 evaluation report: 689,045 bytes; usage report: 68,401 bytes.

The checks also covered the conservative 50,000,000-byte per-file limit, ZIP
integrity, POSIX member paths, no private configuration or credential-like
files, required reports, all repository skills, `AGENTS.md`, and explicit
usage fields. Candidate artifacts are not upload authorization.

## Release recommendation

**NO-GO for final submission at the end of this bounded cycle.** The
implementation and artifact-integrity gates pass, and v4 is the strongest
preserved candidate, but two material financial-term obligations remain
unresolved and the same evaluator records two FAIL decisions. The candidate
should be retained for promotion readiness, but final promotion/submission
should wait for authoritative signed account-term evidence or an explicit
challenge-side clarification that those terms are not applicable. No P2
documentation or optimization improvement is being used as a release gate.
