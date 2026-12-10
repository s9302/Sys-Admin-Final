# C6 Vulnerability Management Standard

> OUTLINE: each section lists what it must say and where the detail already is. `TODO` = write as policy ("must/shall").
> Numbers come from `config/policy.yml`; keep them identical.

## 1. Purpose
- TODO: why the standard exists (find, rank, fix or formally accept vulnerabilities within a deadline, with evidence).

## 2. Scope
- In scope: lnx-app01, lnx-web01 (Ubuntu 22.04), win-dc01 (Server 2022) — OS packages and installed applications.
- Infrastructure (lab-gw01, ansible-ctl01): TODO decide — managed but not in the scanned fleet? say so.
- Out of scope: Proxmox host, Wazuh manager (owned by others). Snaps: in scope since D3/POAM-001 (TODO confirm wording).
- Asset register: `inventory/assets.yml` (criticality, exposure, owner).

## 3. Roles and responsibilities
| Role | Who | Responsibilities |
|---|---|---|
| Program owner / patch operator | TODO (Spencer?) | TODO |
| Approver / reviewer | TODO (Ryan?) | TODO |
| Exception requester / approver | either; approver = the teammate who did not request it (`approver_rule`) | |
| Change approver (windows) | Spencer or Ryan go-ahead, recorded in `evidence/cycleN/change-record.md` | |
| Automation (AI assistant) | runs playbooks only within approved windows | TODO see FINAL-REPORT sec 6 |

## 4. Scanning
- Tool: Wazuh 4.14.9 agents (authenticated, in-OS inventory) on all three hosts; read-only export via `c6-reader`.
- Cadence: TODO state it — continuous agent inventory; export + ledger update before every window and after every change;
  daily SLA watch 06:30 (`scripts/sla_watch.sh`).
- Rescan after every change, held until inventory matches a fresh package manifest (`wait_findings_current.py`).
- Credential/coverage check every scan: `playbooks/credcheck.yml`, `reconcile.py` (false positives, stale rows, coverage gaps).

## 5. Prioritization
- risk = CVSS x criticality (1.5/1.2/1.0) x exposure (1.3/1.0) + EPSS bonus (0-3); KEV forces P1; no CVSS -> P3 "unscored".
- P1 >= 13, P2 >= 9, P3 >= 5, P4 < 5. Detail + worked example: `docs/PRIORITIZATION.md`.

## 6. Remediation SLAs
| Priority | Lab SLA | Production equivalent |
|---|---|---|
| P1 | 48 h | 15 days |
| P2 | 7 days | 30 days |
| P3 | 14 days | 90 days |
| P4 | 21 days | 180 days / accept |
- Clock: `max(first_detected, program_start)`; reopened findings restart. Detail: `docs/SLA-EXCEPTIONS.md`.

## 7. Patch windows and change control
- Standard: Saturday 19:00–22:00 America/Denver; scope posted in a pre-cycle report, go-ahead recorded.
- Emergency: any time inside a P1 SLA, with a go-ahead.
- Order: canary lnx-app01 -> 60 min soak + alert check -> lnx-web01 -> win-dc01 apps -> Windows CU. Health gates stop the run.
- Scope rule: TODO (scope as approved; growth after a feed update needs a new go-ahead — D54).

## 8. Rollback
- Before every change: VM snapshot `pre-patch-cycle<N>` (`pve-snapshot.yml`) + package manifests.
- Package rollback (`rollback-linux.yml mode=package`), snapshot rollback (`mode=snapshot`), Windows `rollback-windows.yml`.
- Tested: `evidence/rollback-tests/`, demo run 2026-12-09. ZFS limit: rollback only to the newest snapshot (D28).
- Snapshot retention: TODO rule (kept until the next cycle is verified / owner says delete).

## 9. Exceptions and POA&M
- Allowed reasons: TODO (no fix available, ESM-only fix, business need…).
- Max 14 days (lab) / 90 days (prod); requires compensating controls + evidence check; approver = other teammate;
  renewals are new exception files. Applied by `scripts/apply_exception.py`.
- Every exception has a POA&M entry (`docs/POAM.md`).

## 10. Metrics and reporting
- Per cycle: open by severity/priority, overdue, % closed within SLA, MTTR, total risk, KEV open (`docs/METRICS.md`).
- Before/after report per cycle and final (`docs/BEFORE-AFTER.md`).

## 11. Review
- TODO: who reviews this standard and when.
