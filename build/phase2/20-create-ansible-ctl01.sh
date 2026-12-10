#!/bin/bash
# Phase 2: create VM 611 ansible-ctl01 (Ubuntu 24.04 cloud image, lab-only NIC on vmbr60)
set -euo pipefail
VMID=611
IMG=local:import/noble-server-cloudimg-amd64-20261017.qcow2
if qm status $VMID >/dev/null 2>&1; then echo "VMID $VMID already exists - refusing"; exit 1; fi
cp /root/c6-build/cloud-init/ansible-ctl01/network-config.yaml /var/lib/vz/c6-snippets/snippets/ansible-ctl01-network.yaml
/root/c6-build/phase2/10-gen-ansible-ctl01-userdata.sh
qm create $VMID --name ansible-ctl01 --pool c6-lab --tags c6 \
  --ostype l26 --machine q35 --cpu host --cores 2 --memory 2048 --balloon 0 \
  --scsihw virtio-scsi-single \
  --scsi0 local-lvm:0,import-from=$IMG,discard=on,iothread=1,ssd=1 \
  --ide2 local-lvm:cloudinit --boot order=scsi0 \
  --serial0 socket --vga serial0 --agent enabled=1 \
  --net0 virtio=BC:24:11:C6:06:11,bridge=vmbr60,firewall=0 \
  --cicustom user=c6-snippets:snippets/ansible-ctl01-user.yaml,network=c6-snippets:snippets/ansible-ctl01-network.yaml \
  --description "C6 Ansible control node 10.60.0.11 (vmbr60 only). Reach via ProxyJump c6admin@10.2.126.60. Built by /root/c6-build/phase2/20-create-ansible-ctl01.sh"
qm resize $VMID scsi0 30G
