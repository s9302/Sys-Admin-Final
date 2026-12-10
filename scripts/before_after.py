#!/opt/c6-venv/bin/python
"""Before/after comparison per host: Cycle 0 vs a later ledger snapshot (W10) -> docs/BEFORE-AFTER.md + charts.

    scripts/before_after.py --after evidence/ledger/ledger-cycle4.csv --after-label "Final (Cycle 4 rescan)"
    ... --before evidence/ledger/ledger-cycle0.csv   (default)   --status-note "INTERIM: ..."

Open = status open or reopened (as in metrics.py). Exceptions are shown in their own column, never as fixed.
KEV = open findings whose kev flag is true. Risk = sum of the risk scores of open findings.
"""
import argparse
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
SEV = ["Critical", "High", "Medium", "Low", "Other"]
HOSTS = ["lnx-app01", "lnx-web01", "win-dc01"]
C_BEFORE, C_AFTER, INK, SURFACE = "#9aa4b1", "#2f6db5", "#1f2937", "#ffffff"


def summarize(path):
    L = pd.read_csv(path, dtype=str, keep_default_na=False)
    L["risk_f"] = pd.to_numeric(L["risk"], errors="coerce").fillna(0.0)
    L["sev"] = L["severity"].where(L["severity"].isin(SEV[:-1]), "Other")
    live = L[L.status.isin(["open", "reopened"])]
    rows = []
    for h in HOSTS + ["All"]:
        x = live if h == "All" else live[live.host == h]
        e = L[(L.status == "exception") & ((L.host == h) | (h == "All"))]
        r = {"host": h, **{s: int((x.sev == s).sum()) for s in SEV}, "open": len(x),
             "kev": int((x.kev.str.lower() == "true").sum()), "risk": float(x.risk_f.sum()), "exceptions": len(e)}
        rows.append(r)
    return pd.DataFrame(rows).set_index("host")


def pct(b, a):
    return "n/a" if b == 0 else f"{(a - b) / b * 100:+.0f}%"


def bar_chart(b, a, col, title, path, fmt="{:,.0f}"):
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    xs = range(len(HOSTS))
    w = 0.38
    vb, va = [b.at[h, col] for h in HOSTS], [a.at[h, col] for h in HOSTS]
    ax.bar([i - w / 2 for i in xs], vb, w, color=C_BEFORE, label="Cycle 0")
    ax.bar([i + w / 2 for i in xs], va, w, color=C_AFTER, label="After")
    for i, (p, q) in enumerate(zip(vb, va)):
        ax.text(i - w / 2, p, fmt.format(p), ha="center", va="bottom", fontsize=8, color=INK)
        ax.text(i + w / 2, q, fmt.format(q), ha="center", va="bottom", fontsize=8, color=INK)
    ax.set_xticks(list(xs), HOSTS)
    ax.set_title(title, color=INK, fontsize=11, loc="left")
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(path, facecolor=SURFACE)
    plt.close(fig)


def sev_chart(b, a, path):
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.2), dpi=150, sharey=True)
    colors = ["#7f1d1d", "#c2410c", "#d97706", "#65a30d", "#9aa4b1"]
    for ax, d, t in ((axes[0], b, "Cycle 0"), (axes[1], a, "After")):
        bottom = [0] * len(HOSTS)
        for s, c in zip(SEV, colors):
            v = [d.at[h, s] for h in HOSTS]
            ax.bar(HOSTS, v, bottom=bottom, color=c, label=s)
            bottom = [x + y for x, y in zip(bottom, v)]
        ax.set_title(t, color=INK, fontsize=11, loc="left")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    axes[1].legend(frameon=False, fontsize=8)
    fig.suptitle("Open findings by severity", x=0.01, ha="left", color=INK)
    fig.tight_layout()
    fig.savefig(path, facecolor=SURFACE)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--before", type=Path, default=REPO / "evidence/ledger/ledger-cycle0.csv")
    ap.add_argument("--after", type=Path, required=True)
    ap.add_argument("--after-label", required=True)
    ap.add_argument("--status-note", default="")
    ap.add_argument("--out", type=Path, default=REPO / "docs/BEFORE-AFTER.md")
    ap.add_argument("--charts", type=Path, default=REPO / "evidence/before-after")
    a = ap.parse_args()
    a.before, a.after, a.out, a.charts = (p.resolve() for p in (a.before, a.after, a.out, a.charts))
    b, f = summarize(a.before), summarize(a.after)
    a.charts.mkdir(parents=True, exist_ok=True)
    bar_chart(b, f, "open", "Open findings per host", a.charts / "open_per_host.png")
    bar_chart(b, f, "kev", "Open KEV findings per host", a.charts / "kev_per_host.png")
    bar_chart(b, f, "risk", "Total risk of open findings per host", a.charts / "risk_per_host.png")
    sev_chart(b, f, a.charts / "open_by_severity.png")
    rel = lambda p: Path("..") / p.resolve().relative_to(REPO)  # noqa: E731
    o = ["# Before and after: Cycle 0 vs " + a.after_label, ""]
    if a.status_note:
        o += [f"> {a.status_note}", ""]
    o += [f"Generated {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC} by `scripts/before_after.py`.",
          f"Before: `{a.before.relative_to(REPO)}`. After: `{a.after.relative_to(REPO)}`.",
          "Open = status open or reopened. Exceptions are counted separately and never as fixed. "
          "Risk = sum of the risk scores of open findings (`docs/PRIORITIZATION.md`).", "",
          "## Summary per host", "",
          "| Host | Open before | Open after | Change | KEV before | KEV after | Risk before | Risk after | Change | Exceptions after |",
          "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for h in HOSTS + ["All"]:
        x, y = b.loc[h], f.loc[h]
        n = f"**{h}**" if h == "All" else h
        o.append(f"| {n} | {int(x.open):,} | {int(y.open):,} | {pct(x.open, y.open)} | {int(x.kev)} | {int(y.kev)} | {x.risk:,.0f} | "
                 f"{y.risk:,.0f} | {pct(x.risk, y.risk)} | {int(y.exceptions):,} |")
    o += ["", "## Open findings by severity", "",
          "| Host | " + " | ".join(f"{s} before | {s} after" for s in SEV) + " |",
          "|---|" + "---:|" * (2 * len(SEV))]
    for h in HOSTS + ["All"]:
        o.append(f"| {h} | " + " | ".join(f"{int(b.at[h, s]):,} | {int(f.at[h, s]):,}" for s in SEV) + " |")
    o += ["", "## Charts", ""]
    for name, t in (("open_per_host", "Open findings per host"), ("open_by_severity", "Open findings by severity"),
                    ("kev_per_host", "Open KEV findings per host"), ("risk_per_host", "Total risk per host")):
        o.append(f"![{t}]({rel(a.charts / (name + '.png'))})")
    o += ["", "Per-cycle trends (MTTR, % within SLA, overdue, risk over time) are in `evidence/metrics/` "
          "(`docs/METRICS.md`)."]
    a.out.write_text("\n".join(o) + "\n")
    print(f"{a.out}: open {b.at['All', 'open']:,} -> {f.at['All', 'open']:,}, KEV {b.at['All', 'kev']} -> "
          f"{f.at['All', 'kev']}, risk {b.at['All', 'risk']:,.0f} -> {f.at['All', 'risk']:,.0f}")


if __name__ == "__main__":
    main()
