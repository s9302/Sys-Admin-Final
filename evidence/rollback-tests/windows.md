# Rollback test - Windows (W6), 2026-11-20

Result: **pass.** win-dc01 was patched (apps + two cumulative updates, build 20348.587 -> 20348.5870), rolled back three
ways (app, KB, snapshot) with DC health green after each, re-patched with health green, then reverted to the pre-test
snapshot so the real Cycle 2 (Sat 2026-11-21) starts from the baseline. Test cycle `rbtestw1`, snapshot
`pre-patch-cyclerbtestw1` (offline), scope P1/P2 from `evidence/cycle2/pre/findings-ranked.csv` (3,773 findings).
Raw files: `evidence/rollback-tests/rbtestw1/`. Ledger was not updated during the test (no test rows).

## 1. Patch run

`ansible-playbook playbooks/patch-windows.yml -e cycle=rbtestw1 -e findings_csv=evidence/cycle2/pre/findings-ranked.csv -e evidence_dir=evidence/rollback-tests/rbtestw1`

| Attempt | Result | Fix |
|---|---|---|
| 1 (17:41Z) | Offline snapshot: Proxmox ACPI shutdown ignored (Windows only woke the console session), timed out after 300 s. Nothing changed, no snapshot | `pve-snapshot.yml` has Windows run `shutdown /s` over WinRM first (D36) |
| 2 (17:51Z) | Snapshot taken (offline). Apps upgraded, then the Firefox policy write failed: the 115 -> 153 upgrade deletes `distribution\`. Rescue path wrote run log status FAILED | create the folder first (D37) |
| 3 (17:56Z) | Stopped at the new folder task: shell quoting had stripped the quotes from its `when` | quotes restored |
| 4 (17:59Z -> 19:48Z, **1 h 49 min**) | **ok** with `-e snapshot=false` (same snapshot). Apps already at target (no change); Windows Update installed 2026-09 LCU, MSRT, 2026-10 .NET CU, then after reboot the 2026-11 LCU; nothing left in the categories; build **20348.5870** | - |

Apps: 7-Zip 23.01 -> 26.06, PuTTY 0.80 -> 0.85, Firefox ESR 115.0 -> 153.7.0 (Authenticode: PuTTY "Simon Tatham", Firefox
"Mozilla Corporation" Valid; 7-Zip unsigned, TOFU hash in `build/SOURCES.md`). Health (13 checks: NTDS, DNS,
Netlogon, KDC, W32Time, WazuhSvc running; dcdiag services/advertising/dns /dnsbasic; Resolve-DnsName lnx-web01.c6.lab;
`\\win-dc01\Dept` as C6\svc-ansible; time source lab-gw01) green before, after apps and after the OS updates.
NoAutoUpdate=1 stayed in place throughout: win_updates did not need it lifted.

## 2. Rollbacks

| Mode | Command | What happened | Time | Health |
|---|---|---|---:|---|
| app | `rollback-windows.yml -e cycle=rbtestw1 -e mode=app -e app=7zip` | msiexec /x 7-Zip 26.06 (rc 0), 23.01 MSI reinstalled, one entry at 23.01.00.0 | **57 s** | 13/13 |
| kb (attempt 1) | `... -e mode=kb` | The playbook tried to remove both new RollupFix packages. DISM /Remove-Package of 5870 ran 13 min 53 s and returned **1** with no output, yet had staged the removal; removing the superseded 5622 failed with error 1168 "Element not found" | 15 min 56 s | not reached |
| kb (fixed) | `... -e mode=kb` | Logic fixed (below). The staged removal was finished by the reboot; build **20348.5622** = the expected fallback (the previous LCU still in the store) | 7 min 23 s (+13 min 53 s DISM = ~21 min) | 13/13 |
| snapshot | `... -e mode=snapshot` | Proxmox rollback to `pre-patch-cyclerbtestw1`, start, wait for WinRM and AD services; build 20348.587 | **101 s** | 13/13 |

**KB rollback lesson:** removing the active LCU does not go back to the pre-patch build when one run installed two LCUs; Windows
falls back to the newest LCU left in the component store (here 5622, the 2026-09 LCU). Only the active (`Installed`) RollupFix
can be removed; superseded ones can't (1168). DISM's exit code is not reliable for /Remove-Package, so the playbook now judges by
the package state after the call and expects the build of the newest remaining RollupFix. To get from 5870 back to 587 in one
step, use mode=snapshot.

## 3. Re-patch and restore

| Step | Result |
|---|---|
| Re-patch after the snapshot revert (`-e snapshot=false`), 20:16Z -> 22:06Z (**1 h 50 min**) | same four updates, build 20348.5870, apps at target, health 13/13 |
| Final revert (`-e mode=snapshot`) | build 20348.587, health 13/13 |
| Test snapshot deleted (`pve-snapshot.yml -e snap_state=absent`) | only `baseline-vuln` left on 631 |
| Final credcheck (`rbtestw1/final/`) | build 20348.587, KB5008882/KB5010523/KB5011497, 7-Zip 23.01, Firefox ESR 115.0, PuTTY 0.80: identical to the baseline |

**Two sessions ran the restore steps at once.** After the re-patch, two spencer-claude sessions both picked up the
handoff and ran the final revert and the snapshot delete about a minute apart (journal on ansible-ctl01): revert 1
started 22:07:28Z, revert 2 at 22:08:34Z, both to `pre-patch-cyclerbtestw1` from the same state, both healthy at build
20348.587. It did no harm, but it explains the duplicate files: `t4-final-revert-start.txt` (second session),
`t4-final-revert.log` (written by both, holds the one that finished last), `t5-delete-snapshot.log` (removed the
snapshot) and `t5-snapshot-delete.log` (found it already gone: `ok`, changed=0). Both reverts ended within a second of
each other, so they share one record, `rollback-snapshot-win-dc01-20261120T221003Z.json`. Since then only one session
works on C6 at a time, and scheduled C6 jobs check for another session before they start.

## Timings for the report

| Operation | Time |
|---|---:|
| Full patch (apps + 2 LCUs, 2 reboots) | 1 h 49-50 min |
| App rollback | 57 s |
| KB (LCU) rollback | ~21 min |
| Snapshot rollback | 101 s |
