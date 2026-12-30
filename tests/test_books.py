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

import contextlib
import importlib.util
import io
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("books", ROOT / "scripts" / "books" / "books.py")
books = importlib.util.module_from_spec(spec)
spec.loader.exec_module(books)

ACTION = "TODO-1jan27-10:00-1"


def row(title, **changes):
    return {"title": title, "section": "", "missing": False, "length": 5000, "disambiguation": False, "description": "", "item": "Q1", **changes}


class BooksTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "repo"
        source = ROOT / "docs" / "books"
        target = self.root / "docs" / "books"
        for language in books.LANGUAGES:
            (target / "catalogue" / language).mkdir(parents=True)
        for page in source.glob("*.md"):
            shutil.copy(page, target / page.name)
        self.total = books.book_total(target, "fr", (target / "books.fr.md").read_text(encoding="utf-8"))
        words = " ".join(["mot"] * 185)
        self.definition = {
            "todo": ACTION,
            "theme": "history",
            "cover": "Cover photo.jpg",
            "back": "Back photo.jpg",
            "chapters": ["Alpha; Beta; Short; Missing; Section; Same", "Gamma; Dropped"],
            "extra": {"fr": {2: "Ajout"}},
            "drop": {"all": "Dropped"},
            "languages": {
                language: {
                    "title": "L'essai & <la> suite", "slug": f"essai-{language}", "subtitle": "Sous-titre", "note": "Note",
                    "chapters": ["Un", "Deux"], "about": words, "plan": "Plan", "pictures": "Photos", "limits": "Limites",
                    "poem": {"page": "Le Poème", "title": "Poème — Auteur", "start": "Premier"},
                }
                for language in books.LANGUAGES
            },
        }
        self.path = Path(folder.name) / "essai.py"
        self.path.write_text(f"BOOK = {self.definition!r}\n", encoding="utf-8")
        titles = ("Alpha", "Beta", "Short", "Section", "Same", "Gamma", "Dropped")
        found = {title: row(title) for title in titles}
        found["Same"]["title"] = "Alpha"
        found["Short"]["length"] = 10
        found["Section"]["section"] = "Histoire"
        found["Ajout"] = row("Ajout")
        self.book = books.Book(self.path, self.root)
        self.book.resolved_path.write_text(json.dumps({
            "names": {title: {language: title for language in books.LANGUAGES} for title in titles},
            "articles": {language: found for language in books.LANGUAGES},
        }), encoding="utf-8")
        original = books.Wiki.get
        self.addCleanup(setattr, books.Wiki, "get", original)
        books.Wiki.get = lambda wiki, host, **parameters: {"parse": {"text": "<h2>Titre</h2><div class='poem'><p>Premier vers<br/>Second vers</p><p>Dernier vers</p></div>"}}

    def build(self):
        with contextlib.redirect_stdout(io.StringIO()):
            books.build(self.book)

    def test_selection_keeps_real_articles_once(self):
        chapters, refused = books.select(self.book, "fr")
        self.assertEqual(chapters, [["Alpha", "Beta"], ["Gamma", "Ajout"]])
        self.assertEqual([title for title, _ in refused], ["Short", "Missing", "Section"])
        self.assertEqual(books.select(self.book, "de")[0][1], ["Gamma"])

    def test_build_writes_book_card_and_count(self):
        before = (self.root / "docs/books/history.md").read_text(encoding="utf-8").count('<div class="card">')
        self.build()
        self.build()
        page = (self.root / "docs/books/history.md").read_text(encoding="utf-8")
        self.assertEqual(page.count('<div class="card">'), before + 1)
        self.assertIn("<h4>L&#x27;essai &amp; &lt;la&gt; suite</h4>", page)
        self.assertRegex((self.root / "docs/books/README.md").read_text(encoding="utf-8"), rf'<a href="history\.html">.*?</a><p>{before + 1} ')
        portal = (self.root / "docs/books/books.fr.md").read_text(encoding="utf-8")
        self.assertIn(f"**{self.total + 1} livres**", portal)
        project = json.loads(self.book.files("fr")[0].read_text(encoding="utf-8"))["projects"][0]
        self.assertEqual([chapter["article_keys"] for chapter in project["chapters"]], [["fr:title:alpha", "fr:title:beta"], ["fr:title:gamma", "fr:title:ajout"]])
        self.assertTrue(project["conclusion"].startswith("Poème — Auteur\n\nPremier vers\nSecond vers\n\nDernier vers\n\nSource : Wikisource, "))

    def test_published_portals_match_their_theme_pages(self):
        for language in books.LANGUAGES:
            suffix = "" if language == "en" else f".{language}"
            portal = (ROOT / "docs" / "books" / ("README.md" if language == "en" else f"books.{language}.md")).read_text(encoding="utf-8")
            counts = re.findall(r'<a href="([a-z0-9-]+)\.html">.*?</a><p>(\d+) ', portal)
            self.assertGreater(len(counts), 20)
            for theme, count in counts:
                page = (ROOT / "docs" / "books" / f"{theme}{suffix}.md").read_text(encoding="utf-8")
                self.assertEqual(page.count('<div class="card">'), int(count), (language, theme))
            self.assertRegex(portal, rf"\*\*{books.book_total(ROOT / 'docs' / 'books', language, portal)} \w+\*\*")

    def test_introduction_length_is_enforced(self):
        self.book.data["languages"]["fr"]["about"] = "court"
        with self.assertRaisesRegex(SystemExit, "introduction de"):
            self.build()

    def test_page_break_in_a_poem(self):
        definition = self.book.data["languages"]["fr"]["poem"]
        books.Wiki.get = lambda wiki, host, **parameters: {"parse": {"text": "<p>Premier<br/>vers<span class='pagenum'>12</span>suite</p><p>Autre<span class='pagenum'>13</span>Strophe</p>"}}
        definition["stanzas"] = ["Strophe"]
        self.assertIn("Premier\nvers\nsuite\n\nAutre\n\nStrophe\n\nSource", books.poem(self.book, "fr"))

    def test_close_needs_the_expected_line(self):
        todo = self.root / "docs" / "todo"
        (todo / "item").mkdir(parents=True)
        sheet = todo / "item" / "TODO-1jan27-10h00-1.md"
        sheet.write_text(f"Fiche\n\n{books.PENDING} PDF complets non générés.\n", encoding="utf-8")
        (todo / "TODO.md").write_text(f"- [ ] **[{ACTION}](item/x.md)**: Livre\n", encoding="utf-8")
        (todo / "Todo-done.md").write_text("## 1. Nouvelles\n\n- [x] a\n\n## 2. Améliorations\n", encoding="utf-8")
        with self.assertRaises(SystemExit):
            books.close(self.book)
        (todo / "TODO.md").write_text(f"- [~] **[{ACTION}](item/x.md)**: Livre\nreste\n", encoding="utf-8")
        books.close(self.book)
        self.assertEqual((todo / "TODO.md").read_text(encoding="utf-8"), "reste\n")
        self.assertIn(f"- [x] a\n- [x] **{ACTION}** Livre « L'essai & <la> suite »", (todo / "Todo-done.md").read_text(encoding="utf-8"))
        self.assertIn("Constaté sur le site publié", sheet.read_text(encoding="utf-8"))
        self.assertIn("PDF complets non générés.", sheet.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
