#!/opt/c6-venv/bin/python
"""C6 program metrics per cycle, from the ledger snapshots evidence/ledger/ledger-cycle<label>.csv (W4).

    cd /opt/c6 && sudo -u svc-ansible scripts/metrics.py            # every snapshot, in cycle order
    ... --cycle 0=evidence/ledger/ledger-cycle0.csv --cycle 1=...   # or explicit, in order

Per cycle, overall and per host (formulas in docs/METRICS.md):
- open_by_severity / open_by_priority / open_total: status open or reopened (exceptions are counted separately)
- exceptions_open: status exception
- closed_this_cycle: remediated in this snapshot, not in the previous one; withdrawn_this_cycle likewise for withdrawn
- mttr_hours / mttr_days: mean(remediated_at - sla_start) over findings closed this cycle;
  mttr_hours_cumulative over every remediated finding so far
- within_sla_pct: closed this cycle with remediated_at <= due, as % of closed this cycle; within_sla_pct_cumulative
- open_overdue: open with due < the snapshot time (its newest last_seen)
- total_risk: sum of risk over open findings (unscored findings add 0)
Rows tagged test=true (rollback tests) are left out of every metric.
Outputs evidence/metrics/metrics.csv (long format), metrics.xlsx (a sheet per metric + the latest ledger) and a PNG
per metric.
"""
import argparse
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
KEY = ["host", "cve", "package"]
SEVERITIES = ["Critical", "High", "Medium", "Low", "Unscored"]
PRIORITIES = ["P1", "P2", "P3", "P4"]

# Chart styling: one hue (blue) stepped light -> dark for ordered categories; neutral gray for "Unscored".
# Text in ink tokens, recessive grid. Steps from the dataviz reference palette (ordinal: lightest >= step 250).
INK, INK_2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE = {250: "#86b6ef", 350: "#5598e7", 450: "#2a78d6", 550: "#1c5cab", 650: "#104281"}
SEVERITY_COLORS = {"Critical": BLUE[650], "High": BLUE[550], "Medium": BLUE[450], "Low": BLUE[250],
                   "Unscored": "#a3a29c"}
PRIORITY_COLORS = {"P1": BLUE[650], "P2": BLUE[550], "P3": BLUE[350], "P4": BLUE[250]}
SINGLE = BLUE[450]


OPEN = {"open", "reopened"}


def cycle_sort_key(label):
    """'0' < '1' < '2-pre' < '2' < '10'."""
    m = re.match(r"^(\d+)(.*)$", label)
    return (int(m.group(1)), 0 if m.group(2) else 1, m.group(2)) if m else (10 ** 6, 0, label)


def discover(ledger_dir):
    snaps = {p.stem.removeprefix("ledger-cycle"): p for p in Path(ledger_dir).glob("ledger-cycle*.csv")}
    return [(k, snaps[k]) for k in sorted(snaps, key=cycle_sort_key)]


def load(path):
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    df = df[df["test"] != "true"].copy()
    df["severity"] = df["severity"].where(df["severity"].isin(SEVERITIES[:-1]), "Unscored")
    for c in ("sla_start", "due", "remediated_at", "last_seen"):
        df[c] = pd.to_datetime(df[c].replace("", None), utc=True)
    df["risk_f"] = pd.to_numeric(df["risk"], errors="coerce").fillna(0.0)
    return df


def compute(cycles):
    """cycles: list of (label, ledger snapshot DataFrame) in order. Returns the long-format metrics DataFrame."""
    rows = []

    def add(cycle, observed, host, metric, category, value):
        rows.append({"cycle": cycle, "observed_at": observed.strftime("%Y-%m-%dT%H:%MZ"), "host": host,
                     "metric": metric, "category": category, "value": value})

    prev_closed = {"remediated": set(), "withdrawn": set()}
    for label, df in cycles:
        observed = df["last_seen"].max()
        keys = list(map(tuple, df[KEY].values))
        df = df.assign(_key=keys)
        newly = {st: set(df.loc[df["status"] == st, "_key"]) - prev_closed[st] for st in prev_closed}
        for host in sorted(df["host"].unique()) + ["All"]:
            cur = df if host == "All" else df[df["host"] == host]
            op = cur[cur["status"].isin(OPEN)]
            for sev in SEVERITIES:
                add(label, observed, host, "open_by_severity", sev, int((op["severity"] == sev).sum()))
            for p in PRIORITIES:
                add(label, observed, host, "open_by_priority", p, int((op["priority"] == p).sum()))
            add(label, observed, host, "open_total", "", len(op))
            add(label, observed, host, "exceptions_open", "", int((cur["status"] == "exception").sum()))
            add(label, observed, host, "open_overdue", "", int((op["due"] < observed).sum()))
            add(label, observed, host, "total_risk", "", round(float(op["risk_f"].sum()), 1))
            closed = cur[cur["_key"].isin(newly["remediated"])]
            add(label, observed, host, "closed_this_cycle", "", len(closed))
            add(label, observed, host, "withdrawn_this_cycle", "", int(cur["_key"].isin(newly["withdrawn"]).sum()))
            for p in PRIORITIES:
                add(label, observed, host, "closed_by_priority", p, int((closed["priority"] == p).sum()))
            allrem = cur[cur["status"] == "remediated"]
            for suffix, sub in (("", closed), ("_cumulative", allrem)):
                if len(sub):
                    ttr = (sub["remediated_at"] - sub["sla_start"]).dt.total_seconds() / 3600
                    add(label, observed, host, "mttr_hours" + suffix, "", round(float(ttr.mean()), 1))
                    if not suffix:
                        add(label, observed, host, "mttr_days", "", round(float(ttr.mean()) / 24, 2))
                    add(label, observed, host, "within_sla_pct" + suffix, "",
                        round(100 * float((sub["remediated_at"] <= sub["due"]).mean()), 1))
        prev_closed = {st: set(df.loc[df["status"] == st, "_key"]) for st in prev_closed}
    return pd.DataFrame(rows)


