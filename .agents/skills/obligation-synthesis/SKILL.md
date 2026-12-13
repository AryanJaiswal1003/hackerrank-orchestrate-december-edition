---
name: obligation-synthesis
description: Synthesize only missing Orchestrate decision content from the original request, validated obligations, and verified evidence while preserving independently checked allocations and calculations.
---

# Purpose

Complete campaign decisions without treating a populated field as proof of
correctness. Map each material obligation to its correct output field and
answer only what remains incomplete.

# Activation conditions

Use when a contract has pending, failed, or unresolved obligations, when a
completion audit requests repair, or when a final rationale, creative
recommendation, comparison, or evidence reference is incomplete.

# Required inputs

- The complete original request and applicable campaign brief.
- The validated decision contract and typed obligation ledger.
- Verified archive records, calculations, solver findings, and media observations.
- Selected allocations, rejected alternatives, experiment findings, uncertainty,
  and evaluator diagnostics.

# Mandatory procedure

1. Identify every pending, failed, or unresolved material obligation.
2. Map each obligation to its required output field and verification condition.
3. Retrieve or cite the actual evidence, calculation, solver result, or inspected
   media that supports the answer.
4. Synthesize only missing or incomplete content; preserve verified allocations,
   unallocated budget, and independently checked metrics.
5. Distinguish historical, pending, projected, and hypothetical results.
6. Explain unallocated funds, rejected alternatives, infeasible tests, and the
   evidence condition that would change the decision when the request asks.
7. Submit the repaired candidate to the independent evaluator within the
   configured repair limit.

# Prohibited practices

- Fabricating evidence, numbers, timestamps, costs, dates, or switching rules.
- Repeating the request as a substitute for answering it.
- Rewriting verified allocations merely to make prose easier.
- Copying worked sample answers or branching on case or campaign identity.
- Marking an obligation verified from model confidence or field presence alone.

# Verification commands or evidence requirements

Run the typed completion audit and `python -m pytest code/tests -q`. Every
material explanation must have a source, reproducible calculation, inspected
media observation, or independently verified solver reference.

# Failure handling

Keep the item unresolved with a diagnostic when evidence is missing or
ambiguous. A material unresolved obligation prevents an overall PASS.

# Completion criteria

Every material obligation is independently verified, legitimately not
applicable, or explicitly unresolved with a documented reason; repair does not
alter protected numeric fields.

# Relevant project source files

`code/evaluation/completion.py`, `code/evaluation/obligation_verifier.py`,
`code/agent/graph.py`, `code/agent/obligations.py`, and `code/schemas/contract.py`.
