# Prioritized corrective implementation plan

## P0 — control and reproducibility

Completed in this task:

1. Store the twelve shared skills under `.agents/skills/` and reference them
   from the concise addendum in `AGENTS.md`.
2. Run `code/scripts/verify_skills.py` to check frontmatter, sections,
   duplicate names, hashes, instruction references, and harness discovery.
3. Keep Grok discovery explicitly UNVERIFIED when the CLI is absent. Use
   `GROK_START.md` to repeat discovery in a Pair or remote checkout.
4. Preserve the append-only transcript in `log.txt`.

## P1 — compile semantics before solver dispatch

Implemented in this task:

1. `code/schemas/contract.py` now has provenance-bearing
   `SemanticConstraint` records.
2. `code/agent/constraint_compiler.py` derives the allocation structure from
   confirmed constraints and budget rather than trusting the model label.
3. `code/agent/graph.py` compiles immediately after interpretation, and
   `code/agent/route.py` routes positive-budget rollouts to evidence retrieval.
4. `code/prompts/controller.md` asks the model to extract constraints and
   explicitly preserves rollout alongside creative/comparison obligations.

Next verification: run unit tests with synthetic positive-budget creative,
explicit fixed-booking, and changed-constraint contracts; then run a small
model-backed sample probe and inspect traces before any full sample run.

## P2 — independent completion and semantic evaluator

Implemented in this task:

1. `code/evaluation/completion.py` independently maps each obligation to its
   output field, checks substantive content and verification references, and
   records final statuses plus missing content.
2. `code/agent/graph.py` submits the candidate to that audit after structural
   verification and exposes `completion_audit`, `completion_passed`, and a
   repair directive in the state.
3. Repairs are bounded by `MAX_REPAIR_ATTEMPTS` and can patch only creative,
   comparison, or rationale content. Allocations, unallocated budget,
   decision metrics, and evidence references are protected.
4. `code/evaluation/sample_score.py` now treats unresolved obligations as a
   semantic failure, so an unresolved material obligation cannot yield PASS.

Remaining hardening targets: `code/evaluation/structural.py`,
`code/evaluation/main.py`, and a stronger archive-backed semantic evaluator.

- Re-extract the original request independently of the production contract.
- Recompile the expected allocation structure.
- Reject split or partial fills for confirmed indivisible bookings.
- Distinguish `PASS`, `PARTIAL`, `FAIL`, `UNKNOWN`, and `ERROR` and make
  critical semantic failures override aggregate scores.
- Test invalid plans and valid plans independently.

## P3 — evidence, creative, and experiment hardening

Target files: `code/data_access/archive.py`, `code/agent/media.py`,
`code/agent/experiments.py`, `code/agent/graph.py`, and `code/evaluation/`.

- Enforce case joins and `as_of`/effective-date cutoffs.
- Preserve pending versus unavailable versus confirmed-zero status.
- Verify actual media frames and hashes before creative claims.
- Recompute both arms of completed comparisons and validate proposed-test
  arms, controls, switching rules, affordability, and reporting timing.

## P4 — adversarial regression and improvement

Target files: `code/tests/`, `code/optimization/`, and
`code/evaluation/development/`.

- Add identifier-renaming, row-shuffle, paraphrase, pending-data, missing-
  media, cap, bundle, and financial-term mutations.
- Keep development, validation, and holdout sets separate.
- Do not enable GEPA until evaluator reliability and cost accounting are
  demonstrated. Accept a candidate only with validation evidence.

## P5 — final scored run and packaging

Only after P1–P4 are verified:

1. Run the full request set through the production API.
2. Generate one output row per scored request; never patch individual rows.
3. Produce one evaluator verdict per case, genuine scored traces, and the
   full-run token/cost report required by `problem_statement.md` and
   `SUBMISSION.md`.
4. Run structural, semantic, JSON, schema, budget, ID coverage, and secret
   checks. Ask for explicit authorization before any upload or submission.
