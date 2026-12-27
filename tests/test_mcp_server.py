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

import asyncio
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest
from io import BytesIO
from pathlib import Path
from typing import get_args
from unittest.mock import patch

try:
    import weasyprint  # noqa: F401
except Exception:
    fake = types.ModuleType("weasyprint")
    fake.HTML = lambda *a, **k: None
    sys.modules["weasyprint"] = fake

import httpx
from mcp import Client
from reportlab.pdfgen import canvas

import app.main as main
from app.models import Article, BookChapter, BookImage, Project, SourceResolution, UploadedDocument
from app.request_limits import CLIENT_HEADER
from app.wikipedia_api import MediaWikiError, WikipediaBook
from mcp_server import server as mcp_module

ROOT = Path(__file__).parent.parent

COVERED = {
    ("GET", "/api/search"): ("search_articles", {"query": "query", "language": "language", "limit": "limit", "site": "site", "languages": "languages"}),
    ("GET", "/api/articles/intro"): ("get_article_intro", {"title": "title", "language": "language", "site": "site"}),
    ("GET", "/api/version"): ("service_info", {}),
    ("POST", "/api/sources/resolve"): ("add_sources", {"input": "sources", "language": "language", "site": "site", "languages": None}),
    ("POST", "/api/books/from-wikitext"): ("add_wikitext", {"wikitext": "wikitext", "language": "language"}),
    ("POST", "/api/explore"): ("explore_links", {"project": "book_path", "max_depth": "max_depth", "max_articles": "max_articles"}),
    ("POST", "/api/books/volumes"): ("plan_volumes", {"language": "language"}),
    ("POST", "/api/pdf/stream"): ("generate_pdf", {"language": "language", "volume": "volume"}),
}
NOT_EXPOSED = {
    ("GET", "/health"): "service_info answers the same question",
    ("GET", "/api/stats/hourly"): "statistics page of the maintainers",
    ("POST", "/api/articles"): "add_sources, which also checks that the page exists",
    ("POST", "/api/books/import"): "add_sources reads book pages",
    ("POST", "/api/books/structure"): "add_sources reads book pages",
    ("POST", "/api/pdf"): "generate_pdf, with progress",
    ("GET", "/api/pdf/from-source"): "add_sources then generate_pdf",
    ("GET", "/api/pdf/from-json"): "generate_pdf reads the book file",
    ("POST", "/api/pdf/from-json"): "generate_pdf reads the book file",
    ("POST", "/api/pdf/from-wikitext"): "add_wikitext then generate_pdf",
    ("POST", "/api/books/generate"): "add_sources then generate_pdf",
    ("GET", "/api/books/generate-from-wikipedia-book"): "add_sources then generate_pdf",
    ("POST", "/api/books/generate-from-wikipedia-book"): "add_sources then generate_pdf",
}
HANDLED_FIELDS = {
    Article: {"page_id", "title", "language", "site", "url", "summary", "origin_title", "depth", "selected"},
    UploadedDocument: {"id", "title", "kind", "mime_type", "data_base64", "url", "pdf_version", "selected"},
    BookImage: {"title", "mime_type", "data_base64", "url"},
    SourceResolution: {"kind", "article", "book", "book_title", "results", "pdf_version"},
}
HANDLED_KINDS = {
    Article.model_fields["site"].annotation: {"wikipedia", "wikisource", "wikibooks", "wikivoyage", "wikiversity", "wikiquote", "wiktionary", "wikinews"},
    SourceResolution.model_fields["kind"].annotation: {"article", "book", "subpages", "palette", "search"},
    UploadedDocument.model_fields["kind"].annotation: {"image", "pdf", "html"},
}
ADVICE = "Every feature of the service must be usable through mcp_server/server.py (CLAUDE.md, « Serveur MCP »): expose it in a tool, then update this table."


def _make_pdf():
    buffer = BytesIO()
    pdf_canvas = canvas.Canvas(buffer, pagesize=(400, 600))
    pdf_canvas.drawString(50, 500, "page body")
    pdf_canvas.showPage()
    pdf_canvas.save()
    return buffer.getvalue()


