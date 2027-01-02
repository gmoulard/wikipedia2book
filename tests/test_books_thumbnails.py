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
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "books"))

import thumbnails


class AdultCoversTest(unittest.TestCase):
    def test_cover_of_an_adult_book_is_never_replaced(self):
        with tempfile.TemporaryDirectory() as folder:
            books = Path(folder)
            (books / "catalogue" / "fr").mkdir(parents=True)
            old, back = (thumbnails.books.file_page(name) for name in ("Old.jpg", "Back.jpg"))
            for slug, theme in (("adulte", "adults"), ("oiseaux", "animals")):
                project = {"cover_image": {"url": old, "title": "Old.jpg"}, "back_image": {"url": back, "title": "Back.jpg"}}
                (books / "catalogue" / "fr" / f"{slug}.json").write_text(thumbnails.books.workspace_text(project), encoding="utf-8")
                (books / "catalogue" / "fr" / f"{slug}.yaml").write_text(f"cover_photo: {json.dumps(old)}\nback_photo: {json.dumps(back)}\n", encoding="utf-8")
                (books / f"{theme}.fr.md").write_text(
                    f'<div class="card"><a href="https://a.test/app?json=books%2Fcatalogue%2Ffr%2F{slug}.json">'
                    '<img src="https://fr.wikipedia.org/wiki/Special:FilePath/Old.jpg?width=420"></a></div>\n', encoding="utf-8")
            caches = books / "caches"
            caches.mkdir()
            rows = [{"key": f"fr/{slug}.json", "image": "New.jpg"} for slug in ("adulte", "oiseaux")]
            (caches / "fr.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
            with (
                patch.object(thumbnails, "CATALOGUE", books / "catalogue"),
                patch.object(thumbnails, "community_files", dict),
                patch.object(thumbnails.community, "BOOKS", books),
                patch.object(thumbnails.community, "apply"),
            ):
                thumbnails.apply(caches)
            for name in ("catalogue/fr/adulte.json", "catalogue/fr/adulte.yaml", "adults.fr.md"):
                self.assertNotIn("New.jpg", (books / name).read_text(encoding="utf-8"))
            for name in ("catalogue/fr/oiseaux.json", "catalogue/fr/oiseaux.yaml", "animals.fr.md"):
                self.assertIn("New.jpg", (books / name).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
