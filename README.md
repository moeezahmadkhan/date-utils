# date-utils

A tiny date helper (`days_between`) used as a target repo for the **Relay**
self-healing PR pipeline demo. It ships with a deliberate bug and a failing test
suite (see `ISSUE.md`); Relay's agents triage the issue, fix the code, review
it, run a security/QA gate, and open a human-approved PR.

```bash
python -m pytest -q     # 3 passing, 3 failing until the bug is fixed
```
