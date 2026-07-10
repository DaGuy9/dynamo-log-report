"""Verifier for dynamo/log-report.

Exactly one test per numbered success criterion in instruction.md, in the
same order — no missing and no extra checks.

Ground-truth values are hard-coded from the access.log baked into the agent
image (6 non-empty lines; 3 distinct IPs: 192.168.0.1, 192.168.0.2, 10.0.0.5;
/index.html is the most frequent path with 3 hits vs 2 and 1). Hard-coding
means the verifier never re-reads /app/access.log, so an agent that edits or
truncates the log cannot change what the verifier expects.
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    report = _load_report()  # raises if not valid JSON
    assert isinstance(report, dict), (
        f"expected a JSON object at top level, got {type(report).__name__}"
    )


def test_report_has_exactly_the_three_required_keys():
    """Criterion 2: exactly the keys total_requests, unique_ips, top_path."""
    report = _load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"wrong key set: {sorted(report.keys())}"
    )


def test_total_requests_value():
    """Criterion 3: total_requests is a JSON integer equal to the number of non-empty log lines (6)."""
    value = _load_report()["total_requests"]
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"total_requests must be a JSON integer, got {type(value).__name__}"
    )
    assert value == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests = {value!r}, expected {EXPECTED_TOTAL_REQUESTS}"
    )


def test_unique_ips_value():
    """Criterion 4: unique_ips is a JSON integer equal to the number of distinct client IPs (3)."""
    value = _load_report()["unique_ips"]
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"unique_ips must be a JSON integer, got {type(value).__name__}"
    )
    assert value == EXPECTED_UNIQUE_IPS, (
        f"unique_ips = {value!r}, expected {EXPECTED_UNIQUE_IPS}"
    )


def test_top_path_value():
    """Criterion 5: top_path is a JSON string equal to the most frequently requested path (/index.html)."""
    value = _load_report()["top_path"]
    assert isinstance(value, str), (
        f"top_path must be a JSON string, got {type(value).__name__}"
    )
    assert value == EXPECTED_TOP_PATH, (
        f"top_path = {value!r}, expected {EXPECTED_TOP_PATH!r}"
    )
