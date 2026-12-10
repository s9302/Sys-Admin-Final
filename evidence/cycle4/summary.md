# Cycle 4 results (reference run)

Cycle 4 ran in its approved window, Sat 2026-12-05 19:00-22:00 MST (`change-record.md`, approver Spencer Smith).
Ledger labels: `4-pre` (scan 2026-12-05 ~23:44Z), `4` (rescan 2026-12-06T07:09:23Z).

## What was patched or removed

| Host | Change | Result |
|---|---|---|
| lnx-app01 (canary) | `patch-linux.yml -e cycle=4 -e scope=all -e findings_csv=evidence/cycle4/pre/findings-ranked-nokernel.csv` (kernel -208 left out, D60): **15 packages upgraded** - git, git-man, libdbi-perl, libevent-core-2.1-7, libgpgme11, python3-gpg, libicu70, libsasl2-2/-modules/-modules-db, libslang2, libssl3, openssl, rsync, rsyslog. ESM-only packages in scope (ImageMagick set, libheif1, libaom3, libde265-0) had no public version and were not changed | health 6/6, 60 min soak, 0 Wazuh alerts >= 10, no reboot |
| lnx-web01 | same run: **13 packages upgraded** (the app01 list minus libdbi-perl and python3-gpg) | health ok, HTTP 200, no reboot |
| lnx-app01 | `remove-apt-packages.yml -e target=lnx-app01 -e cycle=4 -e snapshot=pre-patch-cycle4` (change-record decision 1): simulation listed exactly the 11 approved packages; **purged** imagemagick, imagemagick-6.q16, imagemagick-6-common, libmagickcore-6.q16-6, libmagickwand-6.q16-6, libheif1, liblqr-1-0, libfftw3-double3, libltdl7, libx265-199, hicolor-icon-theme. No autoremove; ghostscript and the keep list untouched; `dpkg --audit` clean | health ok before and after |
| win-dc01 | not patched: 0 Wazuh findings at 4-pre and 4 | - |

- Timings (UTC): patch-linux 2026-12-06T02:00:13Z-03:02:42Z (19:00:13-20:02:42 MST), purge 03:04:04Z-03:04:20Z. disk-io held 18:53-20:04 MST.
- pre/post dpkg diff: app01 15 versions changed, web01 13, no package added or removed by patch-linux; app01 710 -> 699 packages after the purge. Kernel on both hosts still 5.15.0-204; holds unchanged.
- Snapshots `pre-patch-cycle4` on 621/622 (online, 19:00:16 MST), the newest on both. Kept until Spencer says.
- **Failed or moved: nothing.** Nothing was retried. Moved on purpose: kernel 5.15.0-208 (D60).
- Rescan note: the first `wait_findings_current.py` run (22:38 MST) timed out because the rescan manifests left out held packages (`hi` status; the kernel, mariadb, samba ...). Fixed manifests (`*-dpkg-rescan.txt`) gave 0 stale at 07:09Z. Lab not affected.

## Findings before / after (open, P1/P2/P3/P4)

| Host | 4-pre | 4 |
|---|---|---|
| lnx-app01 | 0 / 21 / 473 / 188 (682) | 0 / 8 / 27 / 3 (38) |
| lnx-web01 | 52 / 24 / 3 / 0 (79) | 10 / 6 / 3 / 0 (19) |
| win-dc01 | 0 | 0 |

- Ledger: open 761 -> **57**, **704 remediated** (app01 644, web01 60), 0 new, 0 reopened, 0 withdrawn. Overdue 48 -> **10**. Exceptions 4,948 (EXC-005, to 2026-12-16), untouched. KEV 0. Risk 4,928.5 -> 507.9. Within SLA 94.6 %, MTTR 202.5 h (cycle 4).
- **ImageMagick/libheif1 rows: 575 closed** (imagemagick, -6.q16, -6-common, libmagickcore, libmagickwand 113 each; libheif1 10), including the 5 overdue P2. More than the ~410 estimated on 12-01 because the 12-02 feed update added rows.
- **D59:** the 33 overdue lnx-web01 P1 with a fix are closed (42 web01 P1 remediated in total).

## What is still open (57)

- **Kernel 5.15.0-204, no fix in Wazuh, not under EXC-005: 38 rows** - lnx-web01 P1 10 (**overdue since 2026-12-04 11:18 MST**, D59), P2 6 (due 2026-12-09 11:18 MST), P3 3; lnx-app01 P2 7, P3 11, P4 1. Needs a new exception (Ryan approves) or kernel -208+ in a later window (D60, POAM-002).
- **lnx-app01, ESM-only fixes:** libde265-0 14 (P3 12, P4 2), libaom3 5 (P2 1, P3 4). **The 16 P3 are due Mon 2026-12-07 19:37 MST** (after the 06:43 final rescan); libaom3 P2 due 2026-12-09 11:18 MST. Exception/POA&M candidates.
- win-dc01: 0 findings.
