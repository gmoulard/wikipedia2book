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
from html.parser import HTMLParser
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "app" / "static"
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
INACTIVE_GROUPS = ["coverOptions", "coverImageOptions", "backOptions", "customDimensions"]
ACTION_CLASSES = {"background-preview", "background-remove", "background-file", "background-warning", "background-info", "edition-reset"}


class _Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.elements = []
        self.unbalanced = []

    def handle_starttag(self, tag, attributes):
        element = {"tag": tag, "attributes": dict(attributes), "ancestors": list(self.stack)}
        self.elements.append(element)
        if tag not in VOID_TAGS:
            self.stack.append(element)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1]["tag"] != tag:
            self.unbalanced.append(tag)
            return
        self.stack.pop()


def _classes(element):
    return set((element["attributes"].get("class") or "").split())


class EditionStepTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = _Page()
        cls.page.feed((STATIC / "index.html").read_text(encoding="utf-8"))
        cls.script = (STATIC / "app.js").read_text(encoding="utf-8")
        cls.extended = [e for e in cls.page.elements if any(a["attributes"].get("id") == "editionExtended" for a in e["ancestors"])]

    def test_markup_is_balanced(self):
        self.assertEqual(self.page.unbalanced, [])

    def test_mode_switch_is_on_the_title_row(self):
        switch = next(e for e in self.page.elements if "edition-mode" in _classes(e))
        title = next(e for e in self.page.elements if e["attributes"].get("data-i18n") == "edition.title")
        self.assertIn("edition-title-row", _classes(switch["ancestors"][-1]))
        self.assertIs(switch["ancestors"][-1], title["ancestors"][-1])

    def test_extended_mode_has_no_collapsed_block(self):
        self.assertTrue(self.extended)
        self.assertEqual([e for e in self.extended if e["tag"] in ("details", "summary")], [])
        blocks = [e["attributes"].get("data-block") for e in self.extended if "edition-block" in _classes(e)]
        self.assertEqual(blocks, ["cover", "texts", "back", "paper"])

    def test_extended_mode_hides_no_setting(self):
        hidden = [e["attributes"] for e in self.extended
                  if "hidden" in e["attributes"] and not _classes(e) & ACTION_CLASSES and e["attributes"].get("id") != "licensePageHint"]
        self.assertEqual(hidden, [])
        self.assertNotIn(".background-field.plain", (STATIC / "styles.css").read_text(encoding="utf-8"))

    def test_settings_without_effect_are_disabled_instead_of_hidden(self):
        groups = {e["attributes"].get("id"): e["tag"] for e in self.extended}
        for group in INACTIVE_GROUPS:
            self.assertEqual(groups.get(group), "fieldset", group)
            self.assertRegex(self.script, rf"\$\('#{group}'\)\.disabled = ")
            self.assertIsNone(re.search(rf"\$\('#{group}'\)\.hidden", self.script), group)


if __name__ == "__main__":
    unittest.main()
