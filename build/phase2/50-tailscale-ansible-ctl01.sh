#!/bin/bash
# Run ON ansible-ctl01. Installs Tailscale from the official apt repo and joins the tailnet.
# Auth key is read from STDIN and never stored. Copy the script over first, then:
#   printf %s "$TSKEY" | ssh ansible-ctl01 'bash /tmp/50-tailscale-ansible-ctl01.sh'
set -euo pipefail
d=$(mktemp -d)
curl -fsSLo $d/tailscale.gpg  https://pkgs.tailscale.com/stable/ubuntu/noble.noarmor.gpg
curl -fsSLo $d/tailscale.list https://pkgs.tailscale.com/stable/ubuntu/noble.tailscale-keyring.list
gpg --show-keys $d/tailscale.gpg | grep -q 2596A99EAAB33821893C0A79458CA832957F5868 || { echo "unexpected Tailscale signing key"; exit 1; }
sudo install -m 644 $d/tailscale.gpg  /usr/share/keyrings/tailscale-archive-keyring.gpg
sudo install -m 644 $d/tailscale.list /etc/apt/sources.list.d/tailscale.list
sudo apt-get update -qq && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq tailscale
# --accept-dns=false: keep lab resolver 10.60.0.1 (MagicDNS would break c6.lab); no routes, no Tailscale SSH
sudo tailscale up --auth-key=file:/dev/stdin --hostname=ansible-ctl01 --accept-dns=false --accept-routes=false --ssh=false
tailscale ip -4
