#!/bin/bash
# Phase 2: create API token svc-ansible@pve!snapshots (privilege-separated, ACL on /pool/c6-lab only).
# Prints the token JSON (incl. secret) to STDOUT ONCE - pipe it straight into ansible-vault, never to a file.
set -euo pipefail
USER=svc-ansible@pve; TOKEN=snapshots
pveum user token list $USER --output-format json | grep -q "\"tokenid\":\"$TOKEN\"" && { echo "token exists - remove it first" >&2; exit 1; }
pveum user token add $USER $TOKEN --privsep 1 --comment "ansible-ctl01 snapshot/rollback (C6 lab)" --output-format json
pveum acl modify /pool/c6-lab --roles C6Snapshot --tokens "$USER!$TOKEN" --propagate 1