class FakeWikimedia:
    pdf_version = ""
    fail = False
    on_wait = None

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def get_page(self, title, language, site="wikipedia"):
        if title.startswith("Livre:"):
            return title, 104
        return None if title == "Inconnu" else (title, 0)

    async def get_book(self, title, language, limit=200):
        return WikipediaBook(subtitle="Sous-titre", chapters=[("", ["Chat"]), ("Canidés", ["Chien", "Loup"])])

    async def get_subpage_book(self, title, language, site, limit=500):
        return WikipediaBook(subtitle="", chapters=[("Partie", [f"{title}/Un", f"{title}/Deux"])])

    async def get_pdf_version(self, title, language, site):
        return FakeWikimedia.pdf_version

    async def search(self, query, language, limit, site="wikipedia"):
        return [{"page_id": 1, "title": "Chat domestique", "snippet": "", "url": "https://fr.wikipedia.org/wiki/Chat_domestique"}]

    async def get_intro_and_creator(self, title, language, site="wikipedia"):
        return "Introduction", "Auteur"

    async def get_links(self, title, language, site="wikipedia"):
        return ["Chien", "Tigre"]

    async def get_article_pdf(self, title, language, paper, site="wikipedia"):
        if FakeWikimedia.fail:
            raise MediaWikiError(f"PDF indisponible pour {title}")
        return _make_pdf()


class RecordingTransport(httpx.AsyncBaseTransport):
    def __init__(self):
        self.inner = httpx.ASGITransport(app=main.app)
        self.calls = []
        self.answers = []

    async def handle_async_request(self, request):
        self.calls.append((request.method, request.url.path))
        self.last = request
        if self.answers:
            answer = self.answers.pop(0)
            if isinstance(answer, Exception):
                raise answer
            return answer
        return await self.inner.handle_async_request(request)


class McpServerTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        FakeWikimedia.pdf_version = ""
        FakeWikimedia.fail = False
        self.transport = RecordingTransport()
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name).resolve()
        self.book = str(self.folder / "livre.json")
        for active in (
            patch.object(main, "MediaWikiClient", FakeWikimedia),
            patch.object(main, "generate_pdf", lambda html: _make_pdf()),
            patch.object(main, "ISOLATE_ASSEMBLY", False),
            patch.object(mcp_module, "transport", self.transport),
        ):
            active.start()
            self.addCleanup(active.stop)

    async def call(self, name, progress=None, **arguments):
        async with Client(mcp_module.server) as client:
            result = await client.call_tool(name, arguments, progress_callback=progress)
        text = "".join(block.text for block in result.content)
        if result.is_error:
            raise AssertionError(text)
        content = result.structured_content
        return content["result"] if set(content) == {"result"} else content

    async def refused(self, name, **arguments):
        with self.assertRaises(AssertionError) as caught:
            await self.call(name, **arguments)
        self.assertNotEqual(str(caught.exception), f"Error executing tool {name}")
        return str(caught.exception)

    async def new_book(self, *sources, **options):
        await self.call("create_book", book_path=self.book)
        if sources:
            return await self.call("add_sources", book_path=self.book, sources=list(sources), language="fr", **options)

    def saved(self):
        return json.loads(Path(self.book).read_text(encoding="utf-8"))["projects"][0]

    async def test_every_tool_reaches_the_route_it_covers(self):
        await self.new_book("Chat")
        await self.call("search_articles", query="Chat", language="fr")
        await self.call("get_article_intro", title="Chat", language="fr")
        await self.call("service_info")
        await self.call("add_wikitext", book_path=self.book, wikitext="; Félins\n: [[Lion]]", language="fr")
        await self.call("explore_links", book_path=self.book)
        await self.call("plan_volumes", book_path=self.book, language="fr")
        await self.call("generate_pdf", book_path=self.book, output_path=str(self.folder / "livre.pdf"), language="fr")
        self.assertEqual(set(self.transport.calls), set(COVERED))

    async def test_book_page_brings_its_chapters_and_title(self):
        result = await self.new_book("Livre:Animaux")
        self.assertEqual(result["results"][0]["added"], ["Chat", "Chien", "Loup"])
        book = await self.call("read_book", book_path=self.book)
        self.assertEqual(book["settings"]["book_title"], "Animaux")
        self.assertEqual([(group["chapter"], [item["title"] for item in group["items"]]) for group in book["contents"]], [(None, ["Chat"]), ("Canidés", ["Chien", "Loup"])])

    async def test_sources_already_there_unknown_or_refused(self):
        await self.new_book("Chat")
        result = await self.call("add_sources", book_path=self.book, sources=["Chat", "Inconnu", "https://example.com/x", "Chien"], language="fr")
        same, unknown, refused, added = result["results"]
        self.assertEqual((same["added"], same["already_in_book"]), ([], 1))
        self.assertEqual(unknown["suggestions"][0]["title"], "Chat domestique")
        self.assertIn("HTTP 422", refused["error"])
        self.assertEqual(added["added"], ["Chien"])
        self.assertEqual([article["title"] for article in self.saved()["main_articles"]], ["Chat", "Chien"])

    async def test_table_of_contents_choices(self):
        for choice, titles in (("exclude", ["Python/Un", "Python/Deux"]), ("include", ["Python", "Python/Un", "Python/Deux"]), ("only", ["Python"])):
            with self.subTest(choice=choice):
                Path(self.book).unlink(missing_ok=True)
                await self.new_book("Python", site="wikibooks", contents_page=choice)
                book = await self.call("read_book", book_path=self.book)
                self.assertEqual([item["title"] for group in book["contents"] for item in group["items"]], titles)

    async def test_official_pdf_version_replaces_the_pages(self):
        FakeWikimedia.pdf_version = "https://upload.wikimedia.org/Python-fr.pdf"
        await self.new_book("Python", site="wikibooks")
        saved = self.saved()
        self.assertEqual(saved["main_articles"], [])
        self.assertTrue(saved["uploaded_documents"][0]["pdf_version"])

    async def test_parallel_edits_keep_every_source(self):
        await self.new_book()
        titles = [f"Page {number}" for number in range(8)]
        await asyncio.gather(*(self.call("add_sources", book_path=self.book, sources=[title], language="fr") for title in titles))
        self.assertEqual({article["title"] for article in self.saved()["main_articles"]}, set(titles))

    async def test_update_book_changes_only_the_given_settings(self):
        await self.new_book("Chat", "Chien")
        settings = {"book_title": "Animaux", "cover_color": "#112233", "chapters": [{"title": "Tous", "article_keys": ["fr:title:chien", "fr:title:chat"]}], "article_order": ["fr:title:chien", "fr:title:chat"]}
        await self.call("update_book", book_path=self.book, settings=settings)
        await self.call("update_book", book_path=self.book, settings={"page_format": "A5"})
        saved = self.saved()
        self.assertEqual((saved["book_title"], saved["name"], saved["cover_color"], saved["page_format"]), ("Animaux", "Animaux", "#112233", "A5"))
        book = await self.call("read_book", book_path=self.book)
        self.assertEqual([item["title"] for item in book["contents"][0]["items"]], ["Chien", "Chat"])

    async def test_update_book_refuses_unknown_settings_and_keys(self):
        await self.new_book("Chat")
        before = Path(self.book).read_bytes()
        for settings in ({"titre": "x"}, {"page_format": "B5"}, {"article_order": ["fr:title:lion"]}, {"volume_breaks": ["before:x"]}, {"toc_position": "before:x"}, {}):
            with self.subTest(settings=settings):
                await self.refused("update_book", book_path=self.book, settings=settings)
        self.assertEqual(Path(self.book).read_bytes(), before)

    async def test_remove_items_cleans_every_reference(self):
        await self.new_book("Livre:Animaux")
        await self.call("update_book", book_path=self.book, settings={"volume_breaks": ["before:fr:title:chien"], "toc_position": "before:fr:title:chien"})
        await self.call("remove_items", book_path=self.book, keys=["fr:title:chien"])
        self.assertNotIn("chien", json.dumps(self.saved()).lower())
        self.assertIn("Unknown item keys", await self.refused("remove_items", book_path=self.book, keys=["fr:title:chien"]))

    async def test_documents_and_backgrounds(self):
        await self.new_book("Chat")
        local = self.folder / "annexe.pdf"
        local.write_bytes(_make_pdf())
        secret = self.folder / "secret.txt"
        secret.write_text("x")
        first = await self.call("add_document", book_path=self.book, file_path=str(local))
        for url, kind in (("https://example.com/carte.png", "image"), ("https://example.com/doc.pdf", "pdf"), ("https://example.com/page", "html")):
            self.assertEqual((await self.call("add_document", book_path=self.book, url=url))["kind"], kind)
        self.assertEqual(first["kind"], "pdf")
        self.assertIn("already in the book", await self.refused("add_document", book_path=self.book, url="https://example.com/page"))
        self.assertIn("not an accepted file type", await self.refused("add_document", book_path=self.book, file_path=str(secret)))
        self.assertIn("either url or file_path", await self.refused("add_document", book_path=self.book))
        self.assertIn("url", await self.refused("add_document", book_path=self.book, url="http://example.com/a.png"))
        await self.call("set_background_image", book_path=self.book, page="cover", url="https://example.com/fond.jpg")
        self.assertEqual(self.saved()["cover_image"]["url"], "https://example.com/fond.jpg")
        book = await self.call("read_book", book_path=self.book)
        self.assertNotIn(self.saved()["uploaded_documents"][0]["data_base64"], json.dumps(book))
        await self.call("set_background_image", book_path=self.book, page="cover")
        self.assertIsNone(self.saved()["cover_image"])

    async def test_explore_links_leaves_the_book_unchanged(self):
        await self.new_book("Chat", "Chien")
        before = Path(self.book).read_bytes()
        found = await self.call("explore_links", book_path=self.book, keys=["fr:title:chat"])
        self.assertEqual([page["title"] for page in found], ["Tigre"])
        self.assertEqual(Path(self.book).read_bytes(), before)

    async def test_book_saved_by_the_web_application(self):
        article = {"title": "Chat", "language": "fr", "url": "https://fr.wikipedia.org/wiki/Chat", "page_id": 7, "selected": True}
        suggestion = article | {"title": "Lion", "page_id": 8, "selected": False}
        payload = {"format": "wikipedia2book-workspace", "version": 1, "projects": [{"id": "x", "name": "Animaux", "main_articles": [], "discovered_articles": [article, suggestion]}]}
        Path(self.book).write_text(json.dumps(payload), encoding="utf-8")
        result = await self.call("add_sources", book_path=self.book, sources=["Chat"], language="fr")
        self.assertEqual((result["articles"], result["results"][0]["already_in_book"]), (1, 1))
        self.assertEqual(self.saved()["discovered_articles"], [])

    async def test_generate_pdf_reports_progress_and_writes_the_file(self):
        await self.new_book("Chat", "Chien")
        target = self.folder / "livre.pdf"
        steps = []

        async def progress(value, total, message):
            steps.append((value, total, message))

        result = await self.call("generate_pdf", progress, book_path=self.book, output_path=str(target), language="fr")
        self.assertTrue(target.read_bytes().startswith(b"%PDF"))
        self.assertEqual(result["size_bytes"], target.stat().st_size)
        self.assertTrue(steps)
        self.assertEqual([step[0] for step in steps], sorted({step[0] for step in steps}))
        self.assertIn("already exists", await self.refused("generate_pdf", book_path=self.book, output_path=str(target), language="fr"))
        self.assertEqual(sorted(os.listdir(self.folder)), ["livre.json", "livre.pdf"])

    async def test_generate_pdf_failures_leave_no_file(self):
        await self.new_book("Chat")
        arguments = {"book_path": self.book, "output_path": str(self.folder / "livre.pdf"), "language": "fr"}
        FakeWikimedia.fail = True
        self.assertIn("PDF indisponible pour Chat", await self.refused("generate_pdf", **arguments))
        FakeWikimedia.fail = False
        self.transport.answers = [httpx.Response(200, content=b'{"type": "done", "size": 100}\n%PDF')]
        self.assertIn("before the end", await self.refused("generate_pdf", **arguments))
        self.transport.answers = [httpx.ConnectError("x")]
        self.assertIn("unreachable", await self.refused("generate_pdf", **arguments))
        self.assertIn("HTTP 422", await self.refused("generate_pdf", **{**arguments, "language": "xx"}))
        self.assertEqual(os.listdir(self.folder), ["livre.json"])

    async def test_generate_pdf_waits_when_the_server_limits_requests(self):
        await self.new_book("Chat")
        self.transport.answers = [httpx.Response(429, headers={"Retry-After": "7"}, json={"detail": {"message": "Trop de générations"}})]
        waited = []

        async def sleep(seconds):
            waited.append(seconds)

        with patch.object(mcp_module.asyncio, "sleep", sleep):
            await self.call("generate_pdf", book_path=self.book, output_path=str(self.folder / "livre.pdf"), language="fr")
        self.assertIn(7, waited)
        self.assertRegex(self.transport.last.headers["x-wikipedia2book-client"], r"^[A-Za-z0-9-]{8,64}$")

    async def test_book_above_the_limit_is_generated_by_volume(self):
        await self.new_book("Chat", "Chien")
        with patch.object(main, "ARTICLE_LIMIT", 1):
            plan = await self.call("plan_volumes", book_path=self.book, language="fr")
            self.assertEqual(len(plan["volumes"]), 2)
            arguments = {"book_path": self.book, "output_path": str(self.folder / "v2.pdf"), "language": "fr"}
            self.assertIn("volume = 1 to 2", await self.refused("generate_pdf", **arguments))
            await self.call("generate_pdf", **arguments, volume=2)

    async def test_paths(self):
        self.assertIn("absolute path", await self.refused("create_book", book_path="livre.json"))
        self.assertIn(".json", await self.refused("create_book", book_path=str(self.folder / "livre.txt")))
        self.assertIn("does not exist", await self.refused("read_book", book_path=self.book))
        Path(self.book).write_text("{", encoding="utf-8")
        self.assertIn("not valid JSON", await self.refused("read_book", book_path=self.book))
        self.assertIn("already exists", await self.refused("create_book", book_path=self.book))
        await self.call("create_book", book_path=self.book, overwrite=True)


