#!/opt/c6-venv/bin/python
"""Rank C6 vulnerability findings by risk: CVSS x asset criticality x exposure + EPSS bonus, with a CISA KEV override.

    cd /opt/c6 && sudo -u svc-ansible scripts/prioritize.py \
        --findings evidence/cycle0/findings-raw.csv --assets inventory/assets.yml --out-dir evidence/cycle0

Inputs: a findings-raw.csv from scripts/export_findings.py plus data/findings-supplemental.csv (credcheck rows),
inventory/assets.yml (criticality, exposure per host) and config/policy.yml (every multiplier, threshold, band, SLA and
program_start). SLA clock: sla_start = max(first_detected, program_start), due = sla_start + sla_hours[priority].
first_detected is the earlier of Wazuh's and data/ledger.csv's (Wazuh re-stamped detected_at on 2026-11-19, D31).
Feeds: the CISA KEV catalog and FIRST EPSS scores, cached per day under data/feeds/YYYY-MM-DD/ (kev.json, epss.json,
manifest.json). A cached day is reused as-is; --feeds-date YYYY-MM-DD --offline reproduces a past run with no network.
Outputs (in --out-dir): findings-ranked.csv (every input column plus the scoring columns), findings-unscored.csv
(findings without a CVSS score) and ranked.md. The scheme is explained in docs/PRIORITIZATION.md.
"""
import argparse
import json
import math
import sys
import time
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path

import pandas as pd
import requests
import yaml

REPO = Path(__file__).resolve().parent.parent
FEEDS_ROOT = REPO / "data/feeds"
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
EPSS_URL = "https://api.first.org/data/v1/epss"
EPSS_BATCH = 100                 # the API returns at most 100 rows per request
USER_AGENT = "c6-lab-prioritize/1.0 (class lab; contact via repo owner)"   # cisa.gov answers 403 without one

POLICY_PATH = REPO / "config/policy.yml"

# Every number below is set from config/policy.yml by load_policy() (at import, and again in main() for --policy).
CRITICALITY = EXPOSURE = DUE = {}
EPSS_BONUS = BANDS = PRIORITIES = []
UNSCORED_PRIORITY = KEV_PRIORITY = None
PROGRAM_START = None


def _utc(ts):
    return datetime.fromisoformat(str(ts).replace("Z", "+00:00")).astimezone(timezone.utc)


def load_policy(path=POLICY_PATH):
    """Read the scoring scheme, SLAs and program_start from policy.yml into the module globals; return the dict."""
    global CRITICALITY, EXPOSURE, EPSS_BONUS, BANDS, DUE, UNSCORED_PRIORITY, KEV_PRIORITY, PRIORITIES, PROGRAM_START
    pol = yaml.safe_load(Path(path).read_text())
    sc = pol["scoring"]
    CRITICALITY = {k: float(v) for k, v in sc["criticality_multiplier"].items()}
    EXPOSURE = {k: float(v) for k, v in sc["exposure_multiplier"].items()}
    EPSS_BONUS = sorted(((float(t["min"]), int(t["bonus"])) for t in sc["epss_bonus"]), reverse=True)
    BANDS = [(float(p["min_risk"]), p["name"]) for p in pol["priorities"]]
    if [b[0] for b in BANDS] != sorted((b[0] for b in BANDS), reverse=True) or BANDS[-1][0] > 0:
        sys.exit(f"{path}: priorities must be listed highest min_risk first and end at min_risk 0")
    PRIORITIES = [b[1] for b in BANDS]
    DUE = {p: timedelta(hours=float(pol["sla_hours"][p])) for p in PRIORITIES}
    UNSCORED_PRIORITY = sc["missing_cvss"]["priority"]
    KEV_PRIORITY = sc["kev_forces"]
    if pol["sla_clock"]["start"].replace(" ", "") != "max(first_detected,program_start)":
        sys.exit(f"{path}: sla_clock.start {pol['sla_clock']['start']!r} is not implemented")
    PROGRAM_START = _utc(pol["program_start"]) if pol.get("program_start") else None
    return pol


load_policy()


# ---------- scoring (pure functions; covered by tests/test_prioritize.py) ----------

def parse_cvss(value):
    """CVSS base score as float, or None when missing. Wazuh writes -1 for 'no score yet'."""
    try:
        score = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(score) or score < 0:
        return None
    return score


def epss_bonus(epss):
    if epss is None or (isinstance(epss, float) and math.isnan(epss)):
        return 0
    for threshold, bonus in EPSS_BONUS:
        if epss >= threshold:
            return bonus
    return 0


def band(risk):
    """Priority for a risk score. Bands are half-open, so 12.95 is P2 and 13.0 is P1."""
    for threshold, priority in BANDS:
        if risk >= threshold:
            return priority
    return BANDS[-1][1]


