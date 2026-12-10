<!-- BEGIN linux 20261209T190052Z -->
## Linux fleet - patch run 20261209T190052Z (cycle 4-e1)

| Field | Value |
|---|---|
| Scope | all from `evidence/cycle4-e1/pre/findings-e1.csv`: lnx-app01 3 findings / 3 packages; lnx-web01 1 findings / 1 packages |
| Order | lnx-app01 -> lnx-web01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 15 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | Spencer Smith |
| Window | emergency-2026-12-09 |
| Start (UTC) | 2026-12-09T19:00:54Z |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycle4-e1 |
<!-- END linux 20261209T190052Z -->
