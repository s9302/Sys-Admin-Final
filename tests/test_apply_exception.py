"""Tests for scripts/apply_exception.py. Run: cd /opt/c6 && /opt/c6-venv/bin/python -m pytest -q tests/"""
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import apply_exception as ax  # noqa: E402

LEDGER = pd.DataFrame([
    {"host": "web", "cve": "CVE-1", "package": "lxd", "status": "open", "exception_id": "", "due": "2026-11-05T23:47:00Z"},
    {"host": "app", "cve": "CVE-1", "package": "lxd", "status": "open", "exception_id": "", "due": "2026-11-10T23:47:00Z"},
    {"host": "web", "cve": "CVE-2", "package": "lxd", "status": "remediated", "exception_id": "", "due": "2026-11-05T23:47:00Z"},
    {"host": "web", "cve": "CVE-9", "package": "vim", "status": "open", "exception_id": "", "due": "2026-11-05T23:47:00Z"},
])


def exc(**kw):
    e = {"id": "EXC-001", "status": "approved", "requester": "Spencer Smith", "approver": "Ryan Rushton",
         "approved_on": "2026-11-21", "expires": "2026-12-05", "poam": "POAM-001",
         "findings": [{"host": "web", "cve": "CVE-1", "package": "lxd"}, {"host": "app", "cve": "CVE-1", "package": "lxd"},
                      {"host": "web", "cve": "CVE-2", "package": "lxd"}]}
    e.update(kw)
    return [("EXC-001.md", e)]


def test_approved_sets_exception_but_not_remediated_rows():
    led, _ = ax.apply(LEDGER, exc(), ax.utc("2026-11-22T00:00:00Z"), 14)
    assert list(led["status"]) == ["exception", "exception", "remediated", "open"]
    assert list(led["exception_id"])[:2] == ["EXC-001", "EXC-001"] and led.at[2, "exception_id"] == ""


def test_expired_goes_back_to_open_with_original_due():
    led, _ = ax.apply(LEDGER, exc(), ax.utc("2026-11-22T00:00:00Z"), 14)
    led2, log = ax.apply(led, exc(), ax.utc("2026-12-06T00:00:00Z"), 14)
    assert list(led2["status"]) == ["open", "open", "remediated", "open"]
    assert list(led2["due"]) == list(LEDGER["due"])
    assert "expired" in log[0]


def test_expires_end_of_day_inclusive():
    led, _ = ax.apply(LEDGER, exc(), ax.utc("2026-12-05T23:00:00Z"), 14)
    assert led.at[0, "status"] == "exception"


def test_proposed_changes_nothing():
    led, _ = ax.apply(LEDGER, exc(status="proposed", approved_on=None, expires=None), ax.utc("2026-11-22T00:00:00Z"), 14)
    assert led.equals(LEDGER)


@pytest.mark.parametrize("kw", [
    {"approver": "Spencer Smith"},                     # requester approving their own exception
    {"approver": ""},
    {"expires": "2026-12-06"},                         # 15 days
    {"poam": ""},
])
def test_invalid_approval_refused(kw):
    with pytest.raises(SystemExit, match="refusing approval"):
        ax.apply(LEDGER, exc(**kw), ax.utc("2026-11-22T00:00:00Z"), 14)
