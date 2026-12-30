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

import argparse
import json
import re
from pathlib import Path

import books

VOLUME_LIMIT = 300
UNPLACED = "?"
ORDER_SENTENCES = {
    "fr": (
        r"Les articles principaux viennent en premier, .*? les tranches de l'alphabet\.",
        "Ils sont rangés en chapitres selon un plan de lecture, du plus général au plus particulier, établi d'après les titres.",
    ),
    "en": (
        r"The main articles come first, .*? the letters of the alphabet\.",
        "They are arranged in chapters that form a reading plan, from the general to the particular, based on their titles.",
    ),
    "es": (
        r"Primero van los artículos principales .*? las letras del alfabeto\.",
        "Están ordenados en capítulos según un plan de lectura, de lo general a lo particular, a partir de sus títulos.",
    ),
    "it": (
        r"Prima vengono le voci principali, .*? le lettere dell'alfabeto\.",
        "Sono ordinate in capitoli secondo un piano di lettura, dal generale al particolare, in base ai titoli.",
    ),
    "de": (
        r"Zuerst kommen die Hauptartikel, .*? die Buchstaben des Alphabets\.",
        "Sie sind nach einem Leseplan in Kapitel geordnet, vom Allgemeinen zum Besonderen, anhand ihrer Titel.",
    ),
}
COUNTED = r"(?= (?:articles?|artículos?|voci|voce|articol[io]|Artikel)\b)"


class ExistingBook:
    def __init__(self, path):
        import yaml

        self.path = Path(path).resolve()
        self.summary = getattr(yaml, "CSafeLoader", yaml.SafeLoader)(self.path.read_text(encoding="utf-8")).get_single_data()
        self.language = self.summary["language"]
        self.volumes = self.summary["volumes"]
        self.complete = self.path.with_name(self.path.stem + "-complet.json")

    def chapters(self):
        found = []
        for volume in self.volumes:
            for chapter in volume.get("chapters") or [{"title": self.summary["title"], "articles": volume["articles"]}]:
                titles = [article["title"] for article in chapter["articles"]]
                if found and found[-1][0] == chapter["title"]:
                    found[-1][1].extend(titles)
                else:
                    found.append((chapter["title"], titles))
        return found

    def titles(self):
        return [title for _, titles in self.chapters() for title in titles]


def targets(book, wiki):
    titles = book.titles()
    rows = wiki.articles(book.language, set(titles))
    kept, items, doubtful = {}, {}, []
    for title in titles:
        row = rows[title]
        stays = row["missing"] or row["section"]
        kept[title] = title if stays else row["title"]
        items.setdefault(kept[title], None if stays else row["item"])
        if stays or row["disambiguation"]:
            doubtful.append((title, "absent" if row["missing"] else "homonymie" if row["disambiguation"] else f"section de {row['title']}"))
    return kept, items, doubtful


def current(book, kept):
    seen, chapters = set(), []
    for name, titles in book.chapters():
        chapter = []
        for title in titles:
            if kept[title] not in seen:
                seen.add(kept[title])
                chapter.append(kept[title])
        if chapter:
            chapters.append((name, chapter))
    return chapters


def write_plan(plan, chapters):
    plan.write_text("".join(f"# {name}\n" + "".join(title + "\n" for title in titles) for name, titles in chapters), encoding="utf-8")


def outline(book, wiki, plan):
    kept, _, doubtful = targets(book, wiki)
    chapters = current(book, kept)
    write_plan(plan, chapters)
    number = 0
    for name, titles in chapters:
        print("#", name)
        for title in titles:
            number += 1
            print(number, title)
    print(f"{len(kept)} titres, {len(set(kept) - set(kept.values()))} redirection(s) suivie(s), {len(book.titles()) - number} doublon(s) retiré(s)")
    for title, reason in doubtful:
        print("douteux :", title, ":", reason)


