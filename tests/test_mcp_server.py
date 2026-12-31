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

import json
import logging
import subprocess
import sys
import types
import unittest
import zlib
from base64 import urlsafe_b64encode
from io import BytesIO
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

try:
    import weasyprint  # noqa: F401
except Exception:
    fake = types.ModuleType("weasyprint")
    fake.HTML = lambda *a, **k: None
    sys.modules["weasyprint"] = fake

from fastapi.testclient import TestClient
from reportlab.pdfgen import canvas

import app.main as main
from app import book_link
from app.book_link import BookLinkError, decode_book, encode_book
from app.mcp_server import INSTRUCTIONS, NOT_TOOLS, api_tools
from app.models import Project
from app.request_limits import GENERATION_PATHS

ROOT = Path(__file__).parent.parent
ARTICLES = [
    {"title": "Crêpe", "language": "fr", "url": "https://fr.wikipedia.org/wiki/Cr%C3%AApe", "selected": True, "summary": "x" * 500},
    {"title": "Lyon", "language": "en", "site": "wikivoyage", "url": "https://en.wikivoyage.org/wiki/Lyon", "page_id": 12, "selected": True},
    {"title": "Absent", "language": "fr", "url": "https://fr.wikipedia.org/wiki/Absent"},
]
BOOK = {
    "name": "Voyages",
    "book_title": "Crêpes & été / 1",
    "description": "Note de couverture",
    "introduction": "Bonjour\n\n« monde »",
    "main_articles": ARTICLES,
    "uploaded_documents": [{"id": "doc1", "title": "Carte", "kind": "image", "url": "https://example.com/carte.png"}],
    "chapters": [{"id": "c1", "title": "Un", "article_keys": ["fr:title:crêpe", "doc:doc1", "fr:title:absent"]}, {"id": "c2", "title": "Deux", "article_keys": ["wikivoyage:en:12"]}],
    "article_order": ["wikivoyage:en:12", "fr:title:absent", "fr:title:crêpe"],
    "toc_position": "before:chapter:c2",
    "page_format": "A5",
    "margin_top_mm": 7,
    "page_numbers": False,
}


def _make_pdf():
    buffer = BytesIO()
    pdf_canvas = canvas.Canvas(buffer, pagesize=(400, 600))
    pdf_canvas.drawString(50, 500, "page body")
    pdf_canvas.showPage()
    pdf_canvas.save()
    return buffer.getvalue()


class FakeWikimedia:
    on_wait = None

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def get_page(self, title, language, site="wikipedia"):
        return title, 0

    async def get_article_pdf(self, title, language, paper, site="wikipedia"):
        return _make_pdf()


def _packed(text):
    return urlsafe_b64encode(zlib.compress(text.encode())).decode().rstrip("=")


