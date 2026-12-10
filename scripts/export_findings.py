#!/usr/bin/env python3
"""Export C6 vulnerability findings from the Wazuh indexer (wazuh-states-vulnerabilities-*).

One CSV row per (host, CVE, package) for the C6 agents, plus an optional Markdown summary of counts by
host and severity. Read-only: authenticates as indexer user c6-reader (search on the vulnerability
states index only, filtered to agents 010-012 on the indexer side as well as in this query).

    cd /opt/c6 && sudo -u svc-ansible scripts/export_findings.py \
        --csv evidence/cycle0/findings-raw.csv --summary evidence/cycle0/summary.md

Password: $C6_READER_PASSWORD if set, otherwise vault_wazuh_c6_reader_password from the repo vault
(via ansible-vault and the vault_password_file in ansible.cfg). It is never printed or written.

TLS: verified against the pinned Wazuh root CA (inventory/files/wazuh-indexer-root-ca.pem). The
indexer certificate's only name is IP 127.0.0.1 (it is reached through a socket proxy on VM 140),
so the hostname check uses --tls-name, not the address dialled.

fixed_version: parsed from vulnerability.scanner.condition "Package less than X" (X = first fixed version); empty when
Wazuh knows no fix ("less than or equal", "default status"). first_detected = vulnerability.detected_at, which Wazuh
reset to 2026-11-19 for every finding after the Nov 11 recovery (docs/DEVIATIONS.md D31): SLA clocks use data/ledger.csv.

status: the states index holds open findings only; status is "under_evaluation" when Wazuh marks
the finding vulnerability.under_evaluation=true, otherwise "active".
"""
import argparse
import base64
import csv
import http.client
import json
import os
import re
import socket
import ssl
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
INDEX = "wazuh-states-vulnerabilities-*"
AGENTS = ["010", "011", "012"]
FIELDS = ["host", "agent_id", "cve", "package", "package_type", "installed_version", "fixed_version", "cvss_score",
          "cvss_version", "severity", "first_detected", "status", "source", "export_time"]
FIXED_RE = re.compile(r"^Package less than (\S+)$")    # "less than or equal" means no fixed version yet
SEVERITIES = ["Critical", "High", "Medium", "Low"]   # anything else is counted as "Other"
PAGE = 1000


class PinnedHTTPS(http.client.HTTPSConnection):
    """Connects to host:port but checks the certificate against tls_name (the cert's SAN)."""

    def __init__(self, host, port, context, tls_name, timeout=30):
        super().__init__(host, port, context=context, timeout=timeout)
        self.tls_name = tls_name

    def connect(self):
        sock = socket.create_connection((self.host, self.port), self.timeout)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.tls_name)


def reader_password():
    if os.environ.get("C6_READER_PASSWORD"):
        return os.environ["C6_READER_PASSWORD"]
    import yaml
    out = subprocess.run(["ansible-vault", "view", "inventory/group_vars/all/vault.yml"], cwd=REPO,
                         check=True, capture_output=True, text=True).stdout
    return yaml.safe_load(out)["vault_wazuh_c6_reader_password"]


class Indexer:
    def __init__(self, args):
        ctx = ssl.create_default_context(cafile=str(args.ca))
        ctx.minimum_version = ssl.TLSVersion.TLSv1_2
        self.conn = PinnedHTTPS(args.host, args.port, ctx, args.tls_name)
        token = base64.b64encode(f"{args.user}:{reader_password()}".encode()).decode()
        self.headers = {"Authorization": f"Basic {token}", "Content-Type": "application/json"}

    def call(self, method, path, body=None):
        self.conn.request(method, path, json.dumps(body) if body is not None else None, self.headers)
        r = self.conn.getresponse()
        data = r.read()
        if r.status != 200:
            sys.exit(f"indexer {method} {path.split('?')[0]}: HTTP {r.status} {data[:300]!r}")
        return json.loads(data)

    def search_all(self):
        """All documents for the C6 agents, paged with a scroll; yields _source dicts."""
        body = {"size": PAGE, "query": {"bool": {"filter": [{"terms": {"agent.id": AGENTS}}]}},
                "_source": ["agent.id", "agent.name", "package.name", "package.version", "package.type",
                            "vulnerability.scanner.condition", "vulnerability.score.version",
                            "vulnerability.id", "vulnerability.score.base", "vulnerability.severity",
                            "vulnerability.detected_at", "vulnerability.under_evaluation"],
                "sort": ["_doc"]}
        res = self.call("POST", f"/{INDEX}/_search?scroll=2m", body)
        sid = res.get("_scroll_id")
        try:
            while res["hits"]["hits"]:
                for h in res["hits"]["hits"]:
                    yield h["_source"]
                res = self.call("POST", "/_search/scroll", {"scroll": "2m", "scroll_id": sid})
                sid = res.get("_scroll_id", sid)
        finally:
            if sid:
                try:
                    self.call("DELETE", "/_search/scroll", {"scroll_id": sid})
                except SystemExit:
                    pass


def fixed_version(condition):
    """Package less than 2.4.58 -> 2.4.58; any other condition (no fix, ranges) -> ."""
    m = FIXED_RE.match((condition or "").strip())
    return m.group(1) if m else ""