def score(cvss, criticality, exposure, epss, on_kev):
    """Return (risk, priority, unscored). risk is None when the finding has no CVSS score.

    risk = CVSS x criticality multiplier x exposure multiplier + EPSS bonus, rounded to 2 decimals before banding
    (so float noise such as 8.999999999 cannot drop a finding a band). KEV wins over everything, unscored included.
    """
    cvss = parse_cvss(cvss)
    if cvss is None:
        return None, (KEV_PRIORITY if on_kev else UNSCORED_PRIORITY), True
    risk = round(cvss * CRITICALITY[criticality] * EXPOSURE[exposure] + epss_bonus(epss), 2)
    return risk, (KEV_PRIORITY if on_kev else band(risk)), False


def sla_start(first_detected, program_start=None):
    """SLA clock start = max(first_detected, program_start) (policy sla_clock), as ISO-8601 UTC."""
    t = _utc(first_detected)
    ps = PROGRAM_START if program_start is None else _utc(program_start)
    if ps is not None and ps > t:
        t = ps
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def due_date(start, priority):
    """Remediation deadline: SLA clock start + the priority's SLA hours, as an ISO-8601 UTC timestamp."""
    return (_utc(start) + DUE[priority]).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------- feeds (cached per day) ----------

def _session():
    s = requests.Session()
    s.headers["User-Agent"] = USER_AGENT
    return s


def _get(session, url, **kw):
    for attempt in range(4):
        try:
            r = session.get(url, timeout=60, **kw)
            if r.status_code == 200:
                return r
            err = f"HTTP {r.status_code}"
        except requests.RequestException as e:
            err = str(e)
        time.sleep(2 ** attempt)
    sys.exit(f"download failed after 4 tries: {url.split('?')[0]}: {err}")


def load_feeds(cves, day, offline=False, root=FEEDS_ROOT):
    """KEV {cve: entry} and EPSS {cve: {epss, percentile, date} | None} for the given CVEs, from the day's cache.

    Missing pieces are downloaded (unless offline) and added to the cache. EPSS entries are None when FIRST has no
    score for the CVE; that answer is cached too, so an offline rerun gives the same result.
    """
    d = root / day
    kev_path, epss_path, manifest_path = d / "kev.json", d / "epss.json", d / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"day": day, "downloads": []}
    session = None if offline else _session()
    if not kev_path.exists():
        if offline:
            sys.exit(f"--offline: no cached KEV feed at {kev_path}")
        d.mkdir(parents=True, exist_ok=True)
        body = _get(session, KEV_URL).content
        json.loads(body)                                    # refuse to cache something that is not JSON
        kev_path.write_bytes(body)
        manifest["downloads"].append({"feed": "kev", "url": KEV_URL, "sha256": sha256(body).hexdigest(),
                                      "fetched_at": _now()})
    kev_doc = json.loads(kev_path.read_text())
    kev = {v["cveID"]: v for v in kev_doc["vulnerabilities"]}
    manifest["kev_catalog_version"] = kev_doc.get("catalogVersion")
    manifest["kev_count"] = kev_doc.get("count", len(kev))

    epss = json.loads(epss_path.read_text()) if epss_path.exists() else {}
    todo = sorted(set(cves) - set(epss))
    if todo:
        if offline:
            sys.exit(f"--offline: {len(todo)} CVEs have no cached EPSS answer in {epss_path} (e.g. {todo[0]})")
        d.mkdir(parents=True, exist_ok=True)
        for i in range(0, len(todo), EPSS_BATCH):
            batch = todo[i:i + EPSS_BATCH]
            data = _get(session, EPSS_URL, params={"cve": ",".join(batch), "limit": EPSS_BATCH}).json()["data"]
            got = {row["cve"]: {"epss": float(row["epss"]), "percentile": float(row["percentile"]),
                                "date": row["date"]} for row in data}
            for cve in batch:
                epss[cve] = got.get(cve)
            time.sleep(0.2)                                  # be polite to the public API
        epss_path.write_text(json.dumps(epss, indent=0, sort_keys=True) + "\n")
        manifest["downloads"].append({"feed": "epss", "url": EPSS_URL, "cves_requested": len(todo),
                                      "batches": math.ceil(len(todo) / EPSS_BATCH), "fetched_at": _now()})
    dates = sorted({v["date"] for v in epss.values() if v})
    manifest["epss_model_dates"] = dates
    manifest["epss_cves_cached"] = len(epss)
    if not offline:
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return kev, epss, manifest


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------- ranking ----------

def load_assets(path):
    assets = {a["hostname"]: a for a in yaml.safe_load(Path(path).read_text())["assets"]}
    for h, a in assets.items():
        if a.get("criticality") not in CRITICALITY or a.get("exposure") not in EXPOSURE:
            sys.exit(f"{path}: {h} has criticality={a.get('criticality')!r} exposure={a.get('exposure')!r}")
    return assets


