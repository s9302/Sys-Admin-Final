# C6 metrics and the findings ledger
This page documents how we tracked findings and computed metrics in the Patch and Vulnerability Management project. We kept a single record of all findings in `data/ledger.csv`. This was the record across all cycles. We used `scripts/update_ledger.py` after each rescan to make the changes it alo saves a snapshot every cycle in `evidence/ledger/ledger-cycle<label>.csv`. `scripts/metrics.py` was used to score every metric using the snapshots from before. It put all of the data into `evidence/metrics/` (`metrics.csv`, `metrics.xlsx`, one PNG per metric).

These are the commands that you run each each cycle in order to get all of the findings. 
```
scripts/export_findings.py --csv evidence/cycleN/findings-raw.csv --summary evidence/cycleN/summary.md
ansible-playbook playbooks/credcheck.yml -e cycle=N
scripts/reconcile.py --findings evidence/cycleN/findings-raw.csv --credcheck-dir evidence/cycleN --out evidence/cycleN/reconcile.md
scripts/prioritize.py --findings evidence/cycleN/findings-raw.csv --out-dir evidence/cycleN
scripts/update_ledger.py --cycle N --ranked evidence/cycleN/findings-ranked.csv --credcheck-dir evidence/cycleN \
    --patch-run evidence/cycleN/patch-run-<id>.json [--patch-run ...]
scripts/metrics.py
```

## Ledger
This is how the ledger was managed:
Key: (host, cve, package). Columns: installed_version, severity, cvss_score, kev, risk, first_detected, sla_start,
priority, due, status, remediated_at, remediated_cycle, exception_id, test, first_cycle, last_seen, last_seen_cycle,
closed_reason.

| Event in a rescan | Ledger change |
|---|---|
| Key not in the ledger | added as `open`. first_detected comes from the rescan; sla_start = max(first_detected, program_start); due = sla_start + sla_hours[priority] |
| Open key present again | priority, severity, risk and kev refreshed; due recomputed from the unchanged sla_start |
| Open key missing, but credcheck shows the package still installed at the same version | `withdrawn`: the scanner stopped reporting it and nothing was fixed. Never counted as remediated |
| Open key missing, package changed or removed | `remediated`, with remediated_at = rescan time and remediated_cycle = cycle. Only applies if the rescan is newer than the end of every patch run given; otherwise the script stops ("rescan stale") and writes nothing |
| Remediated or withdrawn key present again | `reopened`, sla_start = rescan time (a new clock); first_detected kept |
| Exception key present | stays `exception` with its exception_id |

Statuses: `open`, `reopened`, `exception`, `remediated`, `withdrawn`. `withdrawn` isn't in the brief. It was added
because 2,164 kernel findings disappeared on 2026-11-19 while the package stayed unchanged (docs/DEVIATIONS.md D32).

**Rollback tests:** rows created or reopened by a test run (`update_ledger.py --test`) are tagged `test=true` and left
out of every metric.

**Seed:** on 2026-11-20 the ledger was seeded from `evidence/cycle0/findings-ranked.csv` (cycle 0, rescan time
2026-11-03T23:47Z). Cycle 1 was then replayed from `evidence/cycle1/findings-ranked.csv` with its patch run
(`patch-run-20261104T045827Z.json`, finished 2026-11-04T06:13:36Z; rescan 2026-11-04T06:17Z). The result was 33,845 ->
12,161 open and 28,686 remediated, matching `evidence/cycle1/REPORT.md`.

## Metric formulas

Each metric is computed per cycle snapshot, overall and per host. `T` = the snapshot time (newest `last_seen`).
"Open" means status open or reopened.

| Metric | Formula |
|---|---|
| open_by_severity, open_by_priority, open_total | count of open rows by severity (no CVSS = Unscored), by priority, and in total |
| exceptions_open | count of rows with status exception (reported separately; never counted as remediated) |
| closed_this_cycle | rows remediated in this snapshot that were not remediated in the previous one |
| withdrawn_this_cycle | the same, for withdrawn |
| closed_by_priority | closed_this_cycle by priority |
| mttr_hours, mttr_days | mean(remediated_at - sla_start) over closed_this_cycle |
| mttr_hours_cumulative | the same over every remediated row so far |
| within_sla_pct | 100 x count(remediated_at <= due) / count, over closed_this_cycle |
| within_sla_pct_cumulative | the same over every remediated row so far |
| open_overdue | open rows with due < T |
| total_risk | sum of risk over open rows (unscored rows add 0) |

remediated_at is the rescan time, so it's an upper bound: the fix happened at or before it.

## Known effects on the numbers

- **Kernel upgrades (D25):** findings are keyed on the package name, and Ubuntu kernels have versioned package names.
  So a kernel upgrade closes every finding on the old package and opens findings on the new one.
- **Wazuh re-stamped detected_at on 2026-11-19 (D31):** prioritize.py takes the earlier of Wazuh's and the ledger's
  first_detected, so old findings keep their Cycle 0 clock.
- **Lab off 2026-11-11 to 2026-11-18 (D26):** no scans ran. Findings that came due that week show as overdue in the
  next snapshot (`2-pre`).
- **Metrics before 2026-11-20:** the Phase 7 `metrics.csv` used first_detected as the clock start and per-cycle
  ranked files. Those metrics were regenerated from the ledger, so Cycle 1 MTTR is now 6.5 h, measured from
  program_start instead of from Wazuh's first detection (D35).
