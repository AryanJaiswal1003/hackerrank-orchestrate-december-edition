# Full agent-backed scored evaluation

Run ID: `agent-release-20261213`

Each verdict below is produced from the archive-backed structural verifier, the independent obligation audit, the final plan, and the retained execution trace. Structural validity is not treated as overall correctness.

## case_100

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2378, outcome-report_4992, secondary-report_2389, ad-limit_494, delivery_2379, outcome-report_4994, secondary-report_2390, ad-limit_495, delivery_2380, outcome-report_4996, secondary-report_2391, counterfactual:ad_127:scope_1383:minus_one_outcome, counterfactual:ad_128:scope_1384:minus_one_outcome, counterfactual:ad_129:scope_1383:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_101

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tiramisu-teas-1-1714832280077078-02.jpg, media:tiramisu-teas-1-1714832280077078-01.jpg
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2006, outcome-report_4215, secondary-report_2069, ad-limit_653, delivery_2005, outcome-report_4213, secondary-report_2068, ad-limit_650

## case_102

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_864, outcome-report_1742, secondary-report_933, ad-limit_78, delivery_863, outcome-report_1744, secondary-report_932, counterfactual:ad_12:scope_361:minus_one_outcome, counterfactual:ad_13:scope_361:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_864, outcome-report_1742, secondary-report_933, ad-limit_78, delivery_863, outcome-report_1744, secondary-report_932
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_103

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2008, outcome-report_4219, secondary-report_2071, ad-limit_647, delivery_2009, outcome-report_4221, secondary-report_2072, ad-limit_644
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:ai-cost-ownership-2699190287187759.jpg, media:ai-spend-visibility-29895819873336825.jpg

## case_106

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2011, outcome-report_4225, secondary-report_2074, delivery_2012, outcome-report_4227, secondary-report_2075
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2011, outcome-report_4225, secondary-report_2074, delivery_2012, outcome-report_4227, secondary-report_2075, counterfactual:ad_117:scope_1118:minus_one_outcome, counterfactual:ad_118:scope_1118:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_107

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_574, outcome-report_1204, secondary-report_665, delivery_575, outcome-report_1206, secondary-report_666, delivery_573, outcome-report_1202, secondary-report_664, counterfactual:ad_156:scope_160:minus_one_outcome, counterfactual:ad_41:scope_160:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_574, outcome-report_1204, secondary-report_665, delivery_575, outcome-report_1206, secondary-report_666, delivery_573, outcome-report_1202, secondary-report_664

## case_109

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PARTIAL`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `2`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `2` `inspect_creative`: **unresolved**; no inspected media observation and grounded recommendation; refs: none

## case_111

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_877, outcome-report_1774, secondary-report_946, delivery_878, outcome-report_1776, secondary-report_947, counterfactual:ad_139:scope_370:minus_one_outcome, counterfactual:ad_140:scope_370:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_877, outcome-report_1774, secondary-report_946, delivery_878, outcome-report_1776, secondary-report_947

## case_112

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_641, outcome-report_1338, secondary-report_735, delivery_640, outcome-report_1336, secondary-report_734
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apparel-first-order-2747340085716616.jpg

## case_113

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_786, outcome-report_1571, secondary-report_855, ad-limit_46, delivery_788, outcome-report_1575, secondary-report_857, delivery_787, outcome-report_1573, secondary-report_856
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_786, outcome-report_1571, secondary-report_855, ad-limit_46, delivery_788, outcome-report_1575, secondary-report_857, delivery_787, outcome-report_1573, secondary-report_856
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_786, outcome-report_1571, secondary-report_855, ad-limit_46, delivery_788, outcome-report_1575, secondary-report_857, delivery_787, outcome-report_1573, secondary-report_856, counterfactual:ad_58:scope_311:minus_one_outcome, counterfactual:ad_61:scope_311:minus_one_outcome, counterfactual:ad_61:scope_312:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_786, outcome-report_1571, secondary-report_855, ad-limit_46, delivery_788, outcome-report_1575, secondary-report_857, delivery_787, outcome-report_1573, secondary-report_856

## case_114

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_880, outcome-report_1783, secondary-report_949, delivery_881, outcome-report_1781, secondary-report_950, ad-limit_80, counterfactual:ad_81:scope_372:minus_one_outcome, counterfactual:ad_82:scope_372:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_880, outcome-report_1783, secondary-report_949, delivery_881, outcome-report_1781, secondary-report_950, ad-limit_80
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_115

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1391, outcome-report_2930, secondary-report_1460, ad-limit_155, delivery_1392, outcome-report_2932, secondary-report_1461, ad-limit_157, counterfactual:ad_09:scope_704:plus_one_secondary_event, counterfactual:ad_11:scope_705:plus_one_secondary_event
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1391, outcome-report_2930, secondary-report_1460, ad-limit_155, delivery_1392, outcome-report_2932, secondary-report_1461, ad-limit_157
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1391, outcome-report_2930, secondary-report_1460, ad-limit_155, delivery_1392, outcome-report_2932, secondary-report_1461, ad-limit_157
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1391, outcome-report_2930, secondary-report_1460, ad-limit_155, delivery_1392, outcome-report_2932, secondary-report_1461, ad-limit_157

## case_116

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_883, outcome-report_1787, secondary-report_952, delivery_882, outcome-report_1785, secondary-report_951, counterfactual:ad_71:scope_374:minus_one_outcome, counterfactual:ad_72:scope_373:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_883, outcome-report_1787, secondary-report_952, delivery_882, outcome-report_1785, secondary-report_951
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:nashik-scooping-parlour-1931441694681199.jpg, media:parbhani-parlour-1705825387657865.jpg
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_883, outcome-report_1787, secondary-report_952, delivery_882, outcome-report_1785, secondary-report_951

## case_117

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1393, outcome-report_2934, secondary-report_1462, delivery_1395, outcome-report_2938, secondary-report_1464, delivery_1394, outcome-report_2936, secondary-report_1463, delivery_1396, outcome-report_2940, secondary-report_1465, counterfactual:ad_21:scope_706:minus_one_outcome, counterfactual:ad_21:scope_707:minus_one_outcome, counterfactual:ad_23:scope_706:minus_one_outcome, counterfactual:ad_23:scope_707:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1393, outcome-report_2934, secondary-report_1462, delivery_1395, outcome-report_2938, secondary-report_1464, delivery_1394, outcome-report_2936, secondary-report_1463, delivery_1396, outcome-report_2940, secondary-report_1465

## case_118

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_885, outcome-report_1793, secondary-report_954, delivery_886, outcome-report_1792, secondary-report_955, ad-limit_81, counterfactual:ad_38:scope_376:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_885, outcome-report_1793, secondary-report_954, delivery_886, outcome-report_1792, secondary-report_955, ad-limit_81
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_885, outcome-report_1793, secondary-report_954, delivery_886, outcome-report_1792, secondary-report_955, ad-limit_81, counterfactual:ad_38:scope_376:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_119

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_887, outcome-report_1799, secondary-report_956, delivery_888, outcome-report_1797, secondary-report_957, ad-limit_82

## case_121

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_798, outcome-report_1595, secondary-report_867, ad-limit_58, delivery_800, outcome-report_1599, secondary-report_869, delivery_799, outcome-report_1597, secondary-report_868
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_798, outcome-report_1595, secondary-report_867, ad-limit_58, delivery_800, outcome-report_1599, secondary-report_869, delivery_799, outcome-report_1597, secondary-report_868
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_798, outcome-report_1595, secondary-report_867, ad-limit_58, delivery_800, outcome-report_1599, secondary-report_869, delivery_799, outcome-report_1597, secondary-report_868, counterfactual:ad_92:scope_319:minus_one_outcome, counterfactual:ad_93:scope_319:minus_one_outcome, counterfactual:ad_93:scope_320:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_798, outcome-report_1595, secondary-report_867, ad-limit_58, delivery_800, outcome-report_1599, secondary-report_869, delivery_799, outcome-report_1597, secondary-report_868

## case_122

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_809, outcome-report_1617, secondary-report_878, delivery_808, outcome-report_1615, secondary-report_877, delivery_807, outcome-report_1613, secondary-report_876, ad-limit_67
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_809, outcome-report_1617, secondary-report_878, delivery_808, outcome-report_1615, secondary-report_877, delivery_807, outcome-report_1613, secondary-report_876, ad-limit_67
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_809, outcome-report_1617, secondary-report_878, delivery_808, outcome-report_1615, secondary-report_877, delivery_807, outcome-report_1613, secondary-report_876, ad-limit_67, counterfactual:ad_101:scope_325:minus_one_outcome, counterfactual:ad_101:scope_326:minus_one_outcome, counterfactual:ad_102:scope_325:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_809, outcome-report_1617, secondary-report_878, delivery_808, outcome-report_1615, secondary-report_877, delivery_807, outcome-report_1613, secondary-report_876, ad-limit_67
  - `5` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_809, outcome-report_1617, secondary-report_878, delivery_808, outcome-report_1615, secondary-report_877, delivery_807, outcome-report_1613, secondary-report_876, ad-limit_67

## case_123

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_660, outcome-report_1376, secondary-report_755, delivery_661, outcome-report_1378, secondary-report_756, counterfactual:ad_102:scope_217:minus_one_outcome, counterfactual:ad_176:scope_217:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_660, outcome-report_1376, secondary-report_755, delivery_661, outcome-report_1378, secondary-report_756

## case_124

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_893, outcome-report_1813, secondary-report_962, delivery_894, outcome-report_1811, secondary-report_963, ad-limit_83, counterfactual:ad_114:scope_381:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_893, outcome-report_1813, secondary-report_962, delivery_894, outcome-report_1811, secondary-report_963, ad-limit_83
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tools-that-fit-15s-2671352843267916.mp4
  - `obligation_4` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_893, outcome-report_1813, secondary-report_962, delivery_894, outcome-report_1811, secondary-report_963, ad-limit_83

## case_126

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_126, delivery_2016, outcome-report_5231, secondary-report_2078, ad-limit_808, delivery_2015, outcome-report_5230, secondary-report_2077, ad-limit_807
  - `3` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_2016, outcome-report_5231, secondary-report_2078, ad-limit_808, delivery_2015, outcome-report_5230, secondary-report_2077, ad-limit_807
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_127

- Overall: **FAIL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PARTIAL`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `PARTIAL`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `FAIL`
- Unresolved material obligations: `2`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: obligation_2: financial terms lack signed-term verification
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2018, outcome-report_5226, secondary-report_2080, ad-limit_795, delivery_2019, outcome-report_5227, secondary-report_2081, ad-limit_796
  - `obligation_2` `resolve_financial_terms`: **unresolved**; financial terms lack signed-term verification; refs: delivery_2018, outcome-report_5226, secondary-report_2080, ad-limit_795, delivery_2019, outcome-report_5227, secondary-report_2081, ad-limit_796
  - `obligation_3` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_2018, outcome-report_5226, secondary-report_2080, ad-limit_795, delivery_2019, outcome-report_5227, secondary-report_2081, ad-limit_796
  - `obligation_4` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2018, outcome-report_5226, secondary-report_2080, ad-limit_795, delivery_2019, outcome-report_5227, secondary-report_2081, ad-limit_796
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_128

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_128, delivery_532, outcome-report_1120, secondary-report_621, delivery_533, outcome-report_1122, secondary-report_622
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg

## case_129

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966, ad-limit_84, counterfactual:ad_25:scope_383:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966, ad-limit_84
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966, ad-limit_84
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966, ad-limit_84
  - `5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966, ad-limit_84
  - `6` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966, ad-limit_84, counterfactual:ad_25:scope_383:minus_one_outcome
  - `7` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966, ad-limit_84
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_131

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2021, outcome-report_4246, secondary-report_2083, delivery_2022, outcome-report_4248, secondary-report_2084
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2021, outcome-report_4246, secondary-report_2083, delivery_2022, outcome-report_4248, secondary-report_2084
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg, media:airpods-max-sound-waves-3648227128660176.jpg

## case_132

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2025, outcome-report_4255, secondary-report_2086, delivery_2026, outcome-report_4257, secondary-report_2087
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2025, outcome-report_4255, secondary-report_2086, delivery_2026, outcome-report_4257, secondary-report_2087
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2025, outcome-report_4255, secondary-report_2086, delivery_2026, outcome-report_4257, secondary-report_2087
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2025, outcome-report_4255, secondary-report_2086, delivery_2026, outcome-report_4257, secondary-report_2087
  - `obligation_5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2025, outcome-report_4255, secondary-report_2086, delivery_2026, outcome-report_4257, secondary-report_2087
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_133

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2028, outcome-report_4261, secondary-report_2089, delivery_2029, outcome-report_4263, secondary-report_2090
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2028, outcome-report_4261, secondary-report_2089, delivery_2029, outcome-report_4263, secondary-report_2090, counterfactual:ad_54:scope_1130:minus_one_outcome, counterfactual:ad_55:scope_1130:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_134

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_547, outcome-report_1150, secondary-report_637, delivery_546, outcome-report_1148, secondary-report_636
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:secret-santa-jeff-6s-1654608049659933.mp4

## case_135

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_898, outcome-report_1826, secondary-report_967, delivery_899, outcome-report_1825, secondary-report_968
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_898, outcome-report_1826, secondary-report_967, delivery_899, outcome-report_1825, secondary-report_968, counterfactual:ad_58:scope_384:minus_one_outcome, counterfactual:ad_61:scope_384:minus_one_outcome

## case_138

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_762, outcome-report_1523, secondary-report_831, ad-limit_22, delivery_764, outcome-report_1527, secondary-report_833, delivery_763, outcome-report_1525, secondary-report_832
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_762, outcome-report_1523, secondary-report_831, ad-limit_22, delivery_764, outcome-report_1527, secondary-report_833, delivery_763, outcome-report_1525, secondary-report_832, counterfactual:ad_21:scope_295:minus_one_outcome, counterfactual:ad_23:scope_295:minus_one_outcome, counterfactual:ad_23:scope_296:minus_one_outcome
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_762, outcome-report_1523, secondary-report_831, ad-limit_22, delivery_764, outcome-report_1527, secondary-report_833, delivery_763, outcome-report_1525, secondary-report_832

## case_139

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_901, outcome-report_1832, secondary-report_970, delivery_902, outcome-report_1831, secondary-report_971, ad-limit_85, counterfactual:ad_42:scope_386:minus_one_outcome
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_901, outcome-report_1832, secondary-report_970, delivery_902, outcome-report_1831, secondary-report_971, ad-limit_85
  - `obligation_3` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_901, outcome-report_1832, secondary-report_970, delivery_902, outcome-report_1831, secondary-report_971, ad-limit_85

## case_140

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2032, outcome-report_4270, secondary-report_2092, delivery_2033, outcome-report_4272, secondary-report_2093
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2032, outcome-report_4270, secondary-report_2092, delivery_2033, outcome-report_4272, secondary-report_2093

## case_141

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_904, outcome-report_1837, secondary-report_973, delivery_903, outcome-report_1835, secondary-report_972, counterfactual:ad_101:scope_387:minus_one_outcome, counterfactual:ad_102:scope_387:minus_one_outcome
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_904, outcome-report_1837, secondary-report_973, delivery_903, outcome-report_1835, secondary-report_972
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_904, outcome-report_1837, secondary-report_973, delivery_903, outcome-report_1835, secondary-report_972
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_904, outcome-report_1837, secondary-report_973, delivery_903, outcome-report_1835, secondary-report_972

## case_142

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2036, outcome-report_4279, secondary-report_2095, delivery_2037, outcome-report_4281, secondary-report_2096
  - `2` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_2036, outcome-report_4279, secondary-report_2095, delivery_2037, outcome-report_4281, secondary-report_2096
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_143

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2381, outcome-report_4998, secondary-report_2392, ad-limit_498, delivery_2382, outcome-report_5000, secondary-report_2393, ad-limit_499
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2381, outcome-report_4998, secondary-report_2392, ad-limit_498, delivery_2382, outcome-report_5000, secondary-report_2393, ad-limit_499
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tools-that-fit-15s-2671352843267916.mp4
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_145

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_906, outcome-report_1844, secondary-report_975, ad-limit_749, delivery_907, outcome-report_1843, secondary-report_976, ad-limit_751
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_906, outcome-report_1844, secondary-report_975, ad-limit_749, delivery_907, outcome-report_1843, secondary-report_976, ad-limit_751, ad_92|scope_389, ad_93|scope_389
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_906, outcome-report_1844, secondary-report_975, ad-limit_749, delivery_907, outcome-report_1843, secondary-report_976, ad-limit_751, ad_92|scope_389, ad_93|scope_389
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_147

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_909, outcome-report_1848, secondary-report_978, delivery_910, outcome-report_1850, secondary-report_979, counterfactual:ad_54:scope_391:minus_one_outcome, counterfactual:ad_55:scope_391:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_909, outcome-report_1848, secondary-report_978, delivery_910, outcome-report_1850, secondary-report_979
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:ai-cost-ownership-2699190287187759.jpg, media:ai-spend-visibility-29895819873336825.jpg
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_909, outcome-report_1848, secondary-report_978, delivery_910, outcome-report_1850, secondary-report_979
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_909, outcome-report_1848, secondary-report_978, delivery_910, outcome-report_1850, secondary-report_979

## case_148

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1412, outcome-report_2973, secondary-report_1481, ad-limit_181, delivery_1413, outcome-report_2975, secondary-report_1482, ad-limit_183, counterfactual:ad_46:scope_721:plus_one_secondary_event, counterfactual:ad_47:scope_722:plus_one_secondary_event, counterfactual:ad_46:scope_721:minus_one_outcome, counterfactual:ad_47:scope_722:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1412, outcome-report_2973, secondary-report_1481, ad-limit_181, delivery_1413, outcome-report_2975, secondary-report_1482, ad-limit_183
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1412, outcome-report_2973, secondary-report_1481, ad-limit_181, delivery_1413, outcome-report_2975, secondary-report_1482, ad-limit_183

## case_149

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_912, outcome-report_1857, secondary-report_981, delivery_913, outcome-report_1855, secondary-report_982, ad-limit_86, counterfactual:ad_131:scope_393:minus_one_outcome, counterfactual:ad_132:scope_393:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_912, outcome-report_1857, secondary-report_981, delivery_913, outcome-report_1855, secondary-report_982, ad-limit_86
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_912, outcome-report_1857, secondary-report_981, delivery_913, outcome-report_1855, secondary-report_982, ad-limit_86
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_912, outcome-report_1857, secondary-report_981, delivery_913, outcome-report_1855, secondary-report_982, ad-limit_86
  - `obligation_6` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_912, outcome-report_1857, secondary-report_981, delivery_913, outcome-report_1855, secondary-report_982, ad-limit_86
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_150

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1414, outcome-report_2977, secondary-report_1483, ad-limit_184, delivery_1415, outcome-report_2979, secondary-report_1484, ad-limit_185, delivery_1416, outcome-report_2981, secondary-report_1485, counterfactual:ad_50:scope_723:minus_one_outcome, counterfactual:ad_51:scope_723:minus_one_outcome, counterfactual:ad_51:scope_724:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1414, outcome-report_2977, secondary-report_1483, ad-limit_184, delivery_1415, outcome-report_2979, secondary-report_1484, ad-limit_185, delivery_1416, outcome-report_2981, secondary-report_1485
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_151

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_914, outcome-report_1859, secondary-report_983, delivery_915, outcome-report_1861, secondary-report_984, counterfactual:ad_123:scope_394:minus_one_outcome, counterfactual:ad_124:scope_394:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_914, outcome-report_1859, secondary-report_983, delivery_915, outcome-report_1861, secondary-report_984
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:coastal-sport-open-earbuds-2400310990780695.jpg, media:coastal-quietcomfort-headphones-4530401040552792.mp4

## case_152

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2040, outcome-report_4287, secondary-report_2098, delivery_2041, outcome-report_4289, secondary-report_2099
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2040, outcome-report_4287, secondary-report_2098, delivery_2041, outcome-report_4289, secondary-report_2099, counterfactual:ad_33:scope_1139:minus_one_outcome, counterfactual:ad_34:scope_1139:minus_one_outcome

## case_153

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_783, outcome-report_1565, secondary-report_852, ad-limit_43, delivery_785, outcome-report_1569, secondary-report_854, delivery_784, outcome-report_1567, secondary-report_853
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_783, outcome-report_1565, secondary-report_852, ad-limit_43, delivery_785, outcome-report_1569, secondary-report_854, delivery_784, outcome-report_1567, secondary-report_853
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_783, outcome-report_1565, secondary-report_852, ad-limit_43, delivery_785, outcome-report_1569, secondary-report_854, delivery_784, outcome-report_1567, secondary-report_853, counterfactual:ad_54:scope_309:minus_one_outcome, counterfactual:ad_55:scope_309:minus_one_outcome, counterfactual:ad_55:scope_310:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_155

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_920, outcome-report_1872, secondary-report_989, delivery_921, outcome-report_1874, secondary-report_990
  - `2` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_920, outcome-report_1872, secondary-report_989, delivery_921, outcome-report_1874, secondary-report_990, counterfactual:ad_123:scope_398:minus_one_outcome, counterfactual:ad_124:scope_398:minus_one_outcome

## case_156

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1417, outcome-report_2984, secondary-report_1486, ad-limit_186, delivery_1418, outcome-report_2986, secondary-report_1487, ad-limit_187, delivery_1419, outcome-report_2988, secondary-report_1488
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1417, outcome-report_2984, secondary-report_1486, ad-limit_186, delivery_1418, outcome-report_2986, secondary-report_1487, ad-limit_187, delivery_1419, outcome-report_2988, secondary-report_1488
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1417, outcome-report_2984, secondary-report_1486, ad-limit_186, delivery_1418, outcome-report_2986, secondary-report_1487, ad-limit_187, delivery_1419, outcome-report_2988, secondary-report_1488
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1417, outcome-report_2984, secondary-report_1486, ad-limit_186, delivery_1418, outcome-report_2986, secondary-report_1487, ad-limit_187, delivery_1419, outcome-report_2988, secondary-report_1488
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1417, outcome-report_2984, secondary-report_1486, ad-limit_186, delivery_1418, outcome-report_2986, secondary-report_1487, ad-limit_187, delivery_1419, outcome-report_2988, secondary-report_1488

## case_157

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2044, outcome-report_4295, secondary-report_2101, delivery_2045, outcome-report_4297, secondary-report_2102
  - `2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2044, outcome-report_4295, secondary-report_2101, delivery_2045, outcome-report_4297, secondary-report_2102

## case_158

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2383, outcome-report_5002, secondary-report_2394, delivery_2384, outcome-report_5004, secondary-report_2395, counterfactual:ad_123:scope_1387:plus_one_secondary_event, counterfactual:ad_124:scope_1387:plus_one_secondary_event
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_2383, outcome-report_5002, secondary-report_2394, delivery_2384, outcome-report_5004, secondary-report_2395
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_160

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2047, outcome-report_4301, secondary-report_2104, delivery_2048, outcome-report_4303, secondary-report_2105
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2047, outcome-report_4301, secondary-report_2104, delivery_2048, outcome-report_4303, secondary-report_2105
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_161

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_161, delivery_648, outcome-report_1352, secondary-report_742, delivery_649, outcome-report_5217, secondary-report_2500, delivery_647, outcome-report_1350, secondary-report_741
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_648, outcome-report_1352, secondary-report_742, delivery_649, outcome-report_5217, secondary-report_2500, delivery_647, outcome-report_1350, secondary-report_741

## case_162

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2051, outcome-report_4310, secondary-report_2107, ad-limit_686, delivery_2052, outcome-report_4312, secondary-report_2108, ad-limit_689

## case_164

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_923, outcome-report_5212, secondary-report_992, delivery_924, outcome-report_1881, secondary-report_993, counterfactual:ad_01:scope_400:minus_one_outcome, counterfactual:ad_05:scope_400:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_923, outcome-report_5212, secondary-report_992, delivery_924, outcome-report_1881, secondary-report_993

## case_165

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2385, outcome-report_5006, secondary-report_2396, ad-limit_502, delivery_2386, outcome-report_5008, secondary-report_2397, ad-limit_503, counterfactual:ad_135:scope_1388:minus_one_outcome, counterfactual:ad_136:scope_1389:minus_one_outcome
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2385, outcome-report_5006, secondary-report_2396, ad-limit_502, delivery_2386, outcome-report_5008, secondary-report_2397, ad-limit_503
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_166

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_669, outcome-report_1394, secondary-report_764, delivery_670, outcome-report_1396, secondary-report_765
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tools-that-fit-15s-2671352843267916.mp4

## case_168

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_929, outcome-report_1895, secondary-report_998, delivery_930, outcome-report_1893, secondary-report_999, ad-limit_87, counterfactual:ad_29:scope_404:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_169

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1428, outcome-report_3007, secondary-report_1497, delivery_1430, outcome-report_3011, secondary-report_1499, delivery_1429, outcome-report_3009, secondary-report_1498, delivery_1431, outcome-report_3013, secondary-report_1500, counterfactual:ad_46:scope_732:minus_one_outcome, counterfactual:ad_46:scope_733:minus_one_outcome, counterfactual:ad_47:scope_732:minus_one_outcome, counterfactual:ad_47:scope_733:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1428, outcome-report_3007, secondary-report_1497, delivery_1430, outcome-report_3011, secondary-report_1499, delivery_1429, outcome-report_3009, secondary-report_1498, delivery_1431, outcome-report_3013, secondary-report_1500

## case_170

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2054, outcome-report_4316, secondary-report_2110, delivery_2055, outcome-report_4318, secondary-report_2111
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2054, outcome-report_4316, secondary-report_2110, delivery_2055, outcome-report_4318, secondary-report_2111
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:share-a-payment-link-1683921193299585.mp4, media:get-paid-without-code-956203527035969.mp4
  - `obligation_4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2054, outcome-report_4316, secondary-report_2110, delivery_2055, outcome-report_4318, secondary-report_2111

## case_171

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2058, outcome-report_4325, secondary-report_2113, delivery_2059, outcome-report_4327, secondary-report_2114
  - `2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_172

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_932, outcome-report_1903, secondary-report_1001, delivery_933, outcome-report_1901, secondary-report_1002, ad-limit_88
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_932, outcome-report_1903, secondary-report_1001, delivery_933, outcome-report_1901, secondary-report_1002, ad-limit_88
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_932, outcome-report_1903, secondary-report_1001, delivery_933, outcome-report_1901, secondary-report_1002, ad-limit_88
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_173

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1436, outcome-report_3023, secondary-report_1505, delivery_1437, outcome-report_3025, secondary-report_1506, counterfactual:ad_67:scope_736:minus_one_outcome, counterfactual:ad_68:scope_736:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1436, outcome-report_3023, secondary-report_1505, delivery_1437, outcome-report_3025, secondary-report_1506

## case_175

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1448, outcome-report_3047, secondary-report_1517, delivery_1449, outcome-report_3049, secondary-report_1518, counterfactual:ad_139:scope_742:minus_one_outcome, counterfactual:ad_140:scope_742:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1448, outcome-report_3047, secondary-report_1517, delivery_1449, outcome-report_3049, secondary-report_1518

## case_176

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2061, outcome-report_4331, secondary-report_2116, delivery_2062, outcome-report_4333, secondary-report_2117
  - `2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2061, outcome-report_4331, secondary-report_2116, delivery_2062, outcome-report_4333, secondary-report_2117
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2061, outcome-report_4331, secondary-report_2116, delivery_2062, outcome-report_4333, secondary-report_2117, counterfactual:ad_41:scope_1154:minus_one_outcome, counterfactual:ad_42:scope_1154:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_177

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_935, outcome-report_1911, secondary-report_1004, delivery_936, outcome-report_1909, secondary-report_1005, ad-limit_89, counterfactual:ad_50:scope_408:minus_one_outcome, counterfactual:ad_51:scope_408:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_935, outcome-report_1911, secondary-report_1004, delivery_936, outcome-report_1909, secondary-report_1005, ad-limit_89
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_178

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1452, outcome-report_3055, secondary-report_1521, delivery_1454, outcome-report_3059, secondary-report_1523, delivery_1453, outcome-report_3057, secondary-report_1522, delivery_1455, outcome-report_3061, secondary-report_1524, counterfactual:ad_46:scope_744:minus_one_outcome, counterfactual:ad_46:scope_745:minus_one_outcome, counterfactual:ad_47:scope_744:minus_one_outcome, counterfactual:ad_47:scope_745:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1452, outcome-report_3055, secondary-report_1521, delivery_1454, outcome-report_3059, secondary-report_1523, delivery_1453, outcome-report_3057, secondary-report_1522, delivery_1455, outcome-report_3061, secondary-report_1524

