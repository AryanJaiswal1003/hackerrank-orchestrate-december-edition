---
name: evaluator-calibration
description: Calibrate the Orchestrate evaluator with independently labeled positive and negative semantic, numeric, comparison, creative, and constraint examples and report false positives and false negatives.
---

# Purpose

Make evaluator verdicts reproducible and independent of worked-answer
wording. Correct paraphrases pass when substantively supported; question
echoes, unsupported experiments, wrong denominators, uninspected media, and
invalid constraints fail.

# Activation conditions

Use before changing evaluator semantics, comparing evaluator versions, or
claiming that a development benchmark improved.

# Required inputs

- The original request and source/evidence records.
- The candidate output and independent calculations.
- Deliberately labeled correct and incorrect calibration fixtures.
- Historical evaluator reports and the current evaluator version.

# Mandatory procedure

1. Create positive and negative fixtures for explanations, numeric denominators,
   historical comparisons, completed experiments, proposed experiments,
   timestamps, and allocation constraints.
2. Evaluate them with the same semantic and structural rules used in scoring.
3. Measure false positives and false negatives by category.
4. Fix evaluator defects rather than weakening substantive checks.
5. Re-run unchanged historical outputs under the corrected evaluator where
   evidence exists and separate agent change, evaluator correction, stricter
   discovery, regression, and missing evidence.
6. Version the calibration result and preserve the previous report.

# Prohibited practices

- Checking for literal request quotation instead of answer meaning.
- Using worked outputs as production lookup tables.
- Tuning rules to a case ID, score target, or one benchmark answer.
- Calling a field populated, model-confident, or structurally valid equivalent
  to semantically correct.

# Verification commands or evidence requirements

Run the calibration fixture command and `python -m pytest code/tests -q`.
Report fixture counts, false positives, false negatives, and any unresolved
evidence separately from the overall score.

# Failure handling

Stop a PASS claim when calibration is not reproducible or when a material
fixture is untestable. Label unknown evidence as `UNKNOWN`, not as PASS.

# Completion criteria

The evaluator independently accepts valid paraphrases and rejects invalid
content across all required calibration categories, with a versioned result.

# Relevant project source files

`code/evaluation/semantic.py`, `code/evaluation/comparison_taxonomy.py`,
`code/evaluation/calibration.py`, `code/evaluation/sample_score.py`, and
`code/evaluation/development/`.
