# Full agent-backed scored evaluation

Run ID: `agent-release-20261213-v5-sample`

Each verdict below is produced from the archive-backed structural verifier, the independent obligation audit, the final plan, and the retained execution trace. Structural validity is not treated as overall correctness.

## case_01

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_02, outcome-report_04, secondary-report_02, ad-limit_01, delivery_04, outcome-report_08, secondary-report_04, delivery_01, outcome-report_02, secondary-report_01, delivery_03, outcome-report_06, secondary-report_03, campaign_brief:campaign_03, video-segment_01, video-segment_02, video-segment_471, video-segment_472, counterfactual:ad_12:scope_110:minus_one_outcome, counterfactual:ad_12:scope_29:minus_one_outcome, counterfactual:ad_13:scope_110:minus_one_outcome, counterfactual:ad_13:scope_29:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; comparison satisfies its type-specific contract; refs: comparison:ab-test_01, delivery_02, outcome-report_04, secondary-report_02, ad-limit_01, delivery_04, outcome-report_08, secondary-report_04, delivery_01, outcome-report_02, secondary-report_01, delivery_03, outcome-report_06, secondary-report_03, campaign_brief:campaign_03
  - `obligation_3` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_02, outcome-report_04, secondary-report_02, ad-limit_01, delivery_04, outcome-report_08, secondary-report_04, delivery_01, outcome-report_02, secondary-report_01, delivery_03, outcome-report_06, secondary-report_03, campaign_brief:campaign_03
  - `obligation_4` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_02, outcome-report_04, secondary-report_02, ad-limit_01, delivery_04, outcome-report_08, secondary-report_04, delivery_01, outcome-report_02, secondary-report_01, delivery_03, outcome-report_06, secondary-report_03, campaign_brief:campaign_03