## case_179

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_937, outcome-report_1913, secondary-report_1006, delivery_938, outcome-report_1915, secondary-report_1007
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_937, outcome-report_1913, secondary-report_1006, delivery_938, outcome-report_1915, secondary-report_1007
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg, media:airpods-max-sound-waves-3648227128660176.jpg
  - `obligation_4` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg, media:airpods-max-sound-waves-3648227128660176.jpg
  - `obligation_5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_937, outcome-report_1913, secondary-report_1006, delivery_938, outcome-report_1915, secondary-report_1007
  - `obligation_6` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_937, outcome-report_1913, secondary-report_1006, delivery_938, outcome-report_1915, secondary-report_1007
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_180

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_940, outcome-report_1919, secondary-report_1009, delivery_941, outcome-report_1921, secondary-report_1010, counterfactual:ad_50:scope_411:minus_one_outcome, counterfactual:ad_51:scope_411:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_940, outcome-report_1919, secondary-report_1009, delivery_941, outcome-report_1921, secondary-report_1010

## case_182

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_780, outcome-report_1559, secondary-report_849, ad-limit_40, delivery_782, outcome-report_1563, secondary-report_851, delivery_781, outcome-report_1561, secondary-report_850
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_780, outcome-report_1559, secondary-report_849, ad-limit_40, delivery_782, outcome-report_1563, secondary-report_851, delivery_781, outcome-report_1561, secondary-report_850
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_780, outcome-report_1559, secondary-report_849, ad-limit_40, delivery_782, outcome-report_1563, secondary-report_851, delivery_781, outcome-report_1561, secondary-report_850, counterfactual:ad_54:scope_307:minus_one_outcome, counterfactual:ad_55:scope_307:minus_one_outcome, counterfactual:ad_55:scope_308:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; A useful comparison requires at least $24 of media per arm plus a one-time $12 setup fee. Specify the comparison, what would justify switching, and whether the budget and any stated review date support it.; refs: none

## case_183

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1461, outcome-report_3074, secondary-report_1530, delivery_1463, outcome-report_3078, secondary-report_1532, delivery_1462, outcome-report_3076, secondary-report_1531, delivery_1464, outcome-report_3080, secondary-report_1533, counterfactual:ad_50:scope_749:minus_one_outcome, counterfactual:ad_50:scope_750:minus_one_outcome, counterfactual:ad_51:scope_749:minus_one_outcome, counterfactual:ad_51:scope_750:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1461, outcome-report_3074, secondary-report_1530, delivery_1463, outcome-report_3078, secondary-report_1532, delivery_1462, outcome-report_3076, secondary-report_1531, delivery_1464, outcome-report_3080, secondary-report_1533

## case_184

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_184, delivery_629, outcome-report_1314, secondary-report_722, delivery_628, outcome-report_1312, secondary-report_721
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:discover-kangoo-28046608111677272.jpg

## case_188

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2065, outcome-report_4340, secondary-report_2119, ad-limit_665, delivery_2066, outcome-report_4342, secondary-report_2120, ad-limit_662, counterfactual:ad_33:scope_1156:minus_one_outcome, counterfactual:ad_34:scope_1156:minus_one_outcome

## case_189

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_946, outcome-report_1934, secondary-report_2516, delivery_947, outcome-report_1933, secondary-report_2517
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_946, outcome-report_1934, secondary-report_2516, delivery_947, outcome-report_1933, secondary-report_2517, counterfactual:ad_139:scope_415:minus_one_outcome, counterfactual:ad_140:scope_415:minus_one_outcome
  - `3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_946, outcome-report_1934, secondary-report_2516, delivery_947, outcome-report_1933, secondary-report_2517
  - `4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_190

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2069, outcome-report_4348, secondary-report_2123, delivery_2068, outcome-report_4346, secondary-report_2122
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2069, outcome-report_4348, secondary-report_2123, delivery_2068, outcome-report_4346, secondary-report_2122, counterfactual:ad_101:scope_1159:minus_one_outcome, counterfactual:ad_102:scope_1159:minus_one_outcome
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tiramisu-teas-1-1714832280077078-02.jpg, media:tiramisu-teas-1-1714832280077078-01.jpg

## case_191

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1472, outcome-report_3097, secondary-report_1541, ad-limit_201, delivery_1473, outcome-report_3099, secondary-report_1542, ad-limit_203, counterfactual:ad_117:scope_756:plus_one_secondary_event, counterfactual:ad_118:scope_757:plus_one_secondary_event, counterfactual:ad_117:scope_756:minus_one_outcome, counterfactual:ad_118:scope_757:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1472, outcome-report_3097, secondary-report_1541, ad-limit_201, delivery_1473, outcome-report_3099, secondary-report_1542, ad-limit_203
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1472, outcome-report_3097, secondary-report_1541, ad-limit_201, delivery_1473, outcome-report_3099, secondary-report_1542, ad-limit_203
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1472, outcome-report_3097, secondary-report_1541, ad-limit_201, delivery_1473, outcome-report_3099, secondary-report_1542, ad-limit_203

## case_192

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_192, delivery_2072, outcome-report_5236, secondary-report_2125, ad-limit_825, delivery_2073, outcome-report_5237, secondary-report_2126, ad-limit_826
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2072, outcome-report_5236, secondary-report_2125, ad-limit_825, delivery_2073, outcome-report_5237, secondary-report_2126, ad-limit_826
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_193

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2076, outcome-report_4362, secondary-report_2129, delivery_2075, outcome-report_4360, secondary-report_2128
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2076, outcome-report_4362, secondary-report_2129, delivery_2075, outcome-report_4360, secondary-report_2128
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tiramisu-teas-1-1714832280077078-02.jpg, media:tiramisu-teas-1-1714832280077078-01.jpg

## case_195

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2387, outcome-report_5010, secondary-report_2398, ad-limit_506, delivery_2388, outcome-report_5012, secondary-report_2399, ad-limit_507, delivery_2389, outcome-report_5014, secondary-report_2400, counterfactual:ad_127:scope_1390:minus_one_outcome, counterfactual:ad_128:scope_1391:minus_one_outcome, counterfactual:ad_129:scope_1390:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_196

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_196, delivery_632, outcome-report_1320, secondary-report_725, delivery_631, outcome-report_1318, secondary-report_724

## case_197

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_949, outcome-report_1938, secondary-report_1018, ad-limit_725, delivery_950, outcome-report_1940, secondary-report_1019, ad-limit_727
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_949, outcome-report_1938, secondary-report_1018, ad-limit_725, delivery_950, outcome-report_1940, secondary-report_1019, ad-limit_727
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_198

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2079, outcome-report_4368, secondary-report_2131, delivery_2080, outcome-report_4370, secondary-report_2132
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2079, outcome-report_4368, secondary-report_2131, delivery_2080, outcome-report_4370, secondary-report_2132, counterfactual:ad_81:scope_1167:minus_one_outcome, counterfactual:ad_82:scope_1167:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_199

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_952, outcome-report_1948, secondary-report_1021, delivery_953, outcome-report_1947, secondary-report_1022, counterfactual:ad_50:scope_419:minus_one_outcome, counterfactual:ad_51:scope_419:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_952, outcome-report_1948, secondary-report_1021, delivery_953, outcome-report_1947, secondary-report_1022

## case_200

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_200, delivery_635, outcome-report_1326, secondary-report_728, delivery_634, outcome-report_1324, secondary-report_727
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:grocery-feeding-a-household-1075967455322605.mp4

## case_201

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1476, outcome-report_3105, secondary-report_1545, ad-limit_208, delivery_1477, outcome-report_3107, secondary-report_1546, ad-limit_209, delivery_1478, outcome-report_3109, secondary-report_1547, counterfactual:ad_41:scope_760:minus_one_outcome, counterfactual:ad_42:scope_760:minus_one_outcome, counterfactual:ad_42:scope_761:minus_one_outcome

## case_202

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_955, outcome-report_1952, secondary-report_1024, delivery_956, outcome-report_1954, secondary-report_1025
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_955, outcome-report_1952, secondary-report_1024, delivery_956, outcome-report_1954, secondary-report_1025

## case_205

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2392, outcome-report_5020, secondary-report_2403, delivery_2390, outcome-report_5016, secondary-report_2401, ad-limit_510, delivery_2391, outcome-report_5018, secondary-report_2402, ad-limit_511, counterfactual:ad_164:scope_1392:minus_one_outcome, counterfactual:ad_63:scope_1392:minus_one_outcome, counterfactual:ad_64:scope_1393:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_207

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2393, outcome-report_5022, secondary-report_2404, ad-limit_514, delivery_2394, outcome-report_5024, secondary-report_2405, ad-limit_515
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2393, outcome-report_5022, secondary-report_2404, ad-limit_514, delivery_2394, outcome-report_5024, secondary-report_2405, ad-limit_515
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:designed-to-work-1117316390974202.jpg, media:views-without-conversions-1132163459198338.jpg
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_208

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1484, outcome-report_3123, secondary-report_1553, delivery_1486, outcome-report_3127, secondary-report_1555, delivery_1485, outcome-report_3125, secondary-report_1554, delivery_1487, outcome-report_3129, secondary-report_1556, counterfactual:ad_28:scope_766:minus_one_outcome, counterfactual:ad_28:scope_767:minus_one_outcome, counterfactual:ad_29:scope_766:minus_one_outcome, counterfactual:ad_29:scope_767:minus_one_outcome
  - `obligation_2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1484, outcome-report_3123, secondary-report_1553, delivery_1486, outcome-report_3127, secondary-report_1555, delivery_1485, outcome-report_3125, secondary-report_1554, delivery_1487, outcome-report_3129, secondary-report_1556
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_209

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_961, outcome-report_1966, secondary-report_2506, delivery_962, outcome-report_1968, secondary-report_2508, counterfactual:ad_54:scope_425:minus_one_outcome, counterfactual:ad_55:scope_425:minus_one_outcome
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_961, outcome-report_1966, secondary-report_2506, delivery_962, outcome-report_1968, secondary-report_2508, counterfactual:ad_54:scope_425:minus_one_outcome, counterfactual:ad_55:scope_425:minus_one_outcome

## case_210

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:review-agent-work-faster-1594766782215046.mp4, media:demo-first-review-1533986461599660.mp4

## case_211

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1490, outcome-report_3135, secondary-report_1559, delivery_1492, outcome-report_3139, secondary-report_1561, delivery_1491, outcome-report_3137, secondary-report_1560, delivery_1493, outcome-report_3141, secondary-report_1562, counterfactual:ad_50:scope_769:minus_one_outcome, counterfactual:ad_50:scope_770:minus_one_outcome, counterfactual:ad_51:scope_769:minus_one_outcome, counterfactual:ad_51:scope_770:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1490, outcome-report_3135, secondary-report_1559, delivery_1492, outcome-report_3139, secondary-report_1561, delivery_1491, outcome-report_3137, secondary-report_1560, delivery_1493, outcome-report_3141, secondary-report_1562

## case_212

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1497, outcome-report_3149, secondary-report_1566, ad-limit_217, delivery_1496, outcome-report_3147, secondary-report_1565, ad-limit_216, delivery_1498, outcome-report_3151, secondary-report_1567, counterfactual:ad_123:scope_772:minus_one_outcome, counterfactual:ad_124:scope_772:minus_one_outcome, counterfactual:ad_124:scope_773:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1497, outcome-report_3149, secondary-report_1566, ad-limit_217, delivery_1496, outcome-report_3147, secondary-report_1565, ad-limit_216, delivery_1498, outcome-report_3151, secondary-report_1567
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_213

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1499, outcome-report_3154, secondary-report_1568, delivery_1500, outcome-report_3156, secondary-report_1569, counterfactual:ad_58:scope_774:minus_one_outcome, counterfactual:ad_61:scope_774:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1499, outcome-report_3154, secondary-report_1568, delivery_1500, outcome-report_3156, secondary-report_1569

## case_214

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1507, outcome-report_3170, secondary-report_1576, delivery_1508, outcome-report_3172, secondary-report_1577, counterfactual:ad_85:scope_778:minus_one_outcome, counterfactual:ad_86:scope_778:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1507, outcome-report_3170, secondary-report_1576, delivery_1508, outcome-report_3172, secondary-report_1577

## case_215

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1513, outcome-report_3182, secondary-report_1582, delivery_1514, outcome-report_3184, secondary-report_1583, counterfactual:ad_81:scope_781:minus_one_outcome, counterfactual:ad_82:scope_781:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1513, outcome-report_3182, secondary-report_1582, delivery_1514, outcome-report_3184, secondary-report_1583

## case_216

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:fold8-quick-share-2640137879781161.mp4
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_216, delivery_2084, outcome-report_5223, secondary-report_2135, ad-limit_784, delivery_2083, outcome-report_5222, secondary-report_2134, ad-limit_783
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_217

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2086, outcome-report_4383, secondary-report_2137, delivery_2087, outcome-report_4385, secondary-report_2138
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2086, outcome-report_4383, secondary-report_2137, delivery_2087, outcome-report_4385, secondary-report_2138

## case_218

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_967, outcome-report_1981, secondary-report_1036, delivery_968, outcome-report_1983, secondary-report_1037, counterfactual:ad_81:scope_429:minus_one_outcome, counterfactual:ad_82:scope_429:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_967, outcome-report_1981, secondary-report_1036, delivery_968, outcome-report_1983, secondary-report_1037

## case_219

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_219, delivery_539, outcome-report_1134, secondary-report_629, delivery_540, outcome-report_1136, secondary-report_630
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_221

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2395, outcome-report_5026, secondary-report_2406, ad-limit_518, delivery_2396, outcome-report_5028, secondary-report_2407, ad-limit_519
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2395, outcome-report_5026, secondary-report_2406, ad-limit_518, delivery_2396, outcome-report_5028, secondary-report_2407, ad-limit_519
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2395, outcome-report_5026, secondary-report_2406, ad-limit_518, delivery_2396, outcome-report_5028, secondary-report_2407, ad-limit_519, counterfactual:ad_139:scope_1396:minus_one_outcome, counterfactual:ad_140:scope_1397:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_222

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_222, delivery_591, outcome-report_1238, secondary-report_682, delivery_590, outcome-report_1236, secondary-report_681
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:calico-critters-cozy-cottage-1540755104503237.mp4
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_224

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2397, outcome-report_5030, secondary-report_2408, ad-limit_522, delivery_2398, outcome-report_5032, secondary-report_2409, ad-limit_523, delivery_2399, outcome-report_5034, secondary-report_2410, counterfactual:ad_97:scope_1398:minus_one_outcome, counterfactual:ad_98:scope_1399:minus_one_outcome, counterfactual:ad_99:scope_1398:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_225

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `2`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_971, outcome-report_1988, secondary-report_1040, ad-limit_91, delivery_970, outcome-report_1989, secondary-report_1039
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_971, outcome-report_1988, secondary-report_1040, ad-limit_91, delivery_970, outcome-report_1989, secondary-report_1039, counterfactual:ad_71:scope_432:minus_one_outcome
  - `obligation_3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_971, outcome-report_1988, secondary-report_1040, ad-limit_91, delivery_970, outcome-report_1989, secondary-report_1039
  - `obligation_4` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_971, outcome-report_1988, secondary-report_1040, ad-limit_91, delivery_970, outcome-report_1989, secondary-report_1039
  - `gap` `unresolved_gap`: **unresolved**; The question asks for a timestamp or decision rule regarding the booking deadline, which is not explicitly covered by the obligations.; refs: none

## case_226

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_972, outcome-report_1992, secondary-report_1041, delivery_973, outcome-report_1994, secondary-report_1042, counterfactual:ad_75:scope_433:minus_one_outcome, counterfactual:ad_76:scope_433:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_972, outcome-report_1992, secondary-report_1041, delivery_973, outcome-report_1994, secondary-report_1042

## case_227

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_975, outcome-report_2000, secondary-report_1044, delivery_976, outcome-report_1999, secondary-report_1045, ad-limit_92, counterfactual:ad_124:scope_435:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_975, outcome-report_2000, secondary-report_1044, delivery_976, outcome-report_1999, secondary-report_1045, ad-limit_92
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_975, outcome-report_2000, secondary-report_1044, delivery_976, outcome-report_1999, secondary-report_1045, ad-limit_92, counterfactual:ad_124:scope_435:minus_one_outcome
  - `4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_975, outcome-report_2000, secondary-report_1044, delivery_976, outcome-report_1999, secondary-report_1045, ad-limit_92

## case_228

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tools-that-fit-15s-2671352843267916.mp4
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_228, delivery_2091, outcome-report_5233, secondary-report_2141, ad-limit_814, delivery_2090, outcome-report_5232, secondary-report_2140, ad-limit_813
  - `3` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_2091, outcome-report_5233, secondary-report_2141, ad-limit_814, delivery_2090, outcome-report_5232, secondary-report_2140, ad-limit_813
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_229

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2093, outcome-report_4397, secondary-report_2143, delivery_2094, outcome-report_4399, secondary-report_2144
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2093, outcome-report_4397, secondary-report_2143, delivery_2094, outcome-report_4399, secondary-report_2144
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:secret-santa-jeff-6s-1654608049659933.mp4, media:secret-santa-shushing-santa-10s-4489686971290814.mp4

## case_231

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_980, outcome-report_2010, secondary-report_1049, delivery_981, outcome-report_2012, secondary-report_1050, counterfactual:ad_24:scope_438:minus_one_outcome, counterfactual:ad_25:scope_438:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_980, outcome-report_2010, secondary-report_1049, delivery_981, outcome-report_2012, secondary-report_1050
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:api-platform-guide-908447204974668.jpg, media:api-platform-finserv-guide-4126846444292440.jpg
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_980, outcome-report_2010, secondary-report_1049, delivery_981, outcome-report_2012, secondary-report_1050
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_980, outcome-report_2010, secondary-report_1049, delivery_981, outcome-report_2012, secondary-report_1050

## case_232

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_984, outcome-report_2017, secondary-report_1053, ad-limit_93, delivery_983, outcome-report_2018, secondary-report_1052, counterfactual:ad_101:scope_440:minus_one_outcome
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_984, outcome-report_2017, secondary-report_1053, ad-limit_93, delivery_983, outcome-report_2018, secondary-report_1052

## case_233

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_771, outcome-report_1541, secondary-report_840, ad-limit_31, delivery_773, outcome-report_1545, secondary-report_842, delivery_772, outcome-report_1543, secondary-report_841
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_771, outcome-report_1541, secondary-report_840, ad-limit_31, delivery_773, outcome-report_1545, secondary-report_842, delivery_772, outcome-report_1543, secondary-report_841
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_771, outcome-report_1541, secondary-report_840, ad-limit_31, delivery_773, outcome-report_1545, secondary-report_842, delivery_772, outcome-report_1543, secondary-report_841, counterfactual:ad_28:scope_301:minus_one_outcome, counterfactual:ad_29:scope_301:minus_one_outcome, counterfactual:ad_29:scope_302:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_771, outcome-report_1541, secondary-report_840, ad-limit_31, delivery_773, outcome-report_1545, secondary-report_842, delivery_772, outcome-report_1543, secondary-report_841

## case_234

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1522, outcome-report_3201, secondary-report_1591, delivery_1524, outcome-report_3205, secondary-report_1593, delivery_1523, outcome-report_3203, secondary-report_1592, delivery_1525, outcome-report_3207, secondary-report_1594, counterfactual:ad_113:scope_787:minus_one_outcome, counterfactual:ad_113:scope_788:minus_one_outcome, counterfactual:ad_114:scope_787:minus_one_outcome, counterfactual:ad_114:scope_788:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1522, outcome-report_3201, secondary-report_1591, delivery_1524, outcome-report_3205, secondary-report_1593, delivery_1523, outcome-report_3203, secondary-report_1592, delivery_1525, outcome-report_3207, secondary-report_1594

## case_235

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_986, outcome-report_2026, secondary-report_1055, delivery_987, outcome-report_2025, secondary-report_1056, ad-limit_94

## case_236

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2098, outcome-report_4408, secondary-report_2147, ad-limit_629, delivery_2097, outcome-report_4406, secondary-report_2146, ad-limit_626
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:scheduled-pickup-1094349916323568.mp4
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2098, outcome-report_4408, secondary-report_2147, ad-limit_629, delivery_2097, outcome-report_4406, secondary-report_2146, ad-limit_626, counterfactual:ad_12:scope_1179:minus_one_outcome, counterfactual:ad_13:scope_1179:minus_one_outcome

## case_237

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2100, outcome-report_4412, secondary-report_2149, ad-limit_677, delivery_2101, outcome-report_4414, secondary-report_2150, ad-limit_674

## case_238

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_989, outcome-report_2035, secondary-report_1058, delivery_990, outcome-report_2033, secondary-report_1059, ad-limit_95
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_989, outcome-report_2035, secondary-report_1058, delivery_990, outcome-report_2033, secondary-report_1059, ad-limit_95, counterfactual:ad_97:scope_444:minus_one_outcome, counterfactual:ad_98:scope_444:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_240

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2103, outcome-report_4418, secondary-report_2152, delivery_2104, outcome-report_4420, secondary-report_2153
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2103, outcome-report_4418, secondary-report_2152, delivery_2104, outcome-report_4420, secondary-report_2153

## case_241

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_241, delivery_2108, outcome-report_5255, secondary-report_2156, ad-limit_880, delivery_2107, outcome-report_5254, secondary-report_2155, ad-limit_879
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2108, outcome-report_5255, secondary-report_2156, ad-limit_880, delivery_2107, outcome-report_5254, secondary-report_2155, ad-limit_879
  - `4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2108, outcome-report_5255, secondary-report_2156, ad-limit_880, delivery_2107, outcome-report_5254, secondary-report_2155, ad-limit_879, counterfactual:ad_210:scope_1186:minus_one_outcome, counterfactual:ad_211:scope_1186:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_242

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2110, outcome-report_4433, secondary-report_2158, delivery_2111, outcome-report_4435, secondary-report_2159
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:app-early-access-1829335934289583.jpg, media:app-exclusive-drops-1080446293931056.jpg
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2110, outcome-report_4433, secondary-report_2158, delivery_2111, outcome-report_4435, secondary-report_2159

## case_243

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_994, outcome-report_2043, secondary-report_1063, delivery_995, outcome-report_2045, secondary-report_1064, counterfactual:ad_123:scope_447:minus_one_outcome, counterfactual:ad_124:scope_447:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_994, outcome-report_2043, secondary-report_1063, delivery_995, outcome-report_2045, secondary-report_1064
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:coastal-sport-open-earbuds-2400310990780695.jpg, media:coastal-quietcomfort-headphones-4530401040552792.mp4
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_994, outcome-report_2043, secondary-report_1063, delivery_995, outcome-report_2045, secondary-report_1064

## case_244

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_553, outcome-report_1162, secondary-report_643, delivery_552, outcome-report_1160, secondary-report_642
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:api-platform-guide-908447204974668.jpg

## case_245

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_997, outcome-report_2052, secondary-report_1066, ad-limit_743, delivery_998, outcome-report_2051, secondary-report_1067, ad-limit_745
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_997, outcome-report_2052, secondary-report_1066, ad-limit_743, delivery_998, outcome-report_2051, secondary-report_1067, ad-limit_745
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_246

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_246, delivery_2113, outcome-report_5246, secondary-report_2161, ad-limit_855, delivery_2114, outcome-report_5247, secondary-report_2162, ad-limit_856
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2113, outcome-report_5246, secondary-report_2161, ad-limit_855, delivery_2114, outcome-report_5247, secondary-report_2162, ad-limit_856, video-segment_594, video-segment_595, video-segment_596, video-segment_591, video-segment_592, video-segment_593, counterfactual:ad_206:scope_1190:minus_one_outcome, counterfactual:ad_207:scope_1190:minus_one_outcome
  - `4` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2113, outcome-report_5246, secondary-report_2161, ad-limit_855, delivery_2114, outcome-report_5247, secondary-report_2162, ad-limit_856
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_247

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1000, outcome-report_2056, secondary-report_1069, ad-limit_731, delivery_1001, outcome-report_2058, secondary-report_1070, ad-limit_733
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1000, outcome-report_2056, secondary-report_1069, ad-limit_731, delivery_1001, outcome-report_2058, secondary-report_1070, ad-limit_733
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1000, outcome-report_2056, secondary-report_1069, ad-limit_731, delivery_1001, outcome-report_2058, secondary-report_1070, ad-limit_733
  - `obligation_5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1000, outcome-report_2056, secondary-report_1069, ad-limit_731, delivery_1001, outcome-report_2058, secondary-report_1070, ad-limit_733

## case_249

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_249, delivery_1531, outcome-report_5218, secondary-report_1600, ad-limit_771, delivery_1532, outcome-report_5219, secondary-report_1601, ad-limit_772
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:scheduled-pickup-1094349916323568.mp4
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1531, outcome-report_5218, secondary-report_1600, ad-limit_771, delivery_1532, outcome-report_5219, secondary-report_1601, ad-limit_772
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_250

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_597, outcome-report_1250, secondary-report_689, delivery_596, outcome-report_1248, secondary-report_688
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:ai-cost-ownership-2699190287187759.jpg

## case_251

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_251, delivery_687, outcome-report_1430, secondary-report_784, delivery_688, outcome-report_1432, secondary-report_785
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:creme-bars-15s-1419606686685883.mp4

## case_253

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
- Execution steps: `retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1003, outcome-report_2066, secondary-report_1072, delivery_1004, outcome-report_2064, secondary-report_1073, ad-limit_96, counterfactual:ad_67:scope_453:minus_one_outcome, counterfactual:ad_68:scope_453:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1003, outcome-report_2066, secondary-report_1072, delivery_1004, outcome-report_2064, secondary-report_1073, ad-limit_96
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1003, outcome-report_2066, secondary-report_1072, delivery_1004, outcome-report_2064, secondary-report_1073, ad-limit_96
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_254

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1005, outcome-report_2070, secondary-report_1074, delivery_1006, outcome-report_2069, secondary-report_1075, ad-limit_97, counterfactual:ad_128:scope_454:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1005, outcome-report_2070, secondary-report_1074, delivery_1006, outcome-report_2069, secondary-report_1075, ad-limit_97
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1005, outcome-report_2070, secondary-report_1074, delivery_1006, outcome-report_2069, secondary-report_1075, ad-limit_97
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1005, outcome-report_2070, secondary-report_1074, delivery_1006, outcome-report_2069, secondary-report_1075, ad-limit_97

## case_255

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1541, outcome-report_3240, secondary-report_1610, delivery_1542, outcome-report_3242, secondary-report_1611, counterfactual:ad_58:scope_798:minus_one_outcome, counterfactual:ad_61:scope_798:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1541, outcome-report_3240, secondary-report_1610, delivery_1542, outcome-report_3242, secondary-report_1611

## case_256

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1546, outcome-report_3250, secondary-report_1615, ad-limit_231, delivery_1545, outcome-report_3248, secondary-report_1614, ad-limit_230, delivery_1547, outcome-report_3252, secondary-report_1616
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1546, outcome-report_3250, secondary-report_1615, ad-limit_231, delivery_1545, outcome-report_3248, secondary-report_1614, ad-limit_230, delivery_1547, outcome-report_3252, secondary-report_1616, counterfactual:ad_85:scope_800:minus_one_outcome, counterfactual:ad_86:scope_800:minus_one_outcome, counterfactual:ad_86:scope_801:minus_one_outcome
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1546, outcome-report_3250, secondary-report_1615, ad-limit_231, delivery_1545, outcome-report_3248, secondary-report_1614, ad-limit_230, delivery_1547, outcome-report_3252, secondary-report_1616
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_257

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2116, outcome-report_4445, secondary-report_2164, delivery_2117, outcome-report_4447, secondary-report_2165
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:battle-royale-app-1697032385453118.jpg, media:football-season-app-1321092556798997.jpg
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2116, outcome-report_4445, secondary-report_2164, delivery_2117, outcome-report_4447, secondary-report_2165, counterfactual:ad_63:scope_1192:minus_one_outcome, counterfactual:ad_64:scope_1192:minus_one_outcome
  - `4` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2116, outcome-report_4445, secondary-report_2164, delivery_2117, outcome-report_4447, secondary-report_2165

## case_258

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1548, outcome-report_3255, secondary-report_1617, ad-limit_232, delivery_1549, outcome-report_3257, secondary-report_1618, ad-limit_233, delivery_1550, outcome-report_3259, secondary-report_1619
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1548, outcome-report_3255, secondary-report_1617, ad-limit_232, delivery_1549, outcome-report_3257, secondary-report_1618, ad-limit_233, delivery_1550, outcome-report_3259, secondary-report_1619, counterfactual:ad_107:scope_802:minus_one_outcome, counterfactual:ad_108:scope_802:minus_one_outcome, counterfactual:ad_108:scope_803:minus_one_outcome
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1548, outcome-report_3255, secondary-report_1617, ad-limit_232, delivery_1549, outcome-report_3257, secondary-report_1618, ad-limit_233, delivery_1550, outcome-report_3259, secondary-report_1619
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_260

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1010, outcome-report_2082, secondary-report_1079, delivery_1011, outcome-report_2081, secondary-report_1080, ad-limit_98, counterfactual:ad_47:scope_457:minus_one_outcome
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1010, outcome-report_2082, secondary-report_1079, delivery_1011, outcome-report_2081, secondary-report_1080, ad-limit_98

## case_261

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1551, outcome-report_3262, secondary-report_1620, ad-limit_234, delivery_1552, outcome-report_3264, secondary-report_1621, ad-limit_235, delivery_1553, outcome-report_3266, secondary-report_1622, counterfactual:ad_01:scope_804:minus_one_outcome, counterfactual:ad_05:scope_804:minus_one_outcome, counterfactual:ad_05:scope_805:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1551, outcome-report_3262, secondary-report_1620, ad-limit_234, delivery_1552, outcome-report_3264, secondary-report_1621, ad-limit_235, delivery_1553, outcome-report_3266, secondary-report_1622
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1551, outcome-report_3262, secondary-report_1620, ad-limit_234, delivery_1552, outcome-report_3264, secondary-report_1621, ad-limit_235, delivery_1553, outcome-report_3266, secondary-report_1622

## case_263

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1013, outcome-report_2090, secondary-report_1082, delivery_1014, outcome-report_2089, secondary-report_1083, ad-limit_99
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1013, outcome-report_2090, secondary-report_1082, delivery_1014, outcome-report_2089, secondary-report_1083, ad-limit_99

## case_264

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2400, outcome-report_5036, secondary-report_2411, ad-limit_526, delivery_2401, outcome-report_5038, secondary-report_2412, ad-limit_527
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2400, outcome-report_5036, secondary-report_2411, ad-limit_526, delivery_2401, outcome-report_5038, secondary-report_2412, ad-limit_527
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_265

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1558, outcome-report_3278, secondary-report_1627, ad-limit_239, delivery_1557, outcome-report_3276, secondary-report_1626, ad-limit_238, delivery_1559, outcome-report_3280, secondary-report_1628
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1558, outcome-report_3278, secondary-report_1627, ad-limit_239, delivery_1557, outcome-report_3276, secondary-report_1626, ad-limit_238, delivery_1559, outcome-report_3280, secondary-report_1628, counterfactual:ad_33:scope_808:minus_one_outcome, counterfactual:ad_34:scope_808:minus_one_outcome, counterfactual:ad_34:scope_809:minus_one_outcome
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1558, outcome-report_3278, secondary-report_1627, ad-limit_239, delivery_1557, outcome-report_3276, secondary-report_1626, ad-limit_238, delivery_1559, outcome-report_3280, secondary-report_1628

## case_266

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1560, outcome-report_3283, secondary-report_1629, ad-limit_240, delivery_1561, outcome-report_3285, secondary-report_1630, ad-limit_241, delivery_1562, outcome-report_3287, secondary-report_1631
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1560, outcome-report_3283, secondary-report_1629, ad-limit_240, delivery_1561, outcome-report_3285, secondary-report_1630, ad-limit_241, delivery_1562, outcome-report_3287, secondary-report_1631, counterfactual:ad_54:scope_810:minus_one_outcome, counterfactual:ad_55:scope_810:minus_one_outcome, counterfactual:ad_55:scope_811:minus_one_outcome
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1560, outcome-report_3283, secondary-report_1629, ad-limit_240, delivery_1561, outcome-report_3285, secondary-report_1630, ad-limit_241, delivery_1562, outcome-report_3287, secondary-report_1631

## case_267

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2119, outcome-report_4451, secondary-report_2167, delivery_2120, outcome-report_4453, secondary-report_2168
  - `2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2119, outcome-report_4451, secondary-report_2167, delivery_2120, outcome-report_4453, secondary-report_2168
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_268

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:automate-release-notes-1123269653856922.mp4
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_268, delivery_2122, outcome-report_5238, secondary-report_2170, ad-limit_831, delivery_2123, outcome-report_5239, secondary-report_2171, ad-limit_832
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2122, outcome-report_5238, secondary-report_2170, ad-limit_831, delivery_2123, outcome-report_5239, secondary-report_2171, ad-limit_832
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2122, outcome-report_5238, secondary-report_2170, ad-limit_831, delivery_2123, outcome-report_5239, secondary-report_2171, ad-limit_832, video-segment_570, video-segment_571, video-segment_572, video-segment_567, video-segment_568, video-segment_569, counterfactual:ad_202:scope_1196:minus_one_outcome, counterfactual:ad_203:scope_1196:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_270

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1564, outcome-report_3292, secondary-report_1633, delivery_1566, outcome-report_3296, secondary-report_1635, delivery_1563, outcome-report_3290, secondary-report_1632, delivery_1565, outcome-report_3294, secondary-report_1634, counterfactual:ad_101:scope_812:minus_one_outcome, counterfactual:ad_101:scope_813:minus_one_outcome, counterfactual:ad_102:scope_812:minus_one_outcome, counterfactual:ad_102:scope_813:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1564, outcome-report_3292, secondary-report_1633, delivery_1566, outcome-report_3296, secondary-report_1635, delivery_1563, outcome-report_3290, secondary-report_1632, delivery_1565, outcome-report_3294, secondary-report_1634

