# Emergency change 2-e2: KEV and P1 findings from the W8 injection (DONE)

| | |
|---|---|
| Status | **Done 2026-11-23 20:14-20:37 MST.** Prepared and check-run ~20:40 MST the same evening; go-ahead from Spencer Smith (`windows.emergency`) |
| Deadline | First P1 due **2026-11-26T02:36:54Z = Tue 2026-11-25 19:36 MST** (WinRAR); the whole set is due by Wed 2026-11-25 19:37 MST. Run it **Tue 2026-11-25 before ~17:00 MST** so the rescan finishes in time |
| Why emergency | 7 KEV P1 (WinRAR CVE-2023-38831, CVE-2025-8088, CVE-2025-6218; libwebp CVE-2023-4863 on both Linux hosts) plus web01's other P1s from the injection, all due before the Sat 2026-11-28 window. W8 step 6 of the brief asks for exactly this |
| Scope | **P1 only** (`pre/findings-ranked-p1.csv`, regenerate on the day, see step 1). Check run on 2026-11-23: lnx-app01 libwebp7, libwebpdemux2, libwebpmux3; lnx-web01 ghostscript, libgs9, libgs9-common, libcups2, libjbig0, libjbig2dec0, libopenjp2-7, libtiff5, libwebp7, libgstreamer1.0-0 (the -204 kernel is listed but has no newer version, so it's a no-op); win-dc01 WinRAR 6.22 -> 7.23. No Windows OS update |
| Installer | WinRAR 7.23 x64 from rarlab.com (latest stable; 7.30 is beta), sha256 `8ff0daf3...ce7b`, Authenticode checked on the target by `patch-windows.yml`. NVD (checked 2026-11-23): every WinRAR CVE through 2026-11-24 is fixed at or before 7.23, including CVE-2026-14191 (fixed in 7.23) |
| Snapshots | `pre-patch-cycle2-e2` on 621/622 (online) and 631 (offline), taken by the playbooks |
| Rollback | Linux: `rollback-linux.yml -e cycle=2-e2 -e mode=package|snapshot`. Windows: `rollback-windows.yml -e cycle=2-e2 -e mode=snapshot` (app mode doesn't know WinRAR, D51) |
| Check runs | `evidence/check-runs/patch-linux-check-2-e2.log` (failed=0), `evidence/check-runs/patch-windows-check-2-e2.log` (failed=0; would install winrar 7.23) |
| Approver | **Spencer Smith**, 2026-11-23 ~21:00 MST in the C6 session |
| Start / end | disk-io taken 20:14 MST. Linux 03:14:29-03:31:15Z, Windows 03:31:44-03:34:44Z (UTC, 2026-11-24). Rescan 03:36:45Z |

## Run (as c6admin on ansible-ctl01, after taking `disk-io` on proxmox4 and logging it)

```bash
cd /opt/c6; A="sudo -u svc-ansible"; E=evidence/cycle2-e2
# 1. fresh scope: rescan export + rank, keep P1 rows only
$A /opt/c6-venv/bin/python -I scripts/export_findings.py --csv $E/pre/findings-raw.csv --summary $E/pre/summary.md
$A /opt/c6-venv/bin/python -I scripts/prioritize.py --findings $E/pre/findings-raw.csv --out-dir $E/pre
$A /opt/c6-venv/bin/python -I -c "import pandas as pd; R=pd.read_csv('$E/pre/findings-ranked.csv',dtype=str,keep_default_na=False); R[R.priority=='P1'].to_csv('$E/pre/findings-ranked-p1.csv',index=False)"
# 2. Linux: canary (app01) first, short soak (emergency), then web01
$A ansible-playbook playbooks/patch-linux.yml -e cycle=2-e2 -e findings_csv=$E/pre/findings-ranked-p1.csv -e soak_minutes=15 | tee /tmp/c6-2e2-linux.log
# 3. Windows: WinRAR only, no OS updates
$A ansible-playbook playbooks/patch-windows.yml -e cycle=2-e2 -e findings_csv=$E/pre/findings-ranked-p1.csv -e os_updates=false -e approver="<name>" | tee /tmp/c6-2e2-windows.log
# 4. rescan and ledger (label 2-e2), as after every cycle
#    restart agents -> wait_findings_current (dpkg manifests) -> credcheck -e evidence_dir=$E -> export -> reconcile --after <end>
#    -> prioritize -> update_ledger --cycle 2-e2 --patch-run $E/patch-run-*.json (both) --credcheck-dir $E -> metrics (explicit order, D47)
```
<!-- BEGIN linux 20261124T031427Z -->
## Linux fleet - patch run 20261124T031427Z (cycle 2-e2)

| Field | Value |
|---|---|
| Scope | p1p2 from `evidence/cycle2-e2/pre/findings-ranked-p1.csv`: lnx-app01 3 findings / 3 packages; lnx-web01 666 findings / 11 packages |
| Order | lnx-app01 -> lnx-web01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 15 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | not recorded |
| Window | standard: Saturday 19:00-22:00 America/Denver |
| Start (UTC) | 2026-11-24T03:14:29Z |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycle2-e2 |
<!-- END linux 20261124T031427Z -->
<!-- BEGIN windows 20261124T033142Z -->
## win-dc01 - patch run 20261124T033142Z (cycle 2-e2)

| Field | Value |
|---|---|
| Scope | p1p2: 4 findings, packages: WinRAR 6.22 (64-bit) |
| Apps | winrar |
| OS updates | False (SecurityUpdates, CriticalUpdates, UpdateRollups) |
| Approver | Spencer |
| Window | standard: Saturday 19:00-22:00 America/Denver |
| Start (UTC) | 2026-11-24T03:31:44Z |
| Rollback plan | apps: `rollback-windows.yml -e mode=app`; OS: `-e mode=kb` (DISM remove LCU); everything: `-e mode=snapshot` to pre-patch-cycle2-e2 |
<!-- END windows 20261124T033142Z -->

## Result (rescan 2026-11-24T03:36:45Z, ledger label 2-e2)

| Host | What changed | Health |
|---|---|---|
| lnx-app01 (canary) | libwebp7, libwebpdemux2, libwebpmux3 -> 1.2.2-2ubuntu0.22.04.2 | green; 15 min soak, 0 Wazuh alerts >= level 10 |
| lnx-web01 | ghostscript, libgs9, libgs9-common -> 9.55.0~dfsg1-0ubuntu5.15; libtiff5 4.3.0-6ubuntu0.13; libcups2 2.4.1op1-1ubuntu4.21; libopenjp2-7 2.4.0-6ubuntu0.5; libjbig0 2.1-3.1ubuntu0.22.04.1; libjbig2dec0 0.19-3ubuntu0.1; libwebp7 1.2.2-2ubuntu0.22.04.2; libgstreamer1.0-0 1.20.3-0ubuntu1.2 | green, HTTP 200 |
| win-dc01 | WinRAR 6.22 -> **7.23** (SYSTEM-task install, D51); no OS update | HEALTHY before and after (build 20348.5870) |

- Ledger: **203 remediated** (P1 99, P2 72, P3 30, P4 2), **all 7 KEV closed** (CVE-2023-4863 x4, CVE-2023-38831,
  CVE-2025-6218, CVE-2025-8088), 0 new, 0 reopened. Within SLA: 203 of 203. MTTR for this change: 1.0 h
  (from the W8 rescan). Open 5,196 -> 4,950; KEV open 7 -> 0; risk 29,130 -> 26,026.
- No open P1 is due before the Sat 2026-11-28 window. win-dc01 has 0 Wazuh findings again.
- Deviation D53: canary soak 15 min instead of 60 (emergency window), recorded below in docs/DEVIATIONS.md.
- Snapshots `pre-patch-cycle2-e2` on 621/622/631 (631 offline) are now the newest on each VM.
