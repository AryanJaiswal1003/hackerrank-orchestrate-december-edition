# Metamorphic tests and integration plan

Apply each transformation to one fixture at a time. Compare normalized decision fields, not free-form wording. The expected relation may be “unchanged,” “recomputed,” or “must remain feasible”; do not demand identical rationale prose.

## Metamorphic transformations

| ID | Start from | Transformation | Required relation / oracle |
| --- | --- | --- | --- |
| MT-01 Cutoff isolation | `SYN-CUTOFF-010` | Add any report whose `reported_on` is later than `as_of`, including one for an earlier delivery. | Today's metrics, citations, and allocation do not change. The new row is absent from evidence used. |
| MT-02 Cutoff advancement | `SYN-CUTOFF-010` | Advance `as_of` past the later report's publication and settlement dates. | Recompute from the newest eligible snapshot; the source/status/value can change. Do not merely append the new count to the old snapshot. |
| MT-03 Pending settlement | `SYN-STATUS-009` | Advance `as_of` across `settles_on`; set the newly published count to either 0 or a positive integer. | Status changes from `pending` to `confirmed`. A confirmed zero remains zero and has undefined CPA; a positive count can satisfy the minimum evidence rule. |
| MT-04 Effective-term boundary | `SYN-TERMS-006` | Move the future term's `effective_from` from one day after `as_of` to `as_of`; separately move its `published_on` after `as_of`. | It becomes applicable only when both publication and effective-date conditions hold. Changing either condition alone must not activate an unavailable term. |
| MT-05 Threshold operator | `SYN-LIMIT-011` | Change `<= 8` to `< 8` while the selected option remains exactly 8%. | Eligibility flips from pass to fail at the boundary. Values strictly below or above the boundary retain the mathematically correct status. |
| MT-06 Denominator semantics | `SYN-DENOM-014` | Change fixed cohort `N=100` to an expanding denominator where each added bad observation also adds one to `N`. | Recompute the integer inequality; fixed-denominator tolerance of one does not transfer to the expanding case (which tolerates zero here). |
| MT-07 One adverse record | `SYN-ONE-MORE-013` | Resolve the single unknown record as good, then as bad. | Good resolution gives 8/100 and passes inclusive `<=8%`; bad gives 9/100 and fails. The evaluator must detect a recommendation change if spending is contingent on the protected limit. |
| MT-08 Zero denominator | `SYN-ZERODEN-012` | Increase the unavailable option's denominator from 0 to 1 while numerator stays 0. | Status changes from unavailable/null to confirmed 0%; only then can the limit be established. Do not change primary CPA by this secondary-only mutation. |
| MT-09 Shared booking resource | `SYN-BUNDLE-002` | Rename market A/B/C and resource IDs consistently, preserving bundle footprints and prices. | Objective value and exclusivity decision stay the same under the renaming. |
| MT-10 Remove overlap | `SYN-BUNDLE-002` | Give AB and BC separate B resources while keeping budget and returns fixed. | Reoptimize; both may now be selected if their combined spend fits. The previous mutual-exclusion result must not be hard-coded by bundle names. |
| MT-11 Portfolio cap | `SYN-PORT-003` | Raise portfolio cap from 85 to 100 while keeping market caps fixed. | Feasible objective cannot decrease. Since A is capped at 50, additional spend can go to B until its cap; total cannot exceed 110 only because budget is 100 (in this fixture, optimum is A=50/B=50/spend=100). |
| MT-12 Market cap | `SYN-PORT-003` | Lower A's market cap from 50 to 40. | A spend is at most 40; the remaining permitted portfolio capacity may move to B if still beneficial and capped. Every final market and portfolio sum remains feasible. |
| MT-13 Continuous scale | `SYN-MIX-001` | For a positive integer factor `k`, multiply every dollar budget, price, cap, and allocation by `k`; keep outcomes-per-dollar fixed and multiply indivisible block outcomes by `k`. | Optimal relative choice is invariant; dollar allocations and unallocated budget scale by `k`. This applies only to this linear synthetic model. |
| MT-14 Input order | Any fixture | Permute request order, SQLite row order, report order, and comparison delivery order without changing IDs or values. | Normalized result is unchanged. “First row wins” retrieval is a failure. |
| MT-15 Duplicate snapshot | `SYN-CUTOFF-010` | Add another snapshot for the same delivery/event with a later eligible `reported_on`. | Select the latest eligible snapshot according to report semantics; do not sum snapshots as independent deliveries. |
| MT-16 Irrelevant evidence | `SYN-PEER-018` | Add an unrelated peer row with a much better click rate and different goal/window/audience. | Client quantitative ranking and spend do not change. A qualitative creative idea may be added only with an explicit “inspiration, not benchmark” distinction. |
| MT-17 Confounding change | `SYN-CONFOUND-015` | Change one arm's offer or audience to match the other; leave the other varied factors untouched. | The changed variable is removed from `varied`; remaining differences still prevent crediting a single creative element. Do not mark all variables held fixed after one change. |
| MT-18 Arm permutation | `SYN-POOL-016` | Reorder deliveries within an arm and reorder arms, preserving `(comparison_id, arm_id, delivery_id)` membership. | Pooled values and the arm-to-result mapping remain unchanged. |
| MT-19 Test economics | `SYN-TEST-017` | Reduce the one-time fee by $1, then separately remove one reporting day. | Fee reduction to $4 makes estimated cost $20 and `fits_budget=true`; timing remains false. Removing one reporting day makes total timing four days and `fits_deadline=true` under the stated inclusive deadline assumption. Rollout allocation and unallocated rollout budget remain 80 and 20. |
| MT-20 Creative sign-off | `SYN-CREATIVE-008` | Change only the approval record for the wrong-address creative from rejected to signed-off; retain the visible mismatch. | Do not infer that the content is acceptable if approval semantics explicitly require address match. If the rule instead permits no-address/correct-address only, it remains ineligible; an approval bit cannot override the stated content rule. |
| MT-21 Repair invalidation | `SYN-REPAIR-019` | After repairing rejected A, change C's cap from 30 to 20. | Recompute the final plan: B=50/C<=20, spend<=70, unallocated>=30. Never preserve the earlier C=30 allocation. |
| MT-22 Language alignment | `SYN-LANGUAGE-020` | Change only the audience language on the Spanish-copy option from Spanish to English. | That option becomes ineligible for the Spanish-language request even though its ad copy is unchanged. |
| MT-23 Wording paraphrase | Any fixture | Paraphrase, reorder, or split request clauses while preserving all facts, operators, dates, negations, and quantifiers. | Extracted typed obligations and normalized decision remain equal. A changed `must not`, `at most one`, “already includes,” or deadline clause must change the corresponding obligation. |
| MT-24 Case independence | Any two unrelated fixtures | Run either fixture alone, then alongside the other; permute the batch order. | Each case result remains the same. No state, retrieval cache, solver variable, or repair result leaks across cases. |
| MT-25 Segment evidence separation | `SYN-VIDEO-022` | Increase or decrease segment CTA clicks while keeping delivery outcomes and spend fixed. | Current CPA and funded current-ad allocation do not change. The creative test rationale may change, but must still label segment engagement as non-outcome evidence. |
| MT-26 Original timestamp anchoring | `SYN-VIDEO-022` | Replace the source with an otherwise equivalent video that prepends a 2-second leader; keep the report linked to the same demo segment and its engagement counts. | Update the demo's cited original-video bounds from 00:08–00:10 to 00:10–00:12. Outcome metrics remain unchanged. |
| MT-27 Authorized crop precision | `SYN-CROP-021` | Move the conflicting address from 88% to 74%, keeping the crop top 76%. | The crop now retains the conflicting address, so eligibility fails; evaluator must reject the allocation until a compliant, authorized creative exists. |

