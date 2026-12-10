#!/bin/bash
# Phase 1: create Proxmox pool and snippets-only storage for the C6 lab (new objects only)
set -euo pipefail
pvesh get /pools/c6-lab >/dev/null 2>&1 || pvesh create /pools --poolid c6-lab --comment "C6 Patch & Vulnerability Mgmt lab (Spencer Smith & Ryan Rushton)"
mkdir -p /var/lib/vz/c6-snippets/snippets
pvesm status --storage c6-snippets >/dev/null 2>&1 || pvesm add dir c6-snippets --path /var/lib/vz/c6-snippets --content snippets
