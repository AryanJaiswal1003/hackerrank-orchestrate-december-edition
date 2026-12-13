---
name: experiment-reasoning
description: Analyze completed Orchestrate comparisons and design affordable, causal follow-up tests. Use when a request asks what changed, what stayed fixed, arm metrics, a proposed experiment, or a switching rule.
---

# Purpose

Keep comparison claims substantive and limited to what the design supports.

## Activation conditions

Use for `ab_tests`, arm membership, creative comparisons, language/market
comparisons, video segment comparisons, proposed tests, price, timing, or
decision rules.

## Required inputs

- Actual experiment design and delivery IDs visible by `as_of`.
- Arm membership, changed/held-fixed prose, source creatives, and both arms'
  primary and protected measurements.
- Budget left after rollout, test prices, and reporting deadline when supplied.

## Mandatory procedure

1. Retrieve the actual experiment and verify arm membership.
2. Recompute each arm's primary and protected metric and maturity.
3. Identify changed and held-fixed elements without splitting prose into
   unsupported facts.
4. Restrict causal attribution to the design; state the decision implication.
5. For a proposal, define arms, one changed factor, controls, qualifying and
   protected metrics, affordability, timing, and an actionable switch rule.
6. For video, independently compute CTA clicks per 100 playbacks when asked.

## Prohibited practices

- Treating a populated comparison field as proof of correctness.
- Giving a creative element credit when multiple factors changed.
- Charging a proposed test against rollout `unallocated_budget_usd`.

## Verification commands or evidence requirements

Check `ab_tests.sqlite`, delivery joins, and trace calculations. Run
`python -m pytest code/tests -q` and show arm-level inputs and results.

## Failure handling

Mark attribution unsupported or the experiment immature when membership,
controls, or measurement timing is insufficient.

## Completion criteria

The comparison states what changed, what was held fixed, both metrics, what it
supports, and a usable future decision rule when a test is proposed.

## Relevant project source files

`code/agent/experiments.py`, `code/agent/graph.py`,
`code/data_access/archive.py`, `code/computation/metrics.py`, and
`dataset/ab_tests.sqlite`.
