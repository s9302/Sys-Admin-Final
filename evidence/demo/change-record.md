<!-- BEGIN linux 20261209T184814Z -->
## Linux fleet - patch run 20261209T184814Z (cycle demo)

| Field | Value |
|---|---|
| Scope | all from `evidence/demo/findings-demo-patch.csv`: lnx-app01 31 findings / 3 packages |
| Order | lnx-app01 (canary first, serial 1, max_fail_percentage 0) |
| Canary soak | 1 min, then no Wazuh level >= 10 alerts from the canary |
| Approver | not recorded |
| Window | standard: Saturday 19:00-22:00 America/Denver |
| Start (UTC) | 2026-12-09T18:48:16Z |
| Rollback plan | `rollback-linux.yml -e mode=package` (pre-patch manifest) or `-e mode=snapshot` to pre-patch-cycledemo |
<!-- END linux 20261209T184814Z -->
