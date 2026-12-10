# pre: vulnerability findings by host and severity

Generated 2026-11-30 21:49 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 7545 total, in `evidence/cycle3-e1/pre/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 20 | 690 | 1419 | 275 | 381 | 2785 | 2566 |
| lnx-app01 | 011 | 51 | 1079 | 2695 | 551 | 384 | 4760 | 3600 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **71** | **1769** | **4114** | **826** | **765** | **7545** | **3612** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
