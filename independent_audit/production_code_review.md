# Production code review

## Scope and method

Reviewed the attached `code.zip` after extracting it to `/tmp/hackerrank-production-audit-release` with ZIP backslashes normalized. The supplied release files were not changed. The workspace challenge dataset was read-only. Findings below refer to paths and line numbers inside that extracted release. Synthetic executions were limited to small cases and pure helper functions; no inference request or second 500-case run was made.

The attached `output.csv` is byte-identical to the run copy in `traces/scored/agent-release-20261213/output.csv` (SHA-256 `6dae03f8bcb71e494d2a313e9255b7b953ccaa92922976900071063e2aa93e5d`). Each of its 500 rows also matches every corresponding checkpoint `plan` cell exactly. The archive’s manifest request hash matches the workspace request file when serialized with Windows CRLF; all 500 embedded request objects match the workspace rows after blank CSV cells are normalized to null. These checks establish artifact consistency, not provider-side authenticity.

## Execution map

| Stage | Implementation | What actually happens |
| --- | --- | --- |
| Interpretation | `agent/interpret.py:20–61` | A structured model call creates obligations and semantic constraints from the request and question. |
| Completeness check | `agent/interpret.py:64–86`; `agent/graph.py:70–78,197–201` | A second model role checks for omissions. A nonempty gap causes one re-interpretation pass, then routing continues. |
| Routing | `agent/route.py:18–32`; `agent/graph.py:173–194` | Deterministic LangGraph transitions select a fixed tool order from the model-produced obligation types. The model does not choose each tool at runtime. |
| Retrieval | `agent/graph.py:80–83`; `planning/baseline.py:84–121`; `data_access/archive.py:265–370` | Read-only SQLite queries retrieve case scopes, deliveries, latest visible outcomes, secondary metrics and limits. The graph’s `retrieve` node just calls `build_placements`; it does not retrieve the campaign brief. |
| Media | `agent/media.py:16–43,46–107`; `agent/graph.py:305–319` | Actual image/video files can be opened and sent to the vision model; video inspection uses a single selected frame. At most two existing media assets are inspected. |
| Experiments | `agent/experiments.py:16–53,56–83,86–165` | Completed arms and video segment rates are calculated deterministically. Proposed experiments are assembled from request wording using fixed templates and regex price extraction. |
| Baseline metrics and allocation | `planning/baseline.py:84–217,220–374`; `optimization/continuous.py:55–92` | Deterministic aggregation and a greedy linear allocator handle total budget, placement caps and scope caps for a continuous linear objective. |
| Constraint compilation | `agent/constraint_compiler.py:8–92`; `agent/graph.py:217–280` | Only sourced fixed bookings, mutual exclusion and no-rollout constraints affect solver mode. Positive budget otherwise returns the baseline plan. |
| Discrete reservations | `planning/exclusive.py:30–78`; `optimization/discrete.py:14–57` | Signed prices are read only in exclusive mode; the implementation chooses one block globally. |
| Counterfactuals | `computation/counterfactual.py:13–127,128–182` | Fixed-denominator count changes and one-outcome reversals are produced by deterministic formulae and lexical triggers. |
| Evaluation | `evaluation/structural.py:23–106`; `evaluation/completion.py:152–201`; `evaluation/obligation_verifier.py:234–371`; `evaluation/full_verdict.py:65–150` | Structural checks recalculate metrics and budget/eligibility invariants. Obligation checks combine source-code predicates and phrase checks; verdict aggregation trusts model-generated obligation coverage and `required` flags. |
| Repair | `evaluation/synthesis.py:15–54,96–324`; `evaluation/completion.py:222–236`; `agent/graph.py:162–171` | Repair is deterministic template synthesis, not another LLM call. It can patch rationale, comparisons and creative text but not allocations, metrics or evidence references. Evaluation runs again afterward. |
| Serialization/accounting | `planning/baseline.py:377–416`; `evaluation/run_agent_batch.py:41–90,117–123,265–408`; `evaluation/usage.py:9–68` | The batch writer serializes checkpoint plans into the CSV, retains per-case traces, and totals call/token metadata. |

