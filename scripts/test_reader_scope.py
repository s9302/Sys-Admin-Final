#!/usr/bin/env python3
"""C6 Phase 5/7: check c6-reader scope (agents 010-012 only, vuln + alert indices only, read-only). Prints no secrets."""
import json, sys
sys.path.insert(0, "/opt/c6/scripts")
import export_findings as ef

class A: pass
a = A(); a.host="10.2.126.24"; a.port=9200; a.tls_name="127.0.0.1"; a.ca=ef.REPO/"inventory/files/wazuh-indexer-root-ca.pem"; a.user="c6-reader"
ix = ef.Indexer(a)
def raw(m, p, b=None):
    ix.conn.request(m, p, json.dumps(b) if b is not None else None, ix.headers)
    r = ix.conn.getresponse(); d = r.read(); return r.status, d
res = []
def chk(name, ok, detail): res.append(ok); print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")

s, d = raw("GET", "/_plugins/_security/authinfo")
info = json.loads(d) if s == 200 else {}
chk("authenticate as c6-reader", s == 200 and info.get("user_name") == "c6-reader", f"HTTP {s} roles={info.get('roles')}")
# unfiltered agg: document-level security must hide every agent except 010-012
s, d = raw("POST", f"/{ef.INDEX}/_search", {"size": 0, "aggs": {"a": {"terms": {"field": "agent.id", "size": 100}}}})
b = {x["key"]: x["doc_count"] for x in json.loads(d)["aggregations"]["a"]["buckets"]} if s == 200 else {}
chk("unfiltered search sees only 010-012", s == 200 and b and set(b) <= set(ef.AGENTS), f"HTTP {s} docs per agent={b}")
s, d = raw("POST", f"/{ef.INDEX}/_search", {"size": 0, "query": {"term": {"agent.id": "000"}}})
n = json.loads(d)["hits"]["total"]["value"] if s == 200 else None
chk("explicit query for agent 000 returns nothing", s == 200 and n == 0, f"HTTP {s} hits={n}")
# A wildcard the user may not read is either refused (403) or, if it matches nothing readable, answered with an
# empty 200 (0 shards searched) - the security plugin drops unreadable indices from wildcards. Both mean no data.
for idx in ["wazuh-archives-*", "wazuh-states-inventory-packages-*", ".opendistro_security", "_all"]:
    s, d = raw("POST", f"/{idx}/_search", {"size": 1})
    sh = json.loads(d).get("_shards", {}).get("total") if s == 200 else None
    chk(f"search {idx} denied", s == 403 or (s == 200 and sh == 0), f"HTTP {s}" + (f" shards={sh}" if s == 200 else ""))
# Phase 7 (C6-REQUEST-wazuh-alerts-read.md): alerts are readable, with the same agent filter
ALERTS = "wazuh-alerts-4.x-*"
s, d = raw("POST", f"/{ALERTS}/_search", {"size": 0, "aggs": {"a": {"terms": {"field": "agent.id", "size": 100}}}})
b = {x["key"]: x["doc_count"] for x in json.loads(d)["aggregations"]["a"]["buckets"]} if s == 200 else {}
chk("alerts: unfiltered search sees only 010-012", s == 200 and b and set(b) <= set(ef.AGENTS), f"HTTP {s} docs per agent={b}")
s, d = raw("POST", f"/{ALERTS}/_search", {"size": 0, "query": {"term": {"agent.id": "000"}}})
n = json.loads(d)["hits"]["total"]["value"] if s == 200 else None
chk("alerts: explicit query for agent 000 returns nothing", s == 200 and n == 0, f"HTTP {s} hits={n}")
s, _ = raw("POST", "/wazuh-alerts-4.x-c6test/_doc", {"x": 1})
chk("alerts: write denied", s == 403, f"HTTP {s}")
s, _ = raw("GET", "/_cat/indices")
chk("_cat/indices denied", s == 403, f"HTTP {s}")
s, _ = raw("POST", "/wazuh-states-vulnerabilities-c6test/_doc", {"x": 1})
chk("write to vuln index denied", s == 403, f"HTTP {s}")
s, _ = raw("DELETE", "/wazuh-states-vulnerabilities-*/_doc/nonexistent")
chk("delete denied", s == 403, f"HTTP {s}")
print(f"RESULT: {sum(res)} passed, {len(res)-sum(res)} failed")
sys.exit(0 if all(res) else 1)
