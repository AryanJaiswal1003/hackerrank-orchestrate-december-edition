# Full agent-backed usage report

Run ID: `agent-release-20261213-v5-sample`
Input: `dataset\sample_marketing_requests.csv`
Input SHA-256: `a094dd534a3aac58dacd851c9ab3e5f04766c89a572e1c3ddc6f98d1ce3fa4d5`

## Runtime

- Text provider/model: `openai` / `gpt-4o-mini`
- Vision provider/model: `openai` / `gpt-4o-mini`
- Independent evaluator provider/model: `openai` / `gpt-4o-mini`
- Requests: `37`
- Logical call records: `216`
- Provider attempts: `145`
- Known input tokens: `232740`
- Known output tokens: `43892`
- Known total tokens: `276632`
- Average known tokens per request: `7476.54`
- Average measured-token cost per request (USD): `0.001655302702702702702702702703`
- Cache hits: `34`
- Retries: `0`
- Errors: `0`
- Unknown input-token records: `71`
- Unknown output-token records: `71`
- Duplicate call IDs: `0`
- Duplicate attempt IDs: `0`
- Reconciled: `True`

## Cost assumptions

The estimate uses the configured provider's measured token usage and the documented standard OpenAI gpt-4o-mini rates supplied to the batch command. Cache-hit records with unknown token usage are retained and excluded from the measured-token estimate rather than guessed.

- input price usd per 1m tokens: `0.15`
- output price usd per 1m tokens: `0.60`
- estimated input cost usd: `0.034911`
- estimated output cost usd: `0.026335`
- estimated total cost usd: `0.061246`
- estimated cost status: `MEASURED_TOKENS_ONLY`

## Per-request measured usage and cost

- `case_01` provider roles `text/vision/eval` as applicable; input tokens `8236`, output tokens `1442`, measured cost USD `0.002101`
- `case_02` provider roles `text/vision/eval` as applicable; input tokens `7087`, output tokens `1413`, measured cost USD `0.001911`
- `case_03` provider roles `text/vision/eval` as applicable; input tokens `7792`, output tokens `1413`, measured cost USD `0.002017`
- `case_04` provider roles `text/vision/eval` as applicable; input tokens `8241`, output tokens `1551`, measured cost USD `0.002167`
- `case_05` provider roles `text/vision/eval` as applicable; input tokens `4337`, output tokens `720`, measured cost USD `0.001083`
- `case_06` provider roles `text/vision/eval` as applicable; input tokens `7951`, output tokens `1446`, measured cost USD `0.002060`
- `case_07` provider roles `text/vision/eval` as applicable; input tokens `8472`, output tokens `1320`, measured cost USD `0.002063`
- `case_08` provider roles `text/vision/eval` as applicable; input tokens `6998`, output tokens `1206`, measured cost USD `0.001773`
- `case_09` provider roles `text/vision/eval` as applicable; input tokens `3800`, output tokens `600`, measured cost USD `0.000930`
- `case_10` provider roles `text/vision/eval` as applicable; input tokens `7653`, output tokens `1420`, measured cost USD `0.002000`
- `case_11` provider roles `text/vision/eval` as applicable; input tokens `3429`, output tokens `602`, measured cost USD `0.000876`
- `case_12` provider roles `text/vision/eval` as applicable; input tokens `7914`, output tokens `2333`, measured cost USD `0.002587`
- `case_13` provider roles `text/vision/eval` as applicable; input tokens `3467`, output tokens `655`, measured cost USD `0.000913`
- `case_14` provider roles `text/vision/eval` as applicable; input tokens `7310`, output tokens `1619`, measured cost USD `0.002068`
- `case_15` provider roles `text/vision/eval` as applicable; input tokens `3490`, output tokens `644`, measured cost USD `0.000910`
- `case_16` provider roles `text/vision/eval` as applicable; input tokens `6989`, output tokens `1413`, measured cost USD `0.001896`
- `case_17` provider roles `text/vision/eval` as applicable; input tokens `6801`, output tokens `1159`, measured cost USD `0.001716`
- `case_18` provider roles `text/vision/eval` as applicable; input tokens `7012`, output tokens `1239`, measured cost USD `0.001795`
- `case_19` provider roles `text/vision/eval` as applicable; input tokens `3638`, output tokens `586`, measured cost USD `0.000897`
- `case_20` provider roles `text/vision/eval` as applicable; input tokens `7150`, output tokens `1025`, measured cost USD `0.001688`
- `case_21` provider roles `text/vision/eval` as applicable; input tokens `3411`, output tokens `513`, measured cost USD `0.000819`
- `case_22` provider roles `text/vision/eval` as applicable; input tokens `6846`, output tokens `1208`, measured cost USD `0.001752`
- `case_23` provider roles `text/vision/eval` as applicable; input tokens `7305`, output tokens `1188`, measured cost USD `0.001809`
- `case_24` provider roles `text/vision/eval` as applicable; input tokens `7104`, output tokens `1865`, measured cost USD `0.002185`
- `case_25` provider roles `text/vision/eval` as applicable; input tokens `6900`, output tokens `1560`, measured cost USD `0.001971`
- `case_26` provider roles `text/vision/eval` as applicable; input tokens `7567`, output tokens `2105`, measured cost USD `0.002398`
- `case_27` provider roles `text/vision/eval` as applicable; input tokens `3392`, output tokens `495`, measured cost USD `0.000806`
- `case_28` provider roles `text/vision/eval` as applicable; input tokens `3675`, output tokens `953`, measured cost USD `0.001123`
- `case_29` provider roles `text/vision/eval` as applicable; input tokens `6943`, output tokens `1210`, measured cost USD `0.001767`
- `case_30` provider roles `text/vision/eval` as applicable; input tokens `6912`, output tokens `1240`, measured cost USD `0.001781`
- `case_31` provider roles `text/vision/eval` as applicable; input tokens `7402`, output tokens `1131`, measured cost USD `0.001789`
- `case_32` provider roles `text/vision/eval` as applicable; input tokens `7233`, output tokens `1313`, measured cost USD `0.001873`
- `case_33` provider roles `text/vision/eval` as applicable; input tokens `7483`, output tokens `1199`, measured cost USD `0.001842`
- `case_34` provider roles `text/vision/eval` as applicable; input tokens `4415`, output tokens `794`, measured cost USD `0.001139`
- `case_35` provider roles `text/vision/eval` as applicable; input tokens `6990`, output tokens `1264`, measured cost USD `0.001807`
- `case_636` provider roles `text/vision/eval` as applicable; input tokens `3847`, output tokens `581`, measured cost USD `0.000926`
- `case_637` provider roles `text/vision/eval` as applicable; input tokens `7548`, output tokens `1467`, measured cost USD `0.002012`

Failed attempts remain represented in the case checkpoints and are counted in the retry/error fields above. No token count or cost was inferred for records where the provider returned no usage metadata.
