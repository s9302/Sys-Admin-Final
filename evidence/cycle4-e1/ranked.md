# Cycle findings ranked by risk

Input `evidence/cycle4-e1/findings-raw.csv`, 6300 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-12-09/`: KEV catalog 2026.12.08 (1815 CVEs), EPSS scores dated 2026-12-08.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 0 | 32 | 2344 | 799 | 3175 | 0 | 594 |
| lnx-web01 | High | Exposed | 794 | 1230 | 981 | 120 | 3125 | 0 | 594 |
| win-dc01 | High | Internal | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** |  |  | 794 | 1262 | 3325 | 919 | 6300 | 0 | 1188 |

Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in `findings-unscored.csv`.

## Top 15 findings

| host | cve | package | cvss_score | criticality | exposure | epss | epss_bonus | kev | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.053 | 1 | False | 20.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99362 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.048 | 1 | False | 20.11 | P1 | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-139121 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.014 | 1 | False | 20.11 | P1 | 2026-12-04T18:18:56Z |
| lnx-web01 | CVE-2026-143152 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.012 | 1 | False | 20.11 | P1 | 2026-12-09T23:30:57Z |
| lnx-web01 | CVE-2026-139120 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.012 | 1 | False | 20.11 | P1 | 2026-12-04T18:18:55Z |
| lnx-web01 | CVE-2026-143156 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.011 | 1 | False | 20.11 | P1 | 2026-12-09T23:30:57Z |
| lnx-web01 | CVE-2026-99385 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.009 | 0 | False | 19.11 | P1 | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-99513 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-90235 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89636 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89654 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.006 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99634 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.006 | 0 | False | 19.11 | P1 | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-90036 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.006 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53794 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.005 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53384 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.005 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |

## All KEV hits (0 findings, 0 CVEs)

None.

## Overdue as of 2026-12-09T19:20:28Z (3938 findings)

| Host | P1 | P2 | P3 | P4 | Total |
|---|---:|---:|---:|---:|---:|
| lnx-app01 | 0 | 28 | 1620 | 0 | 1648 |
| lnx-web01 | 671 | 1071 | 548 | 0 | 2290 |

Most urgent 30 (priority, then risk):

| host | cve | package | priority | risk | sla_start | due |
|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | P1 | 20.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99362 | linux-image-5.15.0-204-generic | P1 | 20.11 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-139121 | linux-image-5.15.0-204-generic | P1 | 20.11 | 2026-12-02T18:18:56Z | 2026-12-04T18:18:56Z |
| lnx-web01 | CVE-2026-139120 | linux-image-5.15.0-204-generic | P1 | 20.11 | 2026-12-02T18:18:55Z | 2026-12-04T18:18:55Z |
| lnx-web01 | CVE-2026-99385 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-99513 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-90235 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89636 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89654 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99634 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-90036 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53794 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53384 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-74401 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53751 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-100051 | linux-image-5.15.0-204-generic | P1 | 18.16 | 2026-12-02T18:18:55Z | 2026-12-04T18:18:55Z |
| lnx-web01 | CVE-2026-99287 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99344 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-72329 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99343 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-64320 | linux-image-5.15.0-204-generic | P1 | 17.74 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89526 | linux-image-5.15.0-204-generic | P1 | 17.74 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-22037 | linux-image-5.15.0-204-generic | P1 | 17.62 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2020-26559 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-37947 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99388 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2025-21927 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99433 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-31432 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-98870 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
