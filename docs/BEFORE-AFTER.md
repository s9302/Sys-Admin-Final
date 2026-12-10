# Before and after: Cycle 0 vs final (2026-12-07)

Generated 2026-12-07 13:45 UTC by `scripts/before_after.py`.
Before: `evidence/ledger/ledger-cycle0.csv`. After: `evidence/ledger/ledger-cyclefinal.csv`.
Open = status open or reopened. Exceptions are counted separately and never as fixed. Risk = sum of the risk scores of open findings (`docs/PRIORITIZATION.md`).

## Summary per host

| Host | Open before | Open after | Change | KEV before | KEV after | Risk before | Risk after | Change | Exceptions after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | 15,171 | 38 | -100% | 25 | 0 | 85,068 | 260 | -100% | 2,474 |
| lnx-web01 | 14,776 | 19 | -100% | 41 | 0 | 159,756 | 248 | -100% | 2,474 |
| win-dc01 | 3,898 | 0 | -100% | 88 | 0 | 43,713 | 0 | -100% | 0 |
| **All** | 33,845 | 57 | -100% | 154 | 0 | 288,537 | 508 | -100% | 4,948 |

## Open findings by severity

| Host | Critical before | Critical after | High before | High after | Medium before | Medium after | Low before | Low after | Other before | Other after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | 430 | 3 | 4,897 | 17 | 7,139 | 14 | 872 | 2 | 1,833 | 2 |
| lnx-web01 | 497 | 2 | 4,769 | 7 | 6,784 | 7 | 911 | 1 | 1,815 | 2 |
| win-dc01 | 122 | 0 | 2,745 | 0 | 1,016 | 0 | 15 | 0 | 0 | 0 |
| All | 1,049 | 5 | 12,411 | 24 | 14,939 | 21 | 1,798 | 3 | 3,648 | 4 |

## Charts

![Open findings per host](../evidence/before-after/open_per_host.png)
![Open findings by severity](../evidence/before-after/open_by_severity.png)
![Open KEV findings per host](../evidence/before-after/kev_per_host.png)
![Total risk per host](../evidence/before-after/risk_per_host.png)

Per-cycle trends (MTTR, % within SLA, overdue, risk over time) are in `evidence/metrics/` (`docs/METRICS.md`).
