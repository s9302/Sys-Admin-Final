# demo: vulnerability findings by host and severity

Generated 2026-12-07 13:48 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 5036 total, in `evidence/demo/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 21 | 612 | 1277 | 227 | 356 | 2493 | 2493 |
| lnx-app01 | 011 | 22 | 632 | 1302 | 231 | 356 | 2543 | 2529 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **43** | **1244** | **2579** | **458** | **712** | **5036** | **2529** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
