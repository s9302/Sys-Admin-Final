# C6 Vulnerability Management Standard

> OUTLINE: each section lists what it must say and where the detail already is. `TODO` = write as policy ("must/shall").
> Numbers come from `config/policy.yml`; keep them identical.

## 1. Purpose
- TODO: why the standard exists (find, rank, fix or formally accept vulnerabilities within a deadline, with evidence).

## 2. Scope
- In scope: lnx-app01, lnx-web01 (Ubuntu 22.04), win-dc01 (Server 2022) — OS packages and installed applications.
- Infrastructure (lab-gw01, ansible-ctl01): TODO decide — managed but not in the scanned fleet? say so.
- Out of scope: Proxmox host, Wazuh manager (owned by others). Snaps: in scope since D3/POAM-001 (TODO confirm wording).
- Asset register: `inventory/assets.yml` (criticality, exposure, owner).

## 3. Roles and responsibilities
| Role | Who | Responsibilities |
|---|---|---|
| Program owner / patch operator | TODO (Spencer?) | TODO |
| Approver / reviewer | TODO (Ryan?) | TODO |
| Exception requester / approver | either; approver = the teammate who did not request it (`approver_rule`) | |
| Change approver (windows) | Spencer or Ryan go-ahead, recorded in `evidence/cycleN/change-record.md` | |
| Automation (AI assistant) | runs playbooks only within approved windows | TODO see FINAL-REPORT sec 6 |

## 4. Scanning
- Tool: Wazuh 4.14.9 agents (authenticated, in-OS inventory) on all three hosts; read-only export via `c6-reader`.
- Cadence: TODO state it — continuous agent inventory; export + ledger update before every window and after every change;
  daily SLA watch 06:30 (`scripts/sla_watch.sh`).
- Rescan after every change, held until inventory matches a fresh package manifest (`wait_findings_current.py`).
- Credential/coverage check every scan: `playbooks/credcheck.yml`, `reconcile.py` (false positives, stale rows, coverage gaps).

## 5. Prioritization

Every finding gets a priority (P1 to P4) and a fix-by date. The priority comes from three things: how bad the
flaw is (CVSS), how much the host matters and how reachable it is (assets.yml), and whether attackers use the flaw
(CISA KEV) or are likely to (FIRST EPSS). `scripts/prioritize.py` applies the scheme; `tests/test_prioritize.py`
checks every boundary.

```
cd /opt/c6 && sudo -u svc-ansible scripts/prioritize.py \
    --findings evidence/cycle0/findings-raw.csv --assets inventory/assets.yml --out-dir evidence/cycle0
```

### The scheme

```
risk = CVSS base score x criticality multiplier x exposure multiplier + EPSS bonus
```

| Input | Values | Source |
|---|---|---|
| CVSS base score | 0.0-10.0 | Wazuh, per finding (`cvss_score`; Wazuh writes -1 when it has no score yet) |
| Criticality multiplier | High 1.5, Medium 1.2, Low 1.0 | `inventory/assets.yml` |
| Exposure multiplier | Exposed 1.3, Internal 1.0 | `inventory/assets.yml`, evidence in `evidence/inventory/exposure-nmap.txt` |
| EPSS bonus | EPSS >= 0.50: +3; >= 0.10: +2; >= 0.01: +1; else (or no EPSS score) 0 | FIRST EPSS API |
| KEV | on the list or not | CISA Known Exploited Vulnerabilities catalog |

Risk is rounded to 2 decimals, then banded. Bands are half-open, so there are no gaps between them:

| Priority | Rule | Fix within (from `sla_start`, see below) |
|---|---|---|
| P1 | on KEV (whatever the risk, even unscored), or risk >= 13 | 48 hours |
| P2 | 9 <= risk < 13 | 7 days |
| P3 | 5 <= risk < 9, or **unscored** (no CVSS) and not on KEV | 14 days |
| P4 | risk < 5 | 21 days |

Notes:
- **Unscored** findings have no risk value. They are placed at P3, flagged `unscored=True`, and also written to
  `findings-unscored.csv`. They do not get the asset multipliers, so an unscored CVE has the same priority on every
  host until Wazuh scores it.
- **Rows** are one per (host, CVE, package), as exported. One CVE in a source package (for example systemd) shows up
  once per binary package, so counts are of package findings, not distinct fixes.
