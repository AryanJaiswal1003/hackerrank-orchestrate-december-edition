from datetime import date
from decimal import Decimal

import pytest

from computation.metrics import (
    apply_count_change,
    cost_per_outcome,
    outcomes_per_dollar,
    percent_rate,
    threshold_holds,
)
from computation.status import CONFIRMED, PENDING, UNAVAILABLE, status_from_measure
from data_access.archive import CampaignArchive
from fractions import Fraction


def test_zero_denominator_is_undefined_not_zero():
    assert percent_rate(0, 0) is None
    assert percent_rate(None, 10) is None
    assert cost_per_outcome(Fraction(10), 0) is None
    assert outcomes_per_dollar(3, Fraction(0)) is None


def test_operators_include_equality_and_reject_unknown():
    assert threshold_holds(Fraction(10), "<=", Fraction(10)) is True
    assert threshold_holds(Fraction(10), ">=", Fraction(10)) is True
    assert threshold_holds(Fraction("10.1"), "<=", Fraction(10)) is False
    assert threshold_holds(Fraction("9.9"), ">=", Fraction(10)) is False
    assert threshold_holds(Fraction(1), "==", Fraction(1)) is None
    assert threshold_holds(None, "<=", Fraction(1)) is None


def test_counterfactual_deltas_are_caller_supplied():
    assert apply_count_change(47, 50, numerator_delta=-1, denominator_delta=0) == (46, 50)
    assert apply_count_change(47, 50, numerator_delta=-1, denominator_delta=-1) == (46, 49)
    with pytest.raises(ValueError):
        apply_count_change(1, 2, numerator_delta=-3)


def test_status_uses_measure_and_settle_fields_only():
    assert status_from_measure(visible=False, measure=5, settles_on=None) == UNAVAILABLE
    assert status_from_measure(visible=True, measure=5, settles_on=None) == CONFIRMED
    assert status_from_measure(visible=True, measure=0, settles_on=None) == CONFIRMED
    assert status_from_measure(visible=True, measure=None, settles_on="2026-06-08") == PENDING
    assert status_from_measure(visible=True, measure=None, settles_on=None) == UNAVAILABLE


def test_archive_is_read_only_and_exposes_inspected_columns(dataset_dir):
    import sqlite3

    with CampaignArchive(dataset_dir) as archive:
        inventory = archive.inventory()
        outcome_columns = inventory["databases"]["outcome_reports"]["tables"][0]["columns"]
        assert [column["name"] for column in outcome_columns] == [
            "report_id",
            "delivery_id",
            "event",
            "stage",
            "count",
            "reported_on",
            "settles_on",
            "measurement_definition",
        ]
        with pytest.raises(sqlite3.OperationalError):
            archive.connection("ads").execute("UPDATE ads SET brand = brand")


def test_case_isolation_and_cutoff(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        scopes = archive.scopes_for_case("case_01")
        assert scopes
        assert {scope.case_id for scope in scopes} == {"case_01"}
        deliveries = archive.deliveries_for_scopes(scope.scope_id for scope in scopes)
        ids = [delivery.delivery_id for delivery in deliveries]
        visible = archive.latest_secondary(ids, metric="seven_day_uninstall_rate", as_of="2026-06-05")
        hidden = archive.latest_secondary(ids, metric="seven_day_uninstall_rate", as_of="2026-01-01")
        assert any(row.delivery_id == "delivery_04" and row.numerator is None for row in visible)
        assert all(row.delivery_id != "delivery_04" for row in hidden)
        future = archive.latest_limits(["scope_110"], as_of="2026-01-01")
        assert future == []
        current = archive.latest_limits(["scope_110"], as_of="2026-06-05")
        assert [row.limit_id for row in current] == ["ad-limit_01"]


def test_dates_are_iso_and_media_paths_exist(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        for key, column in (
            ("outcome_reports", "reported_on"),
            ("secondary_reports", "reported_on"),
            ("ad_limits", "effective_on"),
            ("delivery_report", "delivery_date"),
        ):
            table = {
                "outcome_reports": "outcome_reports",
                "secondary_reports": "secondary_reports",
                "ad_limits": "ad_limits",
                "delivery_report": "delivery_report",
            }[key]
            for (value,) in archive.connection(key).execute(f"SELECT {column} FROM {table}"):
                date.fromisoformat(value)
        ads = archive.connection("ads").execute("SELECT ad_id, media_path FROM ads")
        for ad_id, media_path in ads:
            for path in archive.resolve_media(media_path):
                assert path.exists(), f"{ad_id} missing {path}"


def test_briefs_join_on_campaign_id(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        text = archive.brief_text("campaign_03")
        assert "campaign_03" in text
        requests = archive.load_requests(dataset_dir / "marketing_requests.csv")
        assert len(requests) == 500
        assert len({request.case_id for request in requests}) == 500
        for request in requests:
            archive.brief_path(request.campaign_id)


def test_snapshot_prefers_latest_visible_report(dataset_dir):
    with CampaignArchive(dataset_dir) as archive:
        pairs = archive.connection("outcome_reports").execute(
            """
            SELECT delivery_id, event
            FROM outcome_reports
            WHERE stage = 'outcome'
            GROUP BY delivery_id, event
            HAVING COUNT(*) > 1
            LIMIT 1
            """
        ).fetchone()
        delivery_id, event = pairs
        reports = list(
            archive.connection("outcome_reports").execute(
                """
                SELECT reported_on FROM outcome_reports
                WHERE delivery_id = ? AND event = ? AND stage = 'outcome'
                ORDER BY reported_on
                """,
                (delivery_id, event),
            )
        )
        earlier = reports[0][0]
        later = reports[-1][0]
        before_later = archive.latest_outcomes([delivery_id], event=event, as_of=earlier)
        assert before_later[0].reported_on == earlier
        after_both = archive.latest_outcomes([delivery_id], event=event, as_of=later)
        assert after_both[0].reported_on == later
