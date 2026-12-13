---
name: failure-diagnosis
description: Diagnose an Orchestrate failure to its actual layer before changing code. Use when a sample case, evaluator, solver, trace, serialization, or harness run fails.
---

# Purpose

Make fixes causal and minimal by identifying the first incorrect artifact in
the execution path.

## Activation conditions

Use for failed cases, regressions, unexpected allocation modes, evaluator
disagreements, model errors, or incomplete traces.

## Required inputs

- Original request, extracted contract, source text, retrieved evidence, and
  complete tool trajectory.
- Mathematical inputs/outputs, final serialization, and evaluator diagnostics.
- A reproducible case or synthetic minimal example.

## Mandatory procedure

1. Inspect request, contract, evidence, calculations, solver inputs/output,
   final fields, and evaluator in that order.
2. Classify the first failure as semantic parser, router, retrieval,
   calculation, solver, serialization, evaluator, or harness.
3. Explain why later artifacts are consequences rather than causes.
4. Create a minimal reproducible example and a regression test.
5. Fix only the causal layer and rerun the prior passing tests.

## Prohibited practices

- Solving a math failure with prompt wording or a routing failure by replacing
  a correct solver.
- Weakening the evaluator or hiding a failed trace.
- Changing unrelated infrastructure before the layer is identified.

## Verification commands or evidence requirements

Use `code/traces/`, `code/evaluation/development/`, targeted `rg`, and
`python -m pytest code/tests -q`. Cite the first wrong field and line/module.

## Failure handling

If evidence is incomplete, report `UNKNOWN` with the missing artifact and stop
short of a causal claim.

## Completion criteria

The report names a failure layer, provides a reproducer and regression test,
and records verified before/after evidence.

## Relevant project source files

`code/agent/interpret.py`, `code/agent/route.py`, `code/agent/graph.py`,
`code/planning/`, `code/optimization/`, `code/evaluation/`, and `code/traces/`.
