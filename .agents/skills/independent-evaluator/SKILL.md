---
name: independent-evaluator
description: Independently evaluate an Orchestrate plan from the original request and archive evidence. Use when implementing or reviewing verdicts, semantic checks, temporal checks, or submission quality.
---

# Purpose

Produce complete campaign decisions from the original request and applicable
campaign context. Correct allocations alone do not establish complete decision
correctness. The evaluator must independently verify every material obligation.

## Activation conditions

Use for evaluator design, sample scoring, verdict review, critical failure
rules, or a claim that a complete plan is correct.

## Required inputs

- Original request and cutoff, not just the production contract.
- Read-only archive evidence and an independently recomputed expected result.
- Generated plan, trace, calculations, and creative/comparison claims.

## Mandatory procedure

1. Read the complete original request and applicable campaign context.
2. Retrieve the validated decision contract and obligation ledger.
3. Identify every pending, failed, or unresolved obligation.
4. Map every obligation to its correct output field.
5. Retrieve supporting evidence, calculations, solver findings, or media
   observations.
6. Generate only missing or incomplete decision content.
7. Preserve independently verified allocations and calculations unless new
   evidence invalidates them.
8. Submit the completed candidate to the independent evaluator.
9. Repair remaining failures only within configured execution limits.
10. Record final obligation status and supporting verification references.

Every explanation must cite actual source records, reproducible calculations,
inspected media, or independently verified solver results. Distinguish
historical measurements, pending results, projections, and hypothetical tests.
Explain unallocated funds and rejected or infeasible alternatives when asked.

Check completed comparisons for both arms' primary and secondary metrics,
maturity, changed elements, held-fixed elements, and decision implications.
Check proposed comparisons for meaningful arms, one changed factor, controls,
and an actionable switching rule. A populated field is never proof of
correctness.

Use distinct `PASS`, `PARTIAL`, `FAIL`, `UNKNOWN`, and `ERROR` verdicts. An
unresolved material obligation prevents an overall `PASS`. Test the evaluator
against intentionally invalid and independently valid plans.

## Prohibited practices

- Scoring by field presence, model confidence, or matching a copied contract.
- Weakening checks to improve measured performance.
- Treating structural CSV validity as overall correctness.
- Fabricating evidence, numbers, explanations, or source references.
- Repeating the request instead of answering it.
- Modifying verified allocations merely to simplify an explanation.
- Using worked sample answers or case/campaign identity branches in production.

## Verification commands or evidence requirements

Run the evaluator and preserve one verdict per scored request. Include the
failure reason and source/calculation evidence, not only a score.

## Failure handling

Separate production defects from evaluator defects and mark unknown evidence
as `UNKNOWN`, not as a pass.

## Completion criteria

Verdicts are reproducible from the original request and sources and critical
semantic/numeric failures are visible.

## Relevant project source files

`code/evaluation/main.py`, `code/evaluation/sample_score.py`,
`code/evaluation/structural.py`, `code/evaluation/completion.py`,
`code/agent/constraint_compiler.py`, and `code/evaluation/development/`.
