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
import mimetypes
import os
from base64 import b64encode
from collections import defaultdict
from contextlib import asynccontextmanager, contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Annotated, Any, Literal
from urllib.parse import unquote, urlsplit
from uuid import uuid4

import httpx
from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.mcpserver.exceptions import ToolError
from mcp_types import ToolAnnotations
from pydantic import ConfigDict, Field, ValidationError, create_model

from app.json_source import JsonSourceError, project_from_payload
from app.models import Article, BookImage, Project, Site, SourceResolution, UploadedDocument, utc_now
from app.version import VERSION
from app.volumes import content_slots, selected_items

DEFAULT_URL = "https://wikipedia2book.toolforge.org"
URL_VARIABLE = "WIKIPEDIA2BOOK_URL"
# NE PAS importer cette constante d'app.request_limits, ni un module d'app/ qui charge FastAPI, WeasyPrint ou une bibliothèque PDF : mcp_server/requirements.txt ne les installe pas, le serveur MCP ne démarrerait plus chez l'utilisateur.
CLIENT_HEADER = "x-wikipedia2book-client"
CLIENT_TOKEN = str(uuid4())
API_TIMEOUT_S = 120
STREAM_SILENCE_S = 900
RATE_LIMIT_ATTEMPTS = 20
MAX_FILE_BYTES = 22_000_000
DOCUMENT_TYPES = {"application/pdf": "pdf", "image/png": "image", "image/jpeg": "image", "image/gif": "image", "image/webp": "image"}
BACKGROUND_TYPES = {"image/png", "image/jpeg", "image/gif", "image/webp", "image/svg+xml"}
# NE PAS vider cette table pour « tout exposer » : ces champs ont leur propre outil ou sont tenus par le serveur MCP ; tout autre champ de Project, même ajouté plus tard, devient de lui-même un réglage de update_book.
MANAGED_FIELDS = {
    "id": "set by create_book",
    "name": "follows book_title",
    "main_articles": "add_sources, add_wikitext, remove_items",
    "discovered_articles": "explore_links, never saved",
    "uploaded_documents": "add_document, remove_items",
    "cover_image": "set_background_image",
    "back_image": "set_background_image",
    "volume_index": "volume parameter of generate_pdf",
    "volume_count": "volume parameter of generate_pdf",
    "created_at": "set by create_book",
    "updated_at": "set at each save",
}

transport: httpx.AsyncBaseTransport | None = None
book_locks: defaultdict[Path, asyncio.Lock] = defaultdict(asyncio.Lock)

server = MCPServer(
    name="wikipedia2book",
    title="Wikipedia2Book",
    version=VERSION,
    website_url=DEFAULT_URL,
    instructions=(
        "Builds printable PDF books from Wikipedia and its sister projects. A book is a JSON file on the user's disk, "
        "the same format as the Save and Open buttons of the web application. Usual order: create_book, add_sources "
        "(use search_articles when the exact title is unknown, explore_links for related pages), update_book for chapters, "
        "order, cover, texts and page format, read_book to check, then generate_pdf. Item keys come from read_book. "
        "Generation downloads one PDF per article from Wikimedia: do it once the book is ready, not after each change."
    ),
)

BookPath = Annotated[str, Field(description="Absolute path of the book JSON file.")]
Language = Annotated[str, Field(description="Wiki language code, such as en, fr or de.")]
PdfLanguage = Annotated[str, Field(description="Language code of the generated labels (table of contents, license page...), such as en or fr: one of the 20 interface languages.")]
SiteName = Annotated[Site, Field(description="Wikimedia project of the page.")]

BookSettings = create_model(
    "BookSettings",
    __config__=ConfigDict(extra="forbid"),
    **{name: (field.annotation, field) for name, field in Project.model_fields.items() if name not in MANAGED_FIELDS},
)

READ = ToolAnnotations(read_only_hint=True)
CHANGE = ToolAnnotations(read_only_hint=False, destructive_hint=False)
REPLACE = ToolAnnotations(read_only_hint=False, destructive_hint=True)


