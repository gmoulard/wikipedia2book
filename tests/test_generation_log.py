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
import contextlib
import io
import json
import sys
import tempfile
import time
import types
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

try:
    import weasyprint  # noqa: F401
except Exception:
    fake = types.ModuleType("weasyprint")
    fake.HTML = lambda *a, **k: None
    sys.modules["weasyprint"] = fake

from fastapi.testclient import TestClient

import app.main as main
from app.models import Project
from tests.test_pdf_stream import FakeClient, _make_pdf, _project

# NE PAS laisser l'assemblage dans un processus séparé ici : ces tests remplacent generate_pdf dans main, ce que le processus enfant ne verrait pas.
main.ISOLATE_ASSEMBLY = False


MONITOR_TOKEN = "jeton-de-supervision-pour-les-tests-0123"


class FailingClient(FakeClient):
    async def get_article_pdf(self, title, language, paper="a4", site="wikipedia"):
        raise main.MediaWikiError(f"PDF indisponible pour {title}")


async def run_book(stop_at=None):
    project = Project(**_project())
    book = main.build_book_pdf(project, main._selected_items(project), "fr")
    async with contextlib.aclosing(book):
        async for event in book:
            if event.get("code") == stop_at:
                return


class GenerationLogTest(unittest.TestCase):
    def setUp(self):
        main.generation_log.clear()
        self.client = TestClient(main.app)
        self.output = io.StringIO()
        self.patches = [
            patch.object(main, "generate_pdf", lambda html: _make_pdf(1)),
            contextlib.redirect_stdout(self.output),
        ]
        for item in self.patches:
            item.__enter__()

    def tearDown(self):
        for item in reversed(self.patches):
            item.__exit__(None, None, None)

    def journal(self):
        with patch.object(main, "MONITOR_TOKEN", MONITOR_TOKEN):
            response = self.client.get(main.GENERATION_LOG_PATH, headers={"Authorization": f"Bearer {MONITOR_TOKEN}"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["cache-control"], "no-store")
        return response.json()

    def test_successful_generation_lists_every_stage_with_memory(self):
        with patch.object(main, "MediaWikiClient", FakeClient):
            asyncio.run(run_book())
        entry = self.journal()["generations"][0]
        self.assertEqual(entry["status"], "done")
        self.assertEqual(entry["articles"], 2)
        self.assertGreater(entry["size_bytes"], 0)
        stages = [stage["stage"] for stage in entry["stages"]]
        for name in ("start", "downloads_done", "assembly_start", "render_cover", "render_toc", "render_license", "merge_parts", "merge_reopen", "outline_and_links", "save"):
            self.assertIn(name, stages)
        self.assertLess(stages.index("render_license"), stages.index("merge_parts"))
        assembly = [stage for stage in entry["stages"] if stage["process"] == "assembly"]
        self.assertTrue(assembly)
        for stage in entry["stages"]:
            self.assertIn("container_bytes", stage)
            self.assertIn("rss_bytes", stage)
            self.assertIsInstance(stage["at_s"], float)

    def test_request_is_kept_apart_and_downloadable_as_a_book(self):
        with patch.object(main, "MediaWikiClient", FakeClient):
            asyncio.run(run_book())
        entry = self.journal()["generations"][0]
        self.assertGreater(entry["request_bytes"], 0)
        self.assertNotIn("main_articles", json.dumps(entry))
        url = f"{main.GENERATION_LOG_PATH}/{entry['id']}/request"
        with patch.object(main, "MONITOR_TOKEN", MONITOR_TOKEN):
            self.assertEqual(self.client.get(url).status_code, 401)
            response = self.client.get(url, headers={"Authorization": f"Bearer {MONITOR_TOKEN}"})
            missing = self.client.get(f"{main.GENERATION_LOG_PATH}/999999/request", headers={"Authorization": f"Bearer {MONITOR_TOKEN}"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("attachment", response.headers["content-disposition"])
        workspace = response.json()
        self.assertEqual(workspace["format"], "wikipedia2book-workspace")
        self.assertEqual([article["title"] for article in workspace["projects"][0]["main_articles"]], ["Chat", "Chien"])
        self.assertEqual(missing.status_code, 404)

    def test_request_drops_file_contents_and_is_bounded(self):
        copy = main._without_file_contents({"cover_image": {"title": "C", "data_base64": "QUJD" * 10}, "uploaded_documents": [{"title": "D", "url": "https://example.org/d.png"}]})
        self.assertEqual(copy["cover_image"], {"title": "C", "data_base64": None, "removed_base64_chars": 40})
        self.assertEqual(copy["uploaded_documents"][0]["url"], "https://example.org/d.png")
        with patch.object(main, "MediaWikiClient", FakeClient), patch.object(main, "GENERATION_REQUESTS_BYTES", 1):
            asyncio.run(run_book())
            asyncio.run(run_book())
        self.assertEqual(len(main.generation_requests), 1)
        with patch.object(main, "GENERATION_REQUEST_MAX_BYTES", 10), patch.object(main, "MediaWikiClient", FakeClient):
            main.generation_requests.clear()
            asyncio.run(run_book())
        self.assertEqual(main.generation_requests, {})

    def test_journal_holds_no_article_title_even_on_error(self):
        with patch.object(main, "MediaWikiClient", FailingClient):
            with self.assertRaises(main.MediaWikiError):
                asyncio.run(run_book())
        body = json.dumps(self.journal())
        entry = self.journal()["generations"][0]
        self.assertEqual(entry["status"], "error")
        self.assertEqual(entry["error"], "MediaWikiError")
        for title in ("Chat", "Chien"):
            self.assertNotIn(title, body)
            self.assertNotIn(title, self.output.getvalue())

    def test_abandoned_generation_is_marked_aborted(self):
        with patch.object(main, "MediaWikiClient", FakeClient):
            asyncio.run(run_book(stop_at="assemble"))
        self.assertEqual(self.journal()["generations"][0]["status"], "aborted")

    def test_each_stage_is_also_written_to_standard_output(self):
        with patch.object(main, "MediaWikiClient", FakeClient):
            asyncio.run(run_book())
        lines = [json.loads(line) for line in self.output.getvalue().splitlines() if line.startswith("{")]
        self.assertIn("downloads_done", [line.get("stage") for line in lines])
        self.assertEqual(lines[-1]["status"], "done")

    def test_newest_first_and_bounded(self):
        with patch.object(main, "MediaWikiClient", FakeClient):
            for _ in range(3):
                asyncio.run(run_book())
        ids = [entry["id"] for entry in self.journal()["generations"]]
        self.assertEqual(ids, sorted(ids, reverse=True))

    def test_journal_is_bounded_by_count_and_by_stages(self):
        with patch.object(main, "MediaWikiClient", FakeClient), patch.object(main, "GENERATION_LOG_KEEP", 2):
            for _ in range(3):
                asyncio.run(run_book())
        self.assertEqual(len(main.generation_log), 2)
        per_book = len(main.generation_log[-1]["stages"])
        with patch.object(main, "MediaWikiClient", FakeClient), patch.object(main, "GENERATION_LOG_STAGES", per_book * 2 - 1):
            asyncio.run(run_book())
        self.assertEqual(len(main.generation_log), 1)
        self.assertEqual(main.GENERATION_LOG_KEEP, 1000)

    def test_not_counted_in_hourly_hits(self):
        main.hourly_hits.clear()
        self.journal()
        self.assertEqual(main.hourly_hits, {})



def wait_for(condition, seconds=5):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if condition():
            return True
        time.sleep(0.05)
    return False


class GenerationFilesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.directory = Path(self.tmp.name) / "generations"
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()

    def tearDown(self):
        self.redirect.__exit__(None, None, None)
        self.tmp.cleanup()

    def test_one_file_per_day_with_time_and_pod(self):
        files = main.GenerationFiles(str(self.directory))
        files.append(datetime(2026, 11, 19, 22, 10, 3, tzinfo=timezone.utc), json.dumps({"at": "2026-11-19T22:10:03+00:00", "pod": "wikipedia2book-a", "generation": 1, "status": "done"}))
        files.append(datetime(2026, 11, 20, 0, 0, 1, tzinfo=timezone.utc), json.dumps({"generation": 2, "stage": "start"}))
        self.assertEqual(sorted(path.name for path in self.directory.iterdir()), ["2026-11-19.jsonl", "2026-11-20.jsonl"])
        self.assertEqual(json.loads((self.directory / "2026-11-19.jsonl").read_text(encoding="utf-8"))["status"], "done")

    def test_files_older_than_30_days_are_removed(self):
        self.directory.mkdir()
        for name in ("2026-10-20.jsonl", "2026-10-21.jsonl", "2026-11-18.jsonl", "notes.txt"):
            (self.directory / name).write_text("{}\n", encoding="utf-8")
        main.GenerationFiles(str(self.directory)).append(datetime(2026, 11, 19, 8, tzinfo=timezone.utc), "{}")
        self.assertEqual(sorted(path.name for path in self.directory.iterdir()), ["2026-10-21.jsonl", "2026-11-18.jsonl", "2026-11-19.jsonl", "notes.txt"])

    def test_missing_parent_is_reported_once_and_never_created(self):
        directory = Path(self.tmp.name) / "absent" / "generations"
        files = main.GenerationFiles(str(directory))
        for _ in range(3):
            files.append(datetime(2026, 11, 19, tzinfo=timezone.utc), "{}")
        self.assertFalse(directory.parent.exists())
        self.assertEqual(self.output.getvalue().count("generation_files_error"), 1)

    def test_no_directory_writes_nothing(self):
        files = main.GenerationFiles("")
        files.write({"generation": 1, "status": "done"})
        self.assertIsNone(files.writer)

    def run_book_into_files(self):
        files = main.GenerationFiles(str(self.directory))
        with patch.object(main, "generation_files", files), patch.object(main, "generate_pdf", lambda html: _make_pdf(1)), patch.object(main, "MediaWikiClient", FakeClient), contextlib.redirect_stdout(io.StringIO()) as stdout:
            asyncio.run(run_book())

        def finished():
            path = self.directory / f"{datetime.now(timezone.utc).date().isoformat()}.jsonl"
            requests = path.with_name(path.name.replace(".jsonl", ".requests.jsonl"))
            return path.exists() and requests.exists() and '"status": "done"' in path.read_text(encoding="utf-8")

        self.assertTrue(wait_for(finished))
        return files, stdout.getvalue()

    def test_generation_lines_on_disk_keep_addresses_but_not_standard_output(self):
        files, stdout = self.run_book_into_files()
        lines = [json.loads(line) for path in self.directory.glob("????-??-??.jsonl") for line in path.read_text(encoding="utf-8").splitlines()]
        self.assertIn("downloads_done", [line.get("stage") for line in lines])
        self.assertTrue(all(line["pod"] == files.pod and line["run"] == main.RUN_ID and line["at"].endswith("+00:00") for line in lines))
        self.assertTrue(any("Chat" in line.get("url", "") for line in lines if line.get("stage") == "download"))
        meta = next(line["meta"] for line in lines if "meta" in line)
        self.assertEqual((meta["articles"], meta["status"]), (2, "running"))
        self.assertNotIn("Chat", json.dumps(meta))
        # La sortie standard est recopiée dans les journaux de la plateforme : ni adresse ni titre.
        for word in ("Chat", "Chien", '"url"'):
            self.assertNotIn(word, stdout)

    def test_admin_list_and_request_come_back_from_disk_after_restart(self):
        files, _ = self.run_book_into_files()
        uid = main.generation_log[-1]["uid"]
        main.generation_log.clear()
        main.generation_requests.clear()
        main.generation_file_cache.clear()
        with patch.object(main, "generation_files", files):
            rows = [main._generation_row(generation) for generation in main.all_generations()]
            entry = main._generation_entry(uid)["generation"]
            request = main._generation_request(uid)
        self.assertEqual([(row["uid"], row["status"], row["articles"]) for row in rows], [(uid, "done", 2)])
        self.assertGreater(rows[0]["peak_rss_bytes"], 0)
        # Le cache de la liste ne garde pas les étapes (mémoire) : seul le détail les relit.
        self.assertTrue(all(not entry["stages"] for _, entries in main.generation_file_cache.values() for entry in entries.values()))
        self.assertIn("downloads_done", [stage["stage"] for stage in entry["stages"]])
        self.assertEqual(json.loads(request.body)["format"], "wikipedia2book-workspace")
        self.assertIn("Chat", request.body.decode("utf-8"))

    def test_disk_keys_separate_runs_and_unfinished_generations_are_aborted(self):
        self.directory.mkdir()
        lines = [
            {"at": "2026-11-30T10:00:00+00:00", "pod": "p1", "run": "aaaa", "generation": 1, "meta": {"id": 1, "started": "2026-11-30T10:00:00+00:00", "status": "running", "articles": 5}},
            {"at": "2026-11-30T10:00:09+00:00", "pod": "p1", "run": "aaaa", "generation": 1, "status": "done", "duration_s": 9.0},
            {"at": "2026-11-30T11:00:00+00:00", "pod": "p2", "run": "bbbb", "generation": 1, "meta": {"id": 1, "started": "2026-11-30T11:00:00+00:00", "status": "running", "articles": 2}},
            {"at": "2026-11-30T11:00:01+00:00", "pod": "p2", "generation": 7, "stage": "start", "process": "server"},
        ]
        (self.directory / "2026-11-30.jsonl").write_text("\n".join(map(json.dumps, lines)) + "\nligne abîmée\n", encoding="utf-8")
        main.generation_log.clear()
        main.generation_file_cache.clear()
        with patch.object(main, "generation_files", main.GenerationFiles(str(self.directory))):
            rows = {generation["uid"]: generation["status"] for generation in main.all_generations()}
            with self.assertRaises(main.HTTPException):
                main._generation_request("../../etc-1")
        self.assertEqual(rows, {"aaaa-1": "done", "bbbb-1": "aborted", "p2-7": "aborted"})

    def test_request_files_are_purged_with_the_journal(self):
        self.directory.mkdir()
        for name in ("2026-10-20.requests.jsonl", "2026-11-18.requests.jsonl"):
            (self.directory / name).write_text("{}\n", encoding="utf-8")
        main.GenerationFiles(str(self.directory)).append(datetime(2026, 11, 19, 8, tzinfo=timezone.utc), "{}")
        self.assertEqual(sorted(path.name for path in self.directory.iterdir()), ["2026-11-18.requests.jsonl", "2026-11-19.jsonl"])


if __name__ == "__main__":
    unittest.main()
