#!/usr/bin/env python3
"""Inspect a URL or local tabular file for city-data research."""

import argparse
import csv
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


class LinkAndTableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.tables = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "table":
            self.tables += 1


def read_bytes(source):
    if re.match(r"^https?://", source):
        request = urllib.request.Request(source, headers={"User-Agent": "city-data-research/1.0"})
        with urllib.request.urlopen(request, timeout=30) as response:
            content_type = response.headers.get("content-type", "")
            return response.read(), content_type
    path = Path(source)
    return path.read_bytes(), ""


def decode_sample(data):
    for encoding in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            return data.decode(encoding), encoding
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace"), "utf-8-replace"


def inspect_csv(text):
    sample = text[:8192]
    try:
        dialect = csv.Sniffer().sniff(sample)
    except csv.Error:
        dialect = csv.excel
    reader = csv.reader(text.splitlines(), dialect)
    rows = []
    for row in reader:
        rows.append(row)
        if len(rows) >= 6:
            break
    return dialect.delimiter, rows


def main():
    parser = argparse.ArgumentParser(description="Inspect URL or local data source.")
    parser.add_argument("source", help="URL or local file path")
    args = parser.parse_args()

    data, content_type = read_bytes(args.source)
    text, encoding = decode_sample(data[:200000])
    stripped = text.lstrip()

    print(f"bytes: {len(data)}")
    print(f"encoding_guess: {encoding}")
    if content_type:
        print(f"content_type: {content_type}")

    if stripped.startswith("{") or stripped.startswith("["):
        parsed = json.loads(text)
        print(f"format: json")
        print(f"top_level_type: {type(parsed).__name__}")
        if isinstance(parsed, dict):
            print(f"keys: {', '.join(list(parsed.keys())[:30])}")
        elif isinstance(parsed, list):
            print(f"items: {len(parsed)}")
            if parsed and isinstance(parsed[0], dict):
                print(f"first_item_keys: {', '.join(list(parsed[0].keys())[:30])}")
        return

    if "<html" in stripped[:1000].lower() or "<table" in stripped[:10000].lower():
        html_parser = LinkAndTableParser()
        html_parser.feed(text)
        print("format: html")
        print(f"tables: {html_parser.tables}")
        print("links:")
        for link in html_parser.links[:40]:
            print(f"- {link}")
        return

    delimiter, rows = inspect_csv(text)
    print("format: delimited_text_or_plain_text")
    print(f"delimiter_guess: {repr(delimiter)}")
    print("sample_rows:")
    for row in rows:
        print(row)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)

