#!/bin/bash
# Render cloud-init (user-data + network-config) for an OUTDATED Ubuntu 22.04 fleet VM.
# Usage: 10-gen-fleet-linux-cloudinit.sh <hostname> <ip> <mac> [dns]
# Release pocket ONLY (no -updates/-security), no upgrades, apt timers masked, unattended-upgrades purged.
set -euo pipefail
H=$1; IP=$2; MAC=$3; DNS=${4:-10.60.0.1}
B=/root/c6-build; D=$B/cloud-init/$H; S=/var/lib/vz/c6-snippets/snippets; mkdir -p $D
keys() { sed "s/^/      - /" $B/keys/c6-lab-authorized_keys.pub; }
cat > $D/network-config.yaml <<YAML
# $H network-config (cloud-init v2) - lab only (vmbr60). DNS moves to 10.60.0.31 once win-dc01 exists.
version: 2
ethernets:
  eth0:
    match: {macaddress: "${MAC,,}"}
    set-name: eth0
    addresses: [$IP/24]
    routes: [{to: default, via: 10.60.0.1}]
    nameservers: {addresses: [$DNS], search: [c6.lab]}
YAML
cat > $D/user-data.yaml <<YAML
#cloud-config
# $H - C6 fleet host, deliberately OUTDATED (Ubuntu 22.04 GA image + jammy release pocket only)
hostname: $H
fqdn: $H.c6.lab
manage_etc_hosts: true
timezone: America/Denver
ssh_pwauth: false
disable_root: true
# keep host keys if cloud-init sees a new instance-id (user-data change, snapshot rollback)
ssh_deletekeys: false
users:
  - name: c6admin
    gecos: C6 lab admin
    groups: [adm, sudo]
    shell: /bin/bash
    sudo: "ALL=(ALL) NOPASSWD:ALL"
    lock_passwd: true
    ssh_authorized_keys:
$(keys)
  - name: svc-ansible
    gecos: C6 Ansible service account (managed from ansible-ctl01 only)
    shell: /bin/bash
    sudo: "ALL=(ALL) NOPASSWD:ALL"
    lock_passwd: true
    ssh_authorized_keys:
      - from="10.60.0.11" $(cat $B/keys/svc-ansible.pub)
apt:
  preserve_sources_list: false
  sources_list: |
    # C6 baseline: release pocket ONLY - no jammy-updates, no jammy-security (deliberately outdated)
    deb http://archive.ubuntu.com/ubuntu jammy main restricted universe
package_update: true
package_upgrade: false
package_reboot_if_required: false
packages:
  - qemu-guest-agent
bootcmd:
  - [systemctl, mask, --now, apt-daily.timer, apt-daily-upgrade.timer]
write_files:
  - path: /etc/systemd/timesyncd.conf.d/c6-lab.conf
    permissions: "0644"
    content: |
      # lab hosts sync time from lab-gw01 (internet NTP is blocked)
      [Time]
      NTP=10.60.0.1
      FallbackNTP=
runcmd:
  - [apt-get, purge, -y, unattended-upgrades]
  # snap is a second update channel: hold auto-refresh (snapd 2.55 allows max ~90 days; renewed by fleet-linux-baseline.yml)
  - [sh, -c, 'snap wait system seed.loaded && snap set system refresh.hold="\$(date --date=+89days +%Y-%m-%dT%H:%M:%S%:z)"']
  - [systemctl, enable, --now, qemu-guest-agent]
  - [systemctl, restart, systemd-timesyncd]
YAML
cp $D/user-data.yaml $S/$H-user.yaml; cp $D/network-config.yaml $S/$H-network.yaml
python3 -c "import yaml;[yaml.safe_load(open(f)) for f in ['$S/$H-user.yaml','$S/$H-network.yaml']]"
echo "rendered $H ($IP, $MAC, dns $DNS)"