def to_row(src, export_time=""):
    a, p, v = src.get("agent", {}), src.get("package", {}), src.get("vulnerability", {})
    score = (v.get("score") or {}).get("base")
    return {
        "host": a.get("name", ""),
        "agent_id": a.get("id", ""),
        "cve": v.get("id", ""),
        "package": p.get("name", ""),
        "package_type": p.get("type", ""),
        "installed_version": p.get("version", ""),
        "fixed_version": fixed_version((v.get("scanner") or {}).get("condition")),
        "cvss_score": "" if score is None else score,
        "cvss_version": (v.get("score") or {}).get("version", "") or "",
        "severity": v.get("severity") or "",
        "first_detected": v.get("detected_at", ""),
        "status": "under_evaluation" if v.get("under_evaluation") else "active",
        "source": "wazuh",
        "export_time": export_time,
    }


def collect(sources, export_time=""):
    """One row per (host, CVE, package); returns rows and the number of duplicate documents dropped."""
    rows, dups = {}, 0
    for src in sources:
        r = to_row(src, export_time)
        if r["agent_id"] not in AGENTS:     # the indexer-side filter should make this impossible
            sys.exit(f"refusing: got a document for agent {r['agent_id']!r}, outside C6")
        key = (r["host"], r["cve"], r["package"])
        if key in rows:
            dups += 1
            if r["first_detected"] and (not rows[key]["first_detected"] or r["first_detected"] < rows[key]["first_detected"]):
                rows[key] = r               # keep the earliest detection
            continue
        rows[key] = r
    sev_rank = {s: i for i, s in enumerate(SEVERITIES)}
    out = sorted(rows.values(), key=lambda r: (r["agent_id"], sev_rank.get(r["severity"], 9), r["cve"], r["package"]))
    return out, dups


def write_csv(rows, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def write_summary(rows, dups, path, csv_path, generated):
    by_host = defaultdict(Counter)
    names, cves = {}, defaultdict(set)
    for r in rows:
        sev = r["severity"] if r["severity"] in SEVERITIES else "Other"
        by_host[r["agent_id"]][sev] += 1
        names[r["agent_id"]] = r["host"]
        cves[r["agent_id"]].add(r["cve"])
    cols = SEVERITIES + ["Other"]
    cycle_dir = Path(path).parent.name                  # evidence/cycleN/summary.md -> "Cycle N"
    heading = f"Cycle {cycle_dir[5:]}" if cycle_dir.startswith("cycle") else cycle_dir
    lines = [f"# {heading}: vulnerability findings by host and severity", "",
             f"Generated {generated} from `{INDEX}` (agents {', '.join(AGENTS)}) by `scripts/export_findings.py`.",
             f"Rows: one per (host, CVE, package), {len(rows)} total, in `{csv_path}`."
             + (f" {dups} duplicate document(s) merged, earliest detection kept." if dups else ""), "",
             "| Host | Agent | " + " | ".join(cols) + " | Total | Unique CVEs |",
             "|---|---|" + "---:|" * (len(cols) + 2)]
    total = Counter()
    for aid in AGENTS:
        c = by_host.get(aid, Counter())
        total.update(c)
        lines.append(f"| {names.get(aid, '(no findings)')} | {aid} | " + " | ".join(str(c[s]) for s in cols)
                     + f" | {sum(c.values())} | {len(cves.get(aid, ()))} |")
    lines.append("| **All** | | " + " | ".join(f"**{total[s]}**" for s in cols)
                 + f" | **{sum(total.values())}** | **{len(set().union(*cves.values())) if cves else 0}** |")
    if total["Other"]:
        lines += ["", "Other = no severity yet (Wazuh reports \"-\" while a CVE is under evaluation and has no CVSS score); "
                  "these rows have status under_evaluation."]
    missing = [a for a in AGENTS if not by_host.get(a)]
    if missing:
        lines += ["", f"**Warning:** no findings for agent(s) {', '.join(missing)}. Check the vulnerability feed sync "
                  "and the agent's syscollector package inventory before using this baseline."]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")
    return missing


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--csv", type=Path, required=True)
    ap.add_argument("--summary", type=Path)
    ap.add_argument("--host", default="10.2.126.24")
    ap.add_argument("--port", type=int, default=9200)
    ap.add_argument("--tls-name", default="127.0.0.1", help="name/IP in the indexer cert's SAN")
    ap.add_argument("--ca", type=Path, default=REPO / "inventory/files/wazuh-indexer-root-ca.pem")
    ap.add_argument("--user", default="c6-reader")
    ap.add_argument("--from-json", type=Path, help="read _source documents from a JSON list instead (testing)")
    args = ap.parse_args()

    now = datetime.now(timezone.utc)
    generated = now.strftime("%Y-%m-%d %H:%M UTC")
    sources = json.loads(args.from_json.read_text()) if args.from_json else Indexer(args).search_all()
    rows, dups = collect(sources, now.strftime("%Y-%m-%dT%H:%M:%SZ"))
    write_csv(rows, args.csv)
    missing = []
    if args.summary:
        missing = write_summary(rows, dups, args.summary, args.csv, generated)
    print(f"{len(rows)} rows -> {args.csv}" + (f", summary -> {args.summary}" if args.summary else ""))
    if missing:
        print(f"WARNING: no findings for agent(s) {', '.join(missing)}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
