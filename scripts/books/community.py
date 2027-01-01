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
import math
import re
from pathlib import Path
from urllib.parse import quote, urlsplit

BOOKS = Path(__file__).resolve().parents[2] / "docs" / "books"
DATA = Path(__file__).with_name("community.json")
LIBRARY = Path(__file__).with_name("library.json")
USERBOOKS = Path(__file__).with_name("userbooks.json")
FIND_BOOKS = Path(__file__).with_name("find_books.json")
PORTALS = (("README.md", ""), *((f"books.{language}.md", f".{language}") for language in ("fr", "es", "it", "de", "zh", "pl", "ja", "tr", "ko", "nl", "ar", "fa", "cs", "id", "hu", "pt", "uk", "vi", "ru")))
TEXTS = {
    "fa": {
        "portal": "books.fa.md", "suffix": ".fa", "title": "کتاب‌های کاربران", "generated_title": "کتاب‌های تولیدشده",
        "generated": "تولیدشده (MCP)", "wikibooks": "ویکی‌کتاب", "wikipedia": "ویکی‌پدیا", "articles": ("مقاله",),
        "pages": ("صفحه",), "source": "صفحهٔ اصلی و نویسندگان", "open": "گشودن", "soon": "کتاب‌ها به‌زودی می‌رسند.",
        "photos": "عکس‌ها", "books": ("کتاب",), "stats_generated": "تولیدشده", "stats_contributors": "ساختهٔ کاربران",
        "total": " در مجموع",
    },
    "fr": {
        "portal": "books.fr.md", "suffix": ".fr", "title": "Les livres des contributeurs", "generated_title": "Livres générés",
        "generated": "Généré (MCP)", "wikibooks": "Wikilivres", "wikipedia": "Wikipédia", "articles": ("article", "articles"),
        "pages": ("page", "pages"), "source": "Page d’origine et auteurs", "open": "Ouvrir",
        "soon": "Des livres arrivent bientôt.", "photos": "Photos", "books": ("livre", "livres"),
        "stats_generated": "générés", "stats_contributors": "de contributeurs", "total": " au total",
    },
    "en": {
        "portal": "README.md", "suffix": "", "title": "Books by contributors", "generated_title": "Generated books",
        "generated": "Generated (MCP)", "wikibooks": "Wikibooks", "wikipedia": "Wikipedia", "articles": ("article", "articles"),
        "pages": ("page", "pages"), "source": "Original page and authors", "open": "Open", "soon": "Books are coming soon.",
        "photos": "Photos", "books": ("book", "books"), "stats_generated": "generated", "stats_contributors": "by contributors",
        "total": " in total",
    },
    "es": {
        "portal": "books.es.md", "suffix": ".es", "title": "Los libros de los colaboradores", "generated_title": "Libros generados",
        "generated": "Generado (MCP)", "wikibooks": "Wikilibros", "wikipedia": "Wikipedia", "articles": ("artículo", "artículos"),
        "pages": ("página", "páginas"), "source": "Página de origen y autores", "open": "Abrir", "soon": "Pronto habrá libros.",
        "photos": "Fotos", "books": ("libro", "libros"), "stats_generated": "generados", "stats_contributors": "de colaboradores",
        "total": " en total",
    },
    "pt": {
        "portal": "books.pt.md", "suffix": ".pt", "title": "Livros dos contribuidores", "generated_title": "Livros gerados",
        "generated": "Gerado (MCP)", "wikibooks": "Wikilivros", "wikipedia": "Wikipédia", "articles": ("artigo", "artigos"),
        "pages": ("página", "páginas"), "source": "Página de origem e autores", "open": "Abrir",
        "soon": "Em breve haverá livros.", "photos": "Fotos:", "books": ("livro", "livros"),
        "stats_generated": "gerados (MCP)", "stats_contributors": "de contribuidores", "total": "",
    },
    "de": {
        "portal": "books.de.md", "suffix": ".de", "title": "Bücher von Mitwirkenden", "generated_title": "Erzeugte Bücher",
        "generated": "Erzeugt (MCP)", "wikibooks": "Wikibooks", "wikipedia": "Wikipedia", "articles": ("Artikel",),
        "pages": ("Seite", "Seiten"), "source": "Originalseite und Autoren", "open": "Öffnen", "soon": "Bücher folgen in Kürze.",
        "photos": "Fotos", "books": ("Buch", "Bücher"), "stats_generated": "erzeugt", "stats_contributors": "von Mitwirkenden",
        "total": "",
    },
    "zh": {
        "portal": "books.zh.md", "suffix": ".zh", "title": "贡献者的图书", "generated_title": "生成的图书",
        "generated": "生成（MCP）", "wikibooks": "维基教科书", "wikipedia": "维基百科", "articles": ("篇条目",), "pages": ("页",),
        "source": "原页面与作者", "open": "打开", "soon": "图书即将推出。", "photos": "照片", "books": ("本书",),
        "stats_generated": "由 MCP 生成", "stats_contributors": "来自贡献者", "total": "",
    },
    "pl": {
        "portal": "books.pl.md", "suffix": ".pl", "title": "Książki autorstwa użytkowników", "generated_title": "Książki wygenerowane",
        "generated": "Wygenerowana (MCP)", "wikibooks": "Wikibooks", "wikipedia": "Wikipedia",
        "articles": ("artykuł", "artykuły", "artykułów"), "pages": ("strona", "strony", "stron"),
        "source": "Strona oryginalna i autorzy", "open": "Otwórz", "soon": "Książki pojawią się wkrótce.", "photos": "Zdjęcia",
        "books": ("książka", "książki", "książek"), "stats_generated": "wygenerowanych przez MCP",
        "stats_contributors": "od użytkowników", "total": "",
    },
    "ja": {
        "portal": "books.ja.md", "suffix": ".ja", "title": "投稿者による本", "generated_title": "自動生成の本",
        "generated": "自動生成（MCP）", "wikibooks": "ウィキブックス", "wikipedia": "ウィキペディア", "articles": ("記事",),
        "pages": ("ページ",), "source": "元のページと作者", "open": "開く", "soon": "本は近日公開予定です。", "photos": "写真",
        "books": ("冊",), "stats_generated": "自動生成", "stats_contributors": "投稿者による本", "total": "",
    },
    "tr": {
        "portal": "books.tr.md", "suffix": ".tr", "title": "Katkıcıların kitapları", "generated_title": "Üretilen kitaplar",
        "generated": "Üretildi (MCP)", "wikibooks": "Vikikitap", "wikipedia": "Vikipedi", "articles": ("madde",),
        "pages": ("sayfa",), "source": "Özgün sayfa ve yazarlar", "open": "Aç", "soon": "Kitaplar yakında eklenecek.",
        "photos": "Fotoğraflar", "books": ("kitap",), "stats_generated": "MCP ile üretilen",
        "stats_contributors": "katkıcılardan", "total": "",
    },
    "ko": {
        "portal": "books.ko.md", "suffix": ".ko", "title": "사용자가 만든 책", "generated_title": "생성된 책",
        "generated": "자동 생성(MCP)", "wikibooks": "위키책", "wikipedia": "위키백과", "articles": ("개 문서",),
        "pages": ("쪽",), "source": "원본 문서와 기여자", "open": "열기", "soon": "책이 곧 추가됩니다.", "photos": "사진",
        "books": ("권",), "stats_generated": "자동 생성", "stats_contributors": "사용자 제작", "total": "",
    },
    "ar": {
        "portal": "books.ar.md", "suffix": ".ar", "title": "كتب المساهمين", "generated_title": "الكتب المولَّدة",
        "generated": "مولَّد (MCP)", "wikibooks": "ويكي الكتب", "wikipedia": "ويكيبيديا",
        "articles": ("مقالة", "مقالات", "مقالةً"), "pages": ("صفحة", "صفحات", "صفحةً"), "source": "الصفحة الأصلية والمؤلفون",
        "open": "فتح", "soon": "الكتب قادمة قريباً.", "photos": "الصور", "books": ("كتاب", "كتب", "كتابًا"),
        "stats_generated": "من توليد MCP", "stats_contributors": "من المساهمين", "total": "",
    },
    "it": {
        "portal": "books.it.md", "suffix": ".it", "title": "I libri dei contributori", "generated_title": "Libri generati",
        "generated": "Generato (MCP)", "wikibooks": "Wikibooks", "wikipedia": "Wikipedia", "articles": ("voce", "voci"),
        "pages": ("pagina", "pagine"), "source": "Pagina originale e autori", "open": "Apri", "soon": "Libri in arrivo.",
        "photos": "Foto: ", "books": ("libro", "libri"), "stats_generated": "generati", "stats_contributors": "dei contributori",
        "total": " in totale",
    },
    "nl": {
        "portal": "books.nl.md", "suffix": ".nl", "title": "Boeken van gebruikers", "generated_title": "Gegenereerde boeken",
        "generated": "Gegenereerd (MCP)", "wikibooks": "Wikibooks", "wikipedia": "Wikipedia", "articles": ("artikel", "artikelen"),
        "pages": ("pagina", "pagina’s"), "source": "Oorspronkelijke pagina en auteurs", "open": "Openen",
        "soon": "Binnenkort komen hier boeken.", "photos": "Foto’s: ", "books": ("boek", "boeken"),
        "stats_generated": "gegenereerd", "stats_contributors": "van gebruikers", "total": " in totaal",
    },
    "cs": {
        "portal": "books.cs.md", "suffix": ".cs", "title": "Knihy od přispěvatelů", "generated_title": "Generované knihy",
        "generated": "Generováno (MCP)", "wikibooks": "Wikiknihy", "wikipedia": "Wikipedie", "articles": ("článek", "články", "článků"),
        "pages": ("strana", "strany", "stran"), "source": "Původní stránka a autoři", "open": "Otevřít",
        "soon": "Knihy se teprve připravují.", "photos": "Obrázky: ", "books": ("kniha", "knihy", "knih"),
        "stats_generated": "generovaných", "stats_contributors": "od přispěvatelů", "total": " celkem",
    },
    "id": {
        "portal": "books.id.md", "suffix": ".id", "title": "Buku karya kontributor", "generated_title": "Buku buatan",
        "generated": "Dibuat (MCP)", "wikibooks": "Wikibuku", "wikipedia": "Wikipedia", "articles": ("artikel",),
        "pages": ("halaman",), "source": "Halaman asli dan penulis", "open": "Buka", "soon": "Buku akan segera hadir.",
        "photos": "Foto", "books": ("buku",), "stats_generated": "dibuat dengan MCP",
        "stats_contributors": "dari kontributor", "total": "",
    },
    "hu": {
        "portal": "books.hu.md", "suffix": ".hu", "title": "A közreműködők könyvei", "generated_title": "Generált könyvek",
        "generated": "Generált (MCP)", "wikibooks": "Wikikönyvek", "wikipedia": "Wikipédia", "articles": ("szócikk",),
        "pages": ("oldal",), "source": "Eredeti oldal és szerzők", "open": "Megnyitás",
        "soon": "Hamarosan érkeznek a könyvek.", "photos": "Fotók", "books": ("könyv",), "stats_generated": "generált",
        "stats_contributors": "a közreműködőktől", "total": " összesen",
    },
    "uk": {
        "portal": "books.uk.md", "suffix": ".uk", "title": "Книги учасників", "generated_title": "Згенеровані книги",
        "generated": "Згенеровано (MCP)", "wikibooks": "Вікіпідручник", "wikipedia": "Вікіпедія",
        "articles": ("стаття", "статті", "статей"), "pages": ("сторінка", "сторінки", "сторінок"),
        "source": "Оригінальна сторінка та автори", "open": "Відкрити", "soon": "Книги незабаром з’являться.", "photos": "Фото",
        "books": ("книга", "книги", "книг"), "stats_generated": "створено за допомогою MCP",
        "stats_contributors": "від учасників", "total": "",
    },
    "vi": {
        "portal": "books.vi.md", "suffix": ".vi", "title": "Sách của người đóng góp", "generated_title": "Sách được tạo",
        "generated": "Được tạo (MCP)", "wikibooks": "Wikibooks", "wikipedia": "Wikipedia", "articles": ("bài viết",),
        "pages": ("trang",), "source": "Trang gốc và tác giả", "open": "Mở", "soon": "Sách sắp ra mắt.",
        "photos": "Ảnh", "books": ("cuốn sách",), "stats_generated": "được tạo",
        "stats_contributors": "của người đóng góp", "total": "",
    },
    "ru": {
        "portal": "books.ru.md", "suffix": ".ru", "title": "Книги участников", "generated_title": "Созданные книги",
        "generated": "Создано (MCP)", "wikibooks": "Викиучебник", "wikipedia": "Википедия",
        "articles": ("статья", "статьи", "статей"), "pages": ("страница", "страницы", "страниц"),
        "source": "Исходная страница и авторы", "open": "Открыть", "soon": "Книги скоро появятся.", "photos": "Фотографии",
        "books": ("книга", "книги", "книг"), "stats_generated": "создано (MCP)", "stats_contributors": "от участников",
        "total": " всего",
    },
}
PLURALS = {
    "ru": lambda count: 0 if count % 10 == 1 and count % 100 != 11 else 1 if count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14) else 2,
    "uk": lambda count: 0 if count % 10 == 1 and count % 100 != 11 else 1 if count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14) else 2,
    "ar": lambda count: 1 if 3 <= count % 100 <= 10 else 2 if count % 100 >= 11 else 0,
    "pl": lambda count: 0 if count == 1 else 1 if count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14) else 2,
    "cs": lambda count: 0 if count == 1 else 1 if count in (2, 3, 4) else 2,
}
STYLE = (
    '<style class="community">.card .badge{align-self:flex-start;margin:.6rem .7rem 0;font-size:.68rem;font-weight:600;'
    "border-radius:999px;padding:.1rem .6rem}.card .wp{background:#e3ecfb;color:#1d4a94}.card .wb{background:#fdebd3;"
    "color:#8a4b08}.card .gen{background:#e4f1ec;color:#1f5c50}.feat{background:#f6f3ea;color:#1d2927;border-radius:14px;"
    "padding:.2rem 1rem}.feat h2{color:#1d2927}.stats{display:flex;flex-wrap:wrap;gap:.8rem;margin:1rem 0}.stats div{"
    "border:1px solid #d9dfe0;border-radius:12px;padding:.5rem 1rem}.stats strong{display:block;font-size:1.4rem}</style>\n"
)
DONUT_LANGUAGES = (
    ("fr", "Français", "#2a78d6"), ("en", "Anglais", "#eb6834"), ("de", "Allemand", "#1baf7a"),
    ("it", "Italien", "#eda100"), ("es", "Espagnol", "#e87ba4"), ("ja", "Japonais", "#008300"),
    ("ko", "Coréen", "#4a3aa7"), ("zh", "Chinois", "#e34948"), ("pl", "Polonais", "#8a4b08"), ("tr", "Turc", "#6b7775"),
    ("nl", "Néerlandais", "#0f7f8c"),
    ("ar", "Arabe", "#0b7285"),
    ("fa", "Persan", "#7a1f5c"),
    ("cs", "Tchèque", "#b0413e"),
    ("id", "Indonésien", "#c2410c"),
    ("hu", "Hongrois", "#5b6b1f"),
    ("pt", "Portugais", "#5c7cfa"),
    ("uk", "Ukrainien", "#1d5fb4"),
    ("vi", "Vietnamien", "#9d174d"),
    ("ru", "Russe", "#6d4c9f"),
)
DONUT_STYLE = (
    "<style>.donut{display:flex;flex-wrap:wrap;align-items:center;gap:1rem 2.5rem;margin:1.5rem 0 2rem}"
    ".donut figure{flex:0 1 20rem;margin:0 auto;text-align:center}.donut svg{width:100%;height:auto}"
    ".donut svg text{fill:currentColor;text-anchor:middle}.donut figcaption{font-size:.8rem}"
    ".donut i{display:inline-block;width:.75rem;height:.75rem;border-radius:3px;margin-right:.4rem}"
    ".donut .key{display:inline-block;margin:0 .5rem}"
    ".main-content .donut table{display:table;flex:1 1 18rem;width:auto;max-width:32rem;margin:0 auto;border-collapse:collapse}"
    ".main-content .donut th,.main-content .donut td{min-width:0;border:0;border-bottom:1px solid #d9dfe0;"
    "padding:.35rem .4rem;text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}"
    ".main-content .donut th:first-child{text-align:left}.main-content .donut tbody th{font-weight:400}"
    "@media (max-width:30rem){.main-content .donut th,.main-content .donut td{font-size:.75rem;padding:.3rem .15rem}}</style>"
)
DONUT = re.compile(r'<!-- anneau -->\n.*?<!-- /anneau -->\n|<div class="stats">\n.*?\n</div>\n', re.S)
MORE = re.compile(r"<!-- plus-de-livres -->\n.*?<!-- /plus-de-livres -->\n\n", re.S)
BLOCK = re.compile(r"<!-- contributeurs -->\n.*?<!-- /contributeurs -->\n", re.S)


