# Cycle 0 baseline: vulnerability findings by host and severity

Generated 2026-11-03 23:47 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 33845 total, in `evidence/cycle0/findings-raw.csv`. 10 duplicate document(s) merged, earliest detection kept.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 497 | 4769 | 6784 | 911 | 1815 | 14776 | 12191 |
| lnx-app01 | 011 | 430 | 4897 | 7139 | 872 | 1833 | 15171 | 12551 |
| win-dc01 | 012 | 122 | 2745 | 1016 | 15 | 0 | 3898 | 3898 |
| **All** | | **1049** | **12411** | **14939** | **1798** | **3648** | **33845** | **16583** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

Known gap: Firefox ESR 115.0 on win-dc01 is inventoried but has 0 CVE matches; treat it as unscanned. See detection-gaps.md.
