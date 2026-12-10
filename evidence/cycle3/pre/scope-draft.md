# Cycle 3 scope - DRAFT, NOT APPROVED

> **2026-11-23: approved by Spencer Smith (D-1).** Decisions D-1..D-10 and their outcomes: `decisions-20261123.md`; change record: `../change-record.md`. The text below is the unchanged 2026-11-22 draft.

> **Status: DRAFT.** Written 2026-11-22 10:07-11:00 MST (read-only review, spencer-claude). Nothing here is
> scheduled. Cycle 3 is not scheduled until Spencer approves this scope and names the approver (see Decisions at
> the end).

| | |
|---|---|
| Window | Sat 2026-11-28 19:00-22:00 MST (`config/policy.yml` windows.standard), i.e. 2026-11-29 02:00-05:00 UTC |
| Due cut-off | everything due before Cycle 4, Sat 2026-12-05 19:00 MST (2026-12-06T02:00Z) |
| SLAs | P1 48 h, P2 168 h, P3 336 h, P4 504 h from max(first_detected, program_start 2026-11-03T23:47Z) |
| Source | `data/ledger.csv` after Cycle 2 (snapshot `evidence/ledger/ledger-cycle2.csv`, rescan 2026-11-22T06:11Z); `evidence/cycle2/findings-ranked.csv` for fixed versions |
| Fix check | jammy-updates + jammy-security Packages indexes downloaded 2026-11-22 ~17:15Z. Every apt finding with a Wazuh fixed version has that version (or newer) in the archive. The hosts' own apt lists only carry the jammy release pocket; `patch-linux.yml` opens -updates/-security during the window only. |
| "Now" for overdue | 2026-11-22 10:10 MST |

## 1. Cycle 2 results (from `evidence/cycle2/summary.md`, commit 51c3705)

| Host | What was patched | Result | P1/P2/P3/P4 before -> after |
|---|---|---|---|
| lnx-app01 (canary) | kernel 5.15.0-202 -> 5.15.0-204 (old ABI purged), reboot | health 6/6 after patch and after the 60 min soak; 0 Wazuh level >= 10 alerts | 0/35/2,833/971 -> 0/33/2,830/971 |
| lnx-web01 | 20 packages (apache2 set, libc6/libc-bin/locales, apt, perl, libmspack0, python3-pyasn1, sosreport) + kernel -> 5.15.0-204 | health green, HTTP 200 | 723/1,042/787/90 -> 679/1,025/777/90 |
| win-dc01 | offline snapshot `pre-patch-cycle2`; 7-Zip 26.06, PuTTY 0.85, Firefox ESR 153.7.0; 2026-09 + 2026-11 LCU, .NET 2026-10, MSRT -> build 20348.5870 | HEALTHY before/after each step | 813/2,960/615/11 -> 0/0/0/0 |

- Linux run 18:57-20:04 MST, Windows 20:04-21:56 MST: inside the window, except the runner started 3 min early (18:57).
- **Failed or moved: nothing.** Nothing was retried.
- Ledger: open 10,872 -> 6,397. Remediated 9,523. New 5,048 (almost all are the kernel CVEs re-keyed to the -204 package).
- **Not settled from Cycle 2:**
  - win-dc01 still has 0 vulnerability states in Wazuh at 2026-11-22 17:10Z. The agent is reporting normally (2,993 events since 06:00Z), but there have been no vulnerability-detector events since 04:11Z.
  - This matches what is installed. But nobody has independently checked 7-Zip 26.06, PuTTY 0.85 and Firefox ESR 153.7.0 against NVD, and `reconcile.md` still lists those three as coverage gaps.
  - Side effect: `patch_scope.py` refuses a host with no findings, so `patch-windows.yml` cannot run for win-dc01 from these findings.

## 2. Proposed Cycle 3 scope

Open findings after Cycle 2: 6,397 (plus 8 under EXC-001). The ones due before Cycle 4, by host:

| Host | Group | Findings due before C4 | Of which overdue now | Fix available | Proposed action in Cycle 3 |
|---|---|---:|---:|---|---|
| lnx-app01 | apt packages (178) | 1,232 (P3 900, P4 332) | 848 P3 (due Nov 17 16:47 MST) | yes, all | **patch** (`patch-linux.yml -e scope=all`) |
| lnx-app01 | lxd snap | 25 (P2 10, P3 11, P4 4) | 21 | 5.0/stable 5.0.11 or remove | **POAM-001 remedy** (decision D-2) |
| lnx-app01 | snapd snap | 6 (P2 1, P3 5) | 6 | deb 2.78 already installed | remove/refresh the snapd snap with the lxd remedy (D-2) |
| lnx-app01 | kernel -204 | 19 P2 (due Nov 28 19:00 MST) | 0 | **none** | exception or POA&M (D-5) |
| lnx-web01 | apt packages (12) | 12 (P3 10, P4 2) | 9 P3 | yes, all | **patch** (`scope=all`) |
| lnx-web01 | lxd snap | 25 (P1 16, P2 5, P3 4) | 25 | as above | **POAM-001 remedy** (D-2) |
| lnx-web01 | snapd snap | 6 (P1 5, P2 1) | 6 | as above | with the lxd remedy (D-2) |
| lnx-web01 | kernel -204 | 1,673 (P1 655 due **Nov 23 20:04 MST**, P2 1,018 due Nov 28 20:04 MST) | 0 | **none** | exception or POA&M (D-5) |
| win-dc01 | - | 0 | 0 | - | no patching; confirm the 0 first (D-6) |

Also in the ledger, not due before C4:
- lnx-app01 has 43 P4 apt findings with a fix (due Dec 2026). `scope=all` patches them in the same run, so they come along.
- 3,356 P3/P4 kernel findings have no fix, due Dec 06-14 (P3/P4 on -204, both hosts).

**EXC-001** (8 lxd findings: CVE-2026-34177/78/79 and CVE-2026-28385 on both hosts) expires **2026-12-04**, before Cycle 4. The POAM-001 remedy in Cycle 3 is the last standard window before it lapses.

### Flags

1. **Overdue now: 915 findings.**
   - apt P3: lnx-app01 848 and lnx-web01 9, all due since Nov 17 16:47 MST. Cycle 2 was P1+P2 only by approval.
   - snap: lnx-web01 31 (lxd 25, snapd 6; the P1s since Nov 05) and lnx-app01 27 (lxd 21, snapd 6).
   - All of these have a fix, and all are proposed for Cycle 3.
2. **P1 that cannot wait until Nov 28:**
   - **lnx-web01 kernel, 655 P1, due Mon Nov 23 20:04 MST.** There is no fix to install (5.15.0-204 is the newest kernel), so an emergency window would not help. They breach on Nov 23 unless an exception (or a documented POA&M) is approved by then.
   - **lnx-web01 lxd 16 P1 + snapd 5 P1: already overdue** (since Nov 05). The remedy exists (snap refresh or remove). The P1 SLA is past, so an emergency window under `windows.emergency` (any time within the P1 SLA, with Spencer or Ryan go-ahead) is an option. Otherwise they wait for Nov 28, overdue. Mitigation in place: lxd daemon inactive, no listener, group lxd empty (EXC-001 check, 2026-11-20).
3. **No fix available (POA&M or exception candidates):**
   - All kernel findings on `linux-image-5.15.0-204-generic`: lnx-web01 2,524 and lnx-app01 2,524, of which due before C4: web01 1,673 (P1 655, P2 1,018) and app01 19 (P2). This is D39's "real no-fix" set.
   - An exception is limited to 14 days in the lab (policy `exceptions.max_days_lab`), so a POA&M may fit better. The remedy would be the next kernel ABI from jammy-updates, re-checked weekly.
   - SLA note: these rows are new ledger keys from Cycle 2 (package rename), so their clocks started 2026-11-22. The same CVEs were open on -202 since Nov 03 (D-7).
4. **Risk notes for the lnx-app01 run (179 packages with `scope=all`; 178 have findings due before C4):**
   - It includes systemd 249.11-0ubuntu3.23, netplan.io 0.104 -> 0.107.1, cloud-init 22.1 -> 26.1, util-linux, gnupg, libssh, libgnutls30 and libmysqlclient21 (407 findings).
   - lnx-app01 is the canary, so the 60 min soak and the health checks (mariadb, smbd, SQL, SMB share) cover it.
   - Holds that stay in place (not in scope): mariadb-*, samba*, libwbclient0, openssh-*, sudo, wazuh-agent.
   - `pre-patch-cycle3` snapshot first, as in Cycle 2.
5. **Proposed run** (to confirm against the playbook header when scheduling):
   - `patch-linux.yml -e cycle=3 -e scope=all -e findings_csv=<cycle3 pre findings-ranked.csv>`. Order: lnx-app01 canary, 60 min soak, then lnx-web01.
   - The snap remedy runs as a separate change after the apt run, with snapshot first. It is not in `patch-linux.yml` (apt only).
   - No `patch-windows.yml` unless D-6 finds open win-dc01 findings.
   - Pre-cycle report on Sat Nov 28 afternoon: rescan, export, credcheck, reconcile, prioritize, update_ledger `3-pre`.