def _client(timeout: float = API_TIMEOUT_S) -> httpx.AsyncClient:
    return httpx.AsyncClient(
        base_url=os.environ.get(URL_VARIABLE, "").strip() or DEFAULT_URL,
        transport=transport,
        timeout=httpx.Timeout(30, read=timeout),
        headers={"User-Agent": f"Wikipedia2Book-MCP/{VERSION}", CLIENT_HEADER: CLIENT_TOKEN},
    )


def _refusal(response: httpx.Response) -> ToolError:
    try:
        detail = response.json()["detail"]
    except (ValueError, KeyError, TypeError):
        detail = "no explanation from the server"
    advice = ""
    if isinstance(detail, dict):
        if detail.get("code") == "too_many_articles":
            advice = f" Call generate_pdf once per volume, with volume = 1 to {detail['volumes']} (see plan_volumes)."
        detail = detail.get("message", detail)
    return ToolError(f"Wikipedia2Book refused the request (HTTP {response.status_code}): {detail}{advice}")


@contextmanager
def _network():
    try:
        yield
    except httpx.HTTPError as error:
        raise ToolError(f"Wikipedia2Book is unreachable or stopped answering ({type(error).__name__}). Wait a moment, then try again.") from error


async def _api(method: str, path: str, **options) -> Any:
    with _network():
        async with _client() as client:
            response = await client.request(method, path, **options)
    if not response.is_success:
        raise _refusal(response)
    return response.json()


def _absolute(path: str, suffix: str) -> Path:
    target = Path(path).expanduser()
    if not target.is_absolute():
        raise ToolError(f"Give an absolute path, not {path!r}.")
    if target.suffix.lower() != suffix:
        raise ToolError(f"The file name must end with {suffix}: {path!r}.")
    return target.resolve()


def _writable(target: Path, overwrite: bool) -> None:
    if not target.parent.is_dir():
        raise ToolError(f"The folder {target.parent} does not exist.")
    if target.exists() and not overwrite:
        raise ToolError(f"{target} already exists. Choose another name, or set overwrite if the user agrees to replace it.")


@contextmanager
def _replacing(target: Path):
    part = target.with_name(f".{target.name}.{uuid4().hex}.part")
    try:
        with part.open("wb") as file:
            yield file
        os.replace(part, target)
    except OSError as error:
        raise ToolError(f"{target} cannot be written: {error.strerror}.") from error
    finally:
        part.unlink(missing_ok=True)


def _load(target: Path) -> Project:
    try:
        project = project_from_payload(json.loads(target.read_text(encoding="utf-8")))
    except FileNotFoundError as error:
        raise ToolError(f"{target} does not exist. Create the book with create_book.") from error
    except OSError as error:
        raise ToolError(f"{target} cannot be read: {error.strerror}.") from error
    except ValueError as error:
        raise ToolError(f"{target} is not valid JSON.") from error
    except JsonSourceError as error:
        raise ToolError(f"{target} is not a Wikipedia2Book book: {error}") from error
    # NE PAS modifier sans aligner normalizeProject dans app.js : un livre enregistré par l'interface doit avoir le même contenu ici.
    project.main_articles += [article for article in project.discovered_articles if article.selected]
    project.discovered_articles = []
    for document in project.uploaded_documents:
        document.selected = True
    return project


def _save(target: Path, project: Project) -> None:
    project.updated_at = utc_now()
    workspace = {
        "format": "wikipedia2book-workspace",
        "version": 1,
        "saved_at": datetime.now(timezone.utc).isoformat(),
        "projects": [project.model_dump(mode="json")],
    }
    with _replacing(target) as file:
        file.write(json.dumps(workspace, ensure_ascii=False, indent=2).encode())


# NE PAS retirer ce verrou : un client MCP peut lancer plusieurs outils en parallèle sur le même livre, le dernier enregistrement effacerait les autres.
@asynccontextmanager
async def _editing(book_path: str):
    target = _absolute(book_path, ".json")
    async with book_locks[target]:
        project = _load(target)
        yield project
        _save(target, project)


