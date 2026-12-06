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
import types
import unittest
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

ROOT = Path(__file__).resolve().parent.parent
FINGERPRINT = ":".join(["AB"] * 32)


class AssetLinksTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(main.app)

    def test_fingerprints_from_the_environment(self):
        self.assertEqual(main.android_fingerprints({}), [])
        lower = FINGERPRINT.lower()
        other = ":".join(["01"] * 32)
        self.assertEqual(main.android_fingerprints({"WIKIPEDIA2BOOK_ANDROID_SHA256": f" {lower} , {other},"}), [FINGERPRINT, other])

    def test_invalid_fingerprint_stops_the_start(self):
        for value in ["AB:CD", "ZZ" + FINGERPRINT[2:], FINGERPRINT + ":00", FINGERPRINT.replace(":", "")]:
            with self.assertRaises(ValueError):
                main.android_fingerprints({"WIKIPEDIA2BOOK_ANDROID_SHA256": value})

    def test_empty_list_without_fingerprint(self):
        with patch.object(main, "ANDROID_FINGERPRINTS", []):
            response = self.client.get("/.well-known/assetlinks.json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])

    def test_statement_for_the_play_store_package(self):
        with patch.object(main, "ANDROID_FINGERPRINTS", [FINGERPRINT]):
            response = self.client.get("/.well-known/assetlinks.json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["content-type"], "application/json")
        self.assertEqual(response.json(), [{
            "relation": ["delegate_permission/common.handle_all_urls"],
            "target": {"namespace": "android_app", "package_name": "org.toolforge.wikipedia2book", "sha256_cert_fingerprints": [FINGERPRINT]},
        }])
        self.assertEqual(response.headers["cache-control"], "no-cache")

    def test_bubblewrap_manifest_matches_the_site(self):
        twa = json.loads((ROOT / "android" / "twa-manifest.json").read_text(encoding="utf-8"))
        web = json.loads((ROOT / "app" / "static" / "manifest.webmanifest").read_text(encoding="utf-8"))
        self.assertEqual(twa["packageId"], main.ANDROID_PACKAGE)
        self.assertEqual(twa["host"], "wikipedia2book.toolforge.org")
        self.assertEqual(twa["startUrl"], web["start_url"])
        self.assertEqual(twa["name"], web["name"])
        for key in ("iconUrl", "maskableIconUrl"):
            self.assertTrue((ROOT / "app" / twa[key].split("/", 3)[3]).is_file(), twa[key])


if __name__ == "__main__":
    unittest.main()
