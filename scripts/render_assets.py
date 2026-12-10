#!/usr/bin/env python3
"""Render inventory/assets.yml to inventory/assets.csv (and validate it). Run from anywhere:

    /opt/c6-venv/bin/python scripts/render_assets.py
"""
import csv
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
FIELDS = ["hostname", "vmid", "ip", "os_build", "role", "owner", "criticality", "exposure", "patch_group", "patch_wave",
          "ansible_group"]
ALLOWED = {"criticality": {"High", "Medium", "Low"}, "exposure": {"Exposed", "Internal"},
           "patch_group": {"canary", "wave2", "wave3"}}


def load_assets(path=REPO / "inventory/assets.yml"):
    """Return the asset list, validated: every field present, enums in range, unique hostnames."""
    assets = yaml.safe_load(Path(path).read_text())["assets"]
    seen = set()
    for a in assets:
        missing = [f for f in FIELDS if a.get(f) in (None, "")]
        if missing:
            sys.exit(f"{path}: {a.get('hostname', '?')} missing {missing}")
        for field, ok in ALLOWED.items():
            if a[field] not in ok:
                sys.exit(f"{path}: {a['hostname']} {field}={a[field]!r}, expected one of {sorted(ok)}")
        if a["hostname"] in seen:
            sys.exit(f"{path}: duplicate hostname {a['hostname']}")
        seen.add(a["hostname"])
    return assets


def main():
    assets = load_assets()
    out = REPO / "inventory/assets.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows({k: a[k] for k in FIELDS} for a in assets)
    print(f"{len(assets)} assets -> {out}")


if __name__ == "__main__":
    main()
