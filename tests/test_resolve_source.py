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
from unittest.mock import AsyncMock, patch

try:
    import weasyprint  # noqa: F401
except Exception:
    fake = types.ModuleType("weasyprint")
    fake.HTML = lambda *a, **k: None
    sys.modules["weasyprint"] = fake

from fastapi import Response
from fastapi.testclient import TestClient

import app.main as main
from app.wikipedia_api import MediaWikiError, WikipediaBook


class FakeClient:
    pages = {}
    calls = []
    fail = False
    subpage_book = WikipediaBook(subtitle="", chapters=[])
    pdf_version = ""

    async def get_lead_images(self, title, language, site="wikipedia"):
        return []

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def get_page(self, title, language, site="wikipedia"):
        FakeClient.calls.append(("page", title, language, site))
        if FakeClient.fail:
            raise MediaWikiError("Impossible de joindre l’API Wikipédia.")
        return FakeClient.pages.get(title)

    async def get_book(self, title, language, limit=200):
        FakeClient.calls.append(("book", title, language))
        return WikipediaBook(subtitle="Sous-titre", chapters=[("", ["Chat"]), ("Partie", ["Chien"])])

    async def get_subpage_book(self, title, language, site, limit=500):
        FakeClient.calls.append(("subpages", title, language, site))
        return FakeClient.subpage_book

    async def get_navbox(self, title, language, site="wikipedia", limit=500):
        FakeClient.calls.append(("navbox", title, language, site))
        return "Nicolas Théobald", WikipediaBook(subtitle="", chapters=[("", ["Nicolas Théobald"]), ("Œuvres", ["Premier livre", "Second livre"])])

    async def get_wikitext(self, title, language, site="wikipedia"):
        FakeClient.calls.append(("wikitext", title, language, site))
        return FakeClient.wikitext

    async def get_pdf_version(self, title, language, site):
        FakeClient.calls.append(("pdf_version", title, language, site))
        return FakeClient.pdf_version

    async def search(self, query, language, limit, site="wikipedia"):
        FakeClient.calls.append(("search", query, language, site))
        return [{"page_id": 1, "title": "Chat domestique", "snippet": "", "url": "https://fr.wikipedia.org/wiki/Chat_domestique"}]


class AllLanguagesClient(FakeClient):
    failing = set()

    async def search(self, query, language, limit, site="wikipedia"):
        FakeClient.calls.append(("search", query, language, limit))
        if language in AllLanguagesClient.failing:
            raise MediaWikiError(f"{language} indisponible")
        return [{"page_id": len(language), "title": f"{query} ({language})", "snippet": "", "url": f"https://{language}.wikipedia.org/wiki/x", "language": language}]


class AllLanguagesTest(unittest.TestCase):
    def setUp(self):
        FakeClient.calls = []
        FakeClient.pages = {}
        AllLanguagesClient.failing = set()
        self.patch = patch.object(main, "MediaWikiClient", AllLanguagesClient)
        self.patch.start()
        self.client = TestClient(main.app)

    def tearDown(self):
        self.patch.stop()

    def test_search_all_uses_the_default_languages(self):
        results = self.client.get("/api/search", params={"query": "Paris", "language": "all", "limit": 3}).json()
        self.assertEqual([item["language"] for item in results], list(main.SEARCH_LANGUAGES))
        self.assertEqual({call[3] for call in FakeClient.calls}, {3})

    def test_search_all_with_a_chosen_list(self):
        results = self.client.get("/api/search", params={"query": "Paris", "language": "all", "languages": "de,ja,de,all"}).json()
        self.assertEqual([item["language"] for item in results], ["de", "ja"])

    def test_one_language_failing_does_not_stop_the_others(self):
        AllLanguagesClient.failing = {"fr"}
        results = self.client.get("/api/search", params={"query": "Paris", "language": "all", "languages": "fr,en"}).json()
        self.assertEqual([item["language"] for item in results], ["en"])
        AllLanguagesClient.failing = {"fr", "en"}
        self.assertEqual(self.client.get("/api/search", params={"query": "Paris", "language": "all", "languages": "fr,en"}).status_code, 502)

    def test_invalid_or_too_many_languages_are_refused(self):
        self.assertEqual(self.client.get("/api/search", params={"query": "Paris", "language": "all", "languages": "fr,x!"}).status_code, 422)
        many = ",".join(f"l{index:02d}" for index in range(13))
        self.assertEqual(self.client.get("/api/search", params={"query": "Paris", "language": "all", "languages": many}).status_code, 422)

    def test_resolve_with_all_returns_search_results_from_each_language(self):
        body = self.client.post("/api/sources/resolve", json={"input": "Paris", "language": "all", "languages": ["fr", "nl"]}).json()
        self.assertEqual(body["kind"], "search")
        self.assertEqual([item["language"] for item in body["results"]], ["fr", "nl"])
        self.assertNotIn("page", [call[0] for call in FakeClient.calls])

    def test_resolve_with_all_still_follows_an_url(self):
        FakeClient.pages = {"Paris": ("Paris", 0)}
        body = self.client.post("/api/sources/resolve", json={"input": "https://de.wikipedia.org/wiki/Paris", "language": "all"}).json()
        self.assertEqual((body["kind"], body["article"]["language"]), ("article", "de"))


