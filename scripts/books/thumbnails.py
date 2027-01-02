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

import argparse
import asyncio
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

import books
import community
from app import main, wikipedia_api
from app.models import Article

CATALOGUE = community.BOOKS / "catalogue"
PARALLEL = 1
NOT_NICE = re.compile(
    r"flag|drapeau|bandera|bandeira|bandiera|bendera|flagge|fahne|vlag|vlajka|zászló|bayra|флаг|прапор|پرچم|علم_|旗|"
    r"coat[ _]of[ _]arms|\bcoa\b|blason|armoiries|escudo|wappen|stemma|bras[ãa]o|herb[ _]|znak|címer|герб|شعار|"
    r"emblem|insigne|unterschrift|timbre|карта|نقشه|خريطة|地図|地图|diagram|schema|scheme|"
    r"\b(?:seals?|logos?|icons?|banner|signature|firma|stamps?|maps?\d*|carte|mapa|karte|kaart|harita|locator|location|charts?|graphs?|plans?)\b",
    re.I,
)


def banned(name):
    name = unquote(name)
    return name.lower().endswith((".svg", ".gif")) or bool(NOT_NICE.search(name.replace("_", " ")) or NOT_NICE.search(name))


def nice(name):
    return unquote(name).lower().endswith((".jpg", ".jpeg")) and not banned(name)


def community_files():
    return {("fr" if path.name == "community.json" else path.name.split(".")[1]): path for path in sorted(Path(__file__).parent.glob("community*.json"))}


def catalogue_books(language):
    return sorted((CATALOGUE / language).glob("*.json"))


async def contributor_image(url):
    host = urlsplit(url).hostname.split(".")[0]
    project = await main.project_from_sources([url], host, False)
    return project.cover_image and project.cover_image.url


async def generated_image(path):
    data = json.loads(path.read_text(encoding="utf-8"))["projects"][0]
    order = {key: index for index, key in enumerate(data.get("article_order", []))}
    articles = [Article.model_validate(article) for article in data["main_articles"]]
    articles.sort(key=lambda article: order.get(article.key, len(order)))
    async with wikipedia_api.MediaWikiClient() as client:
        found = (await main.default_images(client, articles))["cover_image"]
    return found and found["url"]


def file_name(url):
    if not url:
        return ""
    parts = urlsplit(url).path.split("/")
    return unquote(parts[-2] if "thumb" in parts else parts[-1])


def only_nice_images():
    names = wikipedia_api.lead_image_names
    wikipedia_api.lead_image_names = lambda page: [name for name in names(page) if nice(name)]
    wikipedia_api.LEAD_IMAGE_TYPES = {"image/jpeg"}


async def fetch(language, cache):
    done = {}
    if cache.exists():
        done = {row["key"]: row for row in map(json.loads, cache.read_text(encoding="utf-8").splitlines()) if "error" not in row and (not row["image"] or nice(row["image"]))}
    entries = community_files()
    wanted = [(book["url"], contributor_image(book["url"])) for book in json.loads(entries[language].read_text(encoding="utf-8"))] if language in entries else []
    wanted += [(f"{language}/{path.name}", generated_image(path)) for path in catalogue_books(language)]
    gate = asyncio.Semaphore(PARALLEL)
    with cache.open("a", encoding="utf-8") as out:
        async def one(key, task):
            if key in done:
                task.close()
                return
            async with gate:
                try:
                    row = {"key": key, "image": file_name(await asyncio.wait_for(task, 300))}
                except Exception as error:
                    row = {"key": key, "error": f"{type(error).__name__}: {error}"[:300]}
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            out.flush()

        await asyncio.gather(*(one(key, task) for key, task in wanted))
    print(language, "terminé :", len(wanted), "livres")


def same(first, second):
    return unquote(first).replace(" ", "_") == unquote(second).replace(" ", "_")


