# Interrupted v2 attempt — preserved pre-fix

Run ID: `agent-release-20261213-v2`

This run was interrupted after the implementation exposed a Pydantic `Obligation`
type-boundary regression in `solve`. Its checkpoints and manifest are retained as
evidence and must not be resumed. The runner now rejects resume when source,
prompt, or configuration provenance differs. A fresh run requires a new run ID
after the amended mathematical, eligibility, evaluator, and packaging gates.

No output from this interrupted attempt was promoted or submitted.
