# POA&M

## Open

| POA&M ID | Weakness | Hosts | Risk | Owner |Controls | Milestones | Exception |
|---|---|---|---|---|---|---|---|
| POAM-002 | Kernel 5.15.0-204 CVEs with no fixed version in Wazuh | web01 + app01: 6,250 rows | P1 web01 661 + 133; rest P2-P4 | Spencer | Only tcp/80 exposed on web01; no untrusted local users; key-only SSH; bpf/kptr/dmesg restricted; ksmbd absent | No kernel newer than -204 on 12-02; EXC-005 approved 12-02, EXC-006 approved 12-09; weekly kernel re-check (next 12-14); renew exceptions or accept overdue by 12-16; patch in the next window once Wazuh maps a fix | EXC-005, EXC-006 |
| POAM-003 | libde265-0 / libaom3 fixes only in Ubuntu Pro, left after ImageMagick removal | app01: 19 rows | P2 1, P3 16, P4 2 | Spencer | No installed package depends on them; no service uses them | Remove both packages by 12-14; else renew EXC-006 by 12-16 | EXC-006 |
| POAM-004 | Demo findings: jq, libjq1 and unzip injected after the final scan | app01: 31 rows | P3 24, P4 7 | Spencer | Excluded from metrics; lab only | Injected 12-07; removed at decommission (mid-December) by rollback, then rescan | none |

## Closed
| POA&M ID | Weakness | Closed | How |
|---|---|---|---|
| POAM-001 | lxd snap 5.0.0 API flaws | 11-30-2026  | snaps removed: web01 2-e1, app01 Cycle 3; EXC-001 closed |
| POAM-005 | ImageMagick ESM-only (W8 injection) | 2026-12-05 | purged in Cycle 4; row added at close |