# ---------- charts ----------

def _style(ax, title, ylabel):
    ax.set_title(title, loc="left", fontsize=12, color=INK, pad=12)
    ax.set_ylabel(ylabel, color=INK_2, fontsize=9)
    ax.set_facecolor(SURFACE)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(INK_2)
    ax.tick_params(colors=INK_2, labelsize=9, length=0)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _fig():
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    fig.patch.set_facecolor(SURFACE)
    return fig, ax


def stacked(m, metric, cats, colors, title, path):
    d = m[(m.metric == metric) & (m.host == "All")].pivot(index="cycle", columns="category", values="value")
    d = d.reindex(index=sorted(d.index, key=cycle_sort_key), columns=cats).fillna(0)
    fig, ax = _fig()
    x = [f"Cycle {c}" for c in d.index]
    bottom = [0] * len(d)
    for cat in cats:
        vals = list(d[cat])
        ax.bar(x, vals, bottom=bottom, width=0.5, color=colors[cat], label=cat, edgecolor=SURFACE, linewidth=1.5)
        for i, v in enumerate(vals):                       # label segments big enough to hold a number
            if v and v / max(d.sum(axis=1).max(), 1) > 0.06:
                ax.text(i, bottom[i] + v / 2, f"{int(v):,}", ha="center", va="center", fontsize=8,
                        color="white" if cat in cats[:2] else INK)
        bottom = [b + v for b, v in zip(bottom, vals)]
    for i, total in enumerate(bottom):
        ax.text(i, total, f"{int(total):,}", ha="center", va="bottom", fontsize=9, color=INK)
    ax.set_xlim(-0.8, max(len(d), 2) - 0.2)
    _style(ax, title, "open findings")
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.legend(frameon=False, fontsize=8, labelcolor=INK_2, loc="upper left", bbox_to_anchor=(1.0, 1.0),
              reverse=True)
    fig.tight_layout()
    fig.savefig(path, facecolor=SURFACE)
    plt.close(fig)


def single(m, metric, title, ylabel, path, fmt, ylim=None):
    d = m[(m.metric == metric) & (m.host == "All")].set_index("cycle")["value"]
    d = d.reindex(sorted(d.index, key=cycle_sort_key))
    fig, ax = _fig()
    if d.empty:
        ax.text(0.5, 0.5, "Needs at least two cycles", ha="center", va="center", color=INK_2, transform=ax.transAxes)
        _style(ax, title, "")
        ax.set_xticks([]); ax.set_yticks([]); ax.spines["bottom"].set_visible(False)
        fig.tight_layout(); fig.savefig(path, facecolor=SURFACE); plt.close(fig)
        return
    else:
        x = [f"Cycle {c}" for c in d.index]
        ax.bar(x, list(d), width=0.4, color=SINGLE)
        ax.set_xlim(-0.8, max(len(d), 2) - 0.2)            # keep bars narrow with one or two cycles
        for i, v in enumerate(d):
            ax.text(i, v, fmt(v), ha="center", va="bottom", fontsize=9, color=INK)
    _style(ax, title, ylabel)
    if ylim:
        ax.set_ylim(*ylim)
    fig.tight_layout()
    fig.savefig(path, facecolor=SURFACE)
    plt.close(fig)


