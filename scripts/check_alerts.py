#!/opt/c6-venv/bin/python
"""Count Wazuh alerts for one agent at or above a rule level since a time (Phase 7 canary soak check).

    scripts/check_alerts.py --agent 011 --since 2026-11-04T10:00:00Z --min-level 10

Reads wazuh-alerts-4.x-* through the c6-reader user (same TLS pinning and password handling as
export_findings.py). Exit 0 = no such alerts, 1 = alerts found (listed), 3 = the query itself failed.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_findings as ef  # noqa: E402

ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("--agent", required=True, choices=ef.AGENTS)
ap.add_argument("--since", required=True, help="ISO-8601 UTC, e.g. 2026-11-04T10:00:00Z")
ap.add_argument("--until", default="now")
ap.add_argument("--min-level", type=int, default=10)
ap.add_argument("--index", default="wazuh-alerts-4.x-*")
args = ap.parse_args()

conn = argparse.Namespace(host="10.2.126.24", port=9200, tls_name="127.0.0.1", user="c6-reader",
                          ca=ef.REPO / "inventory/files/wazuh-indexer-root-ca.pem")
query = {"size": 20, "sort": [{"timestamp": "asc"}],
         "_source": ["timestamp", "agent.id", "agent.name", "rule.id", "rule.level", "rule.description"],
         "query": {"bool": {"filter": [
             {"term": {"agent.id": args.agent}},
             {"range": {"rule.level": {"gte": args.min_level}}},
             {"range": {"timestamp": {"gte": args.since, "lte": args.until}}}]}}}
try:
    res = ef.Indexer(conn).call("POST", f"/{args.index}/_search?track_total_hits=true", query)
except SystemExit as e:                       # Indexer.call exits with a message on any non-200 answer
    print(f"QUERY FAILED: {e}", file=sys.stderr)
    sys.exit(3)
total = res["hits"]["total"]["value"]
shards = res["_shards"]["total"]
if shards == 0:                               # a wildcard that matches nothing readable gives an empty 200
    print(f"QUERY FAILED: {args.index} matched no readable index (no permission or no alerts index)", file=sys.stderr)
    sys.exit(3)
print(json.dumps({"agent": args.agent, "min_level": args.min_level, "since": args.since, "until": args.until,
                  "shards": shards, "alerts": total,
                  "first": [h["_source"] for h in res["hits"]["hits"]]}, indent=1))
sys.exit(1 if total else 0)