The architecture is genuinely model-backed for obligation interpretation, completeness review, signed-term extraction in the discrete path, constraint-effect review and vision descriptions. Retrieval, metric arithmetic, allocation, comparison arithmetic, output verification and repair are deterministic. Tool order and solver selection are also deterministic once the contract exists.

## Confirmed implementation defects

### PC-01 — Mixed continuous and discrete choices are not optimized together

- **Severity:** Critical.
- **Source:** `agent/graph.py:217–280`; `planning/baseline.py:325–357`; `planning/exclusive.py:30–78`; `optimization/discrete.py:31–47`.
- **Reproduction:** Use the independent `SYN-MIX-001` fixture: budget $100; a continuous option at 0.1 outcomes per dollar; an indivisible $60 booking yielding 10 outcomes. The booking does not exclude the continuous option.
- **Expected:** Buy the block for $60 and put the remaining $40 into the continuous option, yielding 14 outcomes, subject to the shared $100 cap.
- **Actual:** Any accepted indivisible constraint switches the whole request to `exclusive_block`; that branch replaces all baseline allocations with at most one block and leaves the remaining $40 unused.
- **Root cause:** Solver mode is mutually exclusive rather than a single model containing continuous variables, binary booking variables and shared constraints.
- **Correction:** Compile all decision types into one MILP or equivalent exact mixed solver; preserve shared budget and eligibility constraints across every option.
- **Regression:** `SYN-MIX-001`, plus a case where the best decision is a block plus a partial continuous allocation and a metamorphic test that changes only the continuous marginal rate.

### PC-02 — Portfolio caps and booking-bundle resources are outside the compiled model

- **Severity:** Critical for a request containing these constraints.
- **Source:** `schemas/contract.py:26–41` defines `PORTFOLIO`, but `agent/graph.py:220–231` discards it. `planning/baseline.py:325–347` supplies only per-scope caps and a total budget. `evaluation/structural.py:60–71` checks scope and ad caps only. The `Placement` representation in `planning/baseline.py:42–56` has no bundle or shared-resource identity.
- **Reproduction:** `SYN-PORT-003`: budget $100, portfolio cap $85, market A cap $50/rate .2 and B cap $60/rate .1. Also use `SYN-BUNDLE-002` and change the two bundles so they do not overlap, with budget sufficient for both.
- **Expected:** Allocate A=$50 and B=$35 under the portfolio cap. For bundles, select every mutually compatible affordable bundle and reject combinations sharing a scarce slot.
- **Actual:** The continuous planner can spend up to the request budget because it receives no portfolio cap. The discrete planner cannot express bundle members/resource conflicts and returns only one block even when multiple independent bookings are jointly feasible.
- **Root cause:** The semantic schema is broader than the deterministic compiler, placement representation, solver variables and verifier.
- **Correction:** Retain scope, market, portfolio, bundle and resource constraints as typed solver inputs; validate the same constraints independently after allocation.
- **Regression:** Portfolio-plus-market cap fixture; overlapping AB/BC and independent AB/CD bundle cases; verify both feasibility and objective value by exhaustive enumeration on small bundles.

### PC-03 — Discrete cost-per-outcome selects by outcome count, not cost per outcome

- **Severity:** High.
- **Source:** `optimization/discrete.py:42–46` handles `cost_per_outcome` in the same branch as maximum outcomes and maximizes `projected_outcomes`.
- **Reproduction:** Call `choose_exclusive_block` with A = $100 and 10 outcomes, B = $50 and 6 outcomes, objective `cost_per_outcome`.
- **Expected:** Choose B: CPA $8.33 versus A’s $10.
- **Actual:** It chooses A because 10 projected outcomes exceeds 6.
- **Root cause:** The objective is treated as an absolute count objective for indivisible options.
- **Correction:** Encode the request objective explicitly. For CPA, compare the supported ratio or an equivalent exact fractional objective with the correct eligibility and budget semantics.
- **Regression:** Assert the preferred block by independently enumerated ratio, including ties, zero outcomes and a block that leaves budget unused.

