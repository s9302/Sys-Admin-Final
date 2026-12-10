# Cycle findings ranked by risk

Input `evidence/cycle2-e1/findings-raw.csv`, 5746 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-24/`: KEV catalog 2026.11.23 (1792 CVEs), EPSS scores dated 2026-11-23.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 0 | 28 | 2533 | 961 | 3522 | 0 | 287 |
| lnx-web01 | High | Exposed | 575 | 995 | 568 | 86 | 2224 | 0 | 286 |
| win-dc01 | High | Internal | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** |  |  | 575 | 1023 | 3101 | 1047 | 5746 | 0 | 573 |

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

## Overdue as of 2026-11-24T02:15:39Z (888 findings)

| Host | P1 | P2 | P3 | P4 | Total |
|---|---:|---:|---:|---:|---:|
| lnx-app01 | 0 | 14 | 865 | 0 | 879 |
| lnx-web01 | 0 | 0 | 9 | 0 | 9 |

Most urgent 30 (priority, then risk):

| host | cve | package | priority | risk | sla_start | due |
|---|---|---|---|---|---|---|
| lnx-app01 | CVE-2023-1523 | snapd | P2 | 11.0 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-63294 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-28384 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-66897 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-63298 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-66898 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-63299 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-62420 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-63300 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-63296 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-63297 | lxd | P2 | 9.9 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-34178 | lxd | P2 | 9.1 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-34177 | lxd | P2 | 9.1 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2026-34179 | lxd | P2 | 9.1 | 2026-11-03T23:47:00Z | 2026-11-10T23:47:00Z |
| lnx-app01 | CVE-2023-48795 | libssh-4 | P3 | 8.9 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2022-1304 | e2fsprogs | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2022-1304 | libcom-err2 | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2022-1304 | libext2fs2 | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2022-1304 | libss2 | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2022-1304 | logsave | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2022-48624 | less | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2026-41651 | gir1.2-packagekitglib-1.0 | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2026-41651 | libpackagekit-glib2-18 | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2026-41651 | packagekit | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2026-41651 | packagekit-tools | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2024-6174 | cloud-init | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2025-54286 | lxd | P3 | 8.8 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-web01 | CVE-2025-69277 | libsodium23 | P3 | 8.78 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-app01 | CVE-2026-0799 | libpcap0.8 | P3 | 8.7 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
| lnx-web01 | CVE-2016-1585 | apparmor | P3 | 8.61 | 2026-11-03T23:47:00Z | 2026-11-17T23:47:00Z |
