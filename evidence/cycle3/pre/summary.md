# pre: vulnerability findings by host and severity

Generated 2026-11-28 23:44 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 7338 total, in `evidence/cycle3/pre/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 20 | 682 | 1351 | 250 | 381 | 2684 | 2545 |
| lnx-app01 | 011 | 51 | 1071 | 2627 | 521 | 384 | 4654 | 3578 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **71** | **1753** | **3978** | **771** | **765** | **7338** | **3590** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.

## Cycle 3 scope (pre-cycle report 2026-11-28; DID NOT RUN, D54)

Wazuh was current (`wait_findings_current.py`: 0 stale on both hosts, agents restarted 2026-11-28 16:44 MST). Export rc=2
only because win-dc01 (012) has 0 findings (same as 2-e2). Reconcile: 0 stale, 0 false positives; the 3 win-dc01 coverage
gaps are the known ones checked against NVD (D-6). Feeds: KEV 2026.11.27, EPSS 2026-11-27; 0 KEV.

| | |
|---|---|
| Approved by | Spencer Smith (D-1, `evidence/cycle3/change-record.md`) for the **draft** scope |
| Window | Sat 2026-11-28 19:00-22:00 MST, **not used**: the scope below exceeded the draft and no OK came before the window |
| Ledger | `3-pre` (written 2026-11-30): new 826, withdrawn 32, open 5,758 |

| Host | Packages (`--scope all`) | Findings | Draft | New since the draft |
|---|---:|---:|---:|---|
| lnx-app01 | 209 | 4,654 | ~179 | krb5 libs, binutils (+5), libexpat1, libdw1/libelf1, libpcap0.8, libdav1d5, libheif1 (fix is ESM-only, no public fix), python3-jwt, python3-oauthlib; kernel and lxd are listed but handled by the kernel metas / snap removal |
| lnx-web01 | 34 | 2,684 | ~12 | php8.1 (+cli, common, opcache, readline, libapache2-mod-php8.1), krb5 libs, libexpat1, libdw1/libelf1, libpcap0.8, python3-jwt/oauthlib |
| win-dc01 | - | 0 | 0 | not in scope (0 findings) |

New rows (826): 558 kernel 5.15.0-204 with no fix (web01 89 P1), 268 with a fix (web01 83 P1, due 2026-11-29 12:52 MST).
Snap removal on lnx-app01 (D-2) was planned after the apt run. Newest kernel in jammy-updates/-security: still 5.15.0-204.
