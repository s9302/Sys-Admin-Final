# C6 architecture

> Diagram: `docs/architecture.png` (vector: `docs/architecture.svg`), drawn 2026-12-10 from the deployed firewall rules
> (`build/cloud-init/lab-gw01/nftables.conf`). The lists below are the same content as text. TODO: review.

![Architecture](architecture.png)

## Zones (draw as boxes)
1. **Campus / cluster network 10.2.126.0/24** — Proxmox host `proxmox` 10.2.126.19 (API :8006), Wazuh manager 10.2.126.24.
2. **C6 lab 10.60.0.0/24 (bridge vmbr60, PVE pool c6-lab)** — behind lab-gw01; no other way in.
3. **Management overlay (Tailscale)** — admin access to ansible-ctl01 only (tag:c6-lab, ACL-locked).
4. **Internet** — Ubuntu archive / Windows Update / Chocolatey, egress only through lab-gw01 allow-list.

## Components (each node label: hostname · IP · role)
- lab-gw01 · 10.60.0.1 / WAN 10.2.126.60 · nftables firewall + NAT, dnsmasq DNS, chrony NTP (trust boundary)
- ansible-ctl01 · 10.60.0.11 · Ansible controller, repo /opt/c6, scripts, ledger
- lnx-app01 · 10.60.0.21 · Ubuntu 22.04, MariaDB + Samba, patch canary
- lnx-web01 · 10.60.0.22 · Ubuntu 22.04, Apache + PHP, exposed (DNAT 80/443 from WAN)
- win-dc01 · 10.60.0.31 · Server 2022, AD DS/DNS c6.lab, file share
- Wazuh manager · 10.2.126.24 · vuln detection, indexer (read-only user c6-reader)
- Proxmox VE · 10.2.126.19 · snapshots via scoped API token svc-ansible@pve!snapshots

## Data flows (arrows, label protocol/port)
1. Agents (3 hosts) -> Wazuh manager: 1514/1515 TCP via lab-gw01 (inventory + vuln events)
2. ansible-ctl01 -> Wazuh indexer: HTTPS read-only export (`export_findings.py`)
3. ansible-ctl01 -> Linux hosts: SSH 22 (svc-ansible, key restricted from 10.60.0.11)
4. ansible-ctl01 -> win-dc01: WinRM HTTPS 5986 (pinned cert)
5. ansible-ctl01 -> Proxmox API :8006: snapshot / rollback (pool c6-lab only)
6. Fleet -> Internet package mirrors: via lab-gw01, opened only in windows (TODO confirm: allow-list paths)
7. Internet/WAN -> lnx-web01: HTTP/HTTPS DNAT (exposure for scoring)
8. Report flow: export -> reconcile -> prioritize -> ledger -> metrics -> BEFORE-AFTER / evidence (draw on ansible-ctl01 as a small pipeline)
9. Admin -> ansible-ctl01 via Tailscale (SSH)

## Trust boundaries to mark
- lab-gw01 between campus and lab; Tailscale boundary to controller; PVE token scope; Wazuh reader scope.
- TODO: firewall suite result (30/30 on 2026-11-20; 29/30 on 2026-12-09, D61).
