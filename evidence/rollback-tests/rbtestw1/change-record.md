<!-- BEGIN windows 20261120T174103Z -->
## win-dc01 - patch run 20261120T174103Z (cycle rbtestw1)

| Field | Value |
|---|---|
| Scope | p1p2: 3773 findings, packages: 7-Zip 23.01 (x64 edition); Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587; Mozilla Firefox ESR (x64 en-US); PuTTY release 0.80 (64-bit) |
| Apps | 7zip, putty, firefox |
| OS updates | True (SecurityUpdates, CriticalUpdates, UpdateRollups) |
| Approver | Spencer Smith (rollback test 2026-11-20) |
| Window | rollback test, not a patch window: state is reverted at the end |
| Start (UTC) | 2026-11-20T17:41:06Z |
| Rollback plan | apps: `rollback-windows.yml -e mode=app`; OS: `-e mode=kb` (DISM remove LCU); everything: `-e mode=snapshot` to pre-patch-cyclerbtestw1 |
<!-- END windows 20261120T174103Z -->
<!-- BEGIN windows 20261120T175132Z -->
## win-dc01 - patch run 20261120T175132Z (cycle rbtestw1)

| Field | Value |
|---|---|
| Scope | p1p2: 3773 findings, packages: 7-Zip 23.01 (x64 edition); Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587; Mozilla Firefox ESR (x64 en-US); PuTTY release 0.80 (64-bit) |
| Apps | 7zip, putty, firefox |
| OS updates | True (SecurityUpdates, CriticalUpdates, UpdateRollups) |
| Approver | Spencer Smith (rollback test 2026-11-20) |
| Window | rollback test, not a patch window: state is reverted at the end |
| Start (UTC) | 2026-11-20T17:51:34Z |
| Rollback plan | apps: `rollback-windows.yml -e mode=app`; OS: `-e mode=kb` (DISM remove LCU); everything: `-e mode=snapshot` to pre-patch-cyclerbtestw1 |
<!-- END windows 20261120T175132Z -->
<!-- BEGIN windows 20261120T175643Z -->
## win-dc01 - patch run 20261120T175643Z (cycle rbtestw1)

| Field | Value |
|---|---|
| Scope | p1p2: 3773 findings, packages: 7-Zip 23.01 (x64 edition); Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587; Mozilla Firefox ESR (x64 en-US); PuTTY release 0.80 (64-bit) |
| Apps | 7zip, putty, firefox |
| OS updates | True (SecurityUpdates, CriticalUpdates, UpdateRollups) |
| Approver | Spencer Smith (rollback test 2026-11-20) |
| Window | rollback test, not a patch window: state is reverted at the end |
| Start (UTC) | 2026-11-20T17:56:45Z |
| Rollback plan | apps: `rollback-windows.yml -e mode=app`; OS: `-e mode=kb` (DISM remove LCU); everything: `-e mode=snapshot` to skipped (-e snapshot=false) |
<!-- END windows 20261120T175643Z -->
<!-- BEGIN windows 20261120T175907Z -->
## win-dc01 - patch run 20261120T175907Z (cycle rbtestw1)

| Field | Value |
|---|---|
| Scope | p1p2: 3773 findings, packages: 7-Zip 23.01 (x64 edition); Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587; Mozilla Firefox ESR (x64 en-US); PuTTY release 0.80 (64-bit) |
| Apps | 7zip, putty, firefox |
| OS updates | True (SecurityUpdates, CriticalUpdates, UpdateRollups) |
| Approver | Spencer Smith (rollback test 2026-11-20) |
| Window | rollback test, not a patch window: state is reverted at the end |
| Start (UTC) | 2026-11-20T17:59:09Z |
| Rollback plan | apps: `rollback-windows.yml -e mode=app`; OS: `-e mode=kb` (DISM remove LCU); everything: `-e mode=snapshot` to skipped (-e snapshot=false) |
<!-- END windows 20261120T175907Z -->
<!-- BEGIN windows 20261120T201643Z -->
## win-dc01 - patch run 20261120T201643Z (cycle rbtestw1)

| Field | Value |
|---|---|
| Scope | p1p2: 3773 findings, packages: 7-Zip 23.01 (x64 edition); Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587; Mozilla Firefox ESR (x64 en-US); PuTTY release 0.80 (64-bit) |
| Apps | 7zip, putty, firefox |
| OS updates | True (SecurityUpdates, CriticalUpdates, UpdateRollups) |
| Approver | Spencer Smith (rollback test 2026-11-20, re-patch) |
| Window | rollback test, not a patch window: state is reverted at the end |
| Start (UTC) | 2026-11-20T20:16:46Z |
| Rollback plan | apps: `rollback-windows.yml -e mode=app`; OS: `-e mode=kb` (DISM remove LCU); everything: `-e mode=snapshot` to skipped (-e snapshot=false) |
<!-- END windows 20261120T201643Z -->
