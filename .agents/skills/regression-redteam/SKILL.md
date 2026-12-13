---
name: regression-redteam
description: Build adversarial, metamorphic, and regression tests for Orchestrate semantics, evidence, allocation, media, comparisons, and limits. Use after a fix or when guarding against benchmark leakage.
---

# Purpose

Prove that behavior follows meaning and evidence rather than identifiers,
row order, or sample-specific answers.

## Activation conditions

Use for regression suites, red-team reviews, metamorphic tests, or any change
to routing, contract compilation, retrieval, solver, evaluator, or output.

## Required inputs

- The failure reproducer and prior passing behavior.
- Request/contract fixtures and safe synthetic source records.
- Official output and evaluator rules.

## Mandatory procedure

1. Test identifier renaming, row shuffling, equivalent paraphrases, and
   material instruction changes.
2. Cover positive-budget creative analysis, explicit zero-spend, fixed booking,
   multiple constraints, bundles, caps, reporting cutoffs, missing/pending/
   confirmed-zero evidence, media absence, and invalid experiments.
3. Verify no scored answer is embedded in production logic.
4. Preserve every unrelated verified behavior and run the full unit suite.

## Prohibited practices

- Disabling a failing test, encoding case IDs, or changing expected behavior
  merely to match a sample output.

## Verification commands or evidence requirements

Run `python -m pytest code/tests -q` and report added test names and counts.
When a test depends on a database, record the fixture and cutoff.

## Failure handling

Keep the failure as a regression until its cause is fixed and independently
verified. Classify false positives in the evaluator separately.

## Completion criteria

The suite demonstrates invariance to irrelevant changes and sensitivity to
material constraints, with no benchmark leakage.

## Relevant project source files

`code/tests/`, `code/agent/constraint_compiler.py`, `code/agent/route.py`,
`code/evaluation/`, and `dataset/sample_marketing_requests.csv`.
