#!/bin/bash
# Phase 3: create lnx-app01 (621) and lnx-web01 (622) from the Ubuntu 22.04 GA cloud image (release-20220420).
set -euo pipefail
IMG=local:import/jammy-server-cloudimg-amd64-20220420.qcow2
create() { # vmid name ip mac role
  local VMID=$1 H=$2 IP=$3 MAC=$4 ROLE=$5
  if qm status $VMID >/dev/null 2>&1; then echo "VMID $VMID exists - skipping"; return; fi
  /root/c6-build/phase3/10-gen-fleet-linux-cloudinit.sh $H $IP $MAC
  qm create $VMID --name $H --pool c6-lab --tags "c6;fleet;outdated" \
    --ostype l26 --machine q35 --cpu host --cores 2 --memory 2048 --balloon 0 \
    --scsihw virtio-scsi-single \
    --scsi0 local-lvm:0,import-from=$IMG,discard=on,iothread=1,ssd=1 \
    --ide2 local-lvm:cloudinit --boot order=scsi0 \
    --serial0 socket --vga serial0 --agent enabled=1 \
    --net0 virtio=$MAC,bridge=vmbr60,firewall=0 \
    --cicustom user=c6-snippets:snippets/$H-user.yaml,network=c6-snippets:snippets/$H-network.yaml \
    --description "C6 fleet: $ROLE. $IP (vmbr60 only). DELIBERATELY OUTDATED - do not apt upgrade outside the patch program. Built by /root/c6-build/phase3/20-create-fleet-linux.sh"
  qm resize $VMID scsi0 32G
}
create 621 lnx-app01 10.60.0.21 BC:24:11:C6:06:21 "MariaDB + Samba, patch canary"
create 622 lnx-web01 10.60.0.22 BC:24:11:C6:06:22 "Apache + PHP, internet-exposed via lab-gw01 DNAT 80/443"
