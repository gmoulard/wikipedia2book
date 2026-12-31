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
import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS = ROOT / "docs" / "books"
spec = importlib.util.spec_from_file_location("community", ROOT / "scripts" / "books" / "community.py")
community = importlib.util.module_from_spec(spec)
spec.loader.exec_module(community)
TOTALS = {
    "en": "**{n} books** generated",
    "es": "**{n} libros** en total.",
    "it": "**{n} libri** generati",
    "de": "**{n} Bücher** erzeugt",
}


class BooksTotalTest(unittest.TestCase):
    def test_portal_shows_number_of_unique_books(self):
        for language, total in TOTALS.items():
            suffix = "" if language == "en" else f".{language}"
            portal = BOOKS / ("README.md" if language == "en" else f"books.{language}.md")
            text = portal.read_text(encoding="utf-8")
            books = set()
            for theme in re.findall(r'href="([a-z]+)\.html"', text):
                page = (BOOKS / f"{theme}{suffix}.md").read_text(encoding="utf-8")
                found = re.findall(r'class="open" href="[^"]*json=([^"&]+)', page)
                self.assertEqual(len(found), page.count('class="card"'), f"{theme}{suffix}.md")
                books.update(found)
            self.assertIn(total.format(n=len(books)), text, portal.name)

    def test_french_portal_donut_is_up_to_date(self):
        page = (BOOKS / "books.fr.md").read_text(encoding="utf-8")
        found = community.library_books(BOOKS)
        self.assertIn(community.donut(found), page)
        everything = set().union(*found.values())
        self.assertEqual(sum(map(len, found.values())), len(everything))
        self.assertNotIn('class="stats"', page)
        generated = sum("json=" in link for link in everything)
        row = community.table_row("<strong>Toutes</strong>", len(everything) - generated, generated)
        self.assertIn(row, page)


if __name__ == "__main__":
    unittest.main()
