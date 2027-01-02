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
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS = ROOT / "docs" / "books"
spec = importlib.util.spec_from_file_location("community", ROOT / "scripts" / "books" / "community.py")
community = importlib.util.module_from_spec(spec)
spec.loader.exec_module(community)
sys.path.insert(0, str(ROOT / "scripts"))
import toolviews_chart
TOTALS = {
    "en": "**{n} books** generated",
    "es": "**{n} libros** generados",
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

    def test_library_chart_counts_each_book_once_and_left_the_portals(self):
        found = community.library_books(BOOKS)
        everything = set().union(*found.values())
        self.assertEqual(sum(map(len, found.values())), len(everything))
        generated = sum("json=" in link for link in everything)
        row = community.table_row("<strong>All</strong>", len(everything) - generated, generated)
        self.assertIn(row, community.donut(found))
        self.assertNotIn('class="donut"', (BOOKS / "books.fr.md").read_text(encoding="utf-8"))
        build = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, library=found)
        self.assertIn("## 6. Library", build)
        self.assertIn(row, build)


if __name__ == "__main__":
    unittest.main()
