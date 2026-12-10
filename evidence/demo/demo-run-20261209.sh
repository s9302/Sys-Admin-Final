#!/bin/bash
# C6 demo run 2026-12-09 (DEMO-SCRIPT steps 1-7). Run as c6admin in /opt/c6.
cd /opt/c6 || exit 1
A="sudo -u svc-ansible"
say(){ echo; echo "================================================================"; echo "== $*"; echo "== $(TZ=America/Denver date '+%Y-%m-%d %H:%M:%S %Z')"; echo "================================================================"; }
cmd(){ echo "\$ $*"; "$@" </dev/null; rc=$?; echo "[rc=$rc]"; return $rc; }
ver(){ $A ssh -n 10.60.0.21 "dpkg-query -W jq libjq1 unzip; systemctl is-active smbd | sed 's/^/smbd: /'"; }

say "1. Topology and isolation"
cmd sed -n '/^## /,$p' README.md | head -0
grep -n -i -A12 "topology\|diagram" README.md | head -25
echo "(firewall suite run on proxmox4, output in evidence/demo/demo-run-20261209-fw.log)"
cmd cat evidence/inventory/exposure-nmap.txt
cmd $A /opt/c6-venv/bin/python -I scripts/test_reader_scope.py

say "2. Ranked findings: same CVE, different priority"
grep -E 'CVE-2023-36664,ghostscript,' evidence/injections/findings-ranked.csv | cut -d, -f1,3,4,8,16,17,26,27
sed -n 1,40p evidence/injections/ranked.md

say "3a. Live canary patch (jq, libjq1, unzip on lnx-app01) with its health gate"
echo "-- before:"; ver
cmd $A /opt/c6-venv/bin/python -I scripts/patch_scope.py --findings evidence/demo/findings-demo-patch.csv --hosts lnx-app01 --scope all
cmd $A ansible-playbook playbooks/patch-linux.yml -e cycle=demo -e scope=all -e patch_hosts=lnx-app01 \
   -e findings_csv=evidence/demo/findings-demo-patch.csv -e soak_minutes=1 -e evidence_dir=evidence/demo || { echo "STEP 3a FAILED - stopping"; exit 3; }
echo "-- after:"; ver

say "3b. The health gate failing on purpose (test_hook=stop_smbd)"
cmd $A ansible-playbook playbooks/patch-linux.yml -e cycle=demo2 -e scope=all -e patch_hosts=lnx-app01 \
   -e findings_csv=evidence/demo/findings-demo-patch.csv -e test_hook=stop_smbd -e soak_minutes=0 -e evidence_dir=evidence/demo2
[ $rc -ne 0 ] && echo "-> run stopped by the failed health check, as designed" || { echo "UNEXPECTED: gate did not stop the run"; exit 4; }
echo "-- state:"; ver

say "4. Rollback (package mode) to the pre-patch manifest of step 3a"
cmd $A ansible-playbook playbooks/rollback-linux.yml -e cycle=demo -e mode=package -e rollback_hosts=lnx-app01 -e evidence_dir=evidence/demo || { echo "STEP 4 FAILED"; exit 5; }
echo "-- after rollback:"; ver
ls evidence/demo/rollback-package-lnx-app01-*.json 2>/dev/null | tail -1 | xargs -r cat
sed -n '/^| /p' evidence/rollback-tests/linux.md | head -8
sed -n '/^| /p' evidence/rollback-tests/windows.md | head -8

say "5. An exception and its POA&M"
sed -n '/^# EXC-005/,$p' exceptions/EXC-005.md | head -40
grep '^| POAM-002' docs/POAM.md
cmd $A /opt/c6-venv/bin/python -I scripts/apply_exception.py --dry-run

say "6. Metrics"
ls -l evidence/metrics/
column -s, -t < evidence/metrics/metrics.csv | head -20
sed -n 1,30p evidence/sla-watch/2026-12-07.md

say "7. Before and after"
sed -n 1,30p docs/BEFORE-AFTER.md
ls -l evidence/before-after/
say "demo steps 1-7 done"