## case_272

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1019, outcome-report_2105, secondary-report_1088, delivery_1020, outcome-report_2104, secondary-report_1089
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1019, outcome-report_2105, secondary-report_1088, delivery_1020, outcome-report_2104, secondary-report_1089

## case_273

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2125, outcome-report_4463, secondary-report_2173, delivery_2126, outcome-report_4465, secondary-report_2174
  - `2` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2125, outcome-report_4463, secondary-report_2173, delivery_2126, outcome-report_4465, secondary-report_2174, counterfactual:ad_50:scope_1199:minus_one_outcome, counterfactual:ad_51:scope_1199:minus_one_outcome

## case_274

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2129, outcome-report_4472, secondary-report_2176, delivery_2130, outcome-report_4474, secondary-report_2177
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2129, outcome-report_4472, secondary-report_2176, delivery_2130, outcome-report_4474, secondary-report_2177

## case_275

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:discover-kangoo-28046608111677272.jpg, media:kangoo-electric-test-drive-958576530566999.jpg
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_719, outcome-report_1494, secondary-report_816, delivery_720, outcome-report_1496, secondary-report_817, counterfactual:ad_75:scope_257:minus_one_outcome, counterfactual:ad_76:scope_257:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_276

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2133, outcome-report_4480, secondary-report_2179, delivery_2134, outcome-report_4482, secondary-report_2180
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2133, outcome-report_4480, secondary-report_2179, delivery_2134, outcome-report_4482, secondary-report_2180
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:ai-factory-build-1713723466935127.jpg, media:ai-factory-roi-1124811817134233.jpg
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_277

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2136, outcome-report_4486, secondary-report_2182, delivery_2137, outcome-report_4488, secondary-report_2183
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2136, outcome-report_4486, secondary-report_2182, delivery_2137, outcome-report_4488, secondary-report_2183

## case_281

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1028, outcome-report_2125, secondary-report_1097, delivery_1029, outcome-report_2123, secondary-report_1098, ad-limit_100
  - `2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_282

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1031, outcome-report_2130, secondary-report_1100, ad-limit_746, delivery_1032, outcome-report_2132, secondary-report_1101, ad-limit_748
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1031, outcome-report_2130, secondary-report_1100, ad-limit_746, delivery_1032, outcome-report_2132, secondary-report_1101, ad-limit_748, ad_33|scope_471, ad_34|scope_471
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_283

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2140, outcome-report_4494, secondary-report_2185, delivery_2141, outcome-report_4496, secondary-report_2186
  - `2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2140, outcome-report_4494, secondary-report_2185, delivery_2141, outcome-report_4496, secondary-report_2186
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2140, outcome-report_4494, secondary-report_2185, delivery_2141, outcome-report_4496, secondary-report_2186
  - `4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2140, outcome-report_4494, secondary-report_2185, delivery_2141, outcome-report_4496, secondary-report_2186, counterfactual:ad_41:scope_1210:minus_one_outcome, counterfactual:ad_42:scope_1210:minus_one_outcome

## case_285

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2144, outcome-report_4503, secondary-report_2188, delivery_2145, outcome-report_4505, secondary-report_2189
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2144, outcome-report_4503, secondary-report_2188, delivery_2145, outcome-report_4505, secondary-report_2189, counterfactual:ad_123:scope_1213:minus_one_outcome, counterfactual:ad_124:scope_1213:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_287

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2149, outcome-report_4513, secondary-report_2192, delivery_2148, outcome-report_4511, secondary-report_2191
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2149, outcome-report_4513, secondary-report_2192, delivery_2148, outcome-report_4511, secondary-report_2191

## case_288

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2152, outcome-report_4520, secondary-report_2194, delivery_2153, outcome-report_4522, secondary-report_2195
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2152, outcome-report_4520, secondary-report_2194, delivery_2153, outcome-report_4522, secondary-report_2195, counterfactual:ad_28:scope_1220:minus_one_outcome, counterfactual:ad_29:scope_1220:minus_one_outcome

## case_289

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1576, outcome-report_3317, secondary-report_1645, delivery_1578, outcome-report_3321, secondary-report_1647, delivery_1577, outcome-report_3319, secondary-report_1646, delivery_1579, outcome-report_3323, secondary-report_1648, counterfactual:ad_135:scope_821:minus_one_outcome, counterfactual:ad_135:scope_822:minus_one_outcome, counterfactual:ad_136:scope_821:minus_one_outcome, counterfactual:ad_136:scope_822:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1576, outcome-report_3317, secondary-report_1645, delivery_1578, outcome-report_3321, secondary-report_1647, delivery_1577, outcome-report_3319, secondary-report_1646, delivery_1579, outcome-report_3323, secondary-report_1648

## case_290

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1582, outcome-report_3329, secondary-report_1651, ad-limit_253, delivery_1583, outcome-report_3331, secondary-report_1652, ad-limit_255, counterfactual:ad_127:scope_824:plus_one_secondary_event, counterfactual:ad_128:scope_825:plus_one_secondary_event, counterfactual:ad_127:scope_824:minus_one_outcome, counterfactual:ad_128:scope_825:minus_one_outcome
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1582, outcome-report_3329, secondary-report_1651, ad-limit_253, delivery_1583, outcome-report_3331, secondary-report_1652, ad-limit_255
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1582, outcome-report_3329, secondary-report_1651, ad-limit_253, delivery_1583, outcome-report_3331, secondary-report_1652, ad-limit_255
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1582, outcome-report_3329, secondary-report_1651, ad-limit_253, delivery_1583, outcome-report_3331, secondary-report_1652, ad-limit_255
  - `5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1582, outcome-report_3329, secondary-report_1651, ad-limit_253, delivery_1583, outcome-report_3331, secondary-report_1652, ad-limit_255

## case_291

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1037, outcome-report_2143, secondary-report_1106, ad-limit_761, delivery_1038, outcome-report_2145, secondary-report_1107, ad-limit_763
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1037, outcome-report_2143, secondary-report_1106, ad-limit_761, delivery_1038, outcome-report_2145, secondary-report_1107, ad-limit_763
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1037, outcome-report_2143, secondary-report_1106, ad-limit_761, delivery_1038, outcome-report_2145, secondary-report_1107, ad-limit_763
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_293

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_758, outcome-report_1515, secondary-report_827, delivery_757, outcome-report_1513, secondary-report_826, delivery_756, outcome-report_1511, secondary-report_825, ad-limit_16
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_758, outcome-report_1515, secondary-report_827, delivery_757, outcome-report_1513, secondary-report_826, delivery_756, outcome-report_1511, secondary-report_825, ad-limit_16
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_758, outcome-report_1515, secondary-report_827, delivery_757, outcome-report_1513, secondary-report_826, delivery_756, outcome-report_1511, secondary-report_825, ad-limit_16
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_294

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_559, outcome-report_1174, secondary-report_649, delivery_558, outcome-report_1172, secondary-report_648
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_559, outcome-report_1174, secondary-report_649, delivery_558, outcome-report_1172, secondary-report_648
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_295

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1586, outcome-report_3337, secondary-report_1655, delivery_1587, outcome-report_3339, secondary-report_1656, counterfactual:ad_01:scope_828:minus_one_outcome, counterfactual:ad_05:scope_828:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1586, outcome-report_3337, secondary-report_1655, delivery_1587, outcome-report_3339, secondary-report_1656

## case_296

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2402, outcome-report_5040, secondary-report_2413, delivery_2403, outcome-report_5042, secondary-report_2414, counterfactual:ad_123:scope_1402:plus_one_secondary_event, counterfactual:ad_124:scope_1402:plus_one_secondary_event
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2402, outcome-report_5040, secondary-report_2413, delivery_2403, outcome-report_5042, secondary-report_2414
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_297

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1592, outcome-report_3349, secondary-report_1661, delivery_1594, outcome-report_3353, secondary-report_1663, delivery_1593, outcome-report_3351, secondary-report_1662, delivery_1595, outcome-report_3355, secondary-report_1664, counterfactual:ad_127:scope_831:minus_one_outcome, counterfactual:ad_127:scope_832:minus_one_outcome, counterfactual:ad_128:scope_831:minus_one_outcome, counterfactual:ad_128:scope_832:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1592, outcome-report_3349, secondary-report_1661, delivery_1594, outcome-report_3353, secondary-report_1663, delivery_1593, outcome-report_3351, secondary-report_1662, delivery_1595, outcome-report_3355, secondary-report_1664

## case_298

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1040, outcome-report_2152, secondary-report_1109, delivery_1041, outcome-report_2151, secondary-report_1110, ad-limit_101, counterfactual:ad_34:scope_477:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1040, outcome-report_2152, secondary-report_1109, delivery_1041, outcome-report_2151, secondary-report_1110, ad-limit_101
  - `obligation_3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1040, outcome-report_2152, secondary-report_1109, delivery_1041, outcome-report_2151, secondary-report_1110, ad-limit_101
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1040, outcome-report_2152, secondary-report_1109, delivery_1041, outcome-report_2151, secondary-report_1110, ad-limit_101
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_299

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1042, outcome-report_2155, secondary-report_1111, delivery_1043, outcome-report_2157, secondary-report_1112, counterfactual:ad_135:scope_478:minus_one_outcome, counterfactual:ad_136:scope_478:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1042, outcome-report_2155, secondary-report_1111, delivery_1043, outcome-report_2157, secondary-report_1112

## case_300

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2156, outcome-report_4529, secondary-report_2197, delivery_2157, outcome-report_4531, secondary-report_2198
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2156, outcome-report_4529, secondary-report_2197, delivery_2157, outcome-report_4531, secondary-report_2198
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:share-a-payment-link-1683921193299585.mp4, media:get-paid-without-code-956203527035969.mp4
  - `obligation_4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2156, outcome-report_4529, secondary-report_2197, delivery_2157, outcome-report_4531, secondary-report_2198

## case_302

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_302, delivery_678, outcome-report_1412, secondary-report_773, delivery_679, outcome-report_1414, secondary-report_774
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:soundgear-sisters-getaway-1148597707925628.mp4
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_303

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2160, outcome-report_4538, secondary-report_2200, ad-limit_668, delivery_2161, outcome-report_4540, secondary-report_2201, ad-limit_671, counterfactual:ad_33:scope_1225:minus_one_outcome, counterfactual:ad_34:scope_1225:minus_one_outcome

## case_304

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2163, outcome-report_4544, secondary-report_2203, delivery_2164, outcome-report_4546, secondary-report_2204
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:coastal-sport-open-earbuds-2400310990780695.jpg, media:coastal-quietcomfort-headphones-4530401040552792.mp4
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2163, outcome-report_4544, secondary-report_2203, delivery_2164, outcome-report_4546, secondary-report_2204

## case_305

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_305, delivery_2167, outcome-report_5259, secondary-report_2207, ad-limit_892, delivery_2166, outcome-report_5258, secondary-report_2206, ad-limit_891
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2167, outcome-report_5259, secondary-report_2207, ad-limit_892, delivery_2166, outcome-report_5258, secondary-report_2206, ad-limit_891
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_306

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2169, outcome-report_4556, secondary-report_2209, delivery_2170, outcome-report_4558, secondary-report_2210
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2169, outcome-report_4556, secondary-report_2209, delivery_2170, outcome-report_4558, secondary-report_2210, counterfactual:ad_63:scope_1232:minus_one_outcome, counterfactual:ad_64:scope_1232:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_307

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1045, outcome-report_2161, secondary-report_1114, ad-limit_716, delivery_1046, outcome-report_2163, secondary-report_1115, ad-limit_718, ad_41|scope_480, ad_42|scope_480
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1045, outcome-report_2161, secondary-report_1114, ad-limit_716, delivery_1046, outcome-report_2163, secondary-report_1115, ad-limit_718
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1045, outcome-report_2161, secondary-report_1114, ad-limit_716, delivery_1046, outcome-report_2163, secondary-report_1115, ad-limit_718
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_308

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1048, outcome-report_2171, secondary-report_1117, ad-limit_734, delivery_1049, outcome-report_2170, secondary-report_1118, ad-limit_736, ad_131|scope_482, ad_132|scope_482
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1048, outcome-report_2171, secondary-report_1117, ad-limit_734, delivery_1049, outcome-report_2170, secondary-report_1118, ad-limit_736
  - `3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1048, outcome-report_2171, secondary-report_1117, ad-limit_734, delivery_1049, outcome-report_2170, secondary-report_1118, ad-limit_736
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_309

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1051, outcome-report_2175, secondary-report_1120, delivery_1052, outcome-report_2177, secondary-report_1121, counterfactual:ad_37:scope_484:minus_one_outcome, counterfactual:ad_38:scope_484:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1051, outcome-report_2175, secondary-report_1120, delivery_1052, outcome-report_2177, secondary-report_1121

## case_311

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1054, outcome-report_2183, secondary-report_1123, delivery_1055, outcome-report_2182, secondary-report_1124, ad-limit_102, counterfactual:ad_132:scope_486:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1054, outcome-report_2183, secondary-report_1123, delivery_1055, outcome-report_2182, secondary-report_1124, ad-limit_102
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1054, outcome-report_2183, secondary-report_1123, delivery_1055, outcome-report_2182, secondary-report_1124, ad-limit_102
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_312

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1602, outcome-report_3369, secondary-report_1671, ad-limit_269, delivery_1603, outcome-report_3371, secondary-report_1672, ad-limit_271, counterfactual:ad_67:scope_838:plus_one_secondary_event, counterfactual:ad_68:scope_839:plus_one_secondary_event, counterfactual:ad_67:scope_838:minus_one_outcome, counterfactual:ad_68:scope_839:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1602, outcome-report_3369, secondary-report_1671, ad-limit_269, delivery_1603, outcome-report_3371, secondary-report_1672, ad-limit_271
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1602, outcome-report_3369, secondary-report_1671, ad-limit_269, delivery_1603, outcome-report_3371, secondary-report_1672, ad-limit_271
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1602, outcome-report_3369, secondary-report_1671, ad-limit_269, delivery_1603, outcome-report_3371, secondary-report_1672, ad-limit_271
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1602, outcome-report_3369, secondary-report_1671, ad-limit_269, delivery_1603, outcome-report_3371, secondary-report_1672, ad-limit_271

## case_313

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2404, outcome-report_5044, secondary-report_2415, ad-limit_530, delivery_2405, outcome-report_5046, secondary-report_2416, ad-limit_531, delivery_2406, outcome-report_5048, secondary-report_2417
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none

## case_314

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2173, outcome-report_4564, secondary-report_2212, delivery_2174, outcome-report_4566, secondary-report_2213
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2173, outcome-report_4564, secondary-report_2212, delivery_2174, outcome-report_4566, secondary-report_2213, counterfactual:ad_139:scope_1235:minus_one_outcome, counterfactual:ad_140:scope_1235:minus_one_outcome

## case_315

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1056, outcome-report_2189, secondary-report_1125, delivery_1057, outcome-report_2187, secondary-report_1126, ad-limit_103, counterfactual:ad_117:scope_487:minus_one_outcome, counterfactual:ad_118:scope_487:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1056, outcome-report_2189, secondary-report_1125, delivery_1057, outcome-report_2187, secondary-report_1126, ad-limit_103
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_316

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1604, outcome-report_3373, secondary-report_1673, delivery_1605, outcome-report_3375, secondary-report_1674, delivery_1607, outcome-report_3379, secondary-report_1676, counterfactual:ad_24:scope_840:minus_one_outcome, counterfactual:ad_24:scope_841:minus_one_outcome, counterfactual:ad_25:scope_843:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1604, outcome-report_3373, secondary-report_1673, delivery_1605, outcome-report_3375, secondary-report_1674, delivery_1607, outcome-report_3379, secondary-report_1676

## case_317

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_556, outcome-report_1168, secondary-report_646, delivery_555, outcome-report_1166, secondary-report_645
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_556, outcome-report_1168, secondary-report_646, delivery_555, outcome-report_1166, secondary-report_645
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_318

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_568, outcome-report_1192, secondary-report_659, delivery_567, outcome-report_1190, secondary-report_658
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:android-trade-in-1059952120380116.jpg

## case_319

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2409, outcome-report_5054, secondary-report_2420, delivery_2407, outcome-report_5050, secondary-report_2418, ad-limit_534, delivery_2408, outcome-report_5052, secondary-report_2419, ad-limit_535, counterfactual:ad_154:scope_1405:minus_one_outcome, counterfactual:ad_37:scope_1405:minus_one_outcome, counterfactual:ad_38:scope_1406:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_320

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2410, outcome-report_5056, secondary-report_2421, ad-limit_538, delivery_2411, outcome-report_5058, secondary-report_2422, ad-limit_539, delivery_2412, outcome-report_5060, secondary-report_2423
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2410, outcome-report_5056, secondary-report_2421, ad-limit_538, delivery_2411, outcome-report_5058, secondary-report_2422, ad-limit_539, delivery_2412, outcome-report_5060, secondary-report_2423
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_322

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1059, outcome-report_2193, secondary-report_1128, delivery_1058, outcome-report_2191, secondary-report_1127, counterfactual:ad_101:scope_488:minus_one_outcome, counterfactual:ad_102:scope_488:minus_one_outcome
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1059, outcome-report_2193, secondary-report_1128, delivery_1058, outcome-report_2191, secondary-report_1127
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1059, outcome-report_2193, secondary-report_1128, delivery_1058, outcome-report_2191, secondary-report_1127
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1059, outcome-report_2193, secondary-report_1128, delivery_1058, outcome-report_2191, secondary-report_1127

## case_323

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1061, outcome-report_5211, secondary-report_1130, delivery_1062, outcome-report_2199, secondary-report_1131
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1061, outcome-report_5211, secondary-report_1130, delivery_1062, outcome-report_2199, secondary-report_1131
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1061, outcome-report_5211, secondary-report_1130, delivery_1062, outcome-report_2199, secondary-report_1131
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1061, outcome-report_5211, secondary-report_1130, delivery_1062, outcome-report_2199, secondary-report_1131
  - `5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1061, outcome-report_5211, secondary-report_1130, delivery_1062, outcome-report_2199, secondary-report_1131
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_325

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2177, outcome-report_4573, secondary-report_2215, delivery_2178, outcome-report_4575, secondary-report_2216
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2177, outcome-report_4573, secondary-report_2215, delivery_2178, outcome-report_4575, secondary-report_2216, counterfactual:ad_46:scope_1238:minus_one_outcome, counterfactual:ad_47:scope_1238:minus_one_outcome
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2177, outcome-report_4573, secondary-report_2215, delivery_2178, outcome-report_4575, secondary-report_2216
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_326

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PARTIAL`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `2`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2181, outcome-report_4582, secondary-report_2218, delivery_2182, outcome-report_4584, secondary-report_2219
  - `2` `inspect_creative`: **unresolved**; no inspected media observation and grounded recommendation; refs: none
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2181, outcome-report_4582, secondary-report_2218, delivery_2182, outcome-report_4584, secondary-report_2219

## case_327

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1064, outcome-report_2206, secondary-report_1133, delivery_1065, outcome-report_2205, secondary-report_1134, ad-limit_104, counterfactual:ad_86:scope_492:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1064, outcome-report_2206, secondary-report_1133, delivery_1065, outcome-report_2205, secondary-report_1134, ad-limit_104
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1064, outcome-report_2206, secondary-report_1133, delivery_1065, outcome-report_2205, secondary-report_1134, ad-limit_104

## case_328

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2413, outcome-report_5062, secondary-report_2424, ad-limit_542, delivery_2414, outcome-report_5064, secondary-report_2425, ad-limit_543, delivery_2415, outcome-report_5066, secondary-report_2426
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2413, outcome-report_5062, secondary-report_2424, ad-limit_542, delivery_2414, outcome-report_5064, secondary-report_2425, ad-limit_543, delivery_2415, outcome-report_5066, secondary-report_2426
  - `3` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none

## case_329

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1067, outcome-report_2211, secondary-report_1136, delivery_1066, outcome-report_2209, secondary-report_1135, counterfactual:ad_71:scope_494:minus_one_outcome, counterfactual:ad_72:scope_493:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1067, outcome-report_2211, secondary-report_1136, delivery_1066, outcome-report_2209, secondary-report_1135

## case_330

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1613, outcome-report_3392, secondary-report_1682, ad-limit_278, delivery_1614, outcome-report_3394, secondary-report_1683, ad-limit_279, delivery_1615, outcome-report_3396, secondary-report_1684, counterfactual:ad_21:scope_848:minus_one_outcome, counterfactual:ad_23:scope_848:minus_one_outcome, counterfactual:ad_23:scope_849:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1613, outcome-report_3392, secondary-report_1682, ad-limit_278, delivery_1614, outcome-report_3394, secondary-report_1683, ad-limit_279, delivery_1615, outcome-report_3396, secondary-report_1684
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_331

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2184, outcome-report_4588, secondary-report_2221, delivery_2185, outcome-report_4590, secondary-report_2222
  - `2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2184, outcome-report_4588, secondary-report_2221, delivery_2185, outcome-report_4590, secondary-report_2222
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apparel-first-order-2747340085716616.jpg, media:pet-accessory-first-order-4829636330599991.jpg

## case_332

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2416, outcome-report_5068, secondary-report_2427, ad-limit_546, delivery_2417, outcome-report_5070, secondary-report_2428, ad-limit_547
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2416, outcome-report_5068, secondary-report_2427, ad-limit_546, delivery_2417, outcome-report_5070, secondary-report_2428, ad-limit_547
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_333

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2419, outcome-report_5074, secondary-report_2430, ad-limit_551, delivery_2418, outcome-report_5072, secondary-report_2429, ad-limit_550
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:nashik-scooping-parlour-1931441694681199.jpg, media:parbhani-parlour-1705825387657865.jpg
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_334

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1616, outcome-report_3399, secondary-report_1685, ad-limit_280, delivery_1617, outcome-report_3401, secondary-report_1686, ad-limit_281, delivery_1618, outcome-report_3403, secondary-report_1687, counterfactual:ad_21:scope_850:minus_one_outcome, counterfactual:ad_23:scope_850:minus_one_outcome, counterfactual:ad_23:scope_851:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1616, outcome-report_3399, secondary-report_1685, ad-limit_280, delivery_1617, outcome-report_3401, secondary-report_1686, ad-limit_281, delivery_1618, outcome-report_3403, secondary-report_1687
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_335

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1619, outcome-report_3406, secondary-report_1688, ad-limit_283, delivery_1620, outcome-report_3408, secondary-report_1689, ad-limit_285, counterfactual:ad_33:scope_852:plus_one_secondary_event, counterfactual:ad_34:scope_853:plus_one_secondary_event, counterfactual:ad_33:scope_852:minus_one_outcome, counterfactual:ad_34:scope_853:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1619, outcome-report_3406, secondary-report_1688, ad-limit_283, delivery_1620, outcome-report_3408, secondary-report_1689, ad-limit_285
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1619, outcome-report_3406, secondary-report_1688, ad-limit_283, delivery_1620, outcome-report_3408, secondary-report_1689, ad-limit_285
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1619, outcome-report_3406, secondary-report_1688, ad-limit_283, delivery_1620, outcome-report_3408, secondary-report_1689, ad-limit_285
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1619, outcome-report_3406, secondary-report_1688, ad-limit_283, delivery_1620, outcome-report_3408, secondary-report_1689, ad-limit_285

## case_336

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2188, outcome-report_4597, secondary-report_2224, delivery_2189, outcome-report_4599, secondary-report_2225
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2188, outcome-report_4597, secondary-report_2224, delivery_2189, outcome-report_4599, secondary-report_2225, counterfactual:ad_63:scope_1246:minus_one_outcome, counterfactual:ad_64:scope_1246:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_337

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_550, outcome-report_1156, secondary-report_640, delivery_549, outcome-report_1154, secondary-report_639
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:api-platform-guide-908447204974668.jpg

## case_339

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1072, outcome-report_2223, secondary-report_1141, delivery_1073, outcome-report_2225, secondary-report_1142, counterfactual:ad_50:scope_498:minus_one_outcome, counterfactual:ad_51:scope_498:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1072, outcome-report_2223, secondary-report_1141, delivery_1073, outcome-report_2225, secondary-report_1142

## case_340

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1621, outcome-report_3410, secondary-report_1690, delivery_1623, outcome-report_3414, secondary-report_1692, delivery_1622, outcome-report_3412, secondary-report_1691, delivery_1624, outcome-report_3416, secondary-report_1693, counterfactual:ad_113:scope_854:minus_one_outcome, counterfactual:ad_113:scope_855:minus_one_outcome, counterfactual:ad_114:scope_854:minus_one_outcome, counterfactual:ad_114:scope_855:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1621, outcome-report_3410, secondary-report_1690, delivery_1623, outcome-report_3414, secondary-report_1692, delivery_1622, outcome-report_3412, secondary-report_1691, delivery_1624, outcome-report_3416, secondary-report_1693

## case_342

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1631, outcome-report_3431, secondary-report_1700, delivery_1633, outcome-report_3435, secondary-report_1702, delivery_1630, outcome-report_3429, secondary-report_1699, delivery_1632, outcome-report_3433, secondary-report_1701, counterfactual:ad_101:scope_859:minus_one_outcome, counterfactual:ad_101:scope_860:minus_one_outcome, counterfactual:ad_102:scope_859:minus_one_outcome, counterfactual:ad_102:scope_860:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1631, outcome-report_3431, secondary-report_1700, delivery_1633, outcome-report_3435, secondary-report_1702, delivery_1630, outcome-report_3429, secondary-report_1699, delivery_1632, outcome-report_3433, secondary-report_1701

## case_343

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1075, outcome-report_2230, secondary-report_1144, ad-limit_755, delivery_1076, outcome-report_2232, secondary-report_1145, ad-limit_757
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1075, outcome-report_2230, secondary-report_1144, ad-limit_755, delivery_1076, outcome-report_2232, secondary-report_1145, ad-limit_757
  - `obligation_3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1075, outcome-report_2230, secondary-report_1144, ad-limit_755, delivery_1076, outcome-report_2232, secondary-report_1145, ad-limit_757
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_346

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1081, outcome-report_2244, secondary-report_1150, ad-limit_752, delivery_1082, outcome-report_2246, secondary-report_1151, ad-limit_754, ad_92|scope_504, ad_93|scope_504
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1081, outcome-report_2244, secondary-report_1150, ad-limit_752, delivery_1082, outcome-report_2246, secondary-report_1151, ad-limit_754
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_347

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_571, outcome-report_1198, secondary-report_662, delivery_570, outcome-report_1196, secondary-report_661
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_571, outcome-report_1198, secondary-report_662, delivery_570, outcome-report_1196, secondary-report_661

## case_348

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1084, outcome-report_2254, secondary-report_1153, delivery_1085, outcome-report_2252, secondary-report_1154, ad-limit_105, counterfactual:ad_33:scope_506:minus_one_outcome, counterfactual:ad_34:scope_506:minus_one_outcome
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1084, outcome-report_2254, secondary-report_1153, delivery_1085, outcome-report_2252, secondary-report_1154, ad-limit_105

## case_349

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1086, outcome-report_2256, secondary-report_2501, delivery_1087, outcome-report_2258, secondary-report_2502, counterfactual:ad_24:scope_507:minus_one_outcome, counterfactual:ad_25:scope_507:minus_one_outcome
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1086, outcome-report_2256, secondary-report_2501, delivery_1087, outcome-report_2258, secondary-report_2502
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1086, outcome-report_2256, secondary-report_2501, delivery_1087, outcome-report_2258, secondary-report_2502
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1086, outcome-report_2256, secondary-report_2501, delivery_1087, outcome-report_2258, secondary-report_2502
  - `obligation_5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1086, outcome-report_2256, secondary-report_2501, delivery_1087, outcome-report_2258, secondary-report_2502
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_350

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2192, outcome-report_4606, secondary-report_2227, delivery_2193, outcome-report_4608, secondary-report_2228
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2192, outcome-report_4606, secondary-report_2227, delivery_2193, outcome-report_4608, secondary-report_2228

## case_351

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1641, outcome-report_3452, secondary-report_1710, delivery_1642, outcome-report_3454, secondary-report_1711, counterfactual:ad_37:scope_865:minus_one_outcome, counterfactual:ad_38:scope_865:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1641, outcome-report_3452, secondary-report_1710, delivery_1642, outcome-report_3454, secondary-report_1711

## case_352

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_768, outcome-report_1535, secondary-report_837, ad-limit_28, delivery_770, outcome-report_1539, secondary-report_839, delivery_769, outcome-report_1537, secondary-report_838
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_768, outcome-report_1535, secondary-report_837, ad-limit_28, delivery_770, outcome-report_1539, secondary-report_839, delivery_769, outcome-report_1537, secondary-report_838
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_768, outcome-report_1535, secondary-report_837, ad-limit_28, delivery_770, outcome-report_1539, secondary-report_839, delivery_769, outcome-report_1537, secondary-report_838, counterfactual:ad_28:scope_299:minus_one_outcome, counterfactual:ad_29:scope_299:minus_one_outcome, counterfactual:ad_29:scope_300:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_768, outcome-report_1535, secondary-report_837, ad-limit_28, delivery_770, outcome-report_1539, secondary-report_839, delivery_769, outcome-report_1537, secondary-report_838

