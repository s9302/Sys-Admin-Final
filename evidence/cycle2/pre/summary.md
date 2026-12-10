# pre: vulnerability findings by host and severity

Generated 2026-11-22 00:05 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 10880 total, in `evidence/cycle2/pre/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 32 | 656 | 1237 | 227 | 490 | 2642 | 2594 |
| lnx-app01 | 011 | 32 | 856 | 2095 | 365 | 491 | 3839 | 3315 |
| win-dc01 | 012 | 201 | 3030 | 1150 | 18 | 0 | 4399 | 4399 |
| **All** | | **265** | **4542** | **4482** | **610** | **981** | **10880** | **7723** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

## Cycle 2 scope (pre-cycle report, redone 2026-11-22T00:05Z)

Redone after the W6 Windows rollback test (2026-11-20) so the scope reflects win-dc01 after its revert. Wazuh was
checked as current first: Linux with `wait_findings_current.py` against fresh dpkg manifests (0 stale on both hosts),
win-dc01 against its installed state (build 20348.587, 7-Zip 23.01, PuTTY 0.80, Firefox ESR 115.0; credcheck +
`reconcile.md`: 0 stale, 0 false positives, 0 coverage gaps). Compared with the 2026-11-20 report: same 10,880
findings, same keys; 2 lnx-app01 findings moved P3 -> P2 with the newer feeds (KEV 2026.11.20, EPSS 2026-11-21).

| | |
|---|---|
| Approved by | **Spencer Smith**, 2026-11-20 13:30 MST (CHANGELOG on proxmox4) |
| Window | Sat 2026-11-21 19:00-22:00 MST (`config/policy.yml` windows.standard) |
| Order | lnx-app01 (canary) -> 60 min soak -> lnx-web01 -> win-dc01 |
| Scope | P1 + P2 (`patch_scope.py --scope p1p2`) |

| Host | P1 | P2 | Packages in scope | What the patch run does |
|---|---:|---:|---|---|
| lnx-app01 | 0 | 35 | linux-image-5.15.0-202-generic (21 findings); lxd (13), snapd (1) are snaps | kernel metas to **5.15.0-204** from jammy-updates/-security (D39), old ABI purged, reboot |
| lnx-web01 | 723 | 1,042 | apache2 (+bin, data, utils), apt, apt-utils, libapt-pkg6.0, libc-bin, libc6, locales, libmspack0, perl, perl-base, perl-modules-5.34, libperl5.34, python3-pyasn1, sosreport, linux-image-5.15.0-202-generic (1,678 findings); lxd (25), snapd (6) are snaps | apt upgrade of those packages, kernel to **5.15.0-204**, old ABI purged, reboot |
| win-dc01 | 813 | 2,960 | Windows Server 2022 build 20348.587, 7-Zip 23.01, PuTTY 0.80, Firefox ESR 115.0 | offline snapshot `pre-patch-cycle2`; 7-Zip 26.06, PuTTY 0.85, Firefox ESR 153.7.0; Windows Update Security/Critical/Rollups (in the W6 test: 2026-09 + 2026-11 LCU, build 20348.5870, ~1 h 50 min) |

**Out of reach for Cycle 2 (snaps):** `patch-linux.yml` patches apt only, and snap refreshes are held on purpose (D3).
So 45 P1/P2 snap findings stay open after the cycle: lxd 38 (lnx-web01 25, lnx-app01 13) and snapd 7 (lnx-web01 6,
lnx-app01 1). EXC-001 covers only 8 of the lxd findings (4 CVEs per host); the other 30 lxd and all 7 snapd findings
have no exception. Same as on 2026-11-20. To settle with the POAM-001 remedy in Cycle 3 (2026-11-28), when
EXC-001 should be widened or the snaps refreshed or removed.

Ledger: `update_ledger.py --cycle 2-pre` (rescan 2026-11-22T00:05Z): new 0, still open 10,872, exception 8,
remediated 0, withdrawn 0. Overdue 9,199 (SLA clock from program_start 2026-11-03T23:47Z, D31).
