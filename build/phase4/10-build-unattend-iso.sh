#!/bin/bash
# Phase 4: render autounattend.xml and pack it with c6-firstlogon.ps1 into a small ISO for win-dc01.
# Password: read from $PW_FILE (root-only), never from argv. The rendered XML only exists in a tmpfs dir.
# The ISO holds the password (base64) - delete it once setup is done: phase4/40-cleanup-unattend.sh
set -euo pipefail
SRC=/root/c6-build/unattend/win-dc01
PW_FILE=${PW_FILE:-/root/c6-build/.secrets/win-dc01-admin-pw}
IMAGE_NAME=${IMAGE_NAME:-"Windows Server 2022 SERVERSTANDARD"}   # WIM index 2 = Standard, Desktop Experience (build 20348.587 on this ISO)
OUT=/var/lib/vz/template/iso/c6-win-dc01-unattend.iso
[ "$(stat -c %a "$PW_FILE")" = 600 ] || { echo "$PW_FILE must be mode 600"; exit 1; }
W=$(mktemp -d -p /dev/shm); trap 'rm -rf "$W"' EXIT
python3 - "$PW_FILE" "$SRC/autounattend.xml.tmpl" "$W/autounattend.xml" "$IMAGE_NAME" <<'EOF'
import base64, sys
from xml.sax.saxutils import escape
pw = open(sys.argv[1], encoding="utf-8").read().rstrip("\r\n")
assert pw, "empty password"
b64 = lambda s: base64.b64encode(s.encode("utf-16-le")).decode()  # Windows unattend "PlainText=false" encoding
t = open(sys.argv[2], encoding="utf-8").read()
t = (t.replace("@@ADMIN_PW_B64@@", b64(pw + "AdministratorPassword"))
      .replace("@@AUTOLOGON_PW_B64@@", b64(pw + "Password"))
      .replace("@@IMAGE_NAME@@", escape(sys.argv[4])))
assert "@@" not in t
open(sys.argv[3], "w", encoding="utf-8").write(t)
EOF
python3 -c 'import sys,xml.dom.minidom as m; m.parse(sys.argv[1])' "$W/autounattend.xml"
cp "$SRC/c6-firstlogon.ps1" "$W/"
genisoimage -quiet -J -r -V C6UNATTEND -o "$OUT" "$W/autounattend.xml" "$W/c6-firstlogon.ps1"
chmod 600 "$OUT"
echo "built $OUT ($(stat -c %s "$OUT") bytes), image: $IMAGE_NAME"
