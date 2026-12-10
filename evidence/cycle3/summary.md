# Cycle 3 results

Cycle 3 did not run in its Saturday window (D54). Its approved scope (D-1, D-2) ran in two parts:
- emergency change **3-e1** on Mon 2026-11-30 14:49-15:07 MST, for the lnx-web01 P1s that breached on Sun 12:52 MST (D56; `evidence/cycle3-e1/`)
- the **rest of Cycle 3** on Mon 2026-11-30 22:15-23:22 MST, on Spencer's go-ahead (this directory).

Ledger labels: `3-pre` (Sat scan), `3-e1`, `3` (rescan 2026-12-01T06:23:55Z).

## What was patched (cycle 3 run)

| Host | Change | Result |
|---|---|---|
| lnx-app01 (canary) | `patch-linux.yml -e cycle=3 -e scope=all` from a fresh scan (`pre-run/`): 195 packages in scope, ~190 upgraded. Includes systemd 249.11-0ubuntu3.23, libc6 2.35-0ubuntu3.18, netplan.io 0.107.1, cloud-init 26.1, gnupg, libgnutls30, libssh, libmysqlclient21, perl, sosreport. **Rebooted** (reboot-required); kernel still 5.15.0-204 | health ok after reboot (one retry while services came up), 60 min soak, 0 Wazuh alerts >= 10 |
| lnx-web01 | 21 in scope, 20 upgraded: apparmor, bzip2/libbz2, coreutils, avahi libs, libdw1/libelf1, libidn12, xz/liblzma5, procps, libsodium23, needrestart, python3-jwt, python3-twisted, sed | health ok, HTTP 200, no reboot |
| lnx-app01 | `emergency-snap-remove.yml -e cycle=3 -e snapshot=pre-patch-cycle3` (D-2): lxd, core20, snapd **snaps removed**; deb snapd 2.78 stays | health ok; `snap list` empty |
| win-dc01 | not patched: 0 Wazuh findings at 3-pre and 3 (D-6 check vs NVD still holds) | - |

- Timings (UTC): patch-linux 2026-12-01T05:15:55Z-06:21:24Z, snap removal 06:21:46Z-~06:22:10Z. disk-io held 22:15-23:22 MST.
- Snapshots `pre-patch-cycle3` on 621/622 (online), the newest on both. Kept until Spencer says.
- **Failed or moved: nothing.** Nothing was retried. libheif1 was in scope but its only fix is ESM, so it was not upgraded.

## Findings before / after (open, P1/P2/P3/P4)

| Host | 3-pre (Sat) | 3-e1 | 3 |
|---|---|---|---|
| lnx-app01 | 0 / 58 / 3,337 / 1,240 | 0 / 54 / 3,034 / 1,153 | 0 / 11 / 2,096 / 780 |
| lnx-web01 | 172 / 153 / 705 / 93 | 89 / 115 / 671 / 92 | 89 / 77 / 659 / 88 |
| win-dc01 | 0 | 0 | 0 |

- Ledger: open 5,758 (3-pre) -> 5,208 (3-e1, 559 remediated) -> **3,800** (3, **1,412 remediated**). Overdue 1,222 -> 1,063 -> **94**. Exceptions 1,576.
- **EXC-001 closed:** its 4 lnx-app01 lxd rows were remediated in cycle 3 (web01's 4 in 2-e1). Nothing left under EXC-001 before its 2026-12-04 expiry.
- EXC-002/003 kernel rows were not touched (1,576 still exception). No kernel newer than 5.15.0-204.

## What is still open

- **Kernel 5.15.0-204, no fix:** 3,372 rows not under an exception, including **89 lnx-web01 P1 overdue since 2026-11-29 12:52 MST** (D56). EXC-004 has been proposed; Ryan has to approve it.
- **lnx-app01, ESM-only fixes (no public fix):** 428 rows. ImageMagick set (5 packages, from the W8 injection), libde265-0, libheif1, libaom3. 5 ImageMagick P2 rows are overdue. Options for Cycle 4: remove ImageMagick (it was injected, so removing it restores the baseline; needs Spencer's OK because it removes packages), or an exception/POA&M.
- win-dc01: 0 findings. The 3 coverage gaps (7-Zip 26.06, Firefox ESR 153.7, PuTTY 0.85) are unchanged and were checked against NVD (D-6).