## case_02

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_01` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_18, outcome-report_36, secondary-report_21, delivery_09, outcome-report_18, secondary-report_11, delivery_17, outcome-report_34, secondary-report_19, delivery_05, outcome-report_10, secondary-report_06, delivery_19, outcome-report_38, secondary-report_22, delivery_08, outcome-report_16, secondary-report_10, delivery_16, outcome-report_32, secondary-report_18, delivery_07, outcome-report_14, secondary-report_08, delivery_15, outcome-report_30, secondary-report_17, delivery_06, outcome-report_12, secondary-report_07, campaign_brief:campaign_01
  - `obligation_02` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_18, outcome-report_36, secondary-report_21, delivery_09, outcome-report_18, secondary-report_11, delivery_17, outcome-report_34, secondary-report_19, delivery_05, outcome-report_10, secondary-report_06, delivery_19, outcome-report_38, secondary-report_22, delivery_08, outcome-report_16, secondary-report_10, delivery_16, outcome-report_32, secondary-report_18, delivery_07, outcome-report_14, secondary-report_08, delivery_15, outcome-report_30, secondary-report_17, delivery_06, outcome-report_12, secondary-report_07, campaign_brief:campaign_01, counterfactual:ad_01:scope_40:minus_one_outcome, counterfactual:ad_01:scope_54:minus_one_outcome, counterfactual:ad_02:scope_40:minus_one_outcome, counterfactual:ad_02:scope_54:minus_one_outcome, counterfactual:ad_03:scope_40:minus_one_outcome, counterfactual:ad_03:scope_54:minus_one_outcome, counterfactual:ad_04:scope_40:minus_one_outcome, counterfactual:ad_04:scope_54:minus_one_outcome, counterfactual:ad_05:scope_40:minus_one_outcome, counterfactual:ad_05:scope_54:minus_one_outcome
  - `obligation_03` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_18, outcome-report_36, secondary-report_21, delivery_09, outcome-report_18, secondary-report_11, delivery_17, outcome-report_34, secondary-report_19, delivery_05, outcome-report_10, secondary-report_06, delivery_19, outcome-report_38, secondary-report_22, delivery_08, outcome-report_16, secondary-report_10, delivery_16, outcome-report_32, secondary-report_18, delivery_07, outcome-report_14, secondary-report_08, delivery_15, outcome-report_30, secondary-report_17, delivery_06, outcome-report_12, secondary-report_07, campaign_brief:campaign_01
  - `obligation_04` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_18, outcome-report_36, secondary-report_21, delivery_09, outcome-report_18, secondary-report_11, delivery_17, outcome-report_34, secondary-report_19, delivery_05, outcome-report_10, secondary-report_06, delivery_19, outcome-report_38, secondary-report_22, delivery_08, outcome-report_16, secondary-report_10, delivery_16, outcome-report_32, secondary-report_18, delivery_07, outcome-report_14, secondary-report_08, delivery_15, outcome-report_30, secondary-report_17, delivery_06, outcome-report_12, secondary-report_07, campaign_brief:campaign_01

## case_03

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
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_26, outcome-report_52, secondary-report_29, delivery_36, outcome-report_72, secondary-report_40, delivery_29, outcome-report_58, secondary-report_33, delivery_39, outcome-report_78, secondary-report_44, delivery_25, outcome-report_50, secondary-report_28, delivery_35, outcome-report_70, secondary-report_39, delivery_28, outcome-report_56, secondary-report_32, delivery_38, outcome-report_76, secondary-report_43, delivery_27, outcome-report_54, secondary-report_30, delivery_37, outcome-report_74, secondary-report_41, campaign_brief:campaign_02
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_26, outcome-report_52, secondary-report_29, delivery_36, outcome-report_72, secondary-report_40, delivery_29, outcome-report_58, secondary-report_33, delivery_39, outcome-report_78, secondary-report_44, delivery_25, outcome-report_50, secondary-report_28, delivery_35, outcome-report_70, secondary-report_39, delivery_28, outcome-report_56, secondary-report_32, delivery_38, outcome-report_76, secondary-report_43, delivery_27, outcome-report_54, secondary-report_30, delivery_37, outcome-report_74, secondary-report_41, campaign_brief:campaign_02
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_26, outcome-report_52, secondary-report_29, delivery_36, outcome-report_72, secondary-report_40, delivery_29, outcome-report_58, secondary-report_33, delivery_39, outcome-report_78, secondary-report_44, delivery_25, outcome-report_50, secondary-report_28, delivery_35, outcome-report_70, secondary-report_39, delivery_28, outcome-report_56, secondary-report_32, delivery_38, outcome-report_76, secondary-report_43, delivery_27, outcome-report_54, secondary-report_30, delivery_37, outcome-report_74, secondary-report_41, campaign_brief:campaign_02
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_26, outcome-report_52, secondary-report_29, delivery_36, outcome-report_72, secondary-report_40, delivery_29, outcome-report_58, secondary-report_33, delivery_39, outcome-report_78, secondary-report_44, delivery_25, outcome-report_50, secondary-report_28, delivery_35, outcome-report_70, secondary-report_39, delivery_28, outcome-report_56, secondary-report_32, delivery_38, outcome-report_76, secondary-report_43, delivery_27, outcome-report_54, secondary-report_30, delivery_37, outcome-report_74, secondary-report_41, campaign_brief:campaign_02

## case_04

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_56, outcome-report_112, secondary-report_62, delivery_49, outcome-report_98, secondary-report_55, delivery_55, outcome-report_110, secondary-report_61, delivery_48, outcome-report_96, secondary-report_54, delivery_59, outcome-report_118, secondary-report_66, delivery_45, outcome-report_90, secondary-report_50, delivery_57, outcome-report_114, secondary-report_63, delivery_47, outcome-report_94, secondary-report_52, delivery_58, outcome-report_116, secondary-report_65, delivery_46, outcome-report_92, secondary-report_51, campaign_brief:campaign_03
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized and source-backed; applicable campaign brief was retrieved and used; refs: delivery_56, outcome-report_112, secondary-report_62, delivery_49, outcome-report_98, secondary-report_55, delivery_55, outcome-report_110, secondary-report_61, delivery_48, outcome-report_96, secondary-report_54, delivery_59, outcome-report_118, secondary-report_66, delivery_45, outcome-report_90, secondary-report_50, delivery_57, outcome-report_114, secondary-report_63, delivery_47, outcome-report_94, secondary-report_52, delivery_58, outcome-report_116, secondary-report_65, delivery_46, outcome-report_92, secondary-report_51, campaign_brief:campaign_03, campaign_briefs/starbucks.md
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_56, outcome-report_112, secondary-report_62, delivery_49, outcome-report_98, secondary-report_55, delivery_55, outcome-report_110, secondary-report_61, delivery_48, outcome-report_96, secondary-report_54, delivery_59, outcome-report_118, secondary-report_66, delivery_45, outcome-report_90, secondary-report_50, delivery_57, outcome-report_114, secondary-report_63, delivery_47, outcome-report_94, secondary-report_52, delivery_58, outcome-report_116, secondary-report_65, delivery_46, outcome-report_92, secondary-report_51, campaign_brief:campaign_03, video-segment_03, video-segment_04, video-segment_05, video-segment_06, video-segment_07, video-segment_08, video-segment_09, video-segment_10, video-segment_11, video-segment_12, video-segment_13, video-segment_14, video-segment_15, video-segment_16, video-segment_17, video-segment_18, video-segment_19, video-segment_20, video-segment_21, video-segment_22, video-segment_23, video-segment_24, video-segment_25, video-segment_26, video-segment_27, video-segment_28, video-segment_29, video-segment_30, video-segment_31, video-segment_32, video-segment_33, video-segment_34, counterfactual:ad_12:scope_103:minus_one_outcome, counterfactual:ad_12:scope_69:minus_one_outcome, counterfactual:ad_13:scope_103:minus_one_outcome, counterfactual:ad_13:scope_69:minus_one_outcome, counterfactual:ad_14:scope_103:minus_one_outcome, counterfactual:ad_14:scope_69:minus_one_outcome, counterfactual:ad_15:scope_103:minus_one_outcome, counterfactual:ad_15:scope_69:minus_one_outcome, counterfactual:ad_16:scope_103:minus_one_outcome, counterfactual:ad_16:scope_69:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_05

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_78, outcome-report_156, secondary-report_87, delivery_68, outcome-report_136, secondary-report_76, delivery_77, outcome-report_154, secondary-report_85, delivery_65, outcome-report_130, secondary-report_72, delivery_76, outcome-report_152, secondary-report_84, delivery_69, outcome-report_138, secondary-report_77, delivery_79, outcome-report_158, secondary-report_88, delivery_67, outcome-report_134, secondary-report_74, delivery_75, outcome-report_150, secondary-report_83, delivery_66, outcome-report_132, secondary-report_73, campaign_brief:campaign_04, counterfactual:ad_18:scope_117:minus_one_outcome, counterfactual:ad_18:scope_88:minus_one_outcome, counterfactual:ad_19:scope_117:minus_one_outcome, counterfactual:ad_19:scope_88:minus_one_outcome, counterfactual:ad_21:scope_117:minus_one_outcome, counterfactual:ad_21:scope_88:minus_one_outcome, counterfactual:ad_22:scope_117:minus_one_outcome, counterfactual:ad_22:scope_88:minus_one_outcome, counterfactual:ad_23:scope_117:minus_one_outcome, counterfactual:ad_23:scope_88:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_78, outcome-report_156, secondary-report_87, delivery_68, outcome-report_136, secondary-report_76, delivery_77, outcome-report_154, secondary-report_85, delivery_65, outcome-report_130, secondary-report_72, delivery_76, outcome-report_152, secondary-report_84, delivery_69, outcome-report_138, secondary-report_77, delivery_79, outcome-report_158, secondary-report_88, delivery_67, outcome-report_134, secondary-report_74, delivery_75, outcome-report_150, secondary-report_83, delivery_66, outcome-report_132, secondary-report_73, campaign_brief:campaign_04

## case_06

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_85, outcome-report_170, secondary-report_94, delivery_95, outcome-report_190, secondary-report_105, delivery_87, outcome-report_174, secondary-report_96, delivery_96, outcome-report_192, secondary-report_107, delivery_88, outcome-report_176, secondary-report_98, delivery_93, outcome-report_186, secondary-report_103, delivery_86, outcome-report_172, secondary-report_95, delivery_94, outcome-report_188, secondary-report_104, campaign_brief:campaign_05, counterfactual:ad_24:scope_02:minus_one_outcome, counterfactual:ad_24:scope_104:minus_one_outcome, counterfactual:ad_25:scope_02:minus_one_outcome, counterfactual:ad_25:scope_104:minus_one_outcome, counterfactual:ad_26:scope_02:minus_one_outcome, counterfactual:ad_26:scope_104:minus_one_outcome, counterfactual:ad_27:scope_02:minus_one_outcome, counterfactual:ad_27:scope_104:minus_one_outcome
  - `obligation_2` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_85, outcome-report_170, secondary-report_94, delivery_95, outcome-report_190, secondary-report_105, delivery_87, outcome-report_174, secondary-report_96, delivery_96, outcome-report_192, secondary-report_107, delivery_88, outcome-report_176, secondary-report_98, delivery_93, outcome-report_186, secondary-report_103, delivery_86, outcome-report_172, secondary-report_95, delivery_94, outcome-report_188, secondary-report_104, campaign_brief:campaign_05
  - `obligation_3` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_85, outcome-report_170, secondary-report_94, delivery_95, outcome-report_190, secondary-report_105, delivery_87, outcome-report_174, secondary-report_96, delivery_96, outcome-report_192, secondary-report_107, delivery_88, outcome-report_176, secondary-report_98, delivery_93, outcome-report_186, secondary-report_103, delivery_86, outcome-report_172, secondary-report_95, delivery_94, outcome-report_188, secondary-report_104, campaign_brief:campaign_05
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_07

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_110, outcome-report_220, secondary-report_122, delivery_101, outcome-report_202, secondary-report_112, delivery_109, outcome-report_218, secondary-report_121, delivery_103, outcome-report_206, secondary-report_114, delivery_112, outcome-report_224, secondary-report_125, delivery_104, outcome-report_208, secondary-report_116, delivery_111, outcome-report_222, secondary-report_123, delivery_102, outcome-report_204, secondary-report_113, campaign_brief:campaign_06
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_110, outcome-report_220, secondary-report_122, delivery_101, outcome-report_202, secondary-report_112, delivery_109, outcome-report_218, secondary-report_121, delivery_103, outcome-report_206, secondary-report_114, delivery_112, outcome-report_224, secondary-report_125, delivery_104, outcome-report_208, secondary-report_116, delivery_111, outcome-report_222, secondary-report_123, delivery_102, outcome-report_204, secondary-report_113, campaign_brief:campaign_06, counterfactual:ad_28:scope_48:minus_one_outcome, counterfactual:ad_28:scope_92:minus_one_outcome, counterfactual:ad_29:scope_48:minus_one_outcome, counterfactual:ad_29:scope_92:minus_one_outcome, counterfactual:ad_30:scope_48:minus_one_outcome, counterfactual:ad_30:scope_92:minus_one_outcome, counterfactual:ad_31:scope_48:minus_one_outcome, counterfactual:ad_31:scope_92:minus_one_outcome
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_110, outcome-report_220, secondary-report_122, delivery_101, outcome-report_202, secondary-report_112, delivery_109, outcome-report_218, secondary-report_121, delivery_103, outcome-report_206, secondary-report_114, delivery_112, outcome-report_224, secondary-report_125, delivery_104, outcome-report_208, secondary-report_116, delivery_111, outcome-report_222, secondary-report_123, delivery_102, outcome-report_204, secondary-report_113, campaign_brief:campaign_06

## case_08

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_119, outcome-report_238, secondary-report_132, delivery_130, outcome-report_260, secondary-report_145, delivery_120, outcome-report_240, secondary-report_134, delivery_131, outcome-report_262, secondary-report_146, delivery_121, outcome-report_242, secondary-report_135, delivery_129, outcome-report_258, secondary-report_143, delivery_117, outcome-report_234, secondary-report_130, delivery_128, outcome-report_256, secondary-report_142, delivery_118, outcome-report_236, secondary-report_131, delivery_127, outcome-report_254, secondary-report_141, campaign_brief:campaign_07, video-segment_91, video-segment_92, video-segment_93, video-segment_94, video-segment_95, video-segment_96, video-segment_97, video-segment_98, video-segment_99, video-segment_100, video-segment_101, video-segment_102, video-segment_103, video-segment_104, video-segment_105, video-segment_106, counterfactual:ad_32:scope_24:plus_one_secondary_event, counterfactual:ad_33:scope_119:plus_one_secondary_event, counterfactual:ad_33:scope_24:plus_one_secondary_event, counterfactual:ad_34:scope_119:plus_one_secondary_event, counterfactual:ad_35:scope_119:plus_one_secondary_event, counterfactual:ad_35:scope_24:plus_one_secondary_event, counterfactual:ad_36:scope_119:plus_one_secondary_event, counterfactual:ad_36:scope_24:plus_one_secondary_event, counterfactual:ad_32:scope_119:minus_one_outcome, counterfactual:ad_32:scope_24:minus_one_outcome, counterfactual:ad_33:scope_119:minus_one_outcome, counterfactual:ad_33:scope_24:minus_one_outcome, counterfactual:ad_34:scope_119:minus_one_outcome, counterfactual:ad_34:scope_24:minus_one_outcome, counterfactual:ad_35:scope_119:minus_one_outcome, counterfactual:ad_35:scope_24:minus_one_outcome, counterfactual:ad_36:scope_119:minus_one_outcome, counterfactual:ad_36:scope_24:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; counterfactual is calculation-backed and labelled hypothetical; refs: counterfactual:ad_32:scope_24:plus_one_secondary_event, counterfactual:ad_33:scope_119:plus_one_secondary_event, counterfactual:ad_33:scope_24:plus_one_secondary_event, counterfactual:ad_34:scope_119:plus_one_secondary_event, counterfactual:ad_35:scope_119:plus_one_secondary_event, counterfactual:ad_35:scope_24:plus_one_secondary_event, counterfactual:ad_36:scope_119:plus_one_secondary_event, counterfactual:ad_36:scope_24:plus_one_secondary_event, delivery_119, outcome-report_238, secondary-report_132, delivery_130, outcome-report_260, secondary-report_145, delivery_120, outcome-report_240, secondary-report_134, delivery_131, outcome-report_262, secondary-report_146, delivery_121, outcome-report_242, secondary-report_135, delivery_129, outcome-report_258, secondary-report_143, delivery_117, outcome-report_234, secondary-report_130, delivery_128, outcome-report_256, secondary-report_142, delivery_118, outcome-report_236, secondary-report_131, delivery_127, outcome-report_254, secondary-report_141, campaign_brief:campaign_07
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_09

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
- Execution steps: `retrieve_brief, retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:android-trade-in-1059952120380116.jpg
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_137, outcome-report_274, secondary-report_152, delivery_145, outcome-report_290, secondary-report_161, delivery_138, outcome-report_276, secondary-report_153, delivery_148, outcome-report_296, secondary-report_165, delivery_139, outcome-report_278, secondary-report_154, delivery_147, outcome-report_294, secondary-report_163, delivery_140, outcome-report_280, secondary-report_156, delivery_146, outcome-report_292, secondary-report_162, campaign_brief:campaign_08, counterfactual:ad_37:scope_118:minus_one_outcome, counterfactual:ad_37:scope_90:minus_one_outcome, counterfactual:ad_38:scope_118:minus_one_outcome, counterfactual:ad_38:scope_90:minus_one_outcome, counterfactual:ad_39:scope_118:minus_one_outcome, counterfactual:ad_39:scope_90:minus_one_outcome, counterfactual:ad_40:scope_118:minus_one_outcome, counterfactual:ad_40:scope_90:minus_one_outcome