def _items(project: Project) -> list[Article | UploadedDocument]:
    return [slot.item for slot in content_slots(project, selected_items(project)) if slot.kind == "article"]


def _counts(project: Project) -> dict[str, int]:
    items = _items(project)
    articles = sum(isinstance(item, Article) for item in items)
    return {"articles": articles, "documents": len(items) - articles, "chapters": len(project.chapters)}


# NE PAS comparer les seules clés : la même page a la clé « fr:123 » (ajoutée par une recherche de l'interface) ou « fr:title:chat » ; garder aligné avec sameArticle dans app.js.
def _same_article(first: Article, second: Article) -> bool:
    if (first.language, first.site) != (second.language, second.site):
        return False
    if first.page_id is not None and second.page_id is not None:
        return first.page_id == second.page_id
    return first.title.lower() == second.title.lower()


def _add_articles(project: Project, articles: list[Article]) -> list[Article]:
    order = [item.key for item in _items(project)]
    added: list[Article] = []
    for article in articles:
        known = next((item for item in project.main_articles if _same_article(item, article)), None)
        if known is None:
            article.selected = True
            project.main_articles.append(article)
            added.append(article)
        elif not known.selected:
            known.selected = True
            added.append(known)
    project.article_order = order + [article.key for article in added]
    return added


def _add_document(project: Project, document: UploadedDocument) -> bool:
    if document.url is not None and any(item.url == document.url for item in project.uploaded_documents):
        return False
    project.article_order = [item.key for item in _items(project)] + [document.key]
    project.uploaded_documents.append(document)
    return True


def _set_title(project: Project, title: str) -> None:
    project.book_title = title[:200]
    project.name = title[:120] or project.name


def _merge(project: Project, resolved: SourceResolution, contents_page: str) -> dict[str, Any]:
    empty = not _items(project) and not project.book_title
    if resolved.kind == "article" or (resolved.kind == "subpages" and contents_page == "only"):
        added = _add_articles(project, [resolved.article])
        return {"added": [article.title for article in added], "already_in_book": 1 - len(added)}
    if resolved.kind not in ("book", "subpages", "palette"):
        raise ToolError(f"This version of the MCP server does not know the source type {resolved.kind!r}.")
    if empty:
        _set_title(project, resolved.book_title)
    if resolved.pdf_version:
        title = (resolved.book_title or resolved.article.title)[:300]
        added = _add_document(project, UploadedDocument(title=title, kind="pdf", url=resolved.pdf_version, pdf_version=True))
        return {"added": [title] if added else [], "already_in_book": int(not added), "note": "This book has an official PDF version: that file is in the book instead of its pages."}
    book = resolved.book
    with_contents = resolved.kind == "subpages" and contents_page == "include"
    articles = ([resolved.article] if with_contents else []) + book.articles
    added = _add_articles(project, articles)
    if not project.chapters and (book.unassigned_first or (with_contents and book.chapters)):
        project.unassigned_first = True
    keys = {article.key for article in added}
    for chapter in book.chapters:
        chapter.article_keys = [key for key in chapter.article_keys if key in keys]
        if chapter.article_keys:
            project.chapters.append(chapter)
    project.book_subtitle = project.book_subtitle or book.subtitle
    return {"added": [article.title for article in added], "already_in_book": len(articles) - len(added)}


def _read_file(file_path: str, accepted: set[str]) -> tuple[Path, str, str]:
    source = Path(file_path).expanduser()
    if not source.is_absolute():
        raise ToolError(f"Give an absolute path, not {file_path!r}.")
    mime_type = mimetypes.guess_type(source.name)[0] or ""
    if mime_type not in accepted:
        raise ToolError(f"{source.name} is not an accepted file type ({', '.join(sorted(accepted))}).")
    try:
        if source.stat().st_size > MAX_FILE_BYTES:
            raise ToolError(f"{source.name} is larger than {MAX_FILE_BYTES // 1_000_000} MB.")
        data = source.read_bytes()
    except OSError as error:
        raise ToolError(f"{source} cannot be read: {error.strerror}.") from error
    return source, mime_type, b64encode(data).decode()