class ResolveSourceTest(unittest.TestCase):
    def setUp(self):
        FakeClient.pages = {}
        FakeClient.calls = []
        FakeClient.fail = False
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[])
        FakeClient.wikitext = ""
        FakeClient.pdf_version = ""
        self.patch = patch.object(main, "MediaWikiClient", FakeClient)
        self.patch.start()
        self.client = TestClient(main.app)

    def tearDown(self):
        self.patch.stop()

    def resolve(self, text, language="fr", site="wikipedia"):
        return self.client.post("/api/sources/resolve", json={"input": text, "language": language, "site": site})

    def test_article_url(self):
        FakeClient.pages = {"Épaves de la rade": ("Épaves de la rade", 0)}
        response = self.resolve("https://fr.wikipedia.org/wiki/%C3%89paves_de_la_rade")
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["kind"], "article")
        self.assertEqual(body["article"]["title"], "Épaves de la rade")
        self.assertEqual(body["article"]["language"], "fr")

    def test_book_url_uses_url_language(self):
        title = "Utilisateur:X/Livres/Mon livre"
        FakeClient.pages = {title: (title, 2)}
        body = self.resolve("https://en.wikipedia.org/wiki/Utilisateur:X/Livres/Mon_livre", "fr").json()
        self.assertEqual(body["kind"], "book")
        self.assertEqual(body["book_title"], "Mon livre")
        self.assertEqual([a["title"] for a in body["book"]["articles"]], ["Chat", "Chien"])
        self.assertEqual(body["book"]["subtitle"], "Sous-titre")
        self.assertTrue(body["book"]["unassigned_first"])
        self.assertIn(("book", title, "en"), FakeClient.calls)

    def test_title_text_follows_redirect_to_article(self):
        FakeClient.pages = {"chat": ("Chat", 0)}
        body = self.resolve("  chat  ", "de").json()
        self.assertEqual(body["kind"], "article")
        self.assertEqual(body["article"]["title"], "Chat")
        self.assertEqual(body["article"]["url"], "https://de.wikipedia.org/wiki/Chat")

    def test_book_page_title_text(self):
        title = "Livre:Animaux"
        FakeClient.pages = {title: (title, 108)}
        body = self.resolve(title).json()
        self.assertEqual(body["kind"], "book")
        self.assertEqual(body["book_title"], "Animaux")

    def test_unknown_text_falls_back_to_search(self):
        body = self.resolve("chats du monde").json()
        self.assertEqual(body["kind"], "search")
        self.assertEqual(body["results"][0]["title"], "Chat domestique")
        self.assertIn(("search", "chats du monde", "fr", "wikipedia"), FakeClient.calls)

    def test_handwritten_printable_version_becomes_a_wikibooks_book(self):
        title = "Hélices/Version imprimable"
        FakeClient.pages = {title: (title, 0)}
        FakeClient.wikitext = "{{Couverture de version imprimable|titre=Les hélices}}\n{{:Hélices/Couverture}}\n= <center>Rappels</center> =\n{{:Hélices/Rappels}}\n= Calculs =\n{{:Hélices/Calculs|x=1}}\n{{:Licence de documentation libre GNU}}"
        body = self.resolve("https://fr.wikibooks.org/wiki/H%C3%A9lices/Version_imprimable").json()
        self.assertEqual(body["kind"], "book")
        self.assertEqual(body["book_title"], "Les hélices")
        self.assertEqual(body["article"]["title"], title)
        self.assertEqual([a["title"] for a in body["book"]["articles"]], ["Hélices/Rappels", "Hélices/Calculs"])
        self.assertEqual({a["site"] for a in body["book"]["articles"]}, {"wikibooks"})
        self.assertEqual([c["title"] for c in body["book"]["chapters"]], ["Rappels", "Calculs"])

    def test_lua_printable_version_offers_the_summary_book(self):
        title = "Programmation C/Version imprimable"
        FakeClient.pages = {title: (title, 0)}
        FakeClient.wikitext = "{{imprimable}}"
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[("", ["Programmation C/Introduction", "Programmation C/Types"])])
        body = self.resolve("https://fr.wikibooks.org/wiki/Programmation_C/Version_imprimable").json()
        self.assertEqual(body["kind"], "subpages")
        self.assertEqual(body["article"]["title"], "Programmation C")
        self.assertEqual(body["book_title"], "Programmation C")
        self.assertIn(("subpages", "Programmation C", "fr", "wikibooks"), FakeClient.calls)

    def test_refused_addresses_are_counted_for_the_admin_page(self):
        main.refused_urls.clear()
        self.assertEqual(self.resolve("https://example.com/wiki/Chat").status_code, 422)
        self.assertEqual(self.resolve("https://example.com/wiki/Chat").status_code, 422)
        self.assertEqual(self.resolve("https://fr.wikipedia.org/wiki/Inexistant").status_code, 404)
        self.resolve("")
        entries = list(main.refused_urls.values())
        self.assertEqual([(entry["url"], entry["count"], entry["status"]) for entry in entries],
                         [("https://example.com/wiki/Chat", 2, 422), ("https://fr.wikipedia.org/wiki/Inexistant", 1, 404)])
        self.assertTrue(entries[0]["reason"])
        with patch.object(main, "REFUSED_URLS_KEEP", 1):
            self.resolve("https://example.com/autre")
        self.assertEqual(list(main.refused_urls), ["https://example.com/autre"])

    def test_unknown_url_is_404(self):
        self.assertEqual(self.resolve("https://fr.wikipedia.org/wiki/Inexistant").status_code, 404)

    def test_book_without_articles_is_422(self):
        FakeClient.pages = {"Livre:Vide": ("Livre:Vide", 108)}
        with patch.object(FakeClient, "get_book", lambda self, *a, **k: _empty_book()):
            self.assertEqual(self.resolve("Livre:Vide").status_code, 422)

    def test_invalid_inputs(self):
        self.assertEqual(self.resolve("https://example.com/wiki/Chat").status_code, 422)
        self.assertEqual(self.resolve("   ").status_code, 422)
        self.assertEqual(self.client.post("/api/sources/resolve", json={"input": ""}).status_code, 422)
        self.assertEqual(self.resolve("Chat", "FR!").status_code, 422)

    def test_wikisource_text_url(self):
        FakeClient.pages = {"論語/學而第一": ("論語/學而第一", 0)}
        body = self.resolve("https://zh.wikisource.org/wiki/%E8%AB%96%E8%AA%9E/%E5%AD%B8%E8%80%8C%E7%AC%AC%E4%B8%80").json()
        self.assertEqual(body["kind"], "article")
        self.assertEqual(body["article"]["site"], "wikisource")
        self.assertEqual(body["article"]["language"], "zh")
        self.assertTrue(body["article"]["url"].startswith("https://zh.wikisource.org/wiki/"))
        self.assertIn(("page", "論語/學而第一", "zh", "wikisource"), FakeClient.calls)

    def test_wikisource_author_page_is_an_article(self):
        FakeClient.pages = {"Auteur:François Rabelais": ("Auteur:François Rabelais", 102)}
        body = self.resolve("https://fr.wikisource.org/wiki/Auteur:Fran%C3%A7ois_Rabelais").json()
        self.assertEqual(body["kind"], "article")
        self.assertEqual(body["article"]["title"], "Auteur:François Rabelais")
        self.assertEqual(body["article"]["site"], "wikisource")
        self.assertNotIn("book", [call[0] for call in FakeClient.calls])

    def test_spanish_wikisource_author_namespace_106_is_an_article(self):
        FakeClient.pages = {"Autor:Miguel de Cervantes": ("Autor:Miguel de Cervantes", 106)}
        self.assertEqual(self.resolve("https://es.wikisource.org/wiki/Autor:Miguel_de_Cervantes").json()["kind"], "article")

    def test_wikisource_talk_page_is_422(self):
        FakeClient.pages = {"Discussion Auteur:Victor Hugo": ("Discussion Auteur:Victor Hugo", 103)}
        self.assertEqual(self.resolve("https://fr.wikisource.org/wiki/Discussion_Auteur:Victor_Hugo").status_code, 422)

    def test_wikisource_non_content_namespace_is_422(self):
        FakeClient.pages = {"Aide:Accueil": ("Aide:Accueil", 12)}
        response = self.resolve("https://fr.wikisource.org/wiki/Aide:Accueil")
        self.assertEqual(response.status_code, 422)
        self.assertIn("pages de contenu", response.json()["detail"])
        self.assertNotIn("book", [call[0] for call in FakeClient.calls])

    def test_book_structure_refuses_wikisource(self):
        response = self.client.post("/api/books/structure", json={"url": "https://fr.wikisource.org/wiki/Livre:X"})
        self.assertEqual(response.status_code, 422)

    def test_other_wikimedia_projects_by_url(self):
        for site, url, title in (
            ("wikibooks", "https://fr.wikibooks.org/wiki/Programmation_Python", "Programmation Python"),
            ("wikivoyage", "https://fr.wikivoyage.org/wiki/Lyon", "Lyon"),
            ("wikiversity", "https://fr.wikiversity.org/wiki/Alg%C3%A8bre_lin%C3%A9aire", "Algèbre linéaire"),
            ("wikiquote", "https://fr.wikiquote.org/wiki/Victor_Hugo", "Victor Hugo"),
            ("wiktionary", "https://fr.wiktionary.org/wiki/chat", "chat"),
            ("wikinews", "https://en.wikinews.org/wiki/Main_Page", "Main Page"),
        ):
            with self.subTest(site=site):
                FakeClient.pages = {title: (title, 0)}
                body = self.resolve(url).json()
                self.assertEqual(body["kind"], "article")
                self.assertEqual(body["article"]["site"], site)
                self.assertTrue(body["article"]["url"].startswith(f"https://{url.split('/')[2]}/wiki/"))
                self.assertEqual(FakeClient.calls[-1][3], site)

    def test_title_on_another_project_searches_that_project(self):
        FakeClient.pages = {"Programmation Python": ("Programmation Python", 0)}
        body = self.resolve("Programmation Python", "fr", "wikibooks").json()
        self.assertEqual(body["article"]["site"], "wikibooks")
        self.assertEqual(body["article"]["url"], "https://fr.wikibooks.org/wiki/Programmation_Python")
        body = self.resolve("Pyhton", "fr", "wikibooks").json()
        self.assertEqual(body["kind"], "search")
        self.assertIn(("search", "Pyhton", "fr", "wikibooks"), FakeClient.calls)

    def test_other_project_namespace_is_422(self):
        FakeClient.pages = {"Wikilivres:Accueil": ("Wikilivres:Accueil", 4)}
        self.assertEqual(self.resolve("https://fr.wikibooks.org/wiki/Wikilivres:Accueil").status_code, 422)
        self.assertNotIn("book", [call[0] for call in FakeClient.calls])

    def test_wikibooks_compilation_is_read_as_a_book(self):
        title = "Wikilivres:Compilations/Programmation C"
        FakeClient.pages = {title: (title, 4)}
        FakeClient.wikitext = "{{Compilation}}\n\n: [[Programmation C/Avant-propos|Avant-propos]]\n: [[Programmation C/Sommaire|Sommaire]]\n;Bases\n: [[Programmation C/Types de base|Types de base]]\n"
        body = self.resolve("https://fr.wikibooks.org/wiki/Wikilivres:Compilations/Programmation_C").json()
        self.assertEqual(body["kind"], "book")
        self.assertEqual(body["book_title"], "Programmation C")
        articles = body["book"]["articles"]
        self.assertEqual([article["title"] for article in articles], ["Programmation C/Avant-propos", "Programmation C/Sommaire", "Programmation C/Types de base"])
        self.assertEqual({(article["site"], article["language"]) for article in articles}, {("wikibooks", "fr")})
        self.assertEqual([chapter["title"] for chapter in body["book"]["chapters"]], ["Bases"])

    def test_project_discussion_with_links_is_still_refused(self):
        title = "Wikilivres:Le Bistro"
        FakeClient.pages = {title: (title, 4)}
        FakeClient.wikitext = "== Question ==\nJe cherche [[Programmation C]] et [[Programmation Python]].\n: Voir [[Aide:Livres]] ou [[Cosmologie]], merci.\n: [[Cosmologie]]\n"
        self.assertEqual(self.resolve("https://fr.wikibooks.org/wiki/Wikilivres:Le_Bistro").status_code, 422)

    def test_unknown_site_is_422(self):
        self.assertEqual(self.resolve("Chat", "fr", "wikidata").status_code, 422)
        self.assertEqual(self.resolve("https://commons.wikimedia.org/wiki/Main_Page").status_code, 422)

    def test_add_article_by_title_on_another_project(self):
        response = self.client.post("/api/articles", json={"title": "Lyon", "language": "fr", "site": "wikivoyage"})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["url"], "https://fr.wikivoyage.org/wiki/Lyon")
        self.assertEqual(response.json()["site"], "wikivoyage")

    def test_wikibooks_table_of_contents_offers_the_whole_book(self):
        FakeClient.pages = {"Programmation Python": ("Programmation Python", 0)}
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[
            ("Bases", ["Programmation Python/Variables", "Programmation Python/Boucles"]),
            ("Modules", ["Programmation Python/Modules"]),
        ])
        body = self.resolve("https://fr.wikibooks.org/wiki/Programmation_Python").json()
        self.assertEqual(body["kind"], "subpages")
        self.assertEqual((body["article"]["title"], body["article"]["site"]), ("Programmation Python", "wikibooks"))
        self.assertEqual(body["book_title"], "Programmation Python")
        articles = body["book"]["articles"]
        self.assertEqual([a["title"] for a in articles], ["Programmation Python/Variables", "Programmation Python/Boucles", "Programmation Python/Modules"])
        self.assertTrue(all(a["site"] == "wikibooks" and a["url"].startswith("https://fr.wikibooks.org/wiki/") for a in articles))
        self.assertEqual([c["title"] for c in body["book"]["chapters"]], ["Bases", "Modules"])
        self.assertEqual(body["book"]["chapters"][0]["article_keys"], ["wikibooks:fr:title:programmation python/variables", "wikibooks:fr:title:programmation python/boucles"])

    def test_wikibooks_table_of_contents_gives_its_pdf_version(self):
        FakeClient.pages = {"Cosmologie": ("Cosmologie", 0)}
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[("", ["Cosmologie/Univers", "Cosmologie/Étoiles"])])
        FakeClient.pdf_version = "https://fr.wikibooks.org/wiki/Fichier:Cosmologie-fr.pdf"
        body = self.resolve("https://fr.wikibooks.org/wiki/Cosmologie").json()
        self.assertEqual((body["kind"], body["pdf_version"]), ("subpages", FakeClient.pdf_version))
        self.assertIn(("pdf_version", "Cosmologie", "fr", "wikibooks"), FakeClient.calls)

    def test_printable_version_gives_the_pdf_version_of_its_book(self):
        title = "Hélices/Version imprimable"
        FakeClient.pages = {title: (title, 0)}
        FakeClient.wikitext = "{{:Hélices/Rappels}}\n{{:Hélices/Calculs}}"
        FakeClient.pdf_version = "https://fr.wikibooks.org/wiki/Fichier:H%C3%A9lices-fr.pdf"
        body = self.resolve("https://fr.wikibooks.org/wiki/H%C3%A9lices/Version_imprimable").json()
        self.assertEqual((body["kind"], body["pdf_version"]), ("book", FakeClient.pdf_version))
        self.assertIn(("pdf_version", "Hélices", "fr", "wikibooks"), FakeClient.calls)

    def test_wikisource_work_has_no_pdf_version(self):
        FakeClient.pages = {"Les Misérables": ("Les Misérables", 0)}
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[("", ["Les Misérables/Tome 1", "Les Misérables/Tome 2"])])
        body = self.resolve("https://fr.wikisource.org/wiki/Les_Mis%C3%A9rables").json()
        self.assertEqual((body["kind"], body["pdf_version"]), ("subpages", ""))
        self.assertFalse([call for call in FakeClient.calls if call[0] == "pdf_version"])

    def test_palette_url_adds_its_articles_with_its_groups_as_chapters(self):
        FakeClient.pages = {"Modèle:Palette Théobald": ("Modèle:Palette Théobald", 10)}
        body = self.resolve("https://fr.wikipedia.org/wiki/Mod%C3%A8le:Palette_Th%C3%A9obald").json()
        self.assertEqual(body["kind"], "palette")
        self.assertEqual(body["article"]["url"], "https://fr.wikipedia.org/wiki/Mod%C3%A8le:Palette_Th%C3%A9obald")
        self.assertEqual(body["book_title"], "Nicolas Théobald")
        self.assertEqual([a["title"] for a in body["book"]["articles"]], ["Nicolas Théobald", "Premier livre", "Second livre"])
        self.assertEqual([c["title"] for c in body["book"]["chapters"]], ["Œuvres"])
        self.assertTrue(body["book"]["unassigned_first"])
        self.assertIn(("navbox", "Modèle:Palette Théobald", "fr", "wikipedia"), FakeClient.calls)

    def test_template_that_is_not_a_palette_is_422(self):
        FakeClient.pages = {"Modèle:Infobox": ("Modèle:Infobox", 10)}
        with patch.object(FakeClient, "get_navbox", AsyncMock(side_effect=ValueError("Le modèle « Modèle:Infobox » n’est pas une palette de navigation."))):
            response = self.resolve("Modèle:Infobox")
        self.assertEqual(response.status_code, 422)
        self.assertIn("pas une palette", response.json()["detail"])

    def test_wikibooks_page_without_subpages_is_an_article(self):
        FakeClient.pages = {"Programmation Python/Variables": ("Programmation Python/Variables", 0)}
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[("", ["Programmation Python/Variables/Exemple"])])
        body = self.resolve("Programmation Python/Variables", site="wikibooks").json()
        self.assertEqual(body["kind"], "article")

    def test_wikisource_work_offers_the_whole_work(self):
        FakeClient.pages = {"史記": ("史記", 0)}
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[("本紀", ["史記/卷001", "史記/卷002"]), ("列傳", ["史記/卷061"])])
        body = self.resolve("https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98").json()
        self.assertEqual(body["kind"], "subpages")
        self.assertEqual(FakeClient.calls[-1], ("subpages", "史記", "zh", "wikisource"))
        self.assertTrue(all(a["site"] == "wikisource" for a in body["book"]["articles"]))
        self.assertEqual([c["title"] for c in body["book"]["chapters"]], ["本紀", "列傳"])

    def test_wikisource_author_page_never_looks_for_a_table_of_contents(self):
        FakeClient.pages = {"Auteur:Victor Hugo": ("Auteur:Victor Hugo", 102)}
        self.assertEqual(self.resolve("https://fr.wikisource.org/wiki/Auteur:Victor_Hugo").json()["kind"], "article")
        self.assertNotIn("subpages", [call[0] for call in FakeClient.calls])

    def test_other_projects_never_look_for_a_table_of_contents(self):
        FakeClient.pages = {"Lyon": ("Lyon", 0)}
        self.assertEqual(self.resolve("Lyon", site="wikivoyage").json()["kind"], "article")
        self.assertNotIn("subpages", [call[0] for call in FakeClient.calls])

    def test_wikipedia_unreachable_is_502(self):
        FakeClient.fail = True
        self.assertEqual(self.resolve("Chat").status_code, 502)


