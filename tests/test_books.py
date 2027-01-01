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
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "books"))
import arrange
import books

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
        mine = sum(book["theme"] == "history" for book in books.community.contributor_books("en"))
        self.assertRegex((self.root / "docs/books/README.md").read_text(encoding="utf-8"), rf'<a href="history\.html">.*?</a><p>{before + 1 + mine} ')
        portal = (self.root / "docs/books/books.fr.md").read_text(encoding="utf-8")
        self.assertRegex(portal, rf"</i>Français</th><td>[^<]+</td><td>{books.community.french_number(self.total + 1)}</td>")
        project = json.loads(self.book.files("fr")[0].read_text(encoding="utf-8"))["projects"][0]
        self.assertEqual([chapter["article_keys"] for chapter in project["chapters"]], [["fr:title:alpha", "fr:title:beta"], ["fr:title:gamma", "fr:title:ajout"]])
        self.assertTrue(project["conclusion"].startswith("Poème — Auteur\n\nPremier vers\nSecond vers\n\nDernier vers\n\nSource : Wikisource, "))

    def test_french_only_definition_leaves_other_languages_alone(self):
        folder = self.root / "docs/books"
        others = [page for page in folder.glob("*.md") if not page.name.endswith(".fr.md")]
        books.community.apply(folder)
        before = {page: page.read_text(encoding="utf-8") for page in others}
        definition = {**self.definition, "languages": {"fr": self.definition["languages"]["fr"], "en": {}}}
        self.path.write_text(f"BOOK = {definition!r}\n", encoding="utf-8")
        self.book = books.Book(self.path, self.root)
        self.build()
        self.assertEqual(self.book.languages, ["fr"])
        self.assertTrue(self.book.files("fr")[0].exists())
        self.assertEqual({page: page.read_text(encoding="utf-8") for page in others}, before)
        with self.assertRaises(SystemExit):
            books.close(self.book)

    def test_published_portals_match_their_theme_pages(self):
        for language in books.ALL_LANGUAGES:
            if language in books.ADAPTED_LANGUAGES and not (ROOT / "docs" / "books" / f"books.{language}.md").exists():
                continue
            suffix = "" if language == "en" else f".{language}"
            portal = (ROOT / "docs" / "books" / ("README.md" if language == "en" else f"books.{language}.md")).read_text(encoding="utf-8")
            counts = re.findall(r'<a href="([a-z0-9-]+)\.html">.*?</a><p>(\d+) ', portal)
            self.assertGreater(len(counts), 20)
            for theme, count in counts:
                page = (ROOT / "docs" / "books" / f"{theme}{suffix}.md").read_text(encoding="utf-8")
                shown = page.count('<div class="card">') + page.count('<div class="card contrib">')
                self.assertEqual(shown, int(count), (language, theme))
            total = books.book_total(ROOT / "docs" / "books", language, portal)
            if "<!-- anneau -->" in portal:
                self.assertRegex(portal, rf"</i>Français</th><td>[^<]+</td><td>{books.community.french_number(total)}</td>")
            else:
                self.assertRegex(portal, rf"\*\*{total} [^*]+\*\*")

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


PORTUGUESE = {
    "portal": "books.pt.md", "suffix": ".pt", "title": "Livros dos contribuidores", "generated_title": "Livros gerados",
    "generated": "Gerado (MCP)", "wikibooks": "Wikilivros", "wikipedia": "Wikipédia", "articles": ("artigo", "artigos"),
    "pages": ("página", "páginas"), "source": "Página de origem", "open": "Abrir", "soon": "Em breve.",
    "photos": "Fotografias", "books": ("livro", "livros"), "stats_generated": "gerados", "stats_contributors": "de contribuidores",
    "total": " no total",
}


class LinkedWiki:
    def __init__(self, cache):
        self.requests = 0

    def articles(self, language, titles):
        if language == "fr":
            return {title: row(title, item=f"Q{title}") for title in titles}
        return {title: row(title, length=10 if "requin" in title else 5000) for title in titles}

    def sitelinks(self, items):
        return {item: {"fr": item[1:], "pt": f"pt {item[1:]}"} for item in items if item != "QKayak de mer"}


class AdaptTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "repo"
        self.pages = self.root / "docs" / "books"
        (self.pages / "catalogue" / "fr").mkdir(parents=True)
        for page in (ROOT / "docs" / "books").glob("*.md"):
            shutil.copy(page, self.pages / page.name)
        self.source = self.pages / "catalogue" / "fr" / "le-kayak.yaml"
        shutil.copy(ROOT / "docs" / "books" / "catalogue" / "fr" / "le-kayak.yaml", self.source)
        self.path = Path(folder.name) / "work" / "kayak.py"
        for name, value in (("Wiki", LinkedWiki), ("poem", lambda book, language: "Poema")):
            self.addCleanup(setattr, books, name, getattr(books, name))
            setattr(books, name, value)
        texts = dict(books.community.TEXTS)
        self.addCleanup(lambda: (books.community.TEXTS.clear(), books.community.TEXTS.update(texts)))
        for language in ("pt", "hu"):
            books.community.TEXTS.pop(language, None)
            for page in self.pages.glob(f"*.{language}.md"):
                page.unlink()
        self.addCleanup(setattr, books.community, "PORTALS", books.community.PORTALS)
        books.community.PORTALS = (("README.md", ""), ("books.pt.md", ".pt"))
        self.addCleanup(setattr, books.community, "data_files", books.community.data_files)
        books.community.data_files = lambda language: ()

    def open_portal(self):
        books.community.TEXTS["pt"] = PORTUGUESE
        (self.pages / "books.pt.md").write_text(
            '**0 livros** no total.\n\n<div class="grid">\n<div class="card" style="display:none"><a href="sports.html"><h4>Desporto</h4></a><p>0 livros</p></div>\n</div>\n',
            encoding="utf-8",
        )
        (self.pages / "sports.pt.md").write_text("---\ntitle: Desporto\n---\n\n<style>x</style>\n\nEm breve.\n\nFotografias: Wikimedia Commons.\n", encoding="utf-8")

    def adapt(self, language="pt"):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            books.adapt(self.source, self.path, language, self.root)
        return output.getvalue()

    def complete(self):
        namespace = {}
        exec(self.path.read_text(encoding="utf-8"), namespace)
        definition = namespace["BOOK"]
        text = definition["languages"]["pt"]
        text.update(title="O caiaque", subtitle="Remar", note="Nota", slug="o-caiaque", about=" ".join(["palavra"] * 150), plan="Plano", pictures="Fotos", limits="Limites")
        text["chapters"] = [f"Parte {number}" for number in range(len(text["chapters"]))]
        self.path.write_text(f"BOOK = {definition!r}\n", encoding="utf-8")

    def test_language_without_portal_is_refused(self):
        for language in ("pt", "hu"):
            with self.assertRaisesRegex(SystemExit, f"{language} : pas de portail docs/books/books.{language}.md"):
                self.adapt(language)
        self.assertFalse(self.path.exists())

    def test_adapted_book_is_built_in_its_language_only(self):
        self.open_portal()
        output = self.adapt()
        self.assertIn("thème sports", output)
        book = books.Book(self.path, self.root)
        source = arrange.ExistingBook(self.source).titles()
        titles = [title for chapter in book.chapters for title in chapter]
        self.assertEqual(titles, [f"pt {title}" for title in source if title != "Kayak de mer" and "requin" not in title])
        self.assertEqual(books.select(book, "pt")[0], book.chapters)
        with self.assertRaisesRegex(SystemExit, "textes à compléter"):
            books.build(book)
        self.complete()
        before = {page: page.read_text(encoding="utf-8") for page in self.pages.glob("*.md") if not page.name.endswith(".pt.md")}
        book = books.Book(self.path, self.root)
        for _ in range(2):
            with contextlib.redirect_stdout(io.StringIO()):
                books.build(book)
        after = {page: page.read_text(encoding="utf-8") for page in before}
        french = self.pages / "books.fr.md"
        self.assertIn(books.community.donut(books.community.library_books(self.pages)), after[french])
        for pages in (before, after):
            pages[french], replaced = books.community.DONUT.subn("", pages[french])
            self.assertEqual(replaced, 1)
        self.assertEqual(after, before)
        page = (self.pages / "sports.pt.md").read_text(encoding="utf-8")
        self.assertEqual(page.count('<div class="card">'), 1)
        self.assertNotIn("Em breve", page)
        self.assertIn(f"{len(titles)} artigos · 1 volume</p>", page)
        self.assertIn(">Abrir</a>", page)
        portal = (self.pages / "books.pt.md").read_text(encoding="utf-8")
        self.assertIn("**1 livro** no total", portal)
        self.assertIn("<p>1 livro</p>", portal)
        self.assertNotIn("display:none", portal)
        self.path.unlink()
        (self.pages / "catalogue" / "pt" / "le-kayak.yaml").write_text("x", encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "existe déjà"):
            self.adapt()

    def test_redirect_to_a_section_does_not_hide_the_article(self):
        kept, moved = [title for title in arrange.ExistingBook(self.source).titles() if title != "Kayak de mer" and "requin" not in title][:2]

        class RedirectWiki(LinkedWiki):
            def articles(self, language, titles):
                found = super().articles(language, titles)
                if language == "pt":
                    section = found.pop(f"pt {moved}")
                    found[f"pt {moved}"] = {**section, "title": f"pt {kept}", "section": "História"}
                return found

        books.Wiki = RedirectWiki
        self.open_portal()
        self.assertIn(f"pt {moved} (redirection vers une section de pt {kept})", self.adapt())
        book = books.Book(self.path, self.root)
        chapters, refused = books.select(book, "pt")
        self.assertIn(f"pt {kept}", chapters[0])
        self.assertEqual((chapters, refused), (book.chapters, []))

    def test_every_language_has_its_words(self):
        for language in books.ALL_LANGUAGES:
            self.assertEqual(set(books.FRAME[language]) | {"source"}, set(books.FRAME["pt"]), language)
        self.assertEqual(set(books.VOLUMES), set(books.ADAPTED_LANGUAGES))
        self.assertEqual(books.introduction_size("ja", "あ い\n" * 400), (800, True))
        self.assertEqual(books.introduction_size("fr", "mot " * 299), (299, False))


