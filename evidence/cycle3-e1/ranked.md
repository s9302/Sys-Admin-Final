# Cycle findings ranked by risk

Input `evidence/cycle3-e1/findings-raw.csv`, 6788 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-30/`: KEV catalog 2026.11.27 (1808 CVEs), EPSS scores dated 2026-11-29, 2026-11-30.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 0 | 70 | 3037 | 1153 | 4260 | 0 | 362 |
| lnx-web01 | High | Exposed | 661 | 1100 | 674 | 93 | 2528 | 0 | 361 |
| win-dc01 | High | Internal | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** |  |  | 661 | 1170 | 3711 | 1246 | 6788 | 0 | 723 |

Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in `findings-unscored.csv`.

## Top 15 findings

| host | cve | package | cvss_score | criticality | exposure | epss | epss_bonus | kev | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.053 | 1 | False | 20.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99362 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.011 | 1 | False | 20.11 | P1 | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2023-53751 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.009 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53794 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.008 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99385 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.008 | 0 | False | 19.11 | P1 | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-99513 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-89654 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90235 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53384 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-74401 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89636 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90036 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99634 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-99287 | linux-image-5.15.0-204-generic | 9.3 | High | Exposed | 0.002 | 0 | False | 18.14 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99344 | linux-image-5.15.0-204-generic | 9.3 | High | Exposed | 0.002 | 0 | False | 18.14 | P1 | 2026-11-29T19:52:41Z |

## All KEV hits (0 findings, 0 CVEs)

None.

## Overdue as of 2026-11-30T22:11:30Z (2637 findings)

| Host | P1 | P2 | P3 | P4 | Total |
|---|---:|---:|---:|---:|---:|
| lnx-app01 | 0 | 28 | 658 | 294 | 980 |
| lnx-web01 | 661 | 985 | 9 | 2 | 1657 |

Most urgent 30 (priority, then risk):

| host | cve | package | priority | risk | sla_start | due |
|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | P1 | 20.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99362 | linux-image-5.15.0-204-generic | P1 | 20.11 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2023-53751 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53794 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99385 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-99513 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-89654 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90235 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53384 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-74401 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89636 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90036 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99634 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-99287 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99344 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-72329 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99343 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-64320 | linux-image-5.15.0-204-generic | P1 | 17.74 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89526 | linux-image-5.15.0-204-generic | P1 | 17.74 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2020-26559 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-37947 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-21945 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-21927 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-31706 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-98870 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-31432 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99388 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-27T19:52:40Z | 2026-11-29T19:52:40Z |
| lnx-web01 | CVE-2026-99433 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-27T19:52:41Z | 2026-11-29T19:52:41Z |
| lnx-web01 | CVE-2026-43490 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53198 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
