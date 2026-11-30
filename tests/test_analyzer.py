from src.analyzer import build_stats, error_rate, filter_by_status
from src.cli import load_records

RECORDS, SKIPPED = load_records("data/sample.log")


def test_counts_and_skipped():
    assert len(RECORDS) == 6
    assert SKIPPED == 2


def test_top_ip_and_path():
    stats = build_stats(RECORDS)
    assert stats["top_ips"][0] == ("192.168.1.10", 3)
    assert stats["top_paths"][0] == ("/index.html", 3)


def test_status_classes():
    assert build_stats(RECORDS)["status_classes"] == {"2xx": 3, "3xx": 1, "4xx": 1, "5xx": 1}


def test_error_rate():
    assert round(error_rate(RECORDS), 1) == 33.3


def test_error_rate_empty_list():
    assert error_rate([]) == 0.0


def test_filter_by_status():
    only_404 = filter_by_status(RECORDS, 404)
    assert len(only_404) == 1 and only_404[0]["path"] == "/missing.html"
