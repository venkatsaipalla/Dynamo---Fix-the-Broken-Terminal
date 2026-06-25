import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
ACCESS_LOG = Path("/app/access.log")


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON with required keys."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"
    expected_keys = {"total_requests", "unique_ips", "top_path"}
    assert set(data) == expected_keys, f"report.json keys must be exactly {expected_keys}"


def test_total_requests():
    """Criterion 2: total_requests equals the count of non-empty lines in /app/access.log."""
    report = json.loads(REPORT_PATH.read_text())
    log_lines = [line for line in ACCESS_LOG.read_text().splitlines() if line.strip()]
    assert report["total_requests"] == len(log_lines), (
        f"expected total_requests={len(log_lines)}, got {report['total_requests']}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    report = json.loads(REPORT_PATH.read_text())
    ips = {line.split()[0] for line in ACCESS_LOG.read_text().splitlines() if line.strip()}
    assert report["unique_ips"] == len(ips), (
        f"expected unique_ips={len(ips)}, got {report['unique_ips']}"
    )


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    report = json.loads(REPORT_PATH.read_text())
    paths = Counter()
    for line in ACCESS_LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1
    expected = paths.most_common(1)[0][0]
    assert report["top_path"] == expected, (
        f"expected top_path={expected!r}, got {report['top_path']!r}"
    )
