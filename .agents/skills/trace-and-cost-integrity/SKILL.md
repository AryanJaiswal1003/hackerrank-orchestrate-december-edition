---
name: trace-and-cost-integrity
description: Account for every Orchestrate model invocation, retry, failure, cache hit, token measurement, and cost without duplication, omission, or secret leakage.
---

# Purpose

Make usage reports auditable for the run that produced each candidate. Every
actual invocation has a unique identity and unknown provider usage remains
unknown rather than being guessed.

# Activation conditions

Use when adding model calls, retries, repair, vision, evaluator, synthesis,
GEPA, traces, usage reports, or submission artifacts.

# Required inputs

- Run ID, case ID, provider/model role, and call purpose.
- Raw provider usage when returned, retry/error state, cache state, and cost
  inputs when available.
- Preserved failed attempts and the final trace for each request.

# Mandatory procedure

1. Assign a unique call ID to every actual invocation and record run, case,
   role, purpose, attempt, status, cache hit, and timestamp.
2. Account for interpreter, controller, vision, synthesis, evaluation, repair,
   and optimization calls, including retries and failures.
3. Aggregate only unique calls; do not duplicate retries or omit failed calls.
4. Preserve `None`/unknown token and cost values when the provider does not
   report them.
5. Redact credentials and secret-bearing provider errors before persistence.
6. Tie the usage report to the exact output run and keep prior reports intact.

# Prohibited practices

- Inferring token counts or costs from prompt length when provider usage is
  unavailable.
- Counting a retry as a successful call while dropping the failed attempt.
- Reusing a call ID across cases or runs.
- Writing API keys, private errors, or raw secrets to traces.

# Verification commands or evidence requirements

Run trace uniqueness/aggregation tests and `python -m pytest code/tests -q`.
Check that every trace call has a run ID, case ID, purpose, status, and call
ID, and that usage totals reconcile to the retained calls.

# Failure handling

Mark the usage field unknown and retain the attempt when metadata is missing.
Report accounting errors separately; do not silently discard a failed call.

# Completion criteria

The trace and report reconcile one-to-one for all observed calls, retries,
failures, and cache hits, with no secret leakage or invented usage.

# Relevant project source files

`code/providers/llm.py`, `code/providers/vision.py`, `code/evaluation/run_sample.py`,
`code/evaluation/reward.py`, `code/traces/`, and `SUBMISSION.md`.
