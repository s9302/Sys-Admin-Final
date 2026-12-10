# Cycle findings ranked by risk

Input `evidence/cycle2/pre/findings-raw.csv`, 10880 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-22/`: KEV catalog 2026.11.20 (1790 CVEs), EPSS scores dated 2026-11-21.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 0 | 35 | 2833 | 971 | 3839 | 0 | 491 |
| lnx-web01 | High | Exposed | 723 | 1042 | 787 | 90 | 2642 | 0 | 490 |
| win-dc01 | High | Internal | 813 | 2960 | 615 | 11 | 4399 | 90 | 0 |
| **All** |  |  | 1536 | 4037 | 4235 | 1072 | 10880 | 90 | 981 |

Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in `findings-unscored.csv`.

## Top 15 findings

| host | cve | package | cvss_score | criticality | exposure | epss | epss_bonus | kev | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|---|---|
| win-dc01 | CVE-2025-59287 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | High | Internal | 1.000 | 3 | True | 17.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-33824 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | High | Internal | 0.774 | 3 | True | 17.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-9680 | Mozilla Firefox ESR (x64 en-US) | 9.8 | High | Internal | 0.232 | 2 | True | 16.7 | P1 | 2026-11-21T14:55:42Z |
| win-dc01 | CVE-2023-36025 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.904 | 3 | True | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-33053 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.873 | 3 | True | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-33073 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.839 | 3 | True | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-26923 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.835 | 3 | True | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21510 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.612 | 3 | True | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-43461 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.542 | 3 | True | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-5217 | Mozilla Firefox ESR (x64 en-US) | 8.8 | High | Internal | 0.490 | 2 | True | 15.2 | P1 | 2026-11-21T14:55:42Z |
| win-dc01 | CVE-2024-29988 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.452 | 2 | True | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-21674 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.342 | 2 | True | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41128 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.246 | 2 | True | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21513 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.159 | 2 | True | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-49039 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.142 | 2 | True | 15.2 | P1 | 2026-11-05T23:47:00Z |

## All KEV hits (90 findings, 90 CVEs)

| host | cve | package | cvss_score | kev_date_added | kev_ransomware | epss | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|
| win-dc01 | CVE-2025-59287 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | 2025-10-24 | Unknown | 1.000 | 17.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-33824 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | 2026-08-18 | Unknown | 0.774 | 17.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-9680 | Mozilla Firefox ESR (x64 en-US) | 9.8 | 2024-10-15 | Known | 0.232 | 16.7 | P1 | 2026-11-21T14:55:42Z |
| win-dc01 | CVE-2023-36025 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2023-11-14 | Unknown | 0.904 | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-33053 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2025-06-10 | Unknown | 0.873 | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-33073 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2025-10-20 | Unknown | 0.839 | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-26923 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2022-08-18 | Unknown | 0.835 | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21510 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2026-02-10 | Unknown | 0.612 | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-43461 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-09-16 | Unknown | 0.542 | 16.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-5217 | Mozilla Firefox ESR (x64 en-US) | 8.8 | 2023-10-02 | Unknown | 0.490 | 15.2 | P1 | 2026-11-21T14:55:42Z |
| win-dc01 | CVE-2024-29988 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-04-30 | Unknown | 0.452 | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-21674 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2023-01-10 | Unknown | 0.342 | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41128 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2022-11-08 | Unknown | 0.246 | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21513 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2026-02-10 | Unknown | 0.159 | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-49039 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-11-12 | Known | 0.142 | 15.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-21412 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.1 | 2024-02-13 | Known | 0.994 | 15.15 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-30190 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-06-14 | Known | 0.985 | 14.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-34713 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-08-09 | Unknown | 0.678 | 14.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-43572 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-10-08 | Unknown | 0.667 | 14.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-21338 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-03-04 | Known | 0.622 | 14.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-29360 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.4 | 2024-02-29 | Unknown | 0.216 | 14.6 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36884 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2023-07-17 | Known | 0.994 | 14.25 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38112 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2024-07-09 | Unknown | 0.843 | 14.25 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-96951 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2026-10-13 | Unknown | 0.098 | 14.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-30040 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-05-14 | Unknown | 0.039 | 14.2 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-26925 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.1 | 2022-07-01 | Unknown | 0.105 | 14.15 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36874 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-07-11 | Unknown | 0.444 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38193 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-08-13 | Unknown | 0.285 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-37969 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-09-14 | Known | 0.285 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36802 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-09-12 | Unknown | 0.279 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-49138 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-12-10 | Unknown | 0.262 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-35250 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-12-16 | Unknown | 0.252 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-29824 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-04-08 | Known | 0.193 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-22047 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-07-12 | Unknown | 0.183 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-38028 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-04-23 | Unknown | 0.149 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36424 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-04-13 | Unknown | 0.122 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36033 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-11-14 | Unknown | 0.110 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-23376 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-02-14 | Known | 0.108 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36036 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-11-14 | Unknown | 0.102 | 13.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-30088 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2024-10-15 | Known | 0.682 | 13.5 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-21351 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.6 | 2024-02-13 | Unknown | 0.278 | 13.4 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38178 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2024-08-13 | Unknown | 0.414 | 13.25 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-30397 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2025-05-13 | Unknown | 0.275 | 13.25 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-43451 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.5 | 2024-11-12 | Unknown | 0.843 | 12.75 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-24990 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-10-14 | Unknown | 0.079 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-24521 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-04-13 | Known | 0.071 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38080 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-07-09 | Unknown | 0.071 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38014 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-09-10 | Unknown | 0.063 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-30051 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-05-14 | Known | 0.062 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21533 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-02-10 | Unknown | 0.043 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-26169 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-06-13 | Known | 0.040 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-24985 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-03-11 | Unknown | 0.039 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-62221 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-12-09 | Unknown | 0.034 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41125 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-11-08 | Unknown | 0.030 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-59230 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-10-14 | Unknown | 0.027 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41073 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-11-08 | Known | 0.026 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21519 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-02-10 | Unknown | 0.026 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-32706 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.023 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-24993 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-03-11 | Unknown | 0.022 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-21418 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-02-11 | Unknown | 0.021 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-30400 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.019 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41033 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-10-11 | Unknown | 0.019 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-32709 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.018 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38107 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-08-13 | Unknown | 0.016 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-32701 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.014 | 12.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-0411 | 7-Zip 23.01 (x64 edition) | 7.0 | 2025-02-06 | Unknown | 0.476 | 12.5 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-26633 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2025-03-11 | Known | 0.304 | 12.5 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-26904 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2022-04-25 | Unknown | 0.169 | 12.5 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-43573 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.5 | 2024-10-08 | Unknown | 0.461 | 11.75 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38213 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.5 | 2024-08-13 | Unknown | 0.136 | 11.75 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-85880 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-09-08 | Unknown | 0.004 | 11.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-56155 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-07-14 | Unknown | 0.003 | 11.7 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-21391 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.1 | 2025-02-11 | Unknown | 0.023 | 11.65 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-68820 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2026-08-11 | Unknown | 0.086 | 11.5 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38106 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2024-08-13 | Unknown | 0.063 | 11.5 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-62215 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2025-11-12 | Unknown | 0.045 | 11.5 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-44698 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2022-12-13 | Known | 0.750 | 11.1 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-24054 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2025-04-17 | Unknown | 0.623 | 11.1 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21525 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.2 | 2026-02-10 | Unknown | 0.050 | 10.3 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36563 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.5 | 2023-10-10 | Unknown | 0.203 | 10.25 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38217 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2024-09-10 | Unknown | 0.100 | 10.1 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-24880 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.4 | 2023-03-14 | Known | 0.782 | 9.6 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-32202 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.3 | 2026-04-28 | Unknown | 0.686 | 9.45 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-20805 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.5 | 2026-01-13 | Unknown | 0.075 | 9.25 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-24991 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.5 | 2025-03-11 | Unknown | 0.020 | 9.25 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41049 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2022-11-14 | Unknown | 0.032 | 9.1 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36584 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2023-11-16 | Unknown | 0.031 | 9.1 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41091 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2022-11-08 | Known | 0.023 | 9.1 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-47827 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.6 | 2025-10-14 | Unknown | 0.052 | 7.9 | P1 | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-24984 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.6 | 2025-03-11 | Unknown | 0.020 | 7.9 | P1 | 2026-11-05T23:47:00Z |

## Overdue as of 2026-11-22T00:05:29Z (9207 findings)

| Host | P1 | P2 | P3 | P4 | Total |
|---|---:|---:|---:|---:|---:|
| lnx-app01 | 0 | 33 | 2678 | 0 | 2711 |
| lnx-web01 | 723 | 1018 | 706 | 0 | 2447 |
| win-dc01 | 813 | 2677 | 559 | 0 | 4049 |

Most urgent 30 (priority, then risk):

| host | cve | package | priority | risk | sla_start | due |
|---|---|---|---|---|---|---|
| win-dc01 | CVE-2025-59287 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 17.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-33824 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 17.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-9680 | Mozilla Firefox ESR (x64 en-US) | P1 | 16.7 | 2026-11-19T14:55:42Z | 2026-11-21T14:55:42Z |
| win-dc01 | CVE-2023-36025 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 16.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-33053 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 16.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2025-33073 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 16.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-26923 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 16.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21510 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 16.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-43461 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 16.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-5217 | Mozilla Firefox ESR (x64 en-US) | P1 | 15.2 | 2026-11-19T14:55:42Z | 2026-11-21T14:55:42Z |
| win-dc01 | CVE-2024-29988 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 15.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-21674 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 15.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-41128 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 15.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-21513 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 15.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-49039 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 15.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-21412 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 15.15 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-30190 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-34713 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-43572 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-21338 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-29360 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.6 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36884 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.25 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38112 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.25 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2026-96951 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-30040 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.2 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-26925 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 14.15 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36874 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 13.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2024-38193 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 13.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2022-37969 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 13.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
| win-dc01 | CVE-2023-36802 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | P1 | 13.7 | 2026-11-03T23:47:00Z | 2026-11-05T23:47:00Z |
