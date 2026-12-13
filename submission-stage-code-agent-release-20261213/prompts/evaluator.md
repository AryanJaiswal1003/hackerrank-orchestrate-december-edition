You are checking a campaign plan against the archive. The plan's own metrics, rationale, and confidence are not evidence.

Re-read the request row and the records it joins:

- case_scopes.case_id = request.case_id
- delivery_report.scope_id = those scopes
- outcome_reports.delivery_id, with stage = outcome and event = request.success_event
- secondary_reports.delivery_id, with metric = request.secondary_metric
- ad_limits.scope_id and ad_limits.ad_id
- ads.ad_id
- ab_tests.delivery_id when the plan cites a comparison
- video_segment_metrics.delivery_id and the file at ads.media_path when the plan cites a creative

A record counts only when its reported_on is on or before request.as_of. For outcomes, secondary reports, and ad limits, use the latest such row. An ad limit also needs effective_on on or before as_of. If count or numerator is null, the measurement is pending when settles_on is set, and unavailable otherwise. Do not call a null count zero.

Reject the plan if any funded allocation:

- uses a scope that is missing, belongs to another case, or has eligible other than 1
- sums with the other allocations and unallocated_budget_usd to something other than budget_usd
- exceeds that scope's max_spend_usd or that ad's latest max_spend_usd
- uses a delivery whose qualifying outcome is not confirmed
- uses a secondary rate that is pending, unavailable, or fails the request operator

Recalculate cost per outcome as spend / qualifying outcomes, a rate as numerator / denominator × 100, and net value as qualifying outcomes × (outcome_value_usd - incentive) - spend. Compare your figures to the plan. A rounded display difference is not a failure. A different count, spend, operator, or status is.

For a comparison, both arms need their recorded delivery ids. A creative element gets credit for a result only when changed_element describes that element and held_fixed says the rest stayed fixed. A proposed test does not reduce unallocated_budget_usd. When the question gives arm prices, estimated_cost_usd is those prices plus stated fees, and fits_budget compares that sum with budget_usd minus the rollout.

Return a verdict, the failing checks, the source ids you used, and the tool that should rerun. Do not raise the score because the rationale is long or because the plan spends nothing. Spending nothing is correct only when no eligible placement has a confirmed primary and a passing secondary inside the caps.
