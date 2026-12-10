# Cycle 0 detection gaps (win-dc01)

Checked 2026-11-04. Read-only: Wazuh agent DB `/var/ossec/queue/db/012.db` on VM 140 (sqlite, mode=ro) and
`build/manifests/win-dc01-baseline.txt`.

| App on win-dc01 | Installed | In Wazuh inventory (sys_programs) | CVE findings in Cycle 0 |
|---|---|---|---|
| Windows Server 2022 | 20348.587 | yes (OS) | 3,879 |
| 7-Zip | 23.01 | yes, vendor Igor Pavlov | 15 |
| PuTTY | 0.80 | yes, vendor Simon Tatham | 4 |
| Mozilla Firefox ESR (x64 en-US) | 115.0 | yes, vendor Mozilla, scanned 2026-11-03 20:21 | **0** |
| Microsoft Edge | 156.0.4314.58 | yes (i686) | 0 |

**Firefox ESR 115.0:** the agent reports it correctly, but Wazuh 4.14.9's vulnerability detector matched no CVE to it,
and the manager log has no error about it. Firefox ESR 115.0 (July 2023) has many published Mozilla advisories
(MFSA) for later 115.x ESR releases, so 0 is a detection gap, not a clean result. The likely cause is Wazuh's mapping of the
Windows program name "Mozilla Firefox ESR (x64 en-US)" to a CVE product; not confirmed.
Treat Firefox as **unscanned** in Cycle 0. For the report: list it as a known limitation, and use a manual check against
Mozilla's advisories for Firefox ESR 115.x as the compensating control (and to verify the patch cycle).

**Edge 156:** Edge updated itself to 156 on first network contact (Phase 4) before the EdgeUpdate policy was in place,
so it was current when scanned. 0 findings is plausible, not a confirmed gap. It is not one of the planned "old" apps.
