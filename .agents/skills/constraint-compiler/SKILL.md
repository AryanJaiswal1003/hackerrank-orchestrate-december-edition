---
name: constraint-compiler
description: Compile a validated semantic contract into continuous, discrete, mixed, or analysis-only execution. Use when selecting or changing allocation solvers and when a language-model mode label may be unsupported.
---

# Purpose

Make the mathematical structure determine the solver. The model extracts
facts; deterministic code validates divisibility, fixed prices, capacity,
portfolio, and budget constraints.

## Activation conditions

Use for allocation-mode routing, solver dispatch, contract validation, or any
request involving partial fills, signed bookings, shared caps, or no-spend.

## Required inputs

- A `MarketingRequest` and a provenance-bearing `DecisionContract`.
- Retrieved limits, scopes, and evidence before applying record-specific
  prices or capacities.
- Existing solver behavior and its tests.

## Mandatory procedure

1. Reject unsupported or unresolved constraints before solving.
2. Model divisible variables, binary bookings, fixed reservation prices,
   shared capacities, budget limits, option caps, mutual exclusion, bundles,
   portfolio/market rates, minimum outcomes, creative eligibility, and net
   contribution as applicable.
3. Use continuous allocation for positive-budget requests without a confirmed
   indivisibility requirement.
4. Use discrete variables only for a confirmed fixed, indivisible, or mutually
   exclusive booking; preserve the signed price and whole-outcome rule.
5. Use analysis-only only for zero budget or a sourced explicit no-rollout
   instruction.
6. Prefer linear programming or exact enumeration when sufficient; preserve
   the verified continuous solver.
7. Record the selected mode, rejected model suggestion, and reasons.

## Prohibited practices

- Hardcoded case tables or mode rules keyed to IDs.
- Turning a creative request, comparison, or future test into no-spend.
- Splitting an indivisible reservation or treating infeasibility as explicit
  analysis-only.
- Rewriting the mathematical engine without a demonstrated defect.

## Verification commands or evidence requirements

Run `python -m pytest code/tests -q`, including ordinary rollout plus explicit
fixed-booking and changed-constraint cases. Show the source constraint and the
compiled mode in the trace.

## Failure handling

Return a blocked or unresolved compilation result when a price, capacity,
eligibility, or constraint is unsupported. Do not silently fall back to a
partial fill.

## Completion criteria

The solver is selected from validated structure, every binding assumption is
auditable, and continuous behavior remains unchanged where no discrete fact
applies.

## Relevant project source files

`code/agent/constraint_compiler.py`, `code/schemas/contract.py`,
`code/agent/graph.py`, `code/agent/route.py`, `code/planning/baseline.py`,
`code/planning/exclusive.py`, and `code/optimization/`.
