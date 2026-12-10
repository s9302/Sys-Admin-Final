# C6 Plan of Action and Milestones (POA&M)

One row per weakness the program can't fix within its SLA. Every exception (`exceptions/EXC-NNN.md`) links one.
Rows are never deleted; a finished item is marked `completed` with the date and how it closed.

> OUTLINE (2026-12-10): the table below is the submission view. Counts are from `data/ledger.csv` after EXC-006 (851c9f4).
> Rubric: every open item justified, with risk, owner, planned date, compensating controls. `TODO` = fill in.

## Open items at submission

| POA&M ID | Weakness | Hosts / rows | Risk (priority) | Owner | Compensating controls | Planned date / milestone | Exception | Status |
|---|---|---|---|---|---|---|---|---|
| POAM-002 | Kernel 5.15.0-204 CVEs with no fixed version in Wazuh (D39); -208 available but maps no fixes (D60) | web01 + app01: 4,948 rows under EXC-005, 1,302 under EXC-006 | P1 web01 661 + 133; rest P2-P4 | TODO | only tcp/80 exposed on web01, no untrusted local users, key-only SSH, bpf/kptr/dmesg restricted, ksmbd absent, 0 KEV (`evidence/exceptions/EXC-005-kernel-nofix-check-20261202.txt`) | TODO: next Ubuntu kernel ABI that Wazuh maps -> next window; re-check weekly; exceptions expire 2026-12-16 | EXC-005, EXC-006 | open (excepted) |
| POAM-003 | libde265-0 / libaom3 fixes only in Ubuntu Pro (ESM), left after ImageMagick removal | app01: 19 rows | P2 1, P3 16, P4 2 | TODO | no installed package depends on them; no service uses them (TODO evidence) | TODO: remove both packages (no reverse deps) — date; else renew by 2026-12-16 | EXC-006 | open (excepted) |
| POAM-004 | Demo-only findings: jq, libjq1, unzip injected after final rescan (D58), tagged `test` | app01: 31 rows | P3 24, P4 7 | TODO | excluded from metrics; lab only | TODO: removed at decommission / rollback to demo-start (date) | none (test rows) | open (test) |

## Closed items
| POA&M ID | Weakness | Closed | How |
|---|---|---|---|
| POAM-001 | lxd snap 5.0.0 API flaws | 2026-11-30 (TODO confirm) | snaps removed: web01 2-e1 (2026-11-23, b5eb74b), app01 Cycle 3 (34bd230); EXC-001 closed |
| TODO | ImageMagick ESM-only (W8 injection) | 2026-12-05 | purged in Cycle 4 (575 rows), D57/f18b784 |

## History (rows as last maintained, before the outline)

| POA&M ID | Weakness | Host | CVE | Priority | Compensating control | Milestones (dates) | Scheduled completion | Status |
|---|---|---|---|---|---|---|---|---|
| POAM-001 | lxd snap 5.0.0 (Ubuntu 22.04 GA seed) has critical lxd API flaws, no fixed version in Wazuh; snaps held on purpose (D3) and outside the apt patch automation | lnx-web01, lnx-app01 | CVE-2026-34177, CVE-2026-34178, CVE-2026-34179, CVE-2026-28385 | P1 (lnx-web01), P2 (lnx-app01) | lxd daemon inactive, no TCP listener, socket root:lxd 0660, group lxd empty, no containers (EXC-001; `evidence/exceptions/EXC-001-lxd-check-20261120.txt`) | 2026-11-20 exception EXC-001 proposed (Spencer) · 2026-11-20 EXC-001 approved by Ryan, expires 2026-12-04 · by 2026-11-28 decision on remedy: `snap remove lxd` (unused) or one-off `snap refresh lxd` under a change, with snapshot first · 2026-11-23 remedy decided: remove (D-2) · 2026-11-23 lnx-web01 done in emergency change 2-e1 (b5eb74b), its lxd/snapd findings remediated · 2026-11-28 Cycle 3 window: remove on lnx-app01, rescan, confirm closed | 2026-11-28 | open: EXC-001 approved until 2026-12-04; lnx-web01 closed 2026-11-23, lnx-app01 due 2026-11-28 |
| POAM-002 | Kernel CVEs that Wazuh reports against the newest jammy kernel 5.15.0-204 with no fixed version (D39); the next ABI from jammy-updates/-security is the only remedy | lnx-web01, lnx-app01 | 1,692 rows due before Cycle 4 (EXC-002 front matter); the 3,356 P3/P4 rows due Dec 06-14 follow the same plan | P1 (lnx-web01 655), P2 (web01 1,018, app01 19) | only tcp/80 exposed on web01, no untrusted local users, key-only SSH, bpf/kptr/dmesg restricted, ksmbd not installed, no BT/Wi-Fi, 0 KEV (EXC-002; `evidence/exceptions/EXC-002-kernel-nofix-check-20261123.txt`) | 2026-11-23 EXC-002 requested (Ryan), approved by Spencer before the first P1 breach (20:04 MST), expires 2026-12-07 · 2026-11-23 EXC-003 requested (Spencer), approved by Ryan ~20:50 MST for 43 rows EXC-002 missed (8 P1 breached 20:04 MST), expires 2026-12-07 · 2026-11-30 EXC-004 requested (Spencer) for all 3,372 open no-fix kernel rows (89 web01 P1 breached 2026-11-29), approved by Ryan 2026-12-01 12:54 MST, applied 2026-12-02, expires 2026-12-07 · 2026-12-02 EXC-005 renews all 4,948 rows to 2026-12-16 after a fresh review (requested by Spencer, approved by Ryan) · at each pre-cycle report from 2026-11-28: check jammy-updates/-security for a kernel newer than 5.15.0-204 · once the next ABI is out: patch in the next window (canary first), rescan, close the rows · by 2026-11-28: decide D-7 (SLA clock across the ABI rename) and whether to set `kernel.unprivileged_userns_clone=0` · before EXC-002 expires: renew with a new review, or let the rows go overdue | when Ubuntu ships the next jammy kernel ABI (re-check 2026-11-28, 2026-12-05) | open: EXC-005 approved until 2026-12-16 |