## case_353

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1645, outcome-report_3460, secondary-report_1714, ad-limit_290, delivery_1646, outcome-report_3462, secondary-report_1715, ad-limit_291, delivery_1647, outcome-report_3464, secondary-report_1716, counterfactual:ad_107:scope_867:minus_one_outcome, counterfactual:ad_108:scope_867:minus_one_outcome, counterfactual:ad_108:scope_868:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1645, outcome-report_3460, secondary-report_1714, ad-limit_290, delivery_1646, outcome-report_3462, secondary-report_1715, ad-limit_291, delivery_1647, outcome-report_3464, secondary-report_1716
  - `3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1645, outcome-report_3460, secondary-report_1714, ad-limit_290, delivery_1646, outcome-report_3462, secondary-report_1715, ad-limit_291, delivery_1647, outcome-report_3464, secondary-report_1716

## case_354

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2196, outcome-report_4614, secondary-report_2230, delivery_2197, outcome-report_4616, secondary-report_2231
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2196, outcome-report_4614, secondary-report_2230, delivery_2197, outcome-report_4616, secondary-report_2231, counterfactual:ad_54:scope_1252:minus_one_outcome, counterfactual:ad_55:scope_1252:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_355

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_355, delivery_707, outcome-report_1470, secondary-report_805, delivery_708, outcome-report_1472, secondary-report_806, delivery_709, outcome-report_1474, secondary-report_807
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_707, outcome-report_1470, secondary-report_805, delivery_708, outcome-report_1472, secondary-report_806, delivery_709, outcome-report_1474, secondary-report_807
  - `3` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_355, delivery_707, outcome-report_1470, secondary-report_805, delivery_708, outcome-report_1472, secondary-report_806, delivery_709, outcome-report_1474, secondary-report_807

## case_358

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:automate-release-notes-1123269653856922.mp4, media:one-patch-every-repo-1029248403561261.mp4
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1089, outcome-report_2263, secondary-report_2520, delivery_1090, outcome-report_2265, secondary-report_2521, counterfactual:ad_139:scope_509:minus_one_outcome, counterfactual:ad_140:scope_509:minus_one_outcome
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1089, outcome-report_2263, secondary-report_2520, delivery_1090, outcome-report_2265, secondary-report_2521
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1089, outcome-report_2263, secondary-report_2520, delivery_1090, outcome-report_2265, secondary-report_2521

## case_359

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2200, outcome-report_4622, secondary-report_2233, delivery_2201, outcome-report_4624, secondary-report_2234
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2200, outcome-report_4622, secondary-report_2233, delivery_2201, outcome-report_4624, secondary-report_2234, counterfactual:ad_117:scope_1255:minus_one_outcome, counterfactual:ad_118:scope_1255:minus_one_outcome
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2200, outcome-report_4622, secondary-report_2233, delivery_2201, outcome-report_4624, secondary-report_2234
  - `4` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:soundgear-sisters-getaway-1148597707925628.mp4, media:soundgear-sisters-training-1022795287549995.mp4
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_36

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2372, outcome-report_4980, secondary-report_2383, delivery_2373, outcome-report_4982, secondary-report_2384, counterfactual:ad_09:scope_1379:plus_one_secondary_event, counterfactual:ad_11:scope_1379:plus_one_secondary_event
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2372, outcome-report_4980, secondary-report_2383, delivery_2373, outcome-report_4982, secondary-report_2384
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_360

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1092, outcome-report_2270, secondary-report_1161, delivery_1093, outcome-report_2272, secondary-report_1162, counterfactual:ad_67:scope_511:minus_one_outcome, counterfactual:ad_68:scope_511:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1092, outcome-report_2270, secondary-report_1161, delivery_1093, outcome-report_2272, secondary-report_1162

## case_361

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1095, outcome-report_2276, secondary-report_1164, delivery_1096, outcome-report_2278, secondary-report_1165, counterfactual:ad_85:scope_513:minus_one_outcome, counterfactual:ad_86:scope_513:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1095, outcome-report_2276, secondary-report_1164, delivery_1096, outcome-report_2278, secondary-report_1165
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1095, outcome-report_2276, secondary-report_1164, delivery_1096, outcome-report_2278, secondary-report_1165
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1095, outcome-report_2276, secondary-report_1164, delivery_1096, outcome-report_2278, secondary-report_1165
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1095, outcome-report_2276, secondary-report_1164, delivery_1096, outcome-report_2278, secondary-report_1165

## case_362

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1656, outcome-report_3483, secondary-report_1725, delivery_1657, outcome-report_3485, secondary-report_1726, counterfactual:ad_37:scope_874:minus_one_outcome, counterfactual:ad_38:scope_874:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1656, outcome-report_3483, secondary-report_1725, delivery_1657, outcome-report_3485, secondary-report_1726

## case_364

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2204, outcome-report_4631, secondary-report_2236, delivery_2205, outcome-report_4633, secondary-report_2237
  - `2` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2204, outcome-report_4631, secondary-report_2236, delivery_2205, outcome-report_4633, secondary-report_2237, counterfactual:ad_123:scope_1258:minus_one_outcome, counterfactual:ad_124:scope_1258:minus_one_outcome

## case_365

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1662, outcome-report_3495, secondary-report_1731, ad-limit_297, delivery_1663, outcome-report_3497, secondary-report_1732, ad-limit_299, counterfactual:ad_127:scope_877:plus_one_secondary_event, counterfactual:ad_128:scope_878:plus_one_secondary_event, counterfactual:ad_127:scope_877:minus_one_outcome, counterfactual:ad_128:scope_878:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1662, outcome-report_3495, secondary-report_1731, ad-limit_297, delivery_1663, outcome-report_3497, secondary-report_1732, ad-limit_299
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1662, outcome-report_3495, secondary-report_1731, ad-limit_297, delivery_1663, outcome-report_3497, secondary-report_1732, ad-limit_299
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1662, outcome-report_3495, secondary-report_1731, ad-limit_297, delivery_1663, outcome-report_3497, secondary-report_1732, ad-limit_299
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1662, outcome-report_3495, secondary-report_1731, ad-limit_297, delivery_1663, outcome-report_3497, secondary-report_1732, ad-limit_299

## case_366

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1101, outcome-report_2291, secondary-report_1170, delivery_1102, outcome-report_2290, secondary-report_1171, ad-limit_106, counterfactual:ad_29:scope_517:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_367

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1665, outcome-report_3501, secondary-report_1734, ad-limit_303, delivery_1664, outcome-report_3499, secondary-report_1733, ad-limit_301
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1665, outcome-report_3501, secondary-report_1734, ad-limit_303, delivery_1664, outcome-report_3499, secondary-report_1733, ad-limit_301, counterfactual:ad_12:scope_880:plus_one_secondary_event, counterfactual:ad_13:scope_879:plus_one_secondary_event, counterfactual:ad_12:scope_880:minus_one_outcome, counterfactual:ad_13:scope_879:minus_one_outcome

## case_37

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1315, outcome-report_2770, secondary-report_1384, ad-limit_132, delivery_1314, outcome-report_2768, secondary-report_1383, ad-limit_131, delivery_1316, outcome-report_2772, secondary-report_1385, counterfactual:ad_97:scope_655:minus_one_outcome, counterfactual:ad_98:scope_655:minus_one_outcome, counterfactual:ad_98:scope_656:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1315, outcome-report_2770, secondary-report_1384, ad-limit_132, delivery_1314, outcome-report_2768, secondary-report_1383, ad-limit_131, delivery_1316, outcome-report_2772, secondary-report_1385
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_370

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1668, outcome-report_3507, secondary-report_1737, ad-limit_309, delivery_1669, outcome-report_3509, secondary-report_1738, ad-limit_311, counterfactual:ad_41:scope_883:plus_one_secondary_event, counterfactual:ad_42:scope_884:plus_one_secondary_event, counterfactual:ad_41:scope_883:minus_one_outcome, counterfactual:ad_42:scope_884:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1668, outcome-report_3507, secondary-report_1737, ad-limit_309, delivery_1669, outcome-report_3509, secondary-report_1738, ad-limit_311
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1668, outcome-report_3507, secondary-report_1737, ad-limit_309, delivery_1669, outcome-report_3509, secondary-report_1738, ad-limit_311
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1668, outcome-report_3507, secondary-report_1737, ad-limit_309, delivery_1669, outcome-report_3509, secondary-report_1738, ad-limit_311
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1668, outcome-report_3507, secondary-report_1737, ad-limit_309, delivery_1669, outcome-report_3509, secondary-report_1738, ad-limit_311

## case_371

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_2208, outcome-report_4640, secondary-report_2239, delivery_2209, outcome-report_4642, secondary-report_2240
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:discover-kangoo-28046608111677272.jpg, media:kangoo-electric-test-drive-958576530566999.jpg
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_372

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1672, outcome-report_3515, secondary-report_1741, delivery_1673, outcome-report_3517, secondary-report_1742, counterfactual:ad_117:scope_886:minus_one_outcome, counterfactual:ad_118:scope_886:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1672, outcome-report_3515, secondary-report_1741, delivery_1673, outcome-report_3517, secondary-report_1742

## case_374

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_777, outcome-report_1553, secondary-report_846, ad-limit_37, delivery_779, outcome-report_1557, secondary-report_848, delivery_778, outcome-report_1555, secondary-report_847
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_777, outcome-report_1553, secondary-report_846, ad-limit_37, delivery_779, outcome-report_1557, secondary-report_848, delivery_778, outcome-report_1555, secondary-report_847
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_777, outcome-report_1553, secondary-report_846, ad-limit_37, delivery_779, outcome-report_1557, secondary-report_848, delivery_778, outcome-report_1555, secondary-report_847, counterfactual:ad_33:scope_305:minus_one_outcome, counterfactual:ad_34:scope_305:minus_one_outcome, counterfactual:ad_34:scope_306:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_375

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2420, outcome-report_5076, secondary-report_2431, ad-limit_554, delivery_2421, outcome-report_5078, secondary-report_2432, ad-limit_555
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2420, outcome-report_5076, secondary-report_2431, ad-limit_554, delivery_2421, outcome-report_5078, secondary-report_2432, ad-limit_555
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tools-that-fit-15s-2671352843267916.mp4
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_376

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_376, delivery_2213, outcome-report_5243, secondary-report_2243, ad-limit_844, delivery_2212, outcome-report_5242, secondary-report_2242, ad-limit_843
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2213, outcome-report_5243, secondary-report_2243, ad-limit_844, delivery_2212, outcome-report_5242, secondary-report_2242, ad-limit_843
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2213, outcome-report_5243, secondary-report_2243, ad-limit_844, delivery_2212, outcome-report_5242, secondary-report_2242, ad-limit_843
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_377

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2216, outcome-report_4657, secondary-report_2246, delivery_2215, outcome-report_4655, secondary-report_2245
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2216, outcome-report_4657, secondary-report_2246, delivery_2215, outcome-report_4655, secondary-report_2245
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:scheduled-pickup-1094349916323568.mp4

## case_378

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_657, outcome-report_1370, secondary-report_752, delivery_658, outcome-report_1372, secondary-report_753, counterfactual:ad_102:scope_215:minus_one_outcome, counterfactual:ad_175:scope_215:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_657, outcome-report_1370, secondary-report_752, delivery_658, outcome-report_1372, secondary-report_753

## case_379

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_379, delivery_2219, outcome-report_5248, secondary-report_2248, ad-limit_861, delivery_2220, outcome-report_5249, secondary-report_2249, ad-limit_862
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2219, outcome-report_5248, secondary-report_2248, ad-limit_861, delivery_2220, outcome-report_5249, secondary-report_2249, ad-limit_862, video-segment_597, video-segment_598, video-segment_599, video-segment_600, video-segment_601, video-segment_602, counterfactual:ad_206:scope_1268:minus_one_outcome, counterfactual:ad_207:scope_1268:minus_one_outcome
  - `4` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2219, outcome-report_5248, secondary-report_2248, ad-limit_861, delivery_2220, outcome-report_5249, secondary-report_2249, ad-limit_862
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_38

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_814, outcome-report_1628, secondary-report_883, delivery_815, outcome-report_1630, secondary-report_884, counterfactual:ad_67:scope_329:minus_one_outcome, counterfactual:ad_68:scope_329:minus_one_outcome
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_814, outcome-report_1628, secondary-report_883, delivery_815, outcome-report_1630, secondary-report_884
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_814, outcome-report_1628, secondary-report_883, delivery_815, outcome-report_1630, secondary-report_884
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_814, outcome-report_1628, secondary-report_883, delivery_815, outcome-report_1630, secondary-report_884

## case_380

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1107, outcome-report_2306, secondary-report_2513, delivery_1108, outcome-report_2305, secondary-report_2514, counterfactual:ad_21:scope_521:minus_one_outcome, counterfactual:ad_23:scope_521:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1107, outcome-report_2306, secondary-report_2513, delivery_1108, outcome-report_2305, secondary-report_2514
  - `obligation_3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1107, outcome-report_2306, secondary-report_2513, delivery_1108, outcome-report_2305, secondary-report_2514

## case_382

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1113, outcome-report_2320, secondary-report_2522, delivery_1114, outcome-report_2319, secondary-report_2523
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1113, outcome-report_2320, secondary-report_2522, delivery_1114, outcome-report_2319, secondary-report_2523
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1113, outcome-report_2320, secondary-report_2522, delivery_1114, outcome-report_2319, secondary-report_2523
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1113, outcome-report_2320, secondary-report_2522, delivery_1114, outcome-report_2319, secondary-report_2523, counterfactual:ad_107:scope_525:minus_one_outcome, counterfactual:ad_108:scope_525:minus_one_outcome
  - `obligation_5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1113, outcome-report_2320, secondary-report_2522, delivery_1114, outcome-report_2319, secondary-report_2523, counterfactual:ad_107:scope_525:minus_one_outcome, counterfactual:ad_108:scope_525:minus_one_outcome
  - `obligation_6` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1113, outcome-report_2320, secondary-report_2522, delivery_1114, outcome-report_2319, secondary-report_2523, counterfactual:ad_107:scope_525:minus_one_outcome, counterfactual:ad_108:scope_525:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_383

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2422, outcome-report_5080, secondary-report_2433, ad-limit_558, delivery_2423, outcome-report_5082, secondary-report_2434, ad-limit_559
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2422, outcome-report_5080, secondary-report_2433, ad-limit_558, delivery_2423, outcome-report_5082, secondary-report_2434, ad-limit_559
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2422, outcome-report_5080, secondary-report_2433, ad-limit_558, delivery_2423, outcome-report_5082, secondary-report_2434, ad-limit_559
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2422, outcome-report_5080, secondary-report_2433, ad-limit_558, delivery_2423, outcome-report_5082, secondary-report_2434, ad-limit_559
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_384

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2222, outcome-report_4670, secondary-report_2251, delivery_2223, outcome-report_4672, secondary-report_2252
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2222, outcome-report_4670, secondary-report_2251, delivery_2223, outcome-report_4672, secondary-report_2252
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:air-monarch-on-and-off-field-1362780035846833.jpg, media:air-monarch-work-3422506447952881.jpg

## case_385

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1679, outcome-report_3530, secondary-report_1748, ad-limit_315, delivery_1680, outcome-report_3532, secondary-report_1749, ad-limit_317, counterfactual:ad_97:scope_890:plus_one_secondary_event, counterfactual:ad_98:scope_891:plus_one_secondary_event, counterfactual:ad_97:scope_890:minus_one_outcome, counterfactual:ad_98:scope_891:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1679, outcome-report_3530, secondary-report_1748, ad-limit_315, delivery_1680, outcome-report_3532, secondary-report_1749, ad-limit_317
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1679, outcome-report_3530, secondary-report_1748, ad-limit_315, delivery_1680, outcome-report_3532, secondary-report_1749, ad-limit_317
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1679, outcome-report_3530, secondary-report_1748, ad-limit_315, delivery_1680, outcome-report_3532, secondary-report_1749, ad-limit_317
  - `obligation_5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1679, outcome-report_3530, secondary-report_1748, ad-limit_315, delivery_1680, outcome-report_3532, secondary-report_1749, ad-limit_317, counterfactual:ad_97:scope_890:plus_one_secondary_event, counterfactual:ad_98:scope_891:plus_one_secondary_event, counterfactual:ad_97:scope_890:minus_one_outcome, counterfactual:ad_98:scope_891:minus_one_outcome

## case_386

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2424, outcome-report_5084, secondary-report_2435, ad-limit_562, delivery_2425, outcome-report_5086, secondary-report_2436, ad-limit_563
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2424, outcome-report_5084, secondary-report_2435, ad-limit_562, delivery_2425, outcome-report_5086, secondary-report_2436, ad-limit_563
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2424, outcome-report_5084, secondary-report_2435, ad-limit_562, delivery_2425, outcome-report_5086, secondary-report_2436, ad-limit_563, counterfactual:ad_107:scope_1419:minus_one_outcome, counterfactual:ad_108:scope_1420:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_387

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1681, outcome-report_3534, secondary-report_1750, delivery_1682, outcome-report_3536, secondary-report_1751, counterfactual:ad_81:scope_892:minus_one_outcome, counterfactual:ad_82:scope_892:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1681, outcome-report_3534, secondary-report_1750, delivery_1682, outcome-report_3536, secondary-report_1751

## case_388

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apparel-first-order-2747340085716616.jpg
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_388, delivery_2226, outcome-report_5266, secondary-report_2254, ad-limit_915, delivery_2227, outcome-report_5267, secondary-report_2255, ad-limit_916
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2226, outcome-report_5266, secondary-report_2254, ad-limit_915, delivery_2227, outcome-report_5267, secondary-report_2255, ad-limit_916
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2226, outcome-report_5266, secondary-report_2254, ad-limit_915, delivery_2227, outcome-report_5267, secondary-report_2255, ad-limit_916, counterfactual:ad_216:scope_1273:minus_one_outcome, counterfactual:ad_217:scope_1273:minus_one_outcome
  - `obligation_5` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2226, outcome-report_5266, secondary-report_2254, ad-limit_915, delivery_2227, outcome-report_5267, secondary-report_2255, ad-limit_916
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_389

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1116, outcome-report_2327, secondary-report_2509, delivery_1117, outcome-report_2326, secondary-report_2510, counterfactual:ad_54:scope_527:minus_one_outcome, counterfactual:ad_55:scope_527:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1116, outcome-report_2327, secondary-report_2509, delivery_1117, outcome-report_2326, secondary-report_2510
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1116, outcome-report_2327, secondary-report_2509, delivery_1117, outcome-report_2326, secondary-report_2510
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1116, outcome-report_2327, secondary-report_2509, delivery_1117, outcome-report_2326, secondary-report_2510
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1116, outcome-report_2327, secondary-report_2509, delivery_1117, outcome-report_2326, secondary-report_2510

## case_390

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1119, outcome-report_2333, secondary-report_1188, delivery_1120, outcome-report_2332, secondary-report_1189, ad-limit_107, counterfactual:ad_118:scope_529:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1119, outcome-report_2333, secondary-report_1188, delivery_1120, outcome-report_2332, secondary-report_1189, ad-limit_107
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1119, outcome-report_2333, secondary-report_1188, delivery_1120, outcome-report_2332, secondary-report_1189, ad-limit_107

## case_391

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:grocery-fiber-staples-1651592216504856.mp4, media:grocery-feeding-a-household-1075967455322605.mp4
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_391, delivery_2230, outcome-report_5275, secondary-report_2258, ad-limit_940, delivery_2229, outcome-report_5274, secondary-report_2257, ad-limit_939
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2230, outcome-report_5275, secondary-report_2258, ad-limit_940, delivery_2229, outcome-report_5274, secondary-report_2257, ad-limit_939
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2230, outcome-report_5275, secondary-report_2258, ad-limit_940, delivery_2229, outcome-report_5274, secondary-report_2257, ad-limit_939, video-segment_615, video-segment_616, video-segment_617, video-segment_618, video-segment_619, video-segment_620, counterfactual:ad_220:scope_1275:minus_one_outcome, counterfactual:ad_221:scope_1275:minus_one_outcome
  - `obligation_5` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2230, outcome-report_5275, secondary-report_2258, ad-limit_940, delivery_2229, outcome-report_5274, secondary-report_2257, ad-limit_939
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_392

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2426, outcome-report_5088, secondary-report_2437, ad-limit_566, delivery_2427, outcome-report_5090, secondary-report_2438, ad-limit_567
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2426, outcome-report_5088, secondary-report_2437, ad-limit_566, delivery_2427, outcome-report_5090, secondary-report_2438, ad-limit_567
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_393

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_526, outcome-report_1108, secondary-report_615, delivery_527, outcome-report_1110, secondary-report_616
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_526, outcome-report_1108, secondary-report_615, delivery_527, outcome-report_1110, secondary-report_616

## case_394

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_394, delivery_1689, outcome-report_5220, secondary-report_1758, ad-limit_777, delivery_1690, outcome-report_5221, secondary-report_1759, ad-limit_778
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:scheduled-pickup-1094349916323568.mp4
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1689, outcome-report_5220, secondary-report_1758, ad-limit_777, delivery_1690, outcome-report_5221, secondary-report_1759, ad-limit_778
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_395

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1121, outcome-report_2336, secondary-report_1190, delivery_1122, outcome-report_2338, secondary-report_1191, counterfactual:ad_85:scope_530:minus_one_outcome, counterfactual:ad_86:scope_530:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1121, outcome-report_2336, secondary-report_1190, delivery_1122, outcome-report_2338, secondary-report_1191

## case_396

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1693, outcome-report_3558, secondary-report_1762, ad-limit_318, delivery_1694, outcome-report_3560, secondary-report_1763, ad-limit_319, delivery_1695, outcome-report_3562, secondary-report_1764, counterfactual:ad_46:scope_898:minus_one_outcome, counterfactual:ad_47:scope_898:minus_one_outcome, counterfactual:ad_47:scope_899:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1693, outcome-report_3558, secondary-report_1762, ad-limit_318, delivery_1694, outcome-report_3560, secondary-report_1763, ad-limit_319, delivery_1695, outcome-report_3562, secondary-report_1764

## case_397

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_397, delivery_2232, outcome-report_5252, secondary-report_2260, ad-limit_873, delivery_2233, outcome-report_5253, secondary-report_2261, ad-limit_874
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:creme-bars-15s-1419606686685883.mp4, media:creme-bars-6s-1071196952278470.mp4
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2232, outcome-report_5252, secondary-report_2260, ad-limit_873, delivery_2233, outcome-report_5253, secondary-report_2261, ad-limit_874
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_398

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1696, outcome-report_3565, secondary-report_1765, ad-limit_321, delivery_1697, outcome-report_3567, secondary-report_1766, ad-limit_323
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1696, outcome-report_3565, secondary-report_1765, ad-limit_321, delivery_1697, outcome-report_3567, secondary-report_1766, ad-limit_323
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1696, outcome-report_3565, secondary-report_1765, ad-limit_321, delivery_1697, outcome-report_3567, secondary-report_1766, ad-limit_323, counterfactual:ad_135:scope_900:plus_one_secondary_event, counterfactual:ad_136:scope_901:plus_one_secondary_event, counterfactual:ad_135:scope_900:minus_one_outcome, counterfactual:ad_136:scope_901:minus_one_outcome
  - `4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `5` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1696, outcome-report_3565, secondary-report_1765, ad-limit_321, delivery_1697, outcome-report_3567, secondary-report_1766, ad-limit_323

## case_399

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_399, delivery_684, outcome-report_1424, secondary-report_780, delivery_685, outcome-report_1426, secondary-report_781
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:coastal-sport-open-earbuds-2400310990780695.jpg

## case_400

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1698, outcome-report_3569, secondary-report_1767, ad-limit_325, delivery_1699, outcome-report_3571, secondary-report_1768, ad-limit_327, counterfactual:ad_46:scope_902:plus_one_secondary_event, counterfactual:ad_47:scope_903:plus_one_secondary_event, counterfactual:ad_46:scope_902:minus_one_outcome, counterfactual:ad_47:scope_903:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1698, outcome-report_3569, secondary-report_1767, ad-limit_325, delivery_1699, outcome-report_3571, secondary-report_1768, ad-limit_327
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1698, outcome-report_3569, secondary-report_1767, ad-limit_325, delivery_1699, outcome-report_3571, secondary-report_1768, ad-limit_327
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1698, outcome-report_3569, secondary-report_1767, ad-limit_325, delivery_1699, outcome-report_3571, secondary-report_1768, ad-limit_327
  - `obligation_5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1698, outcome-report_3569, secondary-report_1767, ad-limit_325, delivery_1699, outcome-report_3571, secondary-report_1768, ad-limit_327

## case_401

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2428, outcome-report_5092, secondary-report_2439, ad-limit_570, delivery_2429, outcome-report_5094, secondary-report_2440, ad-limit_571, counterfactual:ad_46:scope_1423:minus_one_outcome, counterfactual:ad_47:scope_1424:minus_one_outcome
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2428, outcome-report_5092, secondary-report_2439, ad-limit_570, delivery_2429, outcome-report_5094, secondary-report_2440, ad-limit_571
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_402

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2430, outcome-report_5096, secondary-report_2441, ad-limit_574, delivery_2431, outcome-report_5098, secondary-report_2442, ad-limit_575, delivery_2432, outcome-report_5100, secondary-report_2443
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_404

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2433, outcome-report_5102, secondary-report_2444, ad-limit_578, delivery_2434, outcome-report_5104, secondary-report_2445, ad-limit_579, delivery_2435, outcome-report_5106, secondary-report_2446, counterfactual:ad_67:scope_1427:minus_one_outcome, counterfactual:ad_68:scope_1428:minus_one_outcome, counterfactual:ad_70:scope_1427:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_406

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1127, outcome-report_2350, secondary-report_1196, delivery_1128, outcome-report_2349, secondary-report_1197, ad-limit_108, counterfactual:ad_114:scope_534:minus_one_outcome

## case_407

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2235, outcome-report_4697, secondary-report_2263, delivery_2236, outcome-report_4699, secondary-report_2264
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2235, outcome-report_4697, secondary-report_2263, delivery_2236, outcome-report_4699, secondary-report_2264, counterfactual:ad_50:scope_1279:minus_one_outcome, counterfactual:ad_51:scope_1279:minus_one_outcome
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2235, outcome-report_4697, secondary-report_2263, delivery_2236, outcome-report_4699, secondary-report_2264, counterfactual:ad_50:scope_1279:minus_one_outcome, counterfactual:ad_51:scope_1279:minus_one_outcome
  - `4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2235, outcome-report_4697, secondary-report_2263, delivery_2236, outcome-report_4699, secondary-report_2264
  - `5` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2235, outcome-report_4697, secondary-report_2263, delivery_2236, outcome-report_4699, secondary-report_2264
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_408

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1130, outcome-report_2356, secondary-report_1199, delivery_1131, outcome-report_2358, secondary-report_1200, counterfactual:ad_113:scope_536:minus_one_outcome, counterfactual:ad_114:scope_536:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1130, outcome-report_2356, secondary-report_1199, delivery_1131, outcome-report_2358, secondary-report_1200
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1130, outcome-report_2356, secondary-report_1199, delivery_1131, outcome-report_2358, secondary-report_1200
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1130, outcome-report_2356, secondary-report_1199, delivery_1131, outcome-report_2358, secondary-report_1200
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1130, outcome-report_2356, secondary-report_1199, delivery_1131, outcome-report_2358, secondary-report_1200

## case_409

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_409, delivery_2239, outcome-report_5261, secondary-report_2267, ad-limit_898, delivery_2238, outcome-report_5260, secondary-report_2266, ad-limit_897
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2239, outcome-report_5261, secondary-report_2267, ad-limit_898, delivery_2238, outcome-report_5260, secondary-report_2266, ad-limit_897
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_41

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_544, outcome-report_1144, secondary-report_634, delivery_543, outcome-report_1142, secondary-report_633
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:secret-santa-jeff-6s-1654608049659933.mp4

## case_411

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_638, outcome-report_1332, secondary-report_732, delivery_637, outcome-report_1330, secondary-report_731
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apparel-first-order-2747340085716616.jpg

## case_412

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_412, delivery_535, outcome-report_1126, secondary-report_625, delivery_536, outcome-report_1128, secondary-report_626, delivery_537, outcome-report_1130, secondary-report_627
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_413

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2241, outcome-report_4709, secondary-report_2269, delivery_2242, outcome-report_4711, secondary-report_2270
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2241, outcome-report_4709, secondary-report_2269, delivery_2242, outcome-report_4711, secondary-report_2270
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_414

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_801, outcome-report_1601, secondary-report_870, ad-limit_61, delivery_803, outcome-report_1605, secondary-report_872, delivery_802, outcome-report_1603, secondary-report_871
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_801, outcome-report_1601, secondary-report_870, ad-limit_61, delivery_803, outcome-report_1605, secondary-report_872, delivery_802, outcome-report_1603, secondary-report_871
  - `3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_801, outcome-report_1601, secondary-report_870, ad-limit_61, delivery_803, outcome-report_1605, secondary-report_872, delivery_802, outcome-report_1603, secondary-report_871
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_801, outcome-report_1601, secondary-report_870, ad-limit_61, delivery_803, outcome-report_1605, secondary-report_872, delivery_802, outcome-report_1603, secondary-report_871

## case_415

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_415, delivery_612, outcome-report_1280, secondary-report_704, delivery_611, outcome-report_1278, secondary-report_703

## case_416

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2436, outcome-report_5108, secondary-report_2447, ad-limit_582, delivery_2437, outcome-report_5110, secondary-report_2448, ad-limit_583
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2436, outcome-report_5108, secondary-report_2447, ad-limit_582, delivery_2437, outcome-report_5110, secondary-report_2448, ad-limit_583
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_417

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1136, outcome-report_2368, secondary-report_1205, delivery_1137, outcome-report_2370, secondary-report_1206, counterfactual:ad_24:scope_540:minus_one_outcome, counterfactual:ad_25:scope_540:minus_one_outcome
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1136, outcome-report_2368, secondary-report_1205, delivery_1137, outcome-report_2370, secondary-report_1206

## case_418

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1140, outcome-report_2375, secondary-report_1209, ad-limit_109, delivery_1139, outcome-report_2377, secondary-report_1208
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1140, outcome-report_2375, secondary-report_1209, ad-limit_109, delivery_1139, outcome-report_2377, secondary-report_1208, counterfactual:ad_71:scope_543:minus_one_outcome, counterfactual:ad_72:scope_542:minus_one_outcome
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1140, outcome-report_2375, secondary-report_1209, ad-limit_109, delivery_1139, outcome-report_2377, secondary-report_1208
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1140, outcome-report_2375, secondary-report_1209, ad-limit_109, delivery_1139, outcome-report_2377, secondary-report_1208
  - `obligation_5` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_1140, outcome-report_2375, secondary-report_1209, ad-limit_109, delivery_1139, outcome-report_2377, secondary-report_1208

## case_419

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:free-kit-family-context-1336231831609815.jpg, media:wall-anchoring-general-959169843241535-preview-1881889356124209.jpg
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1702, outcome-report_3577, secondary-report_1771, ad-limit_332, delivery_1703, outcome-report_3579, secondary-report_1772, ad-limit_333, delivery_1704, outcome-report_3581, secondary-report_1773
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1702, outcome-report_3577, secondary-report_1771, ad-limit_332, delivery_1703, outcome-report_3579, secondary-report_1772, ad-limit_333, delivery_1704, outcome-report_3581, secondary-report_1773, counterfactual:ad_01:scope_906:minus_one_outcome, counterfactual:ad_05:scope_906:minus_one_outcome, counterfactual:ad_05:scope_907:minus_one_outcome