## 3. Per-host package list (open findings, from the ledger)

Columns P1-P4 count findings. "Due before C4" counts those due before 2026-12-05 19:00 MST.

#### lnx-app01: apt packages with a fix

| Package | Installed -> newest in archive | P1 | P2 | P3 | P4 | Earliest due (MST) | Overdue | Due before C4 |
|---|---|---:|---:|---:|---:|---|---:|---:|
| apparmor | 3.0.4-2ubuntu2 -> 3.0.4-2ubuntu2.5 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| apport | 2.20.11-0ubuntu82 -> 2.20.11-0ubuntu82.10 |  |  | 9 | 1 | Nov 17 16:47 | 9 | 10 |
| apt | 2.4.5 -> 2.4.15ubuntu0.1 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| apt-utils | 2.4.5 -> 2.4.15ubuntu0.1 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| attr | 1:2.5.1-1build1 -> 1:2.5.1-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| bash | 5.1-6ubuntu1 -> 5.1-6ubuntu1.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| binutils | 2.38-3ubuntu1 -> 2.38-4ubuntu2.12 |  |  | 29 | 12 | Nov 17 16:47 | 29 | 41 |
| binutils-common | 2.38-3ubuntu1 -> 2.38-4ubuntu2.12 |  |  | 29 | 12 | Nov 17 16:47 | 29 | 41 |
| binutils-x86-64-linux-gnu | 2.38-3ubuntu1 -> 2.38-4ubuntu2.12 |  |  | 29 | 12 | Nov 17 16:47 | 29 | 41 |
| bsdextrautils | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| bsdutils | 1:2.37.2-4ubuntu3 -> 1:2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| ca-certificates | 20211016 -> 20260816ubuntu0.22.04.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| cloud-init | 22.1-14-g2e17a0d6-0ubuntu1~22.04.5 -> 26.1-0ubuntu1~22.04.1 |  |  | 4 |  | Nov 17 16:47 | 4 | 4 |
| coreutils | 8.32-4.1ubuntu1 -> 8.32-4.1ubuntu1.4 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| cpio | 2.13+dfsg-7 -> 2.13+dfsg-7ubuntu0.2 |  |  |  | 4 | Nov 24 16:47 |  | 4 |
| dbus | 1.12.20-2ubuntu4 -> 1.12.20-2ubuntu4.1 |  |  | 3 |  | Nov 17 16:47 | 3 | 3 |
| dbus-user-session | 1.12.20-2ubuntu4 -> 1.12.20-2ubuntu4.1 |  |  | 3 |  | Nov 17 16:47 | 3 | 3 |
| diffutils | 1:3.8-0ubuntu2 -> 1:3.8-0ubuntu2.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| dirmngr | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| e2fsprogs | 1.46.5-2ubuntu1 -> 1.46.5-2ubuntu1.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| eject | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| fdisk | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| file | 1:5.41-3 -> 1:5.41-3ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| gawk | 1:5.1.0-1build3 -> 1:5.1.0-1ubuntu0.2 |  |  | 1 | 3 | Nov 17 16:47 | 1 | 4 |
| gcc-12-base | 12-20220319-1ubuntu1 -> 12.3.0-1ubuntu1~22.04.3 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| gir1.2-packagekitglib-1.0 | 1.2.5-2ubuntu2 -> 1.2.5-2ubuntu3.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| gnupg | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gnupg-l10n | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gnupg-utils | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gpg | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gpg-agent | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gpg-wks-client | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gpg-wks-server | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gpgconf | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gpgsm | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gpgv | 2.2.27-3ubuntu2 -> 2.2.27-3ubuntu2.5 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| gzip | 1.10-4ubuntu4 -> 1.10-4ubuntu4.2 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| iputils-ping | 3:20211215-1 -> 3:20211215-1ubuntu0.1 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| iputils-tracepath | 3:20211215-1 -> 3:20211215-1ubuntu0.1 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| isc-dhcp-client | 4.4.1-2.3ubuntu2 -> 4.4.1-2.3ubuntu2.4 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| isc-dhcp-common | 4.4.1-2.3ubuntu2 -> 4.4.1-2.3ubuntu2.4 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| kpartx | 0.8.8-1ubuntu1 -> 0.8.8-1ubuntu1.22.04.4 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| less | 590-1build1 -> 590-1ubuntu0.22.04.3 |  |  | 3 |  | Nov 17 16:47 | 3 | 3 |
| libapparmor1 | 3.0.4-2ubuntu2 -> 3.0.4-2ubuntu2.5 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| libapt-pkg6.0 | 2.4.5 -> 2.4.15ubuntu0.1 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| libattr1 | 1:2.5.1-1build1 -> 1:2.5.1-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libavahi-client3 | 0.8-5ubuntu5 -> 0.8-5ubuntu5.5 |  |  | 11 |  | Nov 17 16:47 | 11 | 11 |
| libavahi-common-data | 0.8-5ubuntu5 -> 0.8-5ubuntu5.5 |  |  | 11 |  | Nov 17 16:47 | 11 | 11 |
| libavahi-common3 | 0.8-5ubuntu5 -> 0.8-5ubuntu5.5 |  |  | 11 |  | Nov 17 16:47 | 11 | 11 |
| libbinutils | 2.38-3ubuntu1 -> 2.38-4ubuntu2.12 |  |  | 29 | 12 | Nov 17 16:47 | 29 | 41 |
| libblkid1 | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| libblockdev-crypto2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libblockdev-fs2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libblockdev-loop2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libblockdev-part-err2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libblockdev-part2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libblockdev-swap2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libblockdev-utils2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libblockdev2 | 2.26-1 -> 2.26-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libbpf0 | 1:0.5.0-1 -> 1:0.5.0-1ubuntu22.04.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libbz2-1.0 | 1.0.8-5build1 -> 1.0.8-5ubuntu0.1 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| libc-bin | 2.35-0ubuntu3.15 -> 2.35-0ubuntu3.18 |  |  | 3 | 3 | Dec 03 07:55 |  | 3 |
| libc6 | 2.35-0ubuntu3.15 -> 2.35-0ubuntu3.18 |  |  | 3 | 3 | Dec 03 07:55 |  | 3 |
| libcap2 | 1:2.44-1build3 -> 1:2.44-1ubuntu0.22.04.3 |  |  | 3 | 1 | Nov 17 16:47 | 3 | 4 |
| libcap2-bin | 1:2.44-1build3 -> 1:2.44-1ubuntu0.22.04.3 |  |  | 3 | 1 | Nov 17 16:47 | 3 | 4 |
| libcom-err2 | 1.46.5-2ubuntu1 -> 1.46.5-2ubuntu1.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libctf-nobfd0 | 2.38-3ubuntu1 -> 2.38-4ubuntu2.12 |  |  | 29 | 12 | Nov 17 16:47 | 29 | 41 |
| libctf0 | 2.38-3ubuntu1 -> 2.38-4ubuntu2.12 |  |  | 29 | 12 | Nov 17 16:47 | 29 | 41 |
| libdbus-1-3 | 1.12.20-2ubuntu4 -> 1.12.20-2ubuntu4.1 |  |  | 3 |  | Nov 17 16:47 | 3 | 3 |
| libdw1 | 0.186-1build1 -> 0.186-1ubuntu0.1 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libelf1 | 0.186-1build1 -> 0.186-1ubuntu0.1 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libext2fs2 | 1.46.5-2ubuntu1 -> 1.46.5-2ubuntu1.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libfdisk1 | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| libfribidi0 | 1.0.8-2ubuntu3 -> 1.0.8-2ubuntu3.1 |  |  | 3 |  | Nov 17 16:47 | 3 | 3 |
| libgcc-s1 | 12-20220319-1ubuntu1 -> 12.3.0-1ubuntu1~22.04.3 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libgcrypt20 | 1.9.4-3ubuntu3 -> 1.9.4-3ubuntu3.3 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libgfapi0 | 10.1-1 -> 10.1-1ubuntu0.2 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libgfrpc0 | 10.1-1 -> 10.1-1ubuntu0.2 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libgfxdr0 | 10.1-1 -> 10.1-1ubuntu0.2 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libglusterfs0 | 10.1-1 -> 10.1-1ubuntu0.2 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libgnutls30 | 3.7.3-4ubuntu1 -> 3.7.3-4ubuntu1.9 |  |  | 24 | 2 | Nov 17 16:47 | 24 | 26 |
| libhtml-parser-perl | 3.76-1build2 -> 3.76-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libhttp-date-perl | 6.05-1 -> 6.05-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libisns0 | 0.101-0ubuntu2 -> 0.101-0ubuntu2.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| liblzma5 | 5.2.5-2ubuntu1 -> 5.2.5-2ubuntu1.2 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| libmagic-mgc | 1:5.41-3 -> 1:5.41-3ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libmagic1 | 1:5.41-3 -> 1:5.41-3ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libmodule-scandeps-perl | 1.31-1 -> 1.31-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libmount1 | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| libmspack0 | 0.10.1-2build2 -> 0.10.1-2ubuntu0.1 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| libmysqlclient21 | 8.0.28-0ubuntu4 -> 8.0.46-0ubuntu0.22.04.5 |  |  | 244 | 196 | Nov 17 16:47 | 213 | 407 |
| libnetplan0 | 0.104-0ubuntu2 -> 0.107.1-3ubuntu0.22.04.5 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libnss-systemd | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| libntfs-3g89 | 1:2021.8.22-3ubuntu1 -> 1:2021.8.22-3ubuntu1.4 |  |  | 18 | 2 | Nov 17 16:47 | 18 | 20 |
| libp11-kit0 | 0.24.0-6build1 -> 0.24.0-6ubuntu0.1 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libpackagekit-glib2-18 | 1.2.5-2ubuntu2 -> 1.2.5-2ubuntu3.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libpam-cap | 1:2.44-1build3 -> 1:2.44-1ubuntu0.22.04.3 |  |  | 3 | 1 | Nov 17 16:47 | 3 | 4 |
| libpam-systemd | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| libpcap0.8 | 1.10.1-4build1 -> 1.10.1-4ubuntu1.22.04.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libpcre3 | 2:8.39-13build5 -> 2:8.39-13ubuntu0.22.04.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libperl5.34 | 5.34.0-3ubuntu1.9 -> 5.34.0-3ubuntu1.10 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| libpng16-16 | 1.6.37-3build5 -> 1.6.37-3ubuntu0.7 |  |  | 13 |  | Nov 17 16:47 | 13 | 13 |
| libpolkit-agent-1-0 | 0.105-33 -> 0.105-33ubuntu0.2 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| libpolkit-gobject-1-0 | 0.105-33 -> 0.105-33ubuntu0.2 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| libprocps8 | 2:3.3.17-6ubuntu2 -> 2:3.3.17-6ubuntu2.1 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| libsgutils2-2 | 1.46-1build1 -> 1.46-1ubuntu0.22.04.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libsmartcols1 | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| libsodium23 | 1.0.18-1build2 -> 1.0.18-1ubuntu0.22.04.1 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| libss2 | 1.46.5-2ubuntu1 -> 1.46.5-2ubuntu1.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libssh-4 | 0.9.6-2build1 -> 0.9.6-2ubuntu0.22.04.8 |  |  | 13 | 10 | Nov 17 16:47 | 13 | 23 |
| libstdc++6 | 12-20220319-1ubuntu1 -> 12.3.0-1ubuntu1~22.04.3 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libsystemd0 | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| libtirpc-common | 1.3.2-2build1 -> 1.3.2-2ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libtirpc3 | 1.3.2-2build1 -> 1.3.2-2ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libtss2-esys-3.0.2-0 | 3.2.0-1ubuntu1 -> 3.2.0-1ubuntu1.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libtss2-mu0 | 3.2.0-1ubuntu1 -> 3.2.0-1ubuntu1.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libtss2-sys1 | 3.2.0-1ubuntu1 -> 3.2.0-1ubuntu1.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libtss2-tcti-cmd0 | 3.2.0-1ubuntu1 -> 3.2.0-1ubuntu1.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libtss2-tcti-device0 | 3.2.0-1ubuntu1 -> 3.2.0-1ubuntu1.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libtss2-tcti-mssim0 | 3.2.0-1ubuntu1 -> 3.2.0-1ubuntu1.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libtss2-tcti-swtpm0 | 3.2.0-1ubuntu1 -> 3.2.0-1ubuntu1.1 |  |  | 1 | 1 | Nov 17 16:47 | 1 | 2 |
| libudev1 | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| libudisks2-0 | 2.9.4-1ubuntu2 -> 2.9.4-1ubuntu2.3 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| libuuid1 | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| libuv1 | 1.43.0-1 -> 1.43.0-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libx11-6 | 2:1.7.5-1 -> 2:1.7.5-1ubuntu0.4 |  |  | 8 |  | Nov 17 16:47 | 8 | 8 |
| libx11-data | 2:1.7.5-1 -> 2:1.7.5-1ubuntu0.4 |  |  | 8 |  | Nov 17 16:47 | 8 | 8 |
| locales | 2.35-0ubuntu3.15 -> 2.35-0ubuntu3.18 |  |  | 3 | 3 | Dec 03 07:55 |  | 3 |
| login | 1:4.8.1-2ubuntu2 -> 1:4.8.1-2ubuntu2.2 |  |  |  | 2 | Nov 24 16:47 |  | 2 |
| logrotate | 3.19.0-1ubuntu1 -> 3.19.0-1ubuntu1.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| logsave | 1.46.5-2ubuntu1 -> 1.46.5-2ubuntu1.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| mount | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| multipath-tools | 0.8.8-1ubuntu1 -> 0.8.8-1ubuntu1.22.04.4 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| nano | 6.2-1 -> 6.2-1ubuntu0.3 |  |  | 3 | 1 | Nov 17 16:47 | 3 | 4 |
| netplan.io | 0.104-0ubuntu2 -> 0.107.1-3ubuntu0.22.04.5 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| networkd-dispatcher | 2.1-2 -> 2.1-2ubuntu0.22.04.2 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| ntfs-3g | 1:2021.8.22-3ubuntu1 -> 1:2021.8.22-3ubuntu1.4 |  |  | 18 | 2 | Nov 17 16:47 | 18 | 20 |
| packagekit | 1.2.5-2ubuntu2 -> 1.2.5-2ubuntu3.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| packagekit-tools | 1.2.5-2ubuntu2 -> 1.2.5-2ubuntu3.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| passwd | 1:4.8.1-2ubuntu2 -> 1:4.8.1-2ubuntu2.2 |  |  |  | 2 | Nov 24 16:47 |  | 2 |
| perl | 5.34.0-3ubuntu1.9 -> 5.34.0-3ubuntu1.10 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| perl-base | 5.34.0-3ubuntu1.9 -> 5.34.0-3ubuntu1.10 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| perl-modules-5.34 | 5.34.0-3ubuntu1.9 -> 5.34.0-3ubuntu1.10 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| pkexec | 0.105-33 -> 0.105-33ubuntu0.2 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| policykit-1 | 0.105-33 -> 0.105-33ubuntu0.2 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| polkitd | 0.105-33 -> 0.105-33ubuntu0.2 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| procps | 2:3.3.17-6ubuntu2 -> 2:3.3.17-6ubuntu2.1 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| python-apt-common | 2.3.0ubuntu2 -> 2.4.0ubuntu4.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| python3-apport | 2.20.11-0ubuntu82 -> 2.20.11-0ubuntu82.10 |  |  | 9 | 1 | Nov 17 16:47 | 9 | 10 |
| python3-apt | 2.3.0ubuntu2 -> 2.4.0ubuntu4.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| python3-configobj | 5.0.6-5 -> 5.0.6-5ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| python3-cryptography | 3.4.8-1ubuntu2 -> 3.4.8-1ubuntu2.4 |  |  | 4 |  | Nov 17 16:47 | 4 | 4 |
| python3-httplib2 | 0.20.2-2 -> 0.20.2-2ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| python3-idna | 3.3-1 -> 3.3-1ubuntu0.2 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| python3-jinja2 | 3.0.3-1 -> 3.0.3-1ubuntu0.4 |  |  | 5 |  | Nov 17 16:47 | 5 | 5 |
| python3-oauthlib | 3.2.0-1 -> 3.2.0-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| python3-openssl | 21.0.0-1 -> 21.0.0-1ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| python3-problem-report | 2.20.11-0ubuntu82 -> 2.20.11-0ubuntu82.10 |  |  | 9 | 1 | Nov 17 16:47 | 9 | 10 |
| python3-pyasn1 | 0.4.8-1 -> 0.4.8-1ubuntu0.4 |  |  | 8 |  | Nov 17 16:47 | 5 | 8 |
| python3-pygments | 2.11.2+dfsg-2 -> 2.11.2+dfsg-2ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| python3-requests | 2.25.1+dfsg-2 -> 2.25.1+dfsg-2ubuntu0.4 |  |  | 2 | 1 | Nov 17 16:47 | 2 | 3 |
| python3-twisted | 22.1.0-2ubuntu2.7 -> 22.1.0-2ubuntu2.8 |  |  |  | 1 | Dec 10 07:55 |  | 0 |
| python3-urllib3 | 1.26.5-1~exp1 -> 1.26.5-1~exp1ubuntu0.8 |  |  | 7 | 1 | Nov 17 16:47 | 7 | 8 |
| python3-zipp | 1.0.0-3 -> 1.0.0-3ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| screen | 4.9.0-1 -> 4.9.0-1ubuntu0.1 |  |  | 3 | 1 | Nov 17 16:47 | 3 | 4 |
| sed | 4.8-1ubuntu2 -> 4.8-1ubuntu2.1 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| sg3-utils | 1.46-1build1 -> 1.46-1ubuntu0.22.04.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| sg3-utils-udev | 1.46-1build1 -> 1.46-1ubuntu0.22.04.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| sosreport | 4.3-1ubuntu2 -> 4.11.2-0ubuntu0~22.04.2 |  |  | 2 |  | Nov 17 16:47 | 1 | 2 |
| systemd | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| systemd-sysv | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| systemd-timesyncd | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| tar | 1.34+dfsg-1build3 -> 1.34+dfsg-1ubuntu0.1.22.04.6 |  |  | 3 | 1 | Nov 17 16:47 | 3 | 4 |
| tmux | 3.2a-4build1 -> 3.2a-4ubuntu0.3 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| udev | 249.11-0ubuntu3 -> 249.11-0ubuntu3.23 |  |  | 9 |  | Nov 17 16:47 | 9 | 9 |
| udisks2 | 2.9.4-1ubuntu2 -> 2.9.4-1ubuntu2.3 |  |  | 2 |  | Nov 17 16:47 | 2 | 2 |
| util-linux | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| uuid-runtime | 2.37.2-4ubuntu3 -> 2.37.2-4ubuntu3.6 |  |  | 3 | 2 | Nov 17 16:47 | 3 | 5 |
| xz-utils | 5.2.5-2ubuntu1 -> 5.2.5-2ubuntu1.2 |  |  |  | 1 | Nov 24 16:47 |  | 1 |