def data_files(language):
    if language == "fr":
        return (DATA, LIBRARY, USERBOOKS)
    return (DATA.with_name(f"community.{language}.json"),)


def contributor_books(language="fr"):
    return [
        book for path in data_files(language) if path.exists() for book in json.loads(path.read_text(encoding="utf-8"))
    ]


def text(value):
    return html.escape(value).replace("{", "&#123;")


def form(language, forms, number):
    return forms[min(PLURALS.get(language, lambda count: count != 1)(number), len(forms) - 1)]


def counted(language, kind, number):
    return f"{number} {form(language, TEXTS[language][kind], number)}"


def generated_badge(language):
    return f'<span class="badge gen">{TEXTS[language]["generated"]}</span>'


def card(book, language="fr"):
    words = TEXTS[language]
    wikibook = urlsplit(book["url"]).hostname.endswith(".wikibooks.org")
    badge, site, unit = ("wb", "wikibooks", "pages") if wikibook else ("wp", "wikipedia", "articles")
    app = "https://wikipedia2book.toolforge.org/app?source=" + quote(book["url"], safe="")
    photo = ""
    if book.get("image"):
        position = f' style="object-position:{book["position"]}"' if "position" in book else ""
        address = f"https://fr.wikipedia.org/wiki/Special:FilePath/{book['image']}?width=420"
        photo = f'<img src="{address}" alt="" loading="lazy"{position}>'
    else:
        photo = '<div class="nophoto"></div>'
    return (
        f'<div class="card contrib"><a href="{app}">{photo}</a>'
        f'<span class="badge {badge}">{words[site]}</span><h4>{text(book["title"])}</h4>'
        f'<p class="sub">{text(book["subtitle"])}</p><p class="note">{text(book["note"])}</p>'
        f'<p class="note count">{counted(language, unit, book["count"])}</p>'
        f'<p class="note"><a href="{book["url"]}">{words["source"]} ↗</a></p>'
        f'<p class="actions"><a class="open" href="{app}">{words["open"]}</a></p></div>\n'
    )