async def _empty_book():
    return WikipediaBook(subtitle="", chapters=[])



class ParseSourceLineTest(unittest.TestCase):
    def test_same_reading_as_the_sources_field(self):
        cases = {
            "Chat": ("Chat", "fr", "wikipedia"),
            "b:Programmation Python": ("Programmation Python", "fr", "wikibooks"),
            "[[voy:en:Lyon]]": ("Lyon", "en", "wikivoyage"),
            "fr:wikt:chat": ("chat", "fr", "wiktionary"),
            "nl:Kat": ("Kat", "nl", "wikipedia"),
            "* https://fr.wikibooks.org/wiki/Cosmologie": ("https://fr.wikibooks.org/wiki/Cosmologie", "fr", "wikipedia"),
            "2) b:Cosmologie": ("Cosmologie", "fr", "wikibooks"),
            "[Cosmologie](https://fr.wikibooks.org/wiki/Cosmologie)": ("https://fr.wikibooks.org/wiki/Cosmologie", "fr", "wikipedia"),
            "Paris: histoire": ("Paris: histoire", "fr", "wikipedia"),
        }
        for line, expected in cases.items():
            with self.subTest(line=line):
                self.assertEqual(main.parse_source_line(line, "fr"), expected)
        self.assertIsNone(main.parse_source_line("  - ", "fr"))


