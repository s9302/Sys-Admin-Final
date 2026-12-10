#!/opt/c6-venv/bin/python
"""Reconcile Wazuh findings with the authenticated credcheck (W2): stale data, false positives, coverage gaps, scan age.

    cd /opt/c6 && sudo -u svc-ansible scripts/reconcile.py \
        --findings evidence/cycle2/pre/findings-raw.csv --credcheck-dir evidence/cycle2/pre \
        --out evidence/cycle2/pre/reconcile.md [--after 2026-11-21T22:00:00Z]

Checks, per finding (host, CVE, package):
  (a) stale / false positive: the package Wazuh names is not installed any more, or credcheck shows another version
      (stale data), or the installed version is already at or above Wazuh's fixed_version (false positive).
      Linux deb versions are compared with `dpkg --compare-versions`; Windows versions numerically, dot by dot.
      Snaps are not in the dpkg credcheck and are reported as "not checked".
  (b) coverage gap: an app credcheck finds on a host that has no Wazuh finding at all. The apps installed outdated on
      purpose (WATCHED) are checked explicitly; a watched app with 0 findings is a gap and needs rows in
      data/findings-supplemental.csv (source=credcheck, CVE/CVSS from NVD, reference URL), added by hand.
  (c) scan age: each agent's last finished syscollector scan (from credcheck) against the export time and, with
      --after (e.g. the end of a patch run), whether the scan is newer than that.
Exit 0 always unless inputs are unreadable; the report is for a human to review.
"""
import argparse
import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

WATCHED = {"win-dc01": [("7-Zip", r"^7-Zip "), ("PuTTY", r"^PuTTY "), ("Firefox ESR", r"^Mozilla Firefox ESR")]}
SUPPLEMENTAL_FIELDS = ["host", "agent_id", "cve", "package", "package_type", "installed_version", "fixed_version",
                       "cvss_score", "cvss_version", "severity", "first_detected", "status", "source", "export_time",
                       "reference"]


@lru_cache(maxsize=None)
def deb_ge(a, b):
    """True if Debian version a >= b."""
    return subprocess.run(["dpkg", "--compare-versions", a, "ge", b]).returncode == 0