def _one_origin(url: str | None, file_path: str | None) -> None:
    if (url is None) == (file_path is None):
        raise ToolError("Give either url or file_path, not both.")


def _address_title(url: str) -> str:
    parts = urlsplit(url)
    return (unquote(parts.path.rstrip("/").rsplit("/", 1)[-1]) or parts.hostname or url)[:300]


def _invalid(error: ValidationError) -> ToolError:
    return ToolError("; ".join(f"{'.'.join(map(str, item['loc'])) or 'value'}: {item['msg']}" for item in error.errors(include_url=False)))


def _check_references(project: Project, changed: set[str]) -> None:
    keys = {item.key for item in _items(project)}
    anchors = keys | {f"chapter:{chapter.id}" for chapter in project.chapters} | {"chapter:"}
    used: dict[str, set[str]] = {
        "chapters": {key for chapter in project.chapters for key in chapter.article_keys} - keys,
        "article_order": set(project.article_order) - keys,
        "volume_breaks": {position for position in project.volume_breaks if position.removeprefix("before:") not in anchors},
        "toc_position": set() if project.toc_position in ("start", "end") or project.toc_position.removeprefix("before:") in anchors else {project.toc_position},
    }
    unknown = {field: sorted(values) for field, values in used.items() if field in changed and values}
    if unknown:
        raise ToolError(f"Unknown item keys: {unknown}. Read the keys with read_book.")


@server.tool(annotations=READ, description="Search pages of Wikipedia or a sister project. Use it to find the exact title before add_sources.")
async def search_articles(
    query: Annotated[str, Field(min_length=2, max_length=200)],
    language: Annotated[str, Field(description="Wiki language code, or all to search several languages at once.")],
    site: SiteName = "wikipedia",
    limit: Annotated[int, Field(ge=1, le=20)] = 10,
    languages: Annotated[list[str], Field(description="Languages to search when language is all (12 at most). Empty: the main ones.")] = [],
) -> list[dict[str, Any]]:
    return await _api("GET", "/api/search", params={"query": query, "language": language, "site": site, "limit": limit, "languages": ",".join(languages)})


@server.tool(annotations=READ, description="Get the introduction of an article and the user name of the page creator, for example to propose the introduction and author of the book.")
async def get_article_intro(title: str, language: Language, site: SiteName = "wikipedia") -> dict[str, Any]:
    return await _api("GET", "/api/articles/intro", params={"title": title, "language": language, "site": site})


@server.tool(annotations=READ, description="Version of the Wikipedia2Book server in use, its address and the largest number of articles in one PDF.")
async def service_info() -> dict[str, Any]:
    async with _client() as client:
        address = str(client.base_url)
    return {"url": address, "mcp_server_version": VERSION, "server": await _api("GET", "/api/version")}


@server.tool(annotations=REPLACE, description="Create an empty book file.")
async def create_book(
    book_path: BookPath,
    book_title: Annotated[str, Field(max_length=200, description="Empty: the title of the first source is used.")] = "",
    overwrite: Annotated[bool, Field(description="Replace an existing file. Ask the user first.")] = False,
) -> dict[str, Any]:
    target = _absolute(book_path, ".json")
    async with book_locks[target]:
        _writable(target, overwrite)
        project = Project(name="Wikipedia2Book")
        _set_title(project, book_title)
        _save(target, project)
    return {"book_path": str(target), "book_title": project.book_title}