- **Feeds** are downloaded once per day and cached in `data/feeds/YYYY-MM-DD/` (`kev.json`, `epss.json`,
  `manifest.json` with URLs, KEV sha256, catalog version and EPSS model date). `--feeds-date YYYY-MM-DD --offline`
  reruns a past day with no network; the Cycle 0 offline rerun was byte-identical.
- The highest possible risk without KEV is 10 x 1.5 x 1.3 + 3 = 22.5. A CVSS 10 flaw on a Low, Internal host with
  no EPSS bonus is 10.0, so P2: on that host only KEV or a high EPSS score pushes it to P1.

- **Numbers live in `config/policy.yml`** (since 2026-11-20): multipliers, EPSS thresholds, bands, KEV and
  unscored priorities, SLA hours and `program_start`. `prioritize.py` hard-codes none of them. One test changes a band
  in a copy of the policy and checks that the result moves.

### Worked example: CVE-2025-0411 on win-dc01 (Cycle 0)

7-Zip before 24.09 does not pass the Mark-of-the-Web flag to files it extracts, so Windows skips its warning on
downloaded files. win-dc01 has 7-Zip 23.01 installed (one of the deliberately outdated apps).

| Step | Value | Where it comes from |
|---|---|---|
| CVSS base score | 7.0 | Wazuh finding (`findings-raw.csv`) |
| x criticality | x 1.5 | win-dc01 is High (domain controller) |
| x exposure | x 1.0 | win-dc01 is Internal (no DNAT to it in the WAN scan) |
| = | 10.5 | |
| + EPSS bonus | + 2 | EPSS 0.47574 (model date 2026-11-03), which is >= 0.10 but < 0.50 |
| **risk** | **12.5** | band P2 (9 <= 12.5 < 13) |
| KEV? | yes, added 2025-02-06 | CISA catalog 2026.11.03 |
| **priority** | **P1** | KEV overrides the P2 band |
| due | 2026-11-05T23:47:00Z | sla_start = program_start 2026-11-03T23:47:00Z (first detected 19:45:46Z, earlier) + 48 h. The Cycle 0 file shows 2026-11-05T19:45:46Z (old rule) |

Without KEV this would be P2 with 7 days to fix. Because attackers are known to use it, it gets 48 hours.

#### The same CVE on two hosts

CVE-2026-15059 (systemd, CVSS 5.5, EPSS 0.00163 so no bonus, not on KEV) is on both Ubuntu hosts:

| Host | Criticality x exposure | Risk | Priority | Due |
|---|---|---|---|---|
| lnx-web01 | High 1.5 x Exposed 1.3 | 5.5 x 1.95 = 10.725, stored as 10.72 | P2 | 7 days |
| lnx-app01 | Low 1.0 x Internal 1.0 | 5.5 | P3 | 14 days |

(10.725 is stored as 10.72 because of binary floating point; it does not cross a band.)

Across Cycle 0, all 10,246 CVEs scored on both Ubuntu hosts have a higher risk on lnx-web01. 9,975 of them also get
a higher priority there; the other 271 stay in the same band on both hosts (245 are P4 on both, 22 are P1 on both
because of KEV, 4 are P3 on both).

### Cycle 0 result

See `evidence/cycle0/ranked.md`. In short: 33,845 findings, P1 6,224, P2 9,241, P3 15,715, P4 2,665; 154 KEV
findings (113 CVEs); 3,648 unscored.

## 6. Remediation SLAs

Every finding gets a priority (P1-P4) and a due date. It must be remediated by that date, or covered by an approved,
time-limited exception with a compensating control and a POA&M entry (section 9). The numbers come from
`config/policy.yml`, and every script reads them from there.

| Priority | Lab SLA | Production equivalent | Typical cause |
|---|---|---|---|
| P1 | 48 hours | 15 days | On CISA KEV, or risk >= 13 (e.g. CVSS 7+ on the exposed web server) |
| P2 | 7 days (168 h) | 30 days | Risk 9 to < 13 |
| P3 | 14 days (336 h) | 90 days | Risk 5 to < 9, or no CVSS score yet (unscored) |
| P4 | 21 days (504 h) | 180 days or accept the risk | Risk < 5 |