## case_421

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1144, outcome-report_2388, secondary-report_1213, delivery_1145, outcome-report_2386, secondary-report_1214, ad-limit_110
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1144, outcome-report_2388, secondary-report_1213, delivery_1145, outcome-report_2386, secondary-report_1214, ad-limit_110, counterfactual:ad_24:scope_546:minus_one_outcome, counterfactual:ad_25:scope_546:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_422

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1146, outcome-report_2393, secondary-report_1215, delivery_1147, outcome-report_2391, secondary-report_1216, ad-limit_111
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1146, outcome-report_2393, secondary-report_1215, delivery_1147, outcome-report_2391, secondary-report_1216, ad-limit_111, counterfactual:ad_01:scope_547:minus_one_outcome, counterfactual:ad_05:scope_547:minus_one_outcome
  - `obligation_3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1146, outcome-report_2393, secondary-report_1215, delivery_1147, outcome-report_2391, secondary-report_1216, ad-limit_111
  - `obligation_4` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1146, outcome-report_2393, secondary-report_1215, delivery_1147, outcome-report_2391, secondary-report_1216, ad-limit_111
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_423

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1705, outcome-report_3584, secondary-report_1774, ad-limit_335, delivery_1706, outcome-report_3586, secondary-report_1775, ad-limit_337, counterfactual:ad_63:scope_908:plus_one_secondary_event, counterfactual:ad_64:scope_909:plus_one_secondary_event, counterfactual:ad_63:scope_908:minus_one_outcome, counterfactual:ad_64:scope_909:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1705, outcome-report_3584, secondary-report_1774, ad-limit_335, delivery_1706, outcome-report_3586, secondary-report_1775, ad-limit_337
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1705, outcome-report_3584, secondary-report_1774, ad-limit_335, delivery_1706, outcome-report_3586, secondary-report_1775, ad-limit_337
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1705, outcome-report_3584, secondary-report_1774, ad-limit_335, delivery_1706, outcome-report_3586, secondary-report_1775, ad-limit_337
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1705, outcome-report_3584, secondary-report_1774, ad-limit_335, delivery_1706, outcome-report_3586, secondary-report_1775, ad-limit_337

## case_424

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_582, outcome-report_1220, secondary-report_673, delivery_581, outcome-report_1218, secondary-report_672
  - `obligation_2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_425

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2245, outcome-report_4718, secondary-report_2272, delivery_2246, outcome-report_4720, secondary-report_2273
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2245, outcome-report_4718, secondary-report_2272, delivery_2246, outcome-report_4720, secondary-report_2273, counterfactual:ad_97:scope_1287:minus_one_outcome, counterfactual:ad_98:scope_1287:minus_one_outcome

## case_426

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_765, outcome-report_1529, secondary-report_834, ad-limit_25, delivery_767, outcome-report_1533, secondary-report_836, delivery_766, outcome-report_1531, secondary-report_835
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_765, outcome-report_1529, secondary-report_834, ad-limit_25, delivery_767, outcome-report_1533, secondary-report_836, delivery_766, outcome-report_1531, secondary-report_835
  - `3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_765, outcome-report_1529, secondary-report_834, ad-limit_25, delivery_767, outcome-report_1533, secondary-report_836, delivery_766, outcome-report_1531, secondary-report_835

## case_427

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_701, outcome-report_1458, secondary-report_799, delivery_702, outcome-report_1460, secondary-report_800, counterfactual:ad_135:scope_244:minus_one_outcome, counterfactual:ad_185:scope_244:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_701, outcome-report_1458, secondary-report_799, delivery_702, outcome-report_1460, secondary-report_800
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_701, outcome-report_1458, secondary-report_799, delivery_702, outcome-report_1460, secondary-report_800

## case_429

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1148, outcome-report_2395, secondary-report_2524, delivery_1149, outcome-report_2397, secondary-report_2525
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1148, outcome-report_2395, secondary-report_2524, delivery_1149, outcome-report_2397, secondary-report_2525, counterfactual:ad_107:scope_548:minus_one_outcome, counterfactual:ad_108:scope_548:minus_one_outcome
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1148, outcome-report_2395, secondary-report_2524, delivery_1149, outcome-report_2397, secondary-report_2525, counterfactual:ad_107:scope_548:minus_one_outcome, counterfactual:ad_108:scope_548:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_43

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_820, outcome-report_1643, secondary-report_889, delivery_821, outcome-report_1641, secondary-report_890, ad-limit_71, counterfactual:ad_41:scope_333:minus_one_outcome, counterfactual:ad_42:scope_333:minus_one_outcome
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_820, outcome-report_1643, secondary-report_889, delivery_821, outcome-report_1641, secondary-report_890, ad-limit_71
  - `obligation_3` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_820, outcome-report_1643, secondary-report_889, delivery_821, outcome-report_1641, secondary-report_890, ad-limit_71

## case_430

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:festive-plans-1-1141689365129194.mp4, media:festive-plans-2-4732549503647523.mp4
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1713, outcome-report_3600, secondary-report_1782, ad-limit_338, delivery_1714, outcome-report_3602, secondary-report_1783, ad-limit_339, delivery_1715, outcome-report_3604, secondary-report_1784
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1713, outcome-report_3600, secondary-report_1782, ad-limit_338, delivery_1714, outcome-report_3602, secondary-report_1783, ad-limit_339, delivery_1715, outcome-report_3604, secondary-report_1784, counterfactual:ad_67:scope_913:minus_one_outcome, counterfactual:ad_68:scope_913:minus_one_outcome, counterfactual:ad_68:scope_914:minus_one_outcome
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1713, outcome-report_3600, secondary-report_1782, ad-limit_338, delivery_1714, outcome-report_3602, secondary-report_1783, ad-limit_339, delivery_1715, outcome-report_3604, secondary-report_1784, counterfactual:ad_67:scope_913:minus_one_outcome, counterfactual:ad_68:scope_913:minus_one_outcome, counterfactual:ad_68:scope_914:minus_one_outcome
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1713, outcome-report_3600, secondary-report_1782, ad-limit_338, delivery_1714, outcome-report_3602, secondary-report_1783, ad-limit_339, delivery_1715, outcome-report_3604, secondary-report_1784
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_431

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1151, outcome-report_2405, secondary-report_2503, delivery_1152, outcome-report_2404, secondary-report_2504
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1151, outcome-report_2405, secondary-report_2503, delivery_1152, outcome-report_2404, secondary-report_2504, counterfactual:ad_24:scope_550:minus_one_outcome, counterfactual:ad_25:scope_550:minus_one_outcome
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1151, outcome-report_2405, secondary-report_2503, delivery_1152, outcome-report_2404, secondary-report_2504, counterfactual:ad_24:scope_550:minus_one_outcome, counterfactual:ad_25:scope_550:minus_one_outcome
  - `4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1151, outcome-report_2405, secondary-report_2503, delivery_1152, outcome-report_2404, secondary-report_2504
  - `5` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1151, outcome-report_2405, secondary-report_2503, delivery_1152, outcome-report_2404, secondary-report_2504
  - `6` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:api-platform-guide-908447204974668.jpg, media:api-platform-finserv-guide-4126846444292440.jpg
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_432

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1154, outcome-report_2411, secondary-report_1223, delivery_1155, outcome-report_2410, secondary-report_1224, ad-limit_112, counterfactual:ad_23:scope_552:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none

## case_433

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **unresolved**; time-bound test lacks fits_deadline; refs: none
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:api-platform-guide-908447204974668.jpg
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_434

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1717, outcome-report_3609, secondary-report_1786, delivery_1719, outcome-report_3613, secondary-report_1788, counterfactual:ad_63:scope_916:minus_one_outcome, counterfactual:ad_64:scope_918:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1717, outcome-report_3609, secondary-report_1786, delivery_1719, outcome-report_3613, secondary-report_1788

## case_435

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:grocery-fiber-staples-1651592216504856.mp4, media:grocery-feeding-a-household-1075967455322605.mp4
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_435, delivery_2250, outcome-report_5277, secondary-report_2276, ad-limit_946, delivery_2249, outcome-report_5276, secondary-report_2275, ad-limit_945
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2250, outcome-report_5277, secondary-report_2276, ad-limit_946, delivery_2249, outcome-report_5276, secondary-report_2275, ad-limit_945
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_436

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1720, outcome-report_3615, secondary-report_1789, ad-limit_341, delivery_1721, outcome-report_3617, secondary-report_1790, ad-limit_343, counterfactual:ad_67:scope_919:plus_one_secondary_event, counterfactual:ad_68:scope_920:plus_one_secondary_event, counterfactual:ad_67:scope_919:minus_one_outcome, counterfactual:ad_68:scope_920:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1720, outcome-report_3615, secondary-report_1789, ad-limit_341, delivery_1721, outcome-report_3617, secondary-report_1790, ad-limit_343
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1720, outcome-report_3615, secondary-report_1789, ad-limit_341, delivery_1721, outcome-report_3617, secondary-report_1790, ad-limit_343
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1720, outcome-report_3615, secondary-report_1789, ad-limit_341, delivery_1721, outcome-report_3617, secondary-report_1790, ad-limit_343
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1720, outcome-report_3615, secondary-report_1789, ad-limit_341, delivery_1721, outcome-report_3617, secondary-report_1790, ad-limit_343

## case_437

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_437, delivery_690, outcome-report_1436, secondary-report_787, delivery_691, outcome-report_1438, secondary-report_788
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:creme-bars-15s-1419606686685883.mp4

## case_438

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PARTIAL`
- Comparison validity: `PASS`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_603, outcome-report_1262, secondary-report_695, delivery_602, outcome-report_1260, secondary-report_694
  - `obligation_2` `inspect_creative`: **unresolved**; no inspected media observation and grounded recommendation; refs: none

## case_44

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2374, outcome-report_4984, secondary-report_2385, delivery_2375, outcome-report_4986, secondary-report_2386, counterfactual:ad_50:scope_1380:plus_one_secondary_event, counterfactual:ad_51:scope_1380:plus_one_secondary_event
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2374, outcome-report_4984, secondary-report_2385, delivery_2375, outcome-report_4986, secondary-report_2386
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2374, outcome-report_4984, secondary-report_2385, delivery_2375, outcome-report_4986, secondary-report_2386
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_440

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1160, outcome-report_2424, secondary-report_1229, ad-limit_710, delivery_1161, outcome-report_2426, secondary-report_1230, ad-limit_712
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1160, outcome-report_2424, secondary-report_1229, ad-limit_710, delivery_1161, outcome-report_2426, secondary-report_1230, ad-limit_712
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1160, outcome-report_2424, secondary-report_1229, ad-limit_710, delivery_1161, outcome-report_2426, secondary-report_1230, ad-limit_712, ad_28|scope_556, ad_29|scope_556
  - `obligation_4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1160, outcome-report_2424, secondary-report_1229, ad-limit_710, delivery_1161, outcome-report_2426, secondary-report_1230, ad-limit_712

## case_441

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1722, outcome-report_3619, secondary-report_1791, ad-limit_344, delivery_1723, outcome-report_3621, secondary-report_1792, ad-limit_345, delivery_1724, outcome-report_3623, secondary-report_1793
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1722, outcome-report_3619, secondary-report_1791, ad-limit_344, delivery_1723, outcome-report_3621, secondary-report_1792, ad-limit_345, delivery_1724, outcome-report_3623, secondary-report_1793, counterfactual:ad_46:scope_921:minus_one_outcome, counterfactual:ad_47:scope_921:minus_one_outcome, counterfactual:ad_47:scope_922:minus_one_outcome
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:ai-factory-build-1713723466935127.jpg, media:ai-factory-roi-1124811817134233.jpg
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1722, outcome-report_3619, secondary-report_1791, ad-limit_344, delivery_1723, outcome-report_3621, secondary-report_1792, ad-limit_345, delivery_1724, outcome-report_3623, secondary-report_1793

## case_442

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_761, outcome-report_1521, secondary-report_830, delivery_760, outcome-report_1519, secondary-report_829, delivery_759, outcome-report_1517, secondary-report_828, ad-limit_19
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_761, outcome-report_1521, secondary-report_830, delivery_760, outcome-report_1519, secondary-report_829, delivery_759, outcome-report_1517, secondary-report_828, ad-limit_19
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_761, outcome-report_1521, secondary-report_830, delivery_760, outcome-report_1519, secondary-report_829, delivery_759, outcome-report_1517, secondary-report_828, ad-limit_19
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_761, outcome-report_1521, secondary-report_830, delivery_760, outcome-report_1519, secondary-report_829, delivery_759, outcome-report_1517, secondary-report_828, ad-limit_19
  - `obligation_5` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_761, outcome-report_1521, secondary-report_830, delivery_760, outcome-report_1519, secondary-report_829, delivery_759, outcome-report_1517, secondary-report_828, ad-limit_19
  - `obligation_6` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_761, outcome-report_1521, secondary-report_830, delivery_760, outcome-report_1519, secondary-report_829, delivery_759, outcome-report_1517, secondary-report_828, ad-limit_19
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_443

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1725, outcome-report_3626, secondary-report_1794, ad-limit_347, delivery_1726, outcome-report_3628, secondary-report_1795, ad-limit_349, counterfactual:ad_63:scope_923:plus_one_secondary_event, counterfactual:ad_64:scope_924:plus_one_secondary_event, counterfactual:ad_63:scope_923:minus_one_outcome, counterfactual:ad_64:scope_924:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1725, outcome-report_3626, secondary-report_1794, ad-limit_347, delivery_1726, outcome-report_3628, secondary-report_1795, ad-limit_349
  - `3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1725, outcome-report_3626, secondary-report_1794, ad-limit_347, delivery_1726, outcome-report_3628, secondary-report_1795, ad-limit_349
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1725, outcome-report_3626, secondary-report_1794, ad-limit_347, delivery_1726, outcome-report_3628, secondary-report_1795, ad-limit_349

## case_444

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1728, outcome-report_3632, secondary-report_1797, ad-limit_351, delivery_1727, outcome-report_3630, secondary-report_1796, ad-limit_350, delivery_1729, outcome-report_3634, secondary-report_1798, counterfactual:ad_85:scope_925:minus_one_outcome, counterfactual:ad_86:scope_925:minus_one_outcome, counterfactual:ad_86:scope_926:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1728, outcome-report_3632, secondary-report_1797, ad-limit_351, delivery_1727, outcome-report_3630, secondary-report_1796, ad-limit_350, delivery_1729, outcome-report_3634, secondary-report_1798

## case_446

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_806, outcome-report_1611, secondary-report_875, delivery_805, outcome-report_1609, secondary-report_874, delivery_804, outcome-report_1607, secondary-report_873, ad-limit_64
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_806, outcome-report_1611, secondary-report_875, delivery_805, outcome-report_1609, secondary-report_874, delivery_804, outcome-report_1607, secondary-report_873, ad-limit_64
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_806, outcome-report_1611, secondary-report_875, delivery_805, outcome-report_1609, secondary-report_874, delivery_804, outcome-report_1607, secondary-report_873, ad-limit_64, counterfactual:ad_101:scope_323:minus_one_outcome, counterfactual:ad_101:scope_324:minus_one_outcome, counterfactual:ad_102:scope_323:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_806, outcome-report_1611, secondary-report_875, delivery_805, outcome-report_1609, secondary-report_874, delivery_804, outcome-report_1607, secondary-report_873, ad-limit_64
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_447

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1735, outcome-report_3648, secondary-report_1804, delivery_1736, outcome-report_3650, secondary-report_1805, counterfactual:ad_01:scope_930:minus_one_outcome, counterfactual:ad_05:scope_930:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1735, outcome-report_3648, secondary-report_1804, delivery_1736, outcome-report_3650, secondary-report_1805

## case_448

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2252, outcome-report_4733, secondary-report_2278, delivery_2253, outcome-report_4735, secondary-report_2279
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2252, outcome-report_4733, secondary-report_2278, delivery_2253, outcome-report_4735, secondary-report_2279
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_449

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_449, delivery_644, outcome-report_1344, secondary-report_738, delivery_645, outcome-report_1346, secondary-report_739, delivery_643, outcome-report_1342, secondary-report_737
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_644, outcome-report_1344, secondary-report_738, delivery_645, outcome-report_1346, secondary-report_739, delivery_643, outcome-report_1342, secondary-report_737

## case_450

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1739, outcome-report_3656, secondary-report_1808, delivery_1741, outcome-report_3660, secondary-report_1810, delivery_1740, outcome-report_3658, secondary-report_1809, delivery_1742, outcome-report_3662, secondary-report_1811, counterfactual:ad_127:scope_932:minus_one_outcome, counterfactual:ad_127:scope_933:minus_one_outcome, counterfactual:ad_128:scope_932:minus_one_outcome, counterfactual:ad_128:scope_933:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1739, outcome-report_3656, secondary-report_1808, delivery_1741, outcome-report_3660, secondary-report_1810, delivery_1740, outcome-report_3658, secondary-report_1809, delivery_1742, outcome-report_3662, secondary-report_1811

## case_451

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2256, outcome-report_4741, secondary-report_2281, delivery_2257, outcome-report_4743, secondary-report_2282
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2256, outcome-report_4741, secondary-report_2281, delivery_2257, outcome-report_4743, secondary-report_2282, counterfactual:ad_50:scope_1294:minus_one_outcome, counterfactual:ad_51:scope_1294:minus_one_outcome
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:calico-critters-cozy-cottage-1540755104503237.mp4, media:calico-critters-country-home-1589523562945412.mp4
  - `obligation_4` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2256, outcome-report_4741, secondary-report_2281, delivery_2257, outcome-report_4743, secondary-report_2282
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_452

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2259, outcome-report_4747, secondary-report_2284, delivery_2260, outcome-report_4749, secondary-report_2285
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:nashik-scooping-parlour-1931441694681199.jpg, media:parbhani-parlour-1705825387657865.jpg
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2259, outcome-report_4747, secondary-report_2284, delivery_2260, outcome-report_4749, secondary-report_2285

## case_453

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1163, outcome-report_2431, secondary-report_1232, delivery_1164, outcome-report_2433, secondary-report_1233, counterfactual:ad_97:scope_558:minus_one_outcome, counterfactual:ad_98:scope_558:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1163, outcome-report_2431, secondary-report_1232, delivery_1164, outcome-report_2433, secondary-report_1233

## case_454

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_454, delivery_2262, outcome-report_5264, secondary-report_2287, ad-limit_909, delivery_2263, outcome-report_5265, secondary-report_2288, ad-limit_910
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2262, outcome-report_5264, secondary-report_2287, ad-limit_909, delivery_2263, outcome-report_5265, secondary-report_2288, ad-limit_910
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_455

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apparel-first-order-2747340085716616.jpg
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_455, delivery_2265, outcome-report_5268, secondary-report_2290, ad-limit_921, delivery_2266, outcome-report_5269, secondary-report_2291, ad-limit_922
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2265, outcome-report_5268, secondary-report_2290, ad-limit_921, delivery_2266, outcome-report_5269, secondary-report_2291, ad-limit_922
  - `4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2265, outcome-report_5268, secondary-report_2290, ad-limit_921, delivery_2266, outcome-report_5269, secondary-report_2291, ad-limit_922
  - `5` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_2265, outcome-report_5268, secondary-report_2290, ad-limit_921, delivery_2266, outcome-report_5269, secondary-report_2291, ad-limit_922
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_456

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:fold8-quick-share-2640137879781161.mp4
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_456, delivery_2269, outcome-report_5225, secondary-report_2294, ad-limit_790, delivery_2268, outcome-report_5224, secondary-report_2293, ad-limit_789
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_457

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_618, outcome-report_1292, secondary-report_711, delivery_619, outcome-report_1294, secondary-report_712, ad-limit_706, delivery_617, outcome-report_1290, secondary-report_710, ad-limit_705
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_457, delivery_618, outcome-report_1292, secondary-report_711, delivery_619, outcome-report_1294, secondary-report_712, ad-limit_706, delivery_617, outcome-report_1290, secondary-report_710, ad-limit_705
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_458

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_458, delivery_588, outcome-report_1232, secondary-report_679, delivery_587, outcome-report_1230, secondary-report_678
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:calico-critters-cozy-cottage-1540755104503237.mp4
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_459

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **unresolved**; video comparison needs segment calculations for both entities; refs: none
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2271, outcome-report_4771, secondary-report_2296, ad-limit_701, delivery_2272, outcome-report_4773, secondary-report_2297

## case_46

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1960, outcome-report_4120, secondary-report_2029, delivery_1961, outcome-report_4122, secondary-report_2030
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1960, outcome-report_4120, secondary-report_2029, delivery_1961, outcome-report_4122, secondary-report_2030

## case_460

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1745, outcome-report_3668, secondary-report_1814, delivery_1747, outcome-report_3672, secondary-report_1816, delivery_1746, outcome-report_3670, secondary-report_1815, delivery_1748, outcome-report_3674, secondary-report_1817, counterfactual:ad_123:scope_935:minus_one_outcome, counterfactual:ad_123:scope_936:minus_one_outcome, counterfactual:ad_124:scope_935:minus_one_outcome, counterfactual:ad_124:scope_936:minus_one_outcome
  - `obligation_2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1745, outcome-report_3668, secondary-report_1814, delivery_1747, outcome-report_3672, secondary-report_1816, delivery_1746, outcome-report_3670, secondary-report_1815, delivery_1748, outcome-report_3674, secondary-report_1817

## case_461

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1166, outcome-report_2437, secondary-report_1235, delivery_1167, outcome-report_2439, secondary-report_1236, counterfactual:ad_97:scope_560:minus_one_outcome, counterfactual:ad_98:scope_560:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1166, outcome-report_2437, secondary-report_1235, delivery_1167, outcome-report_2439, secondary-report_1236
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:app-early-access-1829335934289583.jpg, media:app-exclusive-drops-1080446293931056.jpg

## case_462

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1751, outcome-report_3680, secondary-report_1820, ad-limit_355, delivery_1752, outcome-report_3682, secondary-report_1821, ad-limit_357, counterfactual:ad_09:scope_938:plus_one_secondary_event, counterfactual:ad_11:scope_939:plus_one_secondary_event
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1751, outcome-report_3680, secondary-report_1820, ad-limit_355, delivery_1752, outcome-report_3682, secondary-report_1821, ad-limit_357

## case_463

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1753, outcome-report_3684, secondary-report_1822, ad-limit_358, delivery_1754, outcome-report_3686, secondary-report_1823, ad-limit_359, delivery_1755, outcome-report_3688, secondary-report_1824, counterfactual:ad_92:scope_940:minus_one_outcome, counterfactual:ad_93:scope_940:minus_one_outcome, counterfactual:ad_93:scope_941:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1753, outcome-report_3684, secondary-report_1822, ad-limit_358, delivery_1754, outcome-report_3686, secondary-report_1823, ad-limit_359, delivery_1755, outcome-report_3688, secondary-report_1824
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_464

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1758, outcome-report_3695, secondary-report_1827, delivery_1759, outcome-report_3697, secondary-report_1828
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1758, outcome-report_3695, secondary-report_1827, delivery_1759, outcome-report_3697, secondary-report_1828

## case_465

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2440, outcome-report_5116, secondary-report_2451, delivery_2438, outcome-report_5112, secondary-report_2449, ad-limit_586, delivery_2439, outcome-report_5114, secondary-report_2450, ad-limit_587
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2440, outcome-report_5116, secondary-report_2451, delivery_2438, outcome-report_5112, secondary-report_2449, ad-limit_586, delivery_2439, outcome-report_5114, secondary-report_2450, ad-limit_587, counterfactual:ad_154:scope_1431:minus_one_outcome, counterfactual:ad_37:scope_1431:minus_one_outcome, counterfactual:ad_38:scope_1432:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_466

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
  - `obligation_5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
  - `obligation_6` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
  - `obligation_7` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_467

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1763, outcome-report_3705, secondary-report_1832, ad-limit_363, delivery_1762, outcome-report_3703, secondary-report_1831, ad-limit_361
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1763, outcome-report_3705, secondary-report_1832, ad-limit_363, delivery_1762, outcome-report_3703, secondary-report_1831, ad-limit_361
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1763, outcome-report_3705, secondary-report_1832, ad-limit_363, delivery_1762, outcome-report_3703, secondary-report_1831, ad-limit_361, counterfactual:ad_12:scope_946:plus_one_secondary_event, counterfactual:ad_13:scope_945:plus_one_secondary_event, counterfactual:ad_12:scope_946:minus_one_outcome, counterfactual:ad_13:scope_945:minus_one_outcome
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1763, outcome-report_3705, secondary-report_1832, ad-limit_363, delivery_1762, outcome-report_3703, secondary-report_1831, ad-limit_361

## case_468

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1764, outcome-report_3707, secondary-report_1833, ad-limit_365, delivery_1765, outcome-report_3709, secondary-report_1834, ad-limit_367, counterfactual:ad_123:scope_947:plus_one_secondary_event, counterfactual:ad_124:scope_948:plus_one_secondary_event, counterfactual:ad_123:scope_947:minus_one_outcome, counterfactual:ad_124:scope_948:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1764, outcome-report_3707, secondary-report_1833, ad-limit_365, delivery_1765, outcome-report_3709, secondary-report_1834, ad-limit_367
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1764, outcome-report_3707, secondary-report_1833, ad-limit_365, delivery_1765, outcome-report_3709, secondary-report_1834, ad-limit_367
  - `obligation_6` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1764, outcome-report_3707, secondary-report_1833, ad-limit_365, delivery_1765, outcome-report_3709, secondary-report_1834, ad-limit_367, counterfactual:ad_123:scope_947:plus_one_secondary_event, counterfactual:ad_124:scope_948:plus_one_secondary_event, counterfactual:ad_123:scope_947:minus_one_outcome, counterfactual:ad_124:scope_948:minus_one_outcome
  - `obligation_7` `run_counterfactual`: **verified**; independent counterfactual calculation is recorded; refs: counterfactual:ad_123:scope_947:plus_one_secondary_event, counterfactual:ad_124:scope_948:plus_one_secondary_event, counterfactual:ad_123:scope_947:minus_one_outcome, counterfactual:ad_124:scope_948:minus_one_outcome

## case_469

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2275, outcome-report_4779, secondary-report_2299, delivery_2276, outcome-report_4781, secondary-report_2300
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2275, outcome-report_4779, secondary-report_2299, delivery_2276, outcome-report_4781, secondary-report_2300, counterfactual:ad_37:scope_1309:minus_one_outcome, counterfactual:ad_38:scope_1309:minus_one_outcome

## case_47

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PARTIAL`
- Comparison validity: `PASS`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_600, outcome-report_1256, secondary-report_692, delivery_599, outcome-report_1254, secondary-report_691
  - `obligation_2` `inspect_creative`: **unresolved**; no inspected media observation and grounded recommendation; refs: none

## case_470

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1173, outcome-report_2451, secondary-report_1242, ad-limit_740, delivery_1172, outcome-report_2452, secondary-report_1241, ad-limit_742
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1173, outcome-report_2451, secondary-report_1242, ad-limit_740, delivery_1172, outcome-report_2452, secondary-report_1241, ad-limit_742
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_471

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_471, delivery_562, outcome-report_1180, secondary-report_652, delivery_561, outcome-report_1178, secondary-report_651
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:stack-leatherette-fit-and-finish-2566306807184176-01.jpg, media:stack-leatherette-fit-and-finish-2566306807184176-02.jpg
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_562, outcome-report_1180, secondary-report_652, delivery_561, outcome-report_1178, secondary-report_651, counterfactual:ad_153:scope_152:minus_one_outcome, counterfactual:ad_33:scope_152:minus_one_outcome

## case_472

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1766, outcome-report_3711, secondary-report_1835, ad-limit_368, delivery_1767, outcome-report_3713, secondary-report_1836, ad-limit_369, delivery_1768, outcome-report_3715, secondary-report_1837, counterfactual:ad_50:scope_949:minus_one_outcome, counterfactual:ad_51:scope_949:minus_one_outcome, counterfactual:ad_51:scope_950:minus_one_outcome
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1766, outcome-report_3711, secondary-report_1835, ad-limit_368, delivery_1767, outcome-report_3713, secondary-report_1836, ad-limit_369, delivery_1768, outcome-report_3715, secondary-report_1837, counterfactual:ad_50:scope_949:minus_one_outcome, counterfactual:ad_51:scope_949:minus_one_outcome, counterfactual:ad_51:scope_950:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_473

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1769, outcome-report_3718, secondary-report_1838, ad-limit_371, delivery_1770, outcome-report_3720, secondary-report_1839, ad-limit_373, counterfactual:ad_37:scope_951:plus_one_secondary_event, counterfactual:ad_38:scope_952:plus_one_secondary_event, counterfactual:ad_37:scope_951:minus_one_outcome, counterfactual:ad_38:scope_952:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1769, outcome-report_3718, secondary-report_1838, ad-limit_371, delivery_1770, outcome-report_3720, secondary-report_1839, ad-limit_373
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1769, outcome-report_3718, secondary-report_1838, ad-limit_371, delivery_1770, outcome-report_3720, secondary-report_1839, ad-limit_373
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1769, outcome-report_3718, secondary-report_1838, ad-limit_371, delivery_1770, outcome-report_3720, secondary-report_1839, ad-limit_373

## case_474

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_474, delivery_681, outcome-report_1418, secondary-report_777, delivery_682, outcome-report_1420, secondary-report_778
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:coastal-sport-open-earbuds-2400310990780695.jpg

## case_477

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1179, outcome-report_2464, secondary-report_1248, ad-limit_719, delivery_1178, outcome-report_2462, secondary-report_1247, ad-limit_721
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1179, outcome-report_2464, secondary-report_1248, ad-limit_719, delivery_1178, outcome-report_2462, secondary-report_1247, ad-limit_721
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_479

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_479, delivery_675, outcome-report_1406, secondary-report_770, delivery_676, outcome-report_1408, secondary-report_771
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:soundgear-sisters-getaway-1148597707925628.mp4

## case_48

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_594, outcome-report_1244, secondary-report_686, delivery_593, outcome-report_1242, secondary-report_685
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:ai-cost-ownership-2699190287187759.jpg

## case_480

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1773, outcome-report_3726, secondary-report_1842, ad-limit_379, delivery_1774, outcome-report_3728, secondary-report_1843, ad-limit_381
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1773, outcome-report_3726, secondary-report_1842, ad-limit_379, delivery_1774, outcome-report_3728, secondary-report_1843, ad-limit_381, counterfactual:ad_58:scope_955:plus_one_secondary_event, counterfactual:ad_61:scope_956:plus_one_secondary_event, counterfactual:ad_58:scope_955:minus_one_outcome, counterfactual:ad_61:scope_956:minus_one_outcome
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1773, outcome-report_3726, secondary-report_1842, ad-limit_379, delivery_1774, outcome-report_3728, secondary-report_1843, ad-limit_381, counterfactual:ad_58:scope_955:plus_one_secondary_event, counterfactual:ad_61:scope_956:plus_one_secondary_event, counterfactual:ad_58:scope_955:minus_one_outcome, counterfactual:ad_61:scope_956:minus_one_outcome
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1773, outcome-report_3726, secondary-report_1842, ad-limit_379, delivery_1774, outcome-report_3728, secondary-report_1843, ad-limit_381

## case_481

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1184, outcome-report_2475, secondary-report_1253, delivery_1185, outcome-report_2477, secondary-report_1254, counterfactual:ad_107:scope_572:minus_one_outcome, counterfactual:ad_108:scope_572:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1184, outcome-report_2475, secondary-report_1253, delivery_1185, outcome-report_2477, secondary-report_1254
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1184, outcome-report_2475, secondary-report_1253, delivery_1185, outcome-report_2477, secondary-report_1254
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1184, outcome-report_2475, secondary-report_1253, delivery_1185, outcome-report_2477, secondary-report_1254
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1184, outcome-report_2475, secondary-report_1253, delivery_1185, outcome-report_2477, secondary-report_1254

## case_482

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1188, outcome-report_2482, secondary-report_1257, ad-limit_113, delivery_1187, outcome-report_2484, secondary-report_1256, counterfactual:ad_101:scope_574:minus_one_outcome
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1188, outcome-report_2482, secondary-report_1257, ad-limit_113, delivery_1187, outcome-report_2484, secondary-report_1256

## case_483

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2279, outcome-report_4787, secondary-report_2302, delivery_2280, outcome-report_4789, secondary-report_2303
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2279, outcome-report_4787, secondary-report_2302, delivery_2280, outcome-report_4789, secondary-report_2303, counterfactual:ad_67:scope_1312:minus_one_outcome, counterfactual:ad_68:scope_1312:minus_one_outcome

## case_484

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1775, outcome-report_3730, secondary-report_1844, delivery_1777, outcome-report_3734, secondary-report_1846, counterfactual:ad_63:scope_957:minus_one_outcome, counterfactual:ad_64:scope_959:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1775, outcome-report_3730, secondary-report_1844, delivery_1777, outcome-report_3734, secondary-report_1846

## case_485

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2283, outcome-report_4795, secondary-report_2305, delivery_2284, outcome-report_4797, secondary-report_2306
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2283, outcome-report_4795, secondary-report_2305, delivery_2284, outcome-report_4797, secondary-report_2306, counterfactual:ad_46:scope_1315:minus_one_outcome, counterfactual:ad_47:scope_1315:minus_one_outcome

## case_486

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_609, outcome-report_1274, secondary-report_701, delivery_608, outcome-report_1272, secondary-report_700, counterfactual:ad_165:scope_183:minus_one_outcome, counterfactual:ad_63:scope_183:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_609, outcome-report_1274, secondary-report_701, delivery_608, outcome-report_1272, secondary-report_700

## case_487

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1190, outcome-report_2491, secondary-report_1259, delivery_1191, outcome-report_2490, secondary-report_1260, ad-limit_114
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1190, outcome-report_2491, secondary-report_1259, delivery_1191, outcome-report_2490, secondary-report_1260, ad-limit_114, counterfactual:ad_05:scope_576:minus_one_outcome
  - `obligation_3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1190, outcome-report_2491, secondary-report_1259, delivery_1191, outcome-report_2490, secondary-report_1260, ad-limit_114
  - `obligation_4` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1190, outcome-report_2491, secondary-report_1259, delivery_1191, outcome-report_2490, secondary-report_1260, ad-limit_114, counterfactual:ad_05:scope_576:minus_one_outcome
  - `obligation_5` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_1190, outcome-report_2491, secondary-report_1259, delivery_1191, outcome-report_2490, secondary-report_1260, ad-limit_114