def rank(findings, assets, kev, epss):
    """Add the scoring columns to a findings DataFrame and sort it (P1 first, highest risk first)."""
    unknown = sorted(set(findings["host"]) - set(assets))
    if unknown:
        sys.exit(f"hosts not in assets.yml: {unknown}")
    df = findings.copy()
    df["criticality"] = df["host"].map(lambda h: assets[h]["criticality"])
    df["exposure"] = df["host"].map(lambda h: assets[h]["exposure"])
    df["criticality_mult"] = df["criticality"].map(CRITICALITY)
    df["exposure_mult"] = df["exposure"].map(EXPOSURE)
    df["kev"] = df["cve"].map(lambda c: c in kev)
    df["kev_date_added"] = df["cve"].map(lambda c: kev[c]["dateAdded"] if c in kev else "")
    df["kev_ransomware"] = df["cve"].map(lambda c: kev[c].get("knownRansomwareCampaignUse", "") if c in kev else "")
    df["epss"] = df["cve"].map(lambda c: epss[c]["epss"] if epss.get(c) else float("nan"))
    df["epss_percentile"] = df["cve"].map(lambda c: epss[c]["percentile"] if epss.get(c) else float("nan"))
    df["epss_bonus"] = df["epss"].map(epss_bonus)
    scored = [score(r.cvss_score, r.criticality, r.exposure, r.epss, r.kev) for r in df.itertuples()]
    df["risk"] = [s[0] for s in scored]
    df["priority"] = [s[1] for s in scored]
    df["unscored"] = [s[2] for s in scored]
    df["sla_start"] = df["first_detected"].map(sla_start)
    df["due"] = [due_date(s, p) for s, p in zip(df["sla_start"], df["priority"])]
    df["_risk_sort"] = df["risk"].fillna(-1)
    df["_epss_sort"] = df["epss"].fillna(-1)
    df = df.sort_values(["priority", "kev", "_risk_sort", "_epss_sort", "host", "cve", "package"],
                        ascending=[True, False, False, False, True, True, True], kind="stable")
    return df.drop(columns=["_risk_sort", "_epss_sort"]).reset_index(drop=True)


def earliest_detection(findings, ledger_path):
    """Replace first_detected by the ledger's value where the ledger knows the (host, cve, package) key and saw it
    earlier. Wazuh re-stamped every detected_at on 2026-11-19 (docs/DEVIATIONS.md D31); the ledger keeps the original."""
    df = findings.copy()
    df["first_detected_wazuh"] = df["first_detected"]
    if not ledger_path or not Path(ledger_path).exists():
        return df
    led = pd.read_csv(ledger_path, dtype=str, keep_default_na=False)[["host", "cve", "package", "first_detected"]]
    led = led.rename(columns={"first_detected": "_led_fd"})
    df = df.merge(led, on=["host", "cve", "package"], how="left")
    use = [isinstance(led_fd, str) and led_fd != "" and _utc(led_fd) < _utc(fd)
           for led_fd, fd in zip(df["_led_fd"], df["first_detected"])]
    df.loc[use, "first_detected"] = df.loc[use, "_led_fd"]
    return df.drop(columns=["_led_fd"])


def load_findings(path, supplemental=None):
    """Wazuh findings plus credcheck supplemental rows (data/findings-supplemental.csv); same key never twice."""
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    if "source" not in df.columns:
        df["source"] = "wazuh"
    if supplemental and Path(supplemental).exists():
        sup = pd.read_csv(supplemental, dtype=str, keep_default_na=False)
        if len(sup):
            keys = set(zip(df["host"], df["cve"], df["package"]))
            sup = sup[[k not in keys for k in zip(sup["host"], sup["cve"], sup["package"])]]
            df = pd.concat([df, sup], ignore_index=True).fillna("")
    return df


def _md_table(df, cols, headers=None):
    headers = headers or cols
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(cols)]
    for r in df[cols].itertuples(index=False):
        lines.append("| " + " | ".join("" if (isinstance(v, float) and math.isnan(v)) else str(v) for v in r) + " |")
    return lines


