"""Measurement status from report fields that actually exist.

`confirmed`, `pending`, and `unavailable` follow the output contract and the
CHECK constraints on outcome_reports and secondary_reports:

- a published row with a numeric measure and no settle date is confirmed
- a published row with a null measure is pending (the schema requires settles_on)
- a row whose reported_on is after the cutoff is not visible
- no visible row is unavailable

`partial_window` and `projected` are not columns. This module does not infer
them from measurement prose.
"""

from __future__ import annotations

from typing import Optional


CONFIRMED = "confirmed"
PENDING = "pending"
UNAVAILABLE = "unavailable"


def status_from_measure(*, visible: bool, measure: Optional[int], settles_on: Optional[str]) -> str:
    if not visible:
        return UNAVAILABLE
    if measure is not None:
        return CONFIRMED
    if settles_on:
        return PENDING
    return UNAVAILABLE
