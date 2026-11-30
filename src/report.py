"""report.py - turn statistics into readable text."""


def _section(title: str, rows: list) -> list:
    lines = ["", title, "-" * len(title)]
    if not rows:
        lines.append("  (none)")
        return lines
    width = max(len(str(label)) for label, _ in rows)
    lines += [f"  {str(label):<{width}}  {count}" for label, count in rows]
    return lines


def format_report(stats: dict, skipped: int) -> str:
    lines = [
        "LOGLENS REPORT",
        "==============",
        f"Total requests : {stats['total']}",
        f"Skipped lines  : {skipped}",
        f"Error rate     : {stats['error_rate']:.1f}%",
    ]
    lines += _section("Top IPs", stats["top_ips"])
    lines += _section("Top paths", stats["top_paths"])
    lines += _section("Status classes", list(stats["status_classes"].items()))
    return "\n".join(lines)