#### lnx-web01: apt packages with a fix

| Package | Installed -> newest in archive | P1 | P2 | P3 | P4 | Earliest due (MST) | Overdue | Due before C4 |
|---|---|---:|---:|---:|---:|---|---:|---:|
| apparmor | 3.0.4-2ubuntu2 -> 3.0.4-2ubuntu2.5 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| bzip2 | 1.0.8-5build1 -> 1.0.8-5ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| coreutils | 8.32-4.1ubuntu1 -> 8.32-4.1ubuntu1.4 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libapparmor1 | 3.0.4-2ubuntu2 -> 3.0.4-2ubuntu2.5 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libbz2-1.0 | 1.0.8-5build1 -> 1.0.8-5ubuntu0.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| liblzma5 | 5.2.5-2ubuntu1 -> 5.2.5-2ubuntu1.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| libprocps8 | 2:3.3.17-6ubuntu2 -> 2:3.3.17-6ubuntu2.1 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| libsodium23 | 1.0.18-1build2 -> 1.0.18-1ubuntu0.22.04.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| procps | 2:3.3.17-6ubuntu2 -> 2:3.3.17-6ubuntu2.1 |  |  |  | 1 | Nov 24 16:47 |  | 1 |
| python3-twisted | 22.1.0-2ubuntu2.7 -> 22.1.0-2ubuntu2.8 |  |  | 1 |  | Dec 03 07:55 |  | 1 |
| sed | 4.8-1ubuntu2 -> 4.8-1ubuntu2.1 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |
| xz-utils | 5.2.5-2ubuntu1 -> 5.2.5-2ubuntu1.2 |  |  | 1 |  | Nov 17 16:47 | 1 | 1 |

