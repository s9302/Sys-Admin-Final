# Emergency change 2-e1: snap removal on lnx-web01 (decision D-3)

- **Approved by:** Spencer Smith, Mon 2026-11-23 ~19:00 MST, under `policy.yml windows.emergency`. Remedy chosen by
  Spencer: remove all snaps (D-2 decided as "remove" for lnx-web01; lnx-app01 waits for Cycle 3 on Nov 28).
- **Why:** lxd 16 P1 + snapd 5 P1 on lnx-web01, overdue since 2026-11-05. lxd unused (daemon inactive, no containers,
  group lxd empty). The lab can't reach the snap store, so a refresh was not possible without a firewall change.
- **Lock:** disk-io on proxmox4, 18:59 MST until the end of this change.
- **Snapshot:** `pre-emerg-snaps1` on VM 622 (online, 2026-11-24T01:59Z). Note (ZFS): it is now the newest snapshot on
  622, so rolling back to `pre-patch-cycle2` first means deleting it.
- **Run:** `playbooks/emergency-snap-remove.yml -e target=lnx-web01 -e cycle=2-e1 -e snapshot=pre-emerg-snaps1`,
  2026-11-24T02:00Z, rc=0 (failed=0). `snap remove --purge` lxd, core20, snapd. deb snapd 2.78 stays, snapd.socket
  active. Health before and after: apache2, wazuh-agent active, HTTP 200 via 10.2.126.60. Evidence:
  `patch-run-emerg-*.json`, `lnx-web01-snaps-emerg-*.txt`.
- **Rescan:** wazuh-agent restarted on web01 at 02:02Z; lxd/snapd states gone from the indexer at 02:03Z.
  `wait_findings_current` 0 stale on both hosts (02:14Z); credcheck; reconcile ok (35 not_checked = the removed snaps);
  prioritize with feeds 2026-11-24 (fresh download; 16 new CVEs had no cached EPSS).
- **Ledger (cycle label 2-e1):** remediated 35 (all lnx-web01 lxd 29 incl. EXC-001's 4, snapd 6; 21 of them P1),
  new 32, withdrawn 656 (kernel -204 CVEs Wazuh stopped reporting after a feed update, package unchanged per
  credcheck: web01 328 / app01 328, of which 147 were EXC-002 rows), open 6,397 -> 4,197, exceptions 1,549.
  Overdue 915 -> 884.
- **Metrics:** run with explicit cycle order (0, 1, 2-pre, 2, 2-e1). The default order put 2-e1 before 2-pre.
- **Left:** lnx-app01 lxd 21 / snapd 6 (Cycle 3, POAM-001). EXC-001 now only covers app01's 4 lxd rows.
