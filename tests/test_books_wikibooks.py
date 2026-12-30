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
import html
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("books", ROOT / "scripts" / "books" / "books.py")
books = importlib.util.module_from_spec(spec)
spec.loader.exec_module(books)


class BookCardWikibooksTest(unittest.TestCase):
    def test_cards_link_exactly_the_listed_wikibooks(self):
        listed = json.loads(books.WIKIBOOKS.read_text(encoding="utf-8"))
        seen = set()
        for page in (ROOT / "docs" / "books").glob("*.md"):
            language = page.stem.split(".")[1] if "." in page.stem else "en"
            for card in page.read_text(encoding="utf-8").split("\n"):
                if '<p class="actions">' not in card or not card.startswith('<div class="card">'):
                    continue
                title = html.unescape(re.search(r"<h4>(.*?)</h4>", card)[1])
                line = books.wikibook_line(language, title)
                self.assertEqual(re.findall(r'<p class="note wikibook">.*?</p>', card), [line] if line else [], f"{page.name}: {title}")
                if line:
                    seen.add((language, title))
        self.assertEqual({(language, title) for language, found in listed.items() for title in found} - seen, set())


if __name__ == "__main__":
    unittest.main()