def shelf(books, language="fr"):
    return '<div class="grid contrib">\n' + "".join(card(book, language) for book in books) + "</div>\n"


def add_style(page):
    return page if STYLE in page else page.replace("<style>", STYLE + "\n<style>", 1)


def theme_page(page, books, language="fr"):
    words = TEXTS[language]
    badge = generated_badge(language)
    page = BLOCK.sub("", page).replace(badge, "")
    page = re.sub(r'(?m)^(<div class="card">.*?)<h4>', rf"\1{badge}<h4>", page)
    if books:
        head = f"<!-- contributeurs -->\n## {words['title']}\n\n{shelf(books, language)}"
        if '<div class="grid">\n' in page:
            block = f"{head}\n## {words['generated_title']}\n<!-- /contributeurs -->\n"
            page = page.replace('<div class="grid">\n', block + '<div class="grid">\n', 1)
        else:
            block = f"{head}\n<!-- /contributeurs -->\n"
            page = page.replace(f"{words['soon']}\n\n", "").replace(words["photos"], block + words["photos"], 1)
    return add_style(page)


def portal_page(page, books, counts, language="fr"):
    words = TEXTS[language]
    for theme, count in counts.items():
        page = re.sub(rf'(<a href="{theme}\.html">.*?</a><p>)\d+ [^<]+', rf"\g<1>{counted(language, 'books', count)}", page)
    if "<!-- anneau -->" in page:
        return add_style(page)
    generated = int(re.search(r"\*\*(\d+) [^*]+\*\*", page)[1])
    stats = (
        f'<div class="stats">\n<div markdown="span">**{counted(language, "books", generated)}** {words["stats_generated"]}</div>\n'
        f'<div markdown="span">**{counted(language, "books", len(books))}** {words["stats_contributors"]}</div>\n</div>\n'
    )
    pattern = rf'(?:<div class="stats">\n.*?\n</div>\n|\*\*\d+ [^*]+\*\*{words["total"]}\.\n)\n*'
    page = re.sub(pattern, lambda found: f"{stats}\n", page, count=1, flags=re.S)
    return add_style(page)


