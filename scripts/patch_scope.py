#!/opt/c6-venv/bin/python
"""Patch scope per host from a findings-ranked.csv (used by playbooks/patch-linux.yml). Prints JSON:
{"<host>": {"packages": [...], "findings": N}, ...}

    scripts/patch_scope.py --findings evidence/cycle0/findings-ranked.csv --hosts lnx-app01,lnx-web01 --scope p1p2

scope p1p2 = packages tied to at least one P1 or P2 finding on that host; scope all = every package with any open
finding on that host. Package names are the installed binary packages Wazuh reported (the playbook maps the
versioned kernel packages to the kernel meta packages).
"""
import argparse
import json
import sys

import pandas as pd

SCOPES = {"p1p2": ["P1", "P2"], "all": ["P1", "P2", "P3", "P4"]}

ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("--findings", required=True)
ap.add_argument("--hosts", required=True)
ap.add_argument("--scope", choices=sorted(SCOPES), default="p1p2")
args = ap.parse_args()

df = pd.read_csv(args.findings, dtype=str, keep_default_na=False)
out = {}
for host in args.hosts.split(","):
    sub = df[(df["host"] == host) & (df["priority"].isin(SCOPES[args.scope]))]
    if df[df["host"] == host].empty:
        sys.exit(f"{args.findings}: no findings at all for {host} - wrong file or host?")
    out[host] = {"packages": sorted(sub["package"].unique()), "findings": len(sub)}
print(json.dumps(out))
