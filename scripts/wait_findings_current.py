#!/opt/c6-venv/bin/python
"""Wait until Wazuh's vulnerability states match what is actually installed (Phase 7, before a cycle export).

    scripts/wait_findings_current.py --manifest lnx-app01=evidence/cycle1/lnx-app01-dpkg-post.txt \
        --manifest lnx-web01=evidence/cycle1/lnx-web01-dpkg-post.txt --timeout-min 90

A finding is stale when its (package, version) is not what dpkg reports on the host now: the package was removed
(e.g. the purged old kernel) or upgraded. Only deb packages are compared: Wazuh also reports snaps
(package.type "snap": lxd, snapd), which dpkg does not list and apt does not patch. Polls wazuh-states-vulnerabilities-* as c6-reader every --interval seconds
and exits 0 once no host has stale findings, 1 on timeout (with the stale packages listed).
"""
import argparse
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_findings as ef  # noqa: E402

AGENT_IDS = {"lnx-web01": "010", "lnx-app01": "011", "win-dc01": "012"}


def manifest(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        if "\t" in line:
            pkg, ver = line.split("\t", 1)
            out[pkg] = ver
    return out


def same_version(dpkg_ver, wazuh_ver):
    # Wazuh drops a "0:" epoch; compare with and without the epoch
    return wazuh_ver == dpkg_ver or wazuh_ver == dpkg_ver.split(":", 1)[-1]


def stale(ix, agent, installed):
    body = {"size": 1000, "query": {"term": {"agent.id": agent}}, "_source": ["package.name", "package.version", "package.type"],
            "sort": ["_doc"]}
    res = ix.call("POST", f"/{ef.INDEX}/_search?scroll=2m", body)
    sid, bad, total = res.get("_scroll_id"), Counter(), 0
    try:
        while res["hits"]["hits"]:
            for h in res["hits"]["hits"]:
                total += 1
                p = h["_source"].get("package", {})
                name, ver = p.get("name", ""), p.get("version", "")
                if p.get("type") != "deb":
                    continue
                if name not in installed:
                    bad[f"{name} {ver} (not installed)"] += 1
                elif not same_version(installed[name], ver):
                    bad[f"{name} {ver} (installed {installed[name]})"] += 1
            res = ix.call("POST", "/_search/scroll", {"scroll": "2m", "scroll_id": sid})
            sid = res.get("_scroll_id", sid)
    finally:
        if sid:
            try:
                ix.call("DELETE", "/_search/scroll", {"scroll_id": sid})
            except SystemExit:
                pass
    return total, bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--manifest", action="append", required=True, metavar="HOST=PATH")
    ap.add_argument("--timeout-min", type=float, default=90)
    ap.add_argument("--interval", type=int, default=120)
    args = ap.parse_args()
    hosts = {}
    for spec in args.manifest:
        h, _, p = spec.partition("=")
        if h not in AGENT_IDS:
            sys.exit(f"unknown host {h}")
        hosts[h] = manifest(p)
    conn = argparse.Namespace(host="10.2.126.24", port=9200, tls_name="127.0.0.1", user="c6-reader",
                              ca=ef.REPO / "inventory/files/wazuh-indexer-root-ca.pem")
    ix = ef.Indexer(conn)
    end = time.time() + args.timeout_min * 60
    while True:
        report, done = [], True
        for h, inst in hosts.items():
            total, bad = stale(ix, AGENT_IDS[h], inst)
            n = sum(bad.values())
            done &= n == 0
            report.append(f"{h}: {total} findings, {n} stale")
        print(time.strftime("%H:%M:%SZ", time.gmtime()), "; ".join(report), flush=True)
        if done:
            return
        if time.time() > end:
            for h, inst in hosts.items():
                _, bad = stale(ix, AGENT_IDS[h], inst)
                for k, v in bad.most_common(15):
                    print(f"  {h} stale: {k} x{v}")
            sys.exit(1)
        time.sleep(args.interval)


if __name__ == "__main__":
    main()
