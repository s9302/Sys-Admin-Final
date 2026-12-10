"""Tests for scripts/metrics.py and scripts/update_ledger.py. Run: cd /opt/c6 && /opt/c6-venv/bin/python -m pytest -q tests/"""
import sys
import tempfile
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import metrics as m  # noqa: E402
import update_ledger as ul  # noqa: E402

PS = "2026-11-03T23:47:00Z"          # program_start in config/policy.yml


def ranked(rows):
    cols = ["host", "cve", "package", "installed_version", "severity", "cvss_score", "kev", "risk", "priority",
            "first_detected"]
    return pd.DataFrame(rows, columns=cols)


def val(res, cycle, metric, category="", host="All"):
    r = res[(res.cycle == cycle) & (res.metric == metric) & (res.category == category) & (res.host == host)]
    return r["value"].iloc[0]


def _load(df):
    """A ledger DataFrame as metrics.load reads it back from CSV."""
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "ledger.csv"
        df.to_csv(p, index=False)
        return m.load(p)


@pytest.fixture
def cycles():
    r0 = ranked([
        ["web", "CVE-1", "apache2", "2.4.52-1", "Critical", "9.8", "False", "19.1", "P1", "2026-11-01T00:00:00Z"],
        ["web", "CVE-2", "vim", "8.2", "Medium", "5.5", "False", "10.7", "P2", "2026-11-01T00:00:00Z"],
        ["app", "CVE-3", "curl", "7.81", "High", "7.5", "False", "7.5", "P3", "2026-11-01T00:00:00Z"],
    ])
    led0, c0 = ul.update(pd.DataFrame(columns=ul.FIELDS), r0, "0", PS, [], {})
    assert c0["new"] == 3
    # cycle 1: apache2 patched (gone, version changed), curl still installed at the same version but no longer
    # reported (withdrawn), a new finding appears
    r1 = ranked([
        ["web", "CVE-2", "vim", "8.2", "Medium", "5.5", "False", "10.7", "P2", "2026-11-19T00:00:00Z"],
        ["web", "CVE-9", "openssl", "3.0.2", "High", "7.5", "False", "14.6", "P1", "2026-11-05T00:00:00Z"],
    ])
    cc = {"web": {"apache2": "2.4.52-9", "vim": "8.2"}, "app": {"curl": "7.81"}}
    led1, c1 = ul.update(led0, r1, "1", "2026-11-05T11:47:00Z", ["2026-11-05T10:00:00Z"], cc)
    return led0, led1, c1


def test_update_ledger_rules(cycles):
    led0, led1, c1 = cycles
    assert c1 == {"new": 1, "still_open": 1, "remediated": 1, "withdrawn": 1, "reopened": 0, "exception_open": 0}
    s = led1.set_index("cve")
    assert s.loc["CVE-1", "status"] == "remediated" and s.loc["CVE-1", "remediated_at"] == "2026-11-05T11:47:00Z"
    assert s.loc["CVE-3", "status"] == "withdrawn" and s.loc["CVE-3", "remediated_at"] == ""
    assert s.loc["CVE-2", "first_detected"] == "2026-11-01T00:00:00Z"        # ledger keeps the earliest detection
    assert s.loc["CVE-2", "sla_start"] == PS                                 # found before program_start
    assert s.loc["CVE-1", "due"] == "2026-11-05T23:47:00Z"                   # P1 = 48 h from program_start
    assert s.loc["CVE-9", "sla_start"] == "2026-11-05T00:00:00Z"


def test_stale_rescan_changes_nothing(cycles):
    led0 = cycles[0]
    r1 = ranked([])
    with pytest.raises(SystemExit, match="rescan stale"):
        ul.update(led0, r1, "1", "2026-11-05T09:00:00Z", ["2026-11-05T10:00:00Z"], {})
    with pytest.raises(SystemExit, match="no --patch-run"):
        ul.update(led0, r1, "1", "2026-11-05T11:00:00Z", [], {})


def test_reopened_and_test_tag(cycles):
    led1 = cycles[1]
    r2 = ranked([
        ["web", "CVE-1", "apache2", "2.4.52-1", "Critical", "9.8", "False", "19.1", "P1", "2026-11-06T00:00:00Z"],
        ["web", "CVE-2", "vim", "8.2", "Medium", "5.5", "False", "10.7", "P2", "2026-11-06T00:00:00Z"],
        ["web", "CVE-9", "openssl", "3.0.2", "High", "7.5", "False", "14.6", "P1", "2026-11-06T00:00:00Z"],
    ])
    led2, c2 = ul.update(led1, r2, "rbtest", "2026-11-06T12:00:00Z", [], {}, test=True)
    s = led2.set_index("cve")
    assert c2["reopened"] == 1 and s.loc["CVE-1", "status"] == "reopened" and s.loc["CVE-1", "test"] == "true"
    assert s.loc["CVE-1", "sla_start"] == "2026-11-06T12:00:00Z"


def test_metrics(cycles):
    led0, led1, _ = cycles
    res = m.compute([("0", _load(led0)), ("1", _load(led1))])
    assert val(res, "0", "open_total") == 3
    assert val(res, "1", "open_total") == 2
    assert val(res, "1", "closed_this_cycle") == 1
    assert val(res, "1", "withdrawn_this_cycle") == 1
    assert val(res, "1", "mttr_hours") == 36.0               # 2026-11-03T23:47 -> 2026-11-05T11:47
    assert val(res, "1", "within_sla_pct") == 100.0          # due 2026-11-05T23:47
    assert val(res, "1", "open_by_priority", "P1") == 1
    assert val(res, "1", "total_risk", host="web") == 25.3   # 10.7 + 14.6
    assert val(res, "1", "open_overdue") == 0                # CVE-2 due 11-10, CVE-9 due 11-07
    later = led1.copy()
    later["last_seen"] = "2026-11-11T00:00:00Z"
    assert val(m.compute([("2", _load(later))]), "2", "open_overdue") == 2
    assert not (res[(res.cycle == "0")].metric == "mttr_hours").any()


def test_test_rows_excluded(cycles):
    led1 = cycles[1].copy()
    led1.loc[led1["cve"] == "CVE-1", "test"] = "true"
    res = m.compute([("1", _load(led1))])
    assert not (res.metric == "mttr_hours_cumulative").any()


def test_cycle_order():
    assert sorted(["2", "10", "2-pre", "0", "1"], key=m.cycle_sort_key) == ["0", "1", "2-pre", "2", "10"]