def read_plan(plan, order):
    chapters = []
    for line in plan.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("# "):
            chapters.append((line[2:].strip(), []))
        elif line and not chapters:
            raise SystemExit(f"article avant le premier chapitre : {line}")
        elif line.startswith("@ "):
            for part in line[2:].split():
                first, _, last = part.partition("-")
                if not 1 <= int(first) <= int(last or first) <= len(order):
                    raise SystemExit(f"numéro hors de la liste : {part}")
                chapters[-1][1].extend(order[int(first) - 1:int(last or first)])
        elif line:
            chapters[-1][1].append(line)
    if not chapters or not all(titles for _, titles in chapters):
        raise SystemExit("plan vide, ou chapitre sans article")
    if any(name == UNPLACED for name, _ in chapters):
        raise SystemExit(f"articles encore à placer sous « # {UNPLACED} »")
    return chapters


def translate(book, wiki, plan, model, model_plan):
    kept, items, _ = targets(book, wiki)
    order = [title for _, titles in current(book, kept) for title in titles]
    model_kept, model_items, _ = targets(model, wiki)
    by_item = {items[title]: title for title in reversed(order) if items[title]}
    model_order = [title for _, titles in current(model, model_kept) for title in titles]
    chapters, placed = [], set()
    for name, titles in read_plan(model_plan, model_order):
        found = [by_item[model_items[title]] for title in titles if model_items.get(title) in by_item]
        found = [title for title in dict.fromkeys(found) if title not in placed]
        placed.update(found)
        if found:
            chapters.append((name, found))
    left = [title for title in order if title not in placed]
    write_plan(plan, chapters + ([(UNPLACED, left)] if left else []))
    print(f"{plan} : {len(placed)} articles placés, {len(left)} à placer, titres de chapitre à traduire")
    for title in left:
        print(order.index(title) + 1, title)


def share(chapters, count):
    sizes = [len(titles) for _, titles in chapters]
    total = sum(sizes)
    if not count <= total <= count * VOLUME_LIMIT:
        raise SystemExit(f"{total} articles ne tiennent pas dans {count} volume(s) de {VOLUME_LIMIT} articles")

    def cut(limit):
        parts, size = [[]], 0
        for number, chapter in enumerate(chapters):
            left, wanted = len(chapters) - number, count - len(parts)
            if parts[-1] and (size + sizes[number] > limit or left == wanted):
                parts.append([])
                size = 0
            parts[-1].append(chapter)
            size += sizes[number]
        return parts if len(parts) == count else None

    for limit in range(max(sizes), VOLUME_LIMIT + 1):
        parts = cut(limit)
        if parts:
            return parts
    return share_articles(chapters, count, total)


def share_articles(chapters, count, total):
    parts, waiting = [], list(chapters)
    for volumes in range(count, 0, -1):
        wanted, least = round(total / volumes), total - VOLUME_LIMIT * (volumes - 1)
        ends = [sum(len(titles) for _, titles in waiting[:number]) for number in range(1, len(waiting) + 1)]
        ends = [end for end in ends if max(least, volumes == 1 and total) <= end <= min(VOLUME_LIMIT, total - volumes + 1)]
        size = min(ends, key=lambda end: abs(end - wanted), default=wanted)
        total -= size
        part = []
        while size:
            name, titles = waiting.pop(0)
            part.append((name, titles[:size]))
            if titles[size:]:
                waiting.insert(0, (name, titles[size:]))
            size -= len(part[-1][1])
        parts.append(part)
    return parts


def introduction(book, text, old, new):
    text = re.sub(rf"\b{old}{COUNTED}", str(new), text)
    pattern, sentence = ORDER_SENTENCES[book.language]
    return re.sub(pattern, lambda _: sentence, text)


