---
name: comparison-taxonomy
description: Classify and verify Orchestrate comparisons as historical, performance, funnel, video, counterfactual, peer, completed experiment, or proposed experiment.
---

# Purpose

Select the comparison type from the original question and actual records so
ordinary historical comparisons are not incorrectly forced into experiment
schemas and experiments are not invented.

# Activation conditions

Use whenever a request asks to compare placements, advertisements, funnel
stages, video segments, peers, counterfactuals, or controlled tests.

# Required inputs

- Original question, campaign brief, and cutoff.
- Retrieved comparison records and independently calculated metrics.
- Output contract and any typed completed or proposed experiment structure.

# Mandatory procedure

1. Classify the request as one or more of: historical placement,
   advertisement performance, funnel-stage, video-segment, counterfactual,
   peer benchmark, completed controlled experiment, or proposed controlled
   experiment.
2. Resolve the type from language and evidence, never from case IDs or model
   labels.
3. For observational comparisons, report entities, primary and secondary
   metrics, maturity, evidence, and the decision implication; no experiment ID
   is required.
4. For completed experiments, verify actual arm membership, changed and held
   fixed factors, both arms' metrics, maturity, and finding.
5. For proposed experiments, define meaningful arms, changed factors,
   held-fixed factors, primary and protected metrics, affordability, timing,
   and an actionable switching rule.
6. Serialize only the official `analyzed` and `proposed` comparison statuses.

# Prohibited practices

- Treating a nonempty comparison field as substantive evidence.
- Inventing experiment IDs, arm membership, controls, results, prices, or dates.
- Requiring a recorded experiment for an ordinary historical metric comparison.
- Calling an observation causal when the design does not support causality.

# Verification commands or evidence requirements

Run taxonomy unit tests and `python -m pytest code/tests -q`. Recompute
arm-level metrics from the archive and record evidence references. Include a
regression test for a valid historical comparison without an experiment ID and
for an invalid fabricated completed experiment.

# Failure handling

Mark attribution unsupported or the comparison unresolved when the relevant
entities, metrics, membership, maturity, or controls cannot be verified.

# Completion criteria

The comparison type matches the request and evidence, its required fields are
substantive, and the resulting implication is supported without inventing a
test.

# Relevant project source files

`code/evaluation/comparison_taxonomy.py`, `code/agent/experiments.py`,
`code/evaluation/completion.py`, `code/evaluation/sample_score.py`, and
`dataset/output_json.md`.
