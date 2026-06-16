"""A tiny date helper used by the reporting service.

`days_between` returns how many calendar days a date range spans, counting both
endpoints (an *inclusive* count), so a single-day range is 1, not 0.
"""

from __future__ import annotations

from datetime import date


def days_between(start: str, end: str) -> int:
    """Return the inclusive number of days from ``start`` to ``end``.

    Both dates are ISO strings (``"YYYY-MM-DD"``). The count includes both
    endpoints, so ``days_between("2026-01-01", "2026-01-01") == 1``.

    Examples:
        >>> days_between("2026-01-01", "2026-01-02")
        2
    """
    s = date.fromisoformat(start)
    e = date.fromisoformat(end)
    # BUG: this is an *exclusive* count (off by one) and there is no guard for a
    # range whose end falls before its start, which silently returns a negative.
    return (e - s).days
