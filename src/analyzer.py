"""analyzer.py - turn parsed records into statistics. No printing here."""

from collections import Counter


def total_requests(records: list) -> int:
    return len(records)


def top_ips(records: list, n: int = 5) -> list:
    return Counter(r["ip"] for r in records).most_common(n)


def top_paths(records: list, n: int = 5) -> list:
    return Counter(r["path"] for r in records).most_common(n)


def status_classes(records: list) -> dict:
    """Count requests per class: {'2xx': 3, '3xx': 1, ...}"""
    counts = Counter(f"{r['status'] // 100}xx" for r in records)
    return {cls: counts.get(cls, 0) for cls in ("2xx", "3xx", "4xx", "5xx")}


def error_rate(records: list) -> float:
    """Percentage of requests with status 400 or above."""
    if not records:
        return 0.0
    errors = sum(1 for r in records if r["status"] >= 400)
    return errors / len(records) * 100


def filter_by_status(records: list, status: int) -> list:
    return [r for r in records if r["status"] == status]


def build_stats(records: list, n: int = 5) -> dict:
    return {
        "total": total_requests(records),
        "top_ips": top_ips(records, n),
        "top_paths": top_paths(records, n),
        "status_classes": status_classes(records),
        "error_rate": error_rate(records),
    }