class McpEndpointTest(unittest.TestCase):
    def setUp(self):
        for active in (
            patch.object(main, "MediaWikiClient", FakeWikimedia),
            patch.object(main, "generate_pdf", lambda html: _make_pdf()),
            patch.object(main, "ISOLATE_ASSEMBLY", False),
        ):
            active.start()
            self.addCleanup(active.stop)
        self.client = TestClient(main.app)
        self.client.__enter__()
        self.addCleanup(self.client.__exit__, None, None, None)

    def send(self, method, params):
        response = self.client.post(
            "/mcp",
            headers={"Accept": "application/json, text/event-stream", "Host": "books.example.org", "X-Forwarded-Proto": "https"},
            json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
        )
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()["result"]

    def call(self, name, failed=False, **arguments):
        result = self.send("tools/call", {"name": name, "arguments": arguments})
        text = result["content"][0]["text"]
        self.assertEqual(result.get("isError", False), failed, text)
        return text

    def test_connection_gives_the_instructions(self):
        result = self.send("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test", "version": "1"}})
        self.assertEqual((result["serverInfo"]["name"], result["serverInfo"]["version"]), ("wikipedia2book", main.VERSION))
        self.assertEqual(result["instructions"], INSTRUCTIONS)

    def test_tools_are_listed_with_their_schema(self):
        tools = {tool["name"]: tool for tool in self.send("tools/list", {})["tools"]}
        self.assertLessEqual({"resolve_source", "search_articles", "plan_book_volumes", "create_pdf_link", "version"}, set(tools))
        self.assertLessEqual(set(Project.model_fields), set(tools["create_pdf_link"]["inputSchema"]["$defs"]["Project"]["properties"]))
        self.assertTrue(all(tool["annotations"]["readOnlyHint"] for tool in tools.values()))

    def test_from_a_source_to_the_pdf(self):
        found = json.loads(self.call("resolve_source", body={"input": "Crêpe", "language": "fr"}))
        body = {"name": "Crêpes", "book_title": "Crêpes / été", "main_articles": [found["article"]]}
        url = json.loads(self.call("create_pdf_link", body=body, language="fr"))["url"]
        self.assertTrue(url.startswith("https://books.example.org/api/pdf/from-link?"), url)
        response = self.client.get(url.removeprefix("https://books.example.org"))
        self.assertEqual((response.status_code, response.headers["content-type"]), (200, "application/pdf"), response.text[:200])
        self.assertTrue(response.content.startswith(b"%PDF"))

    def test_link_for_one_volume(self):
        articles = [{"title": f"Page {n}", "language": "fr", "url": "https://fr.wikipedia.org/wiki/x", "selected": True} for n in range(3)]
        with patch.object(main, "ARTICLE_LIMIT", 2):
            self.assertIn("too_many_articles", self.call("create_pdf_link", failed=True, body={"name": "x", "main_articles": articles}))
            url = json.loads(self.call("create_pdf_link", body={"name": "x", "main_articles": articles}, volume=2))["url"]
        project = decode_book(parse_qs(urlsplit(url).query)["book"][0])
        self.assertEqual(([article.title for article in project.main_articles], project.volume_index, project.volume_count), (["Page 2"], 2, 2))

    def test_refused_calls(self):
        self.assertIn("HTTP 400", self.call("create_pdf_link", failed=True, body={"name": "x"}))
        self.assertIn("HTTP 422", self.call("search_articles", failed=True, query="x"))
        self.assertIn("Unknown arguments: titre", self.call("search_articles", failed=True, query="xyz", titre="x"))
        for name in ("create_pdf", "health", "admin_summary", "health_details"):
            with self.subTest(name=name):
                self.assertIn("Unknown tool", self.call(name, failed=True))

    def test_a_tool_counts_as_one_request(self):
        before = sum(main.hourly_hits.values())
        self.send("tools/list", {})
        self.call("version")
        self.assertEqual(sum(main.hourly_hits.values()) - before, 1)

    def test_each_tool_call_is_written_on_the_output_by_its_name_only(self):
        with patch("builtins.print") as printed:
            self.call("version")
            self.call("admin_summary", failed=True)
        self.assertEqual([call.args[0] for call in printed.call_args_list], ['{"mcp": "version"}'])

    def test_a_link_is_not_written_in_the_access_log(self):
        with self.assertLogs("uvicorn.access", "INFO") as logs:
            for path in ("/api/pdf/from-link?language=fr&book=secret", "/api/pdf/from-link?language=fr&book=secret&progress=1", "/api/search?query=chat"):
                logging.getLogger("uvicorn.access").info('%s - "%s %s HTTP/%s" %d', "1.2.3.4:5", "GET", path, "1.1", 200)
        self.assertEqual([record.args[2] for record in logs.records], ["/api/pdf/from-link", "/api/pdf/from-link?progress=1", "/api/search?query=chat"])

    def test_bad_links_are_refused(self):
        good = encode_book(Project.model_validate(BOOK))
        bad = {"cut": good[:-20], "text": "abc", "accent": "é", "not json": _packed("x"), "list": _packed("[]"), "articles": _packed('{"main_articles": [1]}'), "field": _packed('{"name": "x", "page_format": "B5"}'), "bomb": _packed(" " * (book_link.MAX_BOOK_BYTES + 1))}
        for name, book in bad.items():
            with self.subTest(name=name):
                self.assertEqual(self.client.get("/api/pdf/from-link", params={"book": book}).status_code, 422)