@server.tool(annotations=READ, description="Read a book: settings, chapters and items in reading order, with the keys that the other tools need. File contents are left out.")
async def read_book(book_path: BookPath) -> dict[str, Any]:
    target = _absolute(book_path, ".json")
    project = _load(target)
    groups: list[dict[str, Any]] = []
    chapters = {chapter.id: chapter for chapter in project.chapters}
    for slot in content_slots(project, selected_items(project)):
        if slot.kind == "chapter":
            chapter = chapters[slot.chapter_id]
            groups.append({"chapter": chapter.title, "id": chapter.id, "level": chapter.level, "description": chapter.description, "items": []})
        elif slot.kind == "unassigned" or not groups:
            groups.append({"chapter": None, "items": []})
        if slot.item is not None:
            if slot.chapter_id == "" and groups[-1]["chapter"] is not None:
                groups.append({"chapter": None, "items": []})
            kind = "article" if isinstance(slot.item, Article) else slot.item.kind
            groups[-1]["items"].append({"key": slot.item.key, "title": slot.item.title, "kind": kind, "url": slot.item.url})
    settings = project.model_dump(mode="json", include=set(BookSettings.model_fields) - {"chapters", "article_order"})
    images = {field: image and (image.url or image.title or "imported file") for field in ("cover_image", "back_image") for image in [getattr(project, field)]}
    return {"book_path": str(target), **_counts(project), "settings": settings | images, "contents": groups}


@server.tool(annotations=CHANGE, description=(
    "Add pages to a book. Each source is an exact page title or the URL of an article, a Wikipedia book page, a navigation template, "
    "a Wikibooks or Wikisource table of contents. A book page adds all its articles with its chapters. When no page has that exact title, "
    "nothing is added for this source and the closest pages are returned as suggestions. For a PDF, an image or a page outside Wikimedia, use add_document."
))
async def add_sources(
    book_path: BookPath,
    sources: Annotated[list[str], Field(min_length=1, max_length=50)],
    language: Annotated[str, Field(description="Wiki language of the sources given as titles.")],
    site: Annotated[Site, Field(description="Wikimedia project of the sources given as titles.")] = "wikipedia",
    contents_page: Annotated[Literal["exclude", "include", "only"], Field(description="For a table of contents of Wikibooks or Wikisource: its subpages (exclude), the subpages and the contents page (include), or the contents page alone (only).")] = "exclude",
) -> dict[str, Any]:
    results = []
    async with _editing(book_path) as project:
        for source in sources:
            try:
                resolved = SourceResolution.model_validate(await _api("POST", "/api/sources/resolve", json={"input": source, "language": language, "site": site}))
                outcome = {"added": [], "suggestions": resolved.results} if resolved.kind == "search" else _merge(project, resolved, contents_page)
            except ToolError as error:
                outcome = {"added": [], "error": str(error)}
            results.append({"source": source, **outcome})
        return {"results": results, **_counts(project)}


@server.tool(annotations=CHANGE, description="Add the articles and chapters listed in the wikitext of a book page (; chapter, : [[article]]) or of a Wikibooks printable version ({{:page}}).")
async def add_wikitext(book_path: BookPath, wikitext: Annotated[str, Field(min_length=1, max_length=200_000)], language: Language) -> dict[str, Any]:
    async with _editing(book_path) as project:
        resolved = SourceResolution.model_validate(await _api("POST", "/api/books/from-wikitext", json={"wikitext": wikitext, "language": language}))
        return {**_merge(project, resolved, "exclude"), **_counts(project)}


@server.tool(annotations=CHANGE, description=(
    "Add a PDF, an image (PNG, JPEG, GIF, WebP) or a web page to a book, from an https address or a local file. "
    "An address is downloaded again by the server at each generation. A local file is copied into the book file and sent to the server at generation."
))
async def add_document(
    book_path: BookPath,
    url: Annotated[str | None, Field(description="https address of a file, a Wikimedia Commons file page or a web page.")] = None,
    file_path: Annotated[str | None, Field(description="Absolute path of a local PDF or image.")] = None,
    title: Annotated[str, Field(max_length=300, description="Title in the table of contents. Empty: the file name.")] = "",
    kind: Annotated[Literal["image", "pdf", "html"] | None, Field(description="Type of the address, when its extension does not tell it.")] = None,
) -> dict[str, Any]:
    _one_origin(url, file_path)
    try:
        if url is not None:
            guessed = mimetypes.guess_type(urlsplit(url).path)[0] or ""
            guessed_kind = "image" if guessed.startswith("image/") else DOCUMENT_TYPES.get(guessed, "html")
            document = UploadedDocument(title=title or _address_title(url), kind=kind or guessed_kind, url=url)
        else:
            source, mime_type, data = _read_file(file_path, set(DOCUMENT_TYPES))
            document = UploadedDocument(title=title or source.name[:300], kind=DOCUMENT_TYPES[mime_type], mime_type=mime_type, data_base64=data)
    except ValidationError as error:
        raise _invalid(error) from error
    async with _editing(book_path) as project:
        if not _add_document(project, document):
            raise ToolError("This address is already in the book.")
        return {"key": document.key, "title": document.title, "kind": document.kind, **_counts(project)}


