#!/opt/c6-venv/bin/python
"""Daily SLA watch report from data/ledger.csv (W9).

    scripts/sla_watch_report.py --out evidence/sla-watch/2026-11-24.md [--as-of 2026-11-24T14:00:00Z] [--note TEXT]

Lists every open/reopened finding that is overdue or due within 48 hours, and flags any P1 due before the next standard
window (Saturday 19:00 America/Denver, from config/policy.yml) for an emergency window. Exceptions are listed separately.
Writes the Markdown report plus <out>-due.csv with the full row list. Exit 0 always (it is a report, not a gate).
"""
import argparse
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parent.parent
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def next_window(now, policy):
    tz = ZoneInfo(policy.get("timezone", "America/Denver"))
    w = policy["windows"]["standard"]
    day = DAYS.index(w["day"])
    h, m = (int(x) for x in w["start"].split(":"))
    loc = now.astimezone(tz)
    start = loc.replace(hour=h, minute=m, second=0, microsecond=0) + timedelta(days=(day - loc.weekday()) % 7)
    if start <= loc:
        start += timedelta(days=7)
    return start.astimezone(timezone.utc), tz


def table(df, cols):
    if df.empty:
        return "_none_\n"
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df[cols].itertuples(index=False):
        lines.append("| " + " | ".join(str(v) for v in r) + " |")
    return "\n".join(lines) + "\n"


def grouped(df, tz):
    if df.empty:
        return df
    g = (df.groupby(["host", "priority", "package"])
           .agg(findings=("cve", "size"), kev=("kev", lambda s: int((s.str.lower() == "true").sum())),
                earliest_due=("due_ts", "min"), max_risk=("risk_f", "max"))
           .reset_index().sort_values(["priority", "earliest_due", "host"]))
    g["earliest_due"] = g["earliest_due"].map(lambda t: t.astimezone(tz).strftime("%a %Y-%m-%d %H:%M %Z"))
    g["max_risk"] = g["max_risk"].map(lambda v: f"{v:.1f}")
    return g


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ledger", type=Path, default=REPO / "data/ledger.csv")
    ap.add_argument("--policy", type=Path, default=REPO / "config/policy.yml")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--as-of", default=None)
    ap.add_argument("--note", action="append", default=[], help="line added under 'Run notes' (repeatable)")
    a = ap.parse_args()

    policy = yaml.safe_load(a.policy.read_text())
    now = (datetime.fromisoformat(a.as_of.replace("Z", "+00:00")) if a.as_of else datetime.now(timezone.utc))
    win, tz = next_window(now, policy)
    L = pd.read_csv(a.ledger, dtype=str, keep_default_na=False)
    L["due_ts"] = pd.to_datetime(L["due"], utc=True, errors="coerce")
    L["risk_f"] = pd.to_numeric(L["risk"], errors="coerce").fillna(0.0)
    live = L[L.status.isin(["open", "reopened"])]
    exc = L[L.status == "exception"]
    overdue = live[live.due_ts <= now]
    soon = live[(live.due_ts > now) & (live.due_ts <= now + timedelta(hours=48))]
    p1_before_window = live[(live.priority == "P1") & (live.due_ts > now) & (live.due_ts < win)]
    exc_soon = exc[exc.due_ts <= now + timedelta(hours=48)]

    loc = now.astimezone(tz)
    out = [f"# SLA watch {loc:%Y-%m-%d}",
           "",
           f"Generated {now:%Y-%m-%dT%H:%M:%SZ} ({loc:%a %H:%M %Z}) by `scripts/sla_watch.sh` from `data/ledger.csv`.",
           f"Next standard window: **{win.astimezone(tz):%a %Y-%m-%d %H:%M %Z}**.",
           "",
           "| | Findings |",
           "|---|---:|",
           f"| Open (open + reopened) | {len(live):,} |",
           f"| **Overdue now** | **{len(overdue):,}** |",
           f"| Due within 48 h | {len(soon):,} |",
           f"| P1 due before the next window (emergency candidates) | {len(p1_before_window):,} |",
           f"| Under exception | {len(exc):,} |",
           ""]
    if len(p1_before_window):
        out += ["## EMERGENCY WINDOW NEEDED",
                "",
                f"{len(p1_before_window)} P1 finding(s) fall due before the next standard window. Policy "
                f"`windows.emergency`: \"{policy['windows']['emergency']}\". Get a go-ahead from Spencer or Ryan.",
                "",
                table(grouped(p1_before_window, tz), ["host", "package", "findings", "kev", "earliest_due", "max_risk"]),
                ""]
    out += ["## Due within 48 hours", "",
            table(grouped(soon, tz), ["host", "priority", "package", "findings", "kev", "earliest_due", "max_risk"]), "",
            "## Overdue", "",
            table(grouped(overdue, tz), ["host", "priority", "package", "findings", "kev", "earliest_due", "max_risk"]), "",
            "## Exceptions", "",
            ("Exception rows whose original due date is within 48 h or past (covered, not overdue while the exception is "
             "valid):\n\n" + table(exc_soon.groupby(["host", "exception_id", "priority"]).size().reset_index(name="findings"),
                                   ["host", "exception_id", "priority", "findings"])) if len(exc_soon) else "_none due_\n",
            ""]
    if a.note:
        out += ["## Run notes", ""] + [f"- {n}" for n in a.note] + [""]
    out += [f"Full row list: `{a.out.name.replace('.md', '-due.csv')}`."]
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text("\n".join(out) + "\n")
    rows = pd.concat([overdue.assign(watch="overdue"), soon.assign(watch="due_48h"),
                      p1_before_window.assign(watch="p1_before_window")])
    rows.drop(columns=["due_ts", "risk_f"]).to_csv(a.out.with_name(a.out.name.replace(".md", "-due.csv")), index=False)
    print(f"{a.out}: open {len(live)}, overdue {len(overdue)}, due48h {len(soon)}, p1_before_window {len(p1_before_window)}")


if __name__ == "__main__":
    main()
