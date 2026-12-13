# Full agent-backed usage report

Run ID: `agent-release-20261213-v5-sample-fixed`
Input: `dataset\sample_marketing_requests.csv`
Input SHA-256: `a094dd534a3aac58dacd851c9ab3e5f04766c89a572e1c3ddc6f98d1ce3fa4d5`

## Runtime

- Text provider/model: `openai` / `gpt-4o-mini`
- Vision provider/model: `openai` / `gpt-4o-mini`
- Independent evaluator provider/model: `openai` / `gpt-4o-mini`
- Requests: `37`
- Logical call records: `199`
- Provider attempts: `134`
- Known input tokens: `214387`
- Known output tokens: `39116`
- Known total tokens: `253503`
- Average known tokens per request: `6851.43`
- Average measured-token cost per request (USD): `0.00150345`
- Cache hits: `28`
- Retries: `0`
- Errors: `0`
- Unknown input-token records: `65`
- Unknown output-token records: `65`
- Duplicate call IDs: `0`
- Duplicate attempt IDs: `0`
- Reconciled: `True`

## Cost assumptions

The estimate uses the configured provider's measured token usage and the documented standard OpenAI gpt-4o-mini rates supplied to the batch command. Cache-hit records with unknown token usage are retained and excluded from the measured-token estimate rather than guessed.

- input price usd per 1m tokens: `0.15`
- output price usd per 1m tokens: `0.60`
- estimated input cost usd: `0.032158`
- estimated output cost usd: `0.023470`
- estimated total cost usd: `0.055628`
- estimated cost status: `MEASURED_TOKENS_ONLY`

## Per-request measured usage and cost

- `case_01` provider roles `text/vision/eval` as applicable; input tokens `7877`, output tokens `1447`, measured cost USD `0.002050`
- `case_02` provider roles `text/vision/eval` as applicable; input tokens `7332`, output tokens `1310`, measured cost USD `0.001886`
- `case_03` provider roles `text/vision/eval` as applicable; input tokens `7392`, output tokens `1210`, measured cost USD `0.001835`
- `case_04` provider roles `text/vision/eval` as applicable; input tokens `7949`, output tokens `1620`, measured cost USD `0.002164`
- `case_05` provider roles `text/vision/eval` as applicable; input tokens `4339`, output tokens `729`, measured cost USD `0.001088`
- `case_06` provider roles `text/vision/eval` as applicable; input tokens `7645`, output tokens `1409`, measured cost USD `0.001992`
- `case_07` provider roles `text/vision/eval` as applicable; input tokens `8156`, output tokens `1228`, measured cost USD `0.001960`
- `case_08` provider roles `text/vision/eval` as applicable; input tokens `7246`, output tokens `1244`, measured cost USD `0.001833`
- `case_09` provider roles `text/vision/eval` as applicable; input tokens `7489`, output tokens `1529`, measured cost USD `0.002041`
- `case_10` provider roles `text/vision/eval` as applicable; input tokens `7291`, output tokens `1327`, measured cost USD `0.001890`
- `case_11` provider roles `text/vision/eval` as applicable; input tokens `3714`, output tokens `655`, measured cost USD `0.000950`
- `case_12` provider roles `text/vision/eval` as applicable; input tokens `7563`, output tokens `1460`, measured cost USD `0.002010`
- `case_13` provider roles `text/vision/eval` as applicable; input tokens `3468`, output tokens `751`, measured cost USD `0.000971`
- `case_14` provider roles `text/vision/eval` as applicable; input tokens `7035`, output tokens `1671`, measured cost USD `0.002058`
- `case_15` provider roles `text/vision/eval` as applicable; input tokens `3786`, output tokens `659`, measured cost USD `0.000963`
- `case_16` provider roles `text/vision/eval` as applicable; input tokens `6990`, output tokens `1408`, measured cost USD `0.001893`
- `case_17` provider roles `text/vision/eval` as applicable; input tokens `3413`, output tokens `608`, measured cost USD `0.000877`
- `case_18` provider roles `text/vision/eval` as applicable; input tokens `7342`, output tokens `1363`, measured cost USD `0.001919`
- `case_19` provider roles `text/vision/eval` as applicable; input tokens `3430`, output tokens `624`, measured cost USD `0.000889`
- `case_20` provider roles `text/vision/eval` as applicable; input tokens `7177`, output tokens `1008`, measured cost USD `0.001681`
- `case_21` provider roles `text/vision/eval` as applicable; input tokens `3410`, output tokens `510`, measured cost USD `0.000818`
- `case_22` provider roles `text/vision/eval` as applicable; input tokens `3402`, output tokens `527`, measured cost USD `0.000826`
- `case_23` provider roles `text/vision/eval` as applicable; input tokens `7004`, output tokens `1168`, measured cost USD `0.001751`
- `case_24` provider roles `text/vision/eval` as applicable; input tokens `7127`, output tokens `1914`, measured cost USD `0.002217`
- `case_25` provider roles `text/vision/eval` as applicable; input tokens `3400`, output tokens `659`, measured cost USD `0.000905`
- `case_26` provider roles `text/vision/eval` as applicable; input tokens `3788`, output tokens `746`, measured cost USD `0.001016`
- `case_27` provider roles `text/vision/eval` as applicable; input tokens `3414`, output tokens `575`, measured cost USD `0.000857`
- `case_28` provider roles `text/vision/eval` as applicable; input tokens `3684`, output tokens `942`, measured cost USD `0.001118`
- `case_29` provider roles `text/vision/eval` as applicable; input tokens `3735`, output tokens `559`, measured cost USD `0.000896`
- `case_30` provider roles `text/vision/eval` as applicable; input tokens `7204`, output tokens `1267`, measured cost USD `0.001841`
- `case_31` provider roles `text/vision/eval` as applicable; input tokens `7430`, output tokens `1275`, measured cost USD `0.001880`
- `case_32` provider roles `text/vision/eval` as applicable; input tokens `7218`, output tokens `1244`, measured cost USD `0.001829`
- `case_33` provider roles `text/vision/eval` as applicable; input tokens `7483`, output tokens `1199`, measured cost USD `0.001842`
- `case_34` provider roles `text/vision/eval` as applicable; input tokens `4344`, output tokens `652`, measured cost USD `0.001043`
- `case_35` provider roles `text/vision/eval` as applicable; input tokens `3746`, output tokens `531`, measured cost USD `0.000880`
- `case_636` provider roles `text/vision/eval` as applicable; input tokens `3864`, output tokens `645`, measured cost USD `0.000967`
- `case_637` provider roles `text/vision/eval` as applicable; input tokens `7500`, output tokens `1443`, measured cost USD `0.001991`

Failed attempts remain represented in the case checkpoints and are counted in the retry/error fields above. No token count or cost was inferred for records where the provider returned no usage metadata.