def more_books(page, language):
    section = json.loads(FIND_BOOKS.read_text(encoding="utf-8")).get(language)
    if not section:
        return page
    links = "".join(f"- [{label}]({url})\n" for label, url in section["links"])
    block = f"<!-- plus-de-livres -->\n## {section['title']}\n\n{links}<!-- /plus-de-livres -->\n\n"
    return re.sub(r"(?m)^(?=.*\]\(prompts\.md\))", lambda found: block, MORE.sub("", page), count=1)


def add_more_books(folder=BOOKS, languages=None):
    for name, suffix in PORTALS:
        language = suffix[1:] or "en"
        path = folder / name
        if path.exists() and (not languages or language in languages):
            path.write_text(more_books(path.read_text(encoding="utf-8"), language), encoding="utf-8")


def library_books(folder=BOOKS):
    seen, found = set(), {}
    for language, _, _ in DONUT_LANGUAGES:
        suffix = "" if language == "en" else f".{language}"
        portal = folder / ("README.md" if language == "en" else f"books{suffix}.md")
        if not portal.exists():
            continue
        links = set()
        for theme in re.findall(r'href="([a-z0-9-]+)\.html"', portal.read_text(encoding="utf-8")):
            page = (folder / f"{theme}{suffix}.md").read_text(encoding="utf-8")
            links.update(re.findall(r'class="open" href="([^"]*)"', page))
        found[language] = links - seen
        seen |= links
    return found