@server.tool(annotations=REPLACE, description="Put an image behind the cover or the last page, from an https address or a local file. Without url and file_path, remove the image.")
async def set_background_image(
    book_path: BookPath,
    page: Literal["cover", "back"],
    url: Annotated[str | None, Field(description="https address of the image, downloaded again at each generation.")] = None,
    file_path: Annotated[str | None, Field(description="Absolute path of a local image, copied into the book file.")] = None,
) -> dict[str, Any]:
    image = None
    try:
        if url is not None or file_path is not None:
            _one_origin(url, file_path)
            if url is not None:
                image = BookImage(title=_address_title(url), url=url)
            else:
                source, mime_type, data = _read_file(file_path, BACKGROUND_TYPES)
                image = BookImage(title=source.name[:300], mime_type=mime_type, data_base64=data)
    except ValidationError as error:
        raise _invalid(error) from error
    async with _editing(book_path) as project:
        setattr(project, f"{page}_image", image)
    return {"page": page, "image": image and image.title}


@server.tool(annotations=READ, description="Find pages linked from the articles of a book. The book does not change: add the pages you want with add_sources.")
async def explore_links(
    book_path: BookPath,
    keys: Annotated[list[str], Field(description="Keys of the articles to start from. Empty: all the articles of the book.")] = [],
    max_depth: Annotated[int, Field(ge=1, le=3)] = 1,
    max_articles: Annotated[int, Field(ge=1, le=200)] = 30,
) -> list[dict[str, Any]]:
    project = _load(_absolute(book_path, ".json"))
    seeds = [item for item in _items(project) if isinstance(item, Article) and (not keys or item.key in keys)]
    if not seeds or len(seeds) < len(set(keys)):
        raise ToolError("No article to start from, or unknown keys. Read the keys with read_book.")
    body = {"project": Project(name=project.name, main_articles=seeds).model_dump(mode="json"), "max_depth": max_depth, "max_articles": max_articles}
    explored = Project.model_validate(await _api("POST", "/api/explore", json=body))
    return [
        {"title": article.title, "language": article.language, "site": article.site, "url": article.url, "linked_from": article.origin_title, "depth": article.depth}
        for article in explored.discovered_articles
        if not any(_same_article(article, known) for known in project.main_articles)
    ]


@server.tool(annotations=REPLACE, description=(
    "Change the settings of a book: title, texts, chapters, order, cover, page format, margins, table of contents, volumes. Only the given fields change. "
    "A list replaces the whole previous list: to add a chapter, send all the chapters. Items appear in article_order inside each chapter; "
    "items without a chapter come last, or first with unassigned_first. volume_breaks and toc_position accept before:<item key> and before:chapter:<chapter id>."
))
async def update_book(book_path: BookPath, settings: BookSettings) -> dict[str, Any]:
    changes = {name: getattr(settings, name) for name in settings.model_fields_set}
    if not changes:
        raise ToolError("No setting to change.")
    async with _editing(book_path) as project:
        for name, value in changes.items():
            setattr(project, name, value)
        if "book_title" in changes:
            _set_title(project, project.book_title)
        _check_references(project, set(changes))
        return {"changed": sorted(changes), "chapter_ids": {chapter.title: chapter.id for chapter in project.chapters}, **_counts(project)}