#### Snaps and kernel (no apt fix)

| Host | Package | Installed | P1 | P2 | P3 | P4 | Earliest due (MST) | Overdue | Due before C4 | Fix |
|---|---|---|---:|---:|---:|---:|---|---:|---:|---|
| lnx-app01 | linux-image-5.15.0-204-generic | 5.15.0-204.214 |  | 19 | 1913 | 592 | Nov 28 19:00 |  | 19 | none: 5.15.0-204 is the newest in jammy-updates/-security (2026-11-22) |
| lnx-app01 | lxd | 5.0.0-b0287c1 |  | 10 | 11 | 4 | Nov 10 16:47 | 21 | 25 | snap channel 5.0/stable has 5.0.11 (2026-11-01), or remove the snap |
| lnx-app01 | snapd | 2.54.4 |  | 1 | 5 |  | Nov 10 16:47 | 6 | 6 | deb snapd 2.78+ubuntu22.04 is already installed; the finding is the snapd *snap* 2.54.4 |
| lnx-web01 | linux-image-5.15.0-204-generic | 5.15.0-204.214 | 655 | 1018 | 763 | 88 | Nov 23 20:04 |  | 1673 | none: 5.15.0-204 is the newest in jammy-updates/-security (2026-11-22) |
| lnx-web01 | lxd | 5.0.0-b0287c1 | 16 | 5 | 4 |  | Nov 05 16:47 | 25 | 25 | snap channel 5.0/stable has 5.0.11 (2026-11-01), or remove the snap |
| lnx-web01 | snapd | 2.54.4 | 5 | 1 |  |  | Nov 05 16:47 | 6 | 6 | deb snapd 2.78+ubuntu22.04 is already installed; the finding is the snapd *snap* 2.54.4 |

