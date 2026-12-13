# Full agent-backed usage report

Run ID: `agent-release-20261213`
Input: `dataset\marketing_requests.csv`
Input SHA-256: `bd60db76ca825e5ef6a67da01a16fa73d169baba00bd3cff5865db974f10e5a4`

## Runtime

- Text model: `gpt-4o-mini` (configuration preserved)
- Vision model: `gpt-4o-mini` (configuration preserved)
- Independent evaluator model: `gpt-4o-mini` (configuration preserved)
- Requests: `500`
- Logical call records: `2230`
- Provider attempts: `1907`
- Known input tokens: `3082513`
- Known output tokens: `557932`
- Known total tokens: `3640445`
- Average known tokens per request: `7280.89`
- Cache hits: `323`
- Retries: `0`
- Errors: `0`
- Unknown input-token records: `323`
- Unknown output-token records: `323`
- Duplicate call IDs: `0`
- Duplicate attempt IDs: `0`
- Reconciled: `True`

## Cost assumptions

The estimate uses the configured provider's measured token usage and the documented standard OpenAI gpt-4o-mini rates supplied to the batch command. Cache-hit records with unknown token usage are retained and excluded from the measured-token estimate rather than guessed.

- input price usd per 1m tokens: `0.15`
- output price usd per 1m tokens: `0.60`
- estimated input cost usd: `0.462377`
- estimated output cost usd: `0.334759`
- estimated total cost usd: `0.797136`
- estimated cost status: `MEASURED_TOKENS_ONLY`

Failed attempts remain represented in the case checkpoints and are counted in the retry/error fields above. No token count or cost was inferred for records where the provider returned no usage metadata.
