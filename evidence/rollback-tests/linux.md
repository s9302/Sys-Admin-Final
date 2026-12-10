# Rollback test - Linux (Phase 7), 2026-11-04

Result: **pass.** The patch run stopped at the canary's failed health check and never touched lnx-web01. Both rollback
modes returned lnx-app01 to a package set identical to the pre-patch manifest, with its holds and all health checks.

Raw files are in `evidence/rollback-tests/rbtest1/` (run logs, run log JSON, pre/post manifests, one JSON per rollback).
Test cycle name `rbtest1` (snapshot `pre-patch-cyclerbtest1`), scope P1/P2 from `evidence/cycle0/findings-ranked.csv`.

## 1. Patch with a deliberately failing health check

`ansible-playbook playbooks/patch-linux.yml -e cycle=rbtest1 -e findings_csv=evidence/cycle0/findings-ranked.csv
 -e evidence_dir=evidence/rollback-tests/rbtest1 -e test_hook=stop_smbd -e soak_minutes=0`

| Step | Result |
|---|---|
| Pre-flight | snapshot `pre-patch-cyclerbtest1` of 621 and 622 (API), dpkg + hold manifests of both saved |
| Canary lnx-app01 patch | 686 P1/P2 findings, 110 packages -> 112 apt targets (kernel ABI package mapped to `linux-virtual` metas); 116 packages upgraded, new kernel 5.15.0-202 installed, rebooted, old 5.15.0-25 kernel purged. 03:07:22 -> 03:13:08 UTC (5 min 46 s) |
| Test hook | `smbd` stopped on the canary after patching |
| Health checks | **FAIL**: `service smbd` (inactive), `smbclient -L //10.60.0.21 lists c6share` (no answer); ssh, mariadb, wazuh-agent, SQL query passed |
| Always-steps on the failed host | patch window removed (sources = release pocket only, 0 files in sources.list.d), 23 holds restored (new kernel held in place of the old one), post manifest + run log written |
| Run stopped | `FAILED` on lnx-app01, play aborted ("NO MORE HOSTS LEFT"); run log status "incomplete" |
| lnx-web01 | only pre-flight ran (snapshot + manifest). Checked afterwards: package set **identical** to its pre-flight manifest (617 packages), no patch-window file, still kernel 5.15.0-25 |

## 2. Rollback timings (lnx-app01)

| Mode | What it did | Time | Package set vs pre-patch | Holds | Health |
|---|---|---:|---|---|---|
| package | released holds, downgraded/reinstalled 120 packages to their pre-patch versions (incl. the old kernel), purged 6 the patch added (kernel 5.15.0-202 x4, ubuntu-pro-client x2) after answering the running-kernel removal guard, rebooted into 5.15.0-25, restored 23 holds, started the baseline services | **319 s** (5 min 19 s) | identical | identical | 6/6 pass |
| snapshot (run 1) | Proxmox API rollback to `pre-patch-cyclerbtest1`, start VM, wait for SSH | 43 s | identical | identical | **5/6**: `wazuh-agent` not yet active |
| snapshot (run 2) | same, after the fix below | **54 s** | identical | identical | 6/6 pass |

Run 1 of the snapshot rollback was not a rollback failure: the VM booted at 20:20:03 local, the health check ran before
`wazuh-agent` became active at 20:20:34 (~31 s after boot). Fix: `playbooks/tasks/linux-health.yml` now waits up to
2 minutes (12 x 10 s) for each service to report `active` instead of reading it once. Both runs are kept as evidence.

Notes:
- Snapshot rollback is about 6x faster and needs no package repository, but loses everything written since the
  snapshot (database rows, logs). Package rollback keeps data and is exact for packages, but needs the old versions
  in the release pocket and a reboot when the kernel changed.
- Times are wall clock for the rollback play on one host; snapshot times exclude the snapshot taken before patching.
- Both test snapshots (`pre-patch-cyclerbtest1` on 621 and 622) were deleted afterwards; the `disk-io` lock was held
  for the whole test and logged in /srv/homelab-coord/CHANGELOG.md.
