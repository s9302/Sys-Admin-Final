# Cycle findings ranked by risk

Input `evidence/cycle2-e2/findings-raw.csv`, 6542 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-24/`: KEV catalog 2026.11.23 (1792 CVEs), EPSS scores dated 2026-11-23.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 0 | 72 | 3072 | 1141 | 4285 | 0 | 289 |
| lnx-web01 | High | Exposed | 574 | 1028 | 569 | 86 | 2257 | 0 | 286 |
| win-dc01 | High | Internal | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** |  |  | 574 | 1100 | 3641 | 1227 | 6542 | 0 | 575 |

Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in `findings-unscored.csv`.

## Top 15 findings

| host | cve | package | cvss_score | criticality | exposure | epss | epss_bonus | kev | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.053 | 1 | False | 20.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-74401 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90235 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89636 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89654 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.006 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53794 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.005 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53384 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.005 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90036 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.005 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53751 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.004 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99287 | linux-image-5.15.0-204-generic | 9.3 | High | Exposed | 0.003 | 0 | False | 18.14 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-72329 | linux-image-5.15.0-204-generic | 9.3 | High | Exposed | 0.002 | 0 | False | 18.14 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-64320 | linux-image-5.15.0-204-generic | 9.1 | High | Exposed | 0.008 | 0 | False | 17.74 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89526 | linux-image-5.15.0-204-generic | 9.1 | High | Exposed | 0.007 | 0 | False | 17.74 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-22037 | linux-image-5.15.0-204-generic | 7.5 | High | Exposed | 0.694 | 3 | False | 17.62 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2020-26559 | linux-image-5.15.0-204-generic | 8.8 | High | Exposed | 0.009 | 0 | False | 17.16 | P1 | 2026-11-24T03:04:26Z |

## All KEV hits (0 findings, 0 CVEs)

None.

## Overdue as of 2026-11-24T03:36:49Z (1458 findings)

| Host | P1 | P2 | P3 | P4 | Total |
|---|---:|---:|---:|---:|---:|
| lnx-app01 | 0 | 14 | 865 | 0 | 879 |
| lnx-web01 | 570 | 0 | 9 | 0 | 579 |

Most urgent 30 (priority, then risk):

| host | cve | package | priority | risk | sla_start | due |
|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | P1 | 20.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-74401 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90235 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89636 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89654 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53794 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53384 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90036 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2023-53751 | linux-image-5.15.0-204-generic | P1 | 19.11 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99287 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-72329 | linux-image-5.15.0-204-generic | P1 | 18.14 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-64320 | linux-image-5.15.0-204-generic | P1 | 17.74 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89526 | linux-image-5.15.0-204-generic | P1 | 17.74 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-22037 | linux-image-5.15.0-204-generic | P1 | 17.62 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2020-26559 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-37947 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-21927 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-31432 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-98870 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2025-21945 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-31706 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53198 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-43490 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-93042 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-72469 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-90379 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-43249 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-89534 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-53232 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-97409 | linux-image-5.15.0-204-generic | P1 | 17.16 | 2026-11-22T03:04:26Z | 2026-11-24T03:04:26Z |
