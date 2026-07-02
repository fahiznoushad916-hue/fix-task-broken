import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"

    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_exists():
    """Verify that the report file is created."""
    assert REPORT_PATH.exists()


def test_report_is_valid_json():
    """Verify that the report contains valid JSON."""
    load_report()


def test_required_fields_present():
    """Verify that all required fields are present."""
    report = load_report()

    assert "total_requests" in report
    assert "unique_clients" in report
    assert "top_pages" in report


def test_field_types():
    """Verify that required fields have the expected types."""
    report = load_report()

    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_clients"], int)
    assert isinstance(report["top_pages"], list)


def test_non_negative_counts():
    """Verify that numeric counts are non-negative."""
    report = load_report()

    assert report["total_requests"] >= 0
    assert report["unique_clients"] >= 0

