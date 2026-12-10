#!/bin/bash
# Phase 2: prove the snapshot token is scoped to /pool/c6-lab. Secret is read from STDIN (from ansible-vault).
set -uo pipefail
read -r SECRET
API=https://localhost:8006/api2/json; H="Authorization: PVEAPIToken=svc-ansible@pve!snapshots=$SECRET"
c() { curl -sk -o /tmp/.c6resp -w "%{http_code}" -H "$H" "$@"; }
pass=0; fail=0
t() { local exp=$1 desc=$2; shift 2; local code; code=$(c "$@"); if [ "$code" = "$exp" ]; then r=PASS; pass=$((pass+1)); else r=FAIL; fail=$((fail+1)); fi; printf "%-4s HTTP %s (want %s) %s\n" $r "$code" "$exp" "$desc"; }
waittask() { local up; up=$(python3 -c "import json;print(json.load(open(\"/tmp/.c6resp\"))[\"data\"])"); for i in $(seq 1 60); do st=$(curl -sk -H "$H" "$API/nodes/proxmox/tasks/$up/status" | python3 -c "import json,sys;d=json.load(sys.stdin)[\"data\"];print(d[\"status\"],d.get(\"exitstatus\",\"\"))"); [[ $st == stopped* ]] && { echo "     task: $st"; return; }; sleep 1; done; echo "     task timeout"; }
VMS=$(curl -sk -H "$H" "$API/cluster/resources?type=vm" | python3 -c "import json,sys;print(sorted(r[\"vmid\"] for r in json.load(sys.stdin)[\"data\"]))")
echo "visible VMs: $VMS"; [ "$VMS" = "[601, 611]" ] && { echo "PASS only c6-lab VMs visible"; pass=$((pass+1)); } || { echo "FAIL visibility"; fail=$((fail+1)); }
t 200 "read status of 611 (in pool)"                 "$API/nodes/proxmox/qemu/611/status/current"
t 403 "read status of 100 Kali (not in pool)"        "$API/nodes/proxmox/qemu/100/status/current"
t 403 "read status of 140 wazuh (not in pool)"       "$API/nodes/proxmox/qemu/140/status/current"
t 403 "snapshot 140 wazuh (not in pool)"             -X POST -d snapname=c6tokentest "$API/nodes/proxmox/qemu/140/snapshot"
t 403 "stop 100 Kali (not in pool)"                  -X POST "$API/nodes/proxmox/qemu/100/status/stop"
t 403 "change config of 611 (no VM.Config)"          -X POST -d memory=4096 "$API/nodes/proxmox/qemu/611/config"
t 403 "read storage local-lvm (no Datastore)"        "$API/nodes/proxmox/storage/local-lvm/content"
t 200 "snapshot 611 c6tokentest (disk only)"         -X POST -d snapname=c6tokentest -d "description=token scope test - delete" "$API/nodes/proxmox/qemu/611/snapshot"; waittask
t 200 "list snapshots 611"                           "$API/nodes/proxmox/qemu/611/snapshot"; grep -q c6tokentest /tmp/.c6resp && echo "     snapshot present"
t 200 "delete snapshot 611 c6tokentest"              -X DELETE "$API/nodes/proxmox/qemu/611/snapshot/c6tokentest"; waittask
PERMS=$(curl -sk -H "$H" "$API/access/permissions?path=/vms/611" | python3 -c "import json,sys;print(\",\".join(sorted(json.load(sys.stdin)[\"data\"][\"/vms/611\"])))")
echo "effective privs on /vms/611: $PERMS"
[ "$PERMS" = "VM.Audit,VM.PowerMgmt,VM.Snapshot,VM.Snapshot.Rollback" ] && { echo "PASS effective privs exactly the 4 granted"; pass=$((pass+1)); } || { echo "FAIL privs"; fail=$((fail+1)); }
rm -f /tmp/.c6resp
echo "RESULT: $pass passed, $fail failed"
