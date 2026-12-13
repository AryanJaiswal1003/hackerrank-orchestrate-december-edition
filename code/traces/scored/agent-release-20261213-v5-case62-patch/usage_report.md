# Full agent-backed usage report

Run ID: `agent-release-20261213-v5-case62-patch`
Input: `code\evaluation\development\case_62_request.csv`
Input SHA-256: `39bab9a20380cde5b7daf2622225556433a1a8a82fb01ddcd42ea20b901ac767`

## Runtime

- Text provider/model: `openai` / `gpt-4o-mini`
- Vision provider/model: `openai` / `gpt-4o-mini`
- Independent evaluator provider/model: `openai` / `gpt-4o-mini`
- Requests: `1`
- Logical call records: `5`
- Provider attempts: `2`
- Known input tokens: `3599`
- Known output tokens: `1061`
- Known total tokens: `4660`
- Average known tokens per request: `4660.00`
- Average measured-token cost per request (USD): `0.00117645`
- Cache hits: `2`
- Retries: `0`
- Errors: `0`
- Unknown input-token records: `3`
- Unknown output-token records: `3`
- Duplicate call IDs: `0`
- Duplicate attempt IDs: `0`
- Reconciled: `True`

## Cost assumptions

The estimate uses the configured provider's measured token usage and the documented standard OpenAI gpt-4o-mini rates supplied to the batch command. Cache-hit records with unknown token usage are retained and excluded from the measured-token estimate rather than guessed.

- input price usd per 1m tokens: `0.15`
- output price usd per 1m tokens: `0.60`
- estimated input cost usd: `0.000540`
- estimated output cost usd: `0.000637`
- estimated total cost usd: `0.001176`
- estimated cost status: `MEASURED_TOKENS_ONLY`

## Per-request measured usage and cost

- `case_62` provider roles `text/vision/eval` as applicable; input tokens `3599`, output tokens `1061`, measured cost USD `0.001176`

Failed attempts remain represented in the case checkpoints and are counted in the retry/error fields above. No token count or cost was inferred for records where the provider returned no usage metadata.
