#!/bin/bash
# Generate cloud-init user-data for lab-gw01 from the config files in cloud-init/lab-gw01/
set -euo pipefail
B=/root/c6-build; D=$B/cloud-init/lab-gw01
OUT=/var/lib/vz/c6-snippets/snippets/lab-gw01-user.yaml
ind() { sed "s/^/      /" "$1"; }
keys() { sed "s/^/      - /" $B/keys/c6-lab-authorized_keys.pub; }
{
cat <<YAML
#cloud-config
hostname: lab-gw01
fqdn: lab-gw01.c6.lab
manage_etc_hosts: true
timezone: ${TZ_LAB:-America/Denver}
ssh_pwauth: false
disable_root: true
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
# keep host keys if cloud-init sees a new instance-id (e.g. after a user-data change)
ssh_deletekeys: false
package_update: true
package_upgrade: true
package_reboot_if_required: true
packages:
  - qemu-guest-agent
  - nftables
  - dnsmasq
  - dnsutils
  - tcpdump
  - chrony
write_files:
  - path: /etc/sysctl.d/99-c6-router.conf
    permissions: "0644"
    content: |
$(ind $D/99-c6-router.conf)
  - path: /etc/dnsmasq.d/c6-lab.conf
    permissions: "0644"
    content: |
$(ind $D/dnsmasq-c6-lab.conf)
  - path: /etc/chrony/conf.d/c6-lab.conf
    permissions: "0644"
    content: |
$(ind $D/chrony-c6-lab.conf)
  - path: /etc/nftables.conf
    permissions: "0755"
    defer: true
    content: |
$(ind $D/nftables.conf)
runcmd:
  - [sysctl, --system]
  - [systemctl, enable, --now, qemu-guest-agent]
  - [systemctl, enable, nftables]
  - [systemctl, restart, nftables]
  - [systemctl, enable, dnsmasq]
  - [systemctl, restart, dnsmasq]
  - [systemctl, restart, chrony]
YAML
} > $OUT
cp $OUT $D/user-data.yaml
echo "wrote $OUT"
