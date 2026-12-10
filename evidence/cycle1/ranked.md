# Cycle findings ranked by risk

Input `evidence/cycle1/findings-raw.csv`, 12161 findings. Scheme: `docs/PRIORITIZATION.md`. Feeds cached in `data/feeds/2026-11-04/`: KEV catalog 2026.11.03 (1767 CVEs), EPSS scores dated 2026-11-03.

## Findings by priority and host

| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| lnx-app01 | Low | Internal | 0 | 96 | 3665 | 955 | 4716 | 0 | 994 |
| lnx-web01 | High | Exposed | 1061 | 1101 | 1291 | 94 | 3547 | 0 | 988 |
| win-dc01 | High | Internal | 649 | 2679 | 560 | 10 | 3898 | 88 | 0 |
| **All** |  |  | 1710 | 3876 | 5516 | 1059 | 12161 | 88 | 1982 |

Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in `findings-unscored.csv`.

## Top 15 findings

| host | cve | package | cvss_score | criticality | exposure | epss | epss_bonus | kev | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|---|---|
| win-dc01 | CVE-2025-59287 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | High | Internal | 1.000 | 3 | True | 17.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-33824 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | High | Internal | 0.771 | 3 | True | 17.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36025 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.882 | 3 | True | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-33053 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.870 | 3 | True | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-26923 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.835 | 3 | True | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-33073 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.827 | 3 | True | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-21510 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.612 | 3 | True | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-43461 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.545 | 3 | True | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-29988 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.452 | 2 | True | 15.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-21674 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.342 | 2 | True | 15.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-41128 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.246 | 2 | True | 15.2 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2026-21513 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.159 | 2 | True | 15.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-49039 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | High | Internal | 0.142 | 2 | True | 15.2 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2024-21412 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.1 | High | Internal | 0.994 | 3 | True | 15.15 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-30190 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | High | Internal | 0.992 | 3 | True | 14.7 | P1 | 2026-11-05T19:45:46Z |

## All KEV hits (88 findings, 88 CVEs)

