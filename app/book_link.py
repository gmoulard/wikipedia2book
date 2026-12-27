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
import zlib
from base64 import urlsafe_b64decode, urlsafe_b64encode

from pydantic import ValidationError

from app.models import Project
from app.wikipedia_api import article_url

# NE PAS relever sans mesure : le proxy de Toolforge refuse une adresse de 16 000 caractères et accepte 9 000 (mesuré le 2026-12-27).
MAX_LINK_BOOK = 8000
# NE PAS retirer ce plafond : une adresse de quelques Ko peut se décompresser en plusieurs Go.
MAX_BOOK_BYTES = 1_000_000
LEFT_OUT = {"id", "created_at", "updated_at", "discovered_articles", "volume_breaks"}
ARTICLE_LEFT_OUT = {"selected", "summary", "origin_title", "depth"}


class BookLinkError(ValueError):
    pass


def encode_book(project: Project) -> str:
    documents = [document for document in project.uploaded_documents if document.selected]
    if any(source is not None and source.data_base64 is not None for source in [*documents, project.cover_image, project.back_image]):
        raise BookLinkError("Un lien ne peut pas contenir un fichier : donnez l’adresse (url) du document ou de l’image.")
    articles = [article for article in project.main_articles + project.discovered_articles if article.selected]
    keys = {item.key for item in [*articles, *documents]}
    book = project.model_dump(mode="json", exclude_defaults=True, exclude=LEFT_OUT)
    book["main_articles"] = [article.model_dump(mode="json", exclude_defaults=True, exclude=ARTICLE_LEFT_OUT) for article in articles]
    for article in book["main_articles"]:
        if article["url"] == article_url(article["language"], article["title"], article.get("site", "wikipedia")):
            del article["url"]
    book["uploaded_documents"] = [document.model_dump(mode="json", exclude_defaults=True) for document in documents]
    book["article_order"] = [key for key in project.article_order if key in keys]
    book["chapters"] = [chapter.model_dump(mode="json", exclude_defaults=True) for chapter in project.chapters]
    for chapter in book["chapters"]:
        chapter["article_keys"] = [key for key in chapter.get("article_keys", []) if key in keys]
        if project.toc_position != f"before:chapter:{chapter['id']}":
            del chapter["id"]
    book = {name: value for name, value in book.items() if value != []}
    text = json.dumps(book, ensure_ascii=False, separators=(",", ":")).encode()
    encoded = urlsafe_b64encode(zlib.compress(text, 9)).decode().rstrip("=")
    if len(encoded) > MAX_LINK_BOOK:
        raise BookLinkError(
            f"Ce livre est trop gros pour un lien ({len(encoded)} caractères, {MAX_LINK_BOOK} au plus) : raccourcissez les textes, "
            "faites plusieurs livres, ou enregistrez-le en fichier JSON et ouvrez-le sur le site."
        )
    return encoded


def decode_book(encoded: str) -> Project:
    try:
        data = urlsafe_b64decode(encoded + "=" * (-len(encoded) % 4))
        reader = zlib.decompressobj()
        text = reader.decompress(data, MAX_BOOK_BYTES)
        if not reader.eof:
            raise BookLinkError("Lien de livre incomplet ou trop gros : copiez-le en entier.")
        book = json.loads(text)
        for article in book.get("main_articles", []):
            article["selected"] = True
            article.setdefault("url", article_url(article["language"], article["title"], article.get("site", "wikipedia")))
        return Project.model_validate(book)
    except BookLinkError:
        raise
    except ValidationError as error:
        raise BookLinkError(f"Livre invalide dans le lien : {error.errors()[0]['msg']}.") from error
    except (ValueError, KeyError, TypeError, AttributeError, zlib.error) as error:
        raise BookLinkError("Lien de livre abîmé : copiez-le en entier.") from error
