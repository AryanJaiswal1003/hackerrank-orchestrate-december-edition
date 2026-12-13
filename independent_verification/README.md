# Independent verification harness

This package is a small, synthetic-only verification suite for the December 2026 Orchestrate marketing decision task. It is not a campaign planner, does not contain scored answers, and never calls the production evaluator. The reference optimizer enumerates small synthetic decision spaces exactly; evidence and evaluator checks derive expected facts from explicitly supplied trusted fixture context.

## Run the suite

From the repository root with Python 3.10 or newer:

```sh
python3 -m unittest discover -v
python3 -m independent_verification.archive_validator --self-test
```

Run the read-only ZIP validator against a staged candidate archive with:

```sh
python3 -m independent_verification.archive_validator path/to/code.zip
```

The validator reads the ZIP without extracting or changing it. It distinguishes official submission violations from portability findings and review notices.

## Components

- `reference_optimizer.py`: exact Fraction-based exhaustive oracle for continuous options on an explicit monetary grid and binary reservation bundles. It handles exclusive alternatives, shared resource capacities, global and market spending caps, market-level protected rates, eligibility, signed effective-dated terms, incentive basis, and three distinct objectives: `max_outcomes`, `min_cpa`, and `max_net`.
- `evaluator_adversarial_tests.py`: independently grounded positive and negative output checks for synthetic candidate rows. Tests are included in unittest discovery through `test_evaluator_adversarial.py`.
- `output_consistency_checker.py`: verifies output shape, allocation totals, remaining budget, computable metric arithmetic, and recognized rationale totals. Ambiguous numeric clauses, including proposed test costs, are returned as `review` findings.
- `evidence_verification_tests.py`: validates source identity, campaign and scope, cutoff, experiment design and arm membership, source-derived comparison numbers, signed terms, creative evidence, and hard placement eligibility using a trusted synthetic context.
- `counterfactual_tests.py`: calculates named spending, outcome, protected-rate, and maximum-failure hypotheticals and requires the claimed operation/source identity to match.
- `archive_validator.py`: read-only checks for portable member paths, required submission files, declared dependencies, entry point, generated data exclusion, credentials, and ZIP integrity.
- `synthetic_test_fixtures.json`: machine-readable synthetic cases and independent expected values.
- `test_*.py`: executable optimizer, evidence, evaluator, archive, and counterfactual regression tests.

## Primary-agent adapter contract

The current starter workspace does not expose a stable public adapter for the production planner/evaluator, so this harness does not claim to have run against that implementation. The primary agent can integrate it without coupling the oracle to its own verdicts:

1. Normalize one actual candidate CSV row to a mapping with the published fields; parse each `_json` cell as an array of objects. Call `output_consistency_checker.check_row(candidate, {"case_id": ..., "budget": ...})`.
2. Construct a **trusted** context from source records independently loaded from the request's campaign/scope database rows. Required keys: `campaign`, ISO `as_of`, eligible `scopes`, `records` keyed by source ID, `relevant_sources`, `comparisons`, and optional `metrics`, `creative_rules`, and `placement_rules`. Do not populate this context from candidate citations or rationale. Then call `evidence_verification_tests.check_evidence(context, normalized_plan)`.
3. Translate the real optimization problem into the documented `reference_optimizer` schema: each rollout option has `max_steps` and `spend_per_step` grid members; each indivisible booking is one binary option whose members are its complete placement bundle; encode mutually exclusive choices in `exclusive_groups`, shared capacities in `resources`, market/scope caps in `spend_caps`, and protected count/operator/limit facts in `protected_limits`. Use signed term facts from the independent source context. Aggregate the candidate's allocations into `{(ad_variant_id, scope_id): Fraction(amount)}` and call `check_allocation`.
4. Translate each counterfactual obligation into an explicit `{id, operation, source_id, ...}` scenario and independently sourced cohort facts, then call `verify_calculation`.
5. Keep the independent findings separate from the production verdict. A missing explanation can be a partial finding while an independently feasible, supported allocation remains intact. Do not count a `review` item as a factual failure without adjudication.

The context builders are the critical trust boundary. If the production interface cannot expose the option model or source-level facts, add an adapter at that boundary; do not infer correctness from production evaluator scores.

## Numerical and semantic limits

The optimizer is exact only over the enumerated grid and supports linear per-step outcomes. It is not a continuous nonlinear optimizer; a finer grid can cause combinatorial growth and `max_states` prevents accidental huge enumeration. It does not represent uncertainty distributions or arbitrary cross-product interactions. Add those as explicit synthetic constraints or report them untested. `min_cpa` minimizes the ratio over nonempty feasible plans; an all-empty feasible space is returned only as a fallback.

Evidence relevance is source-identity, campaign, scope, time, relationship, and claim-fact checking against trusted context. It is not a general natural-language entailment engine. The rationale checker recognizes common total/remaining statements and deliberately flags ambiguous figures for review; it cannot prove every free-form sentence. Structured factual claims and deterministic source calculations should be preferred at integration time.

The archive validator checks the local packaging rules in `SUBMISSION.md`; it cannot verify a live challenge upload slot, provider billing, or whether traces were generated by a particular runtime. A clean archive check is not proof that the agent run itself is genuine.
