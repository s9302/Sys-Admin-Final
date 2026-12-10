#!/bin/bash
# Print "<ip> <ed25519 host key>" for fleet VMs, read out-of-band via the QEMU guest agent (not over the network).
# Pipe into svc-ansible's known_hosts on ansible-ctl01 instead of trusting ssh-keyscan:
#   ssh pve /root/c6-build/phase3/30-fleet-hostkeys.sh | ssh ansible-ctl01 'sudo -u svc-ansible tee -a /home/svc-ansible/.ssh/known_hosts'
set -euo pipefail
for p in "621 10.60.0.21" "622 10.60.0.22"; do
  set -- $p
  qm guest exec $1 -- cat /etc/ssh/ssh_host_ed25519_key.pub | python3 -c "import json,sys;print('$2', ' '.join(json.load(sys.stdin)['out-data'].split()[:2]))"
done
