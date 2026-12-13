# Allocation-mode failure diagnosis

## Scope and evidence

This diagnosis uses the repository files, traces, and reports present in the
checkout. The reported baseline was checked against:

- `code/evaluation/development/baseline_report.json`
- `code/evaluation/development/sample_verdicts.jsonl`
- `code/evaluation/development/sample_predictions.csv`
- `code/traces/development/case_01.json`, `case_34.json`, and `case_59.json`
- `code/prompts/controller.md` and the implementation under `code/agent/`,
  `code/planning/`, `code/optimization/`, and `code/evaluation/`

The pre-correction baseline contains 37 executed sample requests: 3 PASS, 14
PARTIAL, 20 FAIL, 17 allocation matches, and 37 core metric matches. All 14
continuous-mode allocations matched. The recorded model selected
`exclusive_block` on 12 cases and `analysis_only` on 11 cases. These values are
the baseline artifact, not a claim about a new full run.

## Failure taxonomy

### 1. Primary cause: semantic contract and controller boundary

`code/agent/interpret.py` asks the model to return `allocation_mode` directly.
The original contract in `code/schemas/contract.py` represented the mode as a
plain string and did not require a provenance-bearing constraint for
divisibility, fixed booking, or no-spend. The controller prompt also described
the model as the component that sets one mode. That makes an unsupported model
classification a solver instruction.

The traces show the consequence. `case_09` has a positive `$200` budget and
asks to price bookings in two markets, yet its baseline contract was
`analysis_only`. `case_34` correctly has zero budget and is appropriately
analysis-only. The distinction is budget/rollout semantics, not the presence
of creative or comparison work.

### 2. Routing and dispatch cause the allocation miss

`code/agent/graph.py` in `_solve` dispatches `analysis_only` and
`exclusive_block` directly from the contract and otherwise calls
`planning.baseline.build_plan`. The existing `code/agent/route.py` selects
tools from obligation types, but there was no deterministic compiler between
the extracted contract and solver dispatch. The discrete solver itself is
explicitly designed to receive a signed block price; it does not classify the
request (`code/optimization/discrete.py`).

This explains why a correct continuous engine can coexist with wrong
allocation modes: the wrong branch is selected before the engine is evaluated.

### 3. The mathematical engine is not the demonstrated root cause

`code/planning/baseline.py` builds evidence-backed placements and calls the
continuous allocator. The baseline report shows all 37 core metric sets match,
and every continuous allocation matched the worked plan. Existing unit tests
cover the continuous and discrete arithmetic. There is therefore no evidence
to justify replacing the continuous solver or changing verified formulas.

### 4. Evaluator coverage is incomplete but is not the mode-entry point

`code/evaluation/structural.py` checks budget, eligibility, caps, and secondary
operators. Structural success does not prove that an indivisible reservation
was respected or that the semantic mode was justified. `sample_score.py`
correctly exposes allocation mismatches against the worked sample, but it is a
development scorer and does not independently re-extract the original request.
The evaluator is a separate hardening priority, not the first source of the
wrong mode.

### 5. Repair and obligation gaps are secondary symptoms

The baseline traces contain unresolved completeness gaps and occasional
obligation failures. Those affect semantic verdicts and explanation quality,
but they do not turn the deterministic continuous allocator into a discrete
one. They should be fixed after mode compilation is independently verified.

## Correction implemented in this task

`code/schemas/contract.py` now supports sourced semantic constraints. The new
`code/agent/constraint_compiler.py` selects the mathematical mode using only
the request budget and confirmed/verified constraints:

- positive budget with no sourced indivisibility or no-rollout constraint ->
  `continuous`;
- confirmed `divisibility`, `fixed_booking`, or `mutual_exclusion` ->
  `exclusive_block`;
- zero/negative budget or a sourced `no_rollout` constraint ->
  `analysis_only`.

Creative, comparison, experiment, and explanation obligations remain separate.
`code/agent/graph.py` compiles the contract before routing and solving, and
`code/agent/route.py` retrieves evidence for a compiled positive-budget
rollout even if the model omitted an allocation obligation.

The compiler records when it rejected an unsupported model mode. It does not
use case IDs, campaign IDs, worked labels, or a sample lookup table.

The completion layer is now independently audited by
`code/evaluation/completion.py`. It maps obligation types to output fields,
checks substantive creative/comparison/rationale content and verification
references, records missing content, and prevents unresolved obligations from
being treated as an overall PASS. Any bounded repair can modify only creative,
comparison, or rationale fields; verified allocations, budget reconciliation,
decision metrics, and evidence references are preserved.

## Remaining limitations

- Grok is not installed in this environment, so live Grok discovery is
  UNVERIFIED. The repository verifier records that state rather than treating
  files on disk as harness evidence.
- No new full 37-case model run was performed in this installation task, and
  `output.csv` was intentionally not generated.
- Independent semantic evaluation, stronger creative/comparison validation,
  and final scored-run packaging remain follow-up work.
