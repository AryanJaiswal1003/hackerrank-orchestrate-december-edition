# Independent verification report

## Scope and result

The harness was built and run against synthetic facts only. It does not use the production evaluator as an oracle, load the official dataset, call an inference provider, emit scored request rows, or modify the marketing agent.

| Check | Result |
| --- | ---: |
| Discovered Python `unittest` checks | 48 passed, 0 failed, 0 skipped |
| Archive validator synthetic self-test cases | 2 passed |
| Python compilation (`py_compile`) | Passed for all harness Python files |
| Synthetic fixture JSON parsing | Passed |
| Production adapter integration | Not run |
| Full scored workload / upload | Not run |

Commands used from repository root:

```sh
python3 -m unittest discover -v
python3 -m independent_verification.archive_validator --self-test
python3 -m py_compile independent_verification/*.py
python3 -m json.tool independent_verification/synthetic_test_fixtures.json
```

## What the passing checks establish

- The exact oracle selects different plans for outcome maximization, CPA minimization, and net-contribution maximization on constructed cases.
- Exhaustive feasible plans honor binary booking bundles, explicit continuous grids, exclusivity, shared resource capacities, portfolio and market caps, eligibility, protected-rate limits, and unused budget.
- Signed terms are selected by visibility/effective dates; incentives are deducted only when the term basis says they are excluded.
- Evidence checks reject fabricated or irrelevant comparisons, wrong experiment-arm membership, late evidence, unrelated-scope sources, unsupported creative actions, and unverified or incompatible funded placements.
- The calibration checks detect contradicted comparison values and signed financial calculations. An incomplete narrative remains a partial explanation signal and does not itself erase otherwise supported spending.
- Counterfactual fixtures distinguish added spend from added outcomes, exercise fixed and growing denominators, test inclusive/exclusive boundaries, handle pending cohorts, and compute maximum tolerable failures.
- Output checks find inconsistent allocation totals and recognizable contradictory rationale totals, while treating experiment-cost or otherwise ambiguous numeric language as review.
- Archive fixtures cover required files, declared dependencies, an entry point, trace presence, usage-report details, unsafe paths, duplicate names, backslashes, generated outputs, dataset inclusion, credentials, and ZIP integrity.

## Integration status and limitations

The existing starter workspace does not expose a stable production planner/evaluator adapter in this independent-verification directory. Accordingly, the harness does not claim that any production verdict, scored allocation, or current candidate ZIP passed these tests. The README gives a concrete adapter contract for the primary agent to map independently retrieved source facts, candidate output rows, and compiled optimization constraints into the checks.

The optimizer proves optimality only over its declared finite grid and linear per-step returns. It is intentionally bounded by an enumeration state limit. It does not prove optimality for nonlinear responses, stochastic outcomes, or an omitted production constraint. The evidence checker uses exact identities, scopes, dates, source relationships, structured facts, and narrow claim parsing; it cannot prove unrestricted natural-language entailment. Ambiguous rationale numbers are surfaced for human review.

The archive validator was exercised on generated temporary ZIP fixtures, not on a production `code.zip`; it cannot establish live upload acceptance or trace provenance. No scored inference workload or submission was attempted.
