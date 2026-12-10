# C6 demo script (10-15 minutes)

Recorded in Week 15. Run from ansible-ctl01 as c6admin in `/opt/c6` unless noted. `A=sudo -u svc-ansible`.
**Before recording:** snapshot `demo-start` on 621/622/631 (step 0) so the live patch and rollback can be undone, and
run the rehearsal (last section).

## 0. Stage (not recorded, ~10 min)

```bash
# on proxmox4: take the disk-io lock and log it in /srv/homelab-coord/CHANGELOG.md
sudo /srv/homelab-coord/lock.sh take disk-io "C6 demo recording"
# on ansible-ctl01
cd /opt/c6
sudo -u svc-ansible ansible-playbook playbooks/pve-snapshot.yml -e target=lnx-app01:lnx-web01 -e snap_name=demo-start
sudo -u svc-ansible ansible-playbook playbooks/pve-snapshot.yml -e target=win-dc01 -e snap_name=demo-start -e snap_offline=true
```

The demo patch needs findings in scope on lnx-app01. After Cycle 4 and the ImageMagick removal nothing patchable is left,
so jq and unzip are re-injected on lnx-app01 on Mon 2026-12-07 after the final rescan (D58, Spencer approved). Their
findings are in `evidence/demo/findings-ranked.csv`; check with `grep -c lnx-app01 evidence/demo/findings-ranked.csv`.
Take `demo-start` after the injection, so rolling back to it restores the injected state.

## 1. Topology and isolation (2 min)

- Show the diagram in `README.md` (vmbr60, lab-gw01, five VMs) and the Proxmox pool `c6-lab`.
- Firewall suite (on proxmox4, throwaway netns): `sudo /root/c6-build/phase1/30-verify-lab-gw01.proxmox4.sh`
  (expect 30/30), or show `evidence/audit-20261120/fw-suite-2026-11-20-proxmox4-fix.log`.
- Exposure: `cat evidence/inventory/exposure-nmap.txt` (only 80 -> lnx-web01, and 22).
- Least privilege: `sudo -u svc-ansible /opt/c6-venv/bin/python scripts/test_reader_scope.py` (indexer user sees
  agents 010-012 only).

## 2. Ranked findings: same CVE, different priority (2 min)

```bash
grep -E 'CVE-2023-36664,ghostscript,' evidence/injections/findings-ranked.csv | cut -d, -f1,3,4,8,16,17,26,27
sed -n 1,40p evidence/injections/ranked.md
```
Point out: CVSS 7.8 on both hosts; lnx-web01 is High criticality and Exposed (x1.5, x1.3) -> risk 16.2 = **P1**;
lnx-app01 Low/Internal -> 8.8 = **P3**. KEV forces P1 (WinRAR CVE-2023-38831). Formula: `docs/PRIORITIZATION.md`.

## 3. Live canary patch with its health gate (3 min)

```bash
A="sudo -u svc-ansible"
$A ansible-playbook playbooks/patch-linux.yml -e cycle=demo -e scope=all -e patch_hosts=lnx-app01 \
   -e findings_csv=evidence/demo/findings-demo-patch.csv -e soak_minutes=1 -e evidence_dir=evidence/demo
```
`findings-demo-patch.csv` is `evidence/demo/findings-ranked.csv` cut to the 31 lnx-app01 jq/libjq1/unzip rows (D58),
so the scope is exactly jq, libjq1, unzip (no kernel, no reboot). **Do not use findings-ranked.csv here:** the jq rows
are P3/P4, so the default scope p1p2 would pick only the kernel and install 5.15.0-208 with a reboot (fixed 2026-12-09).
Show: `pre-patch-cycledemo` snapshot, the scoped package list, the health checks (mariadb, smbd, SQL query, SMB share,
wazuh-agent), and the soak/alert check. Then the gate failing on purpose (own evidence dir, so it does not overwrite
the step-3 pre-patch manifest that step 4 rolls back to):
```bash
$A ansible-playbook playbooks/patch-linux.yml -e cycle=demo2 -e scope=all -e patch_hosts=lnx-app01 \
   -e findings_csv=evidence/demo/findings-demo-patch.csv -e test_hook=stop_smbd -e soak_minutes=0 -e evidence_dir=evidence/demo2
```
The canary health check fails (smbd stopped) and the run stops there; with more hosts, later waves would never start
(`serial: 1`, `max_fail_percentage: 0`). lnx-web01 is not in this run: it has no findings in the demo file.

## 4. Rollback (2 min)

```bash
$A ansible-playbook playbooks/rollback-linux.yml -e cycle=demo -e mode=package -e rollback_hosts=lnx-app01 -e evidence_dir=evidence/demo
```
`evidence_dir` must be where step 3 wrote `lnx-app01-dpkg-pre.txt` (it only exists after step 3 ran for real, which is
why the `--check` rehearsal could not pass this step). Show jq/libjq1/unzip going back to the injected versions, smbd
started again (stopped by the step-3 gate demo), the manifest matching, and the health checks passing. Mention the measured timings from
`evidence/rollback-tests/linux.md` and `windows.md` (Windows: app 57 s, KB ~21 min, snapshot 101 s).

## 5. An exception and its POA&M (1.5 min)

```bash
sed -n '/^# EXC-005/,$p' exceptions/EXC-005.md | head -40   # active renewal; history in EXC-002/003/004
grep '^| POAM-002' docs/POAM.md
$A /opt/c6-venv/bin/python -I scripts/apply_exception.py --dry-run
```
Point out: requester and approver are different people, max 14 days, compensating control with verification, and
exception rows are never counted as remediated.

## 6. Metrics charts (2 min)

Open `evidence/metrics/open_by_severity.png`, `mttr_hours.png`, `within_sla_pct.png`, `open_overdue.png`,
`total_risk.png` (or `metrics.xlsx`). Show one daily report: `evidence/sla-watch/<date>.md`.

## 7. Before and after (1.5 min)

Open `docs/BEFORE-AFTER.md` and `evidence/before-after/*.png`: Cycle 0 vs final, open findings, KEV count and total
risk per host.

## 8. Restore after recording (not recorded)

```bash
# vmpool is ZFS: PVE only rolls back to the NEWEST snapshot. Steps 3 took pre-patch-cycledemo and
# pre-patch-cycledemo2 on lnx-app01 after demo-start, so delete those two first:
$A ansible-playbook playbooks/pve-snapshot.yml -e target=lnx-app01 -e snap_name=pre-patch-cycledemo2 -e snap_state=absent
$A ansible-playbook playbooks/pve-snapshot.yml -e target=lnx-app01 -e snap_name=pre-patch-cycledemo -e snap_state=absent
# then roll back to demo-start (now the newest snapshot on each VM), delete it and release the lock
$A ansible-playbook playbooks/pve-snapshot.yml -e target=lnx-app01:lnx-web01:win-dc01 -e snap_name=demo-start -e snap_state=rollback
# start the VMs again (Proxmox), restart the Wazuh agents, then:
$A ansible-playbook playbooks/pve-snapshot.yml -e target=lnx-app01:lnx-web01:win-dc01 -e snap_name=demo-start -e snap_state=absent
sudo /srv/homelab-coord/lock.sh release disk-io   # on proxmox4, and log it
```
Demo runs are tagged `cycle=demo*`. Do not run `update_ledger.py` for them (they are not program cycles).

## Rehearsal

Dry-run every recorded command with `--check` (playbooks) or read-only (scripts) and keep the log in `evidence/demo/`.
First rehearsal: `evidence/demo/rehearsal-20261123.log` (before Cycle 4, so step 3 used the Cycle 2 ranked file).
