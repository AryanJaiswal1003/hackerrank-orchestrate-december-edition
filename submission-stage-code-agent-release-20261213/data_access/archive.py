"""Read-only access to the campaign archive.

Column lists below are the physical columns inspected in this checkout.
Queries bind every filter. Nothing here writes, and nothing here selects
rows by campaign name, city, or headline.
"""

from __future__ import annotations

import csv
import re
import sqlite3
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Iterable, Optional, Sequence

from schemas.models import MarketingRequest

# Each brief file contains exactly one campaign id token. Verified 30/30.
_CAMPAIGN_ID = re.compile(r"campaign_\d+")

DATABASES = {
    "ads": "ads.sqlite",
    "case_scopes": "case_scopes.sqlite",
    "delivery_report": "delivery_report.sqlite",
    "outcome_reports": "outcome_reports.sqlite",
    "secondary_reports": "secondary_reports.sqlite",
    "ad_limits": "ad_limits.sqlite",
    "ab_tests": "ab_tests.sqlite",
    "video_segment_metrics": "video_segment_metrics.sqlite",
}

TABLES = {
    "ads": "ads",
    "case_scopes": "case_scopes",
    "delivery_report": "delivery_report",
    "outcome_reports": "outcome_reports",
    "secondary_reports": "secondary_reports",
    "ad_limits": "ad_limits",
    "ab_tests": "ab_tests",
    "video_segment_metrics": "video_segment_metrics",
}


def _uri(path: Path) -> str:
    return path.resolve().as_uri() + "?mode=ro"


def _placeholders(n: int) -> str:
    if n <= 0:
        raise ValueError("SQL IN list is empty")
    return ",".join("?" * n)


def _rows(conn: sqlite3.Connection, sql: str, params: Sequence[object] = ()) -> list[sqlite3.Row]:
    return list(conn.execute(sql, params))


def parse_date(value: str) -> date:
    return date.fromisoformat(value)


def money(value: object) -> Optional[Decimal]:
    if value is None or value == "":
        return None
    return Decimal(str(value))


@dataclass(frozen=True)
class ScopeRecord:
    scope_id: str
    case_id: Optional[str]
    country: str
    region: Optional[str]
    audience: str
    platform: str
    channel: str
    device: Optional[str]
    os: Optional[str]
    language: Optional[str]
    age_band: Optional[str]
    eligible: Optional[int]
    max_spend_usd: Optional[Decimal]


@dataclass(frozen=True)
class DeliveryRecord:
    delivery_id: str
    scope_id: str
    delivery_date: str
    impressions: int
    clicks: int
    interactions: Optional[int]
    video_starts: Optional[int]
    spend_usd: Decimal
    ad_id: str


@dataclass(frozen=True)
class OutcomeSnapshot:
    report_id: str
    delivery_id: str
    event: str
    stage: str
    count: Optional[int]
    reported_on: str
    settles_on: Optional[str]
    measurement_definition: Optional[str]


@dataclass(frozen=True)
class SecondarySnapshot:
    report_id: str
    delivery_id: str
    metric: str
    numerator: Optional[int]
    denominator: Optional[int]
    window_days: int
    reported_on: str
    settles_on: Optional[str]


@dataclass(frozen=True)
class AdLimitSnapshot:
    limit_id: str
    scope_id: str
    ad_id: str
    max_spend_usd: Optional[Decimal]
    remaining_capacity: Optional[int]
    effective_on: str
    reported_on: str
    reason: str


@dataclass(frozen=True)
class AdRecord:
    ad_id: str
    campaign_id: str
    ad_copy: Optional[str]
    cta: Optional[str]
    media_paths: tuple[str, ...]
    ad_source: str
    brand: str


@dataclass(frozen=True)
class ExperimentAssignment:
    comparison_id: str
    arm_id: str
    delivery_id: str
    assignment_method: str
    changed_element: str
    held_fixed: str
    reported_on: str


@dataclass(frozen=True)
class VideoSegment:
    segment_report_id: str
    delivery_id: str
    segment_start_ms: int
    segment_end_ms: int
    playbacks_at_start: int
    playbacks_at_end: int
    cta_clicks: Optional[int]
    reported_on: str