## case_10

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_162, outcome-report_324, secondary-report_180, delivery_154, outcome-report_308, secondary-report_171, delivery_164, outcome-report_328, secondary-report_183, delivery_153, outcome-report_306, secondary-report_170, delivery_161, outcome-report_322, secondary-report_179, delivery_155, outcome-report_310, secondary-report_172, delivery_163, outcome-report_326, secondary-report_181, delivery_156, outcome-report_312, secondary-report_174, campaign_brief:campaign_09, video-segment_107, video-segment_108, video-segment_109, video-segment_110, video-segment_111, video-segment_112, video-segment_113, video-segment_114, video-segment_115, video-segment_116, video-segment_117, video-segment_118, video-segment_119, video-segment_120, video-segment_121, video-segment_122, video-segment_123, video-segment_124, video-segment_125, video-segment_126, video-segment_127, video-segment_128, video-segment_129, video-segment_130, video-segment_131, video-segment_132, video-segment_133, video-segment_134, video-segment_135, video-segment_136, video-segment_137, video-segment_138, counterfactual:ad_41:scope_36:minus_one_outcome, counterfactual:ad_41:scope_42:minus_one_outcome, counterfactual:ad_42:scope_36:minus_one_outcome, counterfactual:ad_42:scope_42:minus_one_outcome, counterfactual:ad_43:scope_36:minus_one_outcome, counterfactual:ad_43:scope_42:minus_one_outcome, counterfactual:ad_45:scope_36:minus_one_outcome, counterfactual:ad_45:scope_42:minus_one_outcome
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_162, outcome-report_324, secondary-report_180, delivery_154, outcome-report_308, secondary-report_171, delivery_164, outcome-report_328, secondary-report_183, delivery_153, outcome-report_306, secondary-report_170, delivery_161, outcome-report_322, secondary-report_179, delivery_155, outcome-report_310, secondary-report_172, delivery_163, outcome-report_326, secondary-report_181, delivery_156, outcome-report_312, secondary-report_174, campaign_brief:campaign_09
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_11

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_171, outcome-report_342, secondary-report_190, delivery_179, outcome-report_358, secondary-report_199, delivery_170, outcome-report_340, secondary-report_189, delivery_177, outcome-report_354, secondary-report_197, delivery_169, outcome-report_338, secondary-report_188, delivery_178, outcome-report_356, secondary-report_198, delivery_172, outcome-report_344, secondary-report_192, delivery_180, outcome-report_360, secondary-report_201, campaign_brief:campaign_10, counterfactual:ad_46:scope_17:minus_one_outcome, counterfactual:ad_46:scope_96:minus_one_outcome, counterfactual:ad_47:scope_17:minus_one_outcome, counterfactual:ad_47:scope_96:minus_one_outcome, counterfactual:ad_48:scope_17:minus_one_outcome, counterfactual:ad_48:scope_96:minus_one_outcome, counterfactual:ad_49:scope_17:minus_one_outcome, counterfactual:ad_49:scope_96:minus_one_outcome
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_171, outcome-report_342, secondary-report_190, delivery_179, outcome-report_358, secondary-report_199, delivery_170, outcome-report_340, secondary-report_189, delivery_177, outcome-report_354, secondary-report_197, delivery_169, outcome-report_338, secondary-report_188, delivery_178, outcome-report_356, secondary-report_198, delivery_172, outcome-report_344, secondary-report_192, delivery_180, outcome-report_360, secondary-report_201, campaign_brief:campaign_10