### PC-04 — Signed net terms in continuous-mode requests are ignored, yet omitted obligations can still PASS

- **Severity:** Critical.
- **Source:** `agent/graph.py:220–241,242–280` only reads signed terms inside the `exclusive_block` branch. `planning/baseline.py:220–254` requires `request.outcome_value_usd` for net-value marginals. `evaluation/completion.py:152–175` marks every `category == "constraint"` gap `required=False`; `evaluation/full_verdict.py:43–49,79–100` trusts the required obligation list.
- **Reproduction:** Supplied PASS trace `case_36` asks to maximize net contribution and includes published/effective signed per-unit values ($22 and $25), while request `outcome_value_usd` is null. The trace has no `signed_terms` call, no allocation, and rationale `Unresolved: net_value_missing_unit_value`; its contract has no `resolve_financial_terms` obligation, but overall verdict is PASS. Synthetic equivalent: net-value request with signed terms only in the question and no `outcome_value_usd` column.
- **Expected:** Retrieve and validate the applicable signed terms, calculate net contribution for each eligible option and explain any remaining unknown. If the required terms cannot be verified, keep spend unallocated and report a material unresolved obligation, not PASS.
- **Actual:** The base planner cannot score an option, no financial-term call occurs in continuous mode, and the final verifier never tests that the question’s financial request was covered.
- **Root cause:** Financial-term retrieval is coupled to a particular solver mode, while obligation coverage and materiality are model-controlled.
- **Correction:** Route financial-term retrieval from the financial obligation regardless of solver mode. Independently require coverage for material financial constraints and reject silent omission.
- **Regression:** Signed terms supplied in question, brief, and effective-dated limit record across continuous and discrete modes; test missing or conflicting terms and require non-PASS when material.

### PC-05 — Incentives can be deducted twice from signed net contribution

- **Severity:** High.
- **Source:** `planning/exclusive.py:57–65` always subtracts `request.incentive_cost_usd` from `SignedTerm.unit_contribution_usd`; `schemas/contract.py:100–109` stores no flag describing whether the quoted contribution already includes incentives.
- **Reproduction:** `SYN-INCENTIVE-007`: four outcomes, signed contribution $15 already net of a $3 incentive, reservation $50. Compare the production helper `net_value_of_block(4,15,3,50)` with the fixture’s stated definition.
- **Expected:** $10 net value (`4 × $15 - $50`) and book the positive block.
- **Actual:** The helper returns -$2 (`4 × ($15-$3) - $50`) and rejects a positive block.
- **Root cause:** Arithmetic applies an unconditional incentive deduction without representing term inclusions or provenance.
- **Correction:** Make contribution basis explicit in a typed term (gross/net and included-cost flags); subtract only costs not already reflected.
- **Regression:** Included, excluded, ambiguous and conflicting incentive terms; assert decision and arithmetic from source-backed basis.

### PC-06 — Creative eligibility is not part of allocation validation

- **Severity:** Critical when the request makes approval conditional on asset content or CTA.
- **Source:** `evaluation/structural.py:32–40,60–71,72–105` checks scope eligibility, secondary metrics and spend caps, but not ad catalog CTA or content-dependent ad limits. `evaluation/obligation_verifier.py:246–269` verifies eligibility using structural PASS plus any evidence reference. `agent/media.py:46–107` creates descriptions but does not compare them with signed placement conditions.
- **Reproduction:** PASS trace `case_103` asks to check the current sign-off against artwork and CTA. Its allocated `ad_54` has catalog CTA `Learn More` (`ads.sqlite`) while its effective placement limit `ad-limit_647` requires destination CTA `Request a demo` and artwork explicitly using provider and model as tracing dimensions. The trace’s visual description says “See spend by team, project or key where available,” contains no provider/model dimension claim, and the evaluator still marks eligibility and creative inspection verified. A second supplied candidate `ad_55` has CTA `Request a demo`.
- **Expected:** Reject `ad_54` unless the required creative and CTA changes are confirmed; only fund an option whose exact asset, CTA, scope and applicable sign-off jointly satisfy the condition.
- **Actual:** $130 is assigned to `ad_54`; overall verdict is PASS.
- **Root cause:** Creative inspection is descriptive and not linked to ad/scope eligibility predicates; the structural evaluator treats a scope-level flag as sufficient.
- **Correction:** Parse signed creative conditions into typed predicates over the catalog CTA and inspected media; bind evidence and approval to the exact `(ad, scope, asset version)` and make allocation validation enforce them.
- **Regression:** Test correct CTA/wrong artwork, correct artwork/wrong CTA, approval that conflicts with visible media, and content that is ambiguous. An unrelated media observation must not satisfy the selected ad’s condition.

