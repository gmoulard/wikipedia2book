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
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import toolforge_hourly
import toolviews_chart

POD = "wikipedia2book-7d9f-abcde"
FAKE_KUBECTL = """#!/bin/bash
if [ "$1" = get ]; then printf 'wikipedia2book-7d9f-abcde\\nother-job-xyz\\n'; exit 0; fi
cat <<'LOG'
2026-11-15T06:59:59.1Z INFO:     10.0.0.1:0 - "GET / HTTP/1.1" 200 OK
2026-11-15T07:01:00.1Z INFO:     10.0.0.1:0 - "GET /static/app.js HTTP/1.1" 200 OK
2026-11-15T07:02:00.1Z INFO:     10.0.0.2:0 - "POST /api/pdf/stream?language=fr HTTP/1.1" 200 OK
2026-11-15T07:03:00.1Z INFO:     Started server process [1]
2026-11-15T07:04:00.1Z {"generation": 1, "at_s": 0.1, "stage": "download", "process": "server", "rss": 1}
2026-11-15T07:05:00.1Z {"generation": 1, "status": "done", "duration_s": 12.5}
2026-11-15T07:06:00.1Z {"generation": 2, "status": "error", "duration_s": 3.0, "error": "x"}
2026-11-15T08:00:00.1Z {"generation": 3, "status": "done", "duration_s": 9.0}
2026-11-15T08:00:10.1Z {"mcp": "resolve_source"}
2026-11-15T08:00:20.1Z {"mcp": "resolve_source"}
2026-11-15T08:00:30.1Z {"mcp": "create_pdf_link"}
2026-11-15T08:00:40.1Z INFO:     10.0.0.4:0 - "GET /api/pdf/from-link HTTP/1.1" 200 OK
2026-11-15T08:00:50.1Z INFO:     10.0.0.4:0 - "GET /api/pdf/from-link HTTP/1.1" 429 Too Many Requests
2026-11-15T08:00:55.1Z INFO:     10.0.0.4:0 - "GET /api/pdf/from-link?progress=1 HTTP/1.1" 200 OK
2026-11-15T08:01:00.1Z INFO:     10.0.0.3:0 - "GET /?q={\"generation\": 4, \"status\": \"done\"} HTTP/1.1" 200 OK
LOG
"""


def capture(*lines, generations=()):
    return "\n".join(["bannière éventuelle", "BEGIN-HOURLY", *lines, "END-HOURLY", "BEGIN-GENERATIONS", *generations, "END-GENERATIONS", ""])