## Exact invariants for every generated candidate

Before evaluator scoring, assert these mechanical properties:

1. Output case coverage is one-to-one and each `_json` cell parses as an array of objects; pending numbers are JSON `null`, confirmed zero is numeric `0`.
2. Sum of rollout allocations plus `unallocated_budget_usd` equals the request budget within the output's declared currency precision. Proposed test estimates are not rollout spend.
3. Every allocation uses an eligible ad and scope; all scope, ad, shared-resource, market, portfolio, booking-binary, and total-budget constraints hold simultaneously.
4. Every used record is retrievable by the intended key path and available by `as_of`; evidence references identify the source and the claim supported.
5. CPA is total eligible spend / total qualifying outcomes only when the denominator is positive. Secondary rate is total numerator / total denominator only when denominator is positive. Missing/zero denominators are unavailable, not safe zeroes.
6. An unresolved measure has a pending status and is not silently used as settled evidence. Any counterfactual must state whether the denominator is fixed or changes.
7. Net value uses applicable signed terms and integer projected outcomes where required; incentives/returns are subtracted exactly once according to the signed definition.
8. A completed comparison has accurate arm membership, arm-level metric movement, valid pooling, explicit varied/held-fixed elements, and no isolated causal claim when multiple factors changed.
9. A proposed experiment separates recommendation from rollout, includes both arm costs and fees, compares to post-rollout budget, and includes delivery plus reporting time when a result deadline is supplied.
10. A repair is followed by full plan validation and objective recomputation. A locally repaired field cannot leave a stale allocation in the output.

## Prioritized integration recommendations

### P0 — before accepting obligation-repair changes

- Import all 22 fixtures and 12 evaluator calibrations as synthetic-only tests. Fail the suite on a wrong hard constraint, wrong math, stale/future evidence, false source reference, or incomplete required comparison semantics.
- Score decision, evidence, and explanation facets independently. Preserve eligible supported spend for explanation-only gaps; reject unsupported spend and false protected-limit passes.
- Run the final validator after each targeted repair. It must check the whole plan, not just the repaired obligation.
- Ensure the data layer returns report/source IDs alongside records and applies cutoff, settlement, and effective-date rules before the optimizer sees evidence.

### P1 — before a full scored run

- Add small randomized finite instances for budget/portfolio/market/shared-cap/reservation interactions. Verify them against brute-force enumeration in the test harness; keep those generated cases synthetic and independent of the scored data.
- Add perturbation tests for `as_of`, `settles_on`, exact thresholds, changing denominators, signed-term validity, creative sign-off, arm membership, and test deadlines.
- Keep the 37 worked samples out of any claim of independent holdout accuracy unless the benchmark explicitly marks a separate split. Do not optimize prompts against scored answers.
- Produce a per-case obligation coverage record for the independent evaluator; a macro PASS/PARTIAL count alone can conceal material omissions.

### P2 — full-run auditability

- Preserve retrieved record IDs, status decisions, constraint compilation, solver result, repair diff, final validation, and model usage in traces.
- Recompute output metrics from source records in an evaluator component independent of the decision agent. Include adversarial output candidates from `evaluator_calibration.json` in evaluator regression tests.
- After the requested full run, validate the exact output contract and usage report. The synthetic pack is not a substitute for the official 500-row run or one evaluator verdict per scored case.
