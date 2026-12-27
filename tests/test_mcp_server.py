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
import sys
import tempfile
import tomllib
import types
import unittest
from io import BytesIO
from pathlib import Path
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
from mcp_server import server as mcp_module

ROOT = Path(__file__).parent.parent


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


class McpServerTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        for active in (
            patch.object(main, "MediaWikiClient", FakeWikimedia),
            patch.object(main, "generate_pdf", lambda html: _make_pdf()),
            patch.object(main, "ISOLATE_ASSEMBLY", False),
            patch.object(mcp_module, "FOLDER", self.folder / "pdf"),
            patch.object(mcp_module, "transport", httpx.ASGITransport(app=main.app)),
            patch.dict(mcp_module.operations, clear=True),
        ):
            active.start()
            self.addCleanup(active.stop)

    async def call(self, name, failed=False, **arguments):
        async with Client(mcp_module.server) as client:
            result = await client.call_tool(name, arguments)
        text = result.content[0].text
        self.assertEqual(bool(result.is_error), failed, text)
        return text

    def answer(self, response):
        active = patch.object(mcp_module, "transport", httpx.MockTransport(lambda request: response))
        active.start()
        self.addCleanup(active.stop)

    async def test_every_public_route_is_a_tool(self):
        async with Client(mcp_module.server) as client:
            tools = {tool.name: tool for tool in (await client.list_tools()).tools}
        paths = main.app.openapi()["paths"]
        self.assertLessEqual(mcp_module.NOT_TOOLS, set(paths))
        routes = {(method, path) for path, methods in paths.items() for method in methods if path not in mcp_module.NOT_TOOLS}
        self.assertEqual({entry[:2] for entry in mcp_module.operations.values()}, routes)
        self.assertEqual(set(tools), set(mcp_module.operations))
        for method, path in routes:
            operation = paths[path][method]
            with self.subTest(route=path):
                self.assertEqual({parameter["in"] for parameter in operation.get("parameters", [])} - {"query"}, set())
                self.assertIn("application/json", operation.get("requestBody", {}).get("content", {"application/json": {}}))
        for tool in tools.values():
            with self.subTest(tool=tool.name):
                self.assertRegex(tool.name, r"^[a-z_]{1,64}$")
                self.assertNotIn("#/components/", json.dumps(tool.input_schema))

    async def test_names_given_in_the_instructions_exist(self):
        await self.call("version")
        for name in ("create_pdf_from_source", "resolve_source", "create_pdf", "create_pdf_from_json_body", "plan_book_volumes", "version"):
            with self.subTest(name=name):
                self.assertIn(name, mcp_module.operations)
                self.assertIn(name, mcp_module.INSTRUCTIONS)

    async def test_book_from_a_resolved_source_to_the_pdf(self):
        found = json.loads(await self.call("resolve_source", body={"input": "Crêpe", "language": "fr"}))
        body = {"name": "Crêpes", "book_title": "Crêpes / été", "main_articles": [found["article"]]}
        for name in ("Crêpes _ été.pdf", "Crêpes _ été (2).pdf"):
            self.assertIn(name, await self.call("create_pdf", language="fr", body=body))
            self.assertTrue((self.folder / "pdf" / name).read_bytes().startswith(b"%PDF"))

    async def test_repeated_query_parameter(self):
        await self.call("create_pdf_from_source", source=["Chat", "Chien"], wiki="fr", language="fr")
        self.assertEqual(len(list((self.folder / "pdf").iterdir())), 1)

    async def test_book_saved_from_the_website(self):
        book = self.folder / "livre.json"
        article = {"title": "Chat", "language": "fr", "url": "https://fr.wikipedia.org/wiki/Chat", "selected": True}
        book.write_text(json.dumps({"format": "wikipedia2book-workspace", "version": 1, "projects": [{"name": "Animaux", "book_title": "Animaux", "main_articles": [article]}]}), encoding="utf-8")
        self.assertIn("Animaux.pdf", await self.call("create_pdf_from_json_body", language="fr", body_file=str(book)))

    async def test_refused_calls(self):
        for arguments in ({"body_file": "livre.json"}, {"body_file": str(self.folder / "secret.txt")}, {"body_file": str(self.folder / "absent.json")}, {"body": {}, "body_file": str(self.folder / "livre.json")}, {"titre": "x"}):
            with self.subTest(arguments=arguments):
                await self.call("create_pdf", failed=True, **arguments)
        self.assertIn("HTTP 422", await self.call("search_articles", failed=True, query="x"))
        self.assertIn("Unknown tool", await self.call("health", failed=True))

    async def test_wait_asked_by_the_service_is_given(self):
        await self.call("version")
        self.answer(httpx.Response(429, headers={"Retry-After": "7"}, json={"detail": "Trop de demandes"}))
        self.assertIn("HTTP 429, try again in 7 s", await self.call("create_pdf", failed=True, body={}))

    async def test_file_name_cannot_leave_the_folder_and_a_cut_pdf_is_removed(self):
        await self.call("version")
        headers = {"Content-Type": "application/pdf", "Content-Disposition": "attachment; filename*=UTF-8''..%2F..%2Fx.pdf"}
        self.answer(httpx.Response(200, headers=headers, content=b"%PDF"))
        await self.call("create_pdf", body={})
        self.assertEqual([path.name for path in (self.folder / "pdf").iterdir()], ["_.._x.pdf"])

        class Cut(httpx.AsyncByteStream):
            async def __aiter__(self):
                yield b"%PDF"
                raise httpx.ReadError("cut")

        self.answer(httpx.Response(200, headers=headers, stream=Cut()))
        await self.call("create_pdf", failed=True, body={})
        self.assertEqual(len(list((self.folder / "pdf").iterdir())), 1)

    def test_script_header_and_requirements_are_the_same(self):
        lines = (ROOT / "mcp_server" / "server.py").read_text(encoding="utf-8").split("# ///")[1].splitlines()[1:]
        header = tomllib.loads("\n".join(line.removeprefix("# ") for line in lines))
        self.assertEqual(header["dependencies"], (ROOT / "mcp_server" / "requirements.txt").read_text(encoding="utf-8").split("\n")[:-1])


if __name__ == "__main__":
    unittest.main()