class McpToolsTest(unittest.TestCase):
    schema = main.app.openapi()

    def test_every_public_route_is_a_tool_or_makes_a_pdf(self):
        advice = "Add a description (English) to the route in app/main.py: it tells the assistant when to use the tool (CLAUDE.md, « Serveur MCP »)."
        tools = api_tools(self.schema)
        routes = {(method.upper(), path) for path, methods in self.schema["paths"].items() for method in methods}
        self.assertEqual({entry[:2] for entry in tools.values()} | GENERATION_PATHS | {route for route in routes if route[1] in NOT_TOOLS}, routes)
        self.assertLessEqual(NOT_TOOLS, set(self.schema["paths"]))
        for name, (method, path, tool) in tools.items():
            operation = self.schema["paths"][path][method.lower()]
            with self.subTest(tool=name):
                self.assertRegex(name, r"^[a-z_]{1,64}$")
                self.assertTrue(operation.get("description"), advice)
                self.assertEqual({parameter["in"] for parameter in operation.get("parameters", [])} - {"query"}, set())
                self.assertNotIn("#/components/", json.dumps(tool.input_schema))

    def test_instructions_name_real_tools(self):
        for name in ("resolve_source", "search_articles", "create_pdf_link", "plan_book_volumes", "version"):
            self.assertIn(name, INSTRUCTIONS)
            self.assertIn(name, api_tools(self.schema))

    def test_the_sdk_is_not_loaded_with_the_application(self):
        code = "import sys, types\nfake = types.ModuleType('weasyprint'); fake.HTML = None; sys.modules['weasyprint'] = fake\nimport app.main\nprint([name for name in sys.modules if name.split('.')[0] == 'mcp'])"
        result = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, timeout=60)
        self.assertEqual(result.stdout.strip().splitlines()[-1:], ["[]"], result.stderr)


class BookLinkTest(unittest.TestCase):
    def test_the_book_comes_back_whole(self):
        project = Project.model_validate(BOOK)
        found = decode_book(encode_book(project))
        ignored = {"id", "created_at", "updated_at", "main_articles", "chapters", "article_order"}
        self.assertEqual(found.model_dump(exclude=ignored), project.model_dump(exclude=ignored))
        self.assertEqual([(article.key, article.url, article.selected) for article in found.main_articles], [(article["key"], article["url"], True) for article in ({**ARTICLES[0], "key": "fr:title:crêpe"}, {**ARTICLES[1], "key": "wikivoyage:en:12"})])
        self.assertEqual([(chapter.title, chapter.article_keys) for chapter in found.chapters], [("Un", ["fr:title:crêpe", "doc:doc1"]), ("Deux", ["wikivoyage:en:12"])])
        self.assertEqual(found.article_order, ["wikivoyage:en:12", "fr:title:crêpe"])
        self.assertEqual(found.chapters[1].id, "c2")

    def test_every_new_field_of_a_book_is_kept_or_left_out_on_purpose(self):
        self.assertLessEqual(book_link.LEFT_OUT, set(Project.model_fields))
        project = Project.model_validate({**BOOK, "cover_image": {"url": "https://example.com/a.png"}, "cover_color": "#112233", "license_page": False, "volume_index": 2, "volume_count": 3})
        self.assertEqual(decode_book(encode_book(project)).model_dump(include={"cover_image", "cover_color", "license_page", "volume_index", "volume_count"}), project.model_dump(include={"cover_image", "cover_color", "license_page", "volume_index", "volume_count"}))

    def test_files_and_books_too_big_are_refused(self):
        with self.assertRaisesRegex(BookLinkError, "adresse"):
            encode_book(Project.model_validate({**BOOK, "cover_image": {"mime_type": "image/png", "data_base64": "AAAA"}}))
        with self.assertRaisesRegex(BookLinkError, "trop gros"):
            encode_book(Project.model_validate({**BOOK, "introduction": "".join(f"{n * 7919 % 100003} " for n in range(3300))}))


if __name__ == "__main__":
    unittest.main()
