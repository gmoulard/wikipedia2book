import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "books"))
import community


class FindBooksTest(unittest.TestCase):
    def test_every_portal_has_its_links_once(self):
        data = json.loads(community.FIND_BOOKS.read_text(encoding="utf-8"))
        for name, suffix in community.PORTALS:
            path = community.BOOKS / name
            if not path.exists() or suffix in (".pl", ".tr"):
                continue
            language = suffix[1:] or "en"
            with self.subTest(language=language):
                links = [url for _, url in data[language]["links"]]
                self.assertTrue(0 < len(links) == len(set(links)) <= 5)
                for url in links:
                    self.assertRegex(url, rf"^https://{language}\.wiki(pedia|books)\.org/[^\s()]*$")
                page = path.read_text(encoding="utf-8")
                self.assertEqual(page.count("<!-- plus-de-livres -->"), 1)
                self.assertEqual(community.more_books(page, language), page)


if __name__ == "__main__":
    unittest.main()