| host | cve | package | cvss_score | kev_date_added | kev_ransomware | epss | risk | priority | due |
|---|---|---|---|---|---|---|---|---|---|
| win-dc01 | CVE-2025-59287 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | 2025-10-24 | Unknown | 1.000 | 17.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-33824 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 9.8 | 2026-08-18 | Unknown | 0.771 | 17.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36025 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2023-11-14 | Unknown | 0.882 | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-33053 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2025-06-10 | Unknown | 0.870 | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-26923 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2022-08-18 | Unknown | 0.835 | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-33073 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2025-10-20 | Unknown | 0.827 | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-21510 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2026-02-10 | Unknown | 0.612 | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-43461 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-09-16 | Unknown | 0.545 | 16.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-29988 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-04-30 | Unknown | 0.452 | 15.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-21674 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2023-01-10 | Unknown | 0.342 | 15.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-41128 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2022-11-08 | Unknown | 0.246 | 15.2 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2026-21513 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2026-02-10 | Unknown | 0.159 | 15.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-49039 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-11-12 | Known | 0.142 | 15.2 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2024-21412 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.1 | 2024-02-13 | Known | 0.994 | 15.15 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-30190 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-06-14 | Known | 0.992 | 14.7 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2022-34713 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-08-09 | Unknown | 0.678 | 14.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-43572 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-10-08 | Unknown | 0.667 | 14.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-21338 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-03-04 | Known | 0.598 | 14.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-29360 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.4 | 2024-02-29 | Unknown | 0.216 | 14.6 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2023-36884 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2023-07-17 | Known | 0.994 | 14.25 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38112 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2024-07-09 | Unknown | 0.842 | 14.25 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-96951 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2026-10-13 | Unknown | 0.098 | 14.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-30040 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.8 | 2024-05-14 | Unknown | 0.039 | 14.2 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-26925 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 8.1 | 2022-07-01 | Unknown | 0.105 | 14.15 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36874 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-07-11 | Unknown | 0.426 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38193 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-08-13 | Unknown | 0.287 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-37969 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-09-14 | Known | 0.285 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36802 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-09-12 | Unknown | 0.279 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-49138 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-12-10 | Unknown | 0.262 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-35250 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-12-16 | Unknown | 0.252 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-29824 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-04-08 | Known | 0.193 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-22047 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-07-12 | Unknown | 0.188 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36036 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-11-14 | Unknown | 0.167 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-38028 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-04-23 | Unknown | 0.149 | 13.7 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2023-36424 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-04-13 | Unknown | 0.121 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36033 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-11-14 | Unknown | 0.109 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-23376 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2023-02-14 | Known | 0.109 | 13.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-30088 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2024-10-15 | Known | 0.682 | 13.5 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-21351 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.6 | 2024-02-13 | Unknown | 0.278 | 13.4 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38178 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2024-08-13 | Unknown | 0.414 | 13.25 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-30397 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.5 | 2025-05-13 | Unknown | 0.273 | 13.25 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2024-43451 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.5 | 2024-11-12 | Unknown | 0.843 | 12.75 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-24521 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-04-13 | Known | 0.071 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38080 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-07-09 | Unknown | 0.071 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-24990 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-10-14 | Unknown | 0.065 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38014 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-09-10 | Unknown | 0.063 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-30051 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-05-14 | Known | 0.057 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-21533 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-02-10 | Unknown | 0.042 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-26169 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-06-13 | Known | 0.040 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-24985 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-03-11 | Unknown | 0.039 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-41125 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-11-08 | Unknown | 0.030 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-59230 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-10-14 | Unknown | 0.027 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-62221 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-12-09 | Unknown | 0.025 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-21519 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-02-10 | Unknown | 0.025 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-41073 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-11-08 | Known | 0.024 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-32706 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.023 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-24993 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-03-11 | Unknown | 0.022 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-21418 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-02-11 | Unknown | 0.021 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-30400 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.019 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-41033 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2022-10-11 | Unknown | 0.019 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-32709 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.018 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38107 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2024-08-13 | Unknown | 0.016 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-32701 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2025-05-13 | Unknown | 0.014 | 12.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-0411 | 7-Zip 23.01 (x64 edition) | 7.0 | 2025-02-06 | Unknown | 0.476 | 12.5 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2025-26633 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2025-03-11 | Known | 0.304 | 12.5 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-26904 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2022-04-25 | Unknown | 0.169 | 12.5 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-43573 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.5 | 2024-10-08 | Unknown | 0.461 | 11.75 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38213 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.5 | 2024-08-13 | Unknown | 0.136 | 11.75 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-85880 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-09-08 | Unknown | 0.004 | 11.7 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2026-56155 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.8 | 2026-07-14 | Unknown | 0.003 | 11.7 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-21391 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.1 | 2025-02-11 | Unknown | 0.023 | 11.65 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-68820 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2026-08-11 | Unknown | 0.086 | 11.5 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38106 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2024-08-13 | Unknown | 0.063 | 11.5 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-62215 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 7.0 | 2025-11-12 | Unknown | 0.045 | 11.5 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-44698 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2022-12-13 | Known | 0.748 | 11.1 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-24054 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2025-04-17 | Unknown | 0.623 | 11.1 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-21525 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 6.2 | 2026-02-10 | Unknown | 0.049 | 10.3 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36563 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.5 | 2023-10-10 | Unknown | 0.203 | 10.25 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2024-38217 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2024-09-10 | Unknown | 0.100 | 10.1 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-24880 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.4 | 2023-03-14 | Known | 0.780 | 9.6 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-32202 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.3 | 2026-04-28 | Unknown | 0.709 | 9.45 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2026-20805 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.5 | 2026-01-13 | Unknown | 0.075 | 9.25 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-24991 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.5 | 2025-03-11 | Unknown | 0.020 | 9.25 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2023-36584 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2023-11-16 | Unknown | 0.033 | 9.1 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2022-41049 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2022-11-14 | Unknown | 0.026 | 9.1 | P1 | 2026-11-05T19:45:46Z |
| win-dc01 | CVE-2022-41091 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 5.4 | 2022-11-08 | Known | 0.019 | 9.1 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-47827 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.6 | 2025-10-14 | Unknown | 0.052 | 7.9 | P1 | 2026-11-05T19:45:45Z |
| win-dc01 | CVE-2025-24984 | Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587 | 4.6 | 2025-03-11 | Unknown | 0.020 | 7.9 | P1 | 2026-11-05T19:45:45Z |
