#!/opt/c6-venv/bin/python
"""Update data/ledger.csv, the one record of every finding across cycles, from a rescan (W4).

    # seed once from Cycle 0
    scripts/update_ledger.py --seed --cycle 0 --ranked evidence/cycle0/findings-ranked.csv

    # after every rescan (prioritize.py output); --patch-run when a patch run happened since the last update
    scripts/update_ledger.py --cycle 2 --ranked evidence/cycle2/findings-ranked.csv \
        --patch-run evidence/cycle2/patch-run-<id>.json [--patch-run ...windows...] --credcheck-dir evidence/cycle2

Key (host, cve, package). Columns: see FIELDS. Rules (docs/METRICS.md):
- in the rescan, not in the ledger -> added, status open; first_detected from the rescan; sla_start/due from policy.
- in the ledger (open/reopened), missing from the rescan:
    * credcheck shows the package still installed at the version the ledger last saw -> withdrawn (the scanner stopped
      reporting it; nothing was fixed). Never counted as remediated.
    * otherwise remediated at the rescan time, but only if the rescan is newer than the end of every --patch-run given;
      if no patch run is given, or the rescan is older ("rescan stale"), the script stops and changes nothing.
- remediated/withdrawn in the ledger, present again -> reopened (sla_start = rescan time; test=true with --test).
- exception rows stay exception while present (exception_id kept); if they disappear they follow the rules above.
- open rows present again get the rescan's priority, severity, risk and kev; due = sla_start + sla_hours[priority].
Every run also writes a snapshot evidence/ledger/ledger-cycle<label>.csv, which metrics.py reads per cycle.
"""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prioritize as pr  # noqa: E402  (policy, sla_start, due_date)

REPO = Path(__file__).resolve().parent.parent
KEY = ["host", "cve", "package"]
FIELDS = KEY + ["installed_version", "severity", "cvss_score", "kev", "risk", "first_detected", "sla_start", "priority",
                "due", "status", "remediated_at", "remediated_cycle", "exception_id", "test", "first_cycle",
                "last_seen", "last_seen_cycle", "closed_reason"]
OPEN = {"open", "reopened"}


def iso(t):
    return pr._utc(t).strftime("%Y-%m-%dT%H:%M:%SZ")


def rescan_time(ranked_path, df):
    if "export_time" in df.columns and (df["export_time"] != "").any():
        return iso(df.loc[df["export_time"] != "", "export_time"].max())
    summary = Path(ranked_path).parent / "summary.md"
    m = re.search(r"Generated (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) UTC", summary.read_text()) if summary.exists() else None
    if not m:
        sys.exit(f"no export_time column in {ranked_path} and no 'Generated' line in {summary}: pass --rescan-time")
    return iso(m.group(1).replace(" ", "T") + ":00Z")


def credcheck_versions(d):
    out = {}
    for p in sorted(Path(d).glob("credcheck-*.json")):
        c = json.loads(p.read_text())
        if c["platform"] == "linux":
            out[c["host"]] = {x["name"]: x["version"].split(":", 1)[-1] for x in c["packages"]}
        else:
            v = {x["name"]: x["version"] for x in c["programs"]}
            v[f"{c['product_name']} 10.0.{c['build']}"] = f"10.0.{c['build']}"
            out[c["host"]] = v
    return out


def row_from_rescan(r, cycle, when, status="open", test=False, start=None):
    start = start or pr.sla_start(r["first_detected"])
    return {**{k: r[k] for k in KEY}, "installed_version": r.get("installed_version", ""),
            "severity": r.get("severity", ""), "cvss_score": r.get("cvss_score", ""), "kev": r.get("kev", ""),
            "risk": r.get("risk", ""), "first_detected": iso(r["first_detected"]), "sla_start": start,
            "priority": r["priority"], "due": pr.due_date(start, r["priority"]), "status": status,
            "remediated_at": "", "remediated_cycle": "", "exception_id": "", "test": "true" if test else "",
            "first_cycle": cycle, "last_seen": when, "last_seen_cycle": cycle, "closed_reason": ""}


