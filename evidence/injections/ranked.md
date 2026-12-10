# Cycle findings ranked by risk

Input `evidence/injections/findings-raw.csv`, 6745 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-24/`: KEV catalog 2026.11.23 (1792 CVEs), EPSS scores dated 2026-11-23.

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

## Overdue as of 2026-11-24T02:38:12Z (888 findings)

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
