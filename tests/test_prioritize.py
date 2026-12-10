"""Tests for scripts/prioritize.py. Run: cd /opt/c6 && /opt/c6-venv/bin/python -m pytest -q tests/"""
import json
import sys
from pathlib import Path

import pandas as pd
import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import prioritize as p  # noqa: E402


# ---------- risk bands: each boundary from both sides ----------
@pytest.mark.parametrize("risk,expected", [
    (13.0, "P1"), (12.99, "P2"), (12.9, "P2"),
    (9.0, "P2"), (8.99, "P3"), (8.9, "P3"),
    (5.0, "P3"), (4.99, "P4"), (0.0, "P4"),
    (19.5, "P1"),                       # max possible without EPSS: 10 x 1.5 x 1.3
])
def test_band_boundaries(risk, expected):
    assert p.band(risk) == expected


# ---------- EPSS bonus: each threshold from both sides ----------
@pytest.mark.parametrize("epss,bonus", [
    (0.50, 3), (0.4999, 2), (1.0, 3),
    (0.10, 2), (0.0999, 1),
    (0.01, 1), (0.0099, 0), (0.0, 0),
    (None, 0), (float("nan"), 0),       # FIRST has no score for the CVE
])
def test_epss_bonus(epss, bonus):
    assert p.epss_bonus(epss) == bonus


# ---------- multipliers and the formula ----------
def test_formula_uses_criticality_and_exposure():
    # 8.0 x 1.5 (High) x 1.3 (Exposed) + 2 (EPSS 0.2) = 17.6
    assert p.score("8.0", "High", "Exposed", 0.2, False) == (17.6, "P1", False)
    # same CVE on a Low / Internal host: 8.0 x 1.0 x 1.0 + 2 = 10.0
    assert p.score("8.0", "Low", "Internal", 0.2, False) == (10.0, "P2", False)
    # Medium: 5.0 x 1.2 = 6.0 -> P3
    assert p.score("5.0", "Medium", "Internal", None, False) == (6.0, "P3", False)


def test_same_cve_ranks_higher_on_exposed_high_host():
    web, _, _ = p.score("7.5", "High", "Exposed", 0.05, False)
    app, _, _ = p.score("7.5", "Low", "Internal", 0.05, False)
    assert web > app


@pytest.mark.parametrize("cvss,crit,exp,epss,risk,prio", [
    ("7.5", "Medium", "Internal", None, 9.0, "P2"),        # 7.5 x 1.2 is 9.000000000000002 in floats -> 9.0, P2
    ("10.0", "Low", "Exposed", None, 13.0, "P1"),          # 10 x 1.3 lands exactly on the P1 line
    ("5.0", "Low", "Internal", None, 5.0, "P3"),
    ("4.9", "Low", "Internal", None, 4.9, "P4"),
    ("4.0", "Low", "Internal", 0.01, 5.0, "P3"),           # the EPSS bonus lifts it over the P3 line
])
def test_score_at_band_edges(cvss, crit, exp, epss, risk, prio):
    assert p.score(cvss, crit, exp, epss, False) == (risk, prio, False)


# ---------- KEV override ----------
def test_kev_overrides_low_risk():
    risk, prio, unscored = p.score("2.0", "Low", "Internal", 0.0, True)
    assert (risk, prio, unscored) == (2.0, "P1", False)       # risk is still reported, priority forced


def test_kev_overrides_unscored():
    assert p.score("-1", "Low", "Internal", None, True) == (None, "P1", True)


# ---------- missing CVSS ----------
@pytest.mark.parametrize("cvss", ["-1", "-1.0", "", None, "n/a", float("nan")])
def test_missing_cvss_is_unscored_p3(cvss):
    assert p.score(cvss, "High", "Exposed", 0.9, False) == (None, "P3", True)


def test_zero_cvss_is_scored():
    assert p.score("0.0", "High", "Exposed", None, False) == (0.0, "P4", False)


# ---------- due dates ----------
@pytest.mark.parametrize("prio,due", [
    ("P1", "2026-11-05T18:30:47Z"), ("P2", "2026-11-10T18:30:47Z"),
    ("P3", "2026-11-17T18:30:47Z"), ("P4", "2026-11-24T18:30:47Z"),
])
def test_due_dates(prio, due):
    assert p.due_date("2026-11-03T18:30:47.076Z", prio) == due


