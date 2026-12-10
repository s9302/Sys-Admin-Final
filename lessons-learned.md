# Lessons learned

> OUTLINE: notes under each prompt are raw material from the record (DEVIATIONS IDs). TODO: write in your own words.

## 1. What went well, and why (name actual decisions that paid off)
- Ledger keyed per host/CVE/package with SLA clock from `policy.yml` -> metrics consistent across all cycles.
- Canary + soak + health gates: TODO example where a gate stopped a bad change (demo health-gate failure; any real one?).
- Snapshot before every change + tested rollback (rollback tests, demo 2026-12-09).
- Baseline backups saved us after the Nov 11 host crash (D26-D28): rebuilt from Cycle 0 backups.
- `wait_findings_current.py` + `reconcile.py`: no rescan counted before inventory was current; 0 false positives.
- Removing unused software (lxd snaps, ImageMagick) instead of chasing ESM-only fixes: 575 rows in Cycle 4.
- TODO: pick 3-4 and say WHY each paid off.

## 2. What failed or took significantly longer than planned (be honest)
- Host SSD failure 2026-11-11: lab down a week, snapshots lost (D26-D27).
- Exceptions approved after P1 deadlines; breaches stay on record (D56: 172 web01 P1 on 2026-11-29).
- Wazuh feed updates changed scope right before windows (D54, D59); Cycle 3 ran two days late.
- Daily SLA watch flagged problems but only wrote a file; nobody was notified.
- Kernel CVEs with no fix dominated the numbers; kernel rename resets the clock (D25, D44).
- Tooling bugs: D47 metrics order, D57 exception renewal not saved, demo script would have installed a kernel.
- TODO: anything from your side (coordination, time, Windows coverage gaps).

## 3. What you would do differently if starting over (at least one concrete change)
- TODO choose: alerts that page a person (not a file); exception process started before the SLA runs out;
  pin the scanner feed / snapshot findings at scope approval; smaller fleet image with less unused software;
  backups off the host from day one.

## 4. One recommendation for a student taking this course next year
- TODO (one, specific).
