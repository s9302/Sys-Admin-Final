# Cycle 1 report - Linux patching (Phase 7), 2026-11-04

Result: **pass.** P1/P2 packages patched on lnx-app01 (canary), then lnx-web01. Every health check passed, the canary
raised no Wazuh alerts of level >= 10 during its 60-minute soak, and no rollback was needed. win-dc01 was out of scope.

Raw files: `patch-run-20261104T045827Z.json`, `patch-run.log`, dpkg/hold manifests, `findings-*.csv`, `summary.md`,
`ranked.md` (this directory) and `evidence/metrics/`.

## What was patched
| | lnx-app01 (canary) | lnx-web01 |
|---|---:|---:|
| P1/P2 findings in scope (Cycle 0) | 686 | 11451 |
| Packages in scope / apt targets | 110 / 112 | 248 / 250 |
| Packages upgraded / added / removed | 116 / 6 / 4 | 252 / 11 / 4 |
| Kernel | 5.15.0-25 -> 5.15.0-202 (rebooted, old kernel purged) | same |
| Patch time, excluding soak | 5 min 47 s | 8 min 54 s |
| Soak | 60 min, 05:04:25-06:04:29 UTC | none (canary only, by design) |
| Holds after the run | 23 | 24 |

Both hosts afterwards: release pocket only, no patch-window file, no reboot pending, no failed units.
Snapshots `pre-patch-cycle1` are kept on VMs 621 and 622.

## Checks
| Check | lnx-app01 | lnx-web01 |
|---|---|---|
| After patching | 6/6 (ssh, mariadb, smbd, wazuh-agent, SQL query, smbclient share list) | 3/3 (apache2, wazuh-agent, HTTP 200 + expected page via WAN IP) |
| After soak | 6/6 | not applicable |
| Wazuh alerts level >= 10 during soak | 0 | not applicable |

The alert check was confirmed able to find data first: the same query returned 1595 alerts for agent 011 at lower
levels (highest level seen: 9). c6-reader scope after the alert access change: 13/13
(`evidence/phase7/reader-scope-with-alerts.log`).

## Cycle 0 vs Cycle 1
Agents restarted to force a rescan; Wazuh showed 0 stale findings by 06:16:48 UTC, 2 min after the first check. Export 06:17 UTC.

| Open findings | Cycle 0 | Cycle 1 | Change |
|---|---:|---:|---:|
| lnx-app01 | 15171 | 4716 | -10455 |
| lnx-web01 | 14776 | 3547 | -11229 |
| win-dc01 (not patched) | 3898 | 3898 | 0 |
| **All** | **33845** | **12161** | **-21684** |
| Linux P1 | 5575 | 1061 | -4514 |
| Linux P2 | 6562 | 1197 | -5365 |
| Linux KEV | 66 | 0 | -66 |
| All KEV (the rest are win-dc01) | 154 | 88 | -66 |

## Read these numbers with care
- **"7002 new" findings are not new vulnerabilities.** All are `linux-image-5.15.0-202-generic`, 3501 per host, and
  every one of those CVEs was already open against the old kernel package. A finding is keyed on (host, CVE, package),
  so a kernel upgrade closes the old row and opens a new one. `closed_since_previous` (28686) is inflated by the same
  7002. **The net reduction of 21684 is the honest figure.** metrics.csv keeps the documented definition.
- **MTTR 11.8 h is not a real program number.** All Cycle 0 `first_detected` values fall on 2026-11-03 18:30-19:45 UTC,
  although the agents were enrolled in October, so the clock starts late. Why Wazuh dates them this way was not
  investigated. **100% within SLA** only says that everything closed within hours of that date.

## What is still open on Linux at P1/P2 (2258)
| Package | lnx-app01 | lnx-web01 | Why |
|---|---:|---:|---|
| linux-image-5.15.0-202-generic | 82 | 2131 | Newest kernel in jammy is installed (5.15.0.202.174, also the jammy-security candidate). No newer package to apply. 988 of the 3501 rows per host are under evaluation with no score |
| lxd, snapd (snaps) | 14 | 31 | Not apt packages; snap refresh is held on purpose. Out of scope for this playbook |

Nothing apt can currently fix remains at P1/P2. P3/P4 findings were out of scope (`-e scope=all` would include them).

## Rollback timings
From `evidence/rollback-tests/linux.md`, tested on lnx-app01 only: package rollback 319 s, snapshot rollback 54 s, both
returning a package set identical to the pre-patch manifest. Neither was used in Cycle 1.
