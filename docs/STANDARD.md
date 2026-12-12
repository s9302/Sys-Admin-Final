# C6 Vulnerability Management Standard
## 1. Purpose

The purpose of this is to set up how to find and fixes vulnerabilities on a variety of machines. Each finding gets ranked by priority and is given a date to resolve it by. By that date, it's either fixed, or we accept the vulnerability through an exception, then making a compensating control and an entry in POAM. Each step shows evidence in the github.
## 2. Scope
- In scope: OS packages and the installed applications.
- Infrastructure: managed by Spencer and I, but not used in vulnerability scans. 
- Out of scope: Proxmox host, Wazuh manager
- Asset register: `inventory/assets.yml` 
## 3. Roles and responsibilities
| Role | Who | Responsibilities |
|---|---|---|
| Patch Operator | Spencer |Runs day to day operations, including the reports, parches, etc.  |
| Quality Management | Ryan | Reviews and approves exceptions, confirms changes, and ensures quality |
## 4. Scanning
- We used Wazuh agents on all three hosts, meant to keep everything up-to-date
- The program exports any findings and updates our records on these occasions:
  - Before each patch window
  - after each rescan
  - Every morning
## 5. Prioritization

Prioritization of each of the vulnerabilities is based off the following: how vulnerable the flaw is, how much the host matters to the overall system, how reachable the host is, and how likely it is that attackers use the flaw.
### The scheme

```
risk = CVSS base score x criticality multiplier x exposure multiplier + EPSS bonus
```

| Input | Values | Source |
|---|---|---|
| CVSS base score | 0.0-10.0 | Wazuh, per finding |
| Criticality multiplier | High 1.5, Medium 1.2, Low 1.0 | `inventory/assets.yml` |
| Exposure multiplier | Exposed 1.3, Internal 1.0 | `inventory/assets.yml`, evidence in `evidence/inventory/exposure-nmap.txt` |
| EPSS bonus | EPSS >= 0.50: +3; >= 0.10: +2; >= 0.01: +1; else (or no EPSS score) 0 | FIRST EPSS API |
| KEV | on the list or not | CISA Known Exploited Vulnerabilities catalog |

Risk is then assessed as follows:

| Priority | Rule | Fix within |
|---|---|---|
| P1 | on KEV (whatever the risk, even unscored), or risk >= 13 | 2 days |
| P2 | 9 <= risk < 13 | 1 week |
| P3 | 5 <= risk < 9, or unscored (no CVSS) and not on KEV | 2 weeks |
| P4 | risk < 5 | 3 weeks |

### Example: CVE-2025-0411 on win-dc01 

| Step | Value | From |
|---|---|---|
| CVSS base score | 7.0 | Wazuh finding  |
| x criticality | x 1.5 | win-dc01 is High  |
| x exposure | x 1.0 | win-dc01 is Internal |
| = | 10.5 | |
| + EPSS bonus | + 2 | EPSS 0.47574, which is >= 0.10 but < 0.50 |
| **risk** | **12.5** | band P2  |
| KEV? | yes, add resolution date| CISA catalog 2026.11.03 |
| **priority** | **P1** | KEV overrides the P2 band |
| due | 2026-11-05T23:47:00Z | 48 h |

Because attackers are known to use this attack, it gets 48 hours.

## 6. Remediation

Each finding hs to be resolved by the given due date, or an exception must be made. 
| Priority | Lab SLA | Production equivalent | Typical cause |
|---|---|---|---|
| P1 | 48 hours | 15 days |  risk > 13  |
| P2 | 1 week | 30 days | Risk 9 to 13 |
| P3 | 2 weeks | 90 days | Risk 5 to 9,  |
| P4 | 3 weeks | 180 days or accept the risk | Risk < 5 |

## 7. Patch windows and change control

| Window | When | Who decides |
|---|---|---|
| Standard | Saturday 7-10pm | Scope posted in the pre-cycle report, then approved by Spencer or Ryan |
| Emergency | ASAP| Spencer or Ryan |


## 8. Rollback
- Before changes are made, a VM snapshot is taken
- Package rollback in `rollback-linux.yml mode=package`, snapshot rollback in `mode=snapshot`, Windows in `rollback-windows.yml`.

- Snapshot retention: kept until the next cycle is verified or Spencer or I otherwise remove it.

## ## 9. Exceptions and POA&M

An exception lets a finding stay open past its due date for a limited time. It is used in one of these conditions:

- **No fix available:** 
- **Fix breaks function:** the fix was tested and breaks something
- **Canary failure:** the fix failed on the canary and needs investigation before it goes further.
- **Outside the patch mechanism:** the component can't be patched by the program's automation without a separate
  change. 

Rules:

1. One file per exception
2. **Approver is the teammate who did not request it**


5. While approved and unexpired, the ledger rows get `status=exception`
6. **Metrics:** exceptions are reported separately. They never count as remediated.

### Exception register


| ID | Covers | Requested / approved | Expires | Status | POA&M |
|---|---|---|---|---|---|
| EXC-001 | lxd snap 5.0.0, 8 findings | Spencer / Ryan, 2026-11-20 | 2026-12-04 | closed 2026-11-30 (snaps removed, 34bd230) | POAM-001 |
| EXC-002 | kernel -204 no fix, 1,692 findings | Ryan / Spencer, 2026-11-23 | 2026-12-07 | replaced by EXC-005 | POAM-002 |
| EXC-003 | kernel -204 no fix, 43 findings EXC-002 missed | Spencer / Ryan, 2026-11-23 | 2026-12-07 | replaced by EXC-005 | POAM-002 |
| EXC-004 | kernel -204 no fix, all 3,372 open rows | Spencer / Ryan, 2026-12-01 | 2026-12-07 | replaced by EXC-005 | POAM-002 |
| EXC-005 | renewal of EXC-002/003/004, 4,948 kernel rows | Spencer / Ryan, 2026-12-02 | 2026-12-16 | approved | POAM-002 |
| EXC-006 | no public fix, 1,321 rows (kernel 1,302, libde265/libaom3 19) | Spencer / Ryan, 2026-12-09 | 2026-12-16 | approved | POAM-002, POAM-003 |
