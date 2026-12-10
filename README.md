# C6 – Patch and Vulnerability Management Program

Spencer Smith & Ryan Rushton. Isolated lab on Proxmox VE (`proxmox`, 10.2.126.19), bridge `vmbr60`, 10.60.0.0/24.

> OUTLINE: headings and facts are filled in; `TODO` marks prose to write.

## What this project is
For out project we designed a five week vulnerability management program. 
- TODO (3-4 sentences): a five-week vulnerability management program for a small outdated fleet (2 Ubuntu 22.04, 1 Windows
  Server 2022): authenticated scanning with Wazuh, risk-based prioritization (CVSS x criticality x exposure + EPSS, KEV forces P1),
  SLAs and exceptions, Ansible patching with a canary, health gates and rollback, and metrics across 4 cycles + 4 emergency changes.
- Headline result (from `docs/BEFORE-AFTER.md`): open 33,845 -> 31 (demo rows only), KEV 154 -> 0, risk 288,537 -> TODO (final + EXC-006).

## Table of contents
| Deliverable (rubric) | File |
|---|---|
| Vulnerability management standard | [docs/STANDARD.md](docs/STANDARD.md) (detail: [SLA-EXCEPTIONS](docs/SLA-EXCEPTIONS.md), [PRIORITIZATION](docs/PRIORITIZATION.md), [config/policy.yml](config/policy.yml)) |
| Scan reports and metrics | [docs/BEFORE-AFTER.md](docs/BEFORE-AFTER.md), [docs/METRICS.md](docs/METRICS.md), per cycle: `evidence/cycle*/summary.md`, charts `evidence/metrics/*.png` |
| POA&M | [docs/POAM.md](docs/POAM.md), exceptions in [exceptions/](exceptions/) |
| Automation package | [Rebuild](#rebuild-from-scratch) below, [build/README.md](build/README.md), `playbooks/`, `scripts/`, `tests/` |
| Architecture diagram | [docs/architecture.png](docs/architecture.png) (spec: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)) |
| Lessons learned | [lessons-learned.md](lessons-learned.md) |
| Narrative report | [docs/FINAL-REPORT.md](docs/FINAL-REPORT.md) |
| Deviations from plan | [docs/DEVIATIONS.md](docs/DEVIATIONS.md) (D1-D61) |
| Demo | [docs/DEMO-SCRIPT.md](docs/DEMO-SCRIPT.md), recording `evidence/demo/demo-run-20261209.typescript` |

## Hosts
| Host | IP | VMID | Role |
|---|---|---|---|
| lab-gw01 | 10.60.0.1 / WAN 10.2.126.60 | 601 | Router/NAT/firewall (nftables), DNS forwarder (dnsmasq), NTP |
| ansible-ctl01 | 10.60.0.11 | 611 | Ansible control, scripts, this repo |
| lnx-app01 | 10.60.0.21 | 621 | Ubuntu 22.04 (outdated) – MariaDB + Samba, **patch canary** |
| lnx-web01 | 10.60.0.22 | 622 | Ubuntu 22.04 (outdated) – Apache + PHP, exposed via DNAT 80/443 |
| win-dc01 | 10.60.0.31 | 631 | Windows Server 2022 (outdated) – AD DS/DNS `c6.lab`, file share |

Wazuh manager (existing, outside the lab): 10.2.126.24, v4.14.9.

## Repository layout
- `build/` – PVE-host build scripts, cloud-init, unattend, verified downloads (`SOURCES.md`), pinned baseline manifests
- `inventory/` – `hosts.yml` (groups `linux_fleet`, `windows_fleet`, `canary`, `lab_infra`), `assets.yml`, group_vars, vault (encrypted)
- `config/policy.yml` – scoring, SLAs, windows, exception limits (every script reads it)
- `playbooks/`, `scripts/`, `tests/` – automation and its tests
- `exceptions/` – EXC-001..006; `data/ledger.csv` – findings ledger
- `evidence/` – scans, patch runs, rescans, metrics, per cycle
- `docs/` – standard, procedures, report

## Prerequisites
- TODO: check list.
- Proxmox VE 8.x host with a free bridge for 10.60.0.0/24, ZFS storage (note D28: rollback only to newest snapshot), ~X GB disk (TODO).
- A Wazuh 4.14.x manager reachable from the lab gateway, with vulnerability detection on; read-only indexer user (`c6-reader`).
- Downloads listed with hashes in `build/SOURCES.md` (Ubuntu 22.04 `release-20220420` cloud image, Server 2022 Eval ISO, Wazuh agents).
- Ansible control: ansible-core 2.21.5, collections pinned in `requirements.yml`, Python venv `/opt/c6-venv` from hash-pinned
  `build/phase2/requirements-venv.txt` + `scripts/requirements-prioritize.txt`.
- Secrets NOT in the repo: vault password (`/etc/c6/vault-pass`), PVE token, Windows admin password. TODO: say how a rebuilder creates their own.

## Rebuild from scratch
TODO: verify each command, in order. Detail per step in `build/README.md`.
1. **Network + gateway (PVE host, root):** `build/phase1/00-pool-storage.sh`, `10-gen-lab-gw01-userdata.sh`, `20-create-lab-gw01.sh`, `30-verify-lab-gw01.sh`
2. **Controller:** `build/phase2/10-…`, `20-create-ansible-ctl01.sh`, `30-pve-snapshot-role.sh`, `31-pve-snapshot-token.sh | … ansible-vault encrypt`, `45-provision-ansible-ctl01.sh`
3. **On ansible-ctl01:** clone repo to `/opt/c6`; `sudo ansible-galaxy collection install -p /usr/share/ansible/collections -r requirements.yml`; `ansible-playbook playbooks/lab-gw01.yml`
4. **Linux fleet:** `build/phase3/10-gen-fleet-linux-cloudinit.sh`, `20-create-fleet-linux.sh`, `30-fleet-hostkeys.sh`; `ansible-playbook playbooks/fleet-linux-baseline.yml`; compare `dpkg-query -W` to `build/manifests/<host>-baseline.txt`
5. **Windows:** `build/phase4/10…40` scripts; `ansible-playbook playbooks/win-dc01.yml -e c6_win_bootstrap=true`, then without; compare `build/manifests/win-dc01-baseline.txt`
6. **Baseline snapshot:** `ansible-playbook playbooks/pve-snapshot.yml -e target=all_fleet -e snap_name=baseline-vuln -e snap_offline=true` (TODO: target name)
7. **Injected vulns (W8):** `ansible-playbook playbooks/inject-w8.yml` (see `docs/INJECTIONS.md`)
8. **Scan + report (one cycle):** `export_findings.py` -> `credcheck.yml` -> `reconcile.py` -> `prioritize.py` -> `update_ledger.py` -> `metrics.py` -> `before_after.py` (exact flags: TODO copy from `docs/METRICS.md` / FINAL-REPORT 3.5)
9. **Patch:** `ansible-playbook playbooks/patch-linux.yml -e cycle=N …`, `patch-windows.yml`; rollback `rollback-linux.yml` / `rollback-windows.yml`
10. **Tests:** `/opt/c6-venv/bin/python -m pytest tests/`; secrets check `scripts/secret_scan.sh`
