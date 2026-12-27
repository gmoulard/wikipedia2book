# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp==2.4.1", "httpx>=0.28.1,<1"]
# ///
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
import re
from pathlib import Path
from urllib.parse import unquote
from uuid import uuid4

import httpx
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server
from mcp_types import CallToolResult, ListToolsResult, TextContent, Tool

SERVICE = os.environ.get("WIKIPEDIA2BOOK_URL", "https://wikipedia2book.toolforge.org").rstrip("/")
FOLDER = Path(os.environ.get("WIKIPEDIA2BOOK_FOLDER", "~/Downloads")).expanduser()
NOT_TOOLS = {"/health", "/api/stats/hourly", "/api/pdf/stream"}
HEADERS = {"X-Wikipedia2Book-Client": str(uuid4())}
TIMEOUT = httpx.Timeout(30, read=3600)
INSTRUCTIONS = """Wikipedia2Book makes a print-ready PDF book from Wikipedia pages. Each tool calls one endpoint of its public API, which keeps nothing between two calls.
Shortest way: create_pdf_from_source, with one source per article title, page address or Wikipedia book page.
For chapters, a cover, a page format or margins: get the articles with resolve_source, put them in main_articles of a Project with selected = true (a chapter lists the key of its articles), then call create_pdf.
A PDF is saved on the user's computer and the tool returns its path. A large book can take several minutes.
A book saved from the website is a JSON file: give its path in body_file to create_pdf_from_json_body.
The article limit is in version. Above it, call plan_book_volumes, then ask for each PDF with volume = 1, 2, etc.
language is the language of the pages in the search tools and of the generated titles in the PDF tools: always set it.
On HTTP 429, wait for the number of seconds given, then try again."""

transport = None
operations = {}


def _client():
    return httpx.AsyncClient(base_url=SERVICE, headers=HEADERS, timeout=TIMEOUT, transport=transport)


def _tool(path, method, operation, schemas):
    properties = {parameter["name"]: parameter["schema"] for parameter in operation.get("parameters", [])}
    required = [parameter["name"] for parameter in operation.get("parameters", []) if parameter.get("required")]
    if "requestBody" in operation:
        properties["body"] = operation["requestBody"]["content"]["application/json"]["schema"]
        properties["body_file"] = {"type": "string", "description": "Absolute path of a .json file to send instead of body."}
    schema = {"type": "object", "properties": properties, "required": required, "additionalProperties": False}
    needed, waiting = {}, [schema]
    while waiting:
        for name in re.findall(r'"#/components/schemas/([^"]+)"', json.dumps(waiting.pop())):
            if name not in needed:
                needed[name] = schemas[name]
                waiting.append(schemas[name])
    if needed:
        schema["$defs"] = needed
    schema = json.loads(json.dumps(schema).replace("#/components/schemas/", "#/$defs/"))
    name = operation["operationId"].removesuffix(re.sub(r"\W", "_", path) + f"_{method}")
    description = operation.get("description") or operation["summary"]
    return Tool(name=name, description=f"{description} ({method.upper()} {path})", input_schema=schema)


async def _load():
    if not operations:
        async with _client() as client:
            response = await client.get("/openapi.json")
            response.raise_for_status()
        api = response.json()
        for path, methods in api["paths"].items():
            for method, operation in methods.items():
                if path not in NOT_TOOLS:
                    tool = _tool(path, method, operation, api["components"]["schemas"])
                    operations[tool.name] = (method, path, tool)
    return operations


def _new_file(disposition):
    given = re.search(r"filename\*=UTF-8''([^;]+)", disposition)
    name = re.sub(r'[\x00-\x1f/\\:*?"<>|]', "_", unquote(given[1]) if given else "")
    stem = name.removesuffix(".pdf").strip(" .").encode()[:200].decode(errors="ignore") or "book"
    FOLDER.mkdir(parents=True, exist_ok=True)
    number = 1
    while True:
        path = FOLDER / (f"{stem}.pdf" if number == 1 else f"{stem} ({number}).pdf")
        try:
            return path, path.open("xb")
        except FileExistsError:
            number += 1


async def _save(response):
    path, file = _new_file(response.headers.get("content-disposition", ""))
    try:
        with file:
            async for chunk in response.aiter_bytes():
                file.write(chunk)
    except BaseException:
        path.unlink(missing_ok=True)
        raise
    return f"PDF saved: {path} ({path.stat().st_size} bytes)"


async def _call(name, arguments):
    known = await _load()
    if name not in known:
        raise ValueError(f"Unknown tool: {name}")
    method, path, tool = known[name]
    unknown = set(arguments) - set(tool.input_schema["properties"])
    if unknown:
        raise ValueError(f"Unknown arguments: {', '.join(sorted(unknown))}")
    query = {key: value for key, value in arguments.items() if value is not None}
    body, body_file = query.pop("body", None), query.pop("body_file", None)
    if body_file is not None:
        source = Path(body_file)
        if body is not None or not source.is_absolute() or source.suffix.lower() != ".json":
            raise ValueError("Give either body, or body_file with the absolute path of a .json file.")
        body = json.loads(source.read_text(encoding="utf-8"))
    async with _client() as client, client.stream(method.upper(), path, params=query, json=body) as response:
        if response.is_success and response.headers.get("content-type", "").startswith("application/pdf"):
            return await _save(response)
        text = (await response.aread()).decode(errors="replace")
        if not response.is_success:
            wait = response.headers.get("retry-after")
            raise ValueError(f"HTTP {response.status_code}{f', try again in {wait} s' if wait else ''}: {text}")
        return text


async def list_tools(context, params):
    return ListToolsResult(tools=[tool for _, _, tool in (await _load()).values()])


async def call_tool(context, params):
    try:
        text, failed = await _call(params.name, params.arguments or {}), False
    except (httpx.HTTPError, OSError, ValueError) as error:
        text, failed = str(error) or type(error).__name__, True
    return CallToolResult(content=[TextContent(type="text", text=text)], is_error=failed)


server = Server("wikipedia2book", instructions=INSTRUCTIONS, on_list_tools=list_tools, on_call_tool=call_tool)


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