## 4. Decisions needed before Cycle 3 can be scheduled

| # | Decision | Who | Needed by | Notes |
|---|---|---|---|---|
| D-1 | **Cycle 3 go-ahead and approver** for Sat 2026-11-28 19:00-22:00 MST, scope as in section 2 (or a narrower one, e.g. P1-P3 only) | Spencer (approver), or Ryan | before the Nov 28 pre-cycle report | Approving `scope=all` on lnx-app01 means 179 packages in one run |
| D-2 | **lxd: `snap remove lxd` vs one-off `snap refresh lxd` (5.0/stable -> 5.0.11)**, with a snapshot first. Same for the snapd snap (2.54.4; deb 2.78 is already in use). POAM-001 remedy. | Spencer + Ryan (POAM-001 says decide by 2026-11-28) | Nov 28; **sooner if D-3 = emergency window** | lxd is unused (no containers, daemon inactive). Remove is simplest and closes all 50 open lxd findings plus EXC-001's 8. A refresh keeps lxd but breaks the D3 snap hold for one change. EXC-001 expires 2026-12-04. |
| D-3 | **lnx-web01 snap P1s (lxd 16, snapd 5), overdue since Nov 05:** emergency window this week, or wait for Nov 28 | Spencer or Ryan (policy `windows.emergency`) | now | Low exposure (EXC-001 mitigations), but P1 by policy |
| D-4 | **W8 injection on Mon 2026-11-23:** install WinRAR 6.22 on win-dc01 and 1-2 old Linux packages, to test detection, SLA clocks and the next cycle | Spencer + Ryan | before Mon Nov 23 | Not built yet. Changes the lab, so it needs an approval and the disk-io lock. It also gives win-dc01 Wazuh findings again (see D-6). It would add findings to the Cycle 3 scope. |
| D-5 | **New exception or POA&M for the no-fix kernel CVEs on 5.15.0-204** (web01 P1 655 due **Nov 23 20:04 MST**, P2 1,018 due Nov 28 20:04; app01 P2 19 due Nov 28 19:00) | requester Spencer -> approver Ryan (approver_rule), or the reverse | **Mon Nov 23 20:04 MST** (first P1 breach) | Exception max 14 days in the lab. A POA&M (remedy: next kernel ABI, checked weekly) avoids repeated renewals. |
| D-6 | **Is win-dc01's 0 findings accepted?** | Spencer | before scheduling | Proposed check (read-only): look up 7-Zip 26.06, PuTTY 0.85 and Firefox ESR 153.7.0 in NVD and add supplemental rows if needed. If W8 runs, the WinRAR findings show whether Windows detection still works. |
| D-7 | **SLA clock across a package rename** (kernel -202 -> -204 started new clocks on 2026-11-22) | Spencer + Ryan | before the Cycle 3 report | Either keep it (documented as a deviation) or change `update_ledger.py` to carry first_detected by (host, CVE) for kernel ABI packages. With a carry-over, the 655 web01 P1 would already be overdue. |
| D-8 | **Delete the `pre-patch-cycle2` snapshots on 621/622/631?** | Spencer | before the Cycle 3 snapshot is taken (Nov 28) | vmpool is ZFS, so PVE can only roll back to the **newest** snapshot. Once `pre-patch-cycle3` exists, rolling back to `pre-patch-cycle2` means destroying `pre-patch-cycle3` first. Cycle 2 is verified, so deleting them is low risk; `baseline-vuln` stays. |
| D-9 | **D3 snap hold**: `snap refresh --time` shows a hold until 2027-01-31 (DEVIATIONS D3 says 2027-01-20) | Spencer | low priority | Only a doc mismatch; fix the D3 row. Moot for lxd if D-2 = remove. |
| D-10 | POAM.md row POAM-001 still says "open: exception proposed"; EXC-001 was approved 2026-11-20 14:37 | whoever edits docs | with D-2 | Doc update only |
