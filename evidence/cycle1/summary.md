# Cycle 1: vulnerability findings by host and severity

Generated 2026-11-04 06:17 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 12161 total, in `evidence/cycle1/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 95 | 930 | 1305 | 229 | 988 | 3547 | 3543 |
| lnx-app01 | 011 | 95 | 1148 | 2117 | 362 | 994 | 4716 | 4209 |
| win-dc01 | 012 | 122 | 2745 | 1016 | 15 | 0 | 3898 | 3898 |
| **All** | | **312** | **4823** | **4438** | **606** | **1982** | **12161** | **8107** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.
