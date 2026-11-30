"""parser.py - turn one raw log line into a dictionary."""

import re
from typing import Optional

# Common Log Format, e.g.:
# 192.168.1.10 - - [10/Oct/2026:13:55:36 +0530] "GET /index.html HTTP/1.1" 200 2326
LOG_PATTERN = re.compile(
    r"^(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) \S+ \S+ "
    r"\[(?P<timestamp>[^\]]+)\] "
    r'"(?P<method>[A-Z]+) (?P<path>\S+) [^"]*" '
    r"(?P<status>\d{3}) (?P<size>\d+|-)$"
)


def parse_line(line: str) -> Optional[dict]:
    """Parse one log line. Return a dict, or None if the line is malformed."""
    match = LOG_PATTERN.match(line.strip())
    if match is None:
        return None

    record = match.groupdict()
    record["status"] = int(record["status"])
    # Servers write "-" when no body was sent
    record["size"] = 0 if record["size"] == "-" else int(record["size"])
    return record
