"""Tests for scripts/reconcile.py and export_findings.fixed_version. Run: cd /opt/c6 && /opt/c6-venv/bin/python -m pytest -q tests/"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import export_findings as ef  # noqa: E402
import reconcile as rc  # noqa: E402

LINUX = {"platform": "linux", "packages": [{"name": "apache2", "version": "2.4.52-1ubuntu4.12"},
                                           {"name": "bash", "version": "5.1-6ubuntu1"}]}
WIN = {"platform": "windows", "product_name": "Windows Server 2022 Standard Evaluation", "build": "20348.587",
       "programs": [{"name": "PuTTY release 0.80 (64-bit)", "version": "0.80.0.0"}]}


def row(pkg, ver, fixed="", ptype="deb"):
    return {"package": pkg, "installed_version": ver, "fixed_version": fixed, "package_type": ptype}


@pytest.mark.parametrize("cond,expected", [
    ("Package less than 2.4.58", "2.4.58"),
    ("Package less than or equal to 2.4.52", ""),
    ("Package default status", ""),
    ("", ""), (None, ""),
])
def test_fixed_version(cond, expected):
    assert ef.fixed_version(cond) == expected


@pytest.mark.parametrize("r,verdict", [
    (row("apache2", "2.4.52-1ubuntu4.12", "2.4.52-1ubuntu4.13"), "ok"),            # below fix
    (row("apache2", "2.4.52-1ubuntu4.12", "2.4.52-1ubuntu4.12"), "false_positive"),  # at fix
    (row("apache2", "2.4.52-1ubuntu4.12", "2.4.52-1ubuntu4.3"), "false_positive"),   # 4.12 > 4.3 (dpkg order)
    (row("apache2", "2.4.52-1ubuntu4", ""), "stale_version"),                        # Wazuh has an older version
    (row("bash", "0:5.1-6ubuntu1", ""), "ok"),                                       # epoch ignored
    (row("libssl1.1", "1.1.1f", ""), "stale_removed"),
    (row("snapd", "2.54.4", "2.59.5", "snap"), "not_checked"),
])
def test_linux(r, verdict):
    assert rc.check_row(r, LINUX, rc.installed_index(LINUX))[0] == verdict


@pytest.mark.parametrize("r,verdict", [
    (row("PuTTY release 0.80 (64-bit)", "0.80.0.0", "0.81", "win"), "ok"),
    (row("PuTTY release 0.80 (64-bit)", "0.80.0.0", "0.80", "win"), "false_positive"),
    (row("PuTTY release 0.80 (64-bit)", "0.79.0.0", "", "win"), "stale_version"),
    (row("Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.587", "10.0.20348.587", "10.0.20348.5761",
         "windows"), "ok"),
    (row("Microsoft Windows Server 2022 Standard Evaluation 10.0.20348.500", "10.0.20348.500", "", "windows"),
     "stale_version"),
])
def test_windows(r, verdict):
    assert rc.check_row(r, WIN, rc.installed_index(WIN))[0] == verdict


def test_win_ge_pads():
    assert rc.win_ge("0.80.0.0", "0.80") and not rc.win_ge("0.80", "0.81")
