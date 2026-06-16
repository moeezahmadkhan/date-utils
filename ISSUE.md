# Bug: `days_between` is off by one and ignores reversed ranges

`src/dateutils.py::days_between` returns how many days a date range spans, but
it has two defects:

1. **Off-by-one (not inclusive).** `days_between("2026-01-01", "2026-01-01")`
   returns `0` instead of `1`, and `days_between("2026-01-01", "2026-01-10")`
   returns `9` instead of `10`. The count is documented as *inclusive* of both
   endpoints, so it should be `(end - start).days + 1`.
2. **No reversed-range guard.** `days_between("2026-01-10", "2026-01-01")`
   silently returns `-9`. A range whose end is before its start is invalid and
   should raise `ValueError`.

### Expected behaviour
- Inclusive day count: a single-day range is `1`.
- Raise `ValueError` when the end date is before the start date.
- Continue to raise `ValueError` on unparseable dates (unchanged).

`tests/test_dateutils.py` already encodes the desired behaviour; the last three
tests fail today.

### Acceptance
`pytest` is green and the public signature of `days_between` is unchanged.
