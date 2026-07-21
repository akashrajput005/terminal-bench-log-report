import json
from pathlib import Path


def test_total_requests():
    """Criterion 1: total_requests is the total number of non-empty access log entries in /app/access.log."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "/app/report.json does not exist"
    with open(report_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected total_requests=6, got {data.get('total_requests')}"


def test_unique_ips():
    """Criterion 2: unique_ips is the number of distinct client IP addresses found in /app/access.log."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "/app/report.json does not exist"
    with open(report_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"Expected unique_ips=3, got {data.get('unique_ips')}"


def test_top_path():
    """Criterion 3: top_path is the URL path with the highest number of requests in /app/access.log."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "/app/report.json does not exist"
    with open(report_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"Expected top_path='/index.html', got {data.get('top_path')}"
