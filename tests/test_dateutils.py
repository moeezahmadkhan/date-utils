"""Behavioural spec for ``days_between``.

The first three tests already pass. The last three describe behaviour the
function is *supposed* to have but currently does not — they fail today and
document the bug filed in ISSUE.md.
"""

import pytest

from src.dateutils import days_between


# --- already-passing baseline -------------------------------------------------

def test_returns_int():
    assert isinstance(days_between("2026-01-01", "2026-01-05"), int)


def test_ordered_range_is_positive():
    assert days_between("2026-01-01", "2026-01-31") > 0


def test_rejects_invalid_date():
    with pytest.raises(ValueError):
        days_between("not-a-date", "2026-01-01")


# --- currently failing: the bug to fix ---------------------------------------

def test_same_day_is_one():
    # An inclusive count of a single day is 1, not 0.
    assert days_between("2026-01-01", "2026-01-01") == 1


def test_full_span_is_inclusive():
    # 2026-01-01 .. 2026-01-10 inclusive spans 10 days, not 9.
    assert days_between("2026-01-01", "2026-01-10") == 10


def test_rejects_reversed_range():
    with pytest.raises(ValueError):
        days_between("2026-01-10", "2026-01-01")