## case_488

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1779, outcome-report_3738, secondary-report_1848, ad-limit_383, delivery_1780, outcome-report_3740, secondary-report_1849, ad-limit_385, counterfactual:ad_75:scope_961:plus_one_secondary_event, counterfactual:ad_76:scope_962:plus_one_secondary_event, counterfactual:ad_75:scope_961:minus_one_outcome, counterfactual:ad_76:scope_962:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1779, outcome-report_3738, secondary-report_1848, ad-limit_383, delivery_1780, outcome-report_3740, secondary-report_1849, ad-limit_385
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1779, outcome-report_3738, secondary-report_1848, ad-limit_383, delivery_1780, outcome-report_3740, secondary-report_1849, ad-limit_385
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1779, outcome-report_3738, secondary-report_1848, ad-limit_383, delivery_1780, outcome-report_3740, secondary-report_1849, ad-limit_385
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1779, outcome-report_3738, secondary-report_1848, ad-limit_383, delivery_1780, outcome-report_3740, secondary-report_1849, ad-limit_385

## case_49

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1337, outcome-report_2815, secondary-report_1406, delivery_1335, outcome-report_2811, secondary-report_1404, counterfactual:ad_71:scope_668:minus_one_outcome, counterfactual:ad_72:scope_666:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1337, outcome-report_2815, secondary-report_1406, delivery_1335, outcome-report_2811, secondary-report_1404

## case_490

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_795, outcome-report_1589, secondary-report_864, ad-limit_55, delivery_797, outcome-report_1593, secondary-report_866, delivery_796, outcome-report_1591, secondary-report_865
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_795, outcome-report_1589, secondary-report_864, ad-limit_55, delivery_797, outcome-report_1593, secondary-report_866, delivery_796, outcome-report_1591, secondary-report_865
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_795, outcome-report_1589, secondary-report_864, ad-limit_55, delivery_797, outcome-report_1593, secondary-report_866, delivery_796, outcome-report_1591, secondary-report_865, counterfactual:ad_75:scope_317:minus_one_outcome, counterfactual:ad_76:scope_317:minus_one_outcome, counterfactual:ad_76:scope_318:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_795, outcome-report_1589, secondary-report_864, ad-limit_55, delivery_797, outcome-report_1593, secondary-report_866, delivery_796, outcome-report_1591, secondary-report_865

## case_491

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1783, outcome-report_3746, secondary-report_1852, delivery_1784, outcome-report_3748, secondary-report_1853, counterfactual:ad_131:scope_964:minus_one_outcome, counterfactual:ad_132:scope_964:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1783, outcome-report_3746, secondary-report_1852, delivery_1784, outcome-report_3748, secondary-report_1853

## case_492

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
- Execution steps: `retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1787, outcome-report_3754, secondary-report_1856, ad-limit_387, delivery_1788, outcome-report_3756, secondary-report_1857, ad-limit_389, counterfactual:ad_123:scope_966:plus_one_secondary_event, counterfactual:ad_124:scope_967:plus_one_secondary_event, counterfactual:ad_123:scope_966:minus_one_outcome, counterfactual:ad_124:scope_967:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1787, outcome-report_3754, secondary-report_1856, ad-limit_387, delivery_1788, outcome-report_3756, secondary-report_1857, ad-limit_389
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1787, outcome-report_3754, secondary-report_1856, ad-limit_387, delivery_1788, outcome-report_3756, secondary-report_1857, ad-limit_389
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1787, outcome-report_3754, secondary-report_1856, ad-limit_387, delivery_1788, outcome-report_3756, secondary-report_1857, ad-limit_389
  - `obligation_5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1787, outcome-report_3754, secondary-report_1856, ad-limit_387, delivery_1788, outcome-report_3756, secondary-report_1857, ad-limit_389, counterfactual:ad_123:scope_966:plus_one_secondary_event, counterfactual:ad_124:scope_967:plus_one_secondary_event, counterfactual:ad_123:scope_966:minus_one_outcome, counterfactual:ad_124:scope_967:minus_one_outcome
  - `obligation_6` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1787, outcome-report_3754, secondary-report_1856, ad-limit_387, delivery_1788, outcome-report_3756, secondary-report_1857, ad-limit_389, counterfactual:ad_123:scope_966:plus_one_secondary_event, counterfactual:ad_124:scope_967:plus_one_secondary_event, counterfactual:ad_123:scope_966:minus_one_outcome, counterfactual:ad_124:scope_967:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_494

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2287, outcome-report_4803, secondary-report_2308, delivery_2288, outcome-report_4805, secondary-report_2309
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2287, outcome-report_4803, secondary-report_2308, delivery_2288, outcome-report_4805, secondary-report_2309
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg, media:airpods-max-sound-waves-3648227128660176.jpg
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2287, outcome-report_4803, secondary-report_2308, delivery_2288, outcome-report_4805, secondary-report_2309

## case_495

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2441, outcome-report_5118, secondary-report_2452, ad-limit_590, delivery_2442, outcome-report_5120, secondary-report_2453, ad-limit_591
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2441, outcome-report_5118, secondary-report_2452, ad-limit_590, delivery_2442, outcome-report_5120, secondary-report_2453, ad-limit_591
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:designed-to-work-1117316390974202.jpg, media:views-without-conversions-1132163459198338.jpg
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2441, outcome-report_5118, secondary-report_2452, ad-limit_590, delivery_2442, outcome-report_5120, secondary-report_2453, ad-limit_591
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_497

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1198, outcome-report_2506, secondary-report_1267, delivery_1199, outcome-report_2508, secondary-report_1268, counterfactual:ad_113:scope_581:minus_one_outcome, counterfactual:ad_114:scope_581:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1198, outcome-report_2506, secondary-report_1267, delivery_1199, outcome-report_2508, secondary-report_1268
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1198, outcome-report_2506, secondary-report_1267, delivery_1199, outcome-report_2508, secondary-report_1268
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1198, outcome-report_2506, secondary-report_1267, delivery_1199, outcome-report_2508, secondary-report_1268
  - `obligation_5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1198, outcome-report_2506, secondary-report_1267, delivery_1199, outcome-report_2508, secondary-report_1268

## case_498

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1201, outcome-report_2514, secondary-report_1270, delivery_1202, outcome-report_2513, secondary-report_1271, ad-limit_115, counterfactual:ad_68:scope_583:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1201, outcome-report_2514, secondary-report_1270, delivery_1202, outcome-report_2513, secondary-report_1271, ad-limit_115
  - `obligation_3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1201, outcome-report_2514, secondary-report_1270, delivery_1202, outcome-report_2513, secondary-report_1271, ad-limit_115

## case_499

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1792, outcome-report_3765, secondary-report_1861, ad-limit_393, delivery_1793, outcome-report_3767, secondary-report_1862, ad-limit_395, counterfactual:ad_41:scope_970:plus_one_secondary_event, counterfactual:ad_42:scope_971:plus_one_secondary_event, counterfactual:ad_41:scope_970:minus_one_outcome, counterfactual:ad_42:scope_971:minus_one_outcome
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1792, outcome-report_3765, secondary-report_1861, ad-limit_393, delivery_1793, outcome-report_3767, secondary-report_1862, ad-limit_395
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1792, outcome-report_3765, secondary-report_1861, ad-limit_393, delivery_1793, outcome-report_3767, secondary-report_1862, ad-limit_395
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1792, outcome-report_3765, secondary-report_1861, ad-limit_393, delivery_1793, outcome-report_3767, secondary-report_1862, ad-limit_395
  - `obligation_5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1792, outcome-report_3765, secondary-report_1861, ad-limit_393, delivery_1793, outcome-report_3767, secondary-report_1862, ad-limit_395

## case_50

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `propose_experiment`: **unresolved**; priced test lacks estimated_cost_usd; priced test lacks fits_budget; time-bound test lacks fits_deadline; refs: none
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_750, outcome-report_1499, secondary-report_819, ad-limit_10, delivery_752, outcome-report_1503, secondary-report_821, delivery_751, outcome-report_1501, secondary-report_820, counterfactual:ad_01:scope_287:minus_one_outcome, counterfactual:ad_05:scope_287:minus_one_outcome, counterfactual:ad_05:scope_288:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_500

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2443, outcome-report_5122, secondary-report_2454, ad-limit_594, delivery_2444, outcome-report_5124, secondary-report_2455, ad-limit_595
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2443, outcome-report_5122, secondary-report_2454, ad-limit_594, delivery_2444, outcome-report_5124, secondary-report_2455, ad-limit_595
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2443, outcome-report_5122, secondary-report_2454, ad-limit_594, delivery_2444, outcome-report_5124, secondary-report_2455, ad-limit_595, counterfactual:ad_139:scope_1435:minus_one_outcome, counterfactual:ad_140:scope_1436:minus_one_outcome
  - `obligation_4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2443, outcome-report_5122, secondary-report_2454, ad-limit_594, delivery_2444, outcome-report_5124, secondary-report_2455, ad-limit_595
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_501

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_606, outcome-report_1268, secondary-report_698, delivery_605, outcome-report_1266, secondary-report_697, counterfactual:ad_164:scope_181:minus_one_outcome, counterfactual:ad_63:scope_181:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_606, outcome-report_1268, secondary-report_698, delivery_605, outcome-report_1266, secondary-report_697

## case_502

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2291, outcome-report_4812, secondary-report_2311, delivery_2292, outcome-report_4814, secondary-report_2312
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2291, outcome-report_4812, secondary-report_2311, delivery_2292, outcome-report_4814, secondary-report_2312
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_503

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_704, outcome-report_1464, secondary-report_802, delivery_705, outcome-report_1466, secondary-report_803
  - `obligation_2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none

## case_505

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1801, outcome-report_3783, secondary-report_1870, ad-limit_397, delivery_1800, outcome-report_3781, secondary-report_1869, ad-limit_396, delivery_1802, outcome-report_3785, secondary-report_1871, counterfactual:ad_117:scope_975:minus_one_outcome, counterfactual:ad_118:scope_975:minus_one_outcome, counterfactual:ad_118:scope_976:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1801, outcome-report_3783, secondary-report_1870, ad-limit_397, delivery_1800, outcome-report_3781, secondary-report_1869, ad-limit_396, delivery_1802, outcome-report_3785, secondary-report_1871
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_507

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1206, outcome-report_2523, secondary-report_1275, delivery_1207, outcome-report_2525, secondary-report_1276, counterfactual:ad_37:scope_586:minus_one_outcome, counterfactual:ad_38:scope_586:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1206, outcome-report_2523, secondary-report_1275, delivery_1207, outcome-report_2525, secondary-report_1276
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:android-trade-in-1059952120380116.jpg, media:iphone-trade-in-1446205074020714.jpg

## case_510

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1212, outcome-report_2536, secondary-report_1281, delivery_1213, outcome-report_2538, secondary-report_1282, counterfactual:ad_131:scope_590:minus_one_outcome, counterfactual:ad_132:scope_590:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1212, outcome-report_2536, secondary-report_1281, delivery_1213, outcome-report_2538, secondary-report_1282

## case_512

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1809, outcome-report_3800, secondary-report_1878, ad-limit_398, delivery_1810, outcome-report_3802, secondary-report_1879, ad-limit_399, delivery_1811, outcome-report_3804, secondary-report_1880
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1809, outcome-report_3800, secondary-report_1878, ad-limit_398, delivery_1810, outcome-report_3802, secondary-report_1879, ad-limit_399, delivery_1811, outcome-report_3804, secondary-report_1880
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg, media:airpods-max-sound-waves-3648227128660176.jpg
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1809, outcome-report_3800, secondary-report_1878, ad-limit_398, delivery_1810, outcome-report_3802, secondary-report_1879, ad-limit_399, delivery_1811, outcome-report_3804, secondary-report_1880

## case_513

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2296, outcome-report_4823, secondary-report_2499, ad-limit_656, delivery_2295, outcome-report_4821, secondary-report_2314, ad-limit_659

## case_514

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1812, outcome-report_3807, secondary-report_1881, ad-limit_401, delivery_1813, outcome-report_3809, secondary-report_1882, ad-limit_403, counterfactual:ad_92:scope_982:plus_one_secondary_event, counterfactual:ad_93:scope_983:plus_one_secondary_event, counterfactual:ad_92:scope_982:minus_one_outcome, counterfactual:ad_93:scope_983:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1812, outcome-report_3807, secondary-report_1881, ad-limit_401, delivery_1813, outcome-report_3809, secondary-report_1882, ad-limit_403
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1812, outcome-report_3807, secondary-report_1881, ad-limit_401, delivery_1813, outcome-report_3809, secondary-report_1882, ad-limit_403
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1812, outcome-report_3807, secondary-report_1881, ad-limit_401, delivery_1813, outcome-report_3809, secondary-report_1882, ad-limit_403
  - `5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1812, outcome-report_3807, secondary-report_1881, ad-limit_401, delivery_1813, outcome-report_3809, secondary-report_1882, ad-limit_403, counterfactual:ad_92:scope_982:plus_one_secondary_event, counterfactual:ad_93:scope_983:plus_one_secondary_event, counterfactual:ad_92:scope_982:minus_one_outcome, counterfactual:ad_93:scope_983:minus_one_outcome

## case_515

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2446, outcome-report_5128, secondary-report_2457, ad-limit_599, delivery_2445, outcome-report_5126, secondary-report_2456, ad-limit_598
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2446, outcome-report_5128, secondary-report_2457, ad-limit_599, delivery_2445, outcome-report_5126, secondary-report_2456, ad-limit_598
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_516

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2298, outcome-report_4827, secondary-report_2317, delivery_2299, outcome-report_4829, secondary-report_2318
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2298, outcome-report_4827, secondary-report_2317, delivery_2299, outcome-report_4829, secondary-report_2318
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg, media:airpods-max-sound-waves-3648227128660176.jpg
  - `4` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2298, outcome-report_4827, secondary-report_2317, delivery_2299, outcome-report_4829, secondary-report_2318
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_517

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2301, outcome-report_4833, secondary-report_2320, delivery_2302, outcome-report_4835, secondary-report_2321
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2301, outcome-report_4833, secondary-report_2320, delivery_2302, outcome-report_4835, secondary-report_2321, counterfactual:ad_33:scope_1328:minus_one_outcome, counterfactual:ad_34:scope_1328:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_518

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1218, outcome-report_2551, secondary-report_1287, ad-limit_764, delivery_1219, outcome-report_2550, secondary-report_1288, ad-limit_766
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1218, outcome-report_2551, secondary-report_1287, ad-limit_764, delivery_1219, outcome-report_2550, secondary-report_1288, ad-limit_766
  - `obligation_3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1218, outcome-report_2551, secondary-report_1287, ad-limit_764, delivery_1219, outcome-report_2550, secondary-report_1288, ad-limit_766

## case_519

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1814, outcome-report_3811, secondary-report_1883, delivery_1815, outcome-report_3813, secondary-report_1884, delivery_1816, outcome-report_3815, secondary-report_1885, counterfactual:ad_24:scope_984:minus_one_outcome, counterfactual:ad_24:scope_985:minus_one_outcome, counterfactual:ad_25:scope_986:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1814, outcome-report_3811, secondary-report_1883, delivery_1815, outcome-report_3813, secondary-report_1884, delivery_1816, outcome-report_3815, secondary-report_1885

## case_52

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_622, outcome-report_1300, secondary-report_715, ad-limit_704, delivery_621, outcome-report_1298, secondary-report_714, ad-limit_703
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_52, delivery_622, outcome-report_1300, secondary-report_715, ad-limit_704, delivery_621, outcome-report_1298, secondary-report_714, ad-limit_703
  - `3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_520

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1222, outcome-report_2557, secondary-report_1291, ad-limit_722, delivery_1221, outcome-report_2558, secondary-report_1290, ad-limit_724
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1222, outcome-report_2557, secondary-report_1291, ad-limit_722, delivery_1221, outcome-report_2558, secondary-report_1290, ad-limit_724, ad_12|scope_596, ad_13|scope_596
  - `3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1222, outcome-report_2557, secondary-report_1291, ad-limit_722, delivery_1221, outcome-report_2558, secondary-report_1290, ad-limit_724

## case_521

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1224, outcome-report_2562, secondary-report_1293, delivery_1225, outcome-report_2564, secondary-report_1294, counterfactual:ad_75:scope_598:minus_one_outcome, counterfactual:ad_76:scope_598:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1224, outcome-report_2562, secondary-report_1293, delivery_1225, outcome-report_2564, secondary-report_1294

## case_522

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1227, outcome-report_2570, secondary-report_1296, delivery_1228, outcome-report_2569, secondary-report_1297, ad-limit_116
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1227, outcome-report_2570, secondary-report_1296, delivery_1228, outcome-report_2569, secondary-report_1297, ad-limit_116
  - `gap` `unresolved_gap`: **unresolved**; A plan before the booking deadline is required.; refs: none

## case_523

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2447, outcome-report_5130, secondary-report_2458, ad-limit_602, delivery_2448, outcome-report_5132, secondary-report_2459, ad-limit_603
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2447, outcome-report_5130, secondary-report_2458, ad-limit_602, delivery_2448, outcome-report_5132, secondary-report_2459, ad-limit_603
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2447, outcome-report_5130, secondary-report_2458, ad-limit_602, delivery_2448, outcome-report_5132, secondary-report_2459, ad-limit_603, counterfactual:ad_85:scope_1439:minus_one_outcome, counterfactual:ad_86:scope_1440:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_525

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1229, outcome-report_2575, secondary-report_1298, delivery_1230, outcome-report_2574, secondary-report_1299, ad-limit_117
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1229, outcome-report_2575, secondary-report_1298, delivery_1230, outcome-report_2574, secondary-report_1299, ad-limit_117
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_526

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1822, outcome-report_3828, secondary-report_1891, ad-limit_407, delivery_1821, outcome-report_3826, secondary-report_1890, ad-limit_406, delivery_1823, outcome-report_3830, secondary-report_1892
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1822, outcome-report_3828, secondary-report_1891, ad-limit_407, delivery_1821, outcome-report_3826, secondary-report_1890, ad-limit_406, delivery_1823, outcome-report_3830, secondary-report_1892, counterfactual:ad_97:scope_990:minus_one_outcome, counterfactual:ad_98:scope_990:minus_one_outcome, counterfactual:ad_98:scope_991:minus_one_outcome
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1822, outcome-report_3828, secondary-report_1891, ad-limit_407, delivery_1821, outcome-report_3826, secondary-report_1890, ad-limit_406, delivery_1823, outcome-report_3830, secondary-report_1892
  - `4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none

## case_528

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_528, delivery_652, outcome-report_1360, secondary-report_746, delivery_651, outcome-report_1358, secondary-report_745
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:app-early-access-1829335934289583.jpg

## case_529

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1826, outcome-report_3837, secondary-report_1895, ad-limit_412, delivery_1827, outcome-report_3839, secondary-report_1896, ad-limit_413, delivery_1828, outcome-report_3841, secondary-report_1897, counterfactual:ad_92:scope_994:minus_one_outcome, counterfactual:ad_93:scope_994:minus_one_outcome, counterfactual:ad_93:scope_995:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1826, outcome-report_3837, secondary-report_1895, ad-limit_412, delivery_1827, outcome-report_3839, secondary-report_1896, ad-limit_413, delivery_1828, outcome-report_3841, secondary-report_1897

## case_531

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_663, outcome-report_1382, secondary-report_758, delivery_664, outcome-report_1384, secondary-report_759
  - `obligation_2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none

## case_532

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2449, outcome-report_5134, secondary-report_2460, delivery_2450, outcome-report_5136, secondary-report_2461, counterfactual:ad_09:scope_1441:plus_one_secondary_event, counterfactual:ad_11:scope_1441:plus_one_secondary_event
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2449, outcome-report_5134, secondary-report_2460, delivery_2450, outcome-report_5136, secondary-report_2461

## case_533

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2451, outcome-report_5138, secondary-report_2462, ad-limit_606, delivery_2452, outcome-report_5140, secondary-report_2463, ad-limit_607, delivery_2453, outcome-report_5142, secondary-report_2464, counterfactual:ad_41:scope_1442:minus_one_outcome, counterfactual:ad_42:scope_1443:minus_one_outcome, counterfactual:ad_45:scope_1442:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_534

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2305, outcome-report_4842, secondary-report_2323, delivery_2306, outcome-report_4844, secondary-report_2324
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2305, outcome-report_4842, secondary-report_2323, delivery_2306, outcome-report_4844, secondary-report_2324

## case_535

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1235, outcome-report_2591, secondary-report_1304, delivery_1236, outcome-report_2589, secondary-report_1305, ad-limit_118, counterfactual:ad_63:scope_605:minus_one_outcome, counterfactual:ad_64:scope_605:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1235, outcome-report_2591, secondary-report_1304, delivery_1236, outcome-report_2589, secondary-report_1305, ad-limit_118
  - `gap` `unresolved_gap`: **verified**; The client needs eligible attributed first app opens and wants a plan before the booking deadline.; refs: none

## case_536

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_536, delivery_2310, outcome-report_5245, secondary-report_2327, ad-limit_850, delivery_2309, outcome-report_5244, secondary-report_2326, ad-limit_849
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2310, outcome-report_5245, secondary-report_2327, ad-limit_850, delivery_2309, outcome-report_5244, secondary-report_2326, ad-limit_849
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2310, outcome-report_5245, secondary-report_2327, ad-limit_850, delivery_2309, outcome-report_5244, secondary-report_2326, ad-limit_849
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_537

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1829, outcome-report_3844, secondary-report_1898, ad-limit_414, delivery_1830, outcome-report_3846, secondary-report_1899, ad-limit_415, delivery_1831, outcome-report_3848, secondary-report_1900
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1829, outcome-report_3844, secondary-report_1898, ad-limit_414, delivery_1830, outcome-report_3846, secondary-report_1899, ad-limit_415, delivery_1831, outcome-report_3848, secondary-report_1900
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1829, outcome-report_3844, secondary-report_1898, ad-limit_414, delivery_1830, outcome-report_3846, secondary-report_1899, ad-limit_415, delivery_1831, outcome-report_3848, secondary-report_1900
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1829, outcome-report_3844, secondary-report_1898, ad-limit_414, delivery_1830, outcome-report_3846, secondary-report_1899, ad-limit_415, delivery_1831, outcome-report_3848, secondary-report_1900
  - `5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1829, outcome-report_3844, secondary-report_1898, ad-limit_414, delivery_1830, outcome-report_3846, secondary-report_1899, ad-limit_415, delivery_1831, outcome-report_3848, secondary-report_1900
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_538

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1832, outcome-report_3851, secondary-report_1901, delivery_1834, outcome-report_3855, secondary-report_1903, delivery_1833, outcome-report_3853, secondary-report_1902, delivery_1835, outcome-report_3857, secondary-report_1904, counterfactual:ad_21:scope_998:minus_one_outcome, counterfactual:ad_21:scope_999:minus_one_outcome, counterfactual:ad_23:scope_998:minus_one_outcome, counterfactual:ad_23:scope_999:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1832, outcome-report_3851, secondary-report_1901, delivery_1834, outcome-report_3855, secondary-report_1903, delivery_1833, outcome-report_3853, secondary-report_1902, delivery_1835, outcome-report_3857, secondary-report_1904

## case_539

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_523, outcome-report_1102, secondary-report_612, delivery_524, outcome-report_1104, secondary-report_613

## case_54

- Overall: **FAIL**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PARTIAL`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PARTIAL`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `FAIL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: 6: counterfactual calculation is missing
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_825, outcome-report_1654, secondary-report_894, ad-limit_713, delivery_826, outcome-report_1653, secondary-report_895, ad-limit_715
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_825, outcome-report_1654, secondary-report_894, ad-limit_713, delivery_826, outcome-report_1653, secondary-report_895, ad-limit_715, ad_41|scope_336, ad_42|scope_336
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_825, outcome-report_1654, secondary-report_894, ad-limit_713, delivery_826, outcome-report_1653, secondary-report_895, ad-limit_715, ad_41|scope_336, ad_42|scope_336
  - `4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_825, outcome-report_1654, secondary-report_894, ad-limit_713, delivery_826, outcome-report_1653, secondary-report_895, ad-limit_715
  - `5` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_825, outcome-report_1654, secondary-report_894, ad-limit_713, delivery_826, outcome-report_1653, secondary-report_895, ad-limit_715, ad_41|scope_336, ad_42|scope_336
  - `6` `run_counterfactual`: **unresolved**; counterfactual calculation is missing; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_541

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_541, delivery_711, outcome-report_1478, secondary-report_809, delivery_712, outcome-report_1480, secondary-report_810
  - `obligation_2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_711, outcome-report_1478, secondary-report_809, delivery_712, outcome-report_1480, secondary-report_810
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_542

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1237, outcome-report_2593, secondary-report_1306, delivery_1238, outcome-report_2595, secondary-report_1307, counterfactual:ad_107:scope_606:minus_one_outcome, counterfactual:ad_108:scope_606:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1237, outcome-report_2593, secondary-report_1306, delivery_1238, outcome-report_2595, secondary-report_1307
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1237, outcome-report_2593, secondary-report_1306, delivery_1238, outcome-report_2595, secondary-report_1307
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1237, outcome-report_2593, secondary-report_1306, delivery_1238, outcome-report_2595, secondary-report_1307
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1237, outcome-report_2593, secondary-report_1306, delivery_1238, outcome-report_2595, secondary-report_1307

## case_543

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1841, outcome-report_3870, secondary-report_1910, delivery_1842, outcome-report_3872, secondary-report_1911, counterfactual:ad_85:scope_1003:minus_one_outcome, counterfactual:ad_86:scope_1003:minus_one_outcome
  - `obligation_2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1841, outcome-report_3870, secondary-report_1910, delivery_1842, outcome-report_3872, secondary-report_1911

## case_544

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1847, outcome-report_3882, secondary-report_1916, ad-limit_419, delivery_1848, outcome-report_3884, secondary-report_1917, ad-limit_421, counterfactual:ad_117:scope_1006:plus_one_secondary_event, counterfactual:ad_118:scope_1007:plus_one_secondary_event, counterfactual:ad_117:scope_1006:minus_one_outcome, counterfactual:ad_118:scope_1007:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1847, outcome-report_3882, secondary-report_1916, ad-limit_419, delivery_1848, outcome-report_3884, secondary-report_1917, ad-limit_421
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1847, outcome-report_3882, secondary-report_1916, ad-limit_419, delivery_1848, outcome-report_3884, secondary-report_1917, ad-limit_421
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1847, outcome-report_3882, secondary-report_1916, ad-limit_419, delivery_1848, outcome-report_3884, secondary-report_1917, ad-limit_421

