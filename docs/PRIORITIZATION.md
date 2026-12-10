# C6 vulnerability prioritization

Every finding gets a priority (P1 to P4) and a fix-by date. The priority comes from three things: how bad the
flaw is (CVSS), how much the host matters and how reachable it is (assets.yml), and whether attackers use the flaw
(CISA KEV) or are likely to (FIRST EPSS). `scripts/prioritize.py` applies the scheme; `tests/test_prioritize.py`
checks every boundary.

```
cd /opt/c6 && sudo -u svc-ansible scripts/prioritize.py \
    --findings evidence/cycle0/findings-raw.csv --assets inventory/assets.yml --out-dir evidence/cycle0
```

## The scheme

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

## SLA clock

`sla_start = max(first_detected, program_start)`, `due = sla_start + sla_hours[priority]`. `program_start` is the
Cycle 0 export, 2026-11-03T23:47:00Z. The agents were running before the program existed, so a finding can't be late
for time before the program began. `first_detected` is the earlier of Wazuh's `detected_at` and the ledger's value,
because Wazuh re-stamped every `detected_at` on 2026-11-19 after the host recovery (docs/DEVIATIONS.md D31).
The inputs also include `data/findings-supplemental.csv` (credcheck findings for apps Wazuh misses), and `ranked.md`
now lists everything overdue. The Cycle 0 files below were made before this change (due counted from first_detected)
and are kept as they were. `data/ledger.csv` holds the due dates under the current rule.

## Worked example: CVE-2025-0411 on win-dc01 (Cycle 0)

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

### The same CVE on two hosts

CVE-2026-15059 (systemd, CVSS 5.5, EPSS 0.00163 so no bonus, not on KEV) is on both Ubuntu hosts:

| Host | Criticality x exposure | Risk | Priority | Due |
|---|---|---|---|---|
| lnx-web01 | High 1.5 x Exposed 1.3 | 5.5 x 1.95 = 10.725, stored as 10.72 | P2 | 7 days |
| lnx-app01 | Low 1.0 x Internal 1.0 | 5.5 | P3 | 14 days |

(10.725 is stored as 10.72 because of binary floating point; it does not cross a band.)

Across Cycle 0, all 10,246 CVEs scored on both Ubuntu hosts have a higher risk on lnx-web01. 9,975 of them also get
a higher priority there; the other 271 stay in the same band on both hosts (245 are P4 on both, 22 are P1 on both
because of KEV, 4 are P3 on both).

## Cycle 0 result

See `evidence/cycle0/ranked.md`. In short: 33,845 findings, P1 6,224, P2 9,241, P3 15,715, P4 2,665; 154 KEV
findings (113 CVEs); 3,648 unscored.
