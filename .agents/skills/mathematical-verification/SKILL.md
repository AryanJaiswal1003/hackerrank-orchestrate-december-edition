---
name: mathematical-verification
description: Independently recompute Orchestrate metrics, projections, contributions, and budget reconciliation. Use when changing formulas, reviewing calculations, or validating solver outputs.
---

# Purpose

Protect deterministic arithmetic and ensure displayed numbers agree with the
source definitions, units, rounding, and constraints.

## Activation conditions

Use for qualifying outcomes, rates, cost per outcome, outcomes per dollar,
whole-outcome projections, net value, incentives, counterfactuals, experiments,
caps, and budget reconciliation.

## Required inputs

- Source counts, denominators, spend, prices, values, and rounding rules.
- The request objective, operator, limit, and cutoff.
- The formula implementation and independent expected result.

## Mandatory procedure

1. Define each symbol, unit, numerator, and denominator.
2. Recompute qualifying outcomes, pooled rates, cost, marginal value, and
   whole-outcome projections independently.
3. Handle zero or undefined denominators explicitly.
4. Apply request-specific rounding only at the contract-defined boundary.
5. Check positive net contribution, caps, selected scopes, and budget sum.
6. Compare both implementation and serialized JSON/CSV values.

## Prohibited practices

- Replacing a verified formula because a model produced another one.
- Averaging rates when pooled counts are required.
- Hiding arithmetic discrepancies behind unjustified tolerances.

## Verification commands or evidence requirements

Run `python -m pytest code/tests -q`, especially `test_solver.py`,
`test_discrete.py`, and `test_archive_and_metrics.py`. Save inputs, formula,
rounding, result, and source IDs for material calculations.

## Failure handling

Stop the affected plan, report the exact mismatch and units, and create a
minimal regression test before changing code.

## Completion criteria

Independent recomputation agrees under the documented tolerance, or the
discrepancy is explicitly reported as failed/blocked.

## Relevant project source files

`code/computation/metrics.py`, `code/optimization/continuous.py`,
`code/optimization/discrete.py`, `code/planning/baseline.py`, and
`code/evaluation/structural.py`.
