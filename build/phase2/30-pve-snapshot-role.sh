#!/bin/bash
# Phase 2: least-privilege Proxmox identity for Ansible snapshot/rollback of the C6 lab pool only.
set -euo pipefail
ROLE=C6Snapshot; USER=svc-ansible@pve; PATHACL=/pool/c6-lab
PRIVS="VM.Audit,VM.Snapshot,VM.Snapshot.Rollback,VM.PowerMgmt"
if pveum role list --output-format json | grep -q "\"roleid\":\"$ROLE\""; then
  pveum role modify $ROLE --privs "$PRIVS"
else
  pveum role add $ROLE --privs "$PRIVS"
fi
pveum user list --output-format json | grep -q "\"userid\":\"$USER\"" || \
  pveum user add $USER --comment "C6 lab Ansible (ansible-ctl01) - snapshots only, API token auth, no password"
pveum acl modify $PATHACL --roles $ROLE --users $USER --propagate 1
