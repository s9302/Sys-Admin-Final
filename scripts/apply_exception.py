#!/opt/c6-venv/bin/python
"""Apply the exceptions in exceptions/EXC-*.md to data/ledger.csv (W7).

    cd /opt/c6 && sudo -u svc-ansible scripts/apply_exception.py [--as-of 2026-11-25T00:00:00Z] [--dry-run]

For each exception file (YAML front matter, see exceptions/EXC-TEMPLATE.md):
- status approved, approved_on set, approver != requester, expires <= approved_on + max_days_lab, not yet expired:
  the listed ledger rows that are open/reopened become status `exception` with exception_id = the file's id.
- status approved but expired (as of --as-of, default now), or status expired/rejected/closed: rows still marked
  with this exception go back to `open`, keeping their original due date (so they count as overdue again).
- status proposed: nothing changes.
Rows already remediated or withdrawn are never touched. The script refuses an approval that breaks a rule.
"""
import argparse
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parent.parent


def utc(v):
    if isinstance(v, datetime):
        return v.astimezone(timezone.utc)
    s = str(v)
    if len(s) == 10:                                     # a date: the whole day counts, until 23:59:59Z
        return datetime.fromisoformat(s).replace(tzinfo=timezone.utc) + timedelta(days=1) - timedelta(seconds=1)
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)


def front_matter(path):
    text = Path(path).read_text()
    if not text.startswith("---"):
        sys.exit(f"{path}: no YAML front matter")
    return yaml.safe_load(text.split("---", 2)[1])


def validate(exc, max_days, path):
    """Return None if the approval is valid, else the reason it is not."""
    if exc.get("approver") in (None, "", exc.get("requester")):
        return "approver must be set and differ from the requester"
    if not exc.get("approved_on") or not exc.get("expires"):
        return "approved_on and expires must be set"
    a, e = utc(str(exc["approved_on"])[:10] + "T00:00:00Z"), utc(str(exc["expires"]))
    if e - a > timedelta(days=max_days, hours=23, minutes=59, seconds=59):
        return f"expires {exc['expires']} is more than {max_days} days after approved_on {exc['approved_on']}"
    if not exc.get("poam"):
        return "poam must be set"
    return None


def apply(ledger, excs, as_of, max_days):
    led = ledger.copy()
    log = []
    for path, exc in excs:
        eid, st = exc["id"], exc.get("status")
        keys = {(f["host"], f["cve"], f["package"]) for f in exc.get("findings", [])}
        rowkey = list(zip(led["host"], led["cve"], led["package"]))
        mine = [k in keys for k in rowkey]
        missing = keys - set(rowkey)
        if missing:
            log.append(f"{eid}: {len(missing)} finding(s) not in the ledger, e.g. {sorted(missing)[0]}")
        active = st == "approved" and as_of <= utc(str(exc.get("expires") or "1970-01-01"))
        if st == "approved":
            why = validate(exc, max_days, path)
            if why:
                sys.exit(f"{path}: refusing approval: {why}")
        if active:
            sel = [m and s in ("open", "reopened", "exception") for m, s in zip(mine, led["status"])]
            n = sum(1 for m, s in zip(sel, led["status"]) if m and s != "exception")
            led.loc[sel, "status"] = "exception"
            led.loc[sel, "exception_id"] = eid
            log.append(f"{eid}: approved until {exc['expires']}: {n} row(s) set to exception, {sum(sel)} covered")
        elif st in ("approved", "expired", "rejected", "closed"):
            sel = [(led.at[i, "exception_id"] == eid and led.at[i, "status"] == "exception") for i in led.index]
            led.loc[sel, "status"] = "open"
            led.loc[sel, "exception_id"] = ""
            log.append(f"{eid}: {st if st != 'approved' else 'expired'}: {sum(sel)} row(s) back to open")
        else:
            log.append(f"{eid}: {st}: no change")
    return led, log


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ledger", type=Path, default=REPO / "data/ledger.csv")
    ap.add_argument("--exceptions-dir", type=Path, default=REPO / "exceptions")
    ap.add_argument("--policy", type=Path, default=REPO / "config/policy.yml")
    ap.add_argument("--as-of", default=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    max_days = int(yaml.safe_load(args.policy.read_text())["exceptions"]["max_days_lab"])
    excs = [(p, front_matter(p)) for p in sorted(args.exceptions_dir.glob("EXC-[0-9]*.md"))]
    ledger = pd.read_csv(args.ledger, dtype=str, keep_default_na=False)
    led, log = apply(ledger, excs, utc(args.as_of), max_days)
    for line in log:
        print(line)
    changed = int(((led["status"] != ledger["status"]) | (led["exception_id"] != ledger["exception_id"])).sum())  # D57: a renewal only changes exception_id
    if args.dry_run:
        print(f"DRY RUN: {changed} ledger row(s) would change")
        return
    if not changed:
        print("no ledger change")
        return
    led.to_csv(args.ledger, index=False)
    print(f"{changed} ledger row(s) changed -> {args.ledger}")


if __name__ == "__main__":
    main()
