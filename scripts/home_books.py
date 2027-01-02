#!/usr/bin/env python3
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
import datetime
import hashlib
import json
import re
import shutil
import subprocess  # nosec B404
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRANSLATIONS = ROOT / "app" / "static" / "i18n.js"
RELEASE = "home-books"
ATTEMPTS = 3
RETRY_WAIT_S = 60
MIN_BYTES = 100_000


class BookError(Exception):
    pass


def home_books():
    source = TRANSLATIONS.read_text(encoding="utf-8")
    books = {}
    for language, block in re.findall(r"\n  (\w+): \{(.*?)\n  \},", source, re.DOTALL):
        for page, photo in re.findall(r'"home\.book\dPage": "([^"]+)",\s*"home\.book\dPhoto": "([^"]+)"', block):
            books[f"{language}/{photo}"] = page
    return books


def asset_name(book):
    return book.replace("/", "-") + ".pdf"


def fingerprint(page):
    return hashlib.sha256(page.encode()).hexdigest()[:12]


def missing_books(books, published):
    return {book: page for book, page in books.items() if published.get(asset_name(book)) != fingerprint(page)}


def language_of_the_night(books, day):
    languages = sorted({book.split("/")[0] for book in books})
    return languages[day.toordinal() % len(languages)]


def books_in(books, language):
    found = {book: page for book, page in books.items() if book.split("/")[0] == language}
    if not found:
        raise SystemExit(f"Langue inconnue : {language}")
    return found


def check_pdf(path):
    size = path.stat().st_size
    with path.open("rb") as file:
        start = file.read(5)
        file.seek(max(0, size - 1024))
        end = file.read()
    if start != b"%PDF-" or b"%%EOF" not in end or size < MIN_BYTES:
        raise BookError(f"PDF incomplet ou invalide ({size} octets)")
    return size


def generate(base_url, book, page, path):
    query = urllib.parse.urlencode({"source": page, "language": book.split("/")[0]})
    request = urllib.request.Request(f"{base_url.rstrip('/')}/api/pdf/from-source?{query}", headers={"User-Agent": "Wikipedia2Book-home-books/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=3600) as response, path.open("wb") as file:  # nosec B310
            shutil.copyfileobj(response, file)
    except urllib.error.HTTPError as error:
        raise BookError(f"HTTP {error.code} : {error.read(500).decode('utf-8', 'replace')}") from error
    except OSError as error:
        raise BookError(str(error)) from error
    return check_pdf(path)


def gh(*arguments):
    return subprocess.run(["gh", *arguments], check=True, capture_output=True, text=True).stdout  # nosec


def published_assets(repository):
    release = gh("api", f"repos/{repository}/releases/tags/{RELEASE}", "--jq", ".id").strip()
    rows = gh("api", "--paginate", f"repos/{repository}/releases/{release}/assets?per_page=100", "--jq", '.[] | select(.state == "uploaded") | {name, label}')
    return {asset["name"]: asset["label"] for asset in map(json.loads, rows.splitlines())}


def publish(repository, book, page, path):
    gh("release", "upload", RELEASE, f"{path}#{fingerprint(page)}", "--clobber", "--repo", repository)


def run(base_url, repository, books, generator=generate, publisher=publish, wait=time.sleep):
    failures = []
    for index, (book, page) in enumerate(books.items(), 1):
        for attempt in range(1, ATTEMPTS + 1):
            start = time.monotonic()
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / asset_name(book)
                try:
                    size = generator(base_url, book, page, path)
                    publisher(repository, book, page, path)
                    print(f"{index}/{len(books)} {book} : {size / 1e6:.1f} Mo en {time.monotonic() - start:.0f} s", flush=True)
                    break
                except (BookError, subprocess.CalledProcessError) as error:
                    detail = getattr(error, "stderr", None) or error
                    print(f"{index}/{len(books)} {book} : essai {attempt} en échec, {detail}", flush=True)
            if attempt < ATTEMPTS:
                wait(RETRY_WAIT_S)
        else:
            failures.append(book)
    return failures


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--repository", required=True)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--all", action="store_true")
    choice.add_argument("--language", help="code de langue, ou « tonight » pour la langue de la nuit")
    parser.add_argument("--list", action="store_true")
    arguments = parser.parse_args()
    books = home_books()
    if arguments.language:
        tonight = language_of_the_night(books, datetime.datetime.now(datetime.UTC).date())
        books = books_in(books, tonight if arguments.language == "tonight" else arguments.language)
    elif not arguments.all:
        books = missing_books(books, published_assets(arguments.repository))
    if arguments.list:
        print(len(books))
        return 0
    failures = run(arguments.base_url, arguments.repository, books)
    if failures:
        print(f"::error::Livres non publiés : {', '.join(failures)}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
