# Evaluator false-positive report

## Verdict

The evaluator is not a reliable independent correctness oracle. It can assign PASS after substantive requirements are omitted, after unsupported evidence references are supplied, and after a feasible but suboptimal or content-ineligible allocation. Its checks are useful for CSV structure, budget reconciliation, scope eligibility, metric recomputation and basic required-field presence; they do not establish complete request coverage, relevance of evidence, numerical explanation integrity, creative approval, or allocation optimality.

The built-in calibration script returned 6/6 as expected, but it does not cover the defects below. In particular, `evaluation/calibration.py:25–31` hardcodes `historical_without_experiment` as `actual: True` instead of exercising a verifier. I also called the release’s pure `verify_obligation` functions with synthetic states; no production source was modified.

## Executed false-positive calibrations

| Synthetic candidate | Expected | Actual | Why it passes |
| --- | --- | --- | --- |
| Historical comparison has no comparison row, two arbitrary metric objects, a generic “A is better because evidence” rationale and an unrelated evidence ID | Fail | **Verified** | `_historical_complete` checks only two metrics, any reference and shallow rationale signals (`evaluation/obligation_verifier.py:129–142`). |
| Completed comparison has no source experiment; output uses fabricated ID, invented arms and unsupported “B wins” finding | Fail | **Verified** | With no recorded source IDs, the validator only checks nonempty ID, arm shape, changed/fixed lists and finding (`evaluation/comparison_taxonomy.py:105–140`; `evaluation/obligation_verifier.py:203–231`). |
| Real comparison ID but output arm names differ from the recorded arms and finding says “B wins” | Fail | **Verified** | The source-ID subset check does not compare output arms or finding with source assignments (`evaluation/obligation_verifier.py:218–231`). |
| Financial obligation, one `signed_terms` call record, and an unrelated evidence reference; no extracted term or financial arithmetic | Fail | **Verified** | Financial verification only checks for a call purpose and any evidence reference (`evaluation/obligation_verifier.py:283–290`). |
| Creative observation belongs to another ad; recommendation makes an unsupported claim about a different ad but cites the observation’s path | Fail | **Verified** | Creative verification does not bind the output ad ID or claim to the inspected observation’s content (`evaluation/obligation_verifier.py:97–119`). |
| Zero allocations, all $100 left unallocated, arbitrary reference, and rationale containing “unallocated” | Fail if viable options exist | **Verified** | Allocation verification delegates to structural feasibility and a one-word rationale test; it does not prove that abstention is justified or check the feasible-set optimum (`evaluation/obligation_verifier.py:245–269`). |

These are real false positives of the shipped verifier functions, not only theoretical risks. Independent reproduction can be made by constructing the listed state dictionaries and calling `verify_obligation(item, state, {"passed": True, "failures": []}, ())`.

## Reported PASS sample

The sample is stratified over creative eligibility, signed financial terms, discrete allocation, proposed tests, historical comparison, and counterfactuals. It is not a replacement answer set.

| Trace | Independent observation | Release verdict issue |
| --- | --- | --- |
| `case_103` — creative/eligibility | The question asks to reconcile sign-off with artwork and CTA. The selected `ad_54` catalog CTA is `Learn More`; current effective limit `ad-limit_647` requires `Request a demo` and provider/model as artwork dimensions. The inspected image description does not establish those required dimensions. | $130 is allocated to `ad_54`; creative and eligibility obligations are verified; overall is PASS. Structural verification checks scope and secondary metric, not these ad-specific conditions. This is a decision-critical false positive. |
| `case_36` — financial terms | Question gives effective signed contributions of $22 and $25 and asks for net contribution. Request `outcome_value_usd` is null. There is no signed-term call, no financial-term obligation, no allocation, and rationale says `net_value_missing_unit_value`. | Overall PASS. The financial requirement is omitted from the contract; the completion path does not require omitted financial obligations. This is an unjustified non-allocation/coverage false positive. |
| `case_197` — discrete reservation | Output selects one $142 booking and leaves $13. | Overall PASS while rationale claims $155 was allocated to two placements and $0 remains. Rationale consistency is checked only by keyword. |
| `case_113` — historical comparison/test | Allocations include `ad_58` at `scope_311` and `ad_61` at `scope_312`. The synthesized observational comparison instead compares `ad_58` and `ad_61` both at `scope_311`; the latter’s comparison row says its protected rate fails. | Comparison obligation is verified, without checking that compared arms support the allocated cross-market decision. The test proposal also passes from typed fields and metric-name strings, not a substantive control-design check. |
| `case_142` — benchmark/uncertainty | The rationale makes a primary-metric comparison from the first two metrics and then adds a stock “creative edit remains proposed” clause, though the request asks whether a past report is a usable benchmark. | Overall PASS and uncertainty verified. The clause does not answer benchmark comparability, audience or measurement-window compatibility. |
| `case_468` — counterfactual | Request asks which additional spend is usable. Broad `additional` matching generates “one additional secondary event” calculations and generic one-outcome reversals. | `run_counterfactual` is verified because any calculation operation containing `counterfactual` exists, despite no requested one-event scenario. |

