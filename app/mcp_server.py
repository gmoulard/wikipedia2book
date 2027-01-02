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
import re
from contextlib import asynccontextmanager

import httpx
from mcp.server.lowlevel import Server
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp_types import CallToolResult, ListToolsResult, TextContent, Tool, ToolAnnotations

from app.request_limits import GENERATION_PATHS
from app.version import VERSION

NOT_TOOLS = {"/health", "/api/stats/hourly", "/api/books/import", "/api/books/structure"}
FORWARDED = ("host", "x-forwarded-proto")
INSTRUCTIONS = """Wikipedia2Book makes print-ready PDF books from pages of Wikipedia and its sister projects.
1. Find the pages: resolve_source for a title, an address or a Wikipedia book page, search_articles for a subject, web_page_links for the pages linked from a web page outside Wikimedia.
2. Build the book: a Project whose main_articles are the articles returned by the tools, unchanged. Set cover_image and back_image with article_images of the first article (then of the next ones while an image is missing), unless the user wants other images or none. A chapter lists the keys of its articles, in reading order. The key of an article is language:page_id when page_id is set, otherwise language:title:title in lower case, with site: in front outside Wikipedia (example: fr:title:tarte tatin). article_order gives the order of the keys in the whole book.
3. Call create_pdf_link and give the user the link, complete and unchanged. The PDF is generated when the user opens it: a page shows the steps, which can take several minutes for a large book.
The server keeps nothing between two calls: send the whole book each time.
language is the language of the pages in the search tools, and of the generated titles in create_pdf_link: always set it.
A book has a limited number of articles (article_limit in version). Above it, call plan_book_volumes, then create_pdf_link once per volume."""


def _tool(path, method, operation, schemas):
    parameters = operation.get("parameters", [])
    properties = {parameter["name"]: parameter["schema"] for parameter in parameters}
    required = [parameter["name"] for parameter in parameters if parameter.get("required")]
    if "requestBody" in operation:
        properties["body"] = operation["requestBody"]["content"]["application/json"]["schema"]
        required.append("body")
    schema = {"type": "object", "properties": properties, "required": required, "additionalProperties": False}
    definitions, waiting = {}, [schema]
    while waiting:
        for name in re.findall(r'"#/components/schemas/([^"]+)"', json.dumps(waiting.pop())):
            if name not in definitions:
                definitions[name] = schemas[name]
                waiting.append(schemas[name])
    if definitions:
        schema["$defs"] = definitions
    return Tool(
        name=operation["operationId"].removesuffix(re.sub(r"\W", "_", path) + f"_{method}"),
        description=operation.get("description") or operation["summary"],
        input_schema=json.loads(json.dumps(schema).replace("#/components/schemas/", "#/$defs/")),
        annotations=ToolAnnotations(read_only_hint=True),
    )


def api_tools(schema):
    tools = {}
    for path, methods in schema["paths"].items():
        for method, operation in methods.items():
            if path not in NOT_TOOLS and (method.upper(), path) not in GENERATION_PATHS:
                tool = _tool(path, method, operation, schema["components"]["schemas"])
                tools[tool.name] = (method.upper(), path, tool)
    return tools


class McpEndpoint:
    def __init__(self, app):
        self.app = app
        self.tools = api_tools(app.openapi())
        self.manager = None

    @asynccontextmanager
    async def running(self):
        server = Server("wikipedia2book", version=VERSION, title="Wikipedia2Book", instructions=INSTRUCTIONS, on_list_tools=self.list_tools, on_call_tool=self.call_tool)
        self.manager = StreamableHTTPSessionManager(app=server, json_response=True, stateless=True)
        async with self.manager.run():
            yield

    async def __call__(self, scope, receive, send):
        await self.manager.asgi_app(scope, receive, send)

    async def list_tools(self, context, params):
        return ListToolsResult(tools=[tool for _, _, tool in self.tools.values()])

    async def call_tool(self, context, params):
        text, failed = await self._call(params.name, params.arguments or {}, context.request)
        return CallToolResult(content=[TextContent(type="text", text=text)], is_error=failed)

    async def _call(self, name, arguments, request):
        if name not in self.tools:
            return f"Unknown tool: {name}", True
        print(json.dumps({"mcp": name}), flush=True)
        method, path, tool = self.tools[name]
        unknown = set(arguments) - set(tool.input_schema["properties"])
        if unknown:
            return f"Unknown arguments: {', '.join(sorted(unknown))}", True
        query = {key: value for key, value in arguments.items() if key != "body" and value is not None}
        headers = {key: request.headers[key] for key in FORWARDED if key in request.headers}
        transport = httpx.ASGITransport(app=self.app, raise_app_exceptions=False)
        async with httpx.AsyncClient(transport=transport, base_url="http://localhost", timeout=None) as client:
            response = await client.request(method, path, params=query, json=arguments.get("body"), headers=headers)
        if response.is_success:
            return response.text, False
        return f"HTTP {response.status_code}: {response.text}", True
