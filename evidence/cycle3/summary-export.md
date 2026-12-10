# Cycle 3: vulnerability findings by host and severity

Generated 2026-12-01 06:23 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 5376 total, in `evidence/cycle3/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 19 | 605 | 1264 | 226 | 360 | 2474 | 2474 |
| lnx-app01 | 011 | 19 | 680 | 1500 | 343 | 360 | 2902 | 2582 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **38** | **1285** | **2764** | **569** | **720** | **5376** | **2582** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
