# pre-run: vulnerability findings by host and severity

Generated 2026-12-01 05:15 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 6788 total, in `evidence/cycle3/pre-run/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 19 | 605 | 1306 | 237 | 361 | 2528 | 2500 |
| lnx-app01 | 011 | 50 | 999 | 2412 | 437 | 362 | 4260 | 3446 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **69** | **1604** | **3718** | **674** | **723** | **6788** | **3446** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
