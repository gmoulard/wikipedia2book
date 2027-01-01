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
import sys
import types
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

try:
    import weasyprint  # noqa: F401
except Exception:
    fake = types.ModuleType("weasyprint")
    fake.HTML = lambda *a, **k: None
    sys.modules["weasyprint"] = fake

from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

import app.main as main
from app.home_page import BOOKS_URL, PDF_URL, SITE_URL, page_language, translations
from app.request_limits import GENERATION_PATHS

ROOT = Path(__file__).resolve().parent.parent


class HomePageTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(main.app)

    def page(self, address, **headers):
        response = self.client.get(address, headers=headers)
        self.assertEqual(response.status_code, 200)
        return response, BeautifulSoup(response.text, "html.parser")

    def test_every_language_has_its_own_translated_page(self):
        self.assertEqual(len(translations()), 20)
        for language, texts in translations().items():
            for path, title in (("/", "home.pageTitle"), ("/faq", "faq.pageTitle")):
                with self.subTest(language=language, path=path):
                    response, soup = self.page(f"{path}?lang={language}")
                    self.assertEqual(response.headers["content-language"], language)
                    self.assertEqual(soup.html["lang"], language)
                    self.assertEqual(soup.html["dir"], "rtl" if language in {"ar", "fa"} else "ltr")
                    self.assertEqual(soup.title.text, texts[title])
                    self.assertEqual(soup.find("meta", {"name": "description"})["content"], texts["home.description"])
                    for element in soup.select("[data-i18n]"):
                        self.assertEqual(element.text, texts[element["data-i18n"]])
                    self.assertEqual(soup.find("link", rel="canonical")["href"], f"{SITE_URL}{path}?lang={language}")
                    alternates = {link["hreflang"]: link["href"] for link in soup.find_all("link", rel="alternate")}
                    self.assertEqual(set(alternates), {*translations(), "x-default"})
                    self.assertEqual(alternates["x-default"], SITE_URL + path)
                    internal = [link["href"] for link in soup.find_all("a") if link["href"].startswith("/")]
                    self.assertTrue(all(address.endswith(f"lang={language}") for address in internal), internal)

    def test_sample_books_exist_in_every_language(self):
        for language, texts in translations().items():
            for key in ("home.bridgesFile", "home.prehistoryFile", "home.mesopotamiaFile"):
                with self.subTest(language=language, key=key):
                    self.assertTrue(texts[key].startswith(language + "/"))
                    self.assertTrue((ROOT / "docs" / "books" / "catalogue" / f"{texts[key]}.json").is_file())
        script = (ROOT / "app" / "static" / "i18n.js").read_text(encoding="utf-8")
        self.assertIn(BOOKS_URL, script)
        self.assertIn(PDF_URL, script)

    def test_sample_books_give_their_pdf_and_open_in_the_application(self):
        _, soup = self.page("/?lang=es")
        books = soup.select(".home-book")
        self.assertEqual(len(books), 3)
        self.assertEqual(books[0].select_one(".home-book-pdf")["href"], PDF_URL + "es-los-puentes.pdf")
        for book in books:
            opening = book.select_one(".home-book-open")
            self.assertTrue(opening["href"].startswith("/app?json="))
            self.assertEqual(opening.text, translations()["es"]["topbar.open"])
            response = self.client.get(book.img["src"])
            self.assertEqual((response.status_code, response.headers["content-type"]), (200, "image/jpeg"))

    def test_language_of_the_address_then_of_the_browser_then_english(self):
        for asked, accepted, expected in [
            ("es", "fr", ("es", True)), ("ES", "fr", ("es", True)), ("xx", "fr", ("fr", False)), (None, "de-CH,de;q=0.9,en;q=0.8", ("de", False)),
            (None, "en;q=0.5,it;q=0.9", ("it", False)), (None, "sv,pl;q=0.3", ("pl", False)), (None, "fr;q=0", ("en", False)),
            (None, "fr;q=abc", ("en", False)), (None, "", ("en", False)), ("<script>", "", ("en", False)),
            ("pt-BR", "", ("pt", True)), (None, "en; q=0.5, fr", ("fr", False)), (None, "en;Q=0.5,it", ("it", False)), (None, "ca,es;q=0.9,en;q=0.8", ("es", False)),
        ]:
            with self.subTest(asked=asked, accepted=accepted):
                self.assertEqual(page_language(asked, accepted), expected)
        response, soup = self.page("/", **{"accept-language": "it"})
        self.assertEqual(soup.html["lang"], "it")
        self.assertEqual(response.headers["vary"], "Accept-Language")
        self.assertEqual(response.headers["cache-control"], "no-cache")
        self.assertEqual(soup.find("link", rel="canonical")["href"], SITE_URL + "/")
        self.assertEqual(soup.select_one("a.home-cta")["href"], "/app")

    def test_sharing_preview(self):
        _, soup = self.page("/?lang=en")
        image = soup.find("meta", property="og:image")["content"]
        self.assertTrue(image.startswith("https://"))
        self.assertEqual(self.client.get(image.removeprefix(SITE_URL)).headers["content-type"], "image/png")
        self.assertEqual(soup.find("meta", property="og:title")["content"], translations()["en"]["home.pageTitle"])

    def test_head_requests_are_answered(self):
        for path in ("/", "/faq", "/robots.txt", "/sitemap.xml"):
            self.assertEqual(self.client.head(path).status_code, 200, path)

    def test_old_book_links_still_open_the_application(self):
        response = self.client.get("/?source=Chat&lang=es", follow_redirects=False)
        self.assertEqual((response.status_code, response.headers["location"]), (307, "/app?source=Chat&lang=es"))

    def test_site_map_and_robots(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.headers["content-type"], "application/xml")
        places = [place.text for place in ET.fromstring(response.content).iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        self.assertEqual(len(places), 42)
        self.assertEqual(len(set(places)), 42)
        robots = self.client.get("/robots.txt").text
        self.assertIn(f"Sitemap: {SITE_URL}/sitemap.xml", robots)
        blocked = re.findall(r"Disallow: (.+)", robots)
        for method, path in GENERATION_PATHS:
            if method == "GET":
                self.assertTrue(path.startswith(tuple(blocked)), path)
        self.assertFalse(any(place.removeprefix(SITE_URL).startswith(tuple(blocked)) for place in places))


if __name__ == "__main__":
    unittest.main()