class ParseTest(unittest.TestCase):
    def test_parse_lines_between_markers(self):
        self.assertEqual(
            toolforge_hourly.parse(capture(f"{POD};2026-11-15T06;1", f"{POD};2026-11-15T07;2")),
            {("2026-11-15T06", POD): 1, ("2026-11-15T07", POD): 2},
        )

    def test_empty_capture_is_valid(self):
        self.assertEqual(toolforge_hourly.parse(capture()), {})

    def test_unexpected_input_raises(self):
        for text in (
            f"BEGIN-HOURLY\n{POD};2026-11-15T06;1\n",
            capture("10.0.0.1 - GET /"),
            capture(f"{POD};2026-11-15T25;1"),
            capture(f"autre-pod;2026-11-15T06;1"),
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                toolforge_hourly.parse(text)


class MergeTest(unittest.TestCase):
    def test_same_pod_keeps_max_and_old_hours_are_dropped(self):
        rows = {("2026-11-01T00", POD): 9, ("2026-11-15T06", POD): 5, ("2026-11-15T06", "wikipedia2book-old"): 3}
        merged = toolforge_hourly.merge(rows, {("2026-11-15T06", POD): 4, ("2026-11-15T07", POD): 2}, datetime(2026, 11, 15, 8, tzinfo=timezone.utc))
        self.assertEqual(merged, {("2026-11-15T06", POD): 5, ("2026-11-15T06", "wikipedia2book-old"): 3, ("2026-11-15T07", POD): 2})

    def test_csv_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "hourly.csv"
            rows = {("2026-11-15T07", POD): 2, ("2026-11-15T06", POD): 1}
            toolforge_hourly.write_rows(path, rows)
            self.assertEqual(path.read_text(encoding="utf-8").splitlines()[0], "hour;pod;hits")
            self.assertEqual(toolforge_hourly.read_rows(path), rows)


@unittest.skipUnless(shutil.which("bash"), "bash introuvable (poste Windows sans Git Bash dans le PATH) ; le test tourne en intégration continue sous Linux")
class RemoteScriptTest(unittest.TestCase):
    def test_counts_requests_per_pod_and_hour(self):
        with tempfile.TemporaryDirectory() as tmp:
            kubectl = Path(tmp) / "kubectl"
            kubectl.write_text(FAKE_KUBECTL, encoding="utf-8")
            kubectl.chmod(kubectl.stat().st_mode | stat.S_IEXEC)
            env = {**os.environ, "PATH": f"{tmp}{os.pathsep}{os.environ['PATH']}", "GENERATIONS_DIR": str(Path(tmp) / "absent")}
            result = subprocess.run(["bash", str(ROOT / "scripts" / "toolforge-hourly.sh")], capture_output=True, text=True, env=env, check=True)
            self.assertEqual(toolforge_hourly.parse(result.stdout), {("2026-11-15T06", POD): 1, ("2026-11-15T07", POD): 2, ("2026-11-15T08", POD): 3})
            self.assertEqual(
                toolforge_hourly.parse_mcp(result.stdout),
                {("2026-11-15T08", POD, "resolve_source"): 2, ("2026-11-15T08", POD, "create_pdf_link"): 1, ("2026-11-15T08", POD, "pdf_link_opened"): 1},
            )
            self.assertEqual(
                toolforge_hourly.parse_generations(result.stdout),
                {("2026-11-15T07", POD, "done"): 1, ("2026-11-15T07", POD, "error"): 1, ("2026-11-15T08", POD, "done"): 1},
            )
            self.assertEqual(toolforge_hourly.parse_languages(result.stdout), {})
            self.assertEqual(toolforge_hourly.parse_interfaces(result.stdout), {})

    def test_generation_files_are_merged_with_the_logs_at_their_maximum(self):
        def line(at, pod, **event):
            return json.dumps({"at": at, "pod": pod, **event})
        with tempfile.TemporaryDirectory() as tmp:
            kubectl = Path(tmp) / "kubectl"
            kubectl.write_text(FAKE_KUBECTL, encoding="utf-8")
            kubectl.chmod(kubectl.stat().st_mode | stat.S_IEXEC)
            files = Path(tmp) / "generations"
            files.mkdir()
            (files / "2026-11-15.jsonl").write_text("\n".join([
                line("2026-11-15T07:00:00+00:00", POD, run="r1", generation=1, meta={"id": 1, "version": "1.20.1", "language": "es", "articles": 3, "page_format": "A4"}),
                line("2026-11-15T07:00:30+00:00", POD, run="r2", generation=1, meta={"id": 1, "language": "de"}),
                line("2026-11-15T07:21:00+00:00", POD, run="r1", generation=5, meta={"id": 5, "language": "fr"}),
                line("2026-11-15T07:01:00+00:00", POD, run="r1", generation=1, stage="download", kind="article", pages=3, url="https://fr.wikipedia.org/api/rest_v1/page/pdf/A/a4"),
                line("2026-11-15T07:02:00+00:00", POD, run="r1", generation=1, stage="download", kind="article", pages=2, url="https://en.wikibooks.org/api/rest_v1/page/pdf/B/a4"),
                line("2026-11-15T07:03:00+00:00", POD, run="r1", generation=1, stage="download", kind="article", pages=1, url="https://fr.wikisource.org/api/rest_v1/page/pdf/C/a4"),
                line("2026-11-15T07:03:30+00:00", POD, run="r1", generation=1, stage="download", kind="image", url="https://upload.example.org/x.png"),
                line("2026-11-15T07:03:40+00:00", POD, run="r1", generation=1, stage="download", kind="document", pages=2, url="https://upload.wikimedia.org/wikipedia/commons/a/ab/X.pdf"),
                line("2026-11-15T07:03:41+00:00", POD, run="r1", generation=1, stage="download", kind="document", pages=4, url="https://example.org/page.html"),
                line("2026-11-15T07:03:42+00:00", POD, run="r1", generation=1, stage="download", kind="document", pages=1),
                line("2026-11-15T07:03:43+00:00", POD, run="r1", generation=1, stage="download", kind="document", pages=2),
                line("2026-11-15T07:03:44+00:00", POD, run="r1", generation=1, stage="fetch_image", url="https://example.org/fond.png"),
                line("2026-11-15T07:04:00+00:00", POD, run="r2", generation=1, stage="download", kind="article", pages=9, url="https://de.wikipedia.org/api/rest_v1/page/pdf/D/a4"),
                line("2026-11-15T07:04:30+00:00", POD, run="r1", generation=1, at_s=11.0, stage="merge_parts", process="assembly", parts=9, pages=20),
                line("2026-11-15T07:05:00+00:00", POD, run="r1", generation=1, status="done", duration_s=12.5),
                line("2026-11-15T07:59:00+00:00", POD, generation=3, at_s=1.0, stage="download", process="server", kind="article", pages=4),
                line("2026-11-15T07:59:30+00:00", POD, generation=3, at_s=2.0, stage="merge_parts", process="assembly", parts=3, pages=7),
                line("2026-11-15T08:00:00+00:00", POD, generation=3, status="done", duration_s=2.0),
                line("2026-11-15T07:20:00+00:00", POD, generation=4, status="done", duration_s=3.0),
                line("2026-11-15T07:21:00+00:00", POD, generation=5, at_s=0.1, stage="start", process="server"),
                line("2026-11-15T07:22:00+00:00", POD, run="r1", generation=5, stage="download", kind="article", pages=7, url="https://es.wikipedia.org/api/rest_v1/page/pdf/E/a4"),
                line("2026-11-14T23:59:00+00:00", "wikipedia2book-old-pod", generation=9, status="aborted", duration_s=1.0),
            ]) + "\n", encoding="utf-8")
            request = {"format": "wikipedia2book-workspace", "version": 1, "projects": [{
                "name": "Livre", "cover_image": {"name": "a.png"}, "chapters": [{"title": "C", "level": 2}], "toc_position": "end", "margin_top_mm": 20,
            }]}
            (files / "2026-11-15.requests.jsonl").write_text(
                json.dumps({"uid": "r1-1", "request": request}) + "\n" + "pas du json\n" + json.dumps({"uid": "r1-2", "request": {**request, "projects": [{**request["projects"][0], "id": "autre", "created_at": "2026-11-15T07:00:02Z"}]}}) + "\n", encoding="utf-8"
            )
            with (files / "2026-11-15.jsonl").open("a", encoding="utf-8") as handle:
                handle.write("\n".join([
                    line("2026-11-15T07:00:02+00:00", POD, run="r1", generation=2, meta={"id": 2, "language": "es", "page_format": "A4"}),
                    line("2026-11-15T07:30:00+00:00", POD, run="r1", generation=2, stage="download", kind="article", pages=3, url="https://fr.wikipedia.org/api/rest_v1/page/pdf/A/a4"),
                    line("2026-11-15T07:31:00+00:00", POD, run="r1", generation=2, stage="merge_parts", process="assembly", parts=3, pages=20),
                    line("2026-11-15T07:32:00+00:00", POD, run="r1", generation=2, status="done", duration_s=12.5),
                ]) + "\n")
            (files / "notes.txt").write_text(line("2026-11-15T07:00:00+00:00", POD, generation=7, status="done") + "\n", encoding="utf-8")
            env = {**os.environ, "PATH": f"{tmp}{os.pathsep}{os.environ['PATH']}", "GENERATIONS_DIR": str(files)}
            result = subprocess.run(["bash", str(ROOT / "scripts" / "toolforge-hourly.sh")], capture_output=True, text=True, env=env, check=True)
            self.assertEqual(
                toolforge_hourly.parse_generations(result.stdout),
                {
                    ("2026-11-15T07", POD, "done"): 3, ("2026-11-15T07", POD, "error"): 1, ("2026-11-15T08", POD, "done"): 1,
                    ("2026-11-14T23", "wikipedia2book-old-pod", "aborted"): 1,
                },
            )
            self.assertEqual(toolforge_hourly.parse_languages(result.stdout), {("2026-11-15T07", POD, "fr"): 7, ("2026-11-15T07", POD, "en"): 2})
            self.assertEqual(toolforge_hourly.parse_interfaces(result.stdout), {("2026-11-15T07", POD, "es"): (2, 18)})
            books = toolforge_hourly.parse_books(result.stdout)
            self.assertEqual(
                {book: [row[field] for field in toolforge_hourly.BOOK_FIELDS] for book, row in books.items()},
                {
                    "r1-1": ["2026-11-15T07", POD, "r1-1", "20", "3", "4", "-", "A4", "-", "cover_image+chapters+subchapters+toc_end+margins", "-"],
                    "r1-2": ["2026-11-15T07", POD, "r1-2", "20", "1", "0", "-", "A4", "-", "cover_image+chapters+subchapters+toc_end+margins", "2"],
                    "2026-11-15T080000-3": ["2026-11-15T08", POD, "2026-11-15T080000-3", "7", "1", "0", "-", "-", "-", "?", "-"],
                },
            )
            self.assertEqual(
                toolforge_hourly.parse_sources(result.stdout),
                {
                    ("2026-11-15T07", POD, "wikipedia", "fr"): (2, 6), ("2026-11-15T07", POD, "wikibooks", "en"): (1, 2),
                    ("2026-11-15T07", POD, "wikisource", "fr"): (1, 1), ("2026-11-15T07", POD, "commons", "-"): (1, 2),
                    ("2026-11-15T07", POD, "web", "-"): (1, 4), ("2026-11-15T07", POD, "file", "-"): (2, 3),
                },
            )


class LanguagesTest(unittest.TestCase):
    def test_parse_merge_prune_and_round_trip(self):
        text = "BEGIN-LANGUAGES\n" + f"{POD};2026-11-15T07;fr;3\n{POD};2026-11-15T07;zh-hans;1\n" + "END-LANGUAGES\n"
        captured = toolforge_hourly.parse_languages(text)
        self.assertEqual(captured, {("2026-11-15T07", POD, "fr"): 3, ("2026-11-15T07", POD, "zh-hans"): 1})
        rows = {("2026-08-01T00", POD, "fr"): 9, ("2026-11-15T07", POD, "fr"): 5}
        merged = toolforge_hourly.merge_languages(rows, captured, datetime(2026, 11, 16, tzinfo=timezone.utc))
        self.assertEqual(merged, {("2026-11-15T07", POD, "fr"): 5, ("2026-11-15T07", POD, "zh-hans"): 1})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "languages.csv"
            toolforge_hourly.write_languages(path, merged)
            self.assertEqual(toolforge_hourly.read_languages(path), merged)

    def test_unexpected_line_raises(self):
        with self.assertRaises(ValueError):
            toolforge_hourly.parse_languages("BEGIN-LANGUAGES\n" + f"{POD};2026-11-15T07;FR;3\n" + "END-LANGUAGES\n")

    def test_charts_rank_languages_and_start_at_the_first_day_with_pages(self):
        languages = {("2026-11-30T07", POD, "fr"): 10, ("2026-11-30T09", "wikipedia2book-old", "en"): 4, ("2026-09-01T00", POD, "de"): 99, ("2026-11-20T00", POD, "en"): 2}
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, {}, languages)
        self.assertIn("16 pages", page)
        bars = re.search(r"```mermaid\n([^`]*Pages by language[^`]*)```", page).group(1)
        self.assertIn('x-axis ["fr", "en"]', bars)
        self.assertIn("bar [10, 6]", bars)
        history = re.search(r"```mermaid\n([^`]*Pages in generated books per day[^`]*)```", page).group(1)
        self.assertIn("20/11/2026 - 30/11/2026", history)
        self.assertIn("bar [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 14]", history)

    def test_language_table(self):
        languages = {("2026-11-30T07", POD, "fr"): 10, ("2026-11-30T09", "wikipedia2book-old", "en"): 4, ("2026-11-20T00", POD, "en"): 2, ("2026-11-21T00", POD, "en"): 0, ("2026-09-01T00", POD, "de"): 99, ("2026-11-29T00", POD, "ja"): 1, ("2026-11-29T01", POD, "fr"): 9989}
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, {}, languages)
        self.assertIn("3 languages", page)
        self.assertIn("| fr | 9999 | 99.9 % | 9999 | 2 | 5000 | 29/11/2026 | 30/11/2026 |", page)
        self.assertIn("| en | 6 | 0.1 % | 4 | 2 | 3 | 20/11/2026 | 30/11/2026 |", page)
        self.assertIn("| ja | 1 | < 0.1 % | 1 | 1 | 1 | 29/11/2026 | 29/11/2026 |", page)
        self.assertNotIn("| de |", page)

    def test_interfaces_parse_merge_and_round_trip(self):
        text = "BEGIN-INTERFACES\n" + f"{POD};2026-11-15T07;fr;3;40\n{POD};2026-11-15T07;zh;1;5\n" + "END-INTERFACES\n"
        captured = toolforge_hourly.parse_interfaces(text)
        self.assertEqual(captured, {("2026-11-15T07", POD, "fr"): (3, 40), ("2026-11-15T07", POD, "zh"): (1, 5)})
        rows = {("2026-11-15T07", POD, "fr"): (4, 10), ("2026-09-01T00", POD, "en"): (1, 1)}
        merged = toolforge_hourly.merge_counts(rows, captured, datetime(2026, 11, 16, tzinfo=timezone.utc))
        self.assertEqual(merged, {("2026-11-15T07", POD, "fr"): (4, 40), ("2026-11-15T07", POD, "zh"): (1, 5)})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "interfaces.csv"
            toolforge_hourly.write_interfaces(path, merged)
            self.assertEqual(toolforge_hourly.read_interfaces(path), merged)
        with self.assertRaises(ValueError):
            toolforge_hourly.parse_interfaces("BEGIN-INTERFACES\n" + f"{POD};2026-11-15T07;FR;3;1\n" + "END-INTERFACES\n")

    def test_sources_parse_and_round_trip(self):
        text = "BEGIN-SOURCES\n" + f"{POD};2026-11-15T07;wikipedia;fr;3;40\n{POD};2026-11-15T07;web;-;1;5\n" + "END-SOURCES\n"
        captured = toolforge_hourly.parse_sources(text)
        self.assertEqual(captured, {("2026-11-15T07", POD, "wikipedia", "fr"): (3, 40), ("2026-11-15T07", POD, "web", "-"): (1, 5)})
        merged = toolforge_hourly.merge_counts({("2026-11-15T07", POD, "wikipedia", "fr"): (5, 10)}, captured, datetime(2026, 11, 16, tzinfo=timezone.utc))
        self.assertEqual(merged[("2026-11-15T07", POD, "wikipedia", "fr")], (5, 40))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sources.csv"
            toolforge_hourly.write_sources(path, merged)
            self.assertEqual(toolforge_hourly.read_sources(path), merged)
        with self.assertRaises(ValueError):
            toolforge_hourly.parse_sources("BEGIN-SOURCES\n" + f"{POD};2026-11-15T07;example;-;1;1\n" + "END-SOURCES\n")

    def test_sources_tables(self):
        sources = {
            ("2026-11-30T07", POD, "wikipedia", "fr"): (6, 60), ("2026-11-29T07", POD, "wikipedia", "en"): (1, 9),
            ("2026-11-30T07", POD, "wikisource", "fr"): (2, 20), ("2026-11-30T07", POD, "file", "-"): (1, 1), ("2026-09-01T00", POD, "web", "-"): (9, 9),
        }
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, {}, {}, {}, sources)
        self.assertIn("10 URLs used in finished books since 2026-11-29", page)
        self.assertIn('x-axis ["Wikipedia", "Wikisource", "File"]', page)
        self.assertIn("| Wikipedia | 7 | 70.0 % | 69 | 2 |", page)
        self.assertIn("| File | 1 | 10.0 % | 1 | - |", page)
        self.assertIn("| Wikipedia | fr | 6 | 60.0 % | 60 |", page)
        self.assertIn("| Wikisource | fr | 2 | 20.0 % | 20 |", page)
        self.assertNotIn("| Web |", page)
        self.assertIn("### URLs per hour", page)
        self.assertIn("| Period | Total | Wikipedia | Wikisource | File |", page)
        self.assertIn("| 2026-11 | 10 | 7 | 2 | 1 |", page)
        self.assertIn("| 2026-11-30T07 | 9 | 6 | 2 | 1 |", page)

    def test_books_merge_keep_known_features(self):
        text = "BEGIN-BOOKS\n" + f"{POD};2026-11-15T07;r1-1;20;3;1;2;A4;portrait;?;-\n{POD};2026-11-15T08;r1-2;9;1;0;0;A5;landscape;none;1\n" + "END-BOOKS\n"
        captured = toolforge_hourly.parse_books(text)
        old = {"r1-1": {**captured["r1-1"], "features": "chapters"}, "r0-9": {**captured["r1-2"], "book": "r0-9", "hour": "2026-01-01T00"}}
        merged = toolforge_hourly.merge_books(old, captured)
        self.assertEqual(merged["r1-1"]["features"], "chapters")
        self.assertEqual(merged["r1-2"]["features"], "none")
        self.assertIn("r0-9", merged)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "books.csv"
            toolforge_hourly.write_books(path, merged)
            self.assertEqual(toolforge_hourly.read_books(path), merged)
        with self.assertRaises(ValueError):
            toolforge_hourly.parse_books("BEGIN-BOOKS\n" + f"{POD};2026-11-15T07;r1-1;20;3;1;2;A4;portrait;Titre secret;-\n" + "END-BOOKS\n")

    def test_books_tables(self):
        def book(name, hour, pages, articles, page_format, orientation, features):
            return {"hour": hour, "pod": POD, "book": name, "pages": str(pages), "articles": str(articles), "documents": "0", "chapters": "0", "format": page_format, "orientation": orientation, "features": features}
        books = {
            "a": book("a", "2026-11-29T07", 30, 3, "A4", "portrait", "chapters+cover_image"),
            "b": book("b", "2026-11-30T07", 120, 10, "A4", "portrait", "chapters"),
            "c": book("c", "2026-11-30T08", 2500, 300, "A5", "landscape", "none"),
            "d": book("d", "2026-11-30T09", 60, 5, "-", "-", "?"),
        }
        books["b"]["twin_s"] = "1"
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, {}, {}, {}, {}, books)
        self.assertIn("| Pages | 4 | 90 | 678 | 30 | 2500 | 2710 |", page)
        self.assertIn("| Articles | 4 | 8 | 80 | 3 | 300 | 318 |", page)
        self.assertIn("bar [1, 1, 1, 0, 0, 0, 1]", page)
        self.assertIn("| A4 portrait | 2 | 66.7 % |", page)
        self.assertIn("| Chapters | 2 | 66.7 % |", page)
        self.assertIn("| Cover image | 1 | 33.3 % |", page)
        self.assertIn("| Volumes | 0 | 0.0 % |", page)
        self.assertLess(page.index("## 3. Books"), page.index("## 4. Hits"))
        self.assertLess(page.index("{:toc}"), page.index("## 2. Languages"))
        self.assertIn("| 2026-11 | 4 | 2710 | 90 | 678 | 2500 | 318 |", page)
        self.assertIn("| 2026-11-30 | 3 | 2680 | 120 | 893 | 2500 | 315 |", page)
        self.assertIn("### Pages of finished books per month", page)
        self.assertIn("| Chapters | 2 (66.7 %) |", page)
        self.assertIn("### Repeated generations (1 of 3 books)", page)
        self.assertIn("| 0-2 s | 1 |", page)

    def test_interface_table(self):
        interfaces = {("2026-11-30T07", POD, "fr"): (3, 30), ("2026-11-29T07", "wikipedia2book-old", "fr"): (1, 10), ("2026-11-30T08", POD, "en"): (1, 7), ("2026-09-01T00", POD, "de"): (9, 9)}
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, {}, {}, interfaces)
        self.assertIn("5 finished books since 2026-11-29", page)
        self.assertIn('x-axis ["fr", "en"]', page)
        self.assertIn("| fr | 4 | 80.0 % | 40 | 10 | 2 |", page)
        self.assertIn("| en | 1 | 20.0 % | 7 | 7 | 1 |", page)
        self.assertIn("| 2026-11 | 5 | 4 | 1 |", page)
        self.assertNotIn("| de |", page)

    def test_published_page_uses_every_statistics_file(self):
        update = (ROOT / "scripts" / "update-stats.sh").read_text(encoding="utf-8")
        chart = re.search(r"python3 scripts/toolviews_chart.py .*", update).group(0).removesuffix(" || status=1")
        workflow = (ROOT / ".github" / "workflows" / "jekyll-gh-pages.yml").read_text(encoding="utf-8")
        self.assertIn(chart, workflow)

    def test_skipped_site_run_never_replaces_a_waiting_publication(self):
        workflow = (ROOT / ".github" / "workflows" / "jekyll-gh-pages.yml").read_text(encoding="utf-8")
        condition = " ".join(re.search(r"    if: >-\n(.*?)\n    runs-on", workflow, re.S).group(1).split())
        group = " ".join(re.search(r"  group: >-\n(.*?)\n  cancel-in-progress", workflow, re.S).group(1).split())
        self.assertEqual(group, "${{ (" + condition + ") && 'pages' || format('pages-skipped-{0}', github.run_id) }}")

    def test_no_language_section_without_data(self):
        self.assertNotIn("Pages by language", toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, {}, {}))