## case_545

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
- Execution steps: `retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1240, outcome-report_2601, secondary-report_1309, delivery_1241, outcome-report_2600, secondary-report_1310, ad-limit_119, counterfactual:ad_98:scope_608:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1240, outcome-report_2601, secondary-report_1309, delivery_1241, outcome-report_2600, secondary-report_1310, ad-limit_119
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1240, outcome-report_2601, secondary-report_1309, delivery_1241, outcome-report_2600, secondary-report_1310, ad-limit_119
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_546

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1849, outcome-report_3886, secondary-report_1918, ad-limit_422, delivery_1850, outcome-report_3888, secondary-report_1919, ad-limit_423, delivery_1851, outcome-report_3890, secondary-report_1920
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1849, outcome-report_3886, secondary-report_1918, ad-limit_422, delivery_1850, outcome-report_3888, secondary-report_1919, ad-limit_423, delivery_1851, outcome-report_3890, secondary-report_1920
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_547

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1852, outcome-report_3893, secondary-report_1921, delivery_1854, outcome-report_3897, secondary-report_1923, delivery_1853, outcome-report_3895, secondary-report_1922, delivery_1855, outcome-report_3899, secondary-report_1924, counterfactual:ad_123:scope_1010:minus_one_outcome, counterfactual:ad_123:scope_1011:minus_one_outcome, counterfactual:ad_124:scope_1010:minus_one_outcome, counterfactual:ad_124:scope_1011:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1852, outcome-report_3893, secondary-report_1921, delivery_1854, outcome-report_3897, secondary-report_1923, delivery_1853, outcome-report_3895, secondary-report_1922, delivery_1855, outcome-report_3899, secondary-report_1924

## case_548

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1242, outcome-report_2604, secondary-report_1311, delivery_1243, outcome-report_2606, secondary-report_1312
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1242, outcome-report_2604, secondary-report_1311, delivery_1243, outcome-report_2606, secondary-report_1312, counterfactual:ad_113:scope_609:minus_one_outcome, counterfactual:ad_114:scope_609:minus_one_outcome

## case_55

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_828, outcome-report_1661, secondary-report_897, delivery_829, outcome-report_1659, secondary-report_898, ad-limit_72
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_828, outcome-report_1661, secondary-report_897, delivery_829, outcome-report_1659, secondary-report_898, ad-limit_72
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_550

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_550, delivery_529, outcome-report_1114, secondary-report_618, delivery_530, outcome-report_1116, secondary-report_619
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:apple-watch-series-12-1413050974101019.jpg

## case_551

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1248, outcome-report_2618, secondary-report_1317, delivery_1249, outcome-report_2620, secondary-report_1318, counterfactual:ad_135:scope_613:minus_one_outcome, counterfactual:ad_136:scope_613:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1248, outcome-report_2618, secondary-report_1317, delivery_1249, outcome-report_2620, secondary-report_1318

## case_552

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1858, outcome-report_3905, secondary-report_1927, ad-limit_424, delivery_1859, outcome-report_3907, secondary-report_1928, ad-limit_425, delivery_1860, outcome-report_3909, secondary-report_1929, counterfactual:ad_63:scope_1013:minus_one_outcome, counterfactual:ad_64:scope_1013:minus_one_outcome, counterfactual:ad_64:scope_1014:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1858, outcome-report_3905, secondary-report_1927, ad-limit_424, delivery_1859, outcome-report_3907, secondary-report_1928, ad-limit_425, delivery_1860, outcome-report_3909, secondary-report_1929

## case_553

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1251, outcome-report_2624, secondary-report_1320, delivery_1252, outcome-report_2626, secondary-report_1321, counterfactual:ad_139:scope_615:minus_one_outcome, counterfactual:ad_140:scope_615:minus_one_outcome
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1251, outcome-report_2624, secondary-report_1320, delivery_1252, outcome-report_2626, secondary-report_1321
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1251, outcome-report_2624, secondary-report_1320, delivery_1252, outcome-report_2626, secondary-report_1321
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1251, outcome-report_2624, secondary-report_1320, delivery_1252, outcome-report_2626, secondary-report_1321
  - `5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1251, outcome-report_2624, secondary-report_1320, delivery_1252, outcome-report_2626, secondary-report_1321

## case_554

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1254, outcome-report_2633, secondary-report_1323, delivery_1255, outcome-report_2632, secondary-report_1324
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1254, outcome-report_2633, secondary-report_1323, delivery_1255, outcome-report_2632, secondary-report_1324, counterfactual:ad_113:scope_617:minus_one_outcome, counterfactual:ad_114:scope_617:minus_one_outcome

## case_555

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1257, outcome-report_2639, secondary-report_1326, delivery_1258, outcome-report_2638, secondary-report_1327, ad-limit_120, counterfactual:ad_64:scope_619:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1257, outcome-report_2639, secondary-report_1326, delivery_1258, outcome-report_2638, secondary-report_1327, ad-limit_120
  - `obligation_3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1257, outcome-report_2639, secondary-report_1326, delivery_1258, outcome-report_2638, secondary-report_1327, ad-limit_120
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1257, outcome-report_2639, secondary-report_1326, delivery_1258, outcome-report_2638, secondary-report_1327, ad-limit_120
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_556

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1861, outcome-report_3912, secondary-report_1930, ad-limit_426, delivery_1862, outcome-report_3914, secondary-report_1931, ad-limit_427, delivery_1863, outcome-report_3916, secondary-report_1932
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1861, outcome-report_3912, secondary-report_1930, ad-limit_426, delivery_1862, outcome-report_3914, secondary-report_1931, ad-limit_427, delivery_1863, outcome-report_3916, secondary-report_1932, counterfactual:ad_28:scope_1015:minus_one_outcome, counterfactual:ad_29:scope_1015:minus_one_outcome, counterfactual:ad_29:scope_1016:minus_one_outcome
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:bring-your-phone-still-1448495016928983.jpg, media:bring-your-phone-video-1001434886017838.mp4
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1861, outcome-report_3912, secondary-report_1930, ad-limit_426, delivery_1862, outcome-report_3914, secondary-report_1931, ad-limit_427, delivery_1863, outcome-report_3916, secondary-report_1932
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_557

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1864, outcome-report_3919, secondary-report_1933, ad-limit_429, delivery_1865, outcome-report_3921, secondary-report_1934, ad-limit_431, counterfactual:ad_50:scope_1017:plus_one_secondary_event, counterfactual:ad_51:scope_1018:plus_one_secondary_event, counterfactual:ad_50:scope_1017:minus_one_outcome, counterfactual:ad_51:scope_1018:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1864, outcome-report_3919, secondary-report_1933, ad-limit_429, delivery_1865, outcome-report_3921, secondary-report_1934, ad-limit_431
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1864, outcome-report_3919, secondary-report_1933, ad-limit_429, delivery_1865, outcome-report_3921, secondary-report_1934, ad-limit_431
  - `obligation_4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1864, outcome-report_3919, secondary-report_1933, ad-limit_429, delivery_1865, outcome-report_3921, secondary-report_1934, ad-limit_431
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1864, outcome-report_3919, secondary-report_1933, ad-limit_429, delivery_1865, outcome-report_3921, secondary-report_1934, ad-limit_431
  - `obligation_6` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1864, outcome-report_3919, secondary-report_1933, ad-limit_429, delivery_1865, outcome-report_3921, secondary-report_1934, ad-limit_431, counterfactual:ad_50:scope_1017:plus_one_secondary_event, counterfactual:ad_51:scope_1018:plus_one_secondary_event, counterfactual:ad_50:scope_1017:minus_one_outcome, counterfactual:ad_51:scope_1018:minus_one_outcome

## case_559

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1262, outcome-report_2651, secondary-report_1331, delivery_1263, outcome-report_2650, secondary-report_1332, ad-limit_121, counterfactual:ad_51:scope_622:minus_one_outcome
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1262, outcome-report_2651, secondary-report_1331, delivery_1263, outcome-report_2650, secondary-report_1332, ad-limit_121, counterfactual:ad_51:scope_622:minus_one_outcome
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1262, outcome-report_2651, secondary-report_1331, delivery_1263, outcome-report_2650, secondary-report_1332, ad-limit_121
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1262, outcome-report_2651, secondary-report_1331, delivery_1263, outcome-report_2650, secondary-report_1332, ad-limit_121, counterfactual:ad_51:scope_622:minus_one_outcome
  - `gap` `unresolved_gap`: **unresolved**; Require at least 11 confirmed outcomes before funding an unproven option.; refs: none

## case_561

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_561, delivery_615, outcome-report_1286, secondary-report_707, delivery_614, outcome-report_1284, secondary-report_706

## case_562

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1264, outcome-report_2654, secondary-report_1333, delivery_1265, outcome-report_2656, secondary-report_1334, counterfactual:ad_54:scope_623:minus_one_outcome, counterfactual:ad_55:scope_623:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1264, outcome-report_2654, secondary-report_1333, delivery_1265, outcome-report_2656, secondary-report_1334

## case_565

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_693, outcome-report_1442, secondary-report_791, delivery_694, outcome-report_1444, secondary-report_792, delivery_695, outcome-report_1446, secondary-report_793
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_693, outcome-report_1442, secondary-report_791, delivery_694, outcome-report_1444, secondary-report_792, delivery_695, outcome-report_1446, secondary-report_793
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_567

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1873, outcome-report_3938, secondary-report_1942, ad-limit_443, delivery_1874, outcome-report_3940, secondary-report_1943, ad-limit_445, counterfactual:ad_37:scope_1025:plus_one_secondary_event, counterfactual:ad_38:scope_1026:plus_one_secondary_event, counterfactual:ad_37:scope_1025:minus_one_outcome, counterfactual:ad_38:scope_1026:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1873, outcome-report_3938, secondary-report_1942, ad-limit_443, delivery_1874, outcome-report_3940, secondary-report_1943, ad-limit_445
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1873, outcome-report_3938, secondary-report_1942, ad-limit_443, delivery_1874, outcome-report_3940, secondary-report_1943, ad-limit_445
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1873, outcome-report_3938, secondary-report_1942, ad-limit_443, delivery_1874, outcome-report_3940, secondary-report_1943, ad-limit_445
  - `5` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1873, outcome-report_3938, secondary-report_1942, ad-limit_443, delivery_1874, outcome-report_3940, secondary-report_1943, ad-limit_445
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_568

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
- Execution steps: `retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1270, outcome-report_2669, secondary-report_1339, delivery_1271, outcome-report_2667, secondary-report_1340, ad-limit_122
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1270, outcome-report_2669, secondary-report_1339, delivery_1271, outcome-report_2667, secondary-report_1340, ad-limit_122
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1270, outcome-report_2669, secondary-report_1339, delivery_1271, outcome-report_2667, secondary-report_1340, ad-limit_122
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1270, outcome-report_2669, secondary-report_1339, delivery_1271, outcome-report_2667, secondary-report_1340, ad-limit_122
  - `obligation_5` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1270, outcome-report_2669, secondary-report_1339, delivery_1271, outcome-report_2667, secondary-report_1340, ad-limit_122
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_569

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2454, outcome-report_5144, secondary-report_2465, delivery_2455, outcome-report_5146, secondary-report_2466, counterfactual:ad_50:scope_1444:plus_one_secondary_event, counterfactual:ad_51:scope_1444:plus_one_secondary_event
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2454, outcome-report_5144, secondary-report_2465, delivery_2455, outcome-report_5146, secondary-report_2466
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2454, outcome-report_5144, secondary-report_2465, delivery_2455, outcome-report_5146, secondary-report_2466
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_57

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1964, outcome-report_4128, secondary-report_2032, delivery_1965, outcome-report_4130, secondary-report_2033
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1964, outcome-report_4128, secondary-report_2032, delivery_1965, outcome-report_4130, secondary-report_2033, counterfactual:ad_28:scope_1085:minus_one_outcome, counterfactual:ad_29:scope_1085:minus_one_outcome

## case_570

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2313, outcome-report_4859, secondary-report_2330, ad-limit_632, delivery_2312, outcome-report_4857, secondary-report_2329, ad-limit_635
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2313, outcome-report_4859, secondary-report_2330, ad-limit_632, delivery_2312, outcome-report_4857, secondary-report_2329, ad-limit_635
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2313, outcome-report_4859, secondary-report_2330, ad-limit_632, delivery_2312, outcome-report_4857, secondary-report_2329, ad-limit_635
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2313, outcome-report_4859, secondary-report_2330, ad-limit_632, delivery_2312, outcome-report_4857, secondary-report_2329, ad-limit_635
  - `5` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2313, outcome-report_4859, secondary-report_2330, ad-limit_632, delivery_2312, outcome-report_4857, secondary-report_2329, ad-limit_635
  - `6` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2313, outcome-report_4859, secondary-report_2330, ad-limit_632, delivery_2312, outcome-report_4857, secondary-report_2329, ad-limit_635

## case_571

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1272, outcome-report_2674, secondary-report_1341, delivery_1273, outcome-report_2672, secondary-report_1342, ad-limit_123, counterfactual:ad_23:scope_628:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none

## case_572

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2315, outcome-report_4863, secondary-report_2332, delivery_2316, outcome-report_4865, secondary-report_2333
  - `obligation_2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2315, outcome-report_4863, secondary-report_2332, delivery_2316, outcome-report_4865, secondary-report_2333, counterfactual:ad_131:scope_1337:minus_one_outcome, counterfactual:ad_132:scope_1337:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_573

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2318, outcome-report_4869, secondary-report_2335, delivery_2319, outcome-report_4871, secondary-report_2336
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2318, outcome-report_4869, secondary-report_2335, delivery_2319, outcome-report_4871, secondary-report_2336, counterfactual:ad_113:scope_1340:minus_one_outcome, counterfactual:ad_114:scope_1340:minus_one_outcome

## case_574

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1875, outcome-report_3942, secondary-report_1944, ad-limit_447, delivery_1876, outcome-report_3944, secondary-report_1945, ad-limit_449, counterfactual:ad_33:scope_1027:plus_one_secondary_event, counterfactual:ad_34:scope_1028:plus_one_secondary_event, counterfactual:ad_33:scope_1027:minus_one_outcome, counterfactual:ad_34:scope_1028:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1875, outcome-report_3942, secondary-report_1944, ad-limit_447, delivery_1876, outcome-report_3944, secondary-report_1945, ad-limit_449
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1875, outcome-report_3942, secondary-report_1944, ad-limit_447, delivery_1876, outcome-report_3944, secondary-report_1945, ad-limit_449
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1875, outcome-report_3942, secondary-report_1944, ad-limit_447, delivery_1876, outcome-report_3944, secondary-report_1945, ad-limit_449

## case_575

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:stack-leatherette-fit-and-finish-2566306807184176-01.jpg, media:stack-leatherette-fit-and-finish-2566306807184176-02.jpg
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1878, outcome-report_3948, secondary-report_1947, ad-limit_451, delivery_1877, outcome-report_3946, secondary-report_1946, ad-limit_450, delivery_1879, outcome-report_3950, secondary-report_1948
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1878, outcome-report_3948, secondary-report_1947, ad-limit_451, delivery_1877, outcome-report_3946, secondary-report_1946, ad-limit_450, delivery_1879, outcome-report_3950, secondary-report_1948, counterfactual:ad_33:scope_1029:minus_one_outcome, counterfactual:ad_34:scope_1029:minus_one_outcome, counterfactual:ad_34:scope_1030:minus_one_outcome
  - `4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1878, outcome-report_3948, secondary-report_1947, ad-limit_451, delivery_1877, outcome-report_3946, secondary-report_1946, ad-limit_450, delivery_1879, outcome-report_3950, secondary-report_1948

## case_576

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1880, outcome-report_3953, secondary-report_1949, ad-limit_453, delivery_1881, outcome-report_3955, secondary-report_1950, ad-limit_455, counterfactual:ad_58:scope_1031:plus_one_secondary_event, counterfactual:ad_61:scope_1032:plus_one_secondary_event, counterfactual:ad_58:scope_1031:minus_one_outcome, counterfactual:ad_61:scope_1032:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1880, outcome-report_3953, secondary-report_1949, ad-limit_453, delivery_1881, outcome-report_3955, secondary-report_1950, ad-limit_455
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1880, outcome-report_3953, secondary-report_1949, ad-limit_453, delivery_1881, outcome-report_3955, secondary-report_1950, ad-limit_455
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1880, outcome-report_3953, secondary-report_1949, ad-limit_453, delivery_1881, outcome-report_3955, secondary-report_1950, ad-limit_455
  - `obligation_5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1880, outcome-report_3953, secondary-report_1949, ad-limit_453, delivery_1881, outcome-report_3955, secondary-report_1950, ad-limit_455
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_577

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1275, outcome-report_2679, secondary-report_1344, delivery_1276, outcome-report_2681, secondary-report_1345, counterfactual:ad_50:scope_630:minus_one_outcome, counterfactual:ad_51:scope_630:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1275, outcome-report_2679, secondary-report_1344, delivery_1276, outcome-report_2681, secondary-report_1345

## case_578

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1278, outcome-report_2688, secondary-report_1347, delivery_1279, outcome-report_2686, secondary-report_1348, ad-limit_124, counterfactual:ad_108:scope_632:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_579

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_579, delivery_2323, outcome-report_5257, secondary-report_2339, ad-limit_886, delivery_2322, outcome-report_5256, secondary-report_2338, ad-limit_885
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2323, outcome-report_5257, secondary-report_2339, ad-limit_886, delivery_2322, outcome-report_5256, secondary-report_2338, ad-limit_885
  - `4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2323, outcome-report_5257, secondary-report_2339, ad-limit_886, delivery_2322, outcome-report_5256, secondary-report_2338, ad-limit_885, counterfactual:ad_210:scope_1342:minus_one_outcome, counterfactual:ad_211:scope_1342:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_58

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_697, outcome-report_1450, secondary-report_795, delivery_698, outcome-report_5213, secondary-report_796, delivery_699, outcome-report_5215, secondary-report_797
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_697, outcome-report_1450, secondary-report_795, delivery_698, outcome-report_5213, secondary-report_796, delivery_699, outcome-report_5215, secondary-report_797
  - `3` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_58, delivery_697, outcome-report_1450, secondary-report_795, delivery_698, outcome-report_5213, secondary-report_796, delivery_699, outcome-report_5215, secondary-report_797
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_580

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
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1281, outcome-report_2693, secondary-report_1350, delivery_1282, outcome-report_2695, secondary-report_1351, counterfactual:ad_81:scope_634:minus_one_outcome, counterfactual:ad_82:scope_634:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1281, outcome-report_2693, secondary-report_1350, delivery_1282, outcome-report_2695, secondary-report_1351
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1281, outcome-report_2693, secondary-report_1350, delivery_1282, outcome-report_2695, secondary-report_1351
  - `obligation_4` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:grocery-feeding-a-household-1075967455322605.mp4, media:grocery-fiber-staples-1651592216504856.mp4
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1281, outcome-report_2693, secondary-report_1350, delivery_1282, outcome-report_2695, secondary-report_1351

## case_581

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2325, outcome-report_4883, secondary-report_2341, delivery_2326, outcome-report_4885, secondary-report_2342
  - `2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_582

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2329, outcome-report_4891, secondary-report_2345, delivery_2328, outcome-report_4889, secondary-report_2344
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2329, outcome-report_4891, secondary-report_2345, delivery_2328, outcome-report_4889, secondary-report_2344

## case_584

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1882, outcome-report_3957, secondary-report_1951, ad-limit_456, delivery_1883, outcome-report_3959, secondary-report_1952, ad-limit_457, delivery_1884, outcome-report_3961, secondary-report_1953, counterfactual:ad_41:scope_1033:minus_one_outcome, counterfactual:ad_42:scope_1033:minus_one_outcome, counterfactual:ad_42:scope_1034:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1882, outcome-report_3957, secondary-report_1951, ad-limit_456, delivery_1883, outcome-report_3959, secondary-report_1952, ad-limit_457, delivery_1884, outcome-report_3961, secondary-report_1953
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_585

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1886, outcome-report_3966, secondary-report_1955, ad-limit_459, delivery_1885, outcome-report_3964, secondary-report_1954, ad-limit_458, delivery_1887, outcome-report_3968, secondary-report_1956, counterfactual:ad_117:scope_1035:minus_one_outcome, counterfactual:ad_118:scope_1035:minus_one_outcome, counterfactual:ad_118:scope_1036:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1886, outcome-report_3966, secondary-report_1955, ad-limit_459, delivery_1885, outcome-report_3964, secondary-report_1954, ad-limit_458, delivery_1887, outcome-report_3968, secondary-report_1956

## case_586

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1287, outcome-report_2708, secondary-report_1356, ad-limit_728, delivery_1288, outcome-report_2707, secondary-report_1357, ad-limit_730, ad_75|scope_638, ad_76|scope_638
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1287, outcome-report_2708, secondary-report_1356, ad-limit_728, delivery_1288, outcome-report_2707, secondary-report_1357, ad-limit_730
  - `obligation_3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1287, outcome-report_2708, secondary-report_1356, ad-limit_728, delivery_1288, outcome-report_2707, secondary-report_1357, ad-limit_730
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_587

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2332, outcome-report_4897, secondary-report_2347, delivery_2333, outcome-report_4899, secondary-report_2348
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2332, outcome-report_4897, secondary-report_2347, delivery_2333, outcome-report_4899, secondary-report_2348, counterfactual:ad_58:scope_1351:minus_one_outcome, counterfactual:ad_61:scope_1351:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_588

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_588, delivery_2337, outcome-report_5273, secondary-report_2351, ad-limit_934, delivery_2336, outcome-report_5272, secondary-report_2350, ad-limit_933
  - `2` `analyze_comparison`: **unresolved**; video comparison needs segment calculations for both entities; refs: none
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2337, outcome-report_5273, secondary-report_2351, ad-limit_934, delivery_2336, outcome-report_5272, secondary-report_2350, ad-limit_933
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_589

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1888, outcome-report_3971, secondary-report_1957, ad-limit_461, delivery_1889, outcome-report_3973, secondary-report_1958, ad-limit_463, counterfactual:ad_50:scope_1037:plus_one_secondary_event, counterfactual:ad_51:scope_1038:plus_one_secondary_event, counterfactual:ad_50:scope_1037:minus_one_outcome, counterfactual:ad_51:scope_1038:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1888, outcome-report_3971, secondary-report_1957, ad-limit_461, delivery_1889, outcome-report_3973, secondary-report_1958, ad-limit_463
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1888, outcome-report_3971, secondary-report_1957, ad-limit_461, delivery_1889, outcome-report_3973, secondary-report_1958, ad-limit_463
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1888, outcome-report_3971, secondary-report_1957, ad-limit_461, delivery_1889, outcome-report_3973, secondary-report_1958, ad-limit_463
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1888, outcome-report_3971, secondary-report_1957, ad-limit_461, delivery_1889, outcome-report_3973, secondary-report_1958, ad-limit_463

## case_59

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_832, outcome-report_1668, secondary-report_901, ad-limit_737, delivery_831, outcome-report_1666, secondary-report_900, ad-limit_739
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_832, outcome-report_1668, secondary-report_901, ad-limit_737, delivery_831, outcome-report_1666, secondary-report_900, ad-limit_739
  - `3` `analyze_comparison`: **unresolved**; video comparison needs segment calculations for both entities; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_590

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1290, outcome-report_2712, secondary-report_1359, delivery_1291, outcome-report_2714, secondary-report_1360, counterfactual:ad_131:scope_640:minus_one_outcome, counterfactual:ad_132:scope_640:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1290, outcome-report_2712, secondary-report_1359, delivery_1291, outcome-report_2714, secondary-report_1360

## case_591

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1891, outcome-report_3977, secondary-report_1960, ad-limit_465, delivery_1890, outcome-report_3975, secondary-report_1959, ad-limit_464, delivery_1892, outcome-report_3979, secondary-report_1961, counterfactual:ad_123:scope_1039:minus_one_outcome, counterfactual:ad_124:scope_1039:minus_one_outcome, counterfactual:ad_124:scope_1040:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1891, outcome-report_3977, secondary-report_1960, ad-limit_465, delivery_1890, outcome-report_3975, secondary-report_1959, ad-limit_464, delivery_1892, outcome-report_3979, secondary-report_1961

## case_592

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_792, outcome-report_1583, secondary-report_861, ad-limit_52, delivery_794, outcome-report_1587, secondary-report_863, delivery_793, outcome-report_1585, secondary-report_862
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_792, outcome-report_1583, secondary-report_861, ad-limit_52, delivery_794, outcome-report_1587, secondary-report_863, delivery_793, outcome-report_1585, secondary-report_862
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_792, outcome-report_1583, secondary-report_861, ad-limit_52, delivery_794, outcome-report_1587, secondary-report_863, delivery_793, outcome-report_1585, secondary-report_862, counterfactual:ad_75:scope_315:minus_one_outcome, counterfactual:ad_76:scope_315:minus_one_outcome, counterfactual:ad_76:scope_316:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_792, outcome-report_1583, secondary-report_861, ad-limit_52, delivery_794, outcome-report_1587, secondary-report_863, delivery_793, outcome-report_1585, secondary-report_862
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_593

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1893, outcome-report_3982, secondary-report_1962, delivery_1894, outcome-report_3984, secondary-report_1963, counterfactual:ad_139:scope_1041:minus_one_outcome, counterfactual:ad_140:scope_1041:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1893, outcome-report_3982, secondary-report_1962, delivery_1894, outcome-report_3984, secondary-report_1963

## case_595

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2339, outcome-report_4912, secondary-report_2353, delivery_2340, outcome-report_4914, secondary-report_2354
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:nashik-scooping-parlour-1931441694681199.jpg, media:parbhani-parlour-1705825387657865.jpg
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2339, outcome-report_4912, secondary-report_2353, delivery_2340, outcome-report_4914, secondary-report_2354, counterfactual:ad_71:scope_1355:minus_one_outcome, counterfactual:ad_72:scope_1356:minus_one_outcome
  - `obligation_4` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2339, outcome-report_4912, secondary-report_2353, delivery_2340, outcome-report_4914, secondary-report_2354
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_596

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_578, outcome-report_1212, secondary-report_669, delivery_577, outcome-report_1210, secondary-report_668, counterfactual:ad_156:scope_162:minus_one_outcome, counterfactual:ad_41:scope_162:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_596, delivery_578, outcome-report_1212, secondary-report_669, delivery_577, outcome-report_1210, secondary-report_668
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_597

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1293, outcome-report_2720, secondary-report_1362, delivery_1294, outcome-report_2719, secondary-report_1363, ad-limit_125
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1293, outcome-report_2720, secondary-report_1362, delivery_1294, outcome-report_2719, secondary-report_1363, ad-limit_125
  - `obligation_3` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_1293, outcome-report_2720, secondary-report_1362, delivery_1294, outcome-report_2719, secondary-report_1363, ad-limit_125

## case_598

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_774, outcome-report_1547, secondary-report_843, ad-limit_34, delivery_776, outcome-report_1551, secondary-report_845, delivery_775, outcome-report_1549, secondary-report_844, counterfactual:ad_33:scope_303:minus_one_outcome, counterfactual:ad_34:scope_303:minus_one_outcome, counterfactual:ad_34:scope_304:minus_one_outcome
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_774, outcome-report_1547, secondary-report_843, ad-limit_34, delivery_776, outcome-report_1551, secondary-report_845, delivery_775, outcome-report_1549, secondary-report_844
  - `3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_774, outcome-report_1547, secondary-report_843, ad-limit_34, delivery_776, outcome-report_1551, secondary-report_845, delivery_775, outcome-report_1549, secondary-report_844
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_599

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PARTIAL`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `2`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2342, outcome-report_4918, secondary-report_2356, delivery_2343, outcome-report_4920, secondary-report_2357
  - `obligation_2` `inspect_creative`: **unresolved**; no inspected media observation and grounded recommendation; refs: none
  - `obligation_3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2342, outcome-report_4918, secondary-report_2356, delivery_2343, outcome-report_4920, secondary-report_2357
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_60

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_835, outcome-report_1675, secondary-report_904, delivery_834, outcome-report_1673, secondary-report_903, counterfactual:ad_71:scope_343:minus_one_outcome, counterfactual:ad_72:scope_342:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_835, outcome-report_1675, secondary-report_904, delivery_834, outcome-report_1673, secondary-report_903

## case_600

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2458, outcome-report_5152, secondary-report_2469, delivery_2456, outcome-report_5148, secondary-report_2467, ad-limit_610, delivery_2457, outcome-report_5150, secondary-report_2468, ad-limit_611, counterfactual:ad_164:scope_1445:minus_one_outcome, counterfactual:ad_63:scope_1445:minus_one_outcome, counterfactual:ad_64:scope_1446:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_601

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2346, outcome-report_4926, secondary-report_2360, delivery_2345, outcome-report_4924, secondary-report_2359
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2346, outcome-report_4926, secondary-report_2360, delivery_2345, outcome-report_4924, secondary-report_2359
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:scheduled-pickup-1094349916323568.mp4

## case_602

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1905, outcome-report_4006, secondary-report_1974, delivery_1906, outcome-report_4008, secondary-report_1975, counterfactual:ad_131:scope_1047:minus_one_outcome, counterfactual:ad_132:scope_1047:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1905, outcome-report_4006, secondary-report_1974, delivery_1906, outcome-report_4008, secondary-report_1975

## case_603

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1911, outcome-report_4018, secondary-report_1980, delivery_1912, outcome-report_4020, secondary-report_1981, counterfactual:ad_67:scope_1050:minus_one_outcome, counterfactual:ad_68:scope_1050:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1911, outcome-report_4018, secondary-report_1980, delivery_1912, outcome-report_4020, secondary-report_1981

## case_604

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1296, outcome-report_2725, secondary-report_1365, delivery_1295, outcome-report_2726, secondary-report_1364, counterfactual:ad_71:scope_644:minus_one_outcome, counterfactual:ad_72:scope_643:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1296, outcome-report_2725, secondary-report_1365, delivery_1295, outcome-report_2726, secondary-report_1364

## case_605

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1917, outcome-report_4030, secondary-report_1986, ad-limit_466, delivery_1918, outcome-report_4032, secondary-report_1987, ad-limit_467, delivery_1919, outcome-report_4034, secondary-report_1988
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1917, outcome-report_4030, secondary-report_1986, ad-limit_466, delivery_1918, outcome-report_4032, secondary-report_1987, ad-limit_467, delivery_1919, outcome-report_4034, secondary-report_1988, counterfactual:ad_67:scope_1053:minus_one_outcome, counterfactual:ad_68:scope_1053:minus_one_outcome, counterfactual:ad_68:scope_1054:minus_one_outcome
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1917, outcome-report_4030, secondary-report_1986, ad-limit_466, delivery_1918, outcome-report_4032, secondary-report_1987, ad-limit_467, delivery_1919, outcome-report_4034, secondary-report_1988

