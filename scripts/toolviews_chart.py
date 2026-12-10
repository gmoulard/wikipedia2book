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
import math
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

import toolforge_hourly
from toolviews_stats import read_rows

DAILY_DAYS = 62
MONTHLY_MONTHS = 24
HOURLY_HOURS = 48
HOUR = "%Y-%m-%dT%H"
SOURCE = "https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv"
# Hits en bleu, générations de PDF en vert, sur tous les diagrammes de la page.
HITS_COLOR = "#3366cc"
PDF_COLOR = "#2e9e44"
PAGES_COLOR = "#e08a1e"
LANGUAGE_DAYS = 62
LANGUAGE_BARS = 15
LANGUAGE_RECENT_DAYS = 7


def xychart(title, labels, values, width, unit="Hits", color=HITS_COLOR):
    axis = ", ".join(f'"{label}"' for label in labels)
    return "\n".join([
        "```mermaid",
        f'%%{{init: {{"xyChart": {{"width": {width}, "showDataLabel": true, "showDataLabelOutsideBar": true}}, '
        f'"themeVariables": {{"xyChart": {{"plotColorPalette": "{color}"}}}}}}}}%%',
        "xychart-beta",
        f'    title "{title}"',
        f"    x-axis [{axis}]",
        f'    y-axis "{unit}" 0 --> {math.ceil(max(max(values), 1) * 1.15)}',
        f"    bar [{', '.join(str(value) for value in values)}]",
        "```",
    ])


def unique_labels(labels):
    # NE PAS laisser deux étiquettes identiques : Mermaid place les barres par étiquette et superpose celles qui se répètent.
    seen = defaultdict(int)
    unique = []
    for label in labels:
        unique.append(label + "\u200b" * seen[label])
        seen[label] += 1
    return unique


def day_labels(days):
    return unique_labels([f"{day.day}/{day.month}" if i == 0 or day.day == 1 else str(day.day) for i, day in enumerate(days)])


def hour_labels(hours):
    return unique_labels([f"{hour.day}/{hour.month}" if i == 0 or hour.hour == 0 else f"{hour:%H}" for i, hour in enumerate(hours)])


