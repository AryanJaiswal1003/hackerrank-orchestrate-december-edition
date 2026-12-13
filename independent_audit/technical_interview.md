# Technical interview: 25 architecture questions

These questions test the reported design areas without assuming that any particular implementation is present or correct. A strong answer should explain evidence, invariants, failure handling, and trade-offs rather than naming tools alone.

1. **How would you decide whether to use a fixed agent graph or dynamically select tools for each request?**  
   *Strong answer:* Deterministic orchestration where task structure is known; dynamic routing only where evidence needs vary; explicit routing criteria; bounded retries; call/latency/cost budgets; traceable tool choice; fallbacks and reproducible run IDs.

2. **What belongs in a typed semantic contract for a natural-language budget request?**  
   *Strong answer:* Objective, metric/event definition, operator and limit, budget/date/cutoff, scopes, discrete options, positive/negative obligations, evidence needs, test requirements, source spans, confidence/status, and unresolved/N/A reason. Preserve provenance and distinguish unknown from false/zero.

3. **How do you prove an obligation was not silently dropped during extraction or repair?**  
   *Strong answer:* Stable obligation IDs mapped to request spans; a disposition ledger; every item maps to a constraint, evidence check, output field, valid N/A rule, or unresolved risk; coverage validation after repairs; independent annotation and disagreement review.

4. **How should multiple agents share evidence without drifting into contradictory facts?**  
   *Strong answer:* A versioned typed evidence store, immutable source IDs, temporal/status metadata, one canonical plan contract, explicit ownership/handoffs, conflict detection, and a final deterministic validator. Agent summaries should not replace raw source provenance.

5. **When is a tool call necessary, and how can you tell whether dynamic selection is real rather than a fixed replay?**  
   *Strong answer:* Tie tool need to unresolved facts (scope, performance, creative, comparison). Log candidate route, chosen tool, arguments/results, and rationale. Use synthetic canaries where changing the needed evidence changes the route, plus replay and ablation checks.

6. **How do you choose the correct historical report when `reported_on`, `settles_on`, delivery date, and signed-term effective dates differ?**  
   *Strong answer:* Apply `as_of` to report availability; settlement to measurement finality; delivery date to cohort membership; and effective interval to contract applicability. Select the latest eligible snapshot per delivery/event without summing snapshots; retain pending, partial, and unavailable states.

7. **How would you prevent superficially similar outcome names from being treated as equivalent?**  
   *Strong answer:* Model event semantics including attribution source/window, eligibility, deduplication unit, funnel stage, fulfillment/return/verification state, and measurement definition. Join using IDs and definitions, not display-name similarity.

8. **How do you represent confirmed zero, pending, unavailable, partial-window, and projected measurements?**  
   *Strong answer:* Explicit status enum plus nullable numeric field; `0` only for measured zero, `null` for unknown/undefined, settled-window logic, denominator checks, and propagation rules that prevent pending results from becoming confirmed inputs.

9. **Why is minimizing cost per outcome not the same optimization problem as maximizing outcomes or net value?**  
   *Strong answer:* Ratio objectives can be undefined at zero outcomes and may need fractional programming or candidate ranking; maximizing volume uses a different objective; net value needs signed contribution, costs and integer counts. Secondary limits are constraints, not weights.

10. **How would you combine continuous spend with all-or-nothing bookings in one allocation?**  
    *Strong answer:* Mixed-integer variables for reservation choices plus continuous allocation variables; shared budget and caps; binary price/fulfillment constraints; objective-specific returns; residual budget handling; exact feasibility and sensitivity checks.

11. **How do overlapping bundles change the model?**  
    *Strong answer:* Map bundle footprints to shared inventory/resource constraints; encode mutually exclusive booking resources and bundle-level minimums; avoid treating market rows as independent capacity; verify disaggregated output sums to each quote.

12. **How do portfolio, campaign, market, scope, and ad caps interact?**  
    *Strong answer:* Build a hierarchy of constraints over the same decision variables; distinguish nested from overlapping caps; use effective-dated limits; enforce eligibility before optimization; validate each aggregate after repair and serialization.

