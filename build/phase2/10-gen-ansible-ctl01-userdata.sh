#!/bin/bash
# Render cloud-init user-data for ansible-ctl01 (Ansible control node)
set -euo pipefail
B=/root/c6-build; D=$B/cloud-init/ansible-ctl01
OUT=/var/lib/vz/c6-snippets/snippets/ansible-ctl01-user.yaml
keys() { sed "s/^/      - /" $B/keys/c6-lab-authorized_keys.pub; }
cat > $OUT <<YAML
#cloud-config
hostname: ansible-ctl01
fqdn: ansible-ctl01.c6.lab
manage_etc_hosts: true
timezone: America/Denver
ssh_pwauth: false
disable_root: true
# keep host keys if cloud-init sees a new instance-id (e.g. after a user-data change)
ssh_deletekeys: false
groups: [c6]
users:
  - name: c6admin
    gecos: C6 lab admin
    groups: [adm, sudo, c6]
    shell: /bin/bash
    sudo: "ALL=(ALL) NOPASSWD:ALL"
    lock_passwd: true
    ssh_authorized_keys:
$(keys)
  - name: svc-ansible
    gecos: C6 Ansible service account
    groups: [c6]
    shell: /bin/bash
    lock_passwd: true
apt:
  sources:
    ansible-ppa:
      source: "ppa:ansible/ansible"
package_update: true
package_upgrade: true
package_reboot_if_required: true
packages:
  - qemu-guest-agent
  - ansible-core
  - python3-winrm
  - python3-proxmoxer
  - python3-requests
  - python3-pandas
  - nmap
  - git
  - dnsutils
  - jq
  - acl
  - python3-venv
  - smbclient
write_files:
  - path: /etc/systemd/timesyncd.conf.d/c6-lab.conf
    permissions: "0644"
    content: |
      # lab hosts sync time from lab-gw01 (internet NTP is blocked)
      [Time]
      NTP=10.60.0.1
      FallbackNTP=
runcmd:
  - [systemctl, enable, --now, qemu-guest-agent]
  - [systemctl, restart, systemd-timesyncd]
  - [su, -, svc-ansible, -c, 'test -f ~/.ssh/id_ed25519 || ssh-keygen -q -t ed25519 -N "" -C svc-ansible@ansible-ctl01 -f ~/.ssh/id_ed25519']
YAML
cp $OUT $D/user-data.yaml
echo "wrote $OUT"