The lab SLAs are compressed, so a five-week project can show several cycles meeting or missing them. How the priority is
computed is in section 5.

### SLA clock

`sla_start = max(first_detected, program_start)`, `due = sla_start + sla_hours[priority]`.

- **program_start** is the Cycle 0 export, 2026-11-03T23:47:00Z. The Wazuh agents ran for weeks before the program
  existed, so a finding detected before the program began starts its clock at program_start. Otherwise every finding
  would already be overdue on day one.
- **first_detected** is the earlier of Wazuh's `detected_at` and the ledger's value, because Wazuh re-stamped every
  `detected_at` on 2026-11-19 after the host recovery (docs/DEVIATIONS.md D31).
- A finding that comes back after it was remediated (`reopened`) gets a new clock from the rescan that saw it again.

The inputs also include `data/findings-supplemental.csv` (credcheck findings for apps Wazuh misses), and `ranked.md`
now lists everything overdue. The Cycle 0 files in section 5 were made before this change (due counted from first_detected)
and are kept as they were. `data/ledger.csv` holds the due dates under the current rule.

## 7. Patch windows and change control

| Window | When | Who decides |
|---|---|---|
| Standard | Saturday 19:00-22:00 America/Denver | Scope posted in the pre-cycle report; go-ahead from Spencer or Ryan, recorded in `evidence/cycleN/change-record.md` |
| Emergency | Any time within a P1's 48-hour SLA | Spencer or Ryan, when a P1 (usually a new KEV entry) is due before the next Saturday |

- Order inside a window: Linux canary (lnx-app01), 60-minute soak + alert check, lnx-web01, then win-dc01 apps, then the
  Windows cumulative update. Health checks gate each step and stop the run (`playbooks/patch-linux.yml`,
  `playbooks/patch-windows.yml`).
- Scope rule: TODO (scope as approved; growth after a feed update needs a new go-ahead — D54).

## 8. Rollback
- Before every change: VM snapshot `pre-patch-cycle<N>` (`pve-snapshot.yml`) + package manifests.
- Package rollback (`rollback-linux.yml mode=package`), snapshot rollback (`mode=snapshot`), Windows `rollback-windows.yml`.
- Tested: `evidence/rollback-tests/`, demo run 2026-12-09. ZFS limit: rollback only to the newest snapshot (D28).
- Snapshot retention: TODO rule (kept until the next cycle is verified / owner says delete).

## 9. Exceptions and POA&M

An exception lets a finding stay open past its due date for a limited time. It is used only when one of these holds:

- **No fix available:** the vendor has not released one (this includes fixes that exist only in Ubuntu ESM, which the lab
  does not have).
- **Fix breaks function:** the fix was tested and breaks something the host must do.
- **Canary failure:** the fix failed on the canary and needs investigation before it goes further.
- **Outside the patch mechanism:** the component can't be patched by the program's automation without a separate
  change. For example, snaps are deliberately held (D3) and the playbooks patch apt packages only.

Rules:

1. One file per exception: `exceptions/EXC-NNN.md`, copied from `exceptions/EXC-TEMPLATE.md`. The YAML front matter is
   what `scripts/apply_exception.py` reads.
2. **Approver is the teammate who did not request it** (`policy.yml: exceptions.approver_rule`). Claude may draft one,
   but a human requests it and the other human approves it.
3. **At most 14 days** in the lab (`max_days_lab`; production 90). The expiry is fixed at approval. Renewing means a new
   exception with a new review.
4. Every exception names a **compensating control and how it was verified**, and links a **POA&M** entry in `docs/POAM.md`
   with dated milestones.
5. While approved and unexpired, the ledger rows get `status=exception` and `exception_id=EXC-NNN`
   (`scripts/apply_exception.py`). On expiry they go back to `open` with their original due date, so they show as overdue.
6. **Metrics:** exceptions are reported separately (`exceptions_open`). They never count as remediated and are not in
   MTTR or % within SLA. If the finding later closes through a real fix, it counts as remediated at that rescan.

### Exception register

