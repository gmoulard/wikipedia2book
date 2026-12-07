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

DAILY_DAYS = 60
MONTHLY_MONTHS = 36
HOURLY_HOURS = 36
HOUR = "%Y-%m-%dT%H"
SOURCE = "https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv"
# Hits en bleu, générations de PDF en vert, sur tous les diagrammes de la page.
HITS_COLOR = "#3366cc"
PDF_COLOR = "#2e9e44"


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
        f"## Hourly hits / Hits par heure (UTC, last {HOURLY_HOURS} hours / {HOURLY_HOURS} dernières heures)",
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
        f"## Daily PDF generations / Générations de PDF par jour ({len(days)} days)",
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
        f"## Monthly PDF generations / Générations de PDF par mois ({len(months)} months / mois)",
        xychart("Monthly PDF generations", months, [monthly.get(month, 0) for month in months], 700, "Generations", PDF_COLOR),
    ]


def build_page(rows, hourly=None, generations=None):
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
        "# Usage statistics / Statistiques d'utilisation",
        f"Wikipedia2Book on Toolforge, {days[0]} → {days[-1]}: **{sum(hits.values())}** hits.",
        "Source: [Toolviews](https://toolviews.toolforge.org/), updated daily "
        f"([toolviews.csv]({SOURCE})). Hits are HTTP requests, not people (page, static files, API calls).",
        "Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.",
        *hourly_section(hourly or {}),
        *generations_section(generations or {}),
        f"## Daily hits / Hits par jour ({len(recent)} days)",
        xychart(
            f"Daily hits {date.fromisoformat(recent[0]):%d/%m/%Y} - {date.fromisoformat(recent[-1]):%d/%m/%Y}",
            day_labels([date.fromisoformat(day) for day in recent]),
            [hits[day] for day in recent],
            1000,
        ),
        f"## Monthly hits / Hits par mois ({len(months)} months / mois)",
        xychart("Monthly hits", months, [monthly.get(month, 0) for month in months], 700),
        *monthly_generations_section(generations or {}),
    ]) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--hourly", type=Path)
    parser.add_argument("--generations", type=Path)
    args = parser.parse_args()
    try:
        if not args.csv.exists():
            raise ValueError(f"{args.csv} introuvable")
        rows, _ = read_rows(args.csv)
        hourly = toolforge_hourly.read_rows(args.hourly) if args.hourly else {}
        generations = toolforge_hourly.read_generations(args.generations) if args.generations else {}
        args.output.write_text(build_page(rows, hourly, generations), encoding="utf-8")
    except (ValueError, KeyError) as error:
        print(f"Erreur statistiques : {error}", file=sys.stderr)
        return 1
    print(f"{args.output} : {len(rows)} jour(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
