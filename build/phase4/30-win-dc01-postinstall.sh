#!/bin/bash
# Phase 4: after c6-firstlogon.ps1 shuts win-dc01 down.
# 1. waits for VM 631 = stopped   2. reads C:\c6\firstlogon.log READ-ONLY from the powered-off disk (loop ro + ntfs3 ro)
# 3. requires C6-FIRSTLOGON-OK, prints the WinRM HTTPS thumbprint (used to pin the cert on ansible-ctl01 - no TOFU)
# 4. sets link_down=0 and starts the VM. Log copy: phase4/firstlogon-<date>.log (no secrets in it)
set -euo pipefail
VMID=631 TIMEOUT=${TIMEOUT:-3600}   # install + first logon takes ~7 min; a timeout means it is stuck - check the console
D=$(dirname "$0"); LOG=$D/firstlogon-$(date +%F-%H%M).log
end=$((SECONDS+TIMEOUT))
until [ "$(qm status $VMID | awk "{print \$2}")" = stopped ]; do [ $SECONDS -lt $end ] || { echo "timeout waiting for stop"; exit 1; }; sleep 15; done
DEV=$(pvesm path local-lvm:vm-$VMID-disk-0); lvchange -ay "$DEV" >/dev/null 2>&1 || true
M=$(mktemp -d); L=$(losetup -f --show -r -P "$DEV")
cleanup(){ umount "$M" 2>/dev/null || true; losetup -d "$L" 2>/dev/null || true; rmdir "$M"; }; trap cleanup EXIT
mount -t ntfs3 -o ro "${L}p2" "$M"
# PS 5.1 transcripts are UTF-8 with BOM here; decode UTF-16 only if the file has a UTF-16 BOM
python3 -c 'import sys; b=open(sys.argv[1],"rb").read(); sys.stdout.write(b.decode("utf-16" if b[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"))' "$M/c6/firstlogon.log" > "$LOG"
tr -d "\r" < "$LOG" | grep -E "C6-FIRSTLOGON|NoAutoUpdate|^NIC|thumbprint|^Build|^OSVersion" || true
grep -q "C6-FIRSTLOGON-OK" "$LOG" || { echo "first logon did NOT report OK - link stays down"; exit 1; }
grep -q "C6-FIRSTLOGON-FAILED" "$LOG" && { echo "first logon reported FAILED"; exit 1; }
cleanup; trap - EXIT
qm set $VMID --net0 e1000e=BC:24:11:C6:06:31,bridge=vmbr60,firewall=0 >/dev/null
qm start $VMID
echo "link up, VM started"
