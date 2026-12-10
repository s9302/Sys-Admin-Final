# Cycle 2-e2: vulnerability findings by host and severity

Generated 2026-11-24 03:36 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 6542 total, in `evidence/cycle2-e2/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 13 | 530 | 1208 | 220 | 286 | 2257 | 2231 |
| lnx-app01 | 011 | 44 | 966 | 2495 | 491 | 289 | 4285 | 3272 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **57** | **1496** | **3703** | **711** | **575** | **6542** | **3272** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