def update(ledger, ranked, cycle, when, patch_ends, cc, test=False):
    """Return (new ledger DataFrame, counts). Pure apart from sys.exit on a stale rescan."""
    led = {tuple(r[k] for k in KEY): r for r in ledger.to_dict("records")}
    seen = set()
    counts = {"new": 0, "still_open": 0, "remediated": 0, "withdrawn": 0, "reopened": 0, "exception_open": 0}
    for r in ranked.to_dict("records"):
        k = tuple(r[c] for c in KEY)
        seen.add(k)
        old = led.get(k)
        if old is None:
            led[k] = row_from_rescan(r, cycle, when, test=test)
            counts["new"] += 1
            continue
        if old["status"] in ("remediated", "withdrawn"):
            nr = row_from_rescan(r, cycle, when, status="reopened", test=test, start=when)
            nr.update(first_detected=old["first_detected"], first_cycle=old["first_cycle"],
                      closed_reason=f"reopened after {old['status']} {old['remediated_at'] or ''}".strip())
            led[k] = nr
            counts["reopened"] += 1
            continue
        old.update(installed_version=r.get("installed_version", old["installed_version"]),
                   severity=r.get("severity", ""), cvss_score=r.get("cvss_score", ""), kev=r.get("kev", ""),
                   risk=r.get("risk", ""), priority=r["priority"], due=pr.due_date(old["sla_start"], r["priority"]),
                   last_seen=when, last_seen_cycle=cycle)
        counts["exception_open" if old["status"] == "exception" else "still_open"] += 1

    missing = [k for k, r in led.items() if k not in seen and r["status"] in OPEN | {"exception"}]
    need_patch = []
    for k in missing:
        r = led[k]
        host_cc = cc.get(r["host"])
        if host_cc is not None and host_cc.get(r["package"]) not in (None, "") and \
                str(host_cc.get(r["package"])) == str(r["installed_version"]).split(":", 1)[-1]:
            r.update(status="withdrawn", closed_reason="scanner stopped reporting; package unchanged (credcheck)",
                     remediated_at="", remediated_cycle="")
            counts["withdrawn"] += 1
        else:
            need_patch.append(k)
    if need_patch:
        if not patch_ends:
            sys.exit(f"{len(need_patch)} findings disappeared and their package changed, but no --patch-run was given "
                     f"(e.g. {need_patch[0]}). Nothing written.")
        last_end = max(patch_ends)
        if pr._utc(when) <= pr._utc(last_end):
            sys.exit(f"rescan stale: rescan {when} is not newer than the patch run end {last_end}. Nothing written.")
        for k in need_patch:
            led[k].update(status="remediated", remediated_at=when, remediated_cycle=cycle,
                          closed_reason="absent from rescan after patch run")
            counts["remediated"] += 1
    out = pd.DataFrame(list(led.values()), columns=FIELDS).fillna("")
    return out.sort_values(KEY, kind="stable").reset_index(drop=True), counts


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ledger", type=Path, default=REPO / "data/ledger.csv")
    ap.add_argument("--ranked", type=Path, required=True, help="findings-ranked.csv of the rescan")
    ap.add_argument("--cycle", required=True, help="cycle label, e.g. 0, 1, 2-pre, 2")
    ap.add_argument("--rescan-time", help="override the rescan time (default: export_time, else summary.md)")
    ap.add_argument("--patch-run", type=Path, action="append", default=[], help="patch-run JSON(s) since the last update")
    ap.add_argument("--credcheck-dir", type=Path, help="credcheck-*.json taken after the rescan (classifies withdrawn)")
    ap.add_argument("--seed", action="store_true", help="create the ledger (refuses if it exists)")
    ap.add_argument("--test", action="store_true", help="rollback test: tag new/reopened rows test=true")
    ap.add_argument("--policy", type=Path, default=pr.POLICY_PATH)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    pr.load_policy(args.policy)
    if pr.PROGRAM_START is None:
        sys.exit("policy.yml: program_start is not set")
    ranked = pd.read_csv(args.ranked, dtype=str, keep_default_na=False)
    when = iso(args.rescan_time) if args.rescan_time else rescan_time(args.ranked, ranked)
    if args.seed:
        if args.ledger.exists():
            sys.exit(f"--seed: {args.ledger} exists already")
        ledger = pd.DataFrame(columns=FIELDS)
    else:
        if not args.ledger.exists():
            sys.exit(f"{args.ledger} missing: seed it with --seed from Cycle 0")
        ledger = pd.read_csv(args.ledger, dtype=str, keep_default_na=False)
        if (ledger["last_seen"] != "").any() and pr._utc(when) < pr._utc(ledger["last_seen"].max()):
            sys.exit(f"rescan {when} is older than the ledger's last update {ledger['last_seen'].max()}. Nothing written.")
    ends = [json.loads(p.read_text())["finished"] for p in args.patch_run]
    cc = credcheck_versions(args.credcheck_dir) if args.credcheck_dir else {}
    out, counts = update(ledger, ranked, args.cycle, when, ends, cc, args.test)
    summary = (f"cycle {args.cycle} rescan {when}: " + " ".join(f"{k}={v}" for k, v in counts.items())
               + f"; ledger rows {len(out)}, open {int(out['status'].isin(OPEN).sum())}")
    if args.dry_run:
        print("DRY RUN " + summary)
        return
    args.ledger.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(args.ledger, index=False)
    snap = REPO / "evidence/ledger" / f"ledger-cycle{args.cycle}.csv"
    snap.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(snap, index=False)
    print(summary + f" -> {args.ledger}, snapshot {snap.relative_to(REPO)}")


if __name__ == "__main__":
    main()
