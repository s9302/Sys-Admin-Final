# Cycle 2: vulnerability findings by host and severity

Generated 2026-11-22 06:11 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 6405 total, in `evidence/cycle2/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 31 | 613 | 1216 | 221 | 490 | 2571 | 2567 |
| lnx-app01 | 011 | 31 | 855 | 2092 | 365 | 491 | 3834 | 3310 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **62** | **1468** | **3308** | **586** | **981** | **6405** | **3310** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.

## Cycle 2 results (post-patch rescan, 2026-11-22T06:11Z)

Approved by **Spencer Smith**. Window Sat 2026-11-21 19:00-22:00 MST. Scope P1+P2 from
`evidence/cycle2/pre/findings-ranked.csv` (see `pre/summary.md`). Every playbook completed with 0 failed tasks and
nothing was moved to a later window. All times are UTC (MST = UTC-7).

### What was patched, and timings

| Step | Start | End | Duration | Result |
|---|---|---|---:|---|
| Runner start, `pre-patch-cycle2` snapshots of 621/622 | 01:57:56 (18:57 MST) | | | the run began 3 min before the 19:00 window opened |
| lnx-app01 (canary): kernel 5.15.0-202 -> **5.15.0-204**, old ABI purged, reboot | 01:58:04 | 02:00:37 | ~3 min | health 6/6 (ssh, mariadb, smbd, wazuh-agent, SQL, SMB share) |
| Canary soak, then the Wazuh alert check (level >= 10) | 02:00:37 | 03:00:51 | 60 min | health 6/6 again; 0 alerts |
| lnx-web01: 20 packages (apache2 set, libc6/libc-bin/locales, apt, perl, libmspack0, python3-pyasn1, sosreport), kernel -> **5.15.0-204**, old ABI purged, reboot | 03:00:52 | 03:04:12 | 3 min 20 s | health green; HTTP 200 |
| `patch-linux.yml` total | 01:57:56 | 03:04:20 | 1 h 06 min | rc=0 |
| win-dc01: offline snapshot `pre-patch-cycle2`, health before | 03:04:25 | 03:06:27 | 2 min | HEALTHY at build 20348.587 |
| win-dc01 apps: 7-Zip 23.01 -> 26.06, PuTTY 0.80 -> 0.85, Firefox ESR 115.0 -> 153.7.0 | 03:06:27 | 03:08:59 | 2.5 min | ok |
| win-dc01 Windows Update: KB5122882 (2026-09 LCU), KB5131090 (2026-11 LCU), KB5128928 (.NET 2026-10), KB890830 (MSRT) | 03:08:59 | 04:55:25 | 1 h 46 min | 0 failed updates; build **20348.5870** |
| win-dc01 health after | 04:55:52 | | | HEALTHY (NTDS, DNS, Kdc, Netlogon, W32Time, WazuhSvc; dcdiag; DNS; Dept share; time 10.60.0.1) |
| `patch-windows.yml` total | 03:04:25 | 04:56:05 | 1 h 52 min | rc=0; ended 21:56 MST, inside the window |

Post-window check (05:3x): both Linux hosts on 5.15.0-204 with `is-system-running` = running, web01 HTTP 200;
win-dc01 services up, dcdiag rc=0, UBR 5870. The `pre-patch-cycle2` snapshots are kept on 621, 622 and 631 until
Spencer says to delete them. `disk-io` on proxmox4 was held 18:57-21:57 MST.

### Rescan

Wazuh agents were restarted at 05:38-05:39 (syscollector scans 05:38:27, 05:38:36, 05:39:09, all after the patch
end). `wait_findings_current.py` reported 0 stale on both Linux hosts. Credcheck ran at 05:41. `reconcile.md`: 0 stale,
0 false positives. Prioritized with feeds 2026-11-22 (offline cache, KEV 0 matches).

### Findings before -> after (P1 / P2 / P3 / P4)

| Host | Pre (2026-11-22T00:05Z) | Post (2026-11-22T06:11Z) | Total pre -> post |
|---|---|---|---:|
| lnx-app01 | 0 / 35 / 2,833 / 971 | 0 / 33 / 2,830 / 971 | 3,839 -> 3,834 |
| lnx-web01 | 723 / 1,042 / 787 / 90 | 679 / 1,025 / 777 / 90 | 2,642 -> 2,571 |
| win-dc01 | 813 / 2,960 / 615 / 11 | 0 / 0 / 0 / 0 | 4,399 -> 0 |
| **All** | 1,536 / 4,037 / 4,235 / 1,072 | 679 / 1,058 / 3,607 / 1,061 | 10,880 -> 6,405 |

Ledger (`data/ledger.csv`, snapshot `evidence/ledger/ledger-cycle2.csv`): remediated 9,523, new 5,048, still open
1,349, withdrawn 0, reopened 0; open 10,872 -> 6,397; exceptions 8 (EXC-001); overdue 915; risk 93,474 -> 43,009.
Metrics in `evidence/metrics/`.

### What did not close, and caveats

1. **Kernel (D39).** The kernel moved to 5.15.0-204, the newest in jammy-updates/-security. But Wazuh reports
   2,524 of the 2,529 kernel CVEs again against `linux-image-5.15.0-204-generic`, still with no fixed version. The
   2,529 rows on -202 count as remediated, and the -204 rows are **new** ledger keys (the package name changed), so
   they start new SLA clocks. These are the main P1/P2 left: lnx-web01 1,673, lnx-app01 19. Per D39 they are now the
   real no-fix candidates. To decide in Cycle 3: an exception or POA&M, or check Ubuntu's CVE tracker. Also needs a
   decision: should the SLA clock carry over across the package rename?
2. **Snaps.** lxd 38 and snapd 7 P1/P2 are still open, as planned (refresh held, D3). EXC-001 covers 8 of them.
3. **win-dc01 has 0 Wazuh findings.** This matches what is installed (current LCU and current app versions; credcheck
   agrees). But it should be confirmed before it is relied on:
   - The indexer's states for agent 012 dropped from 1,005 Active (04:11, mid-update) to 0, with no "Solved" alerts
     after 04:11.
   - The 05:39 agent restart produced no new vulnerability alerts in 30 min.
   - `reconcile.md` lists 7-Zip 26.06, Firefox ESR 153.7.0 and PuTTY 0.85 as coverage gaps. This is because they
     are watched apps with no Wazuh finding. No supplemental rows were added, and no NVD lookup was done for those
     versions.
   - To confirm at the Sunday review: re-check agent 012's states after its next scheduled scan, and look up these
     three app versions in NVD.
4. Nothing failed, nothing was retried, and nothing was moved to a later window.
