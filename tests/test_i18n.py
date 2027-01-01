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

import re
import unittest
from pathlib import Path

I18N_PATH = Path(__file__).resolve().parent.parent / "app" / "static" / "i18n.js"
LANGUAGES = ["fr", "en", "es", "pt", "it", "de", "nl", "tr", "zh", "ja", "ar", "fa", "ru", "pl", "id", "cs", "ko", "vi", "uk", "hu"]


def _extract_blocks(source):
    blocks = {}
    for lang in LANGUAGES:
        match = re.search(rf"\b{lang}:\s*\{{(.*?)\n  \}},", source, re.DOTALL)
        assert match, f"block not found for {lang}"
        keys = re.findall(r'"([a-zA-Z0-9_.]+)":', match.group(1))
        blocks[lang] = keys
    return blocks


class I18nParityTest(unittest.TestCase):
    def test_every_language_defines_the_same_keys_once(self):
        source = I18N_PATH.read_text(encoding="utf-8")
        blocks = _extract_blocks(source)
        reference = set(blocks["fr"])
        self.assertTrue(reference, "no keys found in fr block")
        for lang, keys in blocks.items():
            with self.subTest(lang=lang):
                self.assertEqual(set(keys), reference, f"{lang} keys differ from fr")
                self.assertEqual(len(keys), len(set(keys)), f"{lang} has duplicate keys")

    def test_placeholders_match_across_languages(self):
        source = I18N_PATH.read_text(encoding="utf-8")
        blocks = {}
        for lang in LANGUAGES:
            match = re.search(rf"\b{lang}:\s*\{{(.*?)\n  \}},", source, re.DOTALL)
            pairs = re.findall(r'"([a-zA-Z0-9_.]+)":\s*"((?:[^"\\]|\\.)*)"', match.group(1))
            blocks[lang] = dict(pairs)
        for key, fr_value in blocks["fr"].items():
            fr_placeholders = set(re.findall(r"\{(\w+)\}", fr_value))
            for lang in LANGUAGES:
                with self.subTest(lang=lang, key=key):
                    other_placeholders = set(re.findall(r"\{(\w+)\}", blocks[lang][key]))
                    self.assertEqual(other_placeholders, fr_placeholders)


class PdfLabelsTest(unittest.TestCase):
    def test_pdf_labels_cover_every_interface_language_with_the_same_keys(self):
        from app.book_builder import PDF_LABELS
        source = I18N_PATH.read_text(encoding="utf-8")
        supported = re.findall(r'"([a-z]{2})"', re.search(r"SUPPORTED_LANGUAGES = \[(.*?)\]", source).group(1))
        self.assertEqual(list(PDF_LABELS), supported)
        reference = PDF_LABELS["fr"]
        for lang, labels in PDF_LABELS.items():
            with self.subTest(lang=lang):
                self.assertEqual(set(labels), set(reference))
                for key, text in labels.items():
                    self.assertEqual(re.findall(r"\{(\w+)\}", text), re.findall(r"\{(\w+)\}", reference[key]))


class HelpPagesTest(unittest.TestCase):
    def outline(self, lang, page="helpSearch"):
        text = (I18N_PATH.parents[2] / "docs" / f"{page}.{lang}.md").read_text(encoding="utf-8")
        return sorted(re.findall(r"`([^`\n]+)`", text)), len(re.findall(r"^## ", text, re.MULTILINE)), text.count("```")

    def test_every_language_has_the_same_examples_and_sections(self):
        reference = self.outline("fr")
        self.assertGreater(len(reference[0]), 30)
        for lang in LANGUAGES:
            with self.subTest(lang=lang):
                self.assertEqual(self.outline(lang), reference)

    def test_mcp_guide_has_the_same_examples_and_sections_in_every_language(self):
        reference = self.outline("en", "mcp")
        self.assertGreater(len(reference[0]), 1)
        for lang in LANGUAGES:
            with self.subTest(lang=lang):
                self.assertEqual(self.outline(lang, "mcp"), reference)

    def test_site_language_selector_offers_every_interface_language_with_a_flag(self):
        head = (I18N_PATH.parents[2] / "docs" / "_includes" / "head_custom.html").read_text(encoding="utf-8")
        for name in ("names", "flags"):
            with self.subTest(name=name):
                block = re.search(rf"const {name} = \{{(.*?)\}};", head).group(1)
                self.assertEqual(sorted(re.findall(r"(\w+): \"", block)), sorted(LANGUAGES))
        translations = re.search(r"const translations = \{(.*?)\};", head).group(1)
        self.assertIn('helpSearch: Object.keys(names), mcp: Object.keys(names), FunctionalSpec: ["en", "fr"], TechnicalSpec: ["en", "fr"]', translations)
        library = I18N_PATH.parents[2] / "docs" / "books"
        for page in ("books", "prompts"):
            with self.subTest(page=page):
                listed = re.findall(r'"(\w+)"', re.search(rf"{page}: \[(.*?)\]", translations).group(1))
                written = [path.name.split(".")[1] for path in library.glob(f"{page}.*.md")]
                self.assertEqual(sorted(listed), sorted(["en", *written]))

    def test_link_follows_the_interface_language(self):
        html = (I18N_PATH.parent / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-i18n-href="https://gmoulard.github.io/wikipedia2book/helpSearch.{lang}.html"', html)
        self.assertIn('el.dataset.i18nHref.replace("{lang}", state_i18n.lang)', I18N_PATH.read_text(encoding="utf-8"))

    def test_home_page_button_opens_the_mcp_guide(self):
        html = (I18N_PATH.parent / "home.html").read_text(encoding="utf-8")
        self.assertRegex(html, r'<a class="button home-link" href="https://gmoulard\.github\.io/wikipedia2book/mcp\.html"[^>]* data-i18n="home\.mcp">')
        self.assertTrue((I18N_PATH.parents[2] / "docs" / "mcp.en.md").is_file())

    def test_home_and_faq_pages_only_use_defined_keys(self):
        french = set(_extract_blocks(I18N_PATH.read_text(encoding="utf-8"))["fr"])
        for page in ("home.html", "faq.html"):
            html = (I18N_PATH.parent / page).read_text(encoding="utf-8")
            keys = set(re.findall(r'data-i18n(?:-aria-label|-content|-book)?="([^"]+)"', html))
            with self.subTest(page=page):
                self.assertTrue(keys)
                self.assertEqual(keys - french, set())


if __name__ == "__main__":
    unittest.main()