class FakeWiki:
    def __init__(self, moved=()):
        self.moved = dict(moved)

    def articles(self, language, titles):
        return {title: row(self.moved.get(title, title), item=self.moved.get(title, title)) for title in titles}


class ArrangeTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        pages = self.root / "docs" / "books"
        (pages / "catalogue" / "fr").mkdir(parents=True)
        source = ROOT / "docs" / "books"
        for path in (source / "catalogue" / "fr").glob("les-oceans*"):
            shutil.copy(path, pages / "catalogue" / "fr" / path.name)
        shutil.copy(source / "sea.fr.md", pages / "sea.fr.md")
        original = books.ROOT
        self.addCleanup(setattr, books, "ROOT", original)
        books.ROOT = self.root
        self.pages, self.plan = pages, self.root / "oceans.plan"
        self.path = pages / "catalogue" / "fr" / "les-oceans.yaml"
        self.book = arrange.ExistingBook(self.path)

    def run_quietly(self, command, *arguments):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            command(*arguments)
        return output.getvalue()

    def test_outline_then_arrange_in_reading_order(self):
        titles = self.book.titles()
        wiki = FakeWiki({titles[5]: titles[3]})
        self.run_quietly(arrange.outline, self.book, wiki, self.plan)
        planned = [title for _, chapter in arrange.read_plan(self.plan, []) for title in chapter]
        self.assertEqual(len(planned), len(titles) - 1)
        planned.reverse()
        parts = [planned[:100], planned[100:200], planned[200:]]
        self.plan.write_text("".join(f"# Partie {n}\n" + "\n".join(part) + "\n" for n, part in enumerate(parts, 1)), encoding="utf-8")
        self.run_quietly(arrange.arrange, self.book, wiki, self.plan)
        after = arrange.ExistingBook(self.path)
        self.assertEqual(after.chapters(), [(f"Partie {n}", part) for n, part in enumerate(parts, 1)])
        self.assertEqual(len(after.volumes), len(self.book.volumes))
        complete = json.loads(after.complete.read_text(encoding="utf-8"))["projects"][0]
        self.assertEqual([article["title"] for article in complete["main_articles"]], planned)
        self.assertIn(f"{len(planned)} articles", complete["introduction"])
        self.assertNotIn("alphab", complete["introduction"])
        self.assertIn(f'<p class="note count">{len(planned)} articles · 2 volumes</p>', (self.pages / "sea.fr.md").read_text(encoding="utf-8"))

    def test_card_count_in_the_language_of_the_page(self):
        path = self.root / "docs" / "books" / "fleuves" / "vie.yaml"
        path.parent.mkdir(exist_ok=True)
        for suffix in (".yaml", ".json"):
            shutil.copy(ROOT / "docs" / "books" / "fleuves" / f"vie{suffix}", path.with_suffix(suffix))
        for page in ("sea.md", "sea.de.md", "sea.es.md"):
            shutil.copy(ROOT / "docs" / "books" / page, self.pages / page)
        before = {page: (self.pages / page).read_text(encoding="utf-8") for page in ("sea.md", "sea.de.md", "sea.es.md")}
        book = arrange.ExistingBook(path)
        self.plan.write_text("# La Vie\n" + "\n".join(book.titles()) + "\n", encoding="utf-8")
        self.run_quietly(arrange.arrange, book, FakeWiki(), self.plan)
        self.assertEqual({page: (self.pages / page).read_text(encoding="utf-8") for page in before}, before)

    def test_numbers_and_translation(self):
        titles = self.book.titles()
        self.plan.write_text(f"# Fin\n@ {len(titles) - 1}-{len(titles)} 1\n# Reste\n@ 2-{len(titles) - 2}\n", encoding="utf-8")
        chapters = arrange.read_plan(self.plan, titles)
        self.assertEqual(chapters[0], ("Fin", [*titles[-2:], titles[0]]))
        other = arrange.ExistingBook(self.path)
        other.volumes[-1]["chapters"][-1]["articles"].append({"title": "Titre propre", "url": "x"})
        copy = self.root / "copy.plan"
        self.run_quietly(arrange.translate, other, FakeWiki(), copy, self.book, self.plan)
        text = copy.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Fin\n" + "\n".join(chapters[0][1]) + "\n# Reste\n"))
        self.assertTrue(text.endswith("# ?\nTitre propre\n"))
        with self.assertRaisesRegex(SystemExit, "à placer"):
            arrange.read_plan(copy, [])

    def test_plan_must_hold_the_same_articles(self):
        self.run_quietly(arrange.outline, self.book, FakeWiki(), self.plan)
        lines = self.plan.read_text(encoding="utf-8").splitlines()
        self.plan.write_text("\n".join(lines[:-1] + ["Article inventé"]) + "\n", encoding="utf-8")
        before = self.path.read_text(encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "(?s)retirés du livre.*absents du livre : Article inventé"):
            self.run_quietly(arrange.arrange, self.book, FakeWiki(), self.plan)
        self.assertEqual(self.path.read_text(encoding="utf-8"), before)

    def test_volumes_keep_whole_chapters(self):
        chapters = [(name, ["x"] * size) for name, size in (("a", 200), ("b", 90), ("c", 150), ("d", 140))]
        self.assertEqual([[name for name, _ in part] for part in arrange.share(chapters, 2)], [["a", "b"], ["c", "d"]])
        with self.assertRaises(SystemExit):
            arrange.share([("a", ["x"] * 601)], 2)

    def test_chapter_cut_between_volumes_when_whole_chapters_do_not_fit(self):
        def sizes(parts):
            return [[(name, len(titles)) for name, titles in part] for part in parts]

        chapters = [(name, [f"{name}{number}" for number in range(size)]) for name, size in (("a", 103), ("b", 199), ("c", 250))]
        parts = arrange.share(chapters, 2)
        self.assertEqual(sizes(parts), [[("a", 103), ("b", 173)], [("b", 26), ("c", 250)]])
        self.assertEqual([title for part in parts for _, titles in part for title in titles], [title for _, titles in chapters for title in titles])
        self.assertEqual(sizes(arrange.share([("a", ["x"] * 301), ("b", ["x"])], 2)), [[("a", 151)], [("a", 150), ("b", 1)]])
        self.assertEqual(sizes(arrange.share([("a", ["x"] * 295), ("b", ["x"] * 305)], 2)), [[("a", 295), ("b", 5)], [("b", 300)]])

    def test_files_are_rewritten_identically(self):
        for name in ("les-oceans", "le-kayak", "la-corse"):
            path = ROOT / "docs" / "books" / "catalogue" / "fr" / f"{name}.yaml"
            self.assertEqual(books.summary_text(arrange.ExistingBook(path).summary), path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
