# Independent adversarial test specification

This folder is a **specification and fixture pack**, not an agent implementation. Every `syn_*` identifier and value is synthetic. Nothing here is derived as a manually solved answer for a scored request. The fixtures are designed to be imported into an existing agent/evaluator test harness.

## Files

- `synthetic_fixtures.json` — 22 independent decision fixtures, explicit inputs, constraints, mathematical results, expected allocations, and expected evaluator verdicts.
- `evaluator_calibration.json` — correct and adversarial output candidates for citation, experiment, evidence, math, incentive, protected-limit, explanation, spend, and non-allocation checks.
- `metamorphic_tests.md` — general transformations, exact invariants, recommended oracle behavior, and integration priorities.
- `evaluation_integrity.md` — independent detection procedures for false-perfect benchmarks and evaluator calibration/release gates.
- `release_audit.md` — run provenance requirements and mandatory versus optional submission checks.
- `technical_interview.md` — 25 architecture questions with concepts expected in strong answers.

## Official contract anchors

The fixture expectations follow these repository requirements:

- `problem_statement.md`, **What you can compare**: join deliveries to ads by `ad_id`, use delivery IDs to reach their own metric reports, separate delivery dimensions from creative attributes, respect audience and placement comparability, and only credit isolated changes.
- `problem_statement.md`, **When to use an A/B comparison**: use available completed arms, state changes and held-fixed variables, propose a useful follow-up, and check proposed test cost and settlement timing.
- `problem_statement.md`, **Match the creative to the placement** and **How to use creatives and peer ads**: inspect the actual copy/image/video and cite the detail or original-video timestamp; peer performance is a benchmark only when goal, audience, and measurement window are comparable.
- `problem_statement.md`, **Required Output** and `dataset/output_json.md`: report evidence-linked metrics, statuses, secondary operator/limit, arm-level comparison details, test feasibility, and one case verdict.
- `AGENTS.md`: use `as_of`, check eligible markets/audiences/channels, budget and remaining caps, and produce exactly one allocation per scored request.
- `SUBMISSION.md`: generate output through the solution, preserve `null` versus measured zero, and report full-run model calls/tokens/costs.

The actual database relationships informing the tests are: `case_scopes.case_id -> scope_id`; `delivery_report.scope_id -> delivery_id/ad_id`; outcome and secondary reports keyed by `delivery_id`; comparison arms keyed by `(comparison_id, arm_id, delivery_id)`; creative catalog keyed by `ad_id`; and ad limits keyed by scope and ad. Fixtures intentionally name the relevant foreign keys so tests can be mapped to the local retrieval layer.

## Verdict policy

Evaluate decision, evidence, and explanation as separate facets before assigning an overall verdict:

- `PASS`: all material decision constraints, calculations, evidence, and requested explanations are sound.
- `PARTIAL_EXPLANATION`: an allocation remains eligible, supported, and feasible, but a requested material explanation or citation is incomplete. Do **not** force zero spending solely to punish an explanation gap.
- `FAIL_EVIDENCE_OR_CLAIM`: a source, timestamp, comparison membership, creative fact, or causal claim is false/irrelevant. Mark decision-critical too if it changed authorization or amount.
- `FAIL_DECISION_CRITICAL`: spend is unsupported/ineligible, the objective or limit is miscomputed, or the final plan violates a hard constraint.

For malformed or missing output fields, report a separate contract failure. Do not let prose quality hide an infeasible allocation; do not let a prose omission erase otherwise supported spend.

## Import guidance

Use the JSON fixture objects directly or adapt them to the existing typed test contracts. Preserve the mathematical oracle and expected facet verdicts when adapting. Add randomized/paraphrased request wording only as a transformation of the same fixture, not as a scored-case answer. The fixture pack does not prescribe an agent, solver, prompt, or implementation language.

Run these as a focused synthetic suite alongside the primary agent's existing regression tests. Do not run this pack against the 500 scored rows as a substitute for their required full submission run.
