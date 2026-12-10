# Emergency change 4-e1 (2026-12-09)

Approved by Spencer Smith 2026-12-09 ~12:00 MST (policy `windows.emergency`), after a Wazuh feed update on 2026-12-08
added 4 findings with a public fix (the other 1,264 new rows are no-fix kernel CVEs, see EXC-006).

| Host | Change | Result |
|---|---|---|
| lnx-app01 (canary) | libexpat1 2.4.7-1ubuntu0.10 -> 0.13, libldb2 + python3-ldb 2:2.4.4-0ubuntu0.22.04.2 -> .3 | health ok, 15 min soak (as 2-e2, D53), no reboot; samba-libs and holds unchanged |
| lnx-web01 | libexpat1 -> 2.4.7-1ubuntu0.13 | health ok, HTTP 200, no reboot |

- `patch-linux.yml -e cycle=4-e1 -e scope=all -e findings_csv=evidence/cycle4-e1/pre/findings-e1.csv` (the 4 rows only),
  2026-12-09T19:00:54Z-19:18:14Z (12:00-12:18 MST), rc=0. Snapshots `pre-patch-cycle4-e1` on 621/622 (now newer than
  `demo-start`; delete it before any rollback to demo-start, D28).
- Rescan 19:20:08Z, ledger `4-e1`: **4 remediated** (incl. the lnx-web01 libexpat1 P1, closed before its 16:30 MST due
  time), 0 new. Open 1,352 = 1,321 no-public-fix rows (EXC-006 proposed) + 31 demo test rows.
- After the final numbers (ledger `final`), so metrics/BEFORE-AFTER were not re-run.
