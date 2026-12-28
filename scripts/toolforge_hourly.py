# This file is part of Wikipedia2Book
# <https://github.com/gmoulard/wikipedia2book>.
# Copyright (c) 2026 Guillaume Moulard.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published
# by the Free Software Foundation, version 3.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import argparse
import csv
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

FIELDS = ["hour", "pod", "hits"]
DELIMITER = ";"
KEEP = timedelta(days=7)
LINE = re.compile(r"^(wikipedia2book-[A-Za-z0-9-]+);(\d{4}-\d{2}-\d{2}T\d{2});(\d+)$")
MCP_FIELDS = ["hour", "pod", "tool", "calls"]
MCP_LINE = re.compile(r"^(wikipedia2book-[A-Za-z0-9-]+);(\d{4}-\d{2}-\d{2}T\d{2});([a-z_]{1,64});(\d+)$")
MCP_LINK = "pdf_link_opened"
GENERATION_FIELDS = ["hour", "pod", "status", "generations"]
GENERATION_LINE = re.compile(r"^(wikipedia2book-[A-Za-z0-9-]+);(\d{4}-\d{2}-\d{2}T\d{2});(done|error|aborted);(\d+)$")
LANGUAGE_FIELDS = ["hour", "pod", "language", "pages"]
LANGUAGE_LINE = re.compile(r"^(wikipedia2book-[A-Za-z0-9-]+);(\d{4}-\d{2}-\d{2}T\d{2});([a-z0-9-]{2,12});(\d+)$")
LANGUAGE_KEEP = timedelta(days=63)
INTERFACE_FIELDS = ["hour", "pod", "language", "generations", "pages"]
SOURCE_FIELDS = ["hour", "pod", "project", "language", "urls", "pages"]
SOURCE_LINE = re.compile(r"^(wikipedia2book-[A-Za-z0-9-]+);(\d{4}-\d{2}-\d{2}T\d{2});(wikipedia|wikisource|wikibooks|wikivoyage|wikiversity|wikiquote|wiktionary|wikinews|commons|web|file);([a-z0-9-]{2,12}|-);(\d+);(\d+)$")
BOOK_FIELDS = ["hour", "pod", "book", "pages", "articles", "documents", "chapters", "format", "orientation", "features", "twin_s"]
BOOK_LINE = re.compile(
    r"^(wikipedia2book-[A-Za-z0-9-]+);(\d{4}-\d{2}-\d{2}T\d{2});([0-9A-Za-z-]{3,40});(\d+);(\d+);(\d+);(\d+|-);([A-Za-z0-9]{1,10}|-);(portrait|landscape|-);([a-z_]+(?:\+[a-z_]+)*|\?);(\d+|-)$"
)
INTERFACE_LINE = re.compile(r"^(wikipedia2book-[A-Za-z0-9-]+);(\d{4}-\d{2}-\d{2}T\d{2});([a-z]{2,3}(?:-[a-z]+)?);(\d+);(\d+)$")


def _section(text, name, pattern):
    lines = [line.strip() for line in text.splitlines()]
    begin, end = f"BEGIN-{name}", f"END-{name}"
    if begin not in lines or end not in lines:
        raise ValueError(f"relevé incomplet : marqueurs {begin}/{end} absents")
    matches = []
    for line in filter(None, lines[lines.index(begin) + 1:lines.index(end)]):
        match = pattern.match(line)
        if not match:
            raise ValueError(f"ligne inattendue dans le relevé : {line[:200]!r}")
        datetime.strptime(match.group(2), "%Y-%m-%dT%H")
        matches.append(match.groups())
    return matches


def parse(text):
    return {(hour, pod): int(hits) for pod, hour, hits in _section(text, "HOURLY", LINE)}


def parse_generations(text):
    return {(hour, pod, status): int(count) for pod, hour, status, count in _section(text, "GENERATIONS", GENERATION_LINE)}


def parse_mcp(text):
    return {(hour, pod, tool): int(calls) for pod, hour, tool, calls in _section(text, "MCP", MCP_LINE)}