def arrange(book, wiki, plan, text=None):
    kept, _, _ = targets(book, wiki)
    chapters = read_plan(plan, [title for _, titles in current(book, kept) for title in titles])
    planned = [title for _, titles in chapters for title in titles]
    wanted = set(kept.values())
    problems = [
        f"{label} : {', '.join(sorted(titles))}"
        for label, titles in (
            ("retirés du livre", wanted - set(planned)),
            ("absents du livre", set(planned) - wanted),
            ("en double dans le plan", {title for title in planned if planned.count(title) > 1}),
        )
        if titles
    ]
    if problems:
        raise SystemExit("\n".join(problems))
    old, new, language = len(book.titles()), len(planned), book.language
    parts = share(chapters, len(book.volumes))
    text = text or introduction(book, book.summary["introduction"], old, new)
    book.summary["introduction"] = text
    files = {}
    for volume, part in zip(book.volumes, parts):
        path = book.path.with_name(volume["json"])
        project = json.loads(path.read_text(encoding="utf-8"))["projects"][0]
        titles = [title for _, articles in part for title in articles]
        listed = re.fullmatch(r"(.+? : ).+, …", volume["subtitle"])
        if volume["tome"] > 1 and listed:
            volume["subtitle"] = project["book_subtitle"] = listed[1] + ", ".join(titles[:3]) + ", …"
        volume.pop("articles", None)
        volume["chapters"] = [
            {"title": name, "articles": [{"title": title, "url": books.article_url(language, title)} for title in articles]}
            for name, articles in part
        ]
        project.update(books.contents(language, part), introduction=text)
        files[path] = books.workspace_text(project)
    if book.complete.exists():
        project = json.loads(book.complete.read_text(encoding="utf-8"))["projects"][0]
        project.update(books.contents(language, chapters), introduction=text)
        files[book.complete] = books.workspace_text(project)
    files[book.path] = books.summary_text(book.summary)
    folder = books.ROOT / "docs" / "books"
    link = f'href="{book.path.relative_to(folder).as_posix()}"' if book.path.is_relative_to(folder) else None
    for page in sorted(folder.glob("*.md")) if link else []:
        rows = page.read_text(encoding="utf-8").splitlines(keepends=True)
        if not any(link in row for row in rows):
            continue
        count = books.count_line(page.name.split(".")[1] if page.name.count(".") > 1 else "en", new, len(parts))
        changed = [re.sub(r'<p class="note count">.*?</p>', count, row) if link in row else row for row in rows]
        if changed != rows:
            files[page] = "".join(changed)
    for path, content in files.items():
        path.write_text(content, encoding="utf-8")
    print(f"{book.path.name} : {old} articles, {new} après rangement, {len(chapters)} chapitres, volumes de", [sum(len(t) for _, t in part) for part in parts])
    paragraphs = "\n\n".join(text.split("\n\n")[:3])
    if re.search(r"alphab|alfab|chapitre|chapter|capítulo|capitol|Kapitel", paragraphs) and ORDER_SENTENCES[language][1] not in text:
        print("introduction à relire, elle décrit un ordre ou des chapitres (--introduction pour la remplacer) :\n" + paragraphs)


def main():
    parser = argparse.ArgumentParser(description="Range un livre existant de docs/books selon un plan de lecture, sans doublon.")
    parser.add_argument("command", choices=("outline", "translate", "arrange"))
    parser.add_argument("book", help="fichier YAML du livre")
    parser.add_argument("plan", type=Path, help="plan de lecture, hors du dépôt : « # chapitre », puis un titre par ligne ou « @ 1 4 7-9 »")
    parser.add_argument("--introduction", type=Path, help="fichier de la nouvelle introduction, pour arrange")
    parser.add_argument("--model", nargs=2, metavar=("YAML", "PLAN"), help="livre déjà rangé dans une autre langue et son plan, pour translate")
    arguments = parser.parse_args()
    book, wiki = ExistingBook(arguments.book), books.Wiki(arguments.plan.resolve().parent / "cache")
    if arguments.command == "outline":
        outline(book, wiki, arguments.plan)
    elif arguments.command == "translate":
        if not arguments.model:
            parser.error("translate demande --model")
        translate(book, wiki, arguments.plan, ExistingBook(arguments.model[0]), Path(arguments.model[1]))
    else:
        text = arguments.introduction.read_text(encoding="utf-8").strip() if arguments.introduction else None
        arrange(book, wiki, arguments.plan, text)


if __name__ == "__main__":
    main()