### PC-07 — Numeric measurements with a future settle date are classified as confirmed

- **Severity:** High; the implementation is wrong for a valid state even though no such numeric/future-settlement rows appeared in this supplied dataset.
- **Source:** `computation/status.py:25–32`; callers in `planning/baseline.py:144–168` and `evaluation/structural.py:79–105` do not pass `as_of` into status classification. The output guide defines confirmed as settled by cutoff (`dataset/output_json.md:17–25`).
- **Reproduction:** `status_from_measure(visible=True, measure=1, settles_on="2026-05-11")` returns `confirmed`, including when the decision cutoff is 2026-05-10.
- **Expected:** Mark the record pending until its settlement date is on or before the cutoff, or follow an explicit source status that establishes settlement.
- **Actual:** Any visible numeric count is immediately confirmed; the settlement date is ignored.
- **Root cause:** Status API lacks the cutoff and treats non-null count as sufficient maturity.
- **Correction:** Pass the request cutoff to status classification and define precedence for numeric values with future settlement dates.
- **Regression:** Numeric/future settle, null/future settle, numeric/no settle, and publication-after-cutoff cases for both primary and secondary metrics. The supplied dataset had 0 numeric outcome rows settling after their case cutoff; 32 null/future rows remained pending.

### PC-08 — Discrete allocations retain an obsolete baseline rationale and pass anyway

- **Severity:** High; the serialized plan contradicts itself and a PASS is false.
- **Source:** `agent/graph.py:257–262` replaces allocations and unallocated budget on `base.model_copy()` but leaves `base.rationale`. `evaluation/obligation_verifier.py:255–265` only looks for a word matching “unallocated/remaining/left/reserve/not spend” when money remains.
- **Reproduction:** PASS trace `case_197`: output allocation is one $142 block and unallocated budget is $13. Rationale says “Allocated 155 USD to 2 placements … Unallocated 0 USD.” Independent verifier result is verified and overall is PASS. This case’s signed quotes are $69 and $142, with projected whole outcomes 20 and 32 respectively.
- **Expected:** Rationale says one $142 block was selected, $13 remains, and why the other alternative was not selected; numeric statements must match serialized output.
- **Actual:** Baseline rationale is preserved and passes because it contains “Unallocated”.
- **Root cause:** Plan mutation updates numeric fields only; evaluator performs a keyword check instead of cross-field reconciliation.
- **Correction:** Rebuild rationale from the final post-solver plan and check all numerical statements against serialized fields.
- **Regression:** Exclusive block with leftover funds; check exact allocation count, total spend and unallocated figures in the rationale. Also test a continuous plan that leaves budget due caps.

### PC-09 — Counterfactuals assume a fixed denominator and are produced for unrelated “additional spend” requests

