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
import unittest
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app import main
from app.models import Article
from app.wikipedia_api import MediaWikiClient, MediaWikiError, lead_image_names

COMMONS = "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/"


def image(name, shown=250, original=3000):
    return f'<a href="/wiki/Fichier:{name}"><img width="{shown}" data-file-width="{original}" src="x"></a>'


HTML = (
    f'<div class="navbox">{image("Palette.jpg")}</div>{image("Texte.jpg")}'
    f'<table class="infobox_v3">{image("Icone.svg", shown=20)}{image("Cartouche_%C3%A9t%C3%A9.jpg")}</table>'
    f'{image("Petite.jpg", original=200)}{image("Autre.jpg")}{image("Texte.jpg")}'
)


def info(title, url, mime="image/jpeg"):
    return {"title": title, "imageinfo": [{"thumburl": url, "mime": mime}]}


class LeadImageTest(unittest.TestCase):
    def test_infobox_first_then_page_order_without_icons_or_navboxes(self):
        self.assertEqual(lead_image_names(HTML), ["Fichier:Cartouche été.jpg", "Fichier:Texte.jpg", "Fichier:Autre.jpg"])

    def test_file_link_with_a_language_variant(self):
        link = '<a href="/w/index.php?title=Fichier:Flag_of_France.svg&amp;lang=fr"><img width="110" data-file-width="900"></a>'
        self.assertEqual(lead_image_names(link), ["Fichier:Flag of France.svg"])

    def test_only_commons_images_are_kept_and_two_at_most(self):
        client = MediaWikiClient()
        client._get = AsyncMock(side_effect=[
            {"parse": {"text": HTML}},
            {"query": {"pages": [
                info("Fichier:Autre.jpg", "https://thumb.wikimedia.org/wikipedia/commons/thumb/Autre.jpg?utm_source=x"),
                info("Fichier:Texte.jpg", COMMONS + "Texte.jpg"),
                info("Fichier:Cartouche été.jpg", "https://upload.wikimedia.org/wikipedia/fr/a/ab/Logo.jpg"),
            ]}},
        ])
        images = asyncio.run(client.get_lead_images("Chat", "fr"))
        self.assertEqual(images, [("Texte.jpg", COMMONS + "Texte.jpg"), ("Autre.jpg", "https://thumb.wikimedia.org/wikipedia/commons/thumb/Autre.jpg")])

    def test_next_articles_fill_the_missing_images(self):
        a, b = ({"title": name, "url": COMMONS + name} for name in ("A.jpg", "B.jpg"))
        client = MediaWikiClient()
        client.get_lead_images = AsyncMock(side_effect=[[], [("A.jpg", a["url"])], [("A.jpg", a["url"]), ("B.jpg", b["url"])], []])
        articles = [Article(title=str(i), language="fr", url=f"https://fr.wikipedia.org/wiki/{i}") for i in range(4)]
        self.assertEqual(asyncio.run(main.default_images(client, articles)), {"cover_image": a, "back_image": b})
        self.assertEqual(client.get_lead_images.await_count, 3)
        client.get_lead_images = AsyncMock(return_value=[])
        asyncio.run(main.default_images(client, articles * 5))
        self.assertEqual(client.get_lead_images.await_count, main.IMAGE_SEARCH_ARTICLES)

    def test_endpoint_gives_cover_and_back_images_and_survives_a_wiki_failure(self):
        client = TestClient(main.app)
        with patch.object(main.MediaWikiClient, "get_lead_images", AsyncMock(return_value=[("A.jpg", COMMONS + "A.jpg")])):
            response = client.get("/api/articles/images", params={"title": "Chat"})
        self.assertEqual(response.json(), {"cover_image": {"title": "A.jpg", "url": COMMONS + "A.jpg"}, "back_image": None})
        with patch.object(main.MediaWikiClient, "get_lead_images", AsyncMock(side_effect=MediaWikiError("panne"))):
            response = client.get("/api/articles/images", params={"title": "Chat"})
        self.assertEqual(response.json(), {"cover_image": None, "back_image": None})
