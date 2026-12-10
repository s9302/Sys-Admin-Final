# Cycle 4 change record (reference run)

| | |
|---|---|
| Status | **Approved, scheduled.** Spencer Smith, 2026-11-30 ~22:14 MST in the C6 session ("set up cycle four"). Agent jobs scheduled in the spencer-claude tmux session "claude" on VM 101 (session-only) |
| Approver | **Spencer Smith** (approver_rule: the teammate who did not request; no requester other than the standing program) |
| Window | Sat 2026-12-05 19:00-22:00 MST (`config/policy.yml` windows.standard) = 2026-12-06T02:00-05:00Z |
| Scope | Linux `patch-linux.yml -e cycle=4 -e scope=all` on the 4-pre ranking (lnx-app01 canary, 60 min soak, then lnx-web01). win-dc01 only if it has open findings at 4-pre and Linux ends before 21:00 MST |
| Scope rule | scope=all **as found on the day** is approved, including packages new since this record, provided every fix is in the public jammy-updates/-security archive (ESM-only fixes stay open). The agent stops and asks only if a step fails, a package would be removed, a held package (mariadb-*, samba*, openssh-*, sudo, wazuh-agent) would change, a host exceeds 300 packages, or win-dc01 needs an OS update. Lesson from D54 (Cycle 3 stalled waiting for an OK on a grown scope) |
| Kernel | If a kernel newer than 5.15.0-204 is published by then, scope=all installs it (reboot, old ABI purged) and EXC-002/003/004 rows become fixable (POAM-002) |
| Snapshots | `pre-patch-cycle4` on 621/622 (online), taken by the playbook; kept until Spencer says |
| Rollback | `rollback-linux.yml -e cycle=4 -e mode=package|snapshot` |
| Lock | disk-io on proxmox4 for the window |
| Schedule (MST) | Sat 10:07 readiness (read-only) -> 16:43 pre-cycle report (ledger 4-pre) -> 18:53 window (no playbook before 19:00:00) -> 22:37 rescan, ledger 4, summary |
| Start / end | disk-io 2026-12-05 18:53-20:04 MST; patch-linux 19:00:13-20:02:42 MST (2026-12-06T02:00:13Z-03:02:42Z); ImageMagick purge 20:04:04-20:04:20 MST (03:04:04Z-03:04:20Z); rescan 2026-12-06T07:09:23Z (ledger 4). Result: rc=0 both, nothing failed (summary.md) |

## Starting point (after Cycle 3, ledger `3`)

Open 3,800 (lnx-app01 0/11/2,096/780, lnx-web01 89/77/659/88, win-dc01 0). Of these:
- 3,372 kernel 5.15.0-204 rows with no fix (EXC-004 proposed). Nothing to patch unless a new kernel is published.
- 428 lnx-app01 rows whose fixes are ESM-only (ImageMagick from W8, libde265-0, libheif1, libaom3). `scope=all` cannot fix them.
- So a plain scope=all Cycle 4 only patches what Wazuh adds this week, plus a new kernel if one ships.

## Decisions (by Fri 2026-12-04)

1. **Remove ImageMagick from lnx-app01 in Cycle 4: APPROVED** by Spencer Smith, 2026-12-01 ~12:50 MST ("a yes to remove imagemagick").
   - Why: W8 injected it; its fixes are ESM-only (Ubuntu Pro), so `scope=all` can never close them. Removing it restores the baseline.
   - Exactly these 11 packages are purged, no autoremove: imagemagick, imagemagick-6.q16, imagemagick-6-common, libmagickcore-6.q16-6, libmagickwand-6.q16-6, and the libraries only they used: libheif1, liblqr-1-0, libfftw3-double3, libltdl7, libx265-199, hicolor-icon-theme. ghostscript stays.
   - Closes about 410 open rows (5 ImageMagick packages x 80, libheif1 10), including the 5 overdue P2. libde265-0 (14) and libaom3 (4) stay open: other packages still use them, and their fixes are ESM-only.
   - How: `playbooks/remove-apt-packages.yml -e target=lnx-app01 -e cycle=4 -e snapshot=pre-patch-cycle4`, in the window right after `patch-linux.yml`, so the pre-patch-cycle4 snapshot covers it. Rollback: `rollback-linux.yml -e cycle=4 -e mode=snapshot` (lnx-app01), or reinstall the packages.
   - The playbook simulates first and stops if apt would remove anything outside the list or touch a held package. Dry run 2026-12-01 ~13:05 MST: would purge exactly the 11. Guard test (a list of only libltdl7) failed as designed.
   - This removal is the only one approved. The scope rule still stops on any other removal.
2. **EXC-004: APPROVED** by Ryan Rushton 2026-12-01 12:54 MST (CHANGELOG via rustic-claude; 63a3eab), applied to the ledger 2026-12-02 (ff81cca): it would cover the 89 breached web01 kernel P1 and the other no-fix kernel rows until 2026-12-07.
<!-- BEGIN linux 20261206T020011Z -->
## Linux fleet - patch run 20261206T020011Z (cycle 4)

| Field | Value |
|---|---|
| Scope | all from `evidence/cycle4/pre/findings-ranked-nokernel.csv`: lnx-app01 663 findings / 23 packages; lnx-web01 60 findings / 13 packages |
| Order | lnx-app01 -> lnx-web01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 60 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | Spencer Smith |
| Window | Cycle 4, Sat 2026-12-05 19:00-22:00 MST |
| Start (UTC) | 2026-12-06T02:00:13Z |
| End (UTC) | 2026-12-06T03:02:42Z, rc=0, failed=0 (then ImageMagick purge 03:04:04Z-03:04:20Z, rc=0) |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycle4 |
<!-- END linux 20261206T020011Z -->
