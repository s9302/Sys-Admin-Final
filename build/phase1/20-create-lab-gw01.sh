#!/bin/bash
# Phase 1: create VM 601 lab-gw01 (Ubuntu 24.04 cloud image, router/NAT/firewall/DNS fwd)
set -euo pipefail
VMID=601
IMG=local:import/noble-server-cloudimg-amd64-20261017.qcow2
if qm status $VMID >/dev/null 2>&1; then echo "VMID $VMID already exists - refusing"; exit 1; fi
ping -c2 -W1 10.2.126.60 >/dev/null 2>&1 && { echo "10.2.126.60 answers ping - refusing"; exit 1; }
cp /root/c6-build/cloud-init/lab-gw01/network-config.yaml /var/lib/vz/c6-snippets/snippets/lab-gw01-network.yaml
/root/c6-build/phase1/10-gen-lab-gw01-userdata.sh
qm create $VMID --name lab-gw01 --pool c6-lab --tags c6 \
  --ostype l26 --machine q35 --cpu host --cores 1 --memory 1024 --balloon 0 \
  --scsihw virtio-scsi-single \
  --scsi0 local-lvm:0,import-from=$IMG,discard=on,iothread=1,ssd=1 \
  --ide2 local-lvm:cloudinit --boot order=scsi0 \
  --serial0 socket --vga serial0 --agent enabled=1 \
  --net0 virtio=BC:24:11:7D:EE:8B,bridge=vmbr0,firewall=0 \
  --net1 virtio=BC:24:11:F0:F5:87,bridge=vmbr60,firewall=0 \
  --cicustom user=c6-snippets:snippets/lab-gw01-user.yaml,network=c6-snippets:snippets/lab-gw01-network.yaml \
  --description "C6 lab gateway: WAN 10.2.126.60 (vmbr0) / LAN 10.60.0.1 (vmbr60). nftables NAT+filter, dnsmasq DNS fwd. Built by /root/c6-build/phase1/20-create-lab-gw01.sh"
qm resize $VMID scsi0 16G
