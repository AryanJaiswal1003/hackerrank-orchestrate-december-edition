# Solver verification

## Independent checks performed

The supplied `independent_audit/synthetic_fixtures.json` was used as the scenario source. Small pure-function tests ran against the release code; no 500-case solve was run. A cent-grid exhaustive oracle was compared to both production continuous implementations. The environment originally lacked Python dependencies; they were installed into `/tmp/production-audit-venv`, not the release or repository.

### Continuous linear allocation

For two candidates, budget $1.00, candidate A at 3/2 value per dollar capped at $0.60 with a $0.50 scope cap, and candidate B at 1/2 value per dollar capped at $0.90, the production greedy allocator and SciPy `linprog` both returned A=$0.50, B=$0.50. Independent enumeration of all integer-cent allocations returned the same optimum, objective value 100 in half-value-cent units.

This validates only the implemented feasible region: positive linear marginals, total budget, one cap per scope, one cap per candidate, and cent rounding (`optimization/continuous.py:55–92,95–133`). It does not establish support for portfolio caps, cross-market bundles, or mixed binary/continuous decisions.

## Confirmed mathematical defects

### SV-01 — CPA objective is wrong for discrete blocks

- **Severity:** High.
- **Source:** `optimization/discrete.py:31–47`.
- **Reproduction:** A=$100/10 outcomes; B=$50/6 outcomes; run `choose_exclusive_block(..., objective="cost_per_outcome")`.
- **Expected:** B, since $50/6=$8.33 < $100/10=$10.
- **Actual:** A, since the code maximizes 10 absolute outcomes over 6.
- **Root cause:** Both `max_confirmed_outcomes` and `cost_per_outcome` use the same ordering key.
- **Correction:** Optimize the stated ratio or equivalent exact objective for CPA; do not reuse count ordering.
- **Regression:** Exhaustive comparison over small price/outcome grids and exact ties; include cases where fewer total outcomes have better CPA.

### SV-02 — “Exclusive” means one block globally, and it cannot solve mixed or bundled choices

- **Severity:** Critical for any request with multiple compatible purchases or continuous and discrete choices.
- **Source:** `agent/graph.py:242–280`; `planning/exclusive.py:30–78`; `optimization/discrete.py:31–47`.
- **Reproduction:** Two independent $60 blocks, each yielding five outcomes, budget $120. Or `SYN-MIX-001` with a $60/10-outcome block plus a 0.1-outcome-per-dollar continuous option under $100.
- **Expected:** Buy both independent blocks in the first example; in the mixed example buy the $60 block and allocate the remaining $40 continuously.
- **Actual:** `choose_exclusive_block` returns at most one `BlockChoice`; `_solve` exclusive mode replaces the baseline continuous allocations. The mixed example leaves $40 unused; the independent-block example leaves $60 unused.
- **Root cause:** A request-level mode switch replaces joint optimization; there are no binary variables, bundle members or shared-resource constraints.
- **Correction:** Solve the full feasible set jointly with binary booking variables and allocation variables; record exclusion/resource groups explicitly.
- **Regression:** Compatible and overlapping bundles, one fixed reservation plus a continuous placement, and competing reservations with an independently enumerated optimum.

### SV-03 — Portfolio constraints are not enforced

- **Severity:** Critical when a portfolio cap is stated.
- **Source:** `agent/graph.py:220–231`; `planning/baseline.py:325–347`; `evaluation/structural.py:60–71`; `schemas/contract.py:26–41`.
- **Reproduction:** `SYN-PORT-003` with $100 total budget, $85 portfolio cap, market A capped at $50 with rate .2, market B capped at $60 with rate .1.
- **Expected:** A=$50, B=$35, total=$85, 13.5 outcomes.
- **Actual:** The compiler drops `PORTFOLIO`; the continuous planner can spend up to $100 and the independent verifier has no portfolio-cap check.
- **Root cause:** Constraint type is declared but not represented in solver inputs or verification.
- **Correction:** Compile portfolio and market limits into the same model and independent validator.
- **Regression:** Intersections of portfolio, market, ad and total caps; perturb one cap at a time and require the optimum and feasibility checks to update.

### SV-04 — Signed net contribution may have an incentive deducted again