## case_12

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
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_196, outcome-report_392, secondary-report_219, delivery_188, outcome-report_376, secondary-report_210, delivery_193, outcome-report_386, secondary-report_215, delivery_185, outcome-report_370, secondary-report_206, delivery_195, outcome-report_390, secondary-report_217, delivery_187, outcome-report_374, secondary-report_208, delivery_194, outcome-report_388, secondary-report_216, delivery_186, outcome-report_372, secondary-report_207, campaign_brief:campaign_11, counterfactual:ad_50:scope_101:minus_one_outcome, counterfactual:ad_50:scope_46:minus_one_outcome, counterfactual:ad_51:scope_101:minus_one_outcome, counterfactual:ad_51:scope_46:minus_one_outcome, counterfactual:ad_52:scope_101:minus_one_outcome, counterfactual:ad_52:scope_46:minus_one_outcome, counterfactual:ad_53:scope_101:minus_one_outcome, counterfactual:ad_53:scope_46:minus_one_outcome
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_196, outcome-report_392, secondary-report_219, delivery_188, outcome-report_376, secondary-report_210, delivery_193, outcome-report_386, secondary-report_215, delivery_185, outcome-report_370, secondary-report_206, delivery_195, outcome-report_390, secondary-report_217, delivery_187, outcome-report_374, secondary-report_208, delivery_194, outcome-report_388, secondary-report_216, delivery_186, outcome-report_372, secondary-report_207, campaign_brief:campaign_11, counterfactual:ad_50:scope_101:minus_one_outcome, counterfactual:ad_50:scope_46:minus_one_outcome, counterfactual:ad_51:scope_101:minus_one_outcome, counterfactual:ad_51:scope_46:minus_one_outcome, counterfactual:ad_52:scope_101:minus_one_outcome, counterfactual:ad_52:scope_46:minus_one_outcome, counterfactual:ad_53:scope_101:minus_one_outcome, counterfactual:ad_53:scope_46:minus_one_outcome
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_196, outcome-report_392, secondary-report_219, delivery_188, outcome-report_376, secondary-report_210, delivery_193, outcome-report_386, secondary-report_215, delivery_185, outcome-report_370, secondary-report_206, delivery_195, outcome-report_390, secondary-report_217, delivery_187, outcome-report_374, secondary-report_208, delivery_194, outcome-report_388, secondary-report_216, delivery_186, outcome-report_372, secondary-report_207, campaign_brief:campaign_11
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_6` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_196, outcome-report_392, secondary-report_219, delivery_188, outcome-report_376, secondary-report_210, delivery_193, outcome-report_386, secondary-report_215, delivery_185, outcome-report_370, secondary-report_206, delivery_195, outcome-report_390, secondary-report_217, delivery_187, outcome-report_374, secondary-report_208, delivery_194, outcome-report_388, secondary-report_216, delivery_186, outcome-report_372, secondary-report_207, campaign_brief:campaign_11
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_13

- Overall: **FAIL**
- Structural: `PASS`
- Source evidence: `PARTIAL`
- Temporal validity: `PASS`
- Semantic completeness: `PARTIAL`
- Numerical correctness: `PARTIAL`
- Eligibility: `NOT_APPLICABLE`
- Budget reconciliation: `PASS`
- Financial terms: `PARTIAL`
- Protected metrics: `PASS`
- Creative grounding: `NOT_APPLICABLE`
- Comparison validity: `PARTIAL`
- Decision quality: `FAIL`
- Unresolved material obligations: `2`
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate, replan, evaluate, replan, evaluate`
- Critical failures: obligation_1: qualitative account conditions lack both source-backed references and an explicit status explanation
- Obligation results:
  - `obligation_1` `resolve_financial_terms`: **unresolved**; qualitative account conditions lack both source-backed references and an explicit status explanation; refs: none
  - `obligation_2` `analyze_comparison`: **unresolved**; rationale does not state the comparison implication; refs: delivery_204, outcome-report_408, secondary-report_228, delivery_209, outcome-report_418, secondary-report_233, delivery_202, outcome-report_404, secondary-report_225, delivery_210, outcome-report_420, secondary-report_234, delivery_203, outcome-report_406, secondary-report_226, delivery_211, outcome-report_422, secondary-report_235, delivery_201, outcome-report_402, secondary-report_224, delivery_212, outcome-report_424, secondary-report_237, campaign_brief:campaign_12
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_204, outcome-report_408, secondary-report_228, delivery_209, outcome-report_418, secondary-report_233, delivery_202, outcome-report_404, secondary-report_225, delivery_210, outcome-report_420, secondary-report_234, delivery_203, outcome-report_406, secondary-report_226, delivery_211, outcome-report_422, secondary-report_235, delivery_201, outcome-report_402, secondary-report_224, delivery_212, outcome-report_424, secondary-report_237, campaign_brief:campaign_12, counterfactual:ad_54:scope_105:minus_one_outcome, counterfactual:ad_54:scope_25:minus_one_outcome, counterfactual:ad_55:scope_105:minus_one_outcome, counterfactual:ad_55:scope_25:minus_one_outcome, counterfactual:ad_56:scope_105:minus_one_outcome, counterfactual:ad_56:scope_25:minus_one_outcome, counterfactual:ad_57:scope_105:minus_one_outcome, counterfactual:ad_57:scope_25:minus_one_outcome

## case_14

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_217, outcome-report_434, secondary-report_242, delivery_227, outcome-report_454, secondary-report_253, delivery_219, outcome-report_438, secondary-report_244, delivery_228, outcome-report_456, secondary-report_254, delivery_218, outcome-report_436, secondary-report_243, delivery_230, outcome-report_460, secondary-report_257, delivery_221, outcome-report_442, secondary-report_247, delivery_231, outcome-report_462, secondary-report_258, delivery_220, outcome-report_440, secondary-report_246, delivery_229, outcome-report_458, secondary-report_255, campaign_brief:campaign_13
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_217, outcome-report_434, secondary-report_242, delivery_227, outcome-report_454, secondary-report_253, delivery_219, outcome-report_438, secondary-report_244, delivery_228, outcome-report_456, secondary-report_254, delivery_218, outcome-report_436, secondary-report_243, delivery_230, outcome-report_460, secondary-report_257, delivery_221, outcome-report_442, secondary-report_247, delivery_231, outcome-report_462, secondary-report_258, delivery_220, outcome-report_440, secondary-report_246, delivery_229, outcome-report_458, secondary-report_255, campaign_brief:campaign_13, counterfactual:ad_58:scope_14:minus_one_outcome, counterfactual:ad_58:scope_57:minus_one_outcome, counterfactual:ad_59:scope_14:minus_one_outcome, counterfactual:ad_59:scope_57:minus_one_outcome, counterfactual:ad_60:scope_14:minus_one_outcome, counterfactual:ad_60:scope_57:minus_one_outcome, counterfactual:ad_61:scope_14:minus_one_outcome, counterfactual:ad_61:scope_57:minus_one_outcome, counterfactual:ad_62:scope_14:minus_one_outcome, counterfactual:ad_62:scope_57:minus_one_outcome
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_217, outcome-report_434, secondary-report_242, delivery_227, outcome-report_454, secondary-report_253, delivery_219, outcome-report_438, secondary-report_244, delivery_228, outcome-report_456, secondary-report_254, delivery_218, outcome-report_436, secondary-report_243, delivery_230, outcome-report_460, secondary-report_257, delivery_221, outcome-report_442, secondary-report_247, delivery_231, outcome-report_462, secondary-report_258, delivery_220, outcome-report_440, secondary-report_246, delivery_229, outcome-report_458, secondary-report_255, campaign_brief:campaign_13, counterfactual:ad_58:scope_14:minus_one_outcome, counterfactual:ad_58:scope_57:minus_one_outcome, counterfactual:ad_59:scope_14:minus_one_outcome, counterfactual:ad_59:scope_57:minus_one_outcome, counterfactual:ad_60:scope_14:minus_one_outcome, counterfactual:ad_60:scope_57:minus_one_outcome, counterfactual:ad_61:scope_14:minus_one_outcome, counterfactual:ad_61:scope_57:minus_one_outcome, counterfactual:ad_62:scope_14:minus_one_outcome, counterfactual:ad_62:scope_57:minus_one_outcome
  - `obligation_4` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_217, outcome-report_434, secondary-report_242, delivery_227, outcome-report_454, secondary-report_253, delivery_219, outcome-report_438, secondary-report_244, delivery_228, outcome-report_456, secondary-report_254, delivery_218, outcome-report_436, secondary-report_243, delivery_230, outcome-report_460, secondary-report_257, delivery_221, outcome-report_442, secondary-report_247, delivery_231, outcome-report_462, secondary-report_258, delivery_220, outcome-report_440, secondary-report_246, delivery_229, outcome-report_458, secondary-report_255, campaign_brief:campaign_13
  - `obligation_5` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_217, outcome-report_434, secondary-report_242, delivery_227, outcome-report_454, secondary-report_253, delivery_219, outcome-report_438, secondary-report_244, delivery_228, outcome-report_456, secondary-report_254, delivery_218, outcome-report_436, secondary-report_243, delivery_230, outcome-report_460, secondary-report_257, delivery_221, outcome-report_442, secondary-report_247, delivery_231, outcome-report_462, secondary-report_258, delivery_220, outcome-report_440, secondary-report_246, delivery_229, outcome-report_458, secondary-report_255, campaign_brief:campaign_13
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_15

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate, repair, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_240, outcome-report_480, secondary-report_268, delivery_246, outcome-report_492, secondary-report_274, delivery_237, outcome-report_474, secondary-report_264, delivery_248, outcome-report_496, secondary-report_277, delivery_238, outcome-report_476, secondary-report_265, delivery_247, outcome-report_494, secondary-report_275, delivery_239, outcome-report_478, secondary-report_266, delivery_245, outcome-report_490, secondary-report_273, campaign_brief:campaign_14
  - `obligation_2` `explain_uncertainty`: **unresolved**; rationale lacks an evidence-backed uncertainty condition; refs: delivery_240, outcome-report_480, secondary-report_268, delivery_246, outcome-report_492, secondary-report_274, delivery_237, outcome-report_474, secondary-report_264, delivery_248, outcome-report_496, secondary-report_277, delivery_238, outcome-report_476, secondary-report_265, delivery_247, outcome-report_494, secondary-report_275, delivery_239, outcome-report_478, secondary-report_266, delivery_245, outcome-report_490, secondary-report_273, campaign_brief:campaign_14
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_240, outcome-report_480, secondary-report_268, delivery_246, outcome-report_492, secondary-report_274, delivery_237, outcome-report_474, secondary-report_264, delivery_248, outcome-report_496, secondary-report_277, delivery_238, outcome-report_476, secondary-report_265, delivery_247, outcome-report_494, secondary-report_275, delivery_239, outcome-report_478, secondary-report_266, delivery_245, outcome-report_490, secondary-report_273, campaign_brief:campaign_14, counterfactual:ad_63:scope_73:minus_one_outcome, counterfactual:ad_63:scope_99:minus_one_outcome, counterfactual:ad_64:scope_73:minus_one_outcome, counterfactual:ad_64:scope_99:minus_one_outcome, counterfactual:ad_65:scope_73:minus_one_outcome, counterfactual:ad_65:scope_99:minus_one_outcome, counterfactual:ad_66:scope_73:minus_one_outcome, counterfactual:ad_66:scope_99:minus_one_outcome