class McpTest(unittest.TestCase):
    def test_round_trip_and_merge(self):
        key = ("2026-11-15T07", POD, "version")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mcp.csv"
            toolforge_hourly.write_mcp(path, toolforge_hourly.merge_max({key: 5}, {key: 2}))
            self.assertEqual(path.read_text(encoding="utf-8").splitlines()[0], "hour;pod;tool;calls")
            self.assertEqual(toolforge_hourly.read_mcp(path), {key: 5})

    def test_daily_and_monthly_use(self):
        page = "\n".join(toolviews_chart.mcp_section({
            ("2026-11-30T07", POD, "version"): 2,
            ("2026-12-02T08", POD, "version"): 3,
            ("2026-12-02T08", POD, "pdf_link_opened"): 1,
        }))
        self.assertIn("**5** tool calls", page)
        self.assertIn("bar [2, 0, 3]", page)
        self.assertIn('x-axis [2026-11', page.replace('"', ""))
        self.assertIn("| 2026-12 | 3 | 3 | 1 |", page)
        self.assertIn("| 2026-12-01 | 0 | 0 | 0 |", page)

    def test_no_chart_without_data(self):
        self.assertEqual(toolviews_chart.mcp_section({}), [])


class GenerationsTest(unittest.TestCase):
    def test_parse_merge_and_round_trip(self):
        text = capture(generations=(f"{POD};2026-11-15T07;done;3", f"{POD};2026-11-15T07;aborted;1"))
        captured = toolforge_hourly.parse_generations(text)
        self.assertEqual(captured, {("2026-11-15T07", POD, "done"): 3, ("2026-11-15T07", POD, "aborted"): 1})
        merged = toolforge_hourly.merge_max({("2026-11-15T07", POD, "done"): 5, ("2026-11-01T00", POD, "error"): 2}, captured)
        self.assertEqual(merged, {("2026-11-15T07", POD, "done"): 5, ("2026-11-15T07", POD, "aborted"): 1, ("2026-11-01T00", POD, "error"): 2})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "generations.csv"
            toolforge_hourly.write_generations(path, merged)
            self.assertEqual(path.read_text(encoding="utf-8").splitlines()[0], "hour;pod;status;generations")
            self.assertEqual(toolforge_hourly.read_generations(path), merged)

    def test_unexpected_generation_lines_raise(self):
        for text in (
            "\n".join(["BEGIN-HOURLY", "END-HOURLY", ""]),
            capture(generations=(f"{POD};2026-11-15T07;running;1",)),
            capture(generations=(f"{POD};2026-11-15T07;done",)),
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                toolforge_hourly.parse_generations(text)

    def test_daily_chart_sums_pods_and_statuses_and_fills_gaps(self):
        generations = {
            ("2026-11-15T07", POD, "done"): 3, ("2026-11-15T09", "wikipedia2book-old", "error"): 1,
            ("2026-11-17T00", POD, "aborted"): 2,
        }
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, generations)
        self.assertIn("**6** generations, 3 finished, 1 with an error, 2 abandoned", page)
        self.assertNotIn("Depuis le", page)
        chart = re.search(r"```mermaid\n([^`]*Daily generations[^`]*)```", page).group(1)
        self.assertIn('x-axis ["15/11", "16", "17"]', chart)
        self.assertIn('y-axis "Generations"', chart)
        self.assertIn("bar [4, 0, 2]", chart)

    def test_hourly_generations_chart_sums_pods_and_statuses_and_fills_gaps(self):
        generations = {("2026-11-15T07", POD, "done"): 3, ("2026-11-15T07", "wikipedia2book-old", "error"): 1, ("2026-11-15T09", POD, "aborted"): 2}
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, generations)
        chart = re.search(r"```mermaid\n([^`]*Hourly generations[^`]*)```", page).group(1)
        self.assertIn('x-axis ["15/11", "08", "09"]', chart)
        self.assertIn("bar [4, 0, 2]", chart)

    def test_no_generations_section_without_data(self):
        self.assertNotIn("generations", toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {}, {}))