class McpCoverageTest(unittest.TestCase):
    schema = main.app.openapi()

    def routes(self):
        return {(method.upper(), path): operation for path, operations in self.schema["paths"].items() for method, operation in operations.items()}

    def test_server_starts_with_its_own_requirements_only(self):
        blocked = ("fastapi", "weasyprint", "pypdf", "pymupdf", "fitz", "reportlab", "PIL")
        code = f"import sys\nfor name in {blocked!r}: sys.modules[name] = None\nimport mcp_server.server"
        result = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(mcp_module.CLIENT_HEADER, CLIENT_HEADER)

    def test_every_api_route_is_exposed_or_explained(self):
        self.assertEqual(set(self.routes()), set(COVERED) | set(NOT_EXPOSED), ADVICE)

    def test_every_parameter_of_the_covered_routes_is_exposed(self):
        async def schemas():
            async with Client(mcp_module.server) as client:
                return {tool.name: set(tool.input_schema["properties"]) for tool in (await client.list_tools()).tools}

        tools = asyncio.run(schemas())
        for route, (tool, parameters) in COVERED.items():
            operation = self.routes()[route]
            names = {parameter["name"] for parameter in operation.get("parameters", [])}
            body = operation.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {}).get("$ref", "").rsplit("/", 1)[-1]
            if body and not body.startswith("Project") or body == "ProjectExplorationRequest":
                names |= set(self.schema["components"]["schemas"][body]["properties"])
            with self.subTest(route=route):
                self.assertEqual(names, set(parameters), ADVICE)
                self.assertLessEqual({name for name in parameters.values() if name}, tools[tool])

    def test_every_book_field_is_a_setting_or_has_its_own_tool(self):
        settings = set(mcp_module.BookSettings.model_fields)
        self.assertEqual(settings | set(mcp_module.MANAGED_FIELDS), set(Project.model_fields))
        self.assertLessEqual({"chapters", "book_title", "volume_breaks", "toc_position"}, settings)
        self.assertLessEqual(set(BookChapter.model_fields), set(mcp_module.BookSettings.model_json_schema()["$defs"]["BookChapter"]["properties"]))

    def test_every_model_field_and_kind_is_handled(self):
        for model, fields in HANDLED_FIELDS.items():
            with self.subTest(model=model.__name__):
                self.assertEqual(set(model.model_fields), fields, ADVICE)
        for kinds, handled in HANDLED_KINDS.items():
            self.assertEqual(set(get_args(kinds)), handled, ADVICE)

    def test_guide_presents_every_tool_in_both_languages(self):
        guide = (ROOT / "docs" / "mcp.md").read_text(encoding="utf-8")
        english, french = guide.split("## Français")
        for tool in asyncio.run(mcp_module.server.list_tools()):
            with self.subTest(tool=tool.name):
                self.assertTrue(tool.description)
                self.assertIn(f"`{tool.name}`", english, ADVICE)
                self.assertIn(f"`{tool.name}`", french, ADVICE)


if __name__ == "__main__":
    unittest.main()