def by_host(m, metric, title, ylabel, path):
    d = m[(m.metric == metric) & (m.host != "All")].pivot(index="cycle", columns="host", values="value")
    d = d.reindex(sorted(d.index, key=cycle_sort_key)).fillna(0)
    hosts = list(d.columns)
    shades = [BLUE[650], BLUE[450], BLUE[250], BLUE[550], BLUE[350]]
    fig, ax = _fig()
    w = 0.8 / max(len(hosts), 1)
    for j, h in enumerate(hosts):
        xs = [i - 0.4 + w * (j + 0.5) for i in range(len(d))]
        ax.bar(xs, list(d[h]), width=w * 0.9, color=shades[j % len(shades)], label=h)
    ax.set_xticks(range(len(d)), [f"Cycle {c}" for c in d.index])
    _style(ax, title, ylabel)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.legend(frameon=False, fontsize=8, labelcolor=INK_2, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout()
    fig.savefig(path, facecolor=SURFACE)
    plt.close(fig)


CHARTS = ["open_by_severity", "open_by_priority", "closed_this_cycle", "mttr_hours", "within_sla_pct", "open_overdue",
          "total_risk"]


def charts(m, out):
    for old in ("closed_since_previous.png", "closed_within_sla_pct.png"):    # pre-ledger chart names
        (out / old).unlink(missing_ok=True)
    stacked(m, "open_by_severity", SEVERITIES, SEVERITY_COLORS, "Open findings by severity", out / "open_by_severity.png")
    stacked(m, "open_by_priority", PRIORITIES, PRIORITY_COLORS, "Open findings by priority", out / "open_by_priority.png")
    single(m, "closed_this_cycle", "Findings remediated per cycle", "findings remediated",
           out / "closed_this_cycle.png", lambda v: f"{int(v):,}")
    single(m, "mttr_hours", "Mean time to remediate (findings closed that cycle)", "hours (SLA start -> rescan)",
           out / "mttr_hours.png", lambda v: f"{v:,.1f} h")
    single(m, "within_sla_pct", "Remediated within SLA (findings closed that cycle)", "% of remediated findings",
           out / "within_sla_pct.png", lambda v: f"{v:.1f}%", ylim=(0, 105))
    single(m, "open_overdue", "Open findings past their due date", "open findings", out / "open_overdue.png",
           lambda v: f"{int(v):,}")
    by_host(m, "total_risk", "Total risk of open findings, by host", "sum of risk scores", out / "total_risk.png")


def write_xlsx(m, ledger, path):
    with pd.ExcelWriter(path, engine="openpyxl") as xw:
        pd.DataFrame({"metric": sorted(m.metric.unique())}).to_excel(xw, sheet_name="index", index=False)
        for metric in sorted(m.metric.unique()):
            d = m[m.metric == metric]
            cols = ["host", "category"] if (d["category"] != "").any() else ["host"]
            t = d.pivot_table(index=cols, columns="cycle", values="value", aggfunc="first")
            t = t.reindex(columns=sorted(t.columns, key=cycle_sort_key))
            t.to_excel(xw, sheet_name=metric[:31])
        ledger.to_excel(xw, sheet_name="ledger", index=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cycle", action="append", metavar="LABEL=PATH",
                    help="a ledger snapshot, in cycle order (repeat); default: every evidence/ledger/ledger-cycle*.csv")
    ap.add_argument("--ledger", type=Path, default=REPO / "data/ledger.csv", help="ledger for the xlsx 'ledger' sheet")
    ap.add_argument("--out-dir", type=Path, default=REPO / "evidence/metrics")
    args = ap.parse_args()
    if args.cycle:
        specs = [(c.split("=", 1)[0], Path(c.split("=", 1)[1])) for c in args.cycle]
    else:
        specs = discover(REPO / "evidence/ledger")
    if not specs:
        sys.exit("no ledger snapshots: run scripts/update_ledger.py first")
    cycles = [(label, load(path)) for label, path in specs]
    m = compute(cycles)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    m.to_csv(args.out_dir / "metrics.csv", index=False)
    charts(m, args.out_dir)
    write_xlsx(m, pd.read_csv(args.ledger, dtype=str, keep_default_na=False), args.out_dir / "metrics.xlsx")
    allm = m[m.host == "All"]
    for label, _ in cycles:
        g = allm[allm.cycle == label].set_index(["metric", "category"])["value"]
        line = f"cycle {label}: open {g.get(('open_total', ''), 0):,}"
        for k, lab in [("closed_this_cycle", "remediated"), ("withdrawn_this_cycle", "withdrawn"),
                       ("mttr_hours", "MTTR h"), ("within_sla_pct", "within SLA %"), ("open_overdue", "overdue"),
                       ("exceptions_open", "exceptions"), ("total_risk", "risk")]:
            if (k, "") in g:
                line += f", {lab} {g[(k, '')]:,}"
        print(line)
    print(f"-> {args.out_dir}/metrics.csv, metrics.xlsx + {len(CHARTS)} charts")


if __name__ == "__main__":
    main()
