"""Offline command-line interface for validation and JSONL conversion."""
import argparse
import csv
import json
import sys
from pathlib import Path
from .validator import validate

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="UTF-8 CSV file")
    parser.add_argument("--expected", type=int, default=300)
    parser.add_argument("--export", type=Path, help="Write a new JSONL file only after validation")
    args = parser.parse_args(argv)
    try:
        rows, report = validate(args.source, args.expected)
        if report["valid"] and args.export:
            with args.export.open("x", encoding="utf-8") as handle:
                for row in rows:
                    handle.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["valid"] else 1
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(json.dumps({"valid": False, "errors": [str(error)]}, ensure_ascii=False))
        return 1

if __name__ == "__main__":
    sys.exit(main())