These examples show why PASS counts are not equivalent to independently established correctness. The sample includes observed errors in the final output, not just tests crafted to expose possible weaknesses.

## Waivers and semantic matching risks

1. The model supplies the obligation list and each obligation’s `required` flag (`schemas/contract.py:43–60,76–85`). `audit_completion` trusts that flag and automatically marks any `category == "constraint"` gap not required (`evaluation/completion.py:152–175`). The verdict then filters by `required` (`evaluation/full_verdict.py:43–49,79–100`). This permits omission or misclassification to remove material requirements from PASS accounting.
2. `explanation_is_substantive` accepts four normalized words plus a single answer signal, or even an evidence reference (`evaluation/semantic.py:33–43`). `source_condition_is_addressed` checks only the first matching generic term group (`:46–62`). These tests measure lexical presence, not whether the requested fact or condition was answered.
3. `retrieve_evidence` accepts any serialized source ID (`evaluation/obligation_verifier.py:272–275`); historical comparison accepts any nonempty evidence list. Neither resolves the ID nor checks that it supports the claim.
4. `run_counterfactual` checks existence of a named operation only (`evaluation/obligation_verifier.py:292–304`). It does not recompute input/output consistency or match the scenario requested.
5. Overall PASS means only “no required obligation remains unresolved and structural checks pass” (`evaluation/full_verdict.py:79–100`). No independent objective-value comparison exists.

## False negatives and unresolved obligations

The 135 raw unresolved statuses include 16 rows whose `required` field is false; 119 are counted as required unresolved in `completion_audit.missing_content`. The trace’s category totals therefore overstate material unresolved obligations unless required status is shown alongside them.

Representative required unresolved causes from the archived traces:

- **Comparison (64 required):** 33 are only “rationale does not state the comparison implication”; 29 say “completed experiment lacks recorded comparison ID”; 2 video requests need at least two segment calculations. In `case_100`, a sentence about a *proposed* creative comparison is routed to a completed-comparison validator because the obligation type is `analyze_comparison`; the candidate correctly has no completed comparison ID. This is a taxonomy/obligation mapping false negative. Other cases need actual missing rationale or source IDs and should remain partial until fixed.
- **Uncertainty (40 required):** every failure uses the same reason “rationale lacks an evidence-backed uncertainty condition.” The source asks often concern deadline, comparability, approval or changing constraints that do not fit `source_condition_is_addressed`’s four generic groups. Repair templates do not cover every condition.
- **Creative (5):** traces have no observation and no recommendation, yet repair cannot create a grounded asset observation. This is an actual missing tool/evidence path, not merely an evaluator strictness issue.
- **Proposed experiments (3):** one priced/time-bound request lacks estimated cost, remaining budget and deadline feasibility; two are rejected because video classification takes precedence over proposed-test structure or because `fits_deadline` is unresolved. Keep unresolved outcomes when duration evidence is genuinely absent, but distinguish “unknown timing” from an omitted required estimate.
- **Financial (2):** both lack the signed-terms tool call. The tool is only called for `exclusive_block`, while the obligation may be extracted under continuous mode.
- **Requirement gaps (4):** missed booking-deadline/timestamp or minimum confirmed-outcome conditions; deterministic synthesis has no specific correction for them.
- **Counterfactual (1):** no matching calculation exists; this should remain unresolved rather than be waived.

## Evaluator corrections, in order

1. Add an independent obligation-coverage audit against request and brief text. Do not use the same model output’s `required` flag to decide which obligations count.
2. Bind every evidence reference to a retrieved row, exact claim, case/scope/ad, publication cutoff and calculation inputs.
3. Recompute numerical claims and rationale values from the final serialized plan. Verify actual arms against source experiment assignments and validate claim direction against source metrics.
4. Make creative eligibility a decision-critical, asset-specific check. A tool observation is not evidence that the recommendation follows from that observation.
5. Verify allocation feasibility and objective optimality independently for each supported problem class. Structural feasibility alone must not produce an allocation-quality PASS.
6. Keep explanation completeness separate from decision correctness: a correct feasible plan with an incomplete narrative can be PARTIAL, while a prohibited allocation, false metric or invalid reservation is FAIL. Missing narrative alone must not force zero spend.

