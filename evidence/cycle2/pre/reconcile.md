# Reconcile: Wazuh findings vs credcheck

Generated 2026-11-22 00:05 UTC by `scripts/reconcile.py` from `evidence/cycle2/pre/findings-raw.csv` (export 2026-11-22T00:05:00Z) and `evidence/cycle2/pre/credcheck-*.json` (collected 2026-11-22T00:05:04Z).

## (a) Stale data and false positives

| Host | ok | stale_removed | stale_version | false_positive | not_checked | no_credcheck |
|---|---:|---:|---:|---:|---:|---:|
| lnx-app01 | 3804 | 0 | 0 | 0 | 35 | 0 |
| lnx-web01 | 2607 | 0 | 0 | 0 | 35 | 0 |
| win-dc01 | 4399 | 0 | 0 | 0 | 0 | 0 |

ok = Wazuh's package and version match what is installed and the installed version is below the fixed version (or no fix is known). stale_removed / stale_version = Wazuh still reports a package or version that credcheck no longer sees (wait for the next agent scan). false_positive = installed version is already at or above the fixed version.

## (b) Coverage of installed apps (Windows)

| Host | Program (credcheck) | Version | Wazuh findings | Outdated on purpose |
|---|---|---|---:|---|
| win-dc01 | 7-Zip 23.01 (x64 edition) | 23.01.00.0 | 15 | 7-Zip |
| win-dc01 | Microsoft Edge | 156.0.4314.58 | 0 |  |
| win-dc01 | Mozilla Firefox ESR (x64 en-US) | 115.0 | 444 | Firefox ESR |
| win-dc01 | PuTTY release 0.80 (64-bit) | 0.80.0.0 | 4 | PuTTY |
| win-dc01 | Wazuh Agent | 4.14.9 | 0 |  |

No coverage gaps: every watched app has Wazuh findings.

Supplemental findings on file: 0 rows in `findings-supplemental.csv`.

## (c) Agent scan age

| Host | Last syscollector scan (UTC) | Hours before export | Newer than --after |
|---|---|---:|---|
| lnx-app01 | 2026-11-21T23:43:50Z | 0.4 | - |
| lnx-web01 | 2026-11-21T23:55:24Z | 0.2 | - |
| win-dc01 | 2026-11-21T23:14:35Z | 0.8 | - |
