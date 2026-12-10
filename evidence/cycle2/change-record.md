<!-- BEGIN linux 20261122T015754Z -->
## Linux fleet - patch run 20261122T015754Z (cycle 2)

| Field | Value |
|---|---|
| Scope | p1p2 from `evidence/cycle2/pre/findings-ranked.csv`: lnx-app01 35 findings / 3 packages; lnx-web01 1765 findings / 20 packages |
| Order | lnx-app01 -> lnx-web01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 60 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | Spencer Smith |
| Window | Cycle 2, Sat 2026-11-21 19:00-22:00 MST |
| Start (UTC) | 2026-11-22T01:57:56Z |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycle2 |
<!-- END linux 20261122T015754Z -->
<!-- BEGIN windows 20261122T030422Z -->
## win-dc01 - patch run 20261122T030422Z (cycle 2)

| Field | Value |
|---|---|
| Scope | p1p2: 3773 findings, packages: 7-Zip 23.01 (x64 edition); Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587; Mozilla Firefox ESR (x64 en-US); PuTTY release 0.80 (64-bit) |
| Apps | 7zip, putty, firefox |
| OS updates | True (SecurityUpdates, CriticalUpdates, UpdateRollups) |
| Approver | Spencer Smith |
| Window | Cycle 2, Sat 2026-11-21 19:00-22:00 MST |
| Start (UTC) | 2026-11-22T03:04:25Z |
| Rollback plan | apps: `rollback-windows.yml -e mode=app`; OS: `-e mode=kb` (DISM remove LCU); everything: `-e mode=snapshot` to pre-patch-cycle2 |
<!-- END windows 20261122T030422Z -->
