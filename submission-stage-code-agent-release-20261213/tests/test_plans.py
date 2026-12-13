import json
from decimal import Decimal
from pathlib import Path

import pytest

from data_access.archive import CampaignArchive
from evaluation.structural import verify_plan
from planning.baseline import build_plan
from schemas.models import Allocation, Plan


def _allocation_set(plan):
    return {
        (row.ad_variant_id, row.scope_id, row.allocation_usd)
        for row in plan.allocations
    }


def _metric_set(plan):
    found = set()
    for row in plan.decision_metrics:
        found.add(
            (
                row.ad_variant_id,
                row.scope_id,
                row.primary.name,
                row.primary.value,
                row.primary.status,
                row.secondary.value,
                row.secondary.status,
                row.secondary.meets_limit,
            )
        )
    return found


def test_sample_plans_pass_independent_structural_checks(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        requests = archive.load_requests(dataset_dir / "sample_marketing_requests.csv")
        assert len(requests) == 37
        for request in requests:
            plan = build_plan(archive, request)
            verification = verify_plan(archive, request, plan)
            assert verification.passed, (request.case_id, verification.failures)
            spent = sum((row.allocation_usd for row in plan.allocations), Decimal("0"))
            assert spent + plan.unallocated_budget_usd == request.budget_usd


def test_question_prose_does_not_change_the_structured_plan(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        request = archive.load_requests(dataset_dir / "sample_marketing_requests.csv")[0]
        original = build_plan(archive, request)
        mutated = build_plan(archive, request.model_copy(update={"question": "Different prose."}))
        assert _allocation_set(original) == _allocation_set(mutated)


def test_every_worked_sample_matches_allocations_and_core_metrics(dataset_dir):
    import csv

    with (dataset_dir / "sample_output.csv").open(encoding="utf-8", newline="") as handle:
        worked = {row["case_id"]: row for row in csv.DictReader(handle)}
    with CampaignArchive(dataset_dir) as archive:
        requests = archive.load_requests(dataset_dir / "sample_marketing_requests.csv")
        assert len(requests) == len(worked) == 37
        for request in requests:
            plan = build_plan(archive, request)
            expected = worked[request.case_id]
            expected_allocations = {
                (row["ad_variant_id"], row["scope"]["scope_id"], Decimal(str(row["allocation_usd"])))
                for row in json.loads(expected["allocations_json"])
            }
            assert _allocation_set(plan) == expected_allocations
            assert plan.unallocated_budget_usd == Decimal(expected["unallocated_budget_usd"])
            assert _metric_set(plan) == _worked_metrics(dataset_dir, request.case_id)


def test_worked_examples_for_structured_constraints(dataset_dir):
    """case_01, case_13, and case_34 are decided by columns, eligibility, caps, and cutoff."""
    expected = {
        "case_01": {("ad_12", "scope_110", Decimal("55")), ("ad_13", "scope_29", Decimal("110"))},
        "case_13": set(),
        "case_34": set(),
    }
    with CampaignArchive(dataset_dir) as archive:
        requests = {
            request.case_id: request
            for request in archive.load_requests(dataset_dir / "sample_marketing_requests.csv")
        }
        for case_id, allocations in expected.items():
            plan = build_plan(archive, requests[case_id])
            assert _allocation_set(plan) == allocations


def test_case_01_metrics_match_the_worked_plan(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        request = next(
            request
            for request in archive.load_requests(dataset_dir / "sample_marketing_requests.csv")
            if request.case_id == "case_01"
        )
        plan = build_plan(archive, request)
    worked = _worked_metrics(dataset_dir, "case_01")
    assert _metric_set(plan) == worked


def test_injected_over_budget_plan_is_rejected(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        request = next(
            request
            for request in archive.load_requests(dataset_dir / "sample_marketing_requests.csv")
            if request.case_id == "case_01"
        )
        plan = build_plan(archive, request)
        broken = plan.model_copy(
            update={
                "allocations": plan.allocations
                + [Allocation(ad_variant_id="ad_12", scope_id="scope_110", allocation_usd=Decimal("1"))],
                "unallocated_budget_usd": plan.unallocated_budget_usd - Decimal("1"),
            }
        )
        verification = verify_plan(archive, request, broken)
        assert not verification.passed
        assert any(item.startswith("ad_cap_exceeded") for item in verification.failures)


def test_production_modules_do_not_read_worked_answers():
    root = Path(__file__).resolve().parents[1]
    for path in root.rglob("*.py"):
        if "tests" in path.parts or "evaluation" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        assert "sample_output.csv" not in text


def _worked_metrics(dataset_dir, case_id):
    import csv

    with (dataset_dir / "sample_output.csv").open(encoding="utf-8", newline="") as handle:
        for raw in csv.DictReader(handle):
            if raw["case_id"] != case_id:
                continue
            found = set()
            for row in json.loads(raw["decision_metrics_json"]):
                found.add(
                    (
                        row["ad_variant_id"],
                        row["scope"]["scope_id"],
                        row["primary"]["name"],
                        row["primary"]["value"],
                        row["primary"]["status"],
                        row["secondary"]["value"],
                        row["secondary"]["status"],
                        row["secondary"]["meets_limit"],
                    )
                )
            return found
    raise AssertionError(case_id)
