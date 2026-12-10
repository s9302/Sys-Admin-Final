#!/bin/bash
# Phase 4: remove both install CDs from win-dc01 and delete the unattend ISO (it holds the Administrator password, base64).
set -euo pipefail
VMID=631
qm set $VMID --delete ide0,ide2 >/dev/null
qm set $VMID --boot order=sata0 >/dev/null
rm -f /var/lib/vz/template/iso/c6-win-dc01-unattend.iso
qm config $VMID | grep -E "^(ide|boot|net0)"
ls /var/lib/vz/template/iso/c6-win-dc01-unattend.iso 2>/dev/null && exit 1 || echo "unattend ISO deleted"
