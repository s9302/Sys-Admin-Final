# injections: vulnerability findings by host and severity

Generated 2026-11-24 02:38 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 6745 total, in `evidence/injections/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 28 | 590 | 1314 | 228 | 288 | 2448 | 2354 |
| lnx-app01 | 011 | 44 | 969 | 2498 | 491 | 289 | 4291 | 3274 |
| win-dc01 | 012 | 0 | 5 | 1 | 0 | 0 | 6 | 6 |
| **All** | | **72** | **1564** | **3813** | **719** | **577** | **6745** | **3299** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.
