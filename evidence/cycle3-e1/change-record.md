# Emergency change 3-e1: lnx-web01 P1 findings breached 2026-11-29 (DONE)

| | |
|---|---|
| Status | **Done 2026-11-30 14:49-15:07 MST** (2026-11-30T21:49:25Z-22:06:55Z). Go-ahead: Spencer Smith in the C6 session ("do the three things", 2026-11-30 ~14:45 MST), `windows.emergency` |
| Why | 83 lnx-web01 P1 findings with a fix (php8.1, krb5, ...) from the 2026-11-27 Wazuh feed update went overdue Sun 2026-11-29 12:52 MST because Cycle 3 did not run (D54, D56). The change limits the breach; it does not undo it |
| Scope | Fresh scan 2026-11-30T21:4xZ (`pre/findings-ranked.csv`) -> `pre/findings-ranked-3e1.csv`: every lnx-web01 P1 row with a fixed version (91 rows, 20 packages: php8.1 set + libapache2-mod-php8.1, krb5 libs, binutils set, libexpat1, libpcap0.8, libtiff5, python3-oauthlib), plus lnx-app01's rows of the same packages (500 rows, 14 packages) so the canary tests them first. Run with `scope=all` on that file. Kernel P1 (no fix) not in scope: EXC-004 proposed |
| Order | lnx-app01 canary -> 15 min soak + Wazuh alert check (as 2-e2, D53) -> lnx-web01 |
| Snapshots | `pre-patch-cycle3-e1` on 621/622 (online), taken by the playbook; now the newest on both (ZFS) |
| Rollback | `rollback-linux.yml -e cycle=3-e1 -e mode=package|snapshot` |
| Lock | disk-io on proxmox4 14:48-15:09 MST |

<!-- BEGIN linux 20261130T214923Z -->
## Linux fleet - patch run 20261130T214923Z (cycle 3-e1)

| Field | Value |
|---|---|
| Scope | all from `evidence/cycle3-e1/pre/findings-ranked-3e1.csv`: lnx-app01 500 findings / 14 packages; lnx-web01 91 findings / 20 packages |
| Order | lnx-app01 -> lnx-web01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 15 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | Spencer Smith |
| Window | emergency (windows.emergency), Spencer go-ahead 2026-11-30; change 3-e1 |
| Start (UTC) | 2026-11-30T21:49:25Z |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycle3-e1 |
<!-- END linux 20261130T214923Z -->

## Result (rescan 2026-11-30T22:11:06Z, ledger label 3-e1)

- patch-linux rc=0, status completed. lnx-app01 14 upgraded, health ok before/after soak, 0 alerts >= 10; lnx-web01 20
  upgraded, health ok (HTTP 200). No reboot, kernel unchanged (5.15.0-204). wazuh-agent restarted 15:09:45 MST.
- `wait_findings_current.py`: 0 stale on both hosts after 1 min. Reconcile (--after 22:06:55Z): 0 stale, 0 false positives.
- Ledger 3-e1: **559 remediated** (lnx-web01 P1 83, P2 40, P3 34, P4 1; lnx-app01 P2 4, P3 305, P4 92), new 9, open 5,758 -> 5,208.
- Open P1 left: lnx-web01 89, all kernel 5.15.0-204 with no fix (EXC-004 proposed). No fixable P1 open. 0 KEV.
- The 83 web01 P1s were closed ~26 h after their due time: recorded as SLA misses (D56).
