<!-- BEGIN linux 20261209T185029Z -->
## Linux fleet - patch run 20261209T185029Z (cycle demo2)

| Field | Value |
|---|---|
| Scope | all from `evidence/demo/findings-demo-patch.csv`: lnx-app01 31 findings / 3 packages |
| Order | lnx-app01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 0 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | not recorded |
| Window | standard: Saturday 19:00-22:00 America/Denver |
| Start (UTC) | 2026-12-09T18:50:31Z |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycledemo2 |
<!-- END linux 20261209T185029Z -->
