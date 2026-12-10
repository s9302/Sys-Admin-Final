# Reconcile: Wazuh findings vs credcheck

Generated 2026-11-28 23:44 UTC by `scripts/reconcile.py` from `evidence/cycle3/pre/findings-raw.csv` (export 2026-11-28T23:44:32Z) and `evidence/cycle3/pre/credcheck-*.json` (collected 2026-11-28T23:44:36Z).

## (a) Stale data and false positives

| Host | ok | stale_removed | stale_version | false_positive | not_checked | no_credcheck |
|---|---:|---:|---:|---:|---:|---:|
| lnx-app01 | 4619 | 0 | 0 | 0 | 35 | 0 |
| lnx-web01 | 2684 | 0 | 0 | 0 | 0 | 0 |

ok = Wazuh's package and version match what is installed and the installed version is below the fixed version (or no fix is known). stale_removed / stale_version = Wazuh still reports a package or version that credcheck no longer sees (wait for the next agent scan). false_positive = installed version is already at or above the fixed version.

## (b) Coverage of installed apps (Windows)

| Host | Program (credcheck) | Version | Wazuh findings | Outdated on purpose |
|---|---|---|---:|---|
| win-dc01 | 7-Zip 26.06 (x64 edition) | 26.06.00.0 | 0 | 7-Zip |
| win-dc01 | Microsoft Edge | 156.0.4314.58 | 0 |  |
| win-dc01 | Mozilla Firefox ESR (x64 en-US) | 153.7.0 | 0 | Firefox ESR |
| win-dc01 | PuTTY release 0.85 (64-bit) | 0.85.0.0 | 0 | PuTTY |
| win-dc01 | Wazuh Agent | 4.14.9 | 0 |  |
| win-dc01 | WinRAR 7.23 (64-bit) | 7.23.0 | 0 |  |

**Coverage gaps** (watched app, no Wazuh finding):

- win-dc01: 7-Zip 26.06 (x64 edition) 26.06.00.0: **needs rows in data/findings-supplemental.csv** (source=credcheck, CVE/CVSS from NVD, cite URLs)
- win-dc01: Mozilla Firefox ESR (x64 en-US) 153.7.0: **needs rows in data/findings-supplemental.csv** (source=credcheck, CVE/CVSS from NVD, cite URLs)
- win-dc01: PuTTY release 0.85 (64-bit) 0.85.0.0: **needs rows in data/findings-supplemental.csv** (source=credcheck, CVE/CVSS from NVD, cite URLs)

Supplemental findings on file: 0 rows in `findings-supplemental.csv`.

## (c) Agent scan age

| Host | Last syscollector scan (UTC) | Hours before export | Newer than --after |
|---|---|---:|---|
| lnx-app01 | 2026-11-28T23:43:52Z | 0.0 | - |
| lnx-web01 | 2026-11-28T23:43:53Z | 0.0 | - |
| win-dc01 | 2026-11-28T23:44:12Z | 0.0 | - |
