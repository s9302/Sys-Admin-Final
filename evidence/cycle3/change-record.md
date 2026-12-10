# Cycle 3 change record

| | |
|---|---|
| Approver | **Spencer Smith**, 2026-11-23 ~19:20 MST (decision D-1, `pre/decisions-20261123.md`) |
| Window | Sat 2026-11-28 19:00-22:00 MST (2026-11-29 02:00-05:00 UTC), standard window |
| Scope (approved) | Linux: `scope=all` on lnx-app01 (canary) then lnx-web01, from the Nov 28 pre-cycle `findings-ranked.csv`. Snap removal on lnx-app01 (D-2) after the apt run. win-dc01: `patch-windows.yml` only if WinRAR (or another app/OS finding) is still open after the KEV emergency window. Out of scope: kernel no-fix rows (EXC-002), anything held (mariadb, samba, openssh, sudo, wazuh-agent) |
| Pre-cycle report | Sat 2026-11-28 ~17:00 MST: restart agents -> wait_findings_current -> export -> credcheck -> reconcile -> prioritize -> update_ledger `3-pre` -> metrics; post the final package list |
| Snapshots | `pre-patch-cycle3` on 621/622 (online) and 631 (offline, only if Windows is patched). Before that, decide whether to delete `pre-inject-cycle3` / `pre-emerg-snaps1` (ZFS rolls back to the newest snapshot only) |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch dpkg manifest) or `-e mode=snapshot`; Windows `rollback-windows.yml -e mode=app|kb|snapshot` |
| Lock | `disk-io` on proxmox4 for the window |
| Start / end | **Not run in the window (D54).** Ran Mon 2026-11-30 on Spencer's go-ahead: disk-io 22:15 MST; patch-linux 2026-12-01T05:15:55Z-06:21:24Z (22:15-23:21 MST); snap removal on lnx-app01 06:21:46Z-~06:22Z; disk-io released 23:22 MST. Rescan 06:23:55Z. The breached web01 P1s were handled earlier the same day by emergency change 3-e1 (`evidence/cycle3-e1/`) |
<!-- BEGIN linux 20261201T051553Z -->
## Linux fleet - patch run 20261201T051553Z (cycle 3)

| Field | Value |
|---|---|
| Scope | all from `evidence/cycle3/pre-run/findings-ranked.csv`: lnx-app01 4260 findings / 195 packages; lnx-web01 2528 findings / 21 packages |
| Order | lnx-app01 -> lnx-web01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 60 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | Spencer Smith |
| Window | Cycle 3 delayed from Sat 2026-11-28 (D54); run Mon 2026-11-30 22:15 MST on Spencer go-ahead |
| Start (UTC) | 2026-12-01T05:15:55Z |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycle3 |
<!-- END linux 20261201T051553Z -->

## Snap removal (D-2)

`emergency-snap-remove.yml -e target=lnx-app01 -e cycle=3 -e snapshot=pre-patch-cycle3`, rc=0, run record `patch-run-emerg-20261201T062146Z.json`: lxd, core20, snapd snaps removed; deb snapd 2.78 stays. EXC-001 closed.

## Result

See `summary.md`.
