#!/usr/bin/env python3
"""Merge multiple city indicator CSVs by key columns."""

import argparse
import csv
from pathlib import Path


def read_rows(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def key_for(row, keys):
    return tuple((row.get(key) or "").strip() for key in keys)


def main():
    parser = argparse.ArgumentParser(description="Merge city-level indicator CSV files.")
    parser.add_argument("--keys", required=True, help="Comma-separated key columns, e.g. city,state,country")
    parser.add_argument("--output", required=True, help="Output CSV path")
    parser.add_argument("inputs", nargs="+", help="Input CSV files")
    args = parser.parse_args()

    keys = [key.strip() for key in args.keys.split(",") if key.strip()]
    merged = {}
    fieldnames = list(keys)

    for input_path in args.inputs:
        rows = read_rows(input_path)
        for row in rows:
            row_key = key_for(row, keys)
            if row_key not in merged:
                merged[row_key] = {key: value for key, value in zip(keys, row_key)}
            for column, value in row.items():
                if column in keys:
                    continue
                if column not in fieldnames:
                    fieldnames.append(column)
                if value not in (None, ""):
                    merged[row_key][column] = value

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for row_key in sorted(merged):
            writer.writerow(merged[row_key])


if __name__ == "__main__":
    main()