def french_number(number):
    return f"{number:,}".replace(",", "\u202f")


def ring(radius, width, segments, total):
    length_of_ring = 2 * math.pi * radius
    circles, start = [], 0.0
    for count, colour, label in segments:
        if not count:
            continue
        length = length_of_ring * count / total
        circles.append(
            f'<circle r="{radius}" cx="100" cy="100" fill="none" stroke="{colour}" stroke-width="{width}" '
            f'stroke-dasharray="{max(length - 1, 0.5):.2f} {length_of_ring:.2f}" stroke-dashoffset="{-start:.2f}" '
            f'transform="rotate(-90 100 100)"><title>{label} : {french_number(count)}</title></circle>'
        )
        start += length
    return circles


def lighter(colour):
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * 0.45 + 255 * 0.55):02x}" for i in (1, 3, 5))


def table_row(head, contributors, generated):
    return (
        f'<tr><th scope="row">{head}</th><td>{french_number(contributors)}</td><td>{french_number(generated)}</td>'
        f"<td><strong>{french_number(contributors + generated)}</strong></td></tr>"
    )


def donut(found):
    total = sum(map(len, found.values()))
    inner, outer, rows, sums = [], [], [], [0, 0]
    for language, name, colour in sorted(DONUT_LANGUAGES, key=lambda entry: -len(found.get(entry[0], ()))):
        links = found.get(language)
        if not links:
            continue
        generated = sum("json=" in link for link in links)
        contributors = len(links) - generated
        sums = [sums[0] + contributors, sums[1] + generated]
        inner.append((len(links), colour, name))
        outer.append((contributors, colour, f"{name}, contributeurs"))
        outer.append((generated, lighter(colour), f"{name}, générés"))
        rows.append(table_row(f'<i style="background:{colour}" aria-hidden="true"></i>{name}', contributors, generated))
    return "\n".join((
        "<!-- anneau -->",
        DONUT_STYLE,
        '<div class="donut">',
        "<figure>",
        f'<svg viewBox="0 0 200 200" role="img" aria-label="{french_number(total)} livres au total, toutes langues ; détail dans le tableau">',
        *ring(59.5, 27, inner, total),
        *ring(88, 24, outer, total),
        f'<text x="100" y="101" font-size="24" font-weight="700">{french_number(total)}</text>',
        '<text x="100" y="115" font-size="8.5">livres au total</text>',
        "</svg>",
        "<figcaption>Couronne intérieure : langue<br>Couronne extérieure :<br>"
        '<span class="key"><i style="background:#55545a" aria-hidden="true"></i>contributeurs (foncé)</span>'
        '<span class="key"><i style="background:#c5c4ca" aria-hidden="true"></i>générés (clair)</span></figcaption>',
        "</figure>",
        '<table aria-label="Nombre de livres par langue">',
        '<thead><tr><th scope="col">Langue</th><th scope="col">Contributeurs</th><th scope="col">Générés</th><th scope="col">Total</th></tr></thead>',
        "<tbody>",
        *rows,
        "</tbody>",
        f"<tfoot>{table_row('<strong>Toutes</strong>', *sums)}</tfoot>",
        "</table>",
        "</div>",
        "<!-- /anneau -->",
    )) + "\n"