class HourlyChartTest(unittest.TestCase):
    def test_hourly_chart_sums_pods_fills_gaps_and_keeps_48_hours(self):
        hourly = {("2026-11-10T00", POD): 7, ("2026-11-14T10", POD): 1, ("2026-11-14T10", "wikipedia2book-old"): 2, ("2026-11-14T12", POD): 4}
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, hourly)
        chart = re.findall(r"```mermaid\n(.*?)```", page, re.S)[0]
        self.assertIn("Hourly hits (UTC) 12/11 13h - 14/11 12h", chart)
        labels = re.search(r"x-axis \[(.*)\]", chart).group(1).split(", ")
        self.assertEqual(len(labels), 48)
        self.assertEqual(len(set(labels)), 48)
        self.assertEqual(labels[0], '"12/11"')
        self.assertEqual(labels[11], '"13/11"')
        self.assertEqual(labels[35], '"14/11"')
        self.assertEqual(labels[1], '"14"')
        self.assertEqual(labels[25], '"14\u200b"')
        self.assertTrue(re.search(r"bar \[[0, ]*3, 0, 4\]", chart))

    def test_no_hourly_section_without_data(self):
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {})
        self.assertNotIn("Hourly", page)
        self.assertEqual(len(re.findall(r"```mermaid", page)), 2)

    def test_short_history_starts_at_oldest_hour(self):
        page = toolviews_chart.build_page({"2026-11-01": {"date": "2026-11-01", "hits": "1"}}, {("2026-11-15T06", POD): 1, ("2026-11-15T07", POD): 2})
        self.assertIn('x-axis ["15/11", "07"]', page)


if __name__ == "__main__":
    unittest.main()
