#!/bin/bash
# Phase 4: create win-dc01 (631). q35 + SeaBIOS, SATA 64 GB, e1000e on vmbr60 with link_down=1 (no network during setup).
# CD1 = Server 2022 eval ISO (ide2), CD2 = unattend ISO (ide0). No virtio drivers needed.
set -euo pipefail
VMID=631 H=win-dc01 MAC=BC:24:11:C6:06:31
ISO=local:iso/SERVER_EVAL_x64FRE_en-us.iso
UNATTEND=local:iso/c6-win-dc01-unattend.iso
if qm status $VMID >/dev/null 2>&1; then echo "VMID $VMID exists - refusing"; exit 1; fi
pvesm path $ISO >/dev/null && pvesm path $UNATTEND >/dev/null
qm create $VMID --name $H --pool c6-lab --tags "c6;fleet;outdated;windows" \
  --ostype win11 --machine q35 --bios seabios --cpu host --cores 2 --memory 4096 --balloon 0 \
  --sata0 local-lvm:64,discard=on,ssd=1 \
  --ide2 $ISO,media=cdrom --ide0 $UNATTEND,media=cdrom \
  --boot "order=sata0;ide2" \
  --net0 e1000e=$MAC,bridge=vmbr60,firewall=0,link_down=1 \
  --vga std --agent enabled=0 \
  --description "C6 fleet: AD DS + DNS (c6.lab), file share, outdated 3rd-party apps. 10.60.0.31 (vmbr60 only). DELIBERATELY OUTDATED - no Windows Update outside the patch program. Built by /root/c6-build/phase4/20-create-win-dc01.sh"
qm config $VMID
