# Cycle findings ranked by risk

Input `evidence/cycle2/findings-raw.csv`, 6405 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-22/`: KEV catalog 2026.11.20 (1790 CVEs), EPSS scores dated 2026-11-21.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 0 | 33 | 2830 | 971 | 3834 | 0 | 491 |
| lnx-web01 | High | Exposed | 679 | 1025 | 777 | 90 | 2571 | 0 | 490 |
| win-dc01 | High | Internal | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** |  |  | 679 | 1058 | 3607 | 1061 | 6405 | 0 | 981 |

Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in `findings-unscored.csv`.

## Top 15 findings

| host | cve | package | cvss_score | criticality | exposure | epss | epss_bonus | kev | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2023-1523 | snapd | 10.0 | High | Exposed | 0.014 | 1 | False | 20.5 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2021-3773 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.053 | 1 | False | 20.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-63294 | lxd | 9.9 | High | Exposed | 0.009 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-28384 | lxd | 9.9 | High | Exposed | 0.008 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-66897 | lxd | 9.9 | High | Exposed | 0.007 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63298 | lxd | 9.9 | High | Exposed | 0.007 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-66898 | lxd | 9.9 | High | Exposed | 0.006 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63299 | lxd | 9.9 | High | Exposed | 0.006 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-62420 | lxd | 9.9 | High | Exposed | 0.005 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63300 | lxd | 9.9 | High | Exposed | 0.005 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63296 | lxd | 9.9 | High | Exposed | 0.004 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63297 | lxd | 9.9 | High | Exposed | 0.003 | 0 | False | 19.31 | P1 | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-89972 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.008 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-99153 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |
| lnx-web01 | CVE-2026-74401 | linux-image-5.15.0-204-generic | 9.8 | High | Exposed | 0.007 | 0 | False | 19.11 | P1 | 2026-11-24T03:04:26Z |

## All KEV hits (0 findings, 0 CVEs)

None.

## Overdue as of 2026-11-22T06:12:11Z (923 findings)

| Host | P1 | P2 | P3 | P4 | Total |
|---|---:|---:|---:|---:|---:|
| lnx-app01 | 0 | 14 | 865 | 0 | 879 |
| lnx-web01 | 24 | 7 | 13 | 0 | 44 |

Most urgent 30 (priority, then risk):

| host | cve | package | priority | risk | sla_start | due |
|---|---|---|---|---|---|---|
| lnx-web01 | CVE-2023-1523 | snapd | P1 | 20.5 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63294 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-28384 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-66897 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63298 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-66898 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63299 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-62420 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63300 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63296 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-63297 | lxd | P1 | 19.31 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-34178 | lxd | P1 | 17.74 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-34177 | lxd | P1 | 17.74 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-34179 | lxd | P1 | 17.74 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2025-54286 | lxd | P1 | 17.16 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-16033 | lxd | P1 | 16.57 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2024-1724 | snapd | P1 | 15.99 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2024-5138 | snapd | P1 | 15.79 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2025-54289 | lxd | P1 | 15.79 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2024-29069 | snapd | P1 | 14.23 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2026-9640 | lxd | P1 | 14.04 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2022-3328 | snapd | P1 | 13.65 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2025-54288 | lxd | P1 | 13.26 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2023-49721 | lxd | P1 | 13.07 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| lnx-web01 | CVE-2025-54293 | lxd | P2 | 12.68 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-web01 | CVE-2026-9639 | lxd | P2 | 12.68 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-web01 | CVE-2025-54287 | lxd | P2 | 12.68 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-web01 | CVE-2024-29068 | snapd | P2 | 11.31 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2023-1523 | snapd | P2 | 11.0 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-web01 | CVE-2025-54291 | lxd | P2 | 10.33 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
