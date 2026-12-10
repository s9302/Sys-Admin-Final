# Cycle 2-e1: vulnerability findings by host and severity

Generated 2026-11-24 02:15 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 5746 total, in `evidence/cycle2-e1/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 13 | 531 | 1174 | 220 | 286 | 2224 | 2220 |
| lnx-app01 | 011 | 27 | 781 | 2061 | 366 | 287 | 3522 | 2998 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **40** | **1312** | **3235** | **586** | **573** | **5746** | **2998** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.
