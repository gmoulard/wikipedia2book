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
import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "books"))
import books

BOOKS = ROOT / "docs" / "books"
WORDS = {
    "en": ("article", "articles", "volume", "volumes"),
    "fr": ("article", "articles", "volume", "volumes"),
    "es": ("artículo", "artículos", "volumen", "volúmenes"),
    "it": ("articolo", "articoli", "volume", "volumi"),
    "de": ("Artikel", "Artikel", "Band", "Bände"),
}


def articles(path):
    return sum(len(project["main_articles"]) for project in json.loads(path.read_text(encoding="utf-8"))["projects"])


class BookCardCountsTest(unittest.TestCase):
    def test_every_card_shows_the_counts_of_its_book(self):
        counts = {}
        for page in BOOKS.glob("*.md"):
            language = page.stem.split(".")[1] if "." in page.stem else "en"
            for card in page.read_text(encoding="utf-8").split("\n"):
                found = re.search(r'class="open" href="[^"]*json=([^"&]+)', card)
                if not found:
                    continue
                whole = BOOKS / unquote(found[1]).split("/books/", 1)[1]
                if whole not in counts:
                    volumes = []
                    if whole.stem.endswith("-complet"):
                        name = re.escape(whole.stem.removesuffix("-complet")) + r"-(tome-)?\d+\.json"
                        volumes = [f for f in whole.parent.iterdir() if re.fullmatch(name, f.name)]
                    total = articles(whole)
                    if volumes:
                        self.assertEqual(sum(map(articles, volumes)), total, whole.name)
                    counts[whole] = total, len(volumes) or 1
                total, number = counts[whole]
                if language in WORDS:
                    one, many, volume, several = WORDS[language]
                    line = f"{total} {many if total > 1 else one} · {number} {several if number > 1 else volume}"
                else:
                    line = re.sub("<.*?>", "", books.count_line(language, total, number))
                self.assertEqual(re.findall(r'<p class="note count">(.*?)</p>', card), [line], f"{page.name}: {whole.name}")
        self.assertTrue(counts)


if __name__ == "__main__":
    unittest.main()