class PdfFromSourceTest(unittest.TestCase):
    def setUp(self):
        FakeClient.pages = {"Chat": ("Chat", 0), "Cosmologie": ("Cosmologie", 0)}
        FakeClient.calls = []
        FakeClient.fail = False
        FakeClient.subpage_book = WikipediaBook(subtitle="", chapters=[("Bases", ["Cosmologie/Univers", "Cosmologie/Étoiles"]), ("Suite", ["Cosmologie/Galaxies"])])
        FakeClient.pdf_version = ""
        self.patches = [
            patch.object(main, "MediaWikiClient", FakeClient),
            patch.object(main, "_create_pdf_response", AsyncMock(return_value=Response(b"%PDF-1.7", media_type="application/pdf"))),
        ]
        self.created = [p.start() for p in self.patches][1]
        self.client = TestClient(main.app)

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def project(self, **params):
        response = self.client.get("/api/pdf/from-source", params=params)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.content, b"%PDF-1.7")
        project, language = self.created.await_args.args
        return project, language

    def test_whole_subpage_book_without_its_contents_page(self):
        project, language = self.project(source="https://fr.wikibooks.org/wiki/Cosmologie", language="en")
        self.assertEqual(language, "en")
        self.assertEqual([a.title for a in project.main_articles], ["Cosmologie/Univers", "Cosmologie/Étoiles", "Cosmologie/Galaxies"])
        self.assertEqual([c.title for c in project.chapters], ["Bases", "Suite"])
        self.assertEqual(project.book_title, "Cosmologie")
        self.assertFalse(project.unassigned_first)

    def test_summary_puts_the_contents_page_first(self):
        project, _ = self.project(source="b:Cosmologie", summary="1")
        self.assertEqual(project.main_articles[0].title, "Cosmologie")
        self.assertEqual(project.main_articles[0].site, "wikibooks")
        self.assertTrue(project.unassigned_first)

    def test_several_sources_in_order_without_duplicates(self):
        project, _ = self.project(source=["Chat", "b:Cosmologie", "Chat"])
        self.assertEqual([a.title for a in project.main_articles][:2], ["Chat", "Cosmologie/Univers"])
        self.assertEqual(len(project.main_articles), 4)
        self.assertTrue(project.unassigned_first)
        self.assertEqual(project.book_title, "Cosmologie")

    def test_wikibooks_book_with_a_pdf_version_is_that_file(self):
        FakeClient.pdf_version = "https://fr.wikibooks.org/wiki/Fichier:Cosmologie-fr.pdf"
        project, _ = self.project(source="b:Cosmologie", summary="1")
        self.assertEqual(project.main_articles, [])
        self.assertEqual([(d.title, d.kind, d.url, d.pdf_version) for d in project.uploaded_documents], [("Cosmologie", "pdf", FakeClient.pdf_version, True)])
        self.assertEqual(project.book_title, "Cosmologie")

    def test_pdf_version_keeps_its_place_among_other_sources(self):
        FakeClient.pdf_version = "https://fr.wikibooks.org/wiki/Fichier:Cosmologie-fr.pdf"
        project, _ = self.project(source=["b:Cosmologie", "Chat", "b:Cosmologie"])
        self.assertEqual([a.title for a in project.main_articles], ["Chat"])
        self.assertEqual(len(project.uploaded_documents), 1)
        self.assertEqual(project.article_order, [project.uploaded_documents[0].key, project.main_articles[0].key])

    def test_palette_source(self):
        FakeClient.pages = {"Modèle:Palette Théobald": ("Modèle:Palette Théobald", 10)}
        project, _ = self.project(source="[[Modèle:Palette Théobald]]")
        self.assertEqual([a.title for a in project.main_articles], ["Nicolas Théobald", "Premier livre", "Second livre"])
        self.assertEqual([c.title for c in project.chapters], ["Œuvres"])
        self.assertEqual(project.book_title, "Nicolas Théobald")
        self.assertTrue(project.unassigned_first)

    def test_wiki_language_for_titles(self):
        FakeClient.pages = {"Kat": ("Kat", 0)}
        project, language = self.project(source="Kat", wiki="nl")
        self.assertEqual((project.main_articles[0].language, language), ("nl", "en"))

    def test_without_language_titles_are_english_and_sources_french(self):
        FakeClient.pages = {"Kat": ("Kat", 0)}
        for params, expected in (({}, ("fr", "en")), ({"language": "de"}, ("de", "de")), ({"language": "de", "wiki": "nl"}, ("nl", "de"))):
            with self.subTest(params=params):
                project, language = self.project(source="Kat", **params)
                self.assertEqual((project.main_articles[0].language, language), expected)

    def test_unknown_source_and_missing_parameter(self):
        response = self.client.get("/api/pdf/from-source", params={"source": "Inexistant"})
        self.assertEqual(response.status_code, 404)
        self.assertIn("Inexistant", response.json()["detail"])
        self.assertEqual(self.client.get("/api/pdf/from-source").status_code, 422)
        self.created.assert_not_awaited()


class BookWikitextEndpointTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(main.app)

    def test_pasted_book_page_becomes_a_book(self):
        response = self.client.post("/api/books/from-wikitext", json={"wikitext": "== Ports ==\n=== Guide ===\n:[[Brest]]\n;Finistère\n:[[Concarneau]]", "language": "fr"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["kind"], "book")
        self.assertEqual(data["book_title"], "Ports")
        self.assertEqual(data["book"]["subtitle"], "Guide")
        self.assertEqual([article["title"] for article in data["book"]["articles"]], ["Brest", "Concarneau"])
        self.assertEqual(data["book"]["articles"][0]["url"], "https://fr.wikipedia.org/wiki/Brest")
        self.assertEqual([chapter["title"] for chapter in data["book"]["chapters"]], ["Finistère"])
        self.assertTrue(data["book"]["unassigned_first"])

    def test_pasted_printable_version_becomes_a_wikibooks_book(self):
        response = self.client.post("/api/books/from-wikitext", json={"wikitext": "= Avant-propos =\n{{:Mon livre/Avant-propos}}\n= Chapitre 1 =\n{{:Mon livre/Chapitre 1}}\n{{:Licence de documentation libre GNU}}", "language": "fr"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual([(article["title"], article["site"]) for article in data["book"]["articles"]], [("Mon livre/Avant-propos", "wikibooks"), ("Mon livre/Chapitre 1", "wikibooks")])
        self.assertTrue(data["book"]["articles"][0]["url"].startswith("https://fr.wikibooks.org/wiki/"))
        self.assertEqual([chapter["title"] for chapter in data["book"]["chapters"]], ["Avant-propos", "Chapitre 1"])
        self.assertEqual(data["book_title"], "")

    def test_text_without_article_or_bad_language_is_refused(self):
        self.assertEqual(self.client.post("/api/books/from-wikitext", json={"wikitext": ";Chapitre seul"}).status_code, 422)
        self.assertEqual(self.client.post("/api/books/from-wikitext", json={"wikitext": ":[[Brest]]", "language": "FR!"}).status_code, 422)


if __name__ == "__main__":
    unittest.main()
