# Cycle 3 decisions D-1 to D-10: outcomes

Decided by Spencer Smith on Mon 2026-11-23 between 19:00 and 19:45 MST ("do D-3 and D-5 now", then "do the rest").
Recorded by Claude. The decision list is in `scope-draft.md` (2bd37ef). Where the draft named Ryan Rushton as
co-decider, his confirmation is requested in the coordination CHANGELOG.

| # | Decision | Outcome | Evidence / commit |
|---|---|---|---|
| D-1 | Cycle 3 go-ahead and approver | **Approved by Spencer Smith** for Sat 2026-11-28 19:00-22:00 MST. Scope: `scope=all` on lnx-app01 and lnx-web01 (as in the draft, re-computed at the Nov 28 pre-cycle report, now including the W8 packages), the lxd/snapd/core20 snap removal on lnx-app01 (D-2), and win-dc01 apps if any WinRAR finding is still open. Kernel no-fix rows stay under EXC-002 | `evidence/cycle3/change-record.md` |
| D-2 | lxd: remove or refresh | **Remove** (`snap remove --purge` lxd, core20, snapd snap; deb snapd stays). Done on lnx-web01 in emergency change 2-e1; lnx-app01 in the Cycle 3 window with `playbooks/emergency-snap-remove.yml -e target=lnx-app01` after the apt run | b5eb74b, `evidence/cycle2-e1/change-record.md` |
| D-3 | lnx-web01 snap P1s: emergency now or Nov 28 | **Emergency now**: done 2026-11-23 19:00 MST, 35 findings remediated (21 P1) | b5eb74b |
| D-4 | W8 injection | **Approved and done** 2026-11-23: WinRAR 6.22 on win-dc01, ghostscript on both Linux hosts, imagemagick on lnx-app01 | `docs/INJECTIONS.md` |
| D-5 | Exception for no-fix kernel CVEs on 5.15.0-204 | **EXC-002 approved** (requester Ryan Rushton, approver Spencer Smith, expires 2026-12-07), applied 01:58Z before the first P1 breach; POAM-002 | f89af59, ec29e49 |
| D-6 | Accept win-dc01's 0 findings | **Accepted.** NVD agrees for 7-Zip 26.06, PuTTY 0.85 and Firefox ESR 153.7, and the WinRAR injection proved Windows detection works. No supplemental rows: NVD lists no CVE affecting these versions, so `reconcile.md`'s 3 coverage-gap lines for them are expected and explained here | 3019a82, `docs/INJECTIONS.md` |
| D-7 | SLA clock across a package rename (kernel -202 -> -204) | **Keep the new clocks** (no carry-over). `update_ledger.py` is unchanged, history isn't rewritten, and the ledger key stays (host, cve, package) as the brief defines. Recorded as deviation D44. The report states both views: with carry-over, the 655 web01 P1 would have been overdue since 2026-11-05 | `docs/DEVIATIONS.md` D44 |
| D-8 | Delete `pre-patch-cycle2` snapshots | **Deleted** on 621, 622 and 631 (2026-11-24T02:2xZ), before `pre-inject-cycle3` was taken. Kept: `baseline-vuln` (all), `pre-patch-cycle1` (621/622), `pre-emerg-snaps1` (622), `pre-inject-cycle3` (all) | CHANGELOG 2026-11-23 |
| D-9 | D3 snap hold date | **Fixed**: the D3 row now points to D38 (the hold really ends 2027-01-31). The C6-STATUS reminder stays at 2027-01-20 (the safer, earlier date) | `docs/DEVIATIONS.md` |
| D-10 | POAM-001 / EXC-001 status in the docs | **Updated**: EXC-001 approved 2026-11-20 (expires 2026-12-04); POAM-001 milestones show web01 closed by 2-e1 and app01 due in Cycle 3 | `docs/POAM.md`, `docs/SLA-EXCEPTIONS.md` |
