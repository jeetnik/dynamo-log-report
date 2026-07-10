import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def _load_report() -> dict[str, object]:
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_success_criterion_1_report_schema() -> None:
    """Success criterion 1: report.json has the exact JSON schema and types."""
    assert REPORT_PATH.is_file(), f"missing required artifact: {REPORT_PATH}"

    try:
        raw_report = REPORT_PATH.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        pytest.fail(f"{REPORT_PATH} is not valid UTF-8: {exc}")

    try:
        report = json.loads(raw_report)
    except json.JSONDecodeError as exc:
        pytest.fail(f"{REPORT_PATH} is not valid JSON: {exc}")

    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == set(EXPECTED_REPORT), (
        "report.json must contain exactly total_requests, unique_ips, and top_path"
    )
    assert type(report["total_requests"]) is int, (
        "total_requests must be a JSON integer, not a boolean"
    )
    assert type(report["unique_ips"]) is int, (
        "unique_ips must be a JSON integer, not a boolean"
    )
    assert type(report["top_path"]) is str, "top_path must be a JSON string"


def test_success_criterion_2_total_requests() -> None:
    """Success criterion 2: total_requests counts every non-empty record."""
    report = _load_report()
    assert report["total_requests"] == EXPECTED_REPORT["total_requests"]


def test_success_criterion_3_unique_ips() -> None:
    """Success criterion 3: unique_ips counts distinct first-field client IPs."""
    report = _load_report()
    assert report["unique_ips"] == EXPECTED_REPORT["unique_ips"]


def test_success_criterion_4_top_path() -> None:
    """Success criterion 4: top_path is the most frequent request target."""
    report = _load_report()
    assert report["top_path"] == EXPECTED_REPORT["top_path"]