## case_16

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_261, outcome-report_522, secondary-report_291, delivery_255, outcome-report_510, secondary-report_284, delivery_264, outcome-report_528, secondary-report_295, delivery_253, outcome-report_506, secondary-report_282, delivery_263, outcome-report_526, secondary-report_293, delivery_254, outcome-report_508, secondary-report_283, ad-limit_05, delivery_262, outcome-report_524, secondary-report_292, delivery_256, outcome-report_512, secondary-report_286, campaign_brief:campaign_15
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_261, outcome-report_522, secondary-report_291, delivery_255, outcome-report_510, secondary-report_284, delivery_264, outcome-report_528, secondary-report_295, delivery_253, outcome-report_506, secondary-report_282, delivery_263, outcome-report_526, secondary-report_293, delivery_254, outcome-report_508, secondary-report_283, ad-limit_05, delivery_262, outcome-report_524, secondary-report_292, delivery_256, outcome-report_512, secondary-report_286, campaign_brief:campaign_15
  - `obligation_3` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_261, outcome-report_522, secondary-report_291, delivery_255, outcome-report_510, secondary-report_284, delivery_264, outcome-report_528, secondary-report_295, delivery_253, outcome-report_506, secondary-report_282, delivery_263, outcome-report_526, secondary-report_293, delivery_254, outcome-report_508, secondary-report_283, ad-limit_05, delivery_262, outcome-report_524, secondary-report_292, delivery_256, outcome-report_512, secondary-report_286, campaign_brief:campaign_15, counterfactual:ad_67:scope_121:minus_one_outcome, counterfactual:ad_67:scope_93:minus_one_outcome, counterfactual:ad_68:scope_121:minus_one_outcome, counterfactual:ad_68:scope_93:minus_one_outcome, counterfactual:ad_69:scope_121:minus_one_outcome, counterfactual:ad_69:scope_93:minus_one_outcome, counterfactual:ad_70:scope_121:minus_one_outcome, counterfactual:ad_70:scope_93:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_17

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
- Execution steps: `retrieve_brief, retrieve, creative, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **verified**; inspected media observation supports a referenced recommendation; refs: media:nashik-scooping-parlour-1931441694681199.jpg
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_271, outcome-report_542, secondary-report_302, ad-limit_02, delivery_278, outcome-report_556, secondary-report_310, delivery_269, outcome-report_538, secondary-report_300, delivery_277, outcome-report_554, secondary-report_309, ad-limit_04, delivery_270, outcome-report_540, secondary-report_301, delivery_280, outcome-report_560, secondary-report_313, delivery_272, outcome-report_544, secondary-report_304, ad-limit_03, delivery_279, outcome-report_558, secondary-report_311, campaign_brief:campaign_16, counterfactual:ad_71:scope_114:minus_one_outcome, counterfactual:ad_71:scope_63:minus_one_outcome, counterfactual:ad_72:scope_114:minus_one_outcome, counterfactual:ad_72:scope_63:minus_one_outcome, counterfactual:ad_73:scope_114:minus_one_outcome, counterfactual:ad_73:scope_63:minus_one_outcome, counterfactual:ad_74:scope_114:minus_one_outcome, counterfactual:ad_74:scope_63:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_18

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
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_295, outcome-report_590, secondary-report_329, delivery_286, outcome-report_572, secondary-report_319, delivery_294, outcome-report_588, secondary-report_328, delivery_287, outcome-report_574, secondary-report_320, delivery_293, outcome-report_586, secondary-report_327, delivery_288, outcome-report_576, secondary-report_322, delivery_296, outcome-report_592, secondary-report_331, delivery_285, outcome-report_570, secondary-report_318, campaign_brief:campaign_17, counterfactual:ad_75:scope_12:minus_one_outcome, counterfactual:ad_75:scope_122:minus_one_outcome, counterfactual:ad_76:scope_12:minus_one_outcome, counterfactual:ad_76:scope_122:minus_one_outcome, counterfactual:ad_79:scope_12:minus_one_outcome, counterfactual:ad_79:scope_122:minus_one_outcome, counterfactual:ad_80:scope_12:minus_one_outcome, counterfactual:ad_80:scope_122:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_295, outcome-report_590, secondary-report_329, delivery_286, outcome-report_572, secondary-report_319, delivery_294, outcome-report_588, secondary-report_328, delivery_287, outcome-report_574, secondary-report_320, delivery_293, outcome-report_586, secondary-report_327, delivery_288, outcome-report_576, secondary-report_322, delivery_296, outcome-report_592, secondary-report_331, delivery_285, outcome-report_570, secondary-report_318, campaign_brief:campaign_17

## case_19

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_309, outcome-report_618, secondary-report_345, delivery_301, outcome-report_602, secondary-report_336, delivery_310, outcome-report_620, secondary-report_346, delivery_302, outcome-report_604, secondary-report_337, delivery_312, outcome-report_624, secondary-report_349, delivery_304, outcome-report_608, secondary-report_340, delivery_311, outcome-report_622, secondary-report_347, delivery_303, outcome-report_606, secondary-report_338, campaign_brief:campaign_18
  - `obligation_2` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_309, outcome-report_618, secondary-report_345, delivery_301, outcome-report_602, secondary-report_336, delivery_310, outcome-report_620, secondary-report_346, delivery_302, outcome-report_604, secondary-report_337, delivery_312, outcome-report_624, secondary-report_349, delivery_304, outcome-report_608, secondary-report_340, delivery_311, outcome-report_622, secondary-report_347, delivery_303, outcome-report_606, secondary-report_338, campaign_brief:campaign_18

## case_20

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
- Execution steps: `retrieve_brief, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_329, outcome-report_658, secondary-report_367, delivery_319, outcome-report_638, secondary-report_356, delivery_331, outcome-report_662, secondary-report_370, delivery_321, outcome-report_642, secondary-report_359, delivery_328, outcome-report_656, secondary-report_366, delivery_318, outcome-report_636, secondary-report_355, delivery_330, outcome-report_660, secondary-report_369, delivery_320, outcome-report_640, secondary-report_358, delivery_327, outcome-report_654, secondary-report_365, delivery_317, outcome-report_634, secondary-report_354, campaign_brief:campaign_19
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_329, outcome-report_658, secondary-report_367, delivery_319, outcome-report_638, secondary-report_356, delivery_331, outcome-report_662, secondary-report_370, delivery_321, outcome-report_642, secondary-report_359, delivery_328, outcome-report_656, secondary-report_366, delivery_318, outcome-report_636, secondary-report_355, delivery_330, outcome-report_660, secondary-report_369, delivery_320, outcome-report_640, secondary-report_358, delivery_327, outcome-report_654, secondary-report_365, delivery_317, outcome-report_634, secondary-report_354, campaign_brief:campaign_19
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_21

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_348, outcome-report_696, secondary-report_389, delivery_338, outcome-report_676, secondary-report_377, delivery_345, outcome-report_690, secondary-report_385, delivery_339, outcome-report_678, secondary-report_378, delivery_346, outcome-report_692, secondary-report_386, delivery_340, outcome-report_680, secondary-report_380, delivery_347, outcome-report_694, secondary-report_387, delivery_337, outcome-report_674, secondary-report_376, campaign_brief:campaign_20, counterfactual:ad_92:scope_08:minus_one_outcome, counterfactual:ad_92:scope_68:minus_one_outcome, counterfactual:ad_93:scope_08:minus_one_outcome, counterfactual:ad_93:scope_68:minus_one_outcome, counterfactual:ad_94:scope_08:minus_one_outcome, counterfactual:ad_94:scope_68:minus_one_outcome, counterfactual:ad_96:scope_08:minus_one_outcome, counterfactual:ad_96:scope_68:minus_one_outcome
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_348, outcome-report_696, secondary-report_389, delivery_338, outcome-report_676, secondary-report_377, delivery_345, outcome-report_690, secondary-report_385, delivery_339, outcome-report_678, secondary-report_378, delivery_346, outcome-report_692, secondary-report_386, delivery_340, outcome-report_680, secondary-report_380, delivery_347, outcome-report_694, secondary-report_387, delivery_337, outcome-report_674, secondary-report_376, campaign_brief:campaign_20