13. **How do signed contribution terms and incentives affect net-value calculations?**  
    *Strong answer:* Resolve the applicable signed term by publication/effective date and product/ad; use the exact term definition; floor projected whole outcomes when required; subtract spend and only costs not already netted from the signed contribution; handle returns/cancellations and negative options.

14. **How do you calculate the maximum additional failures compatible with a protected-rate threshold?**  
    *Strong answer:* Write the inequality using integer numerator and the stated denominator rule. For fixed N, `x+k <= floor(L*N)` for an inclusive limit; for growing denominators solve `(x+k)/(n+k) <= L`. Treat zero/unknown denominators as unavailable and respect strict vs inclusive operators.

15. **When can several deliveries in an experiment arm be pooled?**  
    *Strong answer:* Same qualifying event and compatible attribution/window/assignment/cohort definitions; verify recorded arm membership; sum spend/outcomes and numerators/denominators before ratios; list component deliveries; do not infer isolated causality from confounds.

16. **How should video-segment metrics influence a recommendation?**  
    *Strong answer:* Inspect frames/audio at source-linked original timestamps; use retention/CTA engagement to formulate a test; do not substitute engagement for the campaign's qualifying outcome; cite bounds and preserve the media-to-report mapping.

17. **How do you separate creative eligibility from creative performance?**  
    *Strong answer:* Hard production/legal/audience constraints define feasibility. Actual asset and sign-off decide eligibility; performance ranks only feasible options. A recommendation must cite the visible detail or copy line and must not invent unapproved edits.

18. **What makes an evaluator independent of the agent it judges?**  
    *Strong answer:* Recompute from raw reports and IDs; separate version/prompt and ideally process; blind reference labels; deterministic checks for arithmetic and constraints; calibrated semantic judge for residual narrative claims; record evidence and facet-level verdicts.

19. **How would you detect a semantic evaluator that passes polished but wrong answers?**  
    *Strong answer:* Minimal-pair mutations for values, operators, dates, IDs, arms, and negation; keyword-rich false rationale; correct paraphrases; valid-but-irrelevant citations; confusion/false-acceptance analysis and adjudication.

20. **What is a safe targeted obligation repair algorithm?**  
    *Strong answer:* Identify unresolved obligation and source; propose a constrained patch; rerun extraction/evidence checks; recompile and reoptimize the whole plan or prove unaffected variables; enforce budgets/caps/eligibility; preserve before/after trace; stop after bounded attempts.

21. **How do you prevent repairs from invalidating earlier allocations?**  
    *Strong answer:* Treat repair as a transaction against a versioned plan; invalidate dependent constraints; recompute shared resource usage and objective; run global feasibility and evidence validation before commit; discard repair if it cannot satisfy the full contract.

22. **What can GEPA prompt optimization improve here, and what must it not be trusted to prove?**  
    *Strong answer:* It may improve extraction/decision instructions against a defined objective, but cannot prove arithmetic, feasibility, evidence truth, or generalization. Prevent worked/scored-answer leakage; use blind grouped holdouts, frozen evaluator, regression gates, and report trade-offs.

23. **How would you detect case-ID hardcoding or a deterministic baseline masquerading as agent-backed execution?**  
    *Strong answer:* Inspect source/config for case branches; replay permuted IDs with equivalent facts; mutate synthetic wording/numbers; trace actual model response IDs, tool routes, retrieval, and output lineage. Deterministic output is acceptable only when the claimed agent stages are independently evidenced.

24. **How would you test generalization beyond the 37 worked examples?**  
    *Strong answer:* Separate training/tuning from blind evaluation; split by campaign and prompt template to avoid paraphrase leakage; add synthetic combinations, boundary mutations, and unseen obligation conjunctions; publish per-family errors and uncertainty rather than only aggregate accuracy.

25. **How would you reduce runtime cost without degrading evidence quality or auditability?**  
    *Strong answer:* Batch compatible requests, cache by full input/evidence/prompt/model version, use deterministic retrieval and arithmetic, reserve multimodal/model calls for decision-relevant uncertainties, cap retries, account for evaluator/repair calls, and report measured token/cost/quality trade-offs. Explain which checks remain independent.