def num_tuple(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


def win_ge(a, b):
    ta, tb = num_tuple(a), num_tuple(b)
    n = max(len(ta), len(tb))
    return ta + (0,) * (n - len(ta)) >= tb + (0,) * (n - len(tb))


def strip_epoch(v):
    return v.split(":", 1)[1] if re.match(r"^\d+:", v) else v


def load_credcheck(d):
    out = {}
    for p in sorted(Path(d).glob("credcheck-*.json")):
        c = json.loads(p.read_text())
        out[c["host"]] = c
    if not out:
        sys.exit(f"no credcheck-*.json in {d}")
    return out


def installed_index(cc):
    """{package name: [versions]} as credcheck saw it."""
    idx = defaultdict(list)
    if cc["platform"] == "linux":
        for p in cc["packages"]:
            idx[p["name"]].append(p["version"])
    else:
        idx[f"{cc['product_name']} 10.0.{cc['build']}"].append(f"10.0.{cc['build']}")
        for p in cc["programs"]:
            idx[p["name"]].append(p["version"])
    return idx


def check_row(r, cc, idx):
    """Return (verdict, detail). verdict: ok | stale_removed | stale_version | false_positive | not_checked."""
    pkg, wver, fixed = r["package"], r["installed_version"], r.get("fixed_version", "")
    if cc["platform"] == "linux" and r.get("package_type") == "snap":
        return "not_checked", "snap (not in dpkg credcheck)"
    if cc["platform"] == "windows" and pkg.startswith("Microsoft Windows Server"):
        versions = [f"10.0.{cc['build']}"]
        if not pkg.endswith(versions[0]):
            return "stale_version", f"OS now {versions[0]}"
    else:
        versions = idx.get(pkg, [])
    if not versions:
        return "stale_removed", "not installed now"
    if cc["platform"] == "linux":
        same = any(strip_epoch(v) == strip_epoch(wver) for v in versions)
        ge = (lambda v: deb_ge(v, fixed))
    else:
        same = any(num_tuple(v) == num_tuple(wver) or v == wver for v in versions)
        ge = (lambda v: win_ge(v, fixed))
    if not same:
        return "stale_version", f"installed {', '.join(versions)}"
    if fixed and all(ge(v) for v in versions):
        return "false_positive", f"installed {', '.join(versions)} >= fixed {fixed}"
    return "ok", ""


def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--findings", type=Path, required=True)
    ap.add_argument("--credcheck-dir", type=Path, required=True)
    ap.add_argument("--supplemental", type=Path, default=Path(__file__).resolve().parent.parent / "data/findings-supplemental.csv")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--after", help="ISO time (e.g. end of a patch run) every agent scan must be newer than")
    args = ap.parse_args()

    rows = list(csv.DictReader(open(args.findings)))
    ccs = load_credcheck(args.credcheck_dir)
    idx = {h: installed_index(c) for h, c in ccs.items()}
    export_time = max((r.get("export_time", "") for r in rows), default="")

    verdicts = defaultdict(Counter)
    examples = defaultdict(list)
    for r in rows:
        h = r["host"]
        if h not in ccs:
            verdicts[h]["no_credcheck"] += 1
            continue
        v, detail = check_row(r, ccs[h], idx[h])
        verdicts[h][v] += 1
        if v not in ("ok", "not_checked") and len(examples[(h, v)]) < 10:
            examples[(h, v)].append((r["cve"], r["package"], r["installed_version"], r.get("fixed_version", ""), detail))

    # (b) coverage
    with_findings = defaultdict(set)
    for r in rows:
        with_findings[r["host"]].add(r["package"])
    supp = list(csv.DictReader(open(args.supplemental))) if args.supplemental.exists() else []
    supp_pkgs = {(s["host"], s["package"]) for s in supp}
    coverage, gaps = [], []
    for h, cc in ccs.items():
        if cc["platform"] != "windows":
            continue
        for p in cc["programs"]:
            n = sum(1 for r in rows if r["host"] == h and r["package"] == p["name"])
            watched = next((label for label, rx in WATCHED.get(h, []) if re.search(rx, p["name"])), "")
            coverage.append((h, p["name"], p["version"], n, watched))
            if watched and n == 0:
                gaps.append((h, p["name"], p["version"], (h, p["name"]) in supp_pkgs))
        for label, rx in WATCHED.get(h, []):
            if not any(re.search(rx, p["name"]) for p in cc["programs"]):
                coverage.append((h, f"({label} not installed)", "", 0, label))

    # (c) scan age
    after = parse_ts(args.after) if args.after else None
    scans = []
    for h, cc in sorted(ccs.items()):
        last = parse_ts(cc.get("wazuh_syscollector_last_scan", ""))
        exp = parse_ts(export_time)
        scans.append((h, cc.get("wazuh_syscollector_last_scan", "") or "(none in log)",
                      f"{(exp - last).total_seconds() / 3600:.1f}" if last and exp else "",
                      ("yes" if last and last > after else "**NO - rescan stale**") if after else "-"))

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    kinds = ["ok", "stale_removed", "stale_version", "false_positive", "not_checked", "no_credcheck"]
    L = [f"# Reconcile: Wazuh findings vs credcheck", "",
         f"Generated {now} by `scripts/reconcile.py` from `{args.findings}` (export {export_time or '?'}) and "
         f"`{args.credcheck_dir}/credcheck-*.json` (collected {', '.join(sorted({c['collected_at'] for c in ccs.values()}))}).", "",
         "## (a) Stale data and false positives", "",
         "| Host | " + " | ".join(kinds) + " |", "|---|" + "---:|" * len(kinds)]
    for h in sorted(verdicts):
        L.append(f"| {h} | " + " | ".join(str(verdicts[h][k]) for k in kinds) + " |")
    L += ["", "ok = Wazuh's package and version match what is installed and the installed version is below the fixed "
          "version (or no fix is known). stale_removed / stale_version = Wazuh still reports a package or version that "
          "credcheck no longer sees (wait for the next agent scan). false_positive = installed version is already at "
          "or above the fixed version."]
    for (h, v), ex in sorted(examples.items()):
        L += ["", f"Examples, {h} {v}:", "", "| CVE | Package | Wazuh version | Fixed | Credcheck |", "|---|---|---|---|---|"]
        L += [f"| {c} | {p} | {w} | {f} | {d} |" for c, p, w, f, d in ex]
    L += ["", "## (b) Coverage of installed apps (Windows)", "",
          "| Host | Program (credcheck) | Version | Wazuh findings | Outdated on purpose |", "|---|---|---|---:|---|"]
    L += [f"| {h} | {n} | {v} | {c} | {w or ''} |" for h, n, v, c, w in coverage]
    if gaps:
        L += ["", "**Coverage gaps** (watched app, no Wazuh finding):", ""]
        L += [f"- {h}: {n} {v}: " + ("supplemental rows present" if s else
              "**needs rows in data/findings-supplemental.csv** (source=credcheck, CVE/CVSS from NVD, cite URLs)")
              for h, n, v, s in gaps]
    else:
        L += ["", "No coverage gaps: every watched app has Wazuh findings."]
    L += ["", f"Supplemental findings on file: {len(supp)} rows in `{args.supplemental.name}`.",
          "", "## (c) Agent scan age", "",
          "| Host | Last syscollector scan (UTC) | Hours before export | Newer than --after |", "|---|---|---:|---|"]
    L += [f"| {h} | {t} | {a} | {n} |" for h, t, a, n in scans]
    if after:
        L += ["", f"--after = {args.after}"]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(L) + "\n")
    tot = Counter()
    for c in verdicts.values():
        tot.update(c)
    print(f"reconcile -> {args.out}: " + " ".join(f"{k}={tot[k]}" for k in kinds) + f"; gaps={len(gaps)}")


if __name__ == "__main__":
    main()
