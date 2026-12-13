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
import re
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IOS = ROOT / "ios"
APP = IOS / "Wikipedia2Book"


def strings(path):
    return dict(re.findall(r'^"([^"]+)" = "([^"]*)";$', path.read_text(encoding="utf-8"), re.M))


class IosAppTest(unittest.TestCase):
    def test_same_identity_as_the_android_app(self):
        twa = json.loads((ROOT / "android" / "twa-manifest.json").read_text(encoding="utf-8"))
        project = (IOS / "project.yml").read_text(encoding="utf-8")
        swift = (APP / "WebApp.swift").read_text(encoding="utf-8")
        self.assertIn(f"PRODUCT_BUNDLE_IDENTIFIER: {twa['packageId']}\n", project)
        self.assertIn(f"CFBundleDisplayName: {twa['name']}\n", project)
        self.assertIn(f'let appHost = "{twa["host"]}"', swift)

    def test_home_page_hides_the_install_link_in_the_app(self):
        swift = (APP / "WebApp.swift").read_text(encoding="utf-8")
        marker = re.search(r'let userAgentMarker = "([^"]+)"', swift).group(1)
        self.assertIn(f"/{marker}/.test(navigator.userAgent)", (ROOT / "app" / "static" / "home.js").read_text(encoding="utf-8"))

    def test_app_store_icon(self):
        folder = APP / "Assets.xcassets" / "AppIcon.appiconset"
        contents = json.loads((folder / "Contents.json").read_text(encoding="utf-8"))
        [entry] = contents["images"]
        self.assertEqual(entry["size"], "1024x1024")
        with Image.open(folder / entry["filename"]) as icon:
            self.assertEqual(icon.size, (1024, 1024))
            self.assertEqual(icon.mode, "RGB")

    def test_localized_texts(self):
        swift = (APP / "WebApp.swift").read_text(encoding="utf-8")
        used = set(re.findall(r'localized\("([^"]+)"\)', swift))
        project = (IOS / "project.yml").read_text(encoding="utf-8")
        english = strings(APP / "en.lproj" / "Localizable.strings")
        self.assertEqual(set(english), used)
        self.assertEqual(set(strings(APP / "fr.lproj" / "Localizable.strings")), used)
        for language in ("en", "fr"):
            info = strings(APP / f"{language}.lproj" / "InfoPlist.strings")
            self.assertEqual(set(info), {"NSCameraUsageDescription"})
        self.assertIn(f"NSCameraUsageDescription: {strings(APP / 'en.lproj' / 'InfoPlist.strings')['NSCameraUsageDescription']}\n", project)

    def test_workflow_versions_and_secrets(self):
        workflow = (ROOT / ".github" / "workflows" / "ios.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("../app/version.py", workflow)
        self.assertIn('MARKETING_VERSION="$VERSION"', workflow)
        for name in ("APPLE_API_KEY_BASE64", "APPLE_API_KEY_ID", "APPLE_API_ISSUER_ID", "APPLE_TEAM_ID"):
            self.assertIn(f"secrets.{name}", workflow)
        self.assertFalse(list(IOS.rglob("*.p8")))
        export = (IOS / "ExportOptions.plist").read_text(encoding="utf-8")
        self.assertIn("<string>app-store-connect</string>", export)
        self.assertIn("<string>upload</string>", export)


if __name__ == "__main__":
    unittest.main()
