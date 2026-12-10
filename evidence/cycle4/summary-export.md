# Cycle 4: vulnerability findings by host and severity

Generated 2026-12-06 07:09 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 5005 total, in `evidence/cycle4/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 21 | 612 | 1277 | 227 | 356 | 2493 | 2493 |
| lnx-app01 | 011 | 22 | 622 | 1284 | 228 | 356 | 2512 | 2512 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **43** | **1234** | **2561** | **455** | **712** | **5005** | **2512** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
