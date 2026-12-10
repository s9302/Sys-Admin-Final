# pre: vulnerability findings by host and severity

Generated 2026-12-05 23:44 UTC from `wazuh-states-vulnerabilities-*` (agents 010, 011, 012) by `scripts/export_findings.py`.
Rows: one per (host, CVE, package), 5709 total, in `evidence/cycle4/pre/findings-raw.csv`.

| Host | Agent | Critical | High | Medium | Low | Other | Total | Unique CVEs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-web01 | 010 | 23 | 652 | 1295 | 227 | 356 | 2553 | 2542 |
| lnx-app01 | 011 | 28 | 756 | 1652 | 364 | 356 | 3156 | 2692 |
| (no findings) | 012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | | **51** | **1408** | **2947** | **591** | **712** | **5709** | **2692** |

Other = no severity yet (Wazuh reports "-" while a CVE is under evaluation and has no CVSS score); these rows have status under_evaluation.

**Warning:** no findings for agent(s) 012. Check the vulnerability feed sync and the agent's syscollector package inventory before using this baseline.

## Cycle 4 scope (pre-cycle report, 2026-12-05 16:43-17:00 MST)

Agents restarted 16:43 MST (lnx-app01, lnx-web01; win-dc01 WazuhSvc 23:43:45Z); `wait_findings_current.py` rc=0, 0 stale
(lnx-app01 3,156, lnx-web01 2,553 findings). Export rc=2 only for "no findings for agent 012". credcheck rc=0, reconcile:
5,709 ok, 0 stale/false positives, 3 known coverage gaps. Prioritize (today's feeds): P1 713, P2 1,133, P3 2,955, P4 908,
KEV 0. Ledger `4-pre`: new 0, open 761, under exception 4,948 (EXC-005), overdue 48.

Since Cycle 3 a Wazuh feed update (~2026-12-02 18:18Z) added about 325 rows (ledgers watch-12-03 and watch-12-05).
43 lnx-web01 P1 are overdue (33 with a fix, 10 kernel; due Fri 2026-12-04 11:18 MST or Sat 11:24 MST, D59), plus the 5 ImageMagick P2; the SLA watch flagged an emergency on Dec 3-5.

### Open rows by host (ledger 4-pre, excl. exceptions)

| Host | Group | P1 | P2 | P3 | P4 | Total | Tonight |
|---|---|---:|---:|---:|---:|---:|---|
| lnx-app01 | apt with a public fix | 0 | 9 | 74 | 5 | 88 | patched (15 packages) |
| lnx-app01 | ImageMagick set (ESM-only) | 0 | 5 | 388 | 182 | 575 | removed (approved purge, 11 packages) |
| lnx-app01 | kernel -204, new since EXC-005 | 0 | 7 | 11 | 1 | 19 | see the kernel decision |
| lnx-web01 | apt with a public fix | 42 | 18 | 0 | 0 | 60 | patched (13 packages) |
| lnx-web01 | kernel -204, new since EXC-005 | 10 | 6 | 3 | 0 | 19 | see the kernel decision |

(lnx-app01 libde265-0 / libaom3 rows are in the apt line but have no public fix; they stay open.)

### Packages (`patch_scope.py --scope all`, then checked against jammy-updates/-security)

- lnx-app01, 15 upgrades: git, git-man 1.18 -> 1.20; libdbi-perl; libevent-core-2.1-7; libgpgme11, python3-gpg -> 4.3;
  libicu70 -> 70.1-2ubuntu1.1; libsasl2-2/-modules/-modules-db -> 3ubuntu1.4; libslang2; libssl3, openssl -> 1.31;
  rsync -> 3.2.8-0ubuntu0.22.04.1; rsyslog -> 2ubuntu2.7. In scope but no public version: imagemagick set, libaom3,
  libde265-0, libheif1 (no change from `--only-upgrade`).
- lnx-web01, 13 upgrades: the same list without libdbi-perl and python3-gpg.
- No held package in scope (mariadb-*, samba*, openssh-*, sudo, wazuh-agent). Well under 300 per host.
- win-dc01: 0 Wazuh findings, **not in scope**.

### ImageMagick removal (approved, decision 1)

Dry run 2026-12-05: "will purge" exactly the 11 listed packages (`imagemagick-remove-dryrun.log`). It should close the
575 open rows of that set on lnx-app01, including the 5 overdue P2 (more than the ~410 estimated on Dec 1, because the
feed update added rows).

### Kernel: STOP condition, decision needed

`linux-image-5.15.0-208-generic` is now in jammy-updates (not jammy-security). Wazuh still reports every kernel CVE as
"Package default status" (no fix). `patch_scope.py --scope all` puts `linux-image-5.15.0-204-generic` in scope, and
`patch-linux.yml` maps that to the kernel meta packages, so the standard run would **install -208 on both hosts, reboot,
and purge the -204 ABI packages**. The purge is a package removal, which is a stop condition in the scope rule, and the
readiness report recommended leaving the kernel out:
- the 4,948 EXC-005 rows would "close" by package rename and Wazuh would open new rows on -208 (D39), with new SLA
  clocks, not covered by any exception, two days before the final rescan;
- -208 is not on jammy-security yet and Wazuh does not list it as a fix.

Prepared alternative: `findings-ranked-nokernel.csv` (5,709 -> 723 rows, kernel ABI rows removed) and
`patch-scope-nokernel.json`: the same apt packages, no kernel, no reboot expected. **Default if Spencer does not answer
before 18:53 MST: run the window with the no-kernel file** (narrower than the approved scope; no removal). The 38 open
kernel rows (lnx-web01 P1 10) then stay open and overdue unless an exception is added.

### Other checks

- EXC-004: approved by Ryan (CHANGELOG 2026-12-01 12:54), superseded by EXC-005 (approved 2026-12-02, until 2026-12-16).
  EXC-001: its rows were remediated in Cycle 3 (expired 2026-12-04, 0 rows affected).
- No locks held, no other C6 session; all 5 VMs running; newest snapshot on 621/622 `pre-patch-cycle3`.