def hourly_section(hourly):
    totals = defaultdict(int)
    for (hour, _), hits in hourly.items():
        totals[hour] += hits
    if not totals:
        return []
    end = datetime.strptime(max(totals), HOUR)
    first = max(end - timedelta(hours=HOURLY_HOURS - 1), datetime.strptime(min(totals), HOUR))
    hours = [first + timedelta(hours=i) for i in range((end - first) // timedelta(hours=1) + 1)]
    return [
        f"### Hourly hits / Hits par heure (UTC, last {HOURLY_HOURS} hours / {HOURLY_HOURS} dernières heures)",
        "Source: Toolforge webservice logs, read every day and just before each deployment, since they are "
        "erased at each restart. Every request seen by the application counts, static files included; "
        "an hour whose logs were lost before being read shows 0.",
        "Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. "
        "Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. "
        "À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.",
        f"<div id=\"hourly-data\" hidden data-hours='{json.dumps(dict(sorted(totals.items())), separators=(',', ':'))}'></div>",
        xychart(
            f"Hourly hits (UTC) {hours[0]:%d/%m %Hh} - {hours[-1]:%d/%m %Hh}",
            hour_labels(hours),
            [totals.get(hour.strftime(HOUR), 0) for hour in hours],
            1000,
        ),
    ]


def hourly_generations_section(generations):
    totals = defaultdict(int)
    for (hour, _, _), count in generations.items():
        totals[hour] += count
    if not totals:
        return []
    end = datetime.strptime(max(totals), HOUR)
    first = max(end - timedelta(hours=HOURLY_HOURS - 1), datetime.strptime(min(totals), HOUR))
    hours = [first + timedelta(hours=i) for i in range((end - first) // timedelta(hours=1) + 1)]
    return [
        f"### Hourly PDF generations / Générations de PDF par heure (UTC, last {HOURLY_HOURS} hours / {HOURLY_HOURS} dernières heures)",
        "Finished, failed and abandoned generations together, from the same Toolforge logs as the daily chart.",
        "Générations terminées, en erreur et abandonnées ensemble, d'après les mêmes journaux que le graphique par jour.",
        xychart(
            f"Hourly generations (UTC) {hours[0]:%d/%m %Hh} - {hours[-1]:%d/%m %Hh}",
            hour_labels(hours),
            [totals.get(hour.strftime(HOUR), 0) for hour in hours],
            1000,
            "Generations",
            PDF_COLOR,
        ),
    ]


def _daily_generations(generations):
    daily = defaultdict(lambda: defaultdict(int))
    for (hour, _, status), count in generations.items():
        daily[hour[:10]][status] += count
    return daily


def generations_section(generations):
    daily = _daily_generations(generations)
    if not daily:
        return []
    first, last = date.fromisoformat(min(daily)), date.fromisoformat(max(daily))
    days = [(first + timedelta(days=i)).isoformat() for i in range((last - first).days + 1)][-DAILY_DAYS:]
    totals = {status: sum(day[status] for day in daily.values()) for status in ("done", "error", "aborted")}
    return [
        f"### Daily PDF generations / Générations de PDF par jour ({len(days)} days)",
        f"Since {first}: **{sum(totals.values())}** generations, {totals['done']} finished, "
        f"{totals['error']} with an error, {totals['aborted']} abandoned. A book in volumes counts one generation per volume.",
        f"Depuis le {first:%d/%m/%Y} : **{sum(totals.values())}** générations, {totals['done']} terminées, "
        f"{totals['error']} en erreur, {totals['aborted']} abandonnées. Un livre en volumes compte une génération par volume. "
        "Source : journaux du webservice Toolforge, relevés comme les hits par heure.",
        xychart(
            f"Daily generations {date.fromisoformat(days[0]):%d/%m/%Y} - {date.fromisoformat(days[-1]):%d/%m/%Y}",
            day_labels([date.fromisoformat(day) for day in days]),
            [sum(daily[day].values()) if day in daily else 0 for day in days],
            1000,
            "Generations",
            PDF_COLOR,
        ),
    ]


def share(count, total):
    percent = count * 100 / total
    return "< 0.1 %" if 0 < percent < 0.05 else f"{percent:.1f} %"


def language_table(languages, start, last):
    pages = defaultdict(int)
    days = defaultdict(set)
    recent = defaultdict(int)
    recent_start = (last - timedelta(days=LANGUAGE_RECENT_DAYS - 1)).isoformat()
    for (hour, _, language), count in languages.items():
        day = hour[:10]
        if day < start or not count:
            continue
        pages[language] += count
        days[language].add(day)
        if day >= recent_start:
            recent[language] += count
    total = sum(pages.values())
    if not total:
        return []
    rows = [
        "| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |",
        "|---|--:|--:|--:|--:|--:|---|---|",
    ]
    for language, count in sorted(pages.items(), key=lambda item: (-item[1], item[0])):
        active = sorted(days[language])
        rows.append(
            f"| {language} | {count} | {share(count, total)} | {recent[language]} | {len(active)} | {round(count / len(active))} | "
            f"{date.fromisoformat(active[0]):%d/%m/%Y} | {date.fromisoformat(active[-1]):%d/%m/%Y} |"
        )
    return [
        f"### Statistics by language / Statistiques par langue ({(last - date.fromisoformat(start)).days + 1} days / jours)",
        f"{len(pages)} languages / langues. Share of the pages, pages of the last {LANGUAGE_RECENT_DAYS} days, days with at least one page, average pages on those days, first and last day seen.",
        f"Part des pages, pages des {LANGUAGE_RECENT_DAYS} derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.",
        "\n".join(rows),
    ]


PERIOD_COLUMNS = 6


def period_spans(hours):
    end = datetime.strptime(max(hours), HOUR)
    first = max(end - timedelta(hours=HOURLY_HOURS - 1), datetime.strptime(min(hours), HOUR))
    last_day, first_day = end.date(), date.fromisoformat(min(hours)[:10])
    days = [last_day - timedelta(days=i) for i in range(min(DAILY_DAYS, (last_day - first_day).days + 1) - 1, -1, -1)]
    return (
        [first + timedelta(hours=i) for i in range((end - first) // timedelta(hours=1) + 1)],
        days,
        _months(min(hours)[:7], max(hours)[:7]),
    )


def period_charts(title, title_fr, totals, unit, color):
    totals = {hour: value for hour, value in totals.items() if value}
    if not totals:
        return []
    hours, days, months = period_spans(totals)
    daily, monthly = defaultdict(int), defaultdict(int)
    for hour, value in totals.items():
        daily[hour[:10]] += value
        monthly[hour[:7]] += value
    return [
        f"### {title} per hour / {title_fr} par heure (UTC, last {len(hours)} hours / {len(hours)} dernières heures)",
        xychart(f"{title} per hour (UTC) {hours[0]:%d/%m %Hh} - {hours[-1]:%d/%m %Hh}", hour_labels(hours), [totals.get(hour.strftime(HOUR), 0) for hour in hours], 1000, unit, color),
        f"### {title} per day / {title_fr} par jour ({len(days)} days / jours)",
        xychart(f"{title} per day {days[0]:%d/%m/%Y} - {days[-1]:%d/%m/%Y}", day_labels(days), [daily.get(day.isoformat(), 0) for day in days], 1000, unit, color),
        f"### {title} per month / {title_fr} par mois ({len(months)} months / mois)",
        xychart(f"{title} per month", months, [monthly.get(month, 0) for month in months], 700, unit, color),
    ]


def _table(header, rows):
    return "\n".join(["| " + " | ".join(header) + " |", "|---|" + "--:|" * (len(header) - 1), *("| " + " | ".join(str(cell) for cell in row) + " |" for row in rows)])


def _collapsed(summary, table):
    return f'<details markdown="1">\n<summary>{summary}</summary>\n\n{table}\n\n</details>'


def period_tables(title, title_fr, values, label=str):
    values = {key: value for key, value in values.items() if value}
    if not values:
        return []
    totals = defaultdict(int)
    for (_, category), value in values.items():
        totals[category] += value
    ranking = [category for category, _ in sorted(totals.items(), key=lambda item: (-item[1], item[0]))]
    shown, others = ranking[:PERIOD_COLUMNS], set(ranking[PERIOD_COLUMNS:])
    header = ["Period / Période", "Total", *(label(category) for category in shown), *(["other / autres"] if others else [])]
    hours, days, months = period_spans({hour for hour, _ in values})
    grouped = {"hour": defaultdict(lambda: defaultdict(int)), "day": defaultdict(lambda: defaultdict(int)), "month": defaultdict(lambda: defaultdict(int))}
    for (hour, category), value in values.items():
        column = "other" if category in others else category
        for name, period in (("hour", hour), ("day", hour[:10]), ("month", hour[:7])):
            grouped[name][period][column] += value

    def rows(name, periods):
        return [
            [period, sum(grouped[name][period].values()), *(grouped[name][period].get(category, 0) for category in shown), *([grouped[name][period].get("other", 0)] if others else [])]
            for period in reversed(periods)
        ]

    return [
        f"### {title} per hour, day and month / {title_fr} par heure, par jour et par mois",
        _collapsed(f"Per hour (UTC, last {len(hours)} hours) / Par heure (UTC, {len(hours)} dernières heures)", _table(header, rows("hour", [hour.strftime(HOUR) for hour in hours]))),
        _collapsed(f"Per day ({len(days)} days) / Par jour ({len(days)} jours)", _table(header, rows("day", [day.isoformat() for day in days]))),
        _table(header, rows("month", months)),
    ]


def _summed_pairs(values):
    summed = defaultdict(lambda: (0, 0))
    for (hour, _, *rest), (first, second) in values.items():
        old_first, old_second = summed[(hour, None, *rest)]
        summed[(hour, None, *rest)] = (old_first + first, old_second + second)
    return summed


def _hour_totals(sources, start):
    totals = defaultdict(int)
    for (hour, _, _, _), (urls, _) in sources.items():
        if hour[:10] >= start:
            totals[hour] += urls
    return totals


def _summed(values):
    summed = defaultdict(int)
    for (hour, _, *rest), value in values.items():
        summed[(hour, None, *rest)] += value
    return summed


def languages_sections(languages):
    hourly_pages = defaultdict(int)
    for (hour, _, _), pages in languages.items():
        hourly_pages[hour] += pages
    daily = defaultdict(int)
    by_language = defaultdict(int)
    for (hour, _, language), pages in languages.items():
        daily[hour[:10]] += pages
        by_language[language] += pages
    if not daily:
        return []
    last = date.fromisoformat(max(daily))
    days = [last - timedelta(days=i) for i in range(LANGUAGE_DAYS - 1, -1, -1)]
    days = days[next(i for i, day in enumerate(days) if daily.get(day.isoformat())):]
    start = days[0].isoformat()
    recent = defaultdict(int)
    for (hour, _, language), pages in languages.items():
        if hour[:10] >= start:
            recent[language] += pages
    ranking = sorted(recent.items(), key=lambda item: (-item[1], item[0]))
    shown = ranking[:LANGUAGE_BARS]
    other = sum(pages for _, pages in ranking[LANGUAGE_BARS:])
    if other:
        shown.append(("other", other))
    total = sum(recent.values())
    return [
        f"### Pages by language / Pages par langue ({len(days)} days / jours)",
        f"{total} pages of Wikimedia articles in finished books since {days[0]}, by language of the article (PDF pages as downloaded, before any change of format). "
        "Imported files are not counted.",
        f"{total} pages d'articles Wikimédia dans les livres terminés depuis le {days[0]:%d/%m/%Y}, par langue de l'article (pages des PDF téléchargés, avant la mise au format). "
        "Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, "
        "relevés comme les hits par heure.",
        xychart(f"Pages by language {days[0]:%d/%m/%Y} - {days[-1]:%d/%m/%Y}", [language for language, _ in shown], [pages for _, pages in shown], 1000, "Pages", PAGES_COLOR),
        *language_table(languages, start, last),
        *period_charts("Pages in generated books", "Pages des livres générés", {hour: pages for hour, pages in hourly_pages.items() if hour >= start}, "Pages", PAGES_COLOR),
        *period_tables("Pages by language", "Pages par langue", {(hour, language): pages for (hour, _, language), pages in _summed(languages).items() if hour >= start}),
    ]


def interfaces_section(interfaces):
    generations = defaultdict(int)
    pages = defaultdict(int)
    days = defaultdict(set)
    if not interfaces:
        return []
    last = date.fromisoformat(max(hour[:10] for hour, _, _ in interfaces))
    start = (last - timedelta(days=LANGUAGE_DAYS - 1)).isoformat()
    for (hour, _, language), (count, page_count) in interfaces.items():
        if hour[:10] < start or not count:
            continue
        generations[language] += count
        pages[language] += page_count
        days[language].add(hour[:10])
    total = sum(generations.values())
    if not total:
        return []
    first = min(min(active) for active in days.values())
    ranking = sorted(generations.items(), key=lambda item: (-item[1], item[0]))
    rows = [
        "| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |",
        "|---|--:|--:|--:|--:|--:|",
    ]
    for language, count in ranking:
        rows.append(f"| {language} | {count} | {share(count, total)} | {pages[language]} | {round(pages[language] / count)} | {len(days[language])} |")
    span = (last - date.fromisoformat(first)).days + 1
    return [
        f"### Interface language / Langue de l'interface ({span} days / jours)",
        f"{total} finished books since {first}, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.",
        f"{total} livres terminés depuis le {date.fromisoformat(first):%d/%m/%Y}, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. "
        "Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.",
        xychart(f"Generations by interface language {date.fromisoformat(first):%d/%m/%Y} - {last:%d/%m/%Y}", [language for language, _ in ranking[:LANGUAGE_BARS]], [count for _, count in ranking[:LANGUAGE_BARS]], 1000, "Generations", PDF_COLOR),
        "\n".join(rows),
        *period_tables(
            "Generations by interface language", "Générations par langue de l'interface",
            {(hour, language): count for (hour, _, language), (count, _) in _summed_pairs(interfaces).items() if hour[:10] >= start},
        ),
    ]


SOURCE_NAMES = {
    "wikipedia": "Wikipedia", "wikisource": "Wikisource", "wikibooks": "Wikibooks", "wikivoyage": "Wikivoyage", "wikiversity": "Wikiversity",
    "wikiquote": "Wikiquote", "wiktionary": "Wiktionary", "wikinews": "Wikinews", "commons": "Commons", "web": "Web", "file": "File / Fichier",
}
SOURCE_ROWS = 40


def sources_section(sources):
    if not sources:
        return []
    last = date.fromisoformat(max(hour[:10] for hour, *_ in sources))
    start = (last - timedelta(days=LANGUAGE_DAYS - 1)).isoformat()
    by_site = defaultdict(lambda: [0, 0])
    languages = defaultdict(set)
    detail = defaultdict(lambda: [0, 0])
    first = None
    for (hour, _, project, language), (urls, pages) in sources.items():
        if hour[:10] < start or not urls:
            continue
        first = min(first or hour[:10], hour[:10])
        by_site[project][0] += urls
        by_site[project][1] += pages
        detail[project, language][0] += urls
        detail[project, language][1] += pages
        if language != "-":
            languages[project].add(language)
    total = sum(urls for urls, _ in by_site.values())
    if not total:
        return []
    sites = sorted(by_site.items(), key=lambda item: (-item[1][0], item[0]))
    site_rows = [
        "| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |",
        "|---|--:|--:|--:|--:|",
        *(f"| {SOURCE_NAMES[project]} | {urls} | {share(urls, total)} | {pages} | {len(languages[project]) or '-'} |" for project, (urls, pages) in sites),
    ]
    ranking = sorted(detail.items(), key=lambda item: (-item[1][0], item[0]))
    detail_rows = [
        "| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |",
        "|---|---|--:|--:|--:|",
        *(f"| {SOURCE_NAMES[project]} | {language} | {urls} | {share(urls, total)} | {pages} |" for (project, language), (urls, pages) in ranking[:SOURCE_ROWS]),
    ]
    rest = ranking[SOURCE_ROWS:]
    if rest:
        rest_urls = sum(urls for _, (urls, _) in rest)
        detail_rows.append(f"| other / autres | {len(rest)} | {rest_urls} | {share(rest_urls, total)} | {sum(pages for _, (_, pages) in rest)} |")
    span = (last - date.fromisoformat(first)).days + 1
    return [
        f"### Sources by site / Provenance par site ({span} days / jours)",
        f"{total} URLs used in finished books since {first}: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. "
        "Pages: PDF pages of these sources, before any change of format.",
        f"{total} adresses utilisées dans les livres terminés depuis le {date.fromisoformat(first):%d/%m/%Y} : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. "
        "Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.",
        xychart(f"URLs by site {date.fromisoformat(first):%d/%m/%Y} - {last:%d/%m/%Y}", [SOURCE_NAMES[project].split(" /")[0] for project, _ in sites], [urls for _, (urls, _) in sites], 1000, "URLs", PAGES_COLOR),
        "\n".join(site_rows),
        f"### Sources by site and language / Provenance par site et par langue ({span} days / jours)",
        "\n".join(detail_rows),
        *period_charts("URLs", "Adresses", _hour_totals(sources, start), "URLs", PAGES_COLOR),
        *period_tables(
            "URLs by site", "Adresses par site",
            {(hour, project): urls for (hour, _, project), (urls, _) in _summed_pairs({(hour, pod, project): value for (hour, pod, project, _), value in _summed_pairs(sources).items()}).items() if hour[:10] >= start},
            lambda project: SOURCE_NAMES[project].split(" /")[0],
        ),
    ]


PAGE_BUCKETS = [(1, 50), (51, 100), (101, 200), (201, 500), (501, 1000), (1001, 2000), (2001, None)]
FEATURE_NAMES = {
    "cover_image": "Cover image / Image de couverture",
    "back_image": "Back image / Image de dernière page",
    "cover_color": "Cover colour / Couleur de couverture",
    "back_color": "Back colour / Couleur de dernière page",
    "cover_font": "Cover font / Police de couverture",
    "no_cover_logo": "No cover logo / Sans logo de couverture",
    "back_logo": "Back logo / Logo de dernière page",
    "subtitle": "Subtitle / Sous-titre",
    "author": "Author / Auteur",
    "introduction": "Introduction",
    "conclusion": "Conclusion",
    "chapters": "Chapters / Chapitres",
    "chapter_description": "Chapter description / Description de chapitre",
    "subchapters": "Sub-chapters / Sous-chapitres",
    "no_toc": "No table of contents / Sans table des matières",
    "toc_end": "Table of contents at the end / Table des matières à la fin",
    "no_page_numbers": "No page numbers / Sans numéros de page",
    "landscape": "Landscape / Paysage",
    "custom_format": "Custom format / Format personnalisé",
    "margins": "Custom margins / Marges modifiées",
    "binding": "Binding margin / Marge de reliure",
    "volumes": "Volumes",
    "documents": "Imported documents / Documents importés",
    "document_url": "Documents by address / Documents par adresse",
    "exploration": "Exploration of linked articles / Exploration des articles liés",
}


def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    return ordered[middle] if len(ordered) % 2 else round((ordered[middle - 1] + ordered[middle]) / 2)


def bucket_label(low, high):
    return f"{low}-{high}" if high else f"> {low - 1}"


def books_section(books):
    if not books:
        return []
    rows = sorted(books.values(), key=lambda row: row["hour"])
    first, last = date.fromisoformat(rows[0]["hour"][:10]), date.fromisoformat(rows[-1]["hour"][:10])
    pages = [int(row["pages"]) for row in rows]
    articles = [int(row["articles"]) for row in rows]
    buckets = [sum(1 for count in pages if count >= low and (high is None or count <= high)) for low, high in PAGE_BUCKETS]
    summary = [
        "| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |",
        "|---|--:|--:|--:|--:|--:|--:|",
        f"| Pages | {len(rows)} | {median(pages)} | {round(sum(pages) / len(pages))} | {min(pages)} | {max(pages)} | {sum(pages)} |",
        f"| Articles | {len(rows)} | {median(articles)} | {round(sum(articles) / len(articles))} | {min(articles)} | {max(articles)} | {sum(articles)} |",
    ]
    formats = defaultdict(int)
    for row in rows:
        if row["format"] != "-":
            formats[f"{row['format']} {row['orientation']}" if row["orientation"] != "-" else row["format"]] += 1
    known = [row for row in rows if row["features"] != "?"]
    parts = [
        f"### Pages per book / Pages par livre ({len(rows)} books / livres)",
        f"Finished books since {first}; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).",
        f"Livres terminés depuis le {first:%d/%m/%Y} ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). "
        "Source : journaux de génération du disque de Toolforge.",
        "\n".join(summary),
        xychart(f"Books by number of pages {first:%d/%m/%Y} - {last:%d/%m/%Y}", [bucket_label(low, high) for low, high in PAGE_BUCKETS], buckets, 1000, "Books", PDF_COLOR),
    ]
    if formats:
        total = sum(formats.values())
        parts += [
            "### Page format / Format de page",
            "\n".join(["| Format | Books / Livres | Share / Part |", "|---|--:|--:|", *(f"| {name} | {count} | {share(count, total)} |" for name, count in sorted(formats.items(), key=lambda item: (-item[1], item[0])))]),
        ]
    if known:
        used = defaultdict(int)
        for row in known:
            for feature in row["features"].split("+"):
                used[feature] += 1
        table = ["| Feature / Fonction | Books / Livres | Share / Part |", "|---|--:|--:|"]
        for feature, name in sorted(FEATURE_NAMES.items(), key=lambda item: (-used[item[0]], item[1])):
            table.append(f"| {name} | {used[feature]} | {share(used[feature], len(known))} |")
        parts += [
            f"### Features used / Fonctions utilisées ({len(known)} books / livres)",
            f"Share of the finished books whose request is kept on the Toolforge disk ({len(known)} of {len(rows)}) that use each feature. Only yes/no is read from the request, never a title or a text.",
            f"Part des livres terminés dont la demande est gardée sur le disque de Toolforge ({len(known)} sur {len(rows)}) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.",
            "\n".join(table),
        ]
        months = sorted({row["hour"][:7] for row in known})
        monthly = {month: [row for row in known if row["hour"].startswith(month)] for month in months}
        table = [
            [name, *(f"{sum(feature in row['features'].split('+') for row in monthly[month])} ({share(sum(feature in row['features'].split('+') for row in monthly[month]), len(monthly[month]))})" for month in months)]
            for feature, name in sorted(FEATURE_NAMES.items(), key=lambda item: (-used[item[0]], item[1]))
        ]
        parts += [
            "### Features used per month / Fonctions utilisées par mois",
            _table(["Feature / Fonction", *(f"{month} ({len(monthly[month])})" for month in months)], table),
        ]
    parts += repeated_section(known)
    parts += book_period_tables(rows)
    return parts


REPEAT_BUCKETS = [(0, 2, "0-2 s"), (3, 10, "3-10 s"), (11, 60, "11-60 s"), (61, 600, "1-10 min"), (601, None, "> 10 min")]


def repeated_section(known):
    delays = [int(row["twin_s"]) for row in known if row.get("twin_s", "-") not in ("-", None)]
    if not delays:
        return []
    table = [[label, sum(1 for delay in delays if delay >= low and (high is None or delay <= high))] for low, high, label in REPEAT_BUCKETS]
    return [
        f"### Repeated generations / Générations répétées ({len(delays)} of {len(known)} books / livres)",
        "Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.",
        "Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.",
        _table(["Time between starts / Écart entre les débuts", "Books / Livres"], table),
    ]


def book_period_tables(rows):
    hours, days, months = period_spans({row["hour"] for row in rows})
    grouped = {"hour": defaultdict(list), "day": defaultdict(list), "month": defaultdict(list)}
    for row in rows:
        for name, period in (("hour", row["hour"]), ("day", row["hour"][:10]), ("month", row["hour"][:7])):
            grouped[name][period].append(row)
    header = ["Period / Période", "Books / Livres", "Pages", "Median pages / Pages médiane", "Mean pages / Pages moyenne", "Max pages", "Articles"]

    def table(name, periods):
        lines = []
        for period in reversed(periods):
            books = grouped[name][period]
            pages = [int(row["pages"]) for row in books]
            lines.append([period, len(books), sum(pages), median(pages) if pages else 0, round(sum(pages) / len(pages)) if pages else 0, max(pages, default=0), sum(int(row["articles"]) for row in books)])
        return _table(header, lines)

    totals = defaultdict(int)
    for row in rows:
        totals[row["hour"]] += int(row["pages"])
    return [
        *period_charts("Pages of finished books", "Pages des livres terminés", totals, "Pages", PDF_COLOR),
        "### Books per hour, day and month / Livres par heure, par jour et par mois",
        _collapsed(f"Per hour (UTC, last {len(hours)} hours) / Par heure (UTC, {len(hours)} dernières heures)", table("hour", [hour.strftime(HOUR) for hour in hours])),
        _collapsed(f"Per day ({len(days)} days) / Par jour ({len(days)} jours)", table("day", [day.isoformat() for day in days])),
        table("month", months),
    ]


def _months(first, last):
    # Tous les mois de « first » à « last » (AAAA-MM), mois sans activité compris, limités aux MONTHLY_MONTHS derniers.
    index = lambda month: int(month[:4]) * 12 + int(month[5:7]) - 1
    return [f"{i // 12:04d}-{i % 12 + 1:02d}" for i in range(index(first), index(last) + 1)][-MONTHLY_MONTHS:]


def monthly_generations_section(generations):
    monthly = defaultdict(int)
    for day, statuses in _daily_generations(generations).items():
        monthly[day[:7]] += sum(statuses.values())
    if not monthly:
        return []
    months = _months(min(monthly), max(monthly))
    return [
        f"### Monthly PDF generations / Générations de PDF par mois ({len(months)} months / mois)",
        xychart("Monthly PDF generations", months, [monthly.get(month, 0) for month in months], 700, "Generations", PDF_COLOR),
    ]


def section(title, parts):
    return [f"## {title}", *parts] if parts else []


def build_page(rows, hourly=None, generations=None, languages=None, interfaces=None, sources=None, books=None):
    if not rows:
        raise ValueError("toolviews.csv ne contient aucun jour")
    days = sorted(rows)
    hits = {day: int(rows[day]["hits"]) for day in days}
    recent = days[-DAILY_DAYS:]
    monthly = defaultdict(int)
    for day in days:
        monthly[day[:7]] += hits[day]
    months = _months(min(monthly), max(monthly))
    return "\n\n".join([
        "# Usage statistics / Statistiques d'utilisation\n{: .no_toc }",
        '<details open markdown="block">\n<summary>Contents / Sommaire</summary>\n{: .text-delta }\n- TOC\n{:toc}\n</details>',
        *section("1. PDF generations / Générations de PDF", [*hourly_generations_section(generations or {}), *generations_section(generations or {}), *monthly_generations_section(generations or {})]),
        "## 2. Languages / Langues",
        *([*languages_sections(languages or {}), *interfaces_section(interfaces or {}), *sources_section(sources or {})] or ["No data yet. / Pas encore de données."]),
        "## 3. Books / Livres",
        *(books_section(books or {}) or ["No data yet. / Pas encore de données."]),
        "## 4. Hits",
        f"Wikipedia2Book on Toolforge, {days[0]} → {days[-1]}: **{sum(hits.values())}** hits.",
        "Source: [Toolviews](https://toolviews.toolforge.org/), updated daily "
        f"([toolviews.csv]({SOURCE})). Hits are HTTP requests, not people (page, static files, API calls).",
        "Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.",
        *hourly_section(hourly or {}),
        f"### Daily hits / Hits par jour ({len(recent)} days)",
        xychart(
            f"Daily hits {date.fromisoformat(recent[0]):%d/%m/%Y} - {date.fromisoformat(recent[-1]):%d/%m/%Y}",
            day_labels([date.fromisoformat(day) for day in recent]),
            [hits[day] for day in recent],
            1000,
        ),
        f"### Monthly hits / Hits par mois ({len(months)} months / mois)",
        xychart("Monthly hits", months, [monthly.get(month, 0) for month in months], 700),
    ]) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--hourly", type=Path)
    parser.add_argument("--generations", type=Path)
    parser.add_argument("--languages", type=Path)
    parser.add_argument("--interfaces", type=Path)
    parser.add_argument("--sources", type=Path)
    parser.add_argument("--books", type=Path)
    args = parser.parse_args()
    try:
        if not args.csv.exists():
            raise ValueError(f"{args.csv} introuvable")
        rows, _ = read_rows(args.csv)
        hourly = toolforge_hourly.read_rows(args.hourly) if args.hourly else {}
        generations = toolforge_hourly.read_generations(args.generations) if args.generations else {}
        languages = toolforge_hourly.read_languages(args.languages) if args.languages else {}
        interfaces = toolforge_hourly.read_interfaces(args.interfaces) if args.interfaces else {}
        sources = toolforge_hourly.read_sources(args.sources) if args.sources else {}
        books = toolforge_hourly.read_books(args.books) if args.books else {}
        args.output.write_text(build_page(rows, hourly, generations, languages, interfaces, sources, books), encoding="utf-8")
    except (ValueError, KeyError) as error:
        print(f"Erreur statistiques : {error}", file=sys.stderr)
        return 1
    print(f"{args.output} : {len(rows)} jour(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
