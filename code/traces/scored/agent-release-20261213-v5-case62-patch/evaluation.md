# Full agent-backed scored evaluation

Run ID: `agent-release-20261213-v5-case62-patch`

Each verdict below is produced from the archive-backed structural verifier, the independent obligation audit, the final plan, and the retained execution trace. Structural validity is not treated as overall correctness.

## case_62

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve_brief, retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140, campaign_brief:campaign_29
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140, campaign_brief:campaign_29
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140, campaign_brief:campaign_29, counterfactual:ad_135:scope_674:minus_one_outcome, counterfactual:ad_136:scope_675:minus_one_outcome
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140, campaign_brief:campaign_29
