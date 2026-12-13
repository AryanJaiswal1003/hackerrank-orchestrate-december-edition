"""Verify synthetic source identity, availability, and claim-level links."""

import re

from .output_consistency_checker import Issue, NUMBER, displayed_number_matches, placement_key
from .reference_optimizer import active_term, exact, passes, unit_net


def resolve(context, source_id):
    record = context.get("records", {}).get(source_id)
    if record is None:
        return None, "unknown_evidence"
    if record["published"] > context["as_of"]:
        return None, "post_cutoff_evidence"
    if record.get("effective", record["published"]) > context["as_of"]:
        return None, "not_yet_effective"
    if record.get("expires") and record["expires"] <= context["as_of"]:
        return None, "expired_evidence"
    target_scopes = set(context["scopes"])
    compatible_peers = set()
    mapping = context.get("compatible_peer_scopes", {})
    for scope in target_scopes:
        compatible_peers.update(mapping.get(scope, []))
    record_scopes = set(record["scopes"])
    peer_record = record.get("peer_compatible") is True and record_scopes <= compatible_peers
    same_scope_record = record_scopes <= target_scopes
    if not ((record["campaign"] == context["campaign"] and same_scope_record) or peer_record):
        return None, "irrelevant_evidence"
    return record, None


def _reported(record, kind):
    if record.get("settles", "") and record["settles"] > record["as_of"]:
        return "pending", None
    if kind == "primary":
        outcome = record.get("outcomes")
        if outcome is None:
            return "pending", None
        return ("confirmed", exact(record["spend"]) / outcome) if outcome else ("unavailable", None)
    if record.get("bad") is None or record.get("cohort") is None:
        return "pending", None
    if not record["cohort"]:
        return "unavailable", None
    return "confirmed", exact(100) * record["bad"] / record["cohort"]


def _arm_delivery_rows(context, comparison, arm):
    rows = []
    for source_id in comparison["arms"][arm]:
        record, error = resolve(context, source_id)
        if error or record.get("kind") != "delivery":
            raise ValueError("Comparison arm delivery unavailable")
        if record.get("comparison") != comparison.get("id") or record.get("arm") != arm:
            raise ValueError("Comparison source membership inconsistent")
        rows.append(record)
    return rows


def _comparison_facts(context, comparison):
    facts = {}
    for arm, sources in comparison["arms"].items():
        rows = _arm_delivery_rows(context, comparison, arm)
        pending = any((r.get("settles") or "") > context["as_of"] or r.get("outcomes") is None for r in rows)
        spend = sum((exact(r["spend"]) for r in rows), exact(0))
        outcomes = None if pending else sum(r["outcomes"] for r in rows)
        bad, cohort = (sum(r[field] for r in rows) if all(r.get(field) is not None for r in rows) else None
                       for field in ("bad", "cohort"))
        facts[arm] = {"deliveries": list(sources), "spend": spend, "outcomes": outcomes,
                      "cpa": spend / outcomes if outcomes else None,
                      "bad": bad, "cohort": cohort,
                      "rate": exact(100) * bad / cohort if cohort and bad is not None and not pending else None}
    return facts


def _metric_expectation(context, spec):
    kind = spec["calculation"]
    if kind == "signed_net":
        terms = []
        for source_id in spec["terms"]:
            record, error = resolve(context, source_id)
            if not error and record.get("kind") == "term" and record.get("ad") == spec["ad"]:
                terms.append({**record, "id": source_id})
        term = active_term(terms, context["as_of"])
        if term is None:
            return "unavailable", None, []
        return "projected", exact(spec["outcomes"]) * unit_net(term) - exact(spec["spend"]), [term["id"]]
    if kind == "comparison_arm":
        comparison, error = resolve(context, spec["source"])
        if error:
            return "unavailable", None, []
        result = _comparison_facts(context, {**comparison, "id": spec["source"]})[spec["arm"]]
        value = result[spec["field"]]
        status = "pending" if result["outcomes"] is None else "unavailable" if value is None else "confirmed"
        return status, value, [spec["source"], *result["deliveries"]]
    record, error = resolve(context, spec["source"])
    if error:
        return "unavailable", None, []
    if kind == "worst_case":
        rate = exact(100) * (record["bad"] + record["pending"]) / record["cohort"]
        return "projected", rate, [spec["source"]]
    status, value = _reported({**record, "as_of": context["as_of"]}, spec["section"])
    return status, value, [spec["source"]]