@server.tool(annotations=REPLACE, description="Remove articles or documents from a book, by key.")
async def remove_items(book_path: BookPath, keys: Annotated[list[str], Field(min_length=1)]) -> dict[str, Any]:
    removed = set(keys)
    async with _editing(book_path) as project:
        unknown = removed - {item.key for item in _items(project)}
        if unknown:
            raise ToolError(f"Unknown item keys: {sorted(unknown)}. Read the keys with read_book.")
        project.main_articles = [item for item in project.main_articles if item.key not in removed]
        project.uploaded_documents = [item for item in project.uploaded_documents if item.key not in removed]
        project.article_order = [key for key in project.article_order if key not in removed]
        for chapter in project.chapters:
            chapter.article_keys = [key for key in chapter.article_keys if key not in removed]
        project.volume_breaks = [position for position in project.volume_breaks if position.removeprefix("before:") not in removed]
        if project.toc_position.removeprefix("before:") in removed:
            project.toc_position = "start"
        return {"removed": sorted(removed), **_counts(project)}


@server.tool(annotations=READ, description="Show how a book is cut into volumes: at the manual breaks (volume_breaks), then above the article limit of the server.")
async def plan_volumes(book_path: BookPath, language: PdfLanguage) -> dict[str, Any]:
    project = _load(_absolute(book_path, ".json"))
    return await _api("POST", "/api/books/volumes", params={"language": language}, json=project.model_dump(mode="json"))


async def _receive_pdf(response: httpx.Response, file, report) -> int:
    pending = bytearray()
    size = None
    received = 0
    async for chunk in response.aiter_bytes():
        if size is None:
            pending += chunk
            while size is None and (end := pending.find(b"\n")) >= 0:
                event = json.loads(pending[:end])
                del pending[: end + 1]
                if event["type"] == "done":
                    size = event["size"]
                elif event["type"] == "error":
                    raise ToolError(f"The generation failed: {event['detail']}")
                else:
                    await report(event)
            if size is None:
                continue
            chunk = bytes(pending)
        file.write(chunk)
        received += len(chunk)
    if size is None or received != size:
        raise ToolError("The server stopped before the end of the PDF. Call generate_pdf again.")
    return size


@server.tool(annotations=REPLACE, description=(
    "Generate the PDF of a book and save it on disk. It takes from a few seconds to several minutes, about one download per article. "
    "A book above the article limit of the server is generated one volume at a time."
))
async def generate_pdf(
    book_path: BookPath,
    output_path: Annotated[str, Field(description="Absolute path of the PDF to write.")],
    language: PdfLanguage,
    ctx: Context,
    volume: Annotated[int | None, Field(ge=1, description="Volume to generate, from plan_volumes. Empty: the whole book.")] = None,
    overwrite: Annotated[bool, Field(description="Replace an existing file. Ask the user first.")] = False,
) -> dict[str, Any]:
    project = _load(_absolute(book_path, ".json"))
    target = _absolute(output_path, ".pdf")
    _writable(target, overwrite)
    params = {"language": language} | ({"volume": volume} if volume is not None else {})
    progress = 0.0

    async def report(event: dict) -> None:
        nonlocal progress
        # NE PAS renvoyer deux fois la même valeur : le protocole MCP exige une progression qui augmente, et les attentes (wait, busy) n'ont pas de numéro d'étape.
        progress = max(progress + 0.001, event.get("step", 0))
        text = " ".join(str(event[name]) for name in ("code", "title") if event.get(name)) or f"{event['type']}: {event.get('seconds', 0)} s"
        await ctx.report_progress(progress, event.get("total"), text)

    with _network():
        async with _client(STREAM_SILENCE_S) as client:
            for _ in range(RATE_LIMIT_ATTEMPTS):
                async with client.stream("POST", "/api/pdf/stream", params=params, json=project.model_dump(mode="json")) as response:
                    if response.is_success:
                        with _replacing(target) as file:
                            size = await _receive_pdf(response, file, report)
                        return {"output_path": str(target), "size_bytes": size}
                    await response.aread()
                    if response.status_code != 429:
                        raise _refusal(response)
                    delay = response.headers.get("retry-after", "")
                    seconds = int(delay) if delay.isdigit() else 30
                await report({"type": "rate limit", "seconds": seconds})
                await asyncio.sleep(seconds)
    raise _refusal(response)