class CampaignArchive:
    def __init__(self, dataset_dir: Path):
        self.dataset_dir = Path(dataset_dir)
        self._conns: dict[str, sqlite3.Connection] = {}
        self._briefs: dict[str, Path] = {}
        for key, filename in DATABASES.items():
            path = self.dataset_dir / filename
            conn = sqlite3.connect(_uri(path), uri=True)
            conn.row_factory = sqlite3.Row
            self._conns[key] = conn
        self._index_briefs()

    def close(self) -> None:
        for conn in self._conns.values():
            conn.close()
        self._conns.clear()

    def __enter__(self) -> "CampaignArchive":
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def connection(self, key: str) -> sqlite3.Connection:
        return self._conns[key]

    def inventory(self) -> dict[str, object]:
        databases = {}
        for key, filename in DATABASES.items():
            conn = self._conns[key]
            tables = []
            for (name,) in conn.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
            ):
                columns = [
                    {"name": row[1], "type": row[2], "notnull": row[3], "pk": row[5]}
                    for row in conn.execute(f"PRAGMA table_info({name})")
                ]
                count = conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
                tables.append({"name": name, "columns": columns, "rows": count})
            databases[key] = {"file": filename, "tables": tables}
        return {
            "dataset_dir": str(self.dataset_dir),
            "databases": databases,
            "briefs": sorted(self._briefs),
        }

    def _index_briefs(self) -> None:
        folder = self.dataset_dir / "campaign_briefs"
        for path in sorted(folder.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            found = _CAMPAIGN_ID.findall(text)
            if len(found) != 1:
                raise ValueError(f"{path.name} has {len(found)} campaign ids")
            campaign_id = found[0]
            if campaign_id in self._briefs:
                raise ValueError(f"duplicate brief for {campaign_id}")
            self._briefs[campaign_id] = path

    def brief_text(self, campaign_id: str) -> str:
        path = self._briefs.get(campaign_id)
        if path is None:
            raise KeyError(campaign_id)
        return path.read_text(encoding="utf-8")

    def brief_path(self, campaign_id: str) -> Path:
        path = self._briefs.get(campaign_id)
        if path is None:
            raise KeyError(campaign_id)
        return path

    def load_requests(self, csv_path: Path) -> list[MarketingRequest]:
        requests: list[MarketingRequest] = []
        with Path(csv_path).open(newline="", encoding="utf-8") as handle:
            for raw in csv.DictReader(handle):
                requests.append(
                    MarketingRequest(
                        case_id=raw["case_id"],
                        campaign_id=raw["campaign_id"],
                        question=raw["question"],
                        as_of=raw["as_of"],
                        decision_deadline=raw["decision_deadline"],
                        budget_usd=Decimal(raw["budget_usd"]),
                        objective=raw["objective"],
                        success_event=raw["success_event"],
                        outcome_value_usd=money(raw["outcome_value_usd"]),
                        incentive_cost_usd=money(raw["incentive_cost_usd"]),
                        secondary_metric=raw["secondary_metric"],
                        secondary_operator=raw["secondary_operator"],
                        secondary_limit_pct=Decimal(raw["secondary_limit_pct"]),
                    )
                )
        return requests

    def scopes_for_case(self, case_id: str) -> list[ScopeRecord]:
        sql = """
            SELECT scope_id, case_id, country, region, audience, platform, channel,
                   device, os, language, age_band, eligible, max_spend_usd
            FROM case_scopes
            WHERE case_id = ?
            ORDER BY scope_id
        """
        return [_scope(row) for row in _rows(self._conns["case_scopes"], sql, (case_id,))]

    def deliveries_for_scopes(self, scope_ids: Iterable[str]) -> list[DeliveryRecord]:
        ids = list(scope_ids)
        if not ids:
            return []
        sql = f"""
            SELECT delivery_id, scope_id, delivery_date, impressions, clicks,
                   interactions, video_starts, spend_usd, ad_id
            FROM delivery_report
            WHERE scope_id IN ({_placeholders(len(ids))})
            ORDER BY delivery_id
        """
        return [_delivery(row) for row in _rows(self._conns["delivery_report"], sql, ids)]

    def latest_outcomes(
        self, delivery_ids: Iterable[str], *, event: str, as_of: str
    ) -> list[OutcomeSnapshot]:
        ids = list(delivery_ids)
        if not ids:
            return []
        parse_date(as_of)
        sql = f"""
            SELECT report_id, delivery_id, event, stage, count, reported_on,
                   settles_on, measurement_definition
            FROM (
                SELECT report_id, delivery_id, event, stage, count, reported_on,
                       settles_on, measurement_definition,
                       ROW_NUMBER() OVER (
                           PARTITION BY delivery_id
                           ORDER BY reported_on DESC, report_id DESC
                       ) AS rn
                FROM outcome_reports
                WHERE stage = 'outcome'
                  AND event = ?
                  AND delivery_id IN ({_placeholders(len(ids))})
                  AND reported_on <= ?
            )
            WHERE rn = 1
            ORDER BY delivery_id
        """
        params: list[object] = [event, *ids, as_of]
        return [_outcome(row) for row in _rows(self._conns["outcome_reports"], sql, params)]

    def latest_secondary(
        self, delivery_ids: Iterable[str], *, metric: str, as_of: str
    ) -> list[SecondarySnapshot]:
        ids = list(delivery_ids)
        if not ids:
            return []
        parse_date(as_of)
        sql = f"""
            SELECT report_id, delivery_id, metric, numerator, denominator,
                   window_days, reported_on, settles_on
            FROM (
                SELECT report_id, delivery_id, metric, numerator, denominator,
                       window_days, reported_on, settles_on,
                       ROW_NUMBER() OVER (
                           PARTITION BY delivery_id
                           ORDER BY reported_on DESC, report_id DESC
                       ) AS rn
                FROM secondary_reports
                WHERE metric = ?
                  AND delivery_id IN ({_placeholders(len(ids))})
                  AND reported_on <= ?
            )
            WHERE rn = 1
            ORDER BY delivery_id
        """
        params: list[object] = [metric, *ids, as_of]
        return [_secondary(row) for row in _rows(self._conns["secondary_reports"], sql, params)]

    def latest_limits(self, scope_ids: Iterable[str], *, as_of: str) -> list[AdLimitSnapshot]:
        """Limits whose publication and effective dates are both on or before the cutoff."""
        ids = list(scope_ids)
        if not ids:
            return []
        parse_date(as_of)
        sql = f"""
            SELECT limit_id, scope_id, ad_id, max_spend_usd, remaining_capacity,
                   effective_on, reported_on, reason
            FROM (
                SELECT limit_id, scope_id, ad_id, max_spend_usd, remaining_capacity,
                       effective_on, reported_on, reason,
                       ROW_NUMBER() OVER (
                           PARTITION BY scope_id, ad_id
                           ORDER BY reported_on DESC, limit_id DESC
                       ) AS rn
                FROM ad_limits
                WHERE scope_id IN ({_placeholders(len(ids))})
                  AND reported_on <= ?
                  AND effective_on <= ?
            )
            WHERE rn = 1
            ORDER BY scope_id, ad_id
        """
        params: list[object] = [*ids, as_of, as_of]
        return [_limit(row) for row in _rows(self._conns["ad_limits"], sql, params)]

    def ads_by_id(self, ad_ids: Iterable[str]) -> list[AdRecord]:
        ids = list(ad_ids)
        if not ids:
            return []
        sql = f"""
            SELECT ad_id, campaign_id, ad_copy, cta, media_path, ad_source, brand
            FROM ads
            WHERE ad_id IN ({_placeholders(len(ids))})
            ORDER BY ad_id
        """
        return [_ad(row) for row in _rows(self._conns["ads"], sql, ids)]

    def experiments_as_of(self, delivery_ids: Iterable[str], *, as_of: str) -> list[ExperimentAssignment]:
        ids = list(delivery_ids)
        if not ids:
            return []
        parse_date(as_of)
        sql = f"""
            SELECT comparison_id, arm_id, delivery_id, assignment_method,
                   changed_element, held_fixed, reported_on
            FROM ab_tests
            WHERE delivery_id IN ({_placeholders(len(ids))})
              AND reported_on <= ?
            ORDER BY comparison_id, arm_id, delivery_id
        """
        params: list[object] = [*ids, as_of]
        return [_experiment(row) for row in _rows(self._conns["ab_tests"], sql, params)]

    def video_segments_as_of(self, delivery_ids: Iterable[str], *, as_of: str) -> list[VideoSegment]:
        ids = list(delivery_ids)
        if not ids:
            return []
        parse_date(as_of)
        sql = f"""
            SELECT segment_report_id, delivery_id, segment_start_ms, segment_end_ms,
                   playbacks_at_start, playbacks_at_end, cta_clicks, reported_on
            FROM video_segment_metrics
            WHERE delivery_id IN ({_placeholders(len(ids))})
              AND reported_on <= ?
            ORDER BY delivery_id, segment_start_ms, segment_report_id
        """
        params: list[object] = [*ids, as_of]
        return [_segment(row) for row in _rows(self._conns["video_segment_metrics"], sql, params)]

    def resolve_media(self, media_path: str) -> list[Path]:
        paths = []
        for part in media_path.splitlines():
            part = part.strip()
            if not part:
                continue
            paths.append(self.dataset_dir / part)
        return paths


def _scope(row: sqlite3.Row) -> ScopeRecord:
    return ScopeRecord(
        scope_id=row["scope_id"],
        case_id=row["case_id"],
        country=row["country"],
        region=row["region"],
        audience=row["audience"],
        platform=row["platform"],
        channel=row["channel"],
        device=row["device"],
        os=row["os"],
        language=row["language"],
        age_band=row["age_band"],
        eligible=row["eligible"],
        max_spend_usd=money(row["max_spend_usd"]),
    )


def _delivery(row: sqlite3.Row) -> DeliveryRecord:
    return DeliveryRecord(
        delivery_id=row["delivery_id"],
        scope_id=row["scope_id"],
        delivery_date=row["delivery_date"],
        impressions=row["impressions"],
        clicks=row["clicks"],
        interactions=row["interactions"],
        video_starts=row["video_starts"],
        spend_usd=Decimal(str(row["spend_usd"])),
        ad_id=row["ad_id"],
    )


def _outcome(row: sqlite3.Row) -> OutcomeSnapshot:
    return OutcomeSnapshot(
        report_id=row["report_id"],
        delivery_id=row["delivery_id"],
        event=row["event"],
        stage=row["stage"],
        count=row["count"],
        reported_on=row["reported_on"],
        settles_on=row["settles_on"],
        measurement_definition=row["measurement_definition"],
    )


def _secondary(row: sqlite3.Row) -> SecondarySnapshot:
    return SecondarySnapshot(
        report_id=row["report_id"],
        delivery_id=row["delivery_id"],
        metric=row["metric"],
        numerator=row["numerator"],
        denominator=row["denominator"],
        window_days=row["window_days"],
        reported_on=row["reported_on"],
        settles_on=row["settles_on"],
    )


def _limit(row: sqlite3.Row) -> AdLimitSnapshot:
    return AdLimitSnapshot(
        limit_id=row["limit_id"],
        scope_id=row["scope_id"],
        ad_id=row["ad_id"],
        max_spend_usd=money(row["max_spend_usd"]),
        remaining_capacity=row["remaining_capacity"],
        effective_on=row["effective_on"],
        reported_on=row["reported_on"],
        reason=row["reason"],
    )


def _ad(row: sqlite3.Row) -> AdRecord:
    paths = tuple(part.strip() for part in (row["media_path"] or "").splitlines() if part.strip())
    return AdRecord(
        ad_id=row["ad_id"],
        campaign_id=row["campaign_id"],
        ad_copy=row["ad_copy"],
        cta=row["cta"],
        media_paths=paths,
        ad_source=row["ad_source"],
        brand=row["brand"],
    )


def _experiment(row: sqlite3.Row) -> ExperimentAssignment:
    return ExperimentAssignment(
        comparison_id=row["comparison_id"],
        arm_id=row["arm_id"],
        delivery_id=row["delivery_id"],
        assignment_method=row["assignment_method"],
        changed_element=row["changed_element"],
        held_fixed=row["held_fixed"],
        reported_on=row["reported_on"],
    )


def _segment(row: sqlite3.Row) -> VideoSegment:
    return VideoSegment(
        segment_report_id=row["segment_report_id"],
        delivery_id=row["delivery_id"],
        segment_start_ms=row["segment_start_ms"],
        segment_end_ms=row["segment_end_ms"],
        playbacks_at_start=row["playbacks_at_start"],
        playbacks_at_end=row["playbacks_at_end"],
        cta_clicks=row["cta_clicks"],
        reported_on=row["reported_on"],
    )
