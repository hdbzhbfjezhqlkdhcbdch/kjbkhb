"""Validate JSON Lines and count top-level fields using the standard library."""

import argparse
from collections import Counter
import json
from pathlib import Path
import sys


def reject_constant(token):
    raise ValueError(f"{token} is not valid JSON")


def inspect(lines):
    fields = Counter()
    valid = invalid = 0

    for number, line in enumerate(lines, start=1):
        try:
            record = json.loads(line, parse_constant=reject_constant)
        except ValueError as error:
            print(f"Line {number}: {error}", file=sys.stderr)
            invalid += 1
            continue

        valid += 1
        if isinstance(record, dict):
            fields.update(record.keys())

    print(json.dumps({"valid": valid, "invalid": invalid, "fields": fields}, sort_keys=True))
    return int(invalid > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Path to a UTF-8 JSONL file, or - for standard input")
    args = parser.parse_args()

    try:
        if args.input == "-":
            return inspect(sys.stdin)
        with Path(args.input).open(encoding="utf-8") as lines:
            return inspect(lines)
    except (OSError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
