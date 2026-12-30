#!/usr/bin/env python3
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

import html
import json
import re
from pathlib import Path
from urllib.parse import quote, urlsplit

BOOKS = Path(__file__).resolve().parents[2] / "docs" / "books"
DATA = Path(__file__).with_name("community.json")
LIBRARY = Path(__file__).with_name("library.json")
USERBOOKS = Path(__file__).with_name("userbooks.json")
PORTALS = (("README.md", ""), *((f"books.{language}.md", f".{language}") for language in ("fr", "es", "it", "de")))
TITLE = "Les livres des contributeurs"
GENERATED = '<span class="badge gen">Généré (MCP)</span>'
STYLE = (
    '<style class="community">.card .badge{align-self:flex-start;margin:.6rem .7rem 0;font-size:.68rem;font-weight:600;'
    "border-radius:999px;padding:.1rem .6rem}.card .wp{background:#e3ecfb;color:#1d4a94}.card .wb{background:#fdebd3;"
    "color:#8a4b08}.card .gen{background:#e4f1ec;color:#1f5c50}.feat{background:#f6f3ea;color:#1d2927;border-radius:14px;"
    "padding:.2rem 1rem}.feat h2{color:#1d2927}.stats{display:flex;flex-wrap:wrap;gap:.8rem;margin:1rem 0}.stats div{"
    "border:1px solid #d9dfe0;border-radius:12px;padding:.5rem 1rem}.stats strong{display:block;font-size:1.4rem}</style>\n"
)
BLOCK = re.compile(r"<!-- contributeurs -->\n.*?<!-- /contributeurs -->\n", re.S)


def featured_books():
    return json.loads(DATA.read_text(encoding="utf-8"))


def contributor_books():
    return featured_books() + [book for path in (LIBRARY, USERBOOKS) for book in json.loads(path.read_text(encoding="utf-8"))]


def text(value):
    return html.escape(value).replace("{", "&#123;")


def card(book):
    wikibook = urlsplit(book["url"]).hostname.endswith(".wikibooks.org")
    badge, site, unit = ("wb", "Wikilivres", "pages") if wikibook else ("wp", "Wikipédia", "articles")
    app = "https://wikipedia2book.toolforge.org/app?source=" + quote(book["url"], safe="")
    if book["count"] == 1:
        unit = unit[:-1]
    photo = f"https://fr.wikipedia.org/wiki/Special:FilePath/{book['image']}?width=420"
    position = f' style="object-position:{book["position"]}"' if "position" in book else ""
    return (
        f'<div class="card contrib"><a href="{app}"><img src="{photo}" alt="" loading="lazy"{position}></a>'
        f'<span class="badge {badge}">{site}</span><h4>{html.escape(book["title"])}</h4>'
        f'<p class="sub">{text(book["subtitle"])}</p><p class="note">{text(book["note"])}</p>'
        f'<p class="note count">{book["count"]} {unit}</p><p class="note"><a href="{book["url"]}">Page d’origine et auteurs ↗</a></p>'
        f'<p class="actions"><a class="open" href="{app}">Ouvrir</a></p></div>\n'
    )


def shelf(books):
    return '<div class="grid contrib">\n' + "".join(map(card, books)) + "</div>\n"


def add_style(page):
    return page if STYLE in page else page.replace("<style>", STYLE + "\n<style>", 1)


def theme_page(page, books):
    page = BLOCK.sub("", page).replace(GENERATED, "")
    page = re.sub(r'(?m)^(<div class="card">.*?)<h4>', rf"\1{GENERATED}<h4>", page)
    if books:
        block = f"<!-- contributeurs -->\n## {TITLE}\n\n{shelf(books)}\n## Livres générés\n<!-- /contributeurs -->\n"
        if '<div class="grid">\n' in page:
            page = page.replace('<div class="grid">\n', block + '<div class="grid">\n', 1)
        else:
            block = f"<!-- contributeurs -->\n## {TITLE}\n\n{shelf(books)}\n<!-- /contributeurs -->\n"
            page = page.replace("Des livres arrivent bientôt.\n\n", "").replace("Photos : ", block + "Photos : ", 1)
    return add_style(page)


def portal_page(page, books, counts):
    total = re.search(r"\*\*\d+ livres\*\*", page)[0]
    stats = (
        f'<div class="stats">\n<div markdown="span">{total} générés</div>\n'
        f'<div markdown="span">**{len(books)} livres** de contributeurs</div>\n</div>\n'
    )
    page = re.sub(r'(?:<div class="stats">\n.*?\n</div>\n|\*\*\d+ livres\*\* au total\.\n)\n*', lambda found: f"{stats}\n", page, count=1, flags=re.S)
    for theme, count in counts.items():
        unit = "livre" if count == 1 else "livres"
        page = re.sub(rf'(<a href="{theme}\.html">.*?</a><p>)\d+ livres?', rf"\g<1>{count} {unit}", page)
    return add_style(page)


def theme_tiles(folder, portal, suffix):
    def tile(found):
        page = (folder / f"{found[1]}{suffix}.md").read_text(encoding="utf-8")
        hidden = "" if '<div class="card' in page else ' style="display:none"'
        return f'<div class="card"{hidden}><a href="{found[1]}.html">'

    return re.sub(r'<div class="card"(?: style="display:none")?><a href="([a-z0-9-]+)\.html">', tile, portal)


def hide_empty_tiles(folder=BOOKS):
    for name, suffix in PORTALS:
        path = folder / name
        path.write_text(theme_tiles(folder, path.read_text(encoding="utf-8"), suffix), encoding="utf-8")


def apply(folder=BOOKS):
    books = contributor_books()
    portal = folder / "books.fr.md"
    themes = re.findall(r'<a href="([a-z0-9-]+)\.html">.*?</a><p>\d+ ', portal.read_text(encoding="utf-8"))
    counts = {}
    for theme in themes:
        path = folder / f"{theme}.fr.md"
        mine = [book for book in books if book["theme"] == theme]
        page = theme_page(path.read_text(encoding="utf-8"), mine)
        path.write_text(page, encoding="utf-8")
        counts[theme] = page.count('<div class="card">') + len(mine)
    missing = {book["theme"] for book in books} - set(themes)
    if missing:
        raise SystemExit(f"thèmes inconnus : {sorted(missing)}")
    portal.write_text(portal_page(portal.read_text(encoding="utf-8"), books, counts), encoding="utf-8")
    hide_empty_tiles(folder)


if __name__ == "__main__":
    apply()