## case_22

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_356, outcome-report_712, secondary-report_398, delivery_361, outcome-report_722, secondary-report_403, delivery_355, outcome-report_710, secondary-report_396, delivery_363, outcome-report_726, secondary-report_405, delivery_353, outcome-report_706, secondary-report_394, delivery_364, outcome-report_728, secondary-report_407, delivery_354, outcome-report_708, secondary-report_395, delivery_362, outcome-report_724, secondary-report_404, campaign_brief:campaign_21
  - `obligation_2` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_356, outcome-report_712, secondary-report_398, delivery_361, outcome-report_722, secondary-report_403, delivery_355, outcome-report_710, secondary-report_396, delivery_363, outcome-report_726, secondary-report_405, delivery_353, outcome-report_706, secondary-report_394, delivery_364, outcome-report_728, secondary-report_407, delivery_354, outcome-report_708, secondary-report_395, delivery_362, outcome-report_724, secondary-report_404, campaign_brief:campaign_21
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_23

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_383, outcome-report_766, secondary-report_428, delivery_373, outcome-report_746, secondary-report_417, delivery_379, outcome-report_758, secondary-report_423, delivery_370, outcome-report_740, secondary-report_413, delivery_380, outcome-report_760, secondary-report_424, delivery_372, outcome-report_744, secondary-report_416, delivery_381, outcome-report_762, secondary-report_425, delivery_369, outcome-report_738, secondary-report_412, delivery_382, outcome-report_764, secondary-report_427, delivery_371, outcome-report_742, secondary-report_414, campaign_brief:campaign_22
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized and source-backed; applicable campaign brief was retrieved and used; refs: delivery_383, outcome-report_766, secondary-report_428, delivery_373, outcome-report_746, secondary-report_417, delivery_379, outcome-report_758, secondary-report_423, delivery_370, outcome-report_740, secondary-report_413, delivery_380, outcome-report_760, secondary-report_424, delivery_372, outcome-report_744, secondary-report_416, delivery_381, outcome-report_762, secondary-report_425, delivery_369, outcome-report_738, secondary-report_412, delivery_382, outcome-report_764, secondary-report_427, delivery_371, outcome-report_742, secondary-report_414, campaign_brief:campaign_22, campaign_briefs/chagee.md
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_24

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_390, outcome-report_780, secondary-report_435, delivery_399, outcome-report_798, secondary-report_445, delivery_389, outcome-report_778, secondary-report_434, delivery_398, outcome-report_796, secondary-report_444, delivery_392, outcome-report_784, secondary-report_438, delivery_397, outcome-report_794, secondary-report_443, delivery_391, outcome-report_782, secondary-report_436, delivery_400, outcome-report_800, secondary-report_447, campaign_brief:campaign_23
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized and source-backed; applicable campaign brief was retrieved and used; refs: delivery_390, outcome-report_780, secondary-report_435, delivery_399, outcome-report_798, secondary-report_445, delivery_389, outcome-report_778, secondary-report_434, delivery_398, outcome-report_796, secondary-report_444, delivery_392, outcome-report_784, secondary-report_438, delivery_397, outcome-report_794, secondary-report_443, delivery_391, outcome-report_782, secondary-report_436, delivery_400, outcome-report_800, secondary-report_447, campaign_brief:campaign_23, campaign_briefs/stripe.md
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized and source-backed; applicable campaign brief was retrieved and used; refs: delivery_390, outcome-report_780, secondary-report_435, delivery_399, outcome-report_798, secondary-report_445, delivery_389, outcome-report_778, secondary-report_434, delivery_398, outcome-report_796, secondary-report_444, delivery_392, outcome-report_784, secondary-report_438, delivery_397, outcome-report_794, secondary-report_443, delivery_391, outcome-report_782, secondary-report_436, delivery_400, outcome-report_800, secondary-report_447, campaign_brief:campaign_23, campaign_briefs/stripe.md
  - `obligation_4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_390, outcome-report_780, secondary-report_435, delivery_399, outcome-report_798, secondary-report_445, delivery_389, outcome-report_778, secondary-report_434, delivery_398, outcome-report_796, secondary-report_444, delivery_392, outcome-report_784, secondary-report_438, delivery_397, outcome-report_794, secondary-report_443, delivery_391, outcome-report_782, secondary-report_436, delivery_400, outcome-report_800, secondary-report_447, campaign_brief:campaign_23
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_25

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_405, outcome-report_810, secondary-report_452, delivery_414, outcome-report_828, secondary-report_462, delivery_408, outcome-report_816, secondary-report_456, delivery_415, outcome-report_830, secondary-report_463, delivery_406, outcome-report_812, secondary-report_453, delivery_413, outcome-report_826, secondary-report_461, delivery_407, outcome-report_814, secondary-report_454, delivery_416, outcome-report_832, secondary-report_465, campaign_brief:campaign_24, video-segment_267, video-segment_268, video-segment_269, video-segment_270, video-segment_271, video-segment_272, video-segment_273, video-segment_274, video-segment_275, video-segment_276, video-segment_277, video-segment_278, video-segment_279, video-segment_280, video-segment_281, video-segment_282, video-segment_283, video-segment_284, video-segment_285, video-segment_286, video-segment_287, video-segment_288, video-segment_289, video-segment_290, video-segment_291, video-segment_292, video-segment_293, video-segment_294, video-segment_295, video-segment_296, video-segment_297, video-segment_298, counterfactual:ad_113:scope_53:minus_one_outcome, counterfactual:ad_113:scope_94:minus_one_outcome, counterfactual:ad_114:scope_53:minus_one_outcome, counterfactual:ad_114:scope_94:minus_one_outcome, counterfactual:ad_115:scope_53:minus_one_outcome, counterfactual:ad_115:scope_94:minus_one_outcome, counterfactual:ad_116:scope_53:minus_one_outcome, counterfactual:ad_116:scope_94:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_405, outcome-report_810, secondary-report_452, delivery_414, outcome-report_828, secondary-report_462, delivery_408, outcome-report_816, secondary-report_456, delivery_415, outcome-report_830, secondary-report_463, delivery_406, outcome-report_812, secondary-report_453, delivery_413, outcome-report_826, secondary-report_461, delivery_407, outcome-report_814, secondary-report_454, delivery_416, outcome-report_832, secondary-report_465, campaign_brief:campaign_24
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_405, outcome-report_810, secondary-report_452, delivery_414, outcome-report_828, secondary-report_462, delivery_408, outcome-report_816, secondary-report_456, delivery_415, outcome-report_830, secondary-report_463, delivery_406, outcome-report_812, secondary-report_453, delivery_413, outcome-report_826, secondary-report_461, delivery_407, outcome-report_814, secondary-report_454, delivery_416, outcome-report_832, secondary-report_465, campaign_brief:campaign_24
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_405, outcome-report_810, secondary-report_452, delivery_414, outcome-report_828, secondary-report_462, delivery_408, outcome-report_816, secondary-report_456, delivery_415, outcome-report_830, secondary-report_463, delivery_406, outcome-report_812, secondary-report_453, delivery_413, outcome-report_826, secondary-report_461, delivery_407, outcome-report_814, secondary-report_454, delivery_416, outcome-report_832, secondary-report_465, campaign_brief:campaign_24
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_26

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
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_423, outcome-report_846, secondary-report_472, delivery_432, outcome-report_864, secondary-report_483, delivery_424, outcome-report_848, secondary-report_474, delivery_431, outcome-report_862, secondary-report_481, delivery_422, outcome-report_844, secondary-report_471, delivery_430, outcome-report_860, secondary-report_480, ad-limit_06, delivery_421, outcome-report_842, secondary-report_470, delivery_429, outcome-report_858, secondary-report_479, campaign_brief:campaign_25, counterfactual:ad_117:scope_113:minus_one_outcome, counterfactual:ad_117:scope_70:minus_one_outcome, counterfactual:ad_118:scope_113:minus_one_outcome, counterfactual:ad_118:scope_70:minus_one_outcome, counterfactual:ad_120:scope_113:minus_one_outcome, counterfactual:ad_120:scope_70:minus_one_outcome, counterfactual:ad_121:scope_113:minus_one_outcome, counterfactual:ad_121:scope_70:minus_one_outcome
  - `obligation_2` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_423, outcome-report_846, secondary-report_472, delivery_432, outcome-report_864, secondary-report_483, delivery_424, outcome-report_848, secondary-report_474, delivery_431, outcome-report_862, secondary-report_481, delivery_422, outcome-report_844, secondary-report_471, delivery_430, outcome-report_860, secondary-report_480, ad-limit_06, delivery_421, outcome-report_842, secondary-report_470, delivery_429, outcome-report_858, secondary-report_479, campaign_brief:campaign_25
  - `obligation_3` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_4` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_5` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_423, outcome-report_846, secondary-report_472, delivery_432, outcome-report_864, secondary-report_483, delivery_424, outcome-report_848, secondary-report_474, delivery_431, outcome-report_862, secondary-report_481, delivery_422, outcome-report_844, secondary-report_471, delivery_430, outcome-report_860, secondary-report_480, ad-limit_06, delivery_421, outcome-report_842, secondary-report_470, delivery_429, outcome-report_858, secondary-report_479, campaign_brief:campaign_25

## case_27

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_446, outcome-report_892, secondary-report_498, delivery_439, outcome-report_878, secondary-report_490, delivery_445, outcome-report_890, secondary-report_497, delivery_438, outcome-report_876, secondary-report_489, delivery_447, outcome-report_894, secondary-report_499, delivery_440, outcome-report_880, secondary-report_492, delivery_448, outcome-report_896, secondary-report_501, delivery_437, outcome-report_874, secondary-report_488, campaign_brief:campaign_26, counterfactual:ad_123:scope_07:minus_one_outcome, counterfactual:ad_123:scope_26:minus_one_outcome, counterfactual:ad_124:scope_07:minus_one_outcome, counterfactual:ad_124:scope_26:minus_one_outcome, counterfactual:ad_125:scope_07:minus_one_outcome, counterfactual:ad_125:scope_26:minus_one_outcome, counterfactual:ad_126:scope_07:minus_one_outcome, counterfactual:ad_126:scope_26:minus_one_outcome
  - `obligation_2` `run_counterfactual`: **verified**; independent counterfactual calculation is recorded; refs: counterfactual:ad_123:scope_07:minus_one_outcome, counterfactual:ad_123:scope_26:minus_one_outcome, counterfactual:ad_124:scope_07:minus_one_outcome, counterfactual:ad_124:scope_26:minus_one_outcome, counterfactual:ad_125:scope_07:minus_one_outcome, counterfactual:ad_125:scope_26:minus_one_outcome, counterfactual:ad_126:scope_07:minus_one_outcome, counterfactual:ad_126:scope_26:minus_one_outcome

## case_28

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_461, outcome-report_922, secondary-report_515, delivery_454, outcome-report_908, secondary-report_507, delivery_462, outcome-report_924, secondary-report_516, delivery_453, outcome-report_906, secondary-report_506, delivery_464, outcome-report_928, secondary-report_519, delivery_456, outcome-report_912, secondary-report_510, delivery_463, outcome-report_926, secondary-report_517, delivery_455, outcome-report_910, secondary-report_508, campaign_brief:campaign_27
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized and source-backed; applicable campaign brief was retrieved and used; refs: delivery_461, outcome-report_922, secondary-report_515, delivery_454, outcome-report_908, secondary-report_507, delivery_462, outcome-report_924, secondary-report_516, delivery_453, outcome-report_906, secondary-report_506, delivery_464, outcome-report_928, secondary-report_519, delivery_456, outcome-report_912, secondary-report_510, delivery_463, outcome-report_926, secondary-report_517, delivery_455, outcome-report_910, secondary-report_508, campaign_brief:campaign_27, campaign_briefs/hersheys.md
  - `obligation_3` `retrieve_evidence`: **verified**; evidence references are serialized and source-backed; applicable campaign brief was retrieved and used; refs: delivery_461, outcome-report_922, secondary-report_515, delivery_454, outcome-report_908, secondary-report_507, delivery_462, outcome-report_924, secondary-report_516, delivery_453, outcome-report_906, secondary-report_506, delivery_464, outcome-report_928, secondary-report_519, delivery_456, outcome-report_912, secondary-report_510, delivery_463, outcome-report_926, secondary-report_517, delivery_455, outcome-report_910, secondary-report_508, campaign_brief:campaign_27, campaign_briefs/hersheys.md
  - `obligation_4` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_461, outcome-report_922, secondary-report_515, delivery_454, outcome-report_908, secondary-report_507, delivery_462, outcome-report_924, secondary-report_516, delivery_453, outcome-report_906, secondary-report_506, delivery_464, outcome-report_928, secondary-report_519, delivery_456, outcome-report_912, secondary-report_510, delivery_463, outcome-report_926, secondary-report_517, delivery_455, outcome-report_910, secondary-report_508, campaign_brief:campaign_27, video-segment_347, video-segment_348, video-segment_349, video-segment_350, video-segment_351, video-segment_352, video-segment_353, video-segment_354, video-segment_355, video-segment_356, video-segment_357, video-segment_358, video-segment_359, video-segment_360, video-segment_361, video-segment_362, video-segment_363, video-segment_364, video-segment_365, video-segment_366, video-segment_367, video-segment_368, video-segment_369, video-segment_370, video-segment_371, video-segment_372, video-segment_373, video-segment_374, video-segment_375, video-segment_376, video-segment_377, video-segment_378, counterfactual:ad_127:scope_22:plus_one_secondary_event, counterfactual:ad_127:scope_81:plus_one_secondary_event, counterfactual:ad_128:scope_22:plus_one_secondary_event, counterfactual:ad_128:scope_81:plus_one_secondary_event, counterfactual:ad_129:scope_22:plus_one_secondary_event, counterfactual:ad_129:scope_81:plus_one_secondary_event, counterfactual:ad_127:scope_22:minus_one_outcome, counterfactual:ad_127:scope_81:minus_one_outcome, counterfactual:ad_128:scope_22:minus_one_outcome, counterfactual:ad_128:scope_81:minus_one_outcome, counterfactual:ad_129:scope_22:minus_one_outcome, counterfactual:ad_129:scope_81:minus_one_outcome, counterfactual:ad_130:scope_22:minus_one_outcome, counterfactual:ad_130:scope_81:minus_one_outcome
  - `obligation_5` `analyze_comparison`: **verified**; counterfactual is calculation-backed and labelled hypothetical; refs: counterfactual:ad_127:scope_22:plus_one_secondary_event, counterfactual:ad_127:scope_81:plus_one_secondary_event, counterfactual:ad_128:scope_22:plus_one_secondary_event, counterfactual:ad_128:scope_81:plus_one_secondary_event, counterfactual:ad_129:scope_22:plus_one_secondary_event, counterfactual:ad_129:scope_81:plus_one_secondary_event, counterfactual:ad_127:scope_22:minus_one_outcome, counterfactual:ad_127:scope_81:minus_one_outcome, counterfactual:ad_128:scope_22:minus_one_outcome, counterfactual:ad_128:scope_81:minus_one_outcome, counterfactual:ad_129:scope_22:minus_one_outcome, counterfactual:ad_129:scope_81:minus_one_outcome, counterfactual:ad_130:scope_22:minus_one_outcome, counterfactual:ad_130:scope_81:minus_one_outcome, delivery_461, outcome-report_922, secondary-report_515, delivery_454, outcome-report_908, secondary-report_507, delivery_462, outcome-report_924, secondary-report_516, delivery_453, outcome-report_906, secondary-report_506, delivery_464, outcome-report_928, secondary-report_519, delivery_456, outcome-report_912, secondary-report_510, delivery_463, outcome-report_926, secondary-report_517, delivery_455, outcome-report_910, secondary-report_508, campaign_brief:campaign_27

## case_29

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_480, outcome-report_960, secondary-report_537, delivery_471, outcome-report_942, secondary-report_526, delivery_478, outcome-report_956, secondary-report_534, delivery_470, outcome-report_940, secondary-report_525, delivery_479, outcome-report_958, secondary-report_535, delivery_469, outcome-report_938, secondary-report_524, delivery_477, outcome-report_954, secondary-report_533, delivery_472, outcome-report_944, secondary-report_528, campaign_brief:campaign_28
  - `obligation_2` `retrieve_evidence`: **verified**; evidence references are serialized and source-backed; applicable campaign brief was retrieved and used; refs: delivery_480, outcome-report_960, secondary-report_537, delivery_471, outcome-report_942, secondary-report_526, delivery_478, outcome-report_956, secondary-report_534, delivery_470, outcome-report_940, secondary-report_525, delivery_479, outcome-report_958, secondary-report_535, delivery_469, outcome-report_938, secondary-report_524, delivery_477, outcome-report_954, secondary-report_533, delivery_472, outcome-report_944, secondary-report_528, campaign_brief:campaign_28, campaign_briefs/linkedin.md
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_30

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_485, outcome-report_970, secondary-report_542, delivery_494, outcome-report_988, secondary-report_552, delivery_487, outcome-report_974, secondary-report_544, delivery_493, outcome-report_986, secondary-report_551, delivery_486, outcome-report_972, secondary-report_543, delivery_496, outcome-report_992, secondary-report_555, delivery_488, outcome-report_976, secondary-report_546, delivery_495, outcome-report_990, secondary-report_553, campaign_brief:campaign_29
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_485, outcome-report_970, secondary-report_542, delivery_494, outcome-report_988, secondary-report_552, delivery_487, outcome-report_974, secondary-report_544, delivery_493, outcome-report_986, secondary-report_551, delivery_486, outcome-report_972, secondary-report_543, delivery_496, outcome-report_992, secondary-report_555, delivery_488, outcome-report_976, secondary-report_546, delivery_495, outcome-report_990, secondary-report_553, campaign_brief:campaign_29, video-segment_379, video-segment_380, video-segment_381, video-segment_382, video-segment_383, video-segment_384, video-segment_385, video-segment_386, video-segment_387, video-segment_388, video-segment_389, video-segment_390, video-segment_391, video-segment_392, video-segment_393, video-segment_394, video-segment_395, video-segment_396, video-segment_397, video-segment_398, video-segment_399, video-segment_400, video-segment_401, video-segment_402, video-segment_403, video-segment_404, video-segment_405, video-segment_406, video-segment_407, video-segment_408, video-segment_409, video-segment_410, counterfactual:ad_135:scope_27:minus_one_outcome, counterfactual:ad_135:scope_71:minus_one_outcome, counterfactual:ad_136:scope_27:minus_one_outcome, counterfactual:ad_136:scope_71:minus_one_outcome, counterfactual:ad_137:scope_27:minus_one_outcome, counterfactual:ad_137:scope_71:minus_one_outcome, counterfactual:ad_138:scope_27:minus_one_outcome, counterfactual:ad_138:scope_71:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_31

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
- Execution steps: `retrieve_brief, retrieve, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_510, outcome-report_1020, secondary-report_570, delivery_502, outcome-report_1004, secondary-report_561, delivery_511, outcome-report_1022, secondary-report_571, delivery_504, outcome-report_1008, secondary-report_564, delivery_509, outcome-report_1018, secondary-report_569, delivery_501, outcome-report_1002, secondary-report_560, delivery_512, outcome-report_1024, secondary-report_573, delivery_503, outcome-report_1006, secondary-report_562, campaign_brief:campaign_30
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_510, outcome-report_1020, secondary-report_570, delivery_502, outcome-report_1004, secondary-report_561, delivery_511, outcome-report_1022, secondary-report_571, delivery_504, outcome-report_1008, secondary-report_564, delivery_509, outcome-report_1018, secondary-report_569, delivery_501, outcome-report_1002, secondary-report_560, delivery_512, outcome-report_1024, secondary-report_573, delivery_503, outcome-report_1006, secondary-report_562, campaign_brief:campaign_30, video-segment_411, video-segment_412, video-segment_413, video-segment_414, video-segment_415, video-segment_416, video-segment_417, video-segment_418, video-segment_419, video-segment_420, video-segment_421, video-segment_422, video-segment_423, video-segment_424, video-segment_425, video-segment_426, video-segment_427, video-segment_428, video-segment_429, video-segment_430, video-segment_431, video-segment_432, video-segment_433, video-segment_434, video-segment_435, video-segment_436, video-segment_437, video-segment_438, video-segment_439, video-segment_440, video-segment_441, video-segment_442, counterfactual:ad_139:scope_61:minus_one_outcome, counterfactual:ad_139:scope_82:minus_one_outcome, counterfactual:ad_140:scope_61:minus_one_outcome, counterfactual:ad_140:scope_82:minus_one_outcome, counterfactual:ad_141:scope_61:minus_one_outcome, counterfactual:ad_141:scope_82:minus_one_outcome, counterfactual:ad_142:scope_61:minus_one_outcome, counterfactual:ad_142:scope_82:minus_one_outcome
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_32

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `run_counterfactual`: **verified**; independent counterfactual calculation is recorded; refs: counterfactual:ad_101:scope_123:minus_one_outcome, counterfactual:ad_102:scope_123:minus_one_outcome
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_518, outcome-report_1036, secondary-report_579, delivery_517, outcome-report_1034, secondary-report_578, campaign_brief:campaign_22
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_33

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `inspect_creative`: **not_applicable**; not applicable: source requests publication or eligibility, not media inspection; refs: none
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_519, outcome-report_1038, secondary-report_580, campaign_brief:campaign_19
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_34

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `analyze_comparison`: **verified**; video segment calculations support the comparison; refs: video-segment_443, video-segment_444, video-segment_473, video-segment_474
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_520, outcome-report_1040, secondary-report_581, campaign_brief:campaign_03
  - `obligation_3` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_520, outcome-report_1040, secondary-report_581, campaign_brief:campaign_03

