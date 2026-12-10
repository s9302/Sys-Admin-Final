# /root/c6-build - C6 Patch & Vulnerability Management lab (Spencer Smith & Ryan Rushton)

Run scripts in order per phase. All lab VMs: pool `c6-lab`, tag `c6`, bridge `vmbr60` (10.60.0.0/24).

## Phase 1 - isolated network + lab-gw01
- `net/interfaces.orig.*`, `net/interfaces.proposed` - host /etc/network/interfaces before/after (adds vmbr60 only); applied with `ifreload -a`
- `phase1/00-pool-storage.sh` - pool c6-lab + snippets-only storage c6-snippets (/var/lib/vz/c6-snippets)
- `cloud-init/lab-gw01/` - nftables.conf, sysctl, dnsmasq config, network-config.yaml (source of truth)
- `phase1/10-gen-lab-gw01-userdata.sh` - renders cloud-init/lab-gw01/* into c6-snippets:snippets/lab-gw01-user.yaml
- `phase1/20-create-lab-gw01.sh` - creates VM 601 (refuses if VMID exists or 10.2.126.60 is in use);
  (renders user-data and copies network-config.yaml into c6-snippets itself)
- `phase1/30-verify-lab-gw01.sh` - temporary netns on vmbr60, 20 allow/block tests, self-cleaning; logs `*.log`
- `keys/c6-lab-authorized_keys.pub` - public keys allowed on lab VMs (c6admin)

## Phase 2 - ansible-ctl01 + Proxmox snapshot token
- `cloud-init/ansible-ctl01/` - network-config.yaml (10.60.0.11, gw/DNS 10.60.0.1), rendered user-data.yaml
- `phase2/10-gen-ansible-ctl01-userdata.sh` - renders user-data (Ansible PPA, packages, users c6admin + svc-ansible, svc-ansible ed25519 key generated ON the VM)
- `phase2/20-create-ansible-ctl01.sh` - creates VM 611 (vmbr60 only, MAC BC:24:11:C6:06:11)
- `phase2/30-pve-snapshot-role.sh` - role C6Snapshot (VM.Audit, VM.Snapshot, VM.Snapshot.Rollback, VM.PowerMgmt), user svc-ansible@pve, ACL /pool/c6-lab
- `phase2/31-pve-snapshot-token.sh` - token svc-ansible@pve!snapshots (privsep); prints secret once -> piped into ansible-vault on ansible-ctl01:
  `ssh pve 31-pve-snapshot-token.sh | ssh ansible-ctl01 '<json->yaml> | ansible-vault encrypt --output /opt/c6/inventory/group_vars/all/vault.yml -'`
- `phase2/32-test-pve-token.sh` - scope test (secret on stdin), 12 checks; log `*.log`
- `phase1/10-gen-lab-gw01-userdata.sh` now also adds svc-ansible (key restricted from="10.60.0.11") + ssh_deletekeys: false
- `keys/svc-ansible.pub` - public key for the Linux fleet (Phase 3)
- Collections + repo setup: see /opt/c6/requirements.yml and /opt/c6/README.md on ansible-ctl01
- `phase2/45-provision-ansible-ctl01.sh` - post-cloud-init steps on ansible-ctl01 (repo dir, vault pass, collections, venv)
- `phase2/50-tailscale-ansible-ctl01.sh` - Tailscale (auth key via stdin; --accept-dns=false)
- `phase2/requirements-venv.txt` - hash-pinned proxmoxer 2.3.0 for /opt/c6-venv
- `keys/pve-root-ca.pem` - PVE cluster root CA (public) for TLS verification of proxmox.internal:8006
- Firewall additions (approved): ansible-ctl01 -> 10.2.126.19:8006; NTP (chrony on lab-gw01) for 10.60.0.0/24.
  Deployed with `/opt/c6/playbooks/lab-gw01.yml` (check -> apply -> idempotence logs in /opt/c6/evidence/phase2/)

## Phase 3 - outdated Linux fleet (lnx-app01 621, lnx-web01 622)
- Image: Ubuntu 22.04 GA `release-20220420` (earliest listed), kernel 5.15.0-25. See SOURCES.md.
- `phase3/10-gen-fleet-linux-cloudinit.sh <host> <ip> <mac> [dns]` - user-data + network-config: jammy release pocket ONLY,
  package_upgrade false, apt-daily timers masked (bootcmd), unattended-upgrades purged, svc-ansible (from="10.60.0.11") + c6admin
- `phase3/20-create-fleet-linux.sh` - creates VMs 621/622 (vmbr60 only, tags c6;fleet;outdated)
- `phase3/30-fleet-hostkeys.sh` - host keys via guest agent for svc-ansible known_hosts (no TOFU)
- Software, content, holds, Wazuh agent: `/opt/c6/playbooks/fleet-linux-baseline.yml` (run from ansible-ctl01)
- `manifests/<host>-baseline.txt` - `dpkg-query -W` at baseline
- Snapshot `baseline-vuln` (powered off): `/opt/c6/playbooks/pve-snapshot.yml -e target=linux_fleet -e snap_name=baseline-vuln -e snap_offline=true`
- Snap refresh held until 2027-01-20 (`snap set system refresh.hold=...`; snapd 2.55 max ~90 days) - see report

## Phase 4 - win-dc01 (631): Windows Server 2022, AD DS c6.lab
- ISO: Server 2022 Evaluation en-US (`local:iso/SERVER_EVAL_x64FRE_en-us.iso`), installs build 20348.587 (3 KBs, Mar 2022). See SOURCES.md.
- Administrator password: chosen by Spencer, `/root/c6-build/.secrets/win-dc01-admin-pw` (root 600, NOT copied to the repo) and `vault_win_admin_password` in the Ansible vault.
- `unattend/win-dc01/autounattend.xml.tmpl` + `c6-firstlogon.ps1` - unattended install; NIC is link_down=1 the whole time.
  First logon: Windows Update policy NoAutoUpdate=1, static IP (written to the Tcpip registry key: New-NetIPAddress and netsh
  both fail on a link-down NIC - transcripts of the two failed attempts in `phase4/firstlogon-*-FAILED*.log`), w32tm -> lab-gw01,
  WinRM HTTPS 5986 only (self-signed cert, firewall: 10.60.0.11 only), then shutdown.
- `phase4/10-build-unattend-iso.sh` - renders the template with the password (tmpfs only) into `local:iso/c6-win-dc01-unattend.iso`
- `phase4/20-create-win-dc01.sh` - creates VM 631 (q35/SeaBIOS, SATA 64G, e1000e on vmbr60 link_down=1, no guest agent)
- `phase4/30-win-dc01-postinstall.sh` - waits for the shutdown, reads C:\c6\firstlogon.log from the powered-off disk (ro),
  requires C6-FIRSTLOGON-OK, prints the WinRM thumbprint, sets link up and starts the VM
- WinRM cert pinned on ansible-ctl01 (`inventory/files/win-dc01-winrm.pem`) only after its SHA-1 matched the thumbprint in the log
- `phase4/40-cleanup-unattend.sh` - removes both CDs, deletes the unattend ISO (it contains the password, base64)
- Everything else: `/opt/c6/playbooks/win-dc01.yml` (bootstrap run with `-e c6_win_bootstrap=true`, then as C6\svc-ansible):
  AD forest c6.lab + DNS (forwarder lab-gw01, reverse zone, A/PTR for lab hosts), C6\svc-ansible (Domain Admins), \\win-dc01\Dept,
  7-Zip 23.01 / PuTTY 0.80 / Firefox ESR 115.0 (update disabled by policy), EdgeUpdate off, Wazuh agent 4.14.9,
  shutdownwithoutlogon=1 (so Proxmox ACPI shutdown works at the lock screen), baseline manifest `manifests/win-dc01-baseline.txt`
- Known: Edge updated itself to 156.0 on first network contact, before the EdgeUpdate policy existed. Recorded in the baseline.
- Snapshot `baseline-vuln` (offline): `/opt/c6/playbooks/pve-snapshot.yml -e target=windows_fleet -e snap_name=baseline-vuln -e snap_offline=true`
