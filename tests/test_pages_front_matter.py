import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import pages_front_matter

TRANSLATION = "layout: translation\nsitemap: false\nnav_exclude: true\nsearch_exclude: true\n"


class PagesFrontMatterTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.docs = Path(folder.name)
        shutil.copy(ROOT / "docs" / "_config.yml", self.docs)
        (self.docs / "books").mkdir()

    def page(self, name, text):
        (self.docs / name).write_text(text, encoding="utf-8")

    def built(self, name):
        pages_front_matter.apply(self.docs)
        return (self.docs / name).read_text(encoding="utf-8")

    def test_translated_page_without_front_matter(self):
        self.page("mcp.fr.md", "# Titre\n")
        self.assertEqual(self.built("mcp.fr.md"), f"---\n{TRANSLATION}---\n# Titre\n")

    def test_front_matter_is_kept_and_wins(self):
        self.page("books/x.fr.md", "---\ntitle: X\nnav_exclude: true\n---\n\n# X\n")
        self.assertEqual(
            self.built("books/x.fr.md"),
            "---\ntitle: X\nnav_exclude: true\nlayout: translation\nsitemap: false\nsearch_exclude: true\n---\n\n# X\n",
        )

    def test_title_with_a_colon_is_quoted(self):
        self.page("books/x.nl.md", "---\ntitle: Volwassenen (18+): boeken\n---\n")
        self.assertIn("title: 'Volwassenen (18+): boeken'\n", self.built("books/x.nl.md"))

    def test_english_page_is_left_alone(self):
        self.page("helpSearch.en.md", "# Help\n")
        self.page("books/x.md", "# Books\n")
        self.assertEqual(self.built("helpSearch.en.md"), "# Help\n")
        self.assertEqual(self.built("books/x.md"), "# Books\n")

    def test_no_wildcard_scope_is_left(self):
        config = self.built("_config.yml")
        self.assertNotRegex(config, r'path: "[^"]*\*')
        self.assertIn('path: "helpSearch.en.md"', config)

    def test_site_build_runs_the_script_first(self):
        workflow = (ROOT / ".github" / "workflows" / "jekyll-gh-pages.yml").read_text(encoding="utf-8")
        self.assertLess(workflow.index("pages_front_matter.py docs"), workflow.index("jekyll-build-pages"))


if __name__ == "__main__":
    unittest.main()