## case_606

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2349, outcome-report_4933, secondary-report_2362, delivery_2350, outcome-report_4935, secondary-report_2363
  - `2` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2349, outcome-report_4933, secondary-report_2362, delivery_2350, outcome-report_4935, secondary-report_2363, counterfactual:ad_50:scope_1364:minus_one_outcome, counterfactual:ad_51:scope_1364:minus_one_outcome
  - `3` `run_counterfactual`: **verified**; independent counterfactual calculation is recorded; refs: counterfactual:ad_50:scope_1364:minus_one_outcome, counterfactual:ad_51:scope_1364:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_607

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2353, outcome-report_4941, secondary-report_2365, delivery_2354, outcome-report_4943, secondary-report_2366
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2353, outcome-report_4941, secondary-report_2365, delivery_2354, outcome-report_4943, secondary-report_2366, counterfactual:ad_37:scope_1367:minus_one_outcome, counterfactual:ad_38:scope_1367:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_608

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1920, outcome-report_4037, secondary-report_1989, delivery_1922, outcome-report_4041, secondary-report_1991, delivery_1921, outcome-report_4039, secondary-report_1990, delivery_1923, outcome-report_4043, secondary-report_1992, counterfactual:ad_28:scope_1055:minus_one_outcome, counterfactual:ad_28:scope_1056:minus_one_outcome, counterfactual:ad_29:scope_1055:minus_one_outcome, counterfactual:ad_29:scope_1056:minus_one_outcome
  - `obligation_2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1920, outcome-report_4037, secondary-report_1989, delivery_1922, outcome-report_4041, secondary-report_1991, delivery_1921, outcome-report_4039, secondary-report_1990, delivery_1923, outcome-report_4043, secondary-report_1992
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_609

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1298, outcome-report_2732, secondary-report_1367, delivery_1299, outcome-report_2731, secondary-report_1368, ad-limit_126
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1298, outcome-report_2732, secondary-report_1367, delivery_1299, outcome-report_2731, secondary-report_1368, ad-limit_126, counterfactual:ad_140:scope_646:minus_one_outcome
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1298, outcome-report_2732, secondary-report_1367, delivery_1299, outcome-report_2731, secondary-report_1368, ad-limit_126, counterfactual:ad_140:scope_646:minus_one_outcome
  - `4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1298, outcome-report_2732, secondary-report_1367, delivery_1299, outcome-report_2731, secondary-report_1368, ad-limit_126
  - `5` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1298, outcome-report_2732, secondary-report_1367, delivery_1299, outcome-report_2731, secondary-report_1368, ad-limit_126

## case_61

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1968, outcome-report_4136, secondary-report_2035, delivery_1969, outcome-report_4138, secondary-report_2036
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:battle-royale-app-1697032385453118.jpg, media:football-season-app-1321092556798997.jpg
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1968, outcome-report_4136, secondary-report_2035, delivery_1969, outcome-report_4138, secondary-report_2036, counterfactual:ad_63:scope_1087:minus_one_outcome, counterfactual:ad_64:scope_1087:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_610

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2357, outcome-report_4950, secondary-report_2368, delivery_2358, outcome-report_4952, secondary-report_2369
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2357, outcome-report_4950, secondary-report_2368, delivery_2358, outcome-report_4952, secondary-report_2369, counterfactual:ad_123:scope_1369:minus_one_outcome, counterfactual:ad_124:scope_1369:minus_one_outcome
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2357, outcome-report_4950, secondary-report_2368, delivery_2358, outcome-report_4952, secondary-report_2369

## case_611

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1926, outcome-report_4049, secondary-report_1995, delivery_1928, outcome-report_4053, secondary-report_1997, delivery_1927, outcome-report_4051, secondary-report_1996, delivery_1929, outcome-report_4055, secondary-report_1998, counterfactual:ad_135:scope_1058:minus_one_outcome, counterfactual:ad_135:scope_1059:minus_one_outcome, counterfactual:ad_136:scope_1058:minus_one_outcome, counterfactual:ad_136:scope_1059:minus_one_outcome
  - `2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_1926, outcome-report_4049, secondary-report_1995, delivery_1928, outcome-report_4053, secondary-report_1997, delivery_1927, outcome-report_4051, secondary-report_1996, delivery_1929, outcome-report_4055, secondary-report_1998

## case_612

- Overall: **FAIL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PARTIAL`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `PARTIAL`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `FAIL`
- Unresolved material obligations: `2`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: 2: financial terms lack signed-term verification
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2360, outcome-report_5228, secondary-report_2371, ad-limit_801, delivery_2361, outcome-report_5229, secondary-report_2372, ad-limit_802
  - `2` `resolve_financial_terms`: **unresolved**; financial terms lack signed-term verification; refs: delivery_2360, outcome-report_5228, secondary-report_2371, ad-limit_801, delivery_2361, outcome-report_5229, secondary-report_2372, ad-limit_802
  - `3` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_2360, outcome-report_5228, secondary-report_2371, ad-limit_801, delivery_2361, outcome-report_5229, secondary-report_2372, ad-limit_802
  - `4` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2360, outcome-report_5228, secondary-report_2371, ad-limit_801, delivery_2361, outcome-report_5229, secondary-report_2372, ad-limit_802
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_613

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_672, outcome-report_1400, secondary-report_767, delivery_673, outcome-report_1402, secondary-report_768
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:tools-that-fit-15s-2671352843267916.mp4

## case_614

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_2363, outcome-report_4962, secondary-report_2374, ad-limit_680, delivery_2364, outcome-report_4964, secondary-report_2375, ad-limit_683

## case_617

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1940, outcome-report_4078, secondary-report_2009, ad-limit_470, delivery_1941, outcome-report_4080, secondary-report_2010, ad-limit_472, counterfactual:ad_92:scope_1066:plus_one_secondary_event, counterfactual:ad_93:scope_1067:plus_one_secondary_event, counterfactual:ad_92:scope_1066:minus_one_outcome, counterfactual:ad_93:scope_1067:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1940, outcome-report_4078, secondary-report_2009, ad-limit_470, delivery_1941, outcome-report_4080, secondary-report_2010, ad-limit_472
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1940, outcome-report_4078, secondary-report_2009, ad-limit_470, delivery_1941, outcome-report_4080, secondary-report_2010, ad-limit_472
  - `4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1940, outcome-report_4078, secondary-report_2009, ad-limit_470, delivery_1941, outcome-report_4080, secondary-report_2010, ad-limit_472
  - `5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1940, outcome-report_4078, secondary-report_2009, ad-limit_470, delivery_1941, outcome-report_4080, secondary-report_2010, ad-limit_472, counterfactual:ad_92:scope_1066:plus_one_secondary_event, counterfactual:ad_93:scope_1067:plus_one_secondary_event, counterfactual:ad_92:scope_1066:minus_one_outcome, counterfactual:ad_93:scope_1067:minus_one_outcome

## case_618

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2459, outcome-report_5154, secondary-report_2470, ad-limit_614, delivery_2460, outcome-report_5156, secondary-report_2471, ad-limit_615, delivery_2461, outcome-report_5158, secondary-report_2472, counterfactual:ad_41:scope_1447:minus_one_outcome, counterfactual:ad_42:scope_1448:minus_one_outcome, counterfactual:ad_45:scope_1447:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_619

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1300, outcome-report_2737, secondary-report_1369, delivery_1301, outcome-report_2736, secondary-report_1370, ad-limit_127, counterfactual:ad_82:scope_647:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1300, outcome-report_2737, secondary-report_1369, delivery_1301, outcome-report_2736, secondary-report_1370, ad-limit_127
  - `3` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1300, outcome-report_2737, secondary-report_1369, delivery_1301, outcome-report_2736, secondary-report_1370, ad-limit_127
  - `4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1300, outcome-report_2737, secondary-report_1369, delivery_1301, outcome-report_2736, secondary-report_1370, ad-limit_127
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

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
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140, counterfactual:ad_135:scope_674:plus_one_secondary_event, counterfactual:ad_136:scope_675:plus_one_secondary_event, counterfactual:ad_135:scope_674:minus_one_outcome, counterfactual:ad_136:scope_675:minus_one_outcome
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1345, outcome-report_2833, secondary-report_1414, ad-limit_138, delivery_1346, outcome-report_2835, secondary-report_1415, ad-limit_140

## case_620

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1942, outcome-report_4082, secondary-report_2011, ad-limit_473, delivery_1943, outcome-report_4084, secondary-report_2012, ad-limit_474, delivery_1944, outcome-report_4086, secondary-report_2013
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1942, outcome-report_4082, secondary-report_2011, ad-limit_473, delivery_1943, outcome-report_4084, secondary-report_2012, ad-limit_474, delivery_1944, outcome-report_4086, secondary-report_2013, counterfactual:ad_63:scope_1068:minus_one_outcome, counterfactual:ad_64:scope_1068:minus_one_outcome, counterfactual:ad_64:scope_1069:minus_one_outcome
  - `3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1942, outcome-report_4082, secondary-report_2011, ad-limit_473, delivery_1943, outcome-report_4084, secondary-report_2012, ad-limit_474, delivery_1944, outcome-report_4086, secondary-report_2013

## case_621

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1302, outcome-report_2743, secondary-report_1371, delivery_1303, outcome-report_2741, secondary-report_1372, ad-limit_128, counterfactual:ad_85:scope_648:minus_one_outcome, counterfactual:ad_86:scope_648:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1302, outcome-report_2743, secondary-report_1371, delivery_1303, outcome-report_2741, secondary-report_1372, ad-limit_128

## case_622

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1945, outcome-report_4089, secondary-report_2014, ad-limit_476, delivery_1946, outcome-report_4091, secondary-report_2015, ad-limit_478, counterfactual:ad_97:scope_1070:plus_one_secondary_event, counterfactual:ad_98:scope_1071:plus_one_secondary_event, counterfactual:ad_97:scope_1070:minus_one_outcome, counterfactual:ad_98:scope_1071:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1945, outcome-report_4089, secondary-report_2014, ad-limit_476, delivery_1946, outcome-report_4091, secondary-report_2015, ad-limit_478
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1945, outcome-report_4089, secondary-report_2014, ad-limit_476, delivery_1946, outcome-report_4091, secondary-report_2015, ad-limit_478
  - `obligation_4` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1945, outcome-report_4089, secondary-report_2014, ad-limit_476, delivery_1946, outcome-report_4091, secondary-report_2015, ad-limit_478
  - `obligation_5` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_1945, outcome-report_4089, secondary-report_2014, ad-limit_476, delivery_1946, outcome-report_4091, secondary-report_2015, ad-limit_478

## case_624

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1949, outcome-report_4097, secondary-report_2018, delivery_1950, outcome-report_4099, secondary-report_2019, counterfactual:ad_117:scope_1074:minus_one_outcome, counterfactual:ad_118:scope_1074:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1949, outcome-report_4097, secondary-report_2018, delivery_1950, outcome-report_4099, secondary-report_2019

## case_625

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:discover-kangoo-28046608111677272.jpg, media:kangoo-electric-test-drive-958576530566999.jpg
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2366, outcome-report_4968, secondary-report_2377, ad-limit_695, delivery_2367, outcome-report_4970, secondary-report_2378, ad-limit_692
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_626

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1304, outcome-report_2748, secondary-report_1373, ad-limit_758, delivery_1305, outcome-report_2747, secondary-report_1374, ad-limit_760
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1304, outcome-report_2748, secondary-report_1373, ad-limit_758, delivery_1305, outcome-report_2747, secondary-report_1374, ad-limit_760
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_627

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:automate-release-notes-1123269653856922.mp4
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_627, delivery_2369, outcome-report_5240, secondary-report_2380, ad-limit_837, delivery_2370, outcome-report_5241, secondary-report_2381, ad-limit_838
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2369, outcome-report_5240, secondary-report_2380, ad-limit_837, delivery_2370, outcome-report_5241, secondary-report_2381, ad-limit_838
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2369, outcome-report_5240, secondary-report_2380, ad-limit_837, delivery_2370, outcome-report_5241, secondary-report_2381, ad-limit_838, video-segment_573, video-segment_574, video-segment_575, video-segment_576, video-segment_577, video-segment_578, counterfactual:ad_202:scope_1377:minus_one_outcome, counterfactual:ad_203:scope_1377:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_628

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2462, outcome-report_5160, secondary-report_2473, ad-limit_618, delivery_2463, outcome-report_5162, secondary-report_2474, ad-limit_619, delivery_2464, outcome-report_5164, secondary-report_2475, counterfactual:ad_81:scope_1449:minus_one_outcome, counterfactual:ad_82:scope_1450:minus_one_outcome, counterfactual:ad_84:scope_1449:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_629

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `NOT_APPLICABLE`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1955, outcome-report_4109, secondary-report_2024, ad-limit_484, delivery_1956, outcome-report_4111, secondary-report_2025, ad-limit_486, counterfactual:ad_75:scope_1077:plus_one_secondary_event, counterfactual:ad_76:scope_1078:plus_one_secondary_event, counterfactual:ad_75:scope_1077:minus_one_outcome, counterfactual:ad_76:scope_1078:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1955, outcome-report_4109, secondary-report_2024, ad-limit_484, delivery_1956, outcome-report_4111, secondary-report_2025, ad-limit_486

## case_63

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_837, outcome-report_1682, secondary-report_906, ad-limit_707, delivery_838, outcome-report_1681, secondary-report_907, ad-limit_709
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_837, outcome-report_1682, secondary-report_906, ad-limit_707, delivery_838, outcome-report_1681, secondary-report_907, ad-limit_709, ad_28|scope_345, ad_29|scope_345
  - `3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:bring-your-phone-still-1448495016928983.jpg, media:bring-your-phone-video-1001434886017838.mp4
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_631

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2465, outcome-report_5166, secondary-report_2476, ad-limit_622, delivery_2466, outcome-report_5168, secondary-report_2477, ad-limit_623, delivery_2467, outcome-report_5170, secondary-report_2478, counterfactual:ad_97:scope_1451:minus_one_outcome, counterfactual:ad_98:scope_1452:minus_one_outcome, counterfactual:ad_99:scope_1451:minus_one_outcome
  - `2` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_632

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_632, delivery_626, outcome-report_1308, secondary-report_719, delivery_625, outcome-report_1306, secondary-report_718
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:discover-kangoo-28046608111677272.jpg

## case_634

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
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1310, outcome-report_2761, secondary-report_1379, delivery_1311, outcome-report_2759, secondary-report_1380, ad-limit_129, counterfactual:ad_37:scope_653:minus_one_outcome, counterfactual:ad_38:scope_653:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1310, outcome-report_2761, secondary-report_1379, delivery_1311, outcome-report_2759, secondary-report_1380, ad-limit_129
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_635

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1312, outcome-report_2766, secondary-report_1381, delivery_1313, outcome-report_2764, secondary-report_1382, ad-limit_130, counterfactual:ad_139:scope_654:minus_one_outcome, counterfactual:ad_140:scope_654:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1312, outcome-report_2766, secondary-report_1381, delivery_1313, outcome-report_2764, secondary-report_1382, ad-limit_130
  - `obligation_3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1312, outcome-report_2766, secondary-report_1381, delivery_1313, outcome-report_2764, secondary-report_1382, ad-limit_130
  - `obligation_4` `project_outcomes`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1312, outcome-report_2766, secondary-report_1381, delivery_1313, outcome-report_2764, secondary-report_1382, ad-limit_130, counterfactual:ad_139:scope_654:minus_one_outcome, counterfactual:ad_140:scope_654:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_638

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_638, delivery_2469, outcome-report_5174, secondary-report_2480, delivery_2470, outcome-report_5176, secondary-report_2481, delivery_2468, outcome-report_5172, secondary-report_2479
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_639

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2473, outcome-report_5182, secondary-report_2484, delivery_2475, outcome-report_5186, secondary-report_2486, delivery_2472, outcome-report_5180, secondary-report_2483
  - `2` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `3` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_639, delivery_2473, outcome-report_5182, secondary-report_2484, delivery_2475, outcome-report_5186, secondary-report_2486, delivery_2472, outcome-report_5180, secondary-report_2483
  - `gap` `unresolved_gap`: **verified**; The question asks for a timestamp, frame, image, video, or opening edit, which is not covered by any obligation.; refs: none

## case_64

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
- Creative grounding: `PASS`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1971, outcome-report_4142, secondary-report_2038, delivery_1972, outcome-report_4144, secondary-report_2039
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:designed-to-work-1117316390974202.jpg, media:views-without-conversions-1132163459198338.jpg
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1971, outcome-report_4142, secondary-report_2038, delivery_1972, outcome-report_4144, secondary-report_2039, counterfactual:ad_131:scope_1089:minus_one_outcome, counterfactual:ad_132:scope_1089:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_640

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2477, outcome-report_5190, secondary-report_2488, delivery_2476, outcome-report_5188, secondary-report_2487
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2477, outcome-report_5190, secondary-report_2488, delivery_2476, outcome-report_5188, secondary-report_2487, counterfactual:ad_189:scope_1458:minus_one_outcome, counterfactual:ad_85:scope_1458:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_641

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2480, outcome-report_5196, secondary-report_2491, delivery_2479, outcome-report_5194, secondary-report_2490
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2480, outcome-report_5196, secondary-report_2491, delivery_2479, outcome-report_5194, secondary-report_2490

## case_642

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2482, outcome-report_5200, secondary-report_2493, delivery_2483, outcome-report_5202, secondary-report_2494
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2482, outcome-report_5200, secondary-report_2493, delivery_2483, outcome-report_5202, secondary-report_2494, counterfactual:ad_107:scope_1462:plus_one_secondary_event, counterfactual:ad_107:scope_1462:minus_one_outcome, counterfactual:ad_191:scope_1462:minus_one_outcome
  - `3` `analyze_comparison`: **verified**; counterfactual is calculation-backed and labelled hypothetical; refs: counterfactual:ad_107:scope_1462:plus_one_secondary_event, counterfactual:ad_107:scope_1462:minus_one_outcome, counterfactual:ad_191:scope_1462:minus_one_outcome, delivery_2482, outcome-report_5200, secondary-report_2493, delivery_2483, outcome-report_5202, secondary-report_2494
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_643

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
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_2485, outcome-report_5206, secondary-report_2496, delivery_2486, outcome-report_5208, secondary-report_2497
  - `2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_2485, outcome-report_5206, secondary-report_2496, delivery_2486, outcome-report_5208, secondary-report_2497
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2485, outcome-report_5206, secondary-report_2496, delivery_2486, outcome-report_5208, secondary-report_2497, counterfactual:ad_107:scope_1464:plus_one_secondary_event, counterfactual:ad_107:scope_1464:minus_one_outcome, counterfactual:ad_191:scope_1464:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; counterfactual is calculation-backed and labelled hypothetical; refs: counterfactual:ad_107:scope_1464:plus_one_secondary_event, counterfactual:ad_107:scope_1464:minus_one_outcome, counterfactual:ad_191:scope_1464:minus_one_outcome, delivery_2485, outcome-report_5206, secondary-report_2496, delivery_2486, outcome-report_5208, secondary-report_2497
  - `5` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_2485, outcome-report_5206, secondary-report_2496, delivery_2486, outcome-report_5208, secondary-report_2497
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_65

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_840, outcome-report_1686, secondary-report_909, delivery_841, outcome-report_1688, secondary-report_910
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_840, outcome-report_1686, secondary-report_909, delivery_841, outcome-report_1688, secondary-report_910

## case_67

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_843, outcome-report_1696, secondary-report_912, delivery_844, outcome-report_1695, secondary-report_913
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_843, outcome-report_1696, secondary-report_912, delivery_844, outcome-report_1695, secondary-report_913, counterfactual:ad_123:scope_349:minus_one_outcome, counterfactual:ad_124:scope_349:minus_one_outcome

## case_68

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1974, outcome-report_4148, secondary-report_2041, delivery_1975, outcome-report_4150, secondary-report_2042
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:air-monarch-on-and-off-field-1362780035846833.jpg, media:air-monarch-work-3422506447952881.jpg
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_70

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_846, outcome-report_1703, secondary-report_915, delivery_847, outcome-report_1701, secondary-report_916, ad-limit_73, counterfactual:ad_92:scope_351:minus_one_outcome, counterfactual:ad_93:scope_351:minus_one_outcome
  - `2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_846, outcome-report_1703, secondary-report_915, delivery_847, outcome-report_1701, secondary-report_916, ad-limit_73
  - `3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_846, outcome-report_1703, secondary-report_915, delivery_847, outcome-report_1701, secondary-report_916, ad-limit_73
  - `4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_846, outcome-report_1703, secondary-report_915, delivery_847, outcome-report_1701, secondary-report_916, ad-limit_73
  - `6` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_846, outcome-report_1703, secondary-report_915, delivery_847, outcome-report_1701, secondary-report_916, ad-limit_73
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_71

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_71, delivery_1978, outcome-report_5234, secondary-report_2044, ad-limit_819, delivery_1979, outcome-report_5235, secondary-report_2045, ad-limit_820
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1978, outcome-report_5234, secondary-report_2044, ad-limit_819, delivery_1979, outcome-report_5235, secondary-report_2045, ad-limit_820
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_72

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1981, outcome-report_4163, secondary-report_2047, delivery_1982, outcome-report_4165, secondary-report_2048
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1981, outcome-report_4163, secondary-report_2047, delivery_1982, outcome-report_4165, secondary-report_2048
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_73

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1985, outcome-report_4172, secondary-report_2050, delivery_1986, outcome-report_4174, secondary-report_2051
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_1985, outcome-report_4172, secondary-report_2050, delivery_1986, outcome-report_4174, secondary-report_2051

## case_74

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_848, outcome-report_1708, secondary-report_917, delivery_849, outcome-report_1706, secondary-report_918, ad-limit_74
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_848, outcome-report_1708, secondary-report_917, delivery_849, outcome-report_1706, secondary-report_918, ad-limit_74, counterfactual:ad_127:scope_352:minus_one_outcome, counterfactual:ad_128:scope_352:minus_one_outcome
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_848, outcome-report_1708, secondary-report_917, delivery_849, outcome-report_1706, secondary-report_918, ad-limit_74, counterfactual:ad_127:scope_352:minus_one_outcome, counterfactual:ad_128:scope_352:minus_one_outcome
  - `4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_848, outcome-report_1708, secondary-report_917, delivery_849, outcome-report_1706, secondary-report_918, ad-limit_74
  - `5` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_848, outcome-report_1708, secondary-report_917, delivery_849, outcome-report_1706, secondary-report_918, ad-limit_74, counterfactual:ad_127:scope_352:minus_one_outcome, counterfactual:ad_128:scope_352:minus_one_outcome
  - `gap` `unresolved_gap`: **unresolved**; Timestamp for the booking deadline; refs: none

## case_75

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_1989, outcome-report_4180, secondary-report_2053, ad-limit_638, delivery_1990, outcome-report_4182, secondary-report_2054, ad-limit_641

## case_76

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_850, outcome-report_1710, secondary-report_2511, delivery_851, outcome-report_1712, secondary-report_2512, counterfactual:ad_21:scope_353:minus_one_outcome, counterfactual:ad_23:scope_353:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_850, outcome-report_1710, secondary-report_2511, delivery_851, outcome-report_1712, secondary-report_2512
  - `3` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_850, outcome-report_1710, secondary-report_2511, delivery_851, outcome-report_1712, secondary-report_2512

## case_77

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_585, outcome-report_1226, secondary-report_676, delivery_584, outcome-report_1224, secondary-report_675
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_585, outcome-report_1226, secondary-report_676, delivery_584, outcome-report_1224, secondary-report_675

## case_78

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_78, delivery_1993, outcome-report_5271, secondary-report_2057, ad-limit_928, delivery_1992, outcome-report_5270, secondary-report_2056, ad-limit_927
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:air-monarch-work-3422506447952881.jpg, media:air-monarch-on-and-off-field-1362780035846833.jpg
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1993, outcome-report_5271, secondary-report_2057, ad-limit_928, delivery_1992, outcome-report_5270, secondary-report_2056, ad-limit_927
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_80

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_80, delivery_666, outcome-report_1388, secondary-report_761, delivery_667, outcome-report_1390, secondary-report_762
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:share-a-payment-link-1683921193299585.mp4

## case_81

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_853, outcome-report_1720, secondary-report_922, delivery_854, outcome-report_1718, secondary-report_923, ad-limit_75, counterfactual:ad_123:scope_355:minus_one_outcome, counterfactual:ad_124:scope_355:minus_one_outcome
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_853, outcome-report_1720, secondary-report_922, delivery_854, outcome-report_1718, secondary-report_923, ad-limit_75, counterfactual:ad_123:scope_355:minus_one_outcome, counterfactual:ad_124:scope_355:minus_one_outcome
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_853, outcome-report_1720, secondary-report_922, delivery_854, outcome-report_1718, secondary-report_923, ad-limit_75
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_82

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2376, outcome-report_4988, secondary-report_2387, ad-limit_490, delivery_2377, outcome-report_4990, secondary-report_2388, ad-limit_491, counterfactual:ad_135:scope_1381:minus_one_outcome, counterfactual:ad_136:scope_1382:minus_one_outcome
  - `2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_2376, outcome-report_4988, secondary-report_2387, ad-limit_490, delivery_2377, outcome-report_4990, secondary-report_2388, ad-limit_491
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_83

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **unresolved**; completed experiment lacks recorded comparison ID; refs: none
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_855, outcome-report_1724, secondary-report_924, delivery_856, outcome-report_1723, secondary-report_925, ad-limit_76
  - `obligation_3` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:discover-kangoo-28046608111677272.jpg, media:kangoo-electric-test-drive-958576530566999.jpg

## case_85

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_85, delivery_655, outcome-report_1366, secondary-report_749, delivery_654, outcome-report_1364, secondary-report_748
  - `obligation_2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:app-early-access-1829335934289583.jpg

## case_86

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:creme-bars-15s-1419606686685883.mp4, media:creme-bars-6s-1071196952278470.mp4
  - `2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_86, delivery_1995, outcome-report_5250, secondary-report_2059, ad-limit_867, delivery_1996, outcome-report_5251, secondary-report_2060, ad-limit_868
  - `3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1995, outcome-report_5250, secondary-report_2059, ad-limit_867, delivery_1996, outcome-report_5251, secondary-report_2060, ad-limit_868
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_87

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `PASS`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_862, outcome-report_1737, secondary-report_931, ad-limit_77, delivery_861, outcome-report_1738, secondary-report_930, counterfactual:ad_12:scope_360:minus_one_outcome
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_862, outcome-report_1737, secondary-report_931, ad-limit_77, delivery_861, outcome-report_1738, secondary-report_930
  - `3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_862, outcome-report_1737, secondary-report_931, ad-limit_77, delivery_861, outcome-report_1738, secondary-report_930
  - `4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `5` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_862, outcome-report_1737, secondary-report_931, ad-limit_77, delivery_861, outcome-report_1738, secondary-report_930
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_88

- Overall: **PARTIAL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `NOT_APPLICABLE`
- Decision quality: `PARTIAL`
- Unresolved material obligations: `1`
- Execution steps: `retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_753, outcome-report_1505, secondary-report_822, ad-limit_13, delivery_755, outcome-report_1509, secondary-report_824, delivery_754, outcome-report_1507, secondary-report_823
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_753, outcome-report_1505, secondary-report_822, ad-limit_13, delivery_755, outcome-report_1509, secondary-report_824, delivery_754, outcome-report_1507, secondary-report_823, counterfactual:ad_01:scope_289:minus_one_outcome, counterfactual:ad_05:scope_289:minus_one_outcome, counterfactual:ad_05:scope_290:minus_one_outcome
  - `3` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_753, outcome-report_1505, secondary-report_822, ad-limit_13, delivery_755, outcome-report_1509, secondary-report_824, delivery_754, outcome-report_1507, secondary-report_823
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_89

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `NOT_APPLICABLE`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `NOT_APPLICABLE`
- Creative grounding: `PASS`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_89, delivery_565, outcome-report_1186, secondary-report_655, delivery_564, outcome-report_1184, secondary-report_654
  - `2` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:stack-leatherette-fit-and-finish-2566306807184176-01.jpg, media:stack-leatherette-fit-and-finish-2566306807184176-02.jpg
  - `3` `retrieve_evidence`: **verified**; evidence references are serialized; refs: delivery_565, outcome-report_1186, secondary-report_655, delivery_564, outcome-report_1184, secondary-report_654

## case_90

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1358, outcome-report_2861, secondary-report_1427, delivery_1359, outcome-report_2863, secondary-report_1428
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1358, outcome-report_2861, secondary-report_1427, delivery_1359, outcome-report_2863, secondary-report_1428

## case_91

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_789, outcome-report_1577, secondary-report_858, ad-limit_49, delivery_791, outcome-report_1581, secondary-report_860, delivery_790, outcome-report_1579, secondary-report_859
  - `2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_789, outcome-report_1577, secondary-report_858, ad-limit_49, delivery_791, outcome-report_1581, secondary-report_860, delivery_790, outcome-report_1579, secondary-report_859
  - `3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_789, outcome-report_1577, secondary-report_858, ad-limit_49, delivery_791, outcome-report_1581, secondary-report_860, delivery_790, outcome-report_1579, secondary-report_859, counterfactual:ad_58:scope_313:minus_one_outcome, counterfactual:ad_61:scope_313:minus_one_outcome, counterfactual:ad_61:scope_314:minus_one_outcome
  - `4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_789, outcome-report_1577, secondary-report_858, ad-limit_49, delivery_791, outcome-report_1581, secondary-report_860, delivery_790, outcome-report_1579, secondary-report_859

## case_93

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_93, delivery_1998, outcome-report_5262, secondary-report_2062, ad-limit_903, delivery_1999, outcome-report_5263, secondary-report_2063, ad-limit_904
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_1998, outcome-report_5262, secondary-report_2062, ad-limit_903, delivery_1999, outcome-report_5263, secondary-report_2063, ad-limit_904
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1998, outcome-report_5262, secondary-report_2062, ad-limit_903, delivery_1999, outcome-report_5263, secondary-report_2063, ad-limit_904, counterfactual:ad_214:scope_1108:minus_one_outcome, counterfactual:ad_215:scope_1108:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_94

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_1373, outcome-report_2891, secondary-report_1442, delivery_1371, outcome-report_2887, secondary-report_1440, counterfactual:ad_71:scope_692:minus_one_outcome, counterfactual:ad_72:scope_690:minus_one_outcome
  - `2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_1373, outcome-report_2891, secondary-report_1442, delivery_1371, outcome-report_2887, secondary-report_1440

## case_99

- Overall: **PASS**
- Structural: `PASS`
- Source evidence: `PASS`
- Temporal validity: `PASS`
- Semantic completeness: `PASS`
- Numerical correctness: `PASS`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `NOT_APPLICABLE`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PASS`
- Decision quality: `PASS`
- Unresolved material obligations: `0`
- Execution steps: `retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_2001, outcome-report_4204, secondary-report_2065, delivery_2002, outcome-report_4206, secondary-report_2066
  - `2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_2001, outcome-report_4204, secondary-report_2065, delivery_2002, outcome-report_4206, secondary-report_2066, counterfactual:ad_67:scope_1111:minus_one_outcome, counterfactual:ad_68:scope_1111:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
