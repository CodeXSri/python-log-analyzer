"""cli.py - command-line entry point.

Run with: python -m src.cli data/sample.log
"""

import argparse
import sys

from src.analyzer import build_stats, filter_by_status
from src.parser import parse_line
from src.report import format_report


def load_records(path: str):
    """Read the file line by line. Return (records, skipped_count)."""
    records, skipped = [], 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:  # lazy: never loads the whole file into memory
            record = parse_line(line)
            if record is None:
                skipped += 1
            else:
                records.append(record)
    return records, skipped


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Analyze a web server access log.")
    p.add_argument("logfile", help="path to the access log")
    p.add_argument("--top", type=int, default=5, help="entries in top lists (default 5)")
    p.add_argument("--status", type=int, help="only include this status code, e.g. 404")
    p.add_argument("--output", help="also save the report to this file")
    return p


def main(argv=None) -> int:
    args = build_arg_parser().parse_args(argv)

    try:
        records, skipped = load_records(args.logfile)
    except FileNotFoundError:
        print(f"Error: file not found: {args.logfile}", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"Error: cannot read {args.logfile}: {e}", file=sys.stderr)
        return 1

    if args.status is not None:
        records = filter_by_status(records, args.status)

    report = format_report(build_stats(records, args.top), skipped)
    print(report)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