# ---------- end to end, offline (cached feeds in a temp dir) ----------
def test_rank_and_offline_cache(tmp_path):
    day = tmp_path / "2026-11-04"
    day.mkdir()
    (day / "kev.json").write_text(json.dumps({"catalogVersion": "t", "count": 1, "vulnerabilities": [
        {"cveID": "CVE-2000-0001", "dateAdded": "2025-02-06", "knownRansomwareCampaignUse": "Unknown"}]}))
    (day / "epss.json").write_text(json.dumps({
        "CVE-2000-0001": {"epss": 0.47, "percentile": 0.98, "date": "2026-11-04"},
        "CVE-2000-0002": {"epss": 0.2, "percentile": 0.9, "date": "2026-11-04"},
        "CVE-2000-0003": None}))
    kev, epss, manifest = p.load_feeds(["CVE-2000-0001", "CVE-2000-0002", "CVE-2000-0003"], "2026-11-04",
                                       offline=True, root=tmp_path)
    assets = {"web": {"criticality": "High", "exposure": "Exposed"},
              "app": {"criticality": "Low", "exposure": "Internal"}}
    t = "2026-11-03T18:30:47.076Z"
    findings = pd.DataFrame([
        {"host": "app", "cve": "CVE-2000-0002", "package": "x", "cvss_score": "8.0", "first_detected": t},
        {"host": "web", "cve": "CVE-2000-0002", "package": "x", "cvss_score": "8.0", "first_detected": t},
        {"host": "app", "cve": "CVE-2000-0001", "package": "y", "cvss_score": "3.0", "first_detected": t},
        {"host": "web", "cve": "CVE-2000-0003", "package": "z", "cvss_score": "-1", "first_detected": t},
    ])
    df = p.rank(findings, assets, kev, epss)
    by = {(r.host, r.cve): r for r in df.itertuples()}
    assert by[("app", "CVE-2000-0001")].priority == "P1" and by[("app", "CVE-2000-0001")].kev
    assert by[("web", "CVE-2000-0002")].risk == 17.6           # 8.0 x 1.5 x 1.3 + 2
    assert by[("app", "CVE-2000-0002")].risk == 10.0           # 8.0 x 1.0 x 1.0 + 2
    assert by[("web", "CVE-2000-0003")].unscored and by[("web", "CVE-2000-0003")].priority == "P3"
    assert pd.isna(by[("web", "CVE-2000-0003")].epss)
    assert list(df["priority"]) == ["P1", "P1", "P2", "P3"]     # KEV first, then by risk
    assert df.iloc[0].cve == "CVE-2000-0001"


def test_offline_refuses_missing_epss(tmp_path):
    day = tmp_path / "2026-11-04"
    day.mkdir()
    (day / "kev.json").write_text(json.dumps({"vulnerabilities": []}))
    (day / "epss.json").write_text("{}")
    with pytest.raises(SystemExit):
        p.load_feeds(["CVE-2000-0009"], "2026-11-04", offline=True, root=tmp_path)


def test_unknown_host_is_refused():
    with pytest.raises(SystemExit):
        p.rank(pd.DataFrame([{"host": "nope", "cve": "CVE-1", "package": "x", "cvss_score": "5",
                              "first_detected": "2026-11-03T00:00:00Z"}]), {}, {}, {})


# ---------- policy.yml drives the numbers; SLA clock ----------
def test_policy_values_loaded():
    pol = yaml.safe_load((Path(p.REPO) / "config/policy.yml").read_text())
    assert p.DUE["P1"].total_seconds() == pol["sla_hours"]["P1"] * 3600
    assert p.CRITICALITY == {k: float(v) for k, v in pol["scoring"]["criticality_multiplier"].items()}
    assert p.PROGRAM_START is not None


def test_policy_change_moves_bands(tmp_path):
    src = (Path(p.REPO) / "config/policy.yml").read_text().replace("min_risk: 13.0", "min_risk: 14.0")
    pol = tmp_path / "policy.yml"
    pol.write_text(src)
    try:
        p.load_policy(pol)
        assert p.band(13.5) == "P2"
    finally:
        p.load_policy()
    assert p.band(13.5) == "P1"


@pytest.mark.parametrize("fd,start", [
    ("2026-10-01T00:00:00Z", "2026-11-03T23:47:00Z"),      # found before the program: clock starts at program_start
    ("2026-11-19T14:55:40.213Z", "2026-11-19T14:55:40Z"),  # found later: its own detection time
])
def test_sla_start(fd, start):
    assert p.sla_start(fd, "2026-11-03T23:47:00Z") == start


def test_earliest_detection_prefers_ledger(tmp_path):
    led = tmp_path / "ledger.csv"
    pd.DataFrame([{"host": "a", "cve": "CVE-1", "package": "x", "first_detected": "2026-11-03T18:00:00Z"},
                  {"host": "a", "cve": "CVE-2", "package": "x", "first_detected": "2026-11-25T00:00:00Z"}]).to_csv(led, index=False)
    f = pd.DataFrame([{"host": "a", "cve": "CVE-1", "package": "x", "first_detected": "2026-11-19T14:55:40Z"},
                      {"host": "a", "cve": "CVE-2", "package": "x", "first_detected": "2026-11-19T14:55:40Z"},
                      {"host": "a", "cve": "CVE-3", "package": "x", "first_detected": "2026-11-19T14:55:40Z"}])
    out = p.earliest_detection(f, led).set_index("cve")
    assert out.loc["CVE-1", "first_detected"] == "2026-11-03T18:00:00Z"      # ledger earlier -> ledger
    assert out.loc["CVE-2", "first_detected"] == "2026-11-19T14:55:40Z"      # Wazuh earlier -> Wazuh
    assert out.loc["CVE-3", "first_detected"] == "2026-11-19T14:55:40Z"      # not in ledger
    assert out.loc["CVE-1", "first_detected_wazuh"] == "2026-11-19T14:55:40Z"