def write_markdown(df, path, findings_path, manifest, assets, as_of):
    hosts = list(assets)
    lines = ["# Cycle findings ranked by risk", "",
             f"Input `{findings_path}`, {len(df)} findings. Scheme: `docs/PRIORITIZATION.md`. "
             f"Feeds cached in `data/feeds/{manifest['day']}/`: KEV catalog {manifest.get('kev_catalog_version')} "
             f"({manifest.get('kev_count')} CVEs), EPSS scores dated {', '.join(manifest.get('epss_model_dates') or ['-'])}.",
             "", "## Findings by priority and host", "",
             "| Host | Criticality | Exposure | P1 | P2 | P3 | P4 | Total | of which KEV | of which unscored |",
             "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for h in hosts + ["All"]:
        sub = df if h == "All" else df[df["host"] == h]
        c = sub["priority"].value_counts()
        a = assets.get(h, {})
        name = "**All**" if h == "All" else h
        lines.append(f"| {name} | {a.get('criticality', '')} | {a.get('exposure', '')} | "
                     + " | ".join(str(c.get(p, 0)) for p in PRIORITIES)
                     + f" | {len(sub)} | {int(sub['kev'].sum())} | {int(sub['unscored'].sum())} |")
    lines += ["", "Unscored findings (no CVSS yet) are placed at P3 unless on KEV, and are listed in "
              "`findings-unscored.csv`.", "", "## Top 15 findings", ""]
    cols = ["host", "cve", "package", "cvss_score", "criticality", "exposure", "epss", "epss_bonus", "kev", "risk",
            "priority", "due"]
    top = df.head(15).copy()
    top["epss"] = top["epss"].map(lambda v: "" if math.isnan(v) else f"{v:.3f}")
    lines += _md_table(top, cols)
    kevs = df[df["kev"]]
    lines += ["", f"## All KEV hits ({len(kevs)} findings, {kevs['cve'].nunique()} CVEs)", ""]
    if len(kevs):
        k = kevs.copy()
        k["epss"] = k["epss"].map(lambda v: "" if math.isnan(v) else f"{v:.3f}")
        lines += _md_table(k, ["host", "cve", "package", "cvss_score", "kev_date_added", "kev_ransomware", "epss",
                               "risk", "priority", "due"])
    else:
        lines.append("None.")
    overdue = df[df["due"] < as_of]
    lines += ["", f"## Overdue as of {as_of} ({len(overdue)} findings)", ""]
    if len(overdue):
        c = overdue.groupby(["host", "priority"]).size().unstack(fill_value=0).reindex(columns=PRIORITIES, fill_value=0)
        lines += ["| Host | " + " | ".join(PRIORITIES) + " | Total |", "|---|" + "---:|" * (len(PRIORITIES) + 1)]
        lines += [f"| {h} | " + " | ".join(str(r[p]) for p in PRIORITIES) + f" | {int(r.sum())} |" for h, r in c.iterrows()]
        o = overdue.head(30).copy()
        lines += ["", "Most urgent 30 (priority, then risk):", ""]
        lines += _md_table(o, ["host", "cve", "package", "priority", "risk", "sla_start", "due"])
    else:
        lines.append("None.")
    Path(path).write_text("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--findings", type=Path, required=True)
    ap.add_argument("--assets", type=Path, default=REPO / "inventory/assets.yml")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--feeds-date", default=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                    help="which day's feed cache to use/create (default: today, UTC)")
    ap.add_argument("--offline", action="store_true", help="use only the cached feeds; never download")
    ap.add_argument("--policy", type=Path, default=POLICY_PATH)
    ap.add_argument("--supplemental", default=str(REPO / "data/findings-supplemental.csv"),
                    help="credcheck supplemental findings to add (default data/findings-supplemental.csv; '' for none)")
    ap.add_argument("--ledger", default=str(REPO / "data/ledger.csv"),
                    help="take the earlier first_detected from this ledger (default data/ledger.csv; '' for none)")
    ap.add_argument("--as-of", default=_now(), help="ISO time for the overdue list (default now)")
    args = ap.parse_args()

    load_policy(args.policy)
    args.as_of = _utc(args.as_of).strftime("%Y-%m-%dT%H:%M:%SZ")
    if PROGRAM_START is None:
        sys.exit(f"{args.policy}: program_start is not set")
    findings = load_findings(args.findings, args.supplemental or None)
    findings = earliest_detection(findings, args.ledger or None)
    assets = load_assets(args.assets)
    kev, epss, manifest = load_feeds(findings["cve"].unique(), args.feeds_date, args.offline)
    df = rank(findings, assets, kev, epss)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out_dir / "findings-ranked.csv", index=False)
    df[df["unscored"]].to_csv(args.out_dir / "findings-unscored.csv", index=False)
    write_markdown(df, args.out_dir / "ranked.md", args.findings, manifest, assets, args.as_of)
    counts = df["priority"].value_counts()
    print(f"{len(df)} findings ranked -> {args.out_dir}/findings-ranked.csv, ranked.md; "
          + " ".join(f"{p}={counts.get(p, 0)}" for p in PRIORITIES)
          + f"; KEV={int(df['kev'].sum())} unscored={int(df['unscored'].sum())}")


if __name__ == "__main__":
    main()
