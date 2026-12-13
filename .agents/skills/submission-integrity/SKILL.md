---
name: submission-integrity
description: Validate the final Orchestrate submission package and transcript without leaking secrets or manually patching scored outputs. Use for output.csv, evaluation artifacts, usage reports, traces, or upload preparation.
---

# Purpose

Make submission artifacts reproducible, structurally valid, evidence-backed,
and faithful to the official challenge contract.

## Activation conditions

Use for full-run generation, `code.zip`, output/evaluation checks, usage/cost
reports, transcript export, or upload questions.

## Required inputs

- Current `problem_statement.md`, `SUBMISSION.md`, and trace instructions.
- Full scored request set, generated output, evaluator verdicts, traces, and
  token/cost accounting.
- Git/status and secret-exclusion checks.

## Mandatory procedure

1. Generate one row per scored request through the production API.
2. Check exact CSV header, unique case IDs, valid JSON arrays, budget
   reconciliation, and request coverage.
3. Include one evaluator verdict per scored case, genuine scored traces, a
   full-run usage/cost report, and reproducible instructions.
4. Check dataset integrity and exclude keys, credentials, caches, and local
   configuration.
5. Keep the append-only transcript and staged traces outside version control
   unless the official instructions require them in the archive.

## Prohibited practices

- Manually patching scored rows, hardcoding answers, or claiming structural
  validity proves semantic correctness.
- Uploading or submitting without explicit user authorization.

## Verification commands or evidence requirements

Run the official structural checks, evaluator, and a complete row/JSON audit.
Use `git status --short` and secret-pattern checks without printing `.env`.

## Failure handling

Do not package an incomplete or unverifiable run. Name missing rows, verdicts,
traces, usage data, or credentials that must be removed.

## Completion criteria

Every scored request has reproducible output, verdict, trace, cost accounting,
and contract-compliant fields, with no secret leakage or unauthorized upload.

## Relevant project source files

`problem_statement.md`, `SUBMISSION.md`, `agent_trace_instructions.md`,
`code/main.py`, `code/evaluation/`, `dataset/output_json.md`, and `log.txt`.
