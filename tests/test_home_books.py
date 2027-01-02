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

import datetime
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("home_books", ROOT / "scripts" / "home_books.py")
home_books = importlib.util.module_from_spec(spec)
spec.loader.exec_module(home_books)


class HomeBooksTest(unittest.TestCase):
    def test_three_books_in_twenty_languages_with_their_own_file(self):
        books = home_books.home_books()
        self.assertEqual(len(books), 60)
        self.assertEqual(len({home_books.asset_name(book) for book in books}), 60)
        self.assertEqual(home_books.asset_name("fr/space"), "fr-space.pdf")
        self.assertTrue(books["fr/space"].startswith("https://fr.wikipedia.org/wiki/"))

    def test_only_new_or_changed_books_are_generated(self):
        books = {"fr/space": "https://fr/a", "en/space": "https://en/b", "de/cell": "https://de/c"}
        published = {"fr-space.pdf": home_books.fingerprint("https://fr/a"), "en-space.pdf": "old"}
        changed = {book: page for book, page in books.items() if book != "fr/space"}
        self.assertEqual(home_books.missing_books(books, published), changed)

    def test_one_language_each_night_and_all_of_them_in_twenty_nights(self):
        books = home_books.home_books()
        start = datetime.date(2027, 12, 20)
        nights = [home_books.language_of_the_night(books, start + datetime.timedelta(days=day)) for day in range(40)]
        self.assertEqual(len(set(nights[:20])), 20)
        self.assertEqual(nights[:20], nights[20:])
        for language in nights[:20]:
            self.assertEqual({book.split("/")[0] for book in home_books.books_in(books, language)}, {language})
            self.assertEqual(len(home_books.books_in(books, language)), 3)
        self.assertRaises(SystemExit, home_books.books_in, books, "xx")

    def test_the_book_is_generated_from_its_wiki_page(self):
        requests = []

        def urlopen(request, timeout):
            requests.append(request.full_url)
            return io.BytesIO(b"%PDF-1.7 " + b"x" * 2000 + b"%%EOF\n")

        with tempfile.TemporaryDirectory() as directory, patch.object(home_books, "MIN_BYTES", 10), patch.object(home_books.urllib.request, "urlopen", urlopen):
            home_books.generate("http://test/", "fr/space", "https://fr.wikipedia.org/wiki/A%20B", Path(directory) / "book.pdf")
        self.assertEqual(requests, ["http://test/api/pdf/from-source?source=https%3A%2F%2Ffr.wikipedia.org%2Fwiki%2FA%2520B&language=fr"])

    def test_an_incomplete_pdf_is_refused(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(home_books, "MIN_BYTES", 10):
            path = Path(directory) / "book.pdf"
            for content, valid in ((b"%PDF-1.7 " + b"x" * 2000 + b"%%EOF\n", True), (b"%PDF-1.7 " + b"x" * 2000, False), (b"<html>%%EOF and more", False), (b"", False)):
                with self.subTest(content=content[:12]):
                    path.write_bytes(content)
                    if valid:
                        self.assertEqual(home_books.check_pdf(path), len(content))
                    else:
                        self.assertRaises(home_books.BookError, home_books.check_pdf, path)

    def test_a_failed_book_is_tried_again_and_does_not_stop_the_others(self):
        calls, published, waits = [], [], []

        def generator(base_url, book, page, path):
            calls.append(book)
            if book == "a/lost" or calls == ["a/once"]:
                raise home_books.BookError("panne")
            path.write_bytes(b"pdf")
            return 3

        failures = home_books.run("http://test", "owner/repo", {"a/once": "1", "a/lost": "2", "a/good": "3"}, generator, lambda repository, book, page, path: published.append(path.name), waits.append)
        self.assertEqual(failures, ["a/lost"])
        self.assertEqual(published, ["a-once.pdf", "a-good.pdf"])
        self.assertEqual(calls, ["a/once"] * 2 + ["a/lost"] * 3 + ["a/good"])
        self.assertEqual(len(waits), 3)


if __name__ == "__main__":
    unittest.main()