# NE PAS changer la couverture des livres pour adultes : elle est choisie à la main, sans nudité ni scène explicite.
def chosen_by_hand():
    return {book for page in community.BOOKS.glob("adults*.md") for book in re.findall(r"catalogue%2F([^\"]+\.json)", page.read_text(encoding="utf-8"))}


def apply(caches):
    images = {}
    for cache in sorted(caches.glob("*.jsonl")):
        images.update({row["key"]: row["image"] for row in map(json.loads, cache.read_text(encoding="utf-8").splitlines()) if row.get("image") and nice(row["image"])})
    for language, path in community_files().items():
        listed = json.loads(path.read_text(encoding="utf-8"))
        for book in listed:
            name = images.get(book["url"])
            if name and unquote(book.get("image", "")).replace(" ", "_") != name:
                book["image"] = quote(name, safe="")
                book.pop("position", None)
            elif not name and book.get("image") and banned(book["image"]):
                book.pop("image")
                book.pop("position", None)
        text = path.read_text(encoding="utf-8")
        indent = re.search(r"\n( +)", text)
        path.write_text(json.dumps(listed, ensure_ascii=False, indent=len(indent[1]) if indent else None) + ("\n" if text.endswith("\n") else ""), encoding="utf-8")
    changed, adults = {}, chosen_by_hand()
    for yaml_path in sorted(CATALOGUE.glob("*/*.yaml")):
        language, stem = yaml_path.parent.name, yaml_path.stem
        paths = [path for path in catalogue_books(language) if re.fullmatch(rf"{re.escape(stem)}(-complet|-\d+)?", path.stem)]
        paths.sort(key=lambda path: (path.stem != stem, not path.stem.endswith("-complet"), path.stem))
        name = paths and images.get(f"{language}/{paths[0].name}")
        if not name or f"{language}%2F{paths[0].name}" in adults:
            continue
        new = books.file_page(name.replace("_", " "))
        summary = yaml_path.read_text(encoding="utf-8")
        old = json.loads(re.search(r"(?m)^cover_photo: (.*)$", summary)[1])
        back = json.loads(re.search(r"(?m)^back_photo: (.*)$", summary)[1])
        if same(old, new):
            continue
        if same(back, new):
            back = old
        for path in paths:
            project = json.loads(path.read_text(encoding="utf-8"))["projects"][0]
            project["cover_image"] = {"url": new, "title": name}
            project["back_image"] = {"url": back, "title": unquote(back.split(":")[-1])}
            path.write_text(books.workspace_text(project), encoding="utf-8")
            changed[f"{language}%2F{path.name}"] = name
        summary = re.sub(r"(?m)^cover_photo: .*$", lambda found: f"cover_photo: {json.dumps(new, ensure_ascii=False)}", summary)
        summary = re.sub(r"(?m)^back_photo: .*$", lambda found: f"back_photo: {json.dumps(back, ensure_ascii=False)}", summary)
        yaml_path.write_text(summary, encoding="utf-8")
    for page in sorted(community.BOOKS.glob("*.md")):
        before = page.read_text(encoding="utf-8")
        after = re.sub(
            r'(<div class="card"><a href="[^"]*?catalogue%2F([^"]+)"><img src="https://fr\.wikipedia\.org/wiki/Special:FilePath/)[^?"]*',
            lambda found: found[1] + quote(changed[found[2]], safe="") if found[2] in changed else found[0],
            before,
        )
        if after != before:
            page.write_text(after, encoding="utf-8")
    community.apply()
    print(len(changed), "fichiers de livres générés changés")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Vignette de chaque livre de la bibliothèque : la première image de son premier article.")
    parser.add_argument("command", choices=("fetch", "apply"))
    parser.add_argument("cache", type=Path)
    parser.add_argument("--language")
    arguments = parser.parse_args()
    if arguments.command == "apply":
        apply(arguments.cache)
    else:
        wikipedia_api.API_INTERVAL_S = 3.0
        only_nice_images()
        arguments.cache.mkdir(parents=True, exist_ok=True)
        asyncio.run(fetch(arguments.language, arguments.cache / f"{arguments.language}.jsonl"))
