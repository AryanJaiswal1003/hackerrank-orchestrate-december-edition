# Full agent-backed usage report

Run ID: `smoke-agent-20261213`
Input: `dataset\sample_marketing_requests.csv`
Input SHA-256: `a094dd534a3aac58dacd851c9ab3e5f04766c89a572e1c3ddc6f98d1ce3fa4d5`

## Runtime

- Text model: `gpt-4o-mini` (configuration preserved)
- Vision model: `gpt-4o-mini` (configuration preserved)
- Independent evaluator model: `gpt-4o-mini` (configuration preserved)
- Requests: `37`
- Logical call records: `158`
- Provider attempts: `138`
- Known input tokens: `164535`
- Known output tokens: `37755`
- Known total tokens: `202290`
- Average known tokens per request: `5467.30`
- Cache hits: `20`
- Retries: `0`
- Errors: `0`
- Unknown input-token records: `20`
- Unknown output-token records: `20`
- Duplicate call IDs: `0`
- Duplicate attempt IDs: `0`
- Reconciled: `True`

## Cost assumptions

The estimate uses the configured provider's measured token usage and the documented standard OpenAI gpt-4o-mini rates supplied to the batch command. Cache-hit records with unknown token usage are retained and excluded from the measured-token estimate rather than guessed.

- input price usd per 1m tokens: `0.15`
- output price usd per 1m tokens: `0.60`
- estimated input cost usd: `0.024680`
- estimated output cost usd: `0.022653`
- estimated total cost usd: `0.047333`
- estimated cost status: `MEASURED_TOKENS_ONLY`

Failed attempts remain represented in the case checkpoints and are counted in the retry/error fields above. No token count or cost was inferred for records where the provider returned no usage metadata.
