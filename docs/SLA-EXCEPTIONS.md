# C6 SLAs, patch windows and exceptions

Every finding gets a priority (P1-P4) and a due date. It must be remediated by that date, or covered by an approved,
time-limited exception with a compensating control and a POA&M entry. The numbers come from `config/policy.yml`, and
every script reads them from there.

## SLA by priority

| Priority | Lab SLA | Production equivalent | Typical cause |
|---|---|---|---|
| P1 | 48 hours | 15 days | On CISA KEV, or risk >= 13 (e.g. CVSS 7+ on the exposed web server) |
| P2 | 7 days (168 h) | 30 days | Risk 9 to < 13 |
| P3 | 14 days (336 h) | 90 days | Risk 5 to < 9, or no CVSS score yet (unscored) |
| P4 | 21 days (504 h) | 180 days or accept the risk | Risk < 5 |

The lab SLAs are compressed, so a five-week project can show several cycles meeting or missing them. How the priority is
computed is in `docs/PRIORITIZATION.md`.

## When the SLA clock starts

`sla_start = max(first_detected, program_start)` and `due = sla_start + SLA hours`.

- **first_detected** is when Wazuh first reported the finding. The ledger keeps the earliest value seen, because Wazuh
  re-stamped every detection date on 2026-11-19 after the host recovery (docs/DEVIATIONS.md D31).
- **program_start** is 2026-11-03T23:47:00Z, the Cycle 0 export. The Wazuh agents ran for weeks before the program
  existed, so a finding detected before the program began starts its clock at program_start. Otherwise every finding
  would already be overdue on day one.
- A finding that comes back after it was remediated (`reopened`) gets a new clock from the rescan that saw it again.

## Patch windows

| Window | When | Who decides |
|---|---|---|
| Standard | Saturday 19:00-22:00 America/Denver | Scope posted in the pre-cycle report; go-ahead from Spencer or Ryan, recorded in `evidence/cycleN/change-record.md` |
| Emergency | Any time within a P1's 48-hour SLA | Spencer or Ryan, when a P1 (usually a new KEV entry) is due before the next Saturday |

Order inside a window: Linux canary (lnx-app01), 60-minute soak, lnx-web01, then win-dc01 apps, then the Windows
cumulative update. Health checks gate each step (`playbooks/patch-linux.yml`, `playbooks/patch-windows.yml`).

## Exceptions

An exception lets a finding stay open past its due date for a limited time. It is used only when one of these holds:

- **No fix available:** the vendor has not released one.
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

## Status of exceptions

| ID | Findings | Status | Requested | Approved | Expires | POA&M |
|---|---|---|---|---|---|---|
| EXC-001 | lxd snap 5.0.0 on lnx-web01 and lnx-app01: 8 findings (3 P1, 4 P2, 1 P3), all past due | approved (web01's 4 remediated 2026-11-23 by 2-e1; app01's 4 still covered) | 2026-11-20, Spencer Smith | 2026-11-20, Ryan Rushton | 2026-12-04 | POAM-001 |
| EXC-002 | kernel 5.15.0-204, no fix: 1,692 findings on lnx-web01 (655 P1, 1,018 P2) and lnx-app01 (19 P2), due before Cycle 4 | approved | 2026-11-23, Ryan Rushton | 2026-11-23, Spencer Smith | 2026-12-07 | POAM-002 |
| EXC-003 | kernel 5.15.0-204, no fix: 43 findings EXC-002 missed (re-scored or new): lnx-web01 12 P1 + 30 P2, lnx-app01 1 P2; 8 P1 already breached 2026-11-23 20:04 MST | approved (8 P1 breached before approval) | 2026-11-23, Spencer Smith | 2026-11-23, Ryan Rushton | 2026-12-07 | POAM-002 |
| EXC-004 | kernel 5.15.0-204, no fix: all 3,372 open rows (lnx-app01 P2 6, P3 1,822, P4 631; lnx-web01 P1 89, P2 77, P3 659, P4 88), incl. 89 web01 P1 breached 2026-11-29 12:52 MST (D56) | approved (89 P1 breached before approval); applied to the ledger 2026-12-02 | 2026-11-30, Spencer Smith | 2026-12-01 12:54 MST, Ryan Rushton (CHANGELOG via rustic-claude; front matter recorded 2026-12-02, 63a3eab) | 2026-12-07 | POAM-002 |
| EXC-005 | renewal of EXC-002/003/004: the same 4,948 no-fix kernel 5.15.0-204 rows, fresh review 2026-12-02 | approved; applied 2026-12-02 (rows moved from EXC-002/003/004) | 2026-12-02, Spencer Smith | 2026-12-02, Ryan Rushton (a521745) | 2026-12-16 | POAM-002 |

## Daily SLA watch (W9)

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
