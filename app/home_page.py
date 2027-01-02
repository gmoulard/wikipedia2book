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
from functools import lru_cache
from html import escape
from pathlib import Path
from urllib.parse import quote

from app.book_builder import APP_URL, RTL_LANGUAGES

QUALITY = re.compile(r"\s*;\s*q\s*=\s*", re.I)
STATIC = Path(__file__).parent / "static"
HOME_PATH = "/"
FAQ_PATH = "/faq"
SITE_URL = APP_URL.rstrip("/")
PDF_URL = "https://github.com/gmoulard/wikipedia2book/releases/download/home-books/"
SHARE_IMAGE = "/static/share.png"
TEMPLATES = {HOME_PATH: "home.html", FAQ_PATH: "faq.html"}
HEAD_MARK = "<!-- w2b:head -->"
HOME_BOOK = re.compile(r'(<li class="home-book" data-home-book="([^"]+)">.*?href=")[^"]*(".*?src=")[^"]*(".*?home-book-open" href=")[^"]*(".*?home-book-source" href=")[^"]*(".*?home-photo" href=")[^"]*("[^>]*>)[^<]*', re.DOTALL)
ROBOTS = f"""User-agent: *
Disallow: /api/
Disallow: /admin
Disallow: /app?

Sitemap: {SITE_URL}/sitemap.xml
"""


@lru_cache(maxsize=1)
def translations() -> dict[str, dict[str, str]]:
    source = (STATIC / "i18n.js").read_text(encoding="utf-8")
    languages = json.loads(re.search(r"SUPPORTED_LANGUAGES = (\[.*?\]);", source).group(1))
    texts = {}
    for language in languages:
        block = re.search(rf"\n  {language}: \{{(.*?)\n  \}},", source, re.DOTALL).group(1)
        texts[language] = {key: json.loads(value) for key, value in re.findall(r'"([\w.]+)":\s*("(?:[^"\\]|\\.)*")', block)}
    return texts


@lru_cache(maxsize=1)
def home_photos() -> dict[str, list[str]]:
    source = (STATIC / "i18n.js").read_text(encoding="utf-8")
    return json.loads(re.search(r"HOME_PHOTOS = (\{.*?\n\});", source, re.DOTALL).group(1))


def _home_book(found: re.Match[str], language: str) -> str:
    texts = translations()[language]
    photo = texts[f"{found[2]}Photo"]
    photo_page, credit = home_photos()[photo]
    page = texts[f"{found[2]}Page"]
    opening = f"/app?source={quote(page, safe='')}&amp;lang={language}"
    return f"{found[1]}{PDF_URL}{language}-{photo}.pdf{found[3]}/static/book-{photo}.jpg{found[4]}{opening}{found[5]}{escape(page)}{found[6]}{escape(photo_page)}{found[7]}{escape(credit)}"


def page_address(path: str, language: str | None) -> str:
    return SITE_URL + path + (f"?lang={language}" if language else "")


def _language_code(tag: str) -> str:
    return tag.strip().split("-")[0].lower()


def page_language(asked: str | None, accepted: str) -> tuple[str, bool]:
    wanted = _language_code(asked or "")
    if wanted in translations():
        return wanted, True
    choices = []
    for part in accepted.split(","):
        name, _, quality = QUALITY.sub(";", part, count=1).partition(";")
        try:
            choices.append((-float(quality or 1), len(choices), _language_code(name)))
        except ValueError:
            continue
    return next((name for weight, _, name in sorted(choices) if weight < 0 and name in translations()), "en"), False


def _alternates(path: str) -> list[tuple[str, str]]:
    return [*((language, page_address(path, language)) for language in translations()), ("x-default", page_address(path, None))]


def _head(path: str, language: str, explicit: bool) -> str:
    texts = translations()[language]
    address = page_address(path, language if explicit else None)
    title = escape(texts["home.pageTitle" if path == HOME_PATH else "faq.pageTitle"])
    links = [f'<link rel="canonical" href="{address}">']
    links += [f'<link rel="alternate" hreflang="{code}" href="{url}">' for code, url in _alternates(path)]
    properties = {
        "og:type": "website", "og:site_name": "Wikipedia2Book", "og:title": title, "og:description": escape(texts["home.description"]),
        "og:url": address, "og:locale": language, "og:image": SITE_URL + SHARE_IMAGE, "og:image:width": "1200", "og:image:height": "630",
    }
    links += [f'<meta property="{name}" content="{value}">' for name, value in properties.items()]
    links.append('<meta name="twitter:card" content="summary_large_image">')
    return "\n  ".join(links)


@lru_cache(maxsize=128)
def render_page(path: str, language: str, explicit: bool) -> str:
    texts = translations()[language]
    html = (STATIC / TEMPLATES[path]).read_text(encoding="utf-8")
    html = re.sub(r'<html lang="fr">', f'<html lang="{language}" dir="{"rtl" if language in RTL_LANGUAGES else "ltr"}">', html)
    html = html.replace(HEAD_MARK, _head(path, language, explicit))
    html = re.sub(r'(data-i18n="([^"]+)"[^>]*>)[^<]*', lambda found: found[1] + escape(texts[found[2]], quote=False), html)
    html = re.sub(r'(data-i18n-aria-label="([^"]+)" aria-label=")[^"]*', lambda found: found[1] + escape(texts[found[2]]), html)
    html = re.sub(r'(data-i18n-content="([^"]+)" content=")[^"]*', lambda found: found[1] + escape(texts[found[2]]), html)
    html = HOME_BOOK.sub(lambda found: _home_book(found, language), html)
    if explicit:
        html = re.sub(r'href="(/|/app|/faq)"', rf'href="\1?lang={language}"', html)
    return html


@lru_cache(maxsize=1)
def sitemap() -> str:
    entries = []
    for path in TEMPLATES:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{url}"/>' for code, url in _alternates(path))
        entries += [f"<url><loc>{url}</loc>{links}</url>" for _, url in _alternates(path)]
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries) + "\n</urlset>\n"
    )
