#!/bin/bash
# Run ON ansible-ctl01 as c6admin after cloud-init: everything not done by cloud-init. Idempotent.
#   ssh ansible-ctl01 'bash -s' < 45-provision-ansible-ctl01.sh      (expects /opt/c6/build already synced)
set -euo pipefail
# shared repo dir for group c6
sudo install -d -m 2775 -o root -g c6 /opt/c6
sudo setfacl -m g:c6:rwX /opt/c6; sudo setfacl -d -m g:c6:rwX /opt/c6
sudo git config --system --get-all safe.directory | grep -qx /opt/c6 || sudo git config --system --add safe.directory /opt/c6
# vault password (outside git) - generated once; save it in the password manager
sudo install -d -m 750 -o root -g c6 /etc/c6
[ -f /etc/c6/vault-pass ] || { openssl rand -base64 32 | sudo install -m 640 -o root -g c6 /dev/stdin /etc/c6/vault-pass; }
# collections (pinned)
sudo ansible-galaxy collection install -p /usr/share/ansible/collections -r /opt/c6/requirements.yml
# venv for community.proxmox (proxmoxer >= 2.3) and scripts/prioritize.py (Phase 6: requests, pandas, pyyaml, pytest).
# Isolated (no system site-packages): Ubuntu's numexpr/bottleneck are built for NumPy 1.x and break pandas 3 / NumPy 2.
# The prioritize closure includes requests, which proxmoxer needs. Changed 2026-11-04; was --system-site-packages.
[ -x /opt/c6-venv/bin/python3 ] || sudo python3 -m venv /opt/c6-venv
sudo /opt/c6-venv/bin/pip install -q --no-deps --require-hashes -r /opt/c6/scripts/requirements-prioritize.txt
sudo /opt/c6-venv/bin/pip install -q --no-deps --require-hashes -r /opt/c6/build/phase2/requirements-venv.txt
# svc-ansible trusts lab-gw01 host key (verify fingerprint against the home-LAN side before first use!)
sudo -u svc-ansible -H bash -c 'grep -q "^10.60.0.1 " ~/.ssh/known_hosts 2>/dev/null || ssh-keyscan -t ed25519 10.60.0.1 >> ~/.ssh/known_hosts'
