---
name: agent-self-improvement
description: Run evidence-driven policy or prompt improvement only after the Orchestrate evaluator is reliable. Use for GEPA, baselines, validation, holdout protection, or reward-based optimization.
---

# Purpose

Improve mutable instructions from independent diagnostics without optimizing
against the benchmark or changing protected correctness machinery.

## Activation conditions

Use when enabling GEPA or another optimizer, comparing prompt candidates,
reviewing rewards, or planning iterative agent improvement.

## Required inputs

- Reliable independent evaluator and frozen official data.
- Separate development, validation, and holdout cases.
- Baseline/candidate scores, critical failures, regression results, and actual
  model/token/cost usage.

## Mandatory procedure

1. Establish evaluator reliability with invalid and valid controls.
2. Freeze official datasets, references, hard constraints, schema, and
   evaluator.
3. Measure a baseline, then candidate policy on development and validation.
4. Monitor critical failures, regressions, calls, tokens, and cost.
5. Accept only a candidate supported by validation; retain baseline otherwise.
6. Run holdout once for confirmation and record the result.

## Prohibited practices

- Modifying official data, reference answers, evaluator, held-out data, or hard
  constraint rules to improve a score.
- Repeated holdout optimization or prioritizing GEPA over required function.

## Verification commands or evidence requirements

Record the optimizer settings without secrets, baseline/candidate metrics, and
regression results. `GEPA_ENABLED=false` remains a valid not-run state.

## Failure handling

Disable or defer optimization when the evaluator is unreliable, cost is
uncapped, or validation regresses. Keep the stronger baseline.

## Completion criteria

An accepted policy has independent validation evidence and no critical
regressions; otherwise the baseline is retained and the blocker is recorded.

## Relevant project source files

`code/config.py`, `code/evaluation/`, `code/optimization/`,
`code/evaluation/development/`, and `.env.example`.
