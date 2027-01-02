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
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("community", ROOT / "scripts" / "books" / "community.py")
community = importlib.util.module_from_spec(spec)
spec.loader.exec_module(community)
FRENCH = ROOT / "docs" / "books"


class ContributorBooksTest(unittest.TestCase):
    def test_portal_and_theme_pages_show_every_contributor_book(self):
        books = community.contributor_books()
        portal = (FRENCH / "books.fr.md").read_text(encoding="utf-8")
        self.assertIn(f"**{community.counted('fr', 'books', len(books))}** de contributeurs", portal)
        for book in books:
            card = community.card(book)
            page = (FRENCH / f"{book['theme']}.fr.md").read_text(encoding="utf-8")
            self.assertNotIn(card, portal, book["title"])
            self.assertIn(card, page, book["title"])
            if '<div class="grid">' in page:
                self.assertLess(page.index(card), page.index('<div class="grid">'), book["title"])

    def test_generator_leaves_the_portal_without_a_row_of_books(self):
        portal = (FRENCH / "books.fr.md").read_text(encoding="utf-8")
        self.assertNotIn('class="card contrib"', portal)
        self.assertEqual(community.portal_page(portal, community.contributor_books(), {}), portal)

    def test_contributor_cards_show_an_escaped_subtitle_and_note(self):
        for book in community.contributor_books():
            self.assertTrue(book["subtitle"] and book["note"], book["title"])
        hostile = dict(community.contributor_books()[0], subtitle="<b>{{ a }}", note="{% b %}")
        card = community.card(hostile)
        self.assertIn('<p class="sub">&lt;b&gt;&#123;&#123; a }}</p><p class="note">&#123;% b %}</p>', card)

    def test_no_source_page_is_listed_twice(self):
        addresses = [unquote(book["url"]).replace("_", " ").casefold() for book in community.contributor_books()]
        self.assertEqual(len(set(addresses)), len(addresses))

    def test_source_pages_are_on_french_wikipedia_or_wikibooks(self):
        for book in community.contributor_books():
            self.assertRegex(book["url"], r"^https://fr\.(wikipedia|wikibooks)\.org/wiki/.", book["title"])

    def test_only_the_first_books_have_fewer_than_15_pages(self):
        short = [book["title"] for book in community.contributor_books() if book["count"] < 15]
        self.assertLessEqual(len(short), 17, short)

    def test_contributor_cards_only_open_and_credit_the_source_page(self):
        for book in community.contributor_books():
            card = community.card(book)
            links = re.findall(r'href="([^"]*)"', card)
            self.assertEqual(len(links), 3, book["title"])
            self.assertEqual(unquote(links[0].split("?source=", 1)[1]), book["url"])
            self.assertIn(book["url"], links)
            self.assertIn(f"<h4>{html.escape(book['title'])}</h4>", card)
            self.assertNotRegex(card, r"yaml|json")

    def test_every_french_card_has_one_badge(self):
        for path in FRENCH.glob("*.fr.md"):
            for row in path.read_text(encoding="utf-8").split("\n"):
                if row.startswith('<div class="card') and '<p class="actions">' in row:
                    self.assertEqual(row.count('<span class="badge '), 1, path.name)

    def test_a_theme_tile_is_shown_only_when_its_page_has_a_book(self):
        for name, suffix in community.PORTALS:
            if not (FRENCH / name).exists():
                continue
            portal = (FRENCH / name).read_text(encoding="utf-8")
            tiles = re.findall(r'<div class="card"([^>]*)><a href="([a-z0-9-]+)\.html">', portal)
            self.assertTrue(tiles, name)
            for attributes, theme in tiles:
                page = (FRENCH / f"{theme}{suffix}.md").read_text(encoding="utf-8")
                self.assertEqual("display:none" not in attributes, '<div class="card' in page, f"{name}: {theme}")

    def test_a_hidden_tile_comes_back_with_a_book(self):
        hidden = '<div class="card" style="display:none"><a href="history.html">'
        self.assertEqual(
            community.theme_tiles(FRENCH, hidden, ".fr"), '<div class="card"><a href="history.html">'
        )

    def test_pages_are_up_to_date(self):
        for path in FRENCH.glob("*.fr.md"):
            if path.name in ("books.fr.md", "prompts.fr.md"):
                continue
            page = path.read_text(encoding="utf-8")
            mine = [book for book in community.contributor_books() if f"{book['theme']}.fr.md" == path.name]
            self.assertEqual(community.theme_page(page, mine), page, path.name)


    def test_pages_of_every_other_language_are_up_to_date(self):
        for language, words in community.TEXTS.items():
            books = community.contributor_books(language)
            if language == "fr" or not books:
                continue
            portal = (FRENCH / words["portal"]).read_text(encoding="utf-8")
            self.assertEqual(community.portal_page(portal, books, {}, language), portal, language)
            self.assertIn(f"**{community.counted(language, 'books', len(books))}** {words['stats_contributors']}", portal)
            self.assertEqual(len({book["url"] for book in books}), len(books), language)
            for theme in {book["theme"] for book in books}:
                page = (FRENCH / f"{theme}{words['suffix']}.md").read_text(encoding="utf-8")
                mine = [book for book in books if book["theme"] == theme]
                self.assertIn(community.shelf(mine, language), page, f"{language}: {theme}")
                self.assertEqual(community.theme_page(page, mine, language), page, f"{language}: {theme}")

    def test_a_card_of_another_language_opens_and_credits_the_source_page(self):
        book = {"title": "A & B", "url": "https://en.wikibooks.org/wiki/A", "count": 1, "subtitle": "s", "note": "n"}
        card = community.card(book, "en")
        self.assertIn('<span class="badge wb">Wikibooks</span><h4>A &amp; B</h4>', card)
        self.assertIn('<div class="nophoto"></div>', card)
        self.assertIn('<p class="note count">1 page</p>', card)
        self.assertEqual(len(re.findall(r'href="([^"]*)"', card)), 3)

    def test_numbers_choose_the_plural_form_of_the_language(self):
        three = {1: 0, 2: 1, 4: 1, 5: 2, 0: 2, 12: 2, 14: 2, 111: 2}
        for number, form in three.items():
            self.assertEqual(community.PLURALS["pl"](number), form, number)
            self.assertEqual(community.PLURALS["cs"](number), form, number)
        self.assertEqual([community.PLURALS["pl"](number) for number in (22, 104, 112, 21)], [1, 1, 2, 2])
        self.assertEqual([community.PLURALS["cs"](number) for number in (22, 104, 112, 21)], [2, 2, 2, 2])
        russian = {1: 0, 21: 0, 101: 0, 2: 1, 24: 1, 104: 1, 0: 2, 5: 2, 11: 2, 12: 2, 14: 2, 25: 2, 111: 2, 112: 2}
        for number, form in russian.items():
            self.assertEqual(community.PLURALS["ru"](number), form, number)
        self.assertEqual(community.counted("en", "books", 1), "1 book")
        self.assertEqual(community.counted("en", "books", 0), "0 books")


if __name__ == "__main__":
    unittest.main()