def read_mcp(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {(row["hour"], row["pod"], row["tool"]): int(row["calls"]) for row in csv.DictReader(handle, delimiter=DELIMITER)}


def write_mcp(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(MCP_FIELDS)
        for (hour, pod, tool), calls in sorted(rows.items()):
            writer.writerow([hour, pod, tool, calls])


def parse_languages(text):
    return {(hour, pod, language): int(pages) for pod, hour, language, pages in _section(text, "LANGUAGES", LANGUAGE_LINE)}


def read_languages(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {(row["hour"], row["pod"], row["language"]): int(row["pages"]) for row in csv.DictReader(handle, delimiter=DELIMITER)}


def merge_languages(rows, captured, now):
    merged = dict(rows)
    for key, pages in captured.items():
        merged[key] = max(merged.get(key, 0), pages)
    oldest = (now - LANGUAGE_KEEP).strftime("%Y-%m-%dT%H")
    return {key: pages for key, pages in merged.items() if key[0] >= oldest}


def write_languages(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(LANGUAGE_FIELDS)
        for (hour, pod, language), pages in sorted(rows.items()):
            writer.writerow([hour, pod, language, pages])


def parse_interfaces(text):
    return {(hour, pod, language): (int(generations), int(pages)) for pod, hour, language, generations, pages in _section(text, "INTERFACES", INTERFACE_LINE)}


def read_interfaces(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {(row["hour"], row["pod"], row["language"]): (int(row["generations"]), int(row["pages"])) for row in csv.DictReader(handle, delimiter=DELIMITER)}


def merge_counts(rows, captured, now):
    merged = dict(rows)
    for key, (generations, pages) in captured.items():
        old_generations, old_pages = merged.get(key, (0, 0))
        merged[key] = (max(old_generations, generations), max(old_pages, pages))
    oldest = (now - LANGUAGE_KEEP).strftime("%Y-%m-%dT%H")
    return {key: value for key, value in merged.items() if key[0] >= oldest}


def write_interfaces(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(INTERFACE_FIELDS)
        for (hour, pod, language), (generations, pages) in sorted(rows.items()):
            writer.writerow([hour, pod, language, generations, pages])


def parse_sources(text):
    return {(hour, pod, project, language): (int(urls), int(pages)) for pod, hour, project, language, urls, pages in _section(text, "SOURCES", SOURCE_LINE)}


def read_sources(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {(row["hour"], row["pod"], row["project"], row["language"]): (int(row["urls"]), int(row["pages"])) for row in csv.DictReader(handle, delimiter=DELIMITER)}


def write_sources(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(SOURCE_FIELDS)
        for (hour, pod, project, language), (urls, pages) in sorted(rows.items()):
            writer.writerow([hour, pod, project, language, urls, pages])


def parse_books(text):
    return {book: dict(zip(BOOK_FIELDS, (hour, pod, book, *rest))) for pod, hour, book, *rest in _section(text, "BOOKS", BOOK_LINE)}


def read_books(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {row["book"]: {field: row.get(field) or "-" for field in BOOK_FIELDS} for row in csv.DictReader(handle, delimiter=DELIMITER)}


def merge_books(rows, captured):
    merged = dict(rows)
    for book, row in captured.items():
        if row["features"] == "?" and book in merged:
            row = {**row, "features": merged[book]["features"]}
        if row["twin_s"] == "-" and book in merged:
            row = {**row, "twin_s": merged[book]["twin_s"]}
        merged[book] = row
    return merged


def write_books(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(BOOK_FIELDS)
        for row in sorted(rows.values(), key=lambda row: (row["hour"], row["book"])):
            writer.writerow([row[field] for field in BOOK_FIELDS])


def read_rows(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {(row["hour"], row["pod"]): int(row["hits"]) for row in csv.DictReader(handle, delimiter=DELIMITER)}


def merge(rows, captured, now):
    merged = dict(rows)
    for key, hits in captured.items():
        merged[key] = max(merged.get(key, 0), hits)
    oldest = (now - KEEP).strftime("%Y-%m-%dT%H")
    return {key: hits for key, hits in merged.items() if key[0] >= oldest}


def read_generations(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {(row["hour"], row["pod"], row["status"]): int(row["generations"]) for row in csv.DictReader(handle, delimiter=DELIMITER)}


def merge_max(rows, captured):
    merged = dict(rows)
    for key, count in captured.items():
        merged[key] = max(merged.get(key, 0), count)
    return merged


def write_generations(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(GENERATION_FIELDS)
        for (hour, pod, status), count in sorted(rows.items()):
            writer.writerow([hour, pod, status, count])


def write_rows(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(FIELDS)
        for (hour, pod), hits in sorted(rows.items()):
            writer.writerow([hour, pod, hits])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--generations", type=Path)
    parser.add_argument("--languages", type=Path)
    parser.add_argument("--interfaces", type=Path)
    parser.add_argument("--sources", type=Path)
    parser.add_argument("--books", type=Path)
    parser.add_argument("--mcp", type=Path)
    args = parser.parse_args()
    try:
        text = args.capture.read_text(encoding="utf-8")
        captured = parse(text)
        generations = parse_generations(text) if args.generations else {}
        rows = merge(read_rows(args.csv), captured, datetime.now(timezone.utc))
        write_rows(args.csv, rows)
        if args.generations:
            write_generations(args.generations, merge_max(read_generations(args.generations), generations))
        if args.languages:
            write_languages(args.languages, merge_languages(read_languages(args.languages), parse_languages(text), datetime.now(timezone.utc)))
        if args.mcp:
            write_mcp(args.mcp, merge_max(read_mcp(args.mcp), parse_mcp(text)))
        if args.books:
            write_books(args.books, merge_books(read_books(args.books), parse_books(text)))
        if args.sources:
            write_sources(args.sources, merge_counts(read_sources(args.sources), parse_sources(text), datetime.now(timezone.utc)))
        if args.interfaces:
            write_interfaces(args.interfaces, merge_counts(read_interfaces(args.interfaces), parse_interfaces(text), datetime.now(timezone.utc)))
    except (OSError, ValueError, KeyError) as error:
        print(f"Erreur relevé horaire : {error}", file=sys.stderr)
        return 1
    print(f"{args.csv} : {len(captured)} heure(s) relevée(s), {len(rows)} ligne(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
