---
name: evidence-integrity
description: Verify that Orchestrate claims use the correct read-only records, joins, cutoff, scope, and effective terms. Use for retrieval, source citations, temporal reasoning, or evidence audits.
---

# Purpose

Make every material factual claim traceable to actual archive evidence or a
reproducible calculation.

## Activation conditions

Use when reading SQLite data, joining deliveries to ads, selecting reports,
using limits or terms, citing evidence, or auditing a generated plan.

## Required inputs

- The request's `case_id`, `campaign_id`, `as_of`, and relevant entities.
- Actual database schemas and read-only query results.
- The claimed output field and the source IDs that support it.

## Mandatory procedure

1. Inspect schemas before writing queries; never infer columns.
2. Isolate the case and join through verified identifiers, not names alone.
3. Apply `as_of` to publication/reporting and signed-term effectiveness.
4. Use the latest applicable snapshot and preserve peer-vs-client scope.
5. Distinguish pending, unavailable, confirmed zero, and missing data.
6. Attach each evidence reference to the exact claim it supports.
7. Keep production inference separate from worked reference outputs.

## Prohibited practices

- Writing to supplied databases or fabricating source IDs/columns.
- Future-data leakage, city-name-only joins, or treating pending as zero.
- Using a sample answer as a production lookup table.

## Verification commands or evidence requirements

Record query inputs, cutoff, joins, selected IDs, and calculations. Run the
relevant archive and metric tests with `python -m pytest code/tests -q`.

## Failure handling

Return unavailable or unresolved status with the missing identifier/schema
noted. Do not fill a gap with a plausible value.

## Completion criteria

The plan's claims can be reproduced from the stated records at the request
cutoff, with scope and temporal checks visible.

## Relevant project source files

`code/data_access/archive.py`, `code/planning/baseline.py`,
`code/evaluation/structural.py`, and the SQLite files under `dataset/`.