def update_donut(folder=BOOKS):
    portal = folder / TEXTS["fr"]["portal"]
    if not portal.exists():
        return
    found = library_books(folder)
    if not found.get("fr"):
        return
    block = donut(found)
    page = DONUT.sub(lambda match: block, portal.read_text(encoding="utf-8"), count=1)
    portal.write_text(page, encoding="utf-8")


def theme_tiles(folder, portal, suffix):
    def tile(found):
        page = (folder / f"{found[1]}{suffix}.md").read_text(encoding="utf-8")
        hidden = "" if '<div class="card' in page else ' style="display:none"'
        return f'<div class="card"{hidden}><a href="{found[1]}.html">'

    return re.sub(r'<div class="card"(?: style="display:none")?><a href="([a-z0-9-]+)\.html">', tile, portal)


def hide_empty_tiles(folder=BOOKS, languages=None):
    for name, suffix in PORTALS:
        if languages and (suffix[1:] or "en") not in languages:
            continue
        path = folder / name
        if not path.exists():
            continue
        path.write_text(theme_tiles(folder, path.read_text(encoding="utf-8"), suffix), encoding="utf-8")


def apply_language(folder, language):
    words = TEXTS[language]
    books = contributor_books(language)
    portal = folder / words["portal"]
    themes = re.findall(r'<a href="([a-z0-9-]+)\.html">.*?</a><p>\d+ ', portal.read_text(encoding="utf-8"))
    missing = {book["theme"] for book in books} - set(themes)
    if missing:
        raise SystemExit(f"thèmes inconnus : {sorted(missing)}")
    counts = {}
    for theme in themes:
        path = folder / f"{theme}{words['suffix']}.md"
        mine = [book for book in books if book["theme"] == theme]
        page = theme_page(path.read_text(encoding="utf-8"), mine, language)
        path.write_text(page, encoding="utf-8")
        counts[theme] = page.count('<div class="card">') + len(mine)
    portal.write_text(portal_page(portal.read_text(encoding="utf-8"), books, counts, language), encoding="utf-8")


def apply(folder=BOOKS, languages=None):
    for language in TEXTS:
        if (not languages or language in languages) and contributor_books(language):
            apply_language(folder, language)
    hide_empty_tiles(folder, languages)
    add_more_books(folder, languages)
    update_donut(folder)


if __name__ == "__main__":
    apply()
