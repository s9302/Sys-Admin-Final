# win-dc01: confirm the 0 Wazuh findings after Cycle 2 (decision D-6)

Checked 2026-11-24T01:40-01:50Z (Mon 2026-11-23 18:40-18:50 MST) by Claude for Spencer Smith. Read-only.

## Wazuh (c6-reader, from ansible-ctl01)

- `wazuh-states-vulnerabilities-*` for agent 012: **0** documents (same as 2026-11-22 17:10Z).
- `wazuh-alerts-4.x-*` agent 012 since 2026-11-22T00:00Z: >10,000 alerts, latest 2026-11-24T01:36Z (agent live).
  vulnerability-detector alerts: 1,468, **latest 2026-11-22T04:11:46Z** (during the Cycle 2 update). None since.

## NVD (services.nvd.nist.gov CVE API 2.0, keyword search, published 2026-11-01..11-24 unless noted)

| App | Installed | Newest release | NVD result | Verdict |
|---|---|---|---|---|
| 7-Zip | 26.06 (2026-11-06/07) | 26.06 | 2 CVEs: CVE-2026-125742 "before 26.06" (LZX heap OOB write), CVE-2026-130067 "before 26.03". Earlier 2026 CVEs (48095, 48101/02/11, 14266) fixed in 26.01/26.02 | not affected |
| PuTTY | 0.85 | 0.85 (no 0.86 found) | 0 CVEs published 2026-08-01..11-24; CVE-2026-48850/51/52 fixed in 0.84 | not affected |
| Firefox ESR | 153.7.0 | 153.7 (MFSA 2026-127, 2026-11-10; no 153.8 advisory found) | 78 CVEs: 77 "fixed in ... Firefox ESR 153.7"; 1 (CVE-2026-124952) fixed in ESR 115.45 only (115 branch) | not affected |

## Conclusion

The 0 findings agree with NVD for the three watched apps, and the OS is on the 2026-11 LCU (build 20348.5870).
Accept the 0 for the app layer. Residual doubt: there has been no vulnerability-detector activity for agent 012 since
04:11Z on Nov 22, so we can't yet show that Windows detection still fires. W8 (WinRAR 6.22 injection, D-4) or the next
Patch Tuesday (2026-12-08) would show it. Supplemental rows: none needed.
Sources: NVD API; mozilla.org/en-US/security/advisories/mfsa2026-127/; github.com/ip7z/7zip/releases/tag/26.06;
nvd.nist.gov/vuln/detail/CVE-2026-48852.