def _findings(context, row, comparison, issues):
    text = row.get("finding") or ""
    source_facts = _comparison_facts(context, comparison)
    if set(row.get("varied") or []) != set(comparison["varied"]) or set(row.get("held_fixed") or []) != set(comparison["held_fixed"]):
        issues.append(Issue("comparison_design_mismatch", "fail", "evidence", comparison["id"]))
    if not comparison["isolates_effect"] and re.search(r"\bcaused\b|\bcausal effect of\b", text, re.I):
        issues.append(Issue("unsupported_causal_conclusion", "fail", "evidence", comparison["id"]))

    named = {}
    aliases = sorted(comparison["aliases"], key=len, reverse=True)
    arm_pattern = "|".join(map(re.escape, aliases))
    # Accepted prose includes "Arm A CPA=$10" and "B spend=$100, outcomes=15".
    description = re.compile(
        rf"(?:\bArm\s+)?\b({arm_pattern})\s+(?=(?:pooled\s+)?(?:spend|CPA|is))", re.I
    )
    matches = list(description.finditer(text))
    aliases_to_arms = {alias.casefold(): arm for alias, arm in comparison["aliases"].items()}
    field_words = {"spend": "spend", "outcomes": "outcomes?", "cpa": "cpa"}
    for i, match in enumerate(matches):
        arm = aliases_to_arms[match.group(1).casefold()]
        segment = text[match.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
        found = named.setdefault(arm, {})
        for field, word in field_words.items():
            numbers = re.findall(rf"\b{word}\s*(?:=|is)\s*\$?({NUMBER})", segment, re.I)
            for number in numbers:
                found[field] = number.replace(",", "")
                expected = source_facts[arm][field]
                if expected is None or not displayed_number_matches(found[field], expected):
                    issues.append(Issue("comparison_result_mismatch", "fail", "evidence", f"{arm}.{field}"))
        for n, d, result in re.findall(rf"\bbad\s*=\s*({NUMBER})/({NUMBER})\s*=\s*({NUMBER})%", segment, re.I):
            expected = source_facts[arm]
            found["rate"] = result
            if (expected["bad"], expected["cohort"]) != (exact(n), exact(d)) or expected["rate"] is None or not displayed_number_matches(result, expected["rate"]):
                issues.append(Issue("comparison_result_mismatch", "fail", "evidence", f"{arm}.protected_rate"))

    # Optional typed values provide a complete review even if the narrative is difficult to parse.
    typed = row.get("arm_results")
    if isinstance(typed, dict):
        for arm, values in typed.items():
            expected = source_facts.get(arm)
            if expected is None or not isinstance(values, dict) or set(values.get("deliveries", [])) != set(expected["deliveries"]):
                issues.append(Issue("comparison_delivery_mismatch", "fail", "evidence", arm))
                continue
            for field in ("spend", "outcomes", "cpa", "bad", "cohort", "rate"):
                same = field in values and (values[field] is None if expected[field] is None
                                            else displayed_number_matches(values[field], expected[field]))
                if not same:
                    issues.append(Issue("comparison_result_mismatch", "fail", "evidence", f"{arm}.{field}"))
        if set(typed) != set(source_facts):
            issues.append(Issue("comparison_results_incomplete", "partial", "explanation", comparison["id"]))
    if not all(set(comparison.get("required_result_fields", ["cpa"])).issubset(named.get(arm, {}))
               for arm in source_facts):
        issues.append(Issue("comparison_prose_review", "review", "explanation", comparison["id"]))


def check_evidence(context, plan):
    issues = []
    citations = {}
    allowed = set(context.get("relevant_sources", []))
    for ref in plan["evidence_refs_json"]:
        source_id = ref.get("source_id")
        if not isinstance(source_id, str):
            issues.append(Issue("unknown_evidence", "fail", "evidence", "Missing source ID"))
            continue
        record, error = resolve(context, source_id)
        if not error and source_id not in allowed:
            error = "irrelevant_evidence"
        if error:
            issues.append(Issue(error, "fail", "evidence", source_id))
            continue
        citations[source_id] = record
        detail = ref.get("detail")
        if not isinstance(detail, str) or not detail.strip():
            issues.append(Issue("missing_citation_detail", "partial", "explanation", source_id))
            continue
        match = re.search(r"\b(?:assigned|belongs)\s+to\s+arm\s+(\w+)", detail, re.I)
        if match and record.get("kind") == "delivery":
            comparison, error = resolve(context, record.get("comparison"))
            aliases = comparison.get("aliases", {}) if not error else {}
            aliases = {a.lower(): arm for a, arm in aliases.items()}
            claimed = aliases.get(match.group(1).lower(), match.group(1))
            if claimed != record.get("arm"):
                issues.append(Issue("comparison_delivery_mismatch", "fail", "evidence", source_id))

    metrics = {placement_key(row): row for row in plan["decision_metrics_json"]
               if row.get("ad_variant_id") and isinstance(row.get("scope"), dict) and row["scope"].get("scope_id")}
    for spec in context.get("metrics", []):
        metric = metrics.get((spec["ad"], spec["scope"]), {}).get(spec["section"])
        label = f"{spec['ad']}/{spec['section']}"
        if metric is None:
            issues.append(Issue("missing_metric", "partial", "explanation", label))
            continue
        status, value, source_ids = _metric_expectation(context, spec)
        actual = metric.get("value")
        if metric.get("name") != spec["name"] or metric.get("status") != status or not (
                actual is None if value is None else displayed_number_matches(actual, value)):
            issues.append(Issue("metric_source_mismatch", "fail", "evidence", label))
        if "limit" in spec:
            expected = None if value is None else passes(value, spec["operator"], spec["limit"])
            if (metric.get("operator") != spec["operator"] or metric.get("limit") != spec["limit"]
                    or metric.get("meets_limit") is not expected):
                issues.append(Issue("protected_limit_mismatch", "fail", "evidence", label))
        if not all(source_id in citations for source_id in source_ids):
            issues.append(Issue("missing_metric_citation", "partial", "explanation", label))

    seen = set()
    for row in plan["comparisons_json"]:
        if row.get("status") != "analyzed":
            continue
        source_id = row.get("comparison_id")
        record, error = resolve(context, source_id)
        if error or record.get("kind") != "comparison" or source_id not in context.get("comparisons", []):
            issues.append(Issue("unknown_comparison" if error == "unknown_evidence" else "irrelevant_comparison",
                                "fail", "evidence", str(source_id)))
            continue
        if source_id in seen:
            issues.append(Issue("duplicate_comparison", "fail", "evidence", source_id))
        seen.add(source_id)
        if not isinstance(row.get("arms"), list) or sorted(row["arms"]) != sorted(record["arms"]):
            issues.append(Issue("comparison_arm_mismatch", "fail", "evidence", source_id))
        if not {source_id, *(x for ids in record["arms"].values() for x in ids)} <= citations.keys():
            issues.append(Issue("missing_comparison_citation", "partial", "explanation", source_id))
        if not row.get("finding"):
            issues.append(Issue("missing_comparison_finding", "partial", "explanation", source_id))
        else:
            try:
                _findings(context, row, {**record, "id": source_id}, issues)
            except (KeyError, TypeError, ValueError, ZeroDivisionError):
                issues.append(Issue("comparison_delivery_mismatch", "fail", "evidence", source_id))
    for source_id in set(context.get("comparisons", [])) - seen:
        issues.append(Issue("missing_comparison", "partial", "explanation", source_id))

    for row in plan["creative_recommendations_json"]:
        supported = any(
            row.get("ad_variant_id") == rule["ad"]
            and row.get("reference") == rule["reference"]
            and set(rule["sources"]) <= citations.keys()
            and _creative_support(citations, rule, row)
            for rule in context.get("creative_rules", [])
        )
        if not supported:
            issues.append(Issue("unsupported_creative_claim", "fail", "evidence", str(row.get("ad_variant_id"))))
    # Eligibility is checked on funded placements. A recommendation is not evidence of approval.
    for allocation in plan.get("allocations_json", []):
        ad = allocation.get("ad_variant_id")
        scope = (allocation.get("scope") or {}).get("scope_id")
        rule = next((item for item in context.get("placement_rules", [])
                     if item.get("ad") == ad and item.get("scope") == scope), None)
        if rule is None:
            issues.append(Issue("placement_eligibility_unverified", "fail", "decision", f"{ad}/{scope}"))
            continue
        if rule.get("eligible") is False:
            issues.append(Issue("placement_ineligible", "fail", "decision", f"{ad}/{scope}"))
            continue
        source_ids = rule.get("sources", [])
        if not source_ids or not set(source_ids) <= citations.keys():
            issues.append(Issue("placement_approval_missing", "fail", "decision", f"{ad}/{scope}"))
            continue
        requirements = rule.get("requirements", {})
        observed = rule.get("observed_attributes", {})
        if any(observed.get(name) != value for name, value in requirements.items()):
            issues.append(Issue("placement_creative_incompatible", "fail", "decision", f"{ad}/{scope}"))
    return issues


def _creative_support(records, rule, row):
    """Synthetic keep/run actions require matching approval plus the observed asset attribute."""
    asset = next((records[key] for key in rule["sources"] if records[key]["kind"] == "asset"), None)
    approval = next((records[key] for key in rule["sources"] if records[key]["kind"] == "approval"), None)
    if not asset or not approval or not approval.get("approved") or approval.get("ad") != rule["ad"]:
        return False
    if asset.get("ad") != rule["ad"] or asset.get("asset_id") != approval.get("asset_id"):
        return False
    if any(asset.get(name) != value for name, value in approval["requirements"].items()):
        return False
    text = row.get("proposed_change", "")
    # This allowlist constrains the supported action in this synthetic observation fixture.
    return row.get("element") == rule["element"] and text in rule["supported_actions"]