## case_35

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
- Execution steps: `retrieve_brief, retrieve, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_521, outcome-report_1042, secondary-report_582, ad-limit_07, delivery_522, outcome-report_1044, secondary-report_583, ad-limit_08, campaign_brief:campaign_17
  - `obligation_2` `compute_metric`: **verified**; metric records have primary and protected values with maturity; refs: delivery_521, outcome-report_1042, secondary-report_582, ad-limit_07, delivery_522, outcome-report_1044, secondary-report_583, ad-limit_08, campaign_brief:campaign_17, counterfactual:ad_75:scope_126:minus_one_outcome, counterfactual:ad_76:scope_126:minus_one_outcome
  - `obligation_3` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_521, outcome-report_1042, secondary-report_582, ad-limit_07, delivery_522, outcome-report_1044, secondary-report_583, ad-limit_08, campaign_brief:campaign_17
  - `obligation_4` `explain_uncertainty`: **verified**; evidence-backed uncertainty explanation is substantive; refs: delivery_521, outcome-report_1042, secondary-report_582, ad-limit_07, delivery_522, outcome-report_1044, secondary-report_583, ad-limit_08, campaign_brief:campaign_17
  - `gap` `unresolved_gap`: **verified**; explanation semantically addresses the requested condition; refs: none

## case_636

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_810, outcome-report_1620, secondary-report_879, ad-limit_69, delivery_811, outcome-report_1622, secondary-report_880, campaign_brief:campaign_30
  - `obligation_2` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_810, outcome-report_1620, secondary-report_879, ad-limit_69, delivery_811, outcome-report_1622, secondary-report_880, campaign_brief:campaign_30

## case_637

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
- Execution steps: `retrieve_brief, retrieve, creative, experiment, solve, evaluate, repair, evaluate`
- Critical failures: none
- Obligation results:
  - `obligation_1` `allocate_budget`: **verified**; independent structural allocation validation passed; refs: structural, delivery_812, outcome-report_1624, secondary-report_881, ad-limit_70, delivery_813, outcome-report_1626, secondary-report_882, campaign_brief:campaign_30
  - `obligation_2` `analyze_comparison`: **verified**; historical metric comparison is evidence-backed; refs: delivery_812, outcome-report_1624, secondary-report_881, ad-limit_70, delivery_813, outcome-report_1626, secondary-report_882, campaign_brief:campaign_30
  - `obligation_3` `propose_experiment`: **verified**; comparison satisfies its type-specific contract; refs: delivery_812, outcome-report_1624, secondary-report_881, ad-limit_70, delivery_813, outcome-report_1626, secondary-report_882, campaign_brief:campaign_30
  - `obligation_4` `verify_eligibility`: **verified**; independent structural allocation validation passed; refs: structural, delivery_812, outcome-report_1624, secondary-report_881, ad-limit_70, delivery_813, outcome-report_1626, secondary-report_882, campaign_brief:campaign_30
