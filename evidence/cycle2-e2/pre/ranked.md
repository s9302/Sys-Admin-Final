# Cycle findings ranked by risk

Input `evidence/cycle2-e2/pre/findings-raw.csv`, 6745 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-24/`: KEV catalog 2026.11.23 (1792 CVEs), EPSS scores dated 2026-11-23.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 3 | 72 | 3075 | 1141 | 4291 | 3 | 289 |
| lnx-web01 | High | Exposed | 666 | 1098 | 596 | 88 | 2448 | 1 | 288 |
| win-dc01 | High | Internal | 4 | 2 | 0 | 0 | 6 | 3 | 0 |
| **All** |  |  | 673 | 1172 | 3671 | 1229 | 6745 | 7 | 577 |

Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in `findings-unscored.csv`.

## Top 15 findings

| host | cve | package | cvss_score | criticality | exposure | epss | epss_bonus | kev | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2023-4863 | libwebp7 | 8.8 | High | Exposed | 1.000 | 3 | True | 20.16 | P1 | 2026-11-26T02:37:03Z |
| win-dc01 | CVE-2025-8088 | WinRAR 6.22 (64-bit) | 8.8 | High | Internal | 0.943 | 3 | True | 16.2 | P1 | 2026-11-26T02:36:54Z |
| win-dc01 | CVE-2023-38831 | WinRAR 6.22 (64-bit) | 7.8 | High | Internal | 0.998 | 3 | True | 14.7 | P1 | 2026-11-26T02:36:54Z |
| win-dc01 | CVE-2025-6218 | WinRAR 6.22 (64-bit) | 7.8 | High | Internal | 0.988 | 3 | True | 14.7 | P1 | 2026-11-26T02:36:55Z |
| lnx-app01 | CVE-2023-4863 | libwebp7 | 8.8 | Low | Internal | 1.000 | 3 | True | 11.8 | P1 | 2026-11-26T02:37:07Z |
| lnx-app01 | CVE-2023-4863 | libwebpdemux2 | 8.8 | Low | Internal | 1.000 | 3 | True | 11.8 | P1 | 2026-11-26T02:37:08Z |
| lnx-app01 | CVE-2023-4863 | libwebpmux3 | 8.8 | Low | Internal | 1.000 | 3 | True | 11.8 | P1 | 2026-11-26T02:37:07Z |
| lnx-web01 | CVE-2023-28879 | ghostscript | 9.8 | High | Exposed | 0.063 | 1 | False | 20.11 | P1 | 2026-11-26T02:37:03Z |
| lnx-web01 | CVE-2023-28879 | libgs9 | 9.8 | High | Exposed | 0.063 | 1 | False | 20.11 | P1 | 2026-11-26T02:37:03Z |
| lnx-web01 | CVE-2023-28879 | libgs9-common | 9.8 | High | Exposed | 0.063 | 1 | False | 20.11 | P1 | 2026-11-26T02:37:02Z |
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.053 | 1 | False | 20.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2024-47175 | libcups2 | 8.6 | High | Exposed | 0.636 | 3 | False | 19.77 | P1 | 2026-11-26T02:37:03Z |
| lnx-web01 | CVE-2026-39919 | ghostscript | 9.8 | High | Exposed | 0.008 | 0 | False | 19.11 | P1 | 2026-11-26T02:37:03Z |
| lnx-web01 | CVE-2026-39919 | libgs9 | 9.8 | High | Exposed | 0.008 | 0 | False | 19.11 | P1 | 2026-11-26T02:37:03Z |
| lnx-web01 | CVE-2026-39919 | libgs9-common | 9.8 | High | Exposed | 0.008 | 0 | False | 19.11 | P1 | 2026-11-26T02:37:02Z |

## All KEV hits (7 findings, 4 CVEs)

| host | cve | package | cvss_score | kev_date_added | kev_ransomware | epss | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2023-4863 | libwebp7 | 8.8 | 2023-09-13 | Unknown | 1.000 | 20.16 | P1 | 2026-11-26T02:37:03Z |
| win-dc01 | CVE-2025-8088 | WinRAR 6.22 (64-bit) | 8.8 | 2025-08-12 | Known | 0.943 | 16.2 | P1 | 2026-11-26T02:36:54Z |
| win-dc01 | CVE-2023-38831 | WinRAR 6.22 (64-bit) | 7.8 | 2023-08-24 | Known | 0.998 | 14.7 | P1 | 2026-11-26T02:36:54Z |
| win-dc01 | CVE-2025-6218 | WinRAR 6.22 (64-bit) | 7.8 | 2025-12-09 | Unknown | 0.988 | 14.7 | P1 | 2026-11-26T02:36:55Z |
| lnx-app01 | CVE-2023-4863 | libwebp7 | 8.8 | 2023-09-13 | Unknown | 1.000 | 11.8 | P1 | 2026-11-26T02:37:07Z |
| lnx-app01 | CVE-2023-4863 | libwebpdemux2 | 8.8 | 2023-09-13 | Unknown | 1.000 | 11.8 | P1 | 2026-11-26T02:37:08Z |
| lnx-app01 | CVE-2023-4863 | libwebpmux3 | 8.8 | 2023-09-13 | Unknown | 1.000 | 11.8 | P1 | 2026-11-26T02:37:07Z |

## Overdue as of 2026-11-24T03:14:07Z (1458 findings)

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