- **Severity:** High.
- **Source:** `planning/exclusive.py:57–65`; `schemas/contract.py:100–109`; `optimization/discrete.py:50–57`.
- **Reproduction:** `SYN-INCENTIVE-007`: 4 outcomes, signed contribution $15 already net of the $3 incentive, and $50 block price. The actual release helper returns `-2.00` from `net_value_of_block(4, 15, 3, 50)`.
- **Expected:** `4 × $15 - $50 = $10`; the incentive is not subtracted twice.
- **Actual:** `4 × ($15 - $3) - $50 = -$2`, which can reject a profitable block.
- **Root cause:** The structured term does not encode whether the signed amount is gross or net and the solver always subtracts the request incentive.
- **Correction:** Require explicit inclusion semantics and subtract only costs excluded from the signed contribution.
- **Regression:** Included and excluded incentive terms, plus an ambiguous term that must remain unresolved rather than silently double-counted.

### SV-05 — Counterfactual code only models numerator changes

- **Severity:** High where the requested scenario changes the denominator.
- **Source:** `computation/counterfactual.py:29–50,75–120`.
- **Reproduction:** `SYN-DENOM-014`: fixed N=100 with one known adverse event permits one more at a 2% ceiling; growing N=98 with one known event permits zero if each new record is adverse. Independent enumeration gives maximum k=1 and k=0, respectively.
- **Expected:** Return different counts under the two stated denominator rules.
- **Actual:** `_secondary_event_reversal` uses `(numerator + 1) / denominator`; `_secondary_limit_tolerance` holds denominator fixed. There is no denominator-delta input.
- **Root cause:** Counterfactual interface encodes only a numerator delta.
- **Correction:** Represent denominator behavior and allowed numerator changes as scenario inputs, then calculate and verify the integer inequality exactly.
- **Regression:** Fixed and growing denominator cases, numerator-only changes, denominator-only changes, and a zero-denominator edge.

### SV-06 — A model-specified numeric contribution in the request is not usable in continuous net-value mode

- **Severity:** High.
- **Source:** `agent/graph.py:220–241,242–280`; `planning/baseline.py:220–254`.
- **Reproduction:** Archived `case_36` has objective `net_value`, null `outcome_value_usd`, and signed per-unit values in its question. `build_plan` records `net_value_missing_unit_value`, and the run emits no allocations; there is no signed-term call because the mode is continuous.
- **Expected:** Resolve the request’s quoted terms and compute comparable net contributions for eligible placements; if term application is unclear, preserve uncertainty and do not mark the requirement complete.
- **Actual:** The continuous branch returns the base plan, which cannot consume those quoted terms.
- **Root cause:** Signed-term extraction is only connected to the discrete path; continuous marginals only read a schema column.
- **Correction:** Resolve financial terms independently of allocation mode and feed their typed values to whichever solver applies.
- **Regression:** Same signed financial request in continuous and discrete forms with equal inputs; expected arithmetic should be invariant to the phrase “block” unless divisibility changes.

## Correct behavior observed

- `computation.metrics.threshold_holds` accepts an exact inclusive boundary (`8/100 <= 8` returned true); comparisons use exact fractions before display rounding.
- `percent_rate(0, 0)` returns undefined rather than 0, so the metric layer can represent zero denominator correctly.
- `data_access.archive.latest_limits` filters both `reported_on` and `effective_on` at `as_of` (`archive.py:345–370`). The two Renault reservation records in `case_197` were effective and published before the cutoff.
- `latest_outcomes` and `latest_secondary` filter report publication by `as_of` (`archive.py:288–343`). However, `computation/status.py` still ignores a future `settles_on` date after retrieval; see PC-07.
- For the supplied 500 requests, no delivery row had a delivery date later than its request cutoff. The lack of an `as_of` filter in `deliveries_for_scopes` is therefore a latent risk, not an observed dataset leak.

## Independent oracle recommendations

Use exhaustive enumeration on small synthetic instances for every supported mixed/discrete feature. For each produced plan, independently recompute: total budget, per-market and portfolio caps, ad/scope caps, reservation indivisibility, bundle resource conflicts, creative eligibility, signed contribution arithmetic and objective value. A plan must fail on either infeasibility or a worse objective than the enumerated optimum; a feasibility-only PASS is insufficient.

