# Cycle 4-e1: vulnerability findings by host and severity

Generated 2026-12-09 19:20 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 6300 total, in `evidence/cycle4-e1/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 25 | 707 | 1502 | 297 | 594 | 3125 | 3125 |
| lnx-app01 | 011 | 26 | 727 | 1527 | 301 | 594 | 3175 | 3161 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **51** | **1434** | **3029** | **598** | **1188** | **6300** | **3161** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