- **Severity:** High for decision-critical counterfactual requests; medium for irrelevant extra calculations.
- **Source:** `computation/counterfactual.py:13–18,29–50,75–120,123–182`; `evaluation/obligation_verifier.py:292–304` accepts any calculation whose operation contains `counterfactual`.
- **Reproduction:** `SYN-DENOM-014` requires fixed and growing-denominator results. The production formulas only increment numerator or solve a fixed-denominator numerator limit. `case_468` asks which additional *spend* is usable, but the broad `additional` regex creates a one-additional-secondary-event calculation, and the verifier marks `run_counterfactual` verified.
- **Expected:** Use the scenario’s specified denominator rule; do not infer an extra adverse measurement from “additional spend.” Require a calculation for the exact requested scenario and explain it as hypothetical.
- **Actual:** Fixed-denominator arithmetic is used; unrelated net-value reversals and “one more event” calculations can satisfy the obligation by operation name alone.
- **Root cause:** Lexical triggers are too broad and calculation records are not tied to obligation parameters or independently recomputed by the verifier.
- **Correction:** Interpret numerator/denominator changes as typed inputs, calculate from them deterministically, and bind verifier checks to the obligation’s requested event, counts, operator and threshold.
- **Regression:** Fixed versus growing denominator; changing numerator and denominator jointly; “additional budget” must not trigger adverse-event math; fabricated calculation IDs/results must fail.

### PC-10 — Campaign briefs are not on the production retrieval path

- **Severity:** High where a brief supplies a deadline, target, eligibility condition or campaign-specific metric definition.
- **Source:** `data_access/archive.py:218–234` implements `brief_text`, but `rg` over the release finds no production caller. `agent/graph.py:80–83` labels `build_placements` as retrieval; `agent/interpret.py:20–61` receives only the request and question.
- **Reproduction:** Supply a brief that adds a deadline or qualifying-population condition absent from the request columns; run one case through `build_agent`. No brief text or brief source ID appears in the contract, state or prompt.
- **Expected:** Retrieve and cite the brief associated by campaign ID and apply its material conditions.
- **Actual:** The only queried campaign evidence is scopes, deliveries, outcome/secondary reports and limits; no brief is loaded.
- **Root cause:** Retrieval was implemented for metric records but not for a required source type.
- **Correction:** Add brief retrieval to the evidence packet, retain its exact source reference, and independently check every brief-derived constraint.
- **Regression:** Brief-only deadline, metric definition, and audience constraint fixtures; alter the brief while keeping request columns fixed and ensure the decision or unresolved explanation changes.

### PC-11 — Targeted repair cannot change a decision whose feasibility changed

- **Severity:** High when newly found evidence or a repaired creative condition changes eligibility.
- **Source:** `evaluation/completion.py:37–58,222–236`; `agent/graph.py:162–171,207–214`; `evaluation/structural.py:23–106`.
- **Reproduction:** `SYN-REPAIR-019`: initial spend includes a $50 placement later found disallowed by creative approval; only $30 capacity is available on an alternative. A completion patch can modify creative/comparison/rationale fields but cannot update allocations or rerun optimization. The structural verifier does not check the creative condition that changed feasibility.
- **Expected:** Remove the disallowed spend, re-optimize all remaining options, recheck all constraints and leave the actual remaining $20 unallocated.
- **Actual:** Repair preserves allocations and metrics; re-evaluation can only recheck encoded scope, ad-cap and secondary rules, not the creative condition.
- **Root cause:** Repairability is limited to narrative fields and does not route changed decision constraints back through the compiler/solver.
- **Correction:** Treat any new decision-critical constraint as a plan invalidation: recompile, reoptimize and rerun every independent feasibility and optimality check.
- **Regression:** `SYN-REPAIR-019`, plus a repair that changes only evidence but not eligibility and must preserve the same optimum.

## Additional brittle paths

- Mode selection depends on exact quoted substrings and a short marker list (`agent/constraint_compiler.py:8–42`). Equivalent language such as “reserve in $70 increments” is not a supported fixed-booking marker.
- Any accepted indivisible constraint sets one global `exclusive_block` mode (`agent/constraint_compiler.py:56–64`); entity-level scope of a constraint is not retained by the solver.
- Media inspection selects the first two eligible placements and, for video, the segment with the largest raw CTA click count (`agent/graph.py:305–319`; `agent/media.py:16–43`). This can select media unrelated to the chosen allocation or requested comparison. Audio is not inspected in the production media path.
- `CampaignArchive.deliveries_for_scopes` has no `as_of` parameter (`data_access/archive.py:275–286`). No future-dated delivery rows were present relative to the supplied 500 cutoffs, so this is an untriggered temporal risk rather than an observed sample error.