| ID | Findings | Status | Requested | Approved | Expires | POA&M |
|---|---|---|---|---|---|---|
| EXC-001 | lxd snap 5.0.0 on lnx-web01 and lnx-app01: 8 findings (3 P1, 4 P2, 1 P3), all past due | approved (web01's 4 remediated 2026-11-23 by 2-e1; app01's 4 still covered) | 2026-11-20, Spencer Smith | 2026-11-20, Ryan Rushton | 2026-12-04 | POAM-001 |
| EXC-002 | kernel 5.15.0-204, no fix: 1,692 findings on lnx-web01 (655 P1, 1,018 P2) and lnx-app01 (19 P2), due before Cycle 4 | approved | 2026-11-23, Ryan Rushton | 2026-11-23, Spencer Smith | 2026-12-07 | POAM-002 |
| EXC-003 | kernel 5.15.0-204, no fix: 43 findings EXC-002 missed (re-scored or new): lnx-web01 12 P1 + 30 P2, lnx-app01 1 P2; 8 P1 already breached 2026-11-23 20:04 MST | approved (8 P1 breached before approval) | 2026-11-23, Spencer Smith | 2026-11-23, Ryan Rushton | 2026-12-07 | POAM-002 |
| EXC-004 | kernel 5.15.0-204, no fix: all 3,372 open rows (lnx-app01 P2 6, P3 1,822, P4 631; lnx-web01 P1 89, P2 77, P3 659, P4 88), incl. 89 web01 P1 breached 2026-11-29 12:52 MST (D56) | approved (89 P1 breached before approval); applied to the ledger 2026-12-02 | 2026-11-30, Spencer Smith | 2026-12-01 12:54 MST, Ryan Rushton (CHANGELOG via rustic-claude; front matter recorded 2026-12-02, 63a3eab) | 2026-12-07 | POAM-002 |
| EXC-005 | renewal of EXC-002/003/004: the same 4,948 no-fix kernel 5.15.0-204 rows, fresh review 2026-12-02 | approved; applied 2026-12-02 (rows moved from EXC-002/003/004) | 2026-12-02, Spencer Smith | 2026-12-02, Ryan Rushton (a521745) | 2026-12-16 | POAM-002 |
| EXC-006 | no public fix: 1,321 open rows (kernel 5.15.0-204 1,302, libde265-0 14, libaom3 5) not listed in EXC-005, incl. kernel CVEs added as new ledger keys by `watch-2026-12-08` (lnx-web01 P1 133, P2 162, P3 325, P4 31; lnx-app01 P2 12, P3 497, P4 161) | approved; applied 2026-12-09 | 2026-12-09, Spencer Smith | 2026-12-09 12:17 MST, Ryan Rushton (851c9f4) | 2026-12-16 | POAM-002 |

## 10. Metrics and reporting
- Per cycle: open by severity/priority, overdue, % closed within SLA, MTTR, total risk, KEV open (`docs/METRICS.md`).
- Before/after report per cycle and final (`docs/BEFORE-AFTER.md`).

### Daily SLA watch (W9)

Every day the lab is up, `scripts/sla_watch.sh` runs at 06:30 America/Denver from c6admin's crontab on ansible-ctl01:
export (Wazuh indexer, read-only) -> `prioritize.py` (that day's KEV/EPSS feeds, cached; falls back to the newest cache
with `--offline`) -> `update_ledger.py --cycle watch-YYYY-MM-DD` -> `scripts/sla_watch_report.py`, then it commits the
result (secret scan first).

- Output: `evidence/sla-watch/YYYY-MM-DD.md` (counts, every finding due within 48 h, everything overdue, exceptions
  coming due) plus `YYYY-MM-DD-due.csv` (full row list) and `YYYY-MM-DD.log`.
- **Emergency flag:** any P1 due before the next standard window (Saturday 19:00) is listed under "EMERGENCY WINDOW
  NEEDED". A person still has to give the go-ahead (`windows.emergency`).
- The daily ledger snapshot is not kept (`ledger-cyclewatch-*.csv` is deleted), so `metrics.py` stays per cycle.
- The watch never forces the ledger: while a patch/rollback/injection playbook runs it skips the update, and if
  `update_ledger.py` refuses (findings vanished with no `--patch-run`), the report is built from the current ledger and
  says why.
- Run by hand: `cd /opt/c6 && scripts/sla_watch.sh [--no-commit]`.

## 11. Review
- TODO: who reviews this standard and when.
