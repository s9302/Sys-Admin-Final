#!/bin/bash
# Pre-commit secret scan (Phase 4 method): every value in the Ansible vault, plus the UTF-16LE base64 forms Windows
# unattend files use, is grepped for in the STAGED files. Patterns live only in /dev/shm and are deleted on exit.
#   cd /opt/c6 && git add ... && scripts/secret_scan.sh && git commit ...
set -euo pipefail
cd "$(dirname "$0")/.."
T=$(mktemp -p /dev/shm); trap 'rm -f "$T"' EXIT
sudo -u svc-ansible ansible-vault view inventory/group_vars/all/vault.yml | python3 -I -c '
import sys, yaml, base64
def walk(v):
    if isinstance(v, dict):
        for x in v.values(): yield from walk(x)
    elif isinstance(v, list):
        for x in v: yield from walk(x)
    elif v is not None and len(str(v)) >= 6: yield str(v)
for v in walk(yaml.safe_load(sys.stdin)):
    print(v)
    for s in ("AdministratorPassword", "Password"):
        print(base64.b64encode((v + s).encode("utf-16-le")).decode())
' > "$T"
n=$(wc -l < "$T"); [ "$n" -gt 0 ] || { echo "secret scan: no patterns loaded" >&2; exit 2; }
hits=$(git diff --cached --name-only -z --diff-filter=ACMR | xargs -0 -r grep -lF -f "$T" 2>/dev/null || true)
if [ -n "$hits" ]; then echo "SECRET SCAN HIT in: $hits" >&2; exit 1; fi
echo "secret scan: clean ($n patterns, $(git diff --cached --name-only | wc -l) staged files)"
