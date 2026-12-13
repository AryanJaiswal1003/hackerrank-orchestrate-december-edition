---
name: orchestrate-governor
description: Govern substantive development in the HackerRank Orchestrate repository. Use before architecture, implementation, evaluation, or submission work to preserve the challenge contract, current model policy, user changes, and evidence-based completion.
---

# Purpose

Keep project work aligned with the official challenge requirements and the
smallest correctness-first change. This is the required entry skill for any
substantive task.

## Activation conditions

Use for implementation, architecture changes, evaluation changes, model or
tool configuration, regression work, submission preparation, or a request to
claim completion. Identify the other domain skills that apply before editing.

## Required inputs

- `AGENTS.md`, `problem_statement.md`, `SUBMISSION.md`, and
  `agent_trace_instructions.md`.
- Current `git status`, branch, commit, and actual source/tests.
- The user request and any relevant evaluation evidence.

## Mandatory procedure

1. Establish the repository root and inspect the real implementation.
2. State the applicable domain skills and the next blocking correctness issue.
3. Preserve existing changes, the participant dataset, `gpt-4o-mini`, and
   unrelated working functionality.
4. Make the smallest implementation that addresses the verified issue.
5. Run relevant tests and classify each result as implemented, verified,
   failed, blocked, or not run.
6. Append the required session and turn entries to `log.txt`.
7. Report changed files, commands, evidence, and remaining limitations.

## Prohibited practices

- Destructive Git operations, dataset edits, hardcoded scored answers, or
  benchmark leakage.
- Changing the configured model or introducing a framework without evidence.
- Claiming a live harness loaded a skill merely because a file exists.
- Returning an architecture-only report when implementation was requested.

## Verification commands or evidence requirements

Run `python -m pytest code/tests -q` for code changes and
`python code/scripts/verify_skills.py` for skill changes. Include the exact
status and relevant output. A completion claim requires reproducible evidence.

## Failure handling

Stop and classify the blocker when requirements, evidence, credentials,
remote harness access, or tests are unavailable. Do not silently downgrade a
failed verification to a success.

## Completion criteria

The change is scoped, tests have run, transcript compliance is preserved, and
the final report separates verified facts from assumptions and open work.

## Relevant project source files

`AGENTS.md`, `problem_statement.md`, `SUBMISSION.md`,
`agent_trace_instructions.md`, `code/main.py`, `code/tests/`, and `log.txt`.
