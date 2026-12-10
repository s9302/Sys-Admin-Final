#!/bin/bash
# W9 daily SLA watch: export -> prioritize -> update_ledger -> evidence/sla-watch/YYYY-MM-DD.md, then commit.
#   scripts/sla_watch.sh [--no-commit]
# Runs from c6admin's crontab on ansible-ctl01 (06:30 America/Denver); every step runs as svc-ansible.
# Read-only on the fleet (it only reads the Wazuh indexer). Skips the ledger update while a patch/rollback/injection
# playbook is running, and never forces it: if update_ledger.py refuses (e.g. findings vanished and no --patch-run
# was given), it runs credcheck.yml (read-only) and retries with --credcheck-dir (D55); if it still refuses, the
# report is built from the current ledger and the refusal is written into the report.
set -uo pipefail
cd /opt/c6
DAY=$(date +%F)                       # local date (America/Denver)
E=evidence/sla-watch
W=$(mktemp -d /tmp/c6-sla-watch.XXXX); chmod 2775 "$W"; chgrp c6 "$W"; trap 'rm -rf "$W"' EXIT
AS="sudo -u svc-ansible"
PY="/opt/c6-venv/bin/python -I"
LOG="$E/$DAY.log"; mkdir -p "$E"; : > "$LOG"
notes=()
log() { echo "$(date -u +%FT%TZ) $*" >> "$LOG"; }

if pgrep -f 'ansible-playbook .*(patch-|rollback-|inject-|emergency-)' >/dev/null; then
  notes+=("a patch/rollback/injection playbook was running: ledger not updated, report from the current ledger")
  log "playbook running, skipping export/update"
else
  if $AS $PY scripts/export_findings.py --csv "$W/findings-raw.csv" >> "$LOG" 2>&1 || [ -s "$W/findings-raw.csv" ]; then
    if ! $AS $PY scripts/prioritize.py --findings "$W/findings-raw.csv" --out-dir "$W" >> "$LOG" 2>&1; then
      last=$(ls -d data/feeds/20* | sort | tail -1 | xargs basename)
      notes+=("feed download failed: ranked with cached feeds $last (--offline)")
      $AS $PY scripts/prioritize.py --findings "$W/findings-raw.csv" --out-dir "$W" --feeds-date "$last" --offline >> "$LOG" 2>&1
    fi
    if [ -s "$W/findings-ranked.csv" ]; then
      if out=$($AS $PY scripts/update_ledger.py --cycle "watch-$DAY" --ranked "$W/findings-ranked.csv" 2>&1); then
        log "$out"; notes+=("ledger: $(echo "$out" | tail -1 | sed 's/ -> .*//')")
        rm -f "evidence/ledger/ledger-cyclewatch-$DAY.csv"   # daily snapshots stay out of the per-cycle metrics
      else
        # D55: rows Wazuh dropped without a patch run (feed changes) need credcheck to be recorded as withdrawn.
        log "$out"; CC="$E/credcheck-$DAY"
        if $AS ansible-playbook playbooks/credcheck.yml -e evidence_dir="$CC" < /dev/null >> "$LOG" 2>&1 \
           && out=$($AS $PY scripts/update_ledger.py --cycle "watch-$DAY" --ranked "$W/findings-ranked.csv" --credcheck-dir "$CC" 2>&1); then
          log "$out"; notes+=("ledger (with credcheck $CC): $(echo "$out" | tail -1 | sed 's/ -> .*//')")
          rm -f "evidence/ledger/ledger-cyclewatch-$DAY.csv"
        else
          log "$out"; notes+=("update_ledger.py refused, ledger unchanged (also with credcheck): $(echo "$out" | tail -1)")
        fi
      fi
    else
      notes+=("prioritize produced no output: ledger not updated"); log "no ranked output"
    fi
  else
    notes+=("export from the Wazuh indexer failed: ledger not updated"); log "export failed"
  fi
fi

args=(); for n in "${notes[@]}"; do args+=(--note "$n"); done
$AS $PY scripts/sla_watch_report.py --out "$E/$DAY.md" "${args[@]}" >> "$LOG" 2>&1
tail -1 "$LOG"

[ "${1:-}" = "--no-commit" ] && exit 0
git add "$E/$DAY.md" "$E/$DAY-due.csv" "$E/$DAY.log" data/ledger.csv data/feeds 2>/dev/null
[ -d "$E/credcheck-$DAY" ] && git add "$E/credcheck-$DAY"
git diff --cached --quiet && exit 0
if scripts/secret_scan.sh >> "$LOG" 2>&1; then
  git add "$E/$DAY.log"
  git -c user.name="c6 sla-watch (automated)" -c user.email="c6admin@ansible-ctl01.c6.lab" \
      commit -q -m "SLA watch $DAY (automated, scripts/sla_watch.sh)" && echo "committed $(git rev-parse --short HEAD)"   # stdout -> cron log (the repo log is already committed)
else
  git reset -q; log "SECRET SCAN HIT: nothing committed"; exit 1
fi
