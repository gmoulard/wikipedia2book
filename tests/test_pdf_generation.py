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

import sys
import types
import unittest
from io import BytesIO

try:
    import weasyprint  # noqa: F401
except Exception:
    fake = types.ModuleType("weasyprint")
    fake.HTML = lambda *a, **k: None
    sys.modules["weasyprint"] = fake

from reportlab.pdfgen import canvas
from pypdf import PdfReader

from app.book_builder import build_license_page_html, build_toc_html
from app.models import Article, Project
from app.pdf_generator import BookAssembly, OutlineEntry, fit_pdf_to_format, merge_files


def _make_pdf(num_pages, size):
    buffer = BytesIO()
    pdf_canvas = canvas.Canvas(buffer, pagesize=size)
    for _ in range(num_pages):
        pdf_canvas.drawString(50, 500, "page body")
        pdf_canvas.showPage()
    pdf_canvas.save()
    buffer.seek(0)
    return buffer.read()


class BookAssemblyTest(unittest.TestCase):
    def _assemble(self, *pdfs, stamp=True, outline=None):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as workdir:
            parts = []
            for index, data in enumerate(pdfs):
                parts.append(Path(workdir) / f"part-{index}.pdf")
                parts[-1].write_bytes(data)
            merge_files(parts, Path(workdir) / "merged.pdf")
            assembly = BookAssembly(Path(workdir) / "merged.pdf")
            self.assertEqual([path.exists() for path in parts], [False] * len(parts))
            try:
                if outline:
                    assembly.add_outline(outline)
                if stamp:
                    assembly.stamp_page_numbers()
                output = Path(workdir) / "book.pdf"
                size = assembly.save(output)
                data = output.read_bytes()
            finally:
                assembly.close()
        self.assertEqual(size, len(data))
        return PdfReader(BytesIO(data))

    def test_last_page_can_be_left_without_number(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as workdir:
            parts = [Path(workdir) / f"part-{index}.pdf" for index in range(3)]
            for part in parts:
                part.write_bytes(_make_pdf(1, size=(300, 400)))
            merge_files(parts, Path(workdir) / "merged.pdf")
            assembly = BookAssembly(Path(workdir) / "merged.pdf")
            try:
                assembly.stamp_page_numbers(skip_last=True)
                output = Path(workdir) / "book.pdf"
                assembly.save(output)
            finally:
                assembly.close()
            reader = PdfReader(str(output))
            self.assertIn("2", reader.pages[1].extract_text())
            self.assertNotIn("3", reader.pages[2].extract_text())

    def test_first_page_is_numbered_without_cover(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as workdir:
            parts = [Path(workdir) / f"part-{index}.pdf" for index in range(2)]
            for part in parts:
                part.write_bytes(_make_pdf(1, size=(300, 400)))
            merge_files(parts, Path(workdir) / "merged.pdf")
            assembly = BookAssembly(Path(workdir) / "merged.pdf")
            try:
                assembly.stamp_page_numbers(skip_first=False)
                output = Path(workdir) / "book.pdf"
                assembly.save(output)
            finally:
                assembly.close()
            reader = PdfReader(str(output))
            self.assertIn("1", reader.pages[0].extract_text())
            self.assertIn("2", reader.pages[1].extract_text())

    def test_page_numbers_skip_first_page_and_respect_each_page_size(self):
        reader = self._assemble(_make_pdf(1, size=(400, 600)), _make_pdf(2, size=(300, 500)))
        self.assertEqual(len(reader.pages), 3)
        self.assertNotIn("1", reader.pages[0].extract_text())
        self.assertIn("2", reader.pages[1].extract_text())
        self.assertIn("3", reader.pages[2].extract_text())
        self.assertEqual([float(page.mediabox.width) for page in reader.pages], [400, 300, 300])

    def test_page_numbers_keep_inherited_resources_and_do_not_rewrite_page_content(self):
        import tempfile
        from pathlib import Path

        import pymupdf
        from pypdf import PdfWriter
        from pypdf.generic import NameObject

        def raw_contents(path):
            with pymupdf.open(path) as document:
                return [[document.xref_stream_raw(xref) for xref in page.get_contents()] for page in document]

        with tempfile.TemporaryDirectory() as workdir:
            source = Path(workdir) / "inherited.pdf"
            writer = PdfWriter(clone_from=PdfReader(BytesIO(_make_pdf(3, size=(300, 400)))))
            pages_root = writer.root_object["/Pages"]
            pages_root[NameObject("/Resources")] = writer.pages[0]["/Resources"]
            for page in writer.pages:
                del page[NameObject("/Resources")]
            writer.write(str(source))
            originals = [streams[0] for streams in raw_contents(source)]
            assembly = BookAssembly(source)
            try:
                assembly.stamp_page_numbers()
                output = Path(workdir) / "book.pdf"
                assembly.save(output)
            finally:
                assembly.close()
            for index, streams in enumerate(raw_contents(output)):
                self.assertIn(originals[index], streams)
            reader = PdfReader(str(output))
            for index, page in enumerate(reader.pages):
                self.assertIn("page body", page.extract_text())
                if index:
                    self.assertIn(str(index + 1), page.extract_text())

    def test_a_part_listed_twice_is_merged_twice_and_deleted_once(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as workdir:
            twice = Path(workdir) / "twice.pdf"
            once = Path(workdir) / "once.pdf"
            twice.write_bytes(_make_pdf(2, size=(300, 400)))
            once.write_bytes(_make_pdf(1, size=(300, 400)))
            merged = Path(workdir) / "merged.pdf"
            merge_files([twice, once, twice], merged)
            self.assertEqual(len(PdfReader(str(merged)).pages), 5)
            self.assertFalse(twice.exists() or once.exists())

    def test_parts_keep_their_order_and_the_outline_points_to_their_pages(self):
        outline = [OutlineEntry("Livre", 0, [OutlineEntry("A", 1), OutlineEntry("B", 3)])]
        reader = self._assemble(_make_pdf(1, (300, 400)), _make_pdf(2, (300, 400)), _make_pdf(1, (300, 400)), stamp=False, outline=outline)
        self.assertEqual(len(reader.pages), 4)
        root, children = reader.outline
        self.assertEqual(root.title, "Livre")
        self.assertEqual([(item.title, reader.get_destination_page_number(item)) for item in children], [("A", 1), ("B", 3)])


class FitPdfToFormatTest(unittest.TestCase):
    def test_every_page_matches_the_target_format_regardless_of_source_shape(self):
        from reportlab.lib.units import mm

        source = BytesIO()
        pdf_canvas = canvas.Canvas(source, pagesize=(400, 600))
        pdf_canvas.drawString(50, 500, "portrait page")
        pdf_canvas.showPage()
        pdf_canvas.setPageSize((600, 300))
        pdf_canvas.drawString(50, 250, "landscape page")
        pdf_canvas.showPage()
        pdf_canvas.save()
        source.seek(0)

        fitted = fit_pdf_to_format(source.read(), width_mm=148, height_mm=210)
        reader = PdfReader(BytesIO(fitted))
        self.assertEqual(len(reader.pages), 2)
        expected = (round(148 * mm, 3), round(210 * mm, 3))
        for page in reader.pages:
            actual = (round(float(page.mediabox.width), 3), round(float(page.mediabox.height), 3))
            self.assertEqual(actual, expected)
        self.assertIn("portrait page", reader.pages[0].extract_text())
        self.assertIn("landscape page", reader.pages[1].extract_text())


class FitFastPathTest(unittest.TestCase):
    def _pdf(self, width, height):
        buffer = BytesIO()
        pdf_canvas = canvas.Canvas(buffer, pagesize=(width, height))
        pdf_canvas.drawString(50, 50, "content")
        pdf_canvas.showPage()
        pdf_canvas.save()
        return buffer.getvalue()

    def test_page_within_one_point_keeps_its_content_and_gets_the_exact_format(self):
        from reportlab.lib.units import mm
        source = self._pdf(595.92, 841.92)
        original = PdfReader(BytesIO(source)).pages[0].get_contents().get_data()
        page = PdfReader(BytesIO(fit_pdf_to_format(source, 210, 297))).pages[0]
        self.assertEqual((round(float(page.mediabox.width), 3), round(float(page.mediabox.height), 3)), (round(210 * mm, 3), round(297 * mm, 3)))
        self.assertEqual(page.get_contents().get_data(), original)

    def test_page_with_another_size_is_still_recomposed(self):
        source = self._pdf(612, 792)
        original = PdfReader(BytesIO(source)).pages[0].get_contents().get_data()
        page = PdfReader(BytesIO(fit_pdf_to_format(source, 210, 297))).pages[0]
        self.assertNotEqual(page.get_contents().get_data(), original)


class TableOfContentsPageNumbersTest(unittest.TestCase):
    def test_page_numbers_appear_in_toc_when_provided(self):
        project = Project(name="Test")
        article = Article(title="Chat", language="fr", url="https://fr.wikipedia.org/wiki/Chat", selected=True)
        html = build_toc_html(project, [article], article_pages={article.key: 5})
        self.assertIn('<span class="page-no">5</span>', html)

    def test_chapters_are_blocks_with_their_articles_below_and_every_line_is_a_link(self):
        from app.book_builder import TOC_LINK_PREFIX
        from app.models import BookChapter
        chat = Article(title="Chat", language="fr", url="https://fr.wikipedia.org/wiki/Chat", selected=True)
        chien = Article(title="Chien", language="fr", url="https://fr.wikipedia.org/wiki/Chien", selected=True)
        project = Project(name="Test", chapters=[BookChapter(title="Félins", article_keys=[chat.key])])
        html = build_toc_html(project, [chat, chien], {chat.key: 4, chien.key: 9}, [3, 8])
        self.assertIn(f'<li class="toc-chapter toc-level-1"><a class="toc-line" href="{TOC_LINK_PREFIX}chapter%3A0"><span class="page-no">3</span><span class="toc-title">1 Félins</span></a><ol>', html)
        self.assertIn(f'href="{TOC_LINK_PREFIX}fr%3Atitle%3Achat"><span class="page-no">4</span><span class="toc-title">Chat</span>', html)
        self.assertNotIn("display: flex", html)

    def test_no_page_number_markup_when_not_provided(self):
        project = Project(name="Test")
        article = Article(title="Chat", language="fr", url="https://fr.wikipedia.org/wiki/Chat", selected=True)
        html = build_toc_html(project, [article])
        self.assertNotIn('<span class="page-no">', html)


class LicensePageTest(unittest.TestCase):
    def test_license_page_names_cc_by_sa_and_credits_authors_without_listing_sources(self):
        from app.models import UploadedDocument
        first = Article(title="Chien", language="fr", url="https://fr.wikipedia.org/wiki/Chien", selected=True)
        second = Article(title="Chat", language="fr", url="https://fr.wikipedia.org/wiki/Chat", selected=True)
        document = UploadedDocument(title="Carte.png", kind="image", mime_type="image/png", data_base64="AA==", selected=True)
        project = Project(name="T", article_order=[first.key, second.key])
        html = build_license_page_html(project, [second, first, document])
        self.assertIn("CC BY-SA 4.0", html)
        self.assertIn("https://creativecommons.org/licenses/by-sa/4.0/deed.fr", html)
        self.assertIn("crédités par le lien vers sa source", html)
        self.assertIn("Carte.png", html)
        for absent in ("Sources et auteurs", "action=history", "https://fr.wikipedia.org/wiki/Chat", "<ol"):
            self.assertNotIn(absent, html)


class WikisourceLicenseTest(unittest.TestCase):
    def test_wikisource_only_book_has_no_wikipedia_license(self):
        text = Article(title="論語", language="zh", site="wikisource", url="https://zh.wikisource.org/wiki/%E8%AB%96%E8%AA%9E", selected=True)
        html = build_license_page_html(Project(name="T"), [text], "zh")
        self.assertIn("维基文库", html)
        self.assertNotIn("知识共享 署名-相同方式共享 4.0 国际", html)
        self.assertIn("本书并非维基文库或维基媒体基金会的官方出版物。", html)

    def test_mixed_book_has_both_notes(self):
        text = Article(title="Le Corbeau", language="fr", site="wikisource", url="https://fr.wikisource.org/wiki/Le_Corbeau", selected=True)
        article = Article(title="Chat", language="fr", url="https://fr.wikipedia.org/wiki/Chat", selected=True)
        html = build_license_page_html(Project(name="T"), [text, article])
        self.assertIn("CC BY-SA 4.0", html)
        self.assertIn("Les textes provenant de Wikisource", html)
        self.assertIn("Les textes provenant de Wikipédia reproduits", html)

    def test_license_names_the_other_projects(self):
        book = Article(title="Programmation Python", language="fr", site="wikibooks", url="https://fr.wikibooks.org/wiki/Programmation_Python", selected=True)
        guide = Article(title="Lyon", language="fr", site="wikivoyage", url="https://fr.wikivoyage.org/wiki/Lyon", selected=True)
        html = build_license_page_html(Project(name="T"), [guide, book])
        self.assertIn("Les textes provenant de Wikilivres, Wikivoyage reproduits", html)
        self.assertIn("CC BY-SA 4.0", html)
        self.assertNotIn("Wikipédia", html)
        self.assertIn("Vikikitap, Vikigezgin", build_license_page_html(Project(name="T"), [guide, book], "tr"))

    def test_wikinews_is_cc_by(self):
        news = Article(title="Main Page", language="en", site="wikinews", url="https://en.wikinews.org/wiki/Main_Page", selected=True)
        html = build_license_page_html(Project(name="T"), [news], "en")
        self.assertIn("Creative Commons Attribution (CC BY)", html)
        self.assertNotIn("CC BY-SA", html)
        self.assertIn("official publication of Wikinews", html)


class ChapterLevelsTest(unittest.TestCase):
    def test_numbers_follow_the_levels_and_never_skip_one(self):
        from app.book_builder import chapter_numbers
        from app.models import BookChapter
        chapters = [BookChapter(id=str(i), title=f"C{i}", level=level) for i, level in enumerate([2, 1, 2, 3, 3, 2, 1, 3])]
        self.assertEqual(list(chapter_numbers(chapters).values()), ["1", "2", "2.1", "2.1.1", "2.1.2", "2.2", "3", "3.1"])

    def test_a_part_without_articles_is_kept_when_a_sub_chapter_has_some(self):
        from app.book_builder import ordered_article_groups
        from app.models import BookChapter
        chat = Article(title="Chat", language="fr", url="https://fr.wikipedia.org/wiki/Chat", selected=True)
        chapters = [
            BookChapter(title="Animaux"), BookChapter(title="Félins", level=2, article_keys=[chat.key]),
            BookChapter(title="Vide"), BookChapter(title="Vide aussi", level=2),
        ]
        groups = ordered_article_groups(Project(name="T", chapters=chapters), [chat])
        self.assertEqual([(group.title, group.number, group.level) for group in groups], [("Animaux", "1", 1), ("Félins", "1.1", 2)])
        html = build_toc_html(Project(name="T", chapters=chapters), [chat])
        self.assertIn('<li class="toc-chapter toc-level-2">', html)
        self.assertIn("1.1 Félins", html)

    def test_chapter_page_shows_its_number_and_description(self):
        from app.book_builder import build_chapter_page_html
        html = build_chapter_page_html(Project(name="T"), "Félins", "fr", "1.2", "Les chats\n<b>sauvages</b>")
        self.assertIn('<p class="chapter-label">Chapitre 1.2</p>', html)
        self.assertIn('<p class="chapter-note">Les chats<br>&lt;b&gt;sauvages&lt;/b&gt;</p>', html)
        self.assertIn("font-size: 24pt", html)
        self.assertNotIn('class="chapter-note"', build_chapter_page_html(Project(name="T"), "Félins"))

    def test_cover_of_a_volume_keeps_the_title_and_tells_the_volume(self):
        from app.book_builder import build_cover_html
        html = build_cover_html(Project(name="T", book_title="Ports", volume_index=2, volume_count=3), "fr")
        self.assertIn("<h1>Ports</h1>", html)
        self.assertIn('<p class="volume">Volume 2 sur 3</p>', html)
        self.assertNotIn('class="volume"', build_cover_html(Project(name="T", book_title="Ports"), "fr"))


class TranslatedTitlesTest(unittest.TestCase):
    def test_generated_pages_use_the_requested_language(self):
        from app.book_builder import build_chapter_page_html, build_cover_html
        article = Article(title="Chat", language="fr", url="https://fr.wikipedia.org/wiki/Chat", selected=True)
        project = Project(name="T", introduction="Bonjour")
        self.assertIn("Table of contents", build_toc_html(project, [article], language="en"))
        self.assertIn("<h2>Einleitung</h2>", build_cover_html(project, "de"))
        arabic = build_chapter_page_html(project, "Chapitre", "ar")
        self.assertIn('lang="ar" dir="rtl"', arabic)
        self.assertIn("الفصل", arabic)
        self.assertIn("الترخيص", build_license_page_html(project, [article], "ar"))

    def test_license_explanation_is_translated(self):
        article = Article(title="Hund", language="de", url="https://de.wikipedia.org/wiki/Hund", selected=True)
        html = build_license_page_html(Project(name="T"), [article], "de")
        self.assertIn("Namensnennung – Weitergabe unter gleichen Bedingungen 4.0 International (CC BY-SA 4.0)", html)
        self.assertIn("https://creativecommons.org/licenses/by-sa/4.0/deed.de", html)
        self.assertIn("keine offizielle Veröffentlichung", html)
        self.assertNotIn("Les textes", html)
        self.assertIn("deed.zh-hans", build_license_page_html(Project(name="T"), [article], "zh"))


class GeneratedPageBlocksTest(unittest.TestCase):
    def articles(self, count):
        return [Article(title=f"Article {index:03}", language="fr", url=f"https://fr.wikipedia.org/wiki/Article_{index:03}", selected=True) for index in range(count)]

    def test_long_table_of_contents_is_split_into_blocks(self):
        from app.book_builder import GENERATED_BLOCK_ENTRIES, toc_block_count
        from app.models import BookChapter
        items = self.articles(GENERATED_BLOCK_ENTRIES + 20)
        project = Project(name="T", chapters=[BookChapter(title="Tout", article_keys=[item.key for item in items])])
        self.assertEqual(toc_block_count(project, items), 2)
        first = build_toc_html(project, items, block=0)
        second = build_toc_html(project, items, block=1)
        self.assertIn("Table des matières", first)
        self.assertNotIn("Table des matières", second)
        self.assertIn("Article 098", first)
        self.assertNotIn("Article 099", first)
        self.assertIn('<li class="toc-chapter toc-level-1"><ol><li class="toc-item"><a class="toc-line" href="https://wikipedia2book.invalid/toc/fr%3Atitle%3Aarticle%20099">', second)
        self.assertEqual(second.count("<ol>"), second.count("</ol>"))
        self.assertEqual(toc_block_count(project, items[:3]), 1)

    def test_license_page_of_a_large_book_stays_short(self):
        items = self.articles(1000)
        html = build_license_page_html(Project(name="T"), items, "fr")
        self.assertNotIn("Article 000", html)
        self.assertLess(len(html.split('<footer class="colophon">')[0]), 6000)


if __name__ == "__main__":
    unittest.main()
