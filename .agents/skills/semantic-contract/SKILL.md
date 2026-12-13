---
name: semantic-contract
description: Extract atomic, independently verifiable obligations and constraints from an Orchestrate request. Use when interpreting question text, building a decision contract, or diagnosing an unsupported allocation classification.
---

# Purpose

Translate the request into sourced semantic facts without collapsing the whole
question into one mode. Keep rollout, analysis, experiments, creative work,
and explanations as separate obligations.

## Activation conditions

Use when a request row, question, model contract, completeness gap, or mode
decision is being interpreted or repaired.

## Required inputs

- The complete `MarketingRequest`, especially `question`, `budget_usd`,
  `as_of`, objective, and protected metric.
- Any model-produced contract and its obligations.
- Retrieved source text when a constraint is claimed to come from a record.

## Mandatory procedure

1. Quote the exact supporting sentence for every material obligation.
2. Record `constraint_type`, entity, value, applicability, effective date, and
   uncertainty status for each constraint.
3. Separate current rollout, budget, divisibility, fixed booking, mutual
   exclusion, portfolio, creative, completed comparison, proposed experiment,
   counterfactual, financial, and explanation obligations.
4. Preserve simultaneous obligations: creative analysis or a comparison does
   not cancel a positive-budget rollout.
5. Treat an unaffordable future experiment as a test-feasibility result, not a
   prohibition on current spending.
6. Leave unresolved requirements explicit instead of forcing a classification.
7. Check meaning-preserving paraphrases and materially changed requirements.

## Prohibited practices

- Branching on `case_id`, campaign ID, ad ID, or worked output labels.
- Inventing a no-spend instruction, exclusive booking, price, or constraint.
- Treating a creative obligation as a rollout prohibition.
- Silently replacing ambiguous source language with an assumed meaning.

## Verification commands or evidence requirements

Inspect the saved contract and trace. Each constraint must have nonempty
`source_text`; each mode-driving constraint must be confirmed or verified.
Run `python -m pytest code/tests -q` and include a paraphrase or mutation test.

## Failure handling

Mark the item unresolved and identify the missing source or ambiguity. Send a
retrieval obligation when the text refers to a record rather than guessing.

## Completion criteria

All material requests are represented once, distinct meanings are preserved,
and the contract gives the deterministic compiler enough sourced structure to
choose a mathematical problem.

## Relevant project source files

`code/agent/interpret.py`, `code/schemas/contract.py`,
`code/prompts/controller.md`, `code/agent/constraint_compiler.py`, and
`dataset/marketing_requests.csv`.
