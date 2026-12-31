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

set -euo pipefail

pods=$(kubectl get pods --field-selector=status.phase=Running \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\n"}{end}' | grep '^wikipedia2book-' || true)
if [ -z "$pods" ]; then
  echo "aucun pod du webservice wikipedia2book en cours d'exécution" >&2
  exit 1
fi

echo "BEGIN-HOURLY"
for pod in $pods; do
  kubectl logs --timestamps "$pod" \
    | awk -v pod="$pod" '/"[A-Z]+ [^"]* HTTP\/[0-9.]+" [0-9][0-9][0-9]/ && !/"[A-Z]+ \/api\/stats\/hourly[ ?]/ { print pod ";" substr($1, 1, 13) }' \
    | sort | uniq -c | awk '{ print $2 ";" $1 }'
done
echo "END-HOURLY"

echo "BEGIN-MCP"
for pod in $pods; do
  kubectl logs --timestamps "$pod" \
    | awk -v pod="$pod" '
      $2 == "{\"mcp\":" && $3 ~ /^"[a-z_]+"}$/ && NF == 3 { print pod ";" substr($1, 1, 13) ";" substr($3, 2, length($3) - 3) }
      !/from-link\?progress=1 / && /"GET \/api\/pdf\/from-link[? ][^"]*HTTP\/[0-9.]+" 200/ { print pod ";" substr($1, 1, 13) ";pdf_link_opened" }' \
    | sort | uniq -c | awk '{ print $2 ";" $1 }'
done
echo "END-MCP"

echo "BEGIN-GENERATIONS"
{
  for pod in $pods; do
    kubectl logs --timestamps "$pod" \
      | awk -v pod="$pod" '$2 == "{\"generation\":" && match($0, /"status": "(done|error|aborted)"/) { s = substr($0, RSTART + 11, RLENGTH - 12); print pod ";" substr($1, 1, 13) ";" s }' \
      | sort | uniq -c | awk '{ print $2 ";" $1 }'
  done
  if [ -d "${GENERATIONS_DIR:-$HOME/generations}" ]; then
    find "${GENERATIONS_DIR:-$HOME/generations}" -maxdepth 1 -name '????-??-??.jsonl' -exec cat {} + \
      | awk '{
          if (!match($0, /^\{"at": "[0-9T:-]+/)) next
          at = substr($0, 9, 13)
          if (!match($0, /"pod": "wikipedia2book-[A-Za-z0-9-]+"/)) next
          pod = substr($0, RSTART + 8, RLENGTH - 9)
          if (!match($0, /"generation": [0-9]+, "status": "(done|error|aborted)"/)) next
          s = substr($0, RSTART, RLENGTH); sub(/.*"status": "/, "", s); sub(/"$/, "", s)
          print pod ";" at ";" s
        }' \
      | sort | uniq -c | awk '{ print $2 ";" $1 }'
  fi
} | awk -F';' '{ key = $1 ";" $2 ";" $3; if ($4 > best[key]) best[key] = $4 } END { for (key in best) print key ";" best[key] }' | sort
echo "END-GENERATIONS"

echo "BEGIN-LANGUAGES"
if [ -d "${GENERATIONS_DIR:-$HOME/generations}" ]; then
  find "${GENERATIONS_DIR:-$HOME/generations}" -maxdepth 1 -name '????-??-??.jsonl' -exec cat {} + \
    | awk '{
        if (!match($0, /^\{"at": "[0-9T:-]+/)) next
        at = substr($0, 9, 13)
        if (!match($0, /"pod": "wikipedia2book-[A-Za-z0-9-]+"/)) next
        pod = substr($0, RSTART + 8, RLENGTH - 9)
        if (!match($0, /"run": "[A-Za-z0-9]+", "generation": [0-9]+/)) next
        key = substr($0, RSTART + 8, RLENGTH - 8)
        gsub(/", "generation": /, "-", key)
        if ($0 ~ /"status": "done"/) { done[key] = 1; podof[key] = pod; hourof[key] = at; next }
        if (!match($0, /"url": "https:\/\/[a-z0-9-]+\.(wikipedia|wikisource|wikibooks|wikivoyage|wikiversity|wikiquote|wiktionary|wikinews)\.org\//)) next
        host = substr($0, RSTART + 16, RLENGTH - 16)
        sub(/\..*/, "", host)
        if (!match($0, /"pages": [0-9]+/)) next
        pages[key SUBSEP host] += substr($0, RSTART + 9, RLENGTH - 9)
      } END {
        for (item in pages) {
          split(item, part, SUBSEP)
          if (part[1] in done) total[podof[part[1]] ";" hourof[part[1]] ";" part[2]] += pages[item]
        }
        for (entry in total) print entry ";" total[entry]
      }' \
    | sort
fi
echo "END-LANGUAGES"

echo "BEGIN-INTERFACES"
if [ -d "${GENERATIONS_DIR:-$HOME/generations}" ]; then
  find "${GENERATIONS_DIR:-$HOME/generations}" -maxdepth 1 -name '????-??-??.jsonl' -exec cat {} + \
    | awk '{
        if (!match($0, /^\{"at": "[0-9T:-]+/)) next
        at = substr($0, 9, 13)
        if (!match($0, /"pod": "wikipedia2book-[A-Za-z0-9-]+"/)) next
        pod = substr($0, RSTART + 8, RLENGTH - 9)
        if (!match($0, /"run": "[A-Za-z0-9]+", "generation": [0-9]+/)) next
        key = substr($0, RSTART + 8, RLENGTH - 8)
        gsub(/", "generation": /, "-", key)
        if ($0 ~ /"meta": \{/) { if (match($0, /"language": "[a-z-]+"/)) language[key] = substr($0, RSTART + 13, RLENGTH - 14); next }
        if ($0 ~ /"status": "done"/) { done[key] = pod ";" at; next }
        if ($0 !~ /"stage": "download"/ || $0 !~ /"kind": "(article|document)"/) next
        if (!match($0, /"pages": [0-9]+/)) next
        pages[key] += substr($0, RSTART + 9, RLENGTH - 9)
      } END {
        for (key in done) if (key in language) { entry = done[key] ";" language[key]; count[entry]++; total[entry] += pages[key] }
        for (entry in count) print entry ";" count[entry] ";" total[entry] + 0
      }' \
    | sort
fi
echo "END-INTERFACES"

echo "BEGIN-SOURCES"
if [ -d "${GENERATIONS_DIR:-$HOME/generations}" ]; then
  find "${GENERATIONS_DIR:-$HOME/generations}" -maxdepth 1 -name '????-??-??.jsonl' -exec cat {} + \
    | awk '{
        if (!match($0, /^\{"at": "[0-9T:-]+/)) next
        at = substr($0, 9, 13)
        if (!match($0, /"pod": "wikipedia2book-[A-Za-z0-9-]+"/)) next
        pod = substr($0, RSTART + 8, RLENGTH - 9)
        if (!match($0, /"run": "[A-Za-z0-9]+", "generation": [0-9]+/)) next
        key = substr($0, RSTART + 8, RLENGTH - 8)
        gsub(/", "generation": /, "-", key)
        if ($0 ~ /"status": "done"/) { done[key] = pod ";" at; next }
        if ($0 !~ /"stage": "download"/ || $0 !~ /"kind": "(article|document)"/) next
        pages = 0
        if (match($0, /"pages": [0-9]+/)) pages = substr($0, RSTART + 9, RLENGTH - 9)
        if (match($0, /"url": "https:\/\/[a-z0-9-]+\.(wikipedia|wikisource|wikibooks|wikivoyage|wikiversity|wikiquote|wiktionary|wikinews)\.org\//)) {
          host = substr($0, RSTART + 16, RLENGTH - 17)
          split(host, part, ".")
          source = part[2] ";" part[1]
        } else if ($0 ~ /"url": "https:\/\/(upload|commons)\.wikimedia\.org\//) source = "commons;-"
        else if ($0 ~ /"url": "/) source = "web;-"
        else if ($0 ~ /"kind": "document"/) source = "file;-"
        else next
        urls[key SUBSEP source]++
        sum[key SUBSEP source] += pages
      } END {
        for (item in urls) {
          split(item, part, SUBSEP)
          if (part[1] in done) { entry = done[part[1]] ";" part[2]; count[entry] += urls[item]; total[entry] += sum[item] }
        }
        for (entry in count) print entry ";" count[entry] ";" total[entry]
      }' \
    | sort
fi
echo "END-SOURCES"

echo "BEGIN-BOOKS"
if [ -d "${GENERATIONS_DIR:-$HOME/generations}" ] && command -v python3 > /dev/null; then
  GENERATIONS_DIR="${GENERATIONS_DIR:-$HOME/generations}" python3 -c '
import glob, hashlib, json, os, re
from datetime import datetime

directory = os.environ["GENERATIONS_DIR"]
MARGINS = {"margin_top_mm": 18, "margin_bottom_mm": 18, "margin_inside_mm": 18, "margin_outside_mm": 16}


def features(request):
    project = request["projects"][0]
    chapters = project.get("chapters") or []
    documents = project.get("uploaded_documents") or []
    checks = [
        ("cover_image", project.get("cover_image")),
        ("back_image", project.get("back_image")),
        ("cover_color", project.get("cover_color")),
        ("back_color", project.get("back_color")),
        ("cover_font", project.get("cover_font", "serif") != "serif"),
        ("no_cover_logo", project.get("cover_logo") is False),
        ("back_logo", project.get("back_logo")),
        ("subtitle", project.get("book_subtitle")),
        ("author", project.get("book_author")),
        ("introduction", project.get("introduction")),
        ("conclusion", project.get("conclusion")),
        ("chapters", chapters),
        ("chapter_description", any(chapter.get("description") for chapter in chapters)),
        ("subchapters", any((chapter.get("level") or 1) > 1 for chapter in chapters)),
        ("no_toc", project.get("table_of_contents") is False),
        ("toc_end", project.get("table_of_contents") is not False and project.get("toc_position", "start") != "start"),
        ("no_page_numbers", project.get("page_numbers") is False),
        ("landscape", project.get("orientation") == "landscape"),
        ("custom_format", project.get("page_format") == "custom"),
        ("margins", any(project.get(name, value) != value for name, value in MARGINS.items())),
        ("binding", (project.get("margin_binding_mm") or 0) > 0),
        ("volumes", project.get("volume_count")),
        ("documents", documents),
        ("document_url", any(document.get("url") for document in documents)),
        ("exploration", project.get("discovered_articles")),
    ]
    return "+".join(name for name, used in checks if used) or "none"


known, digests = {}, {}
for path in sorted(glob.glob(os.path.join(directory, "????-??-??.requests.jsonl"))):
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                entry = json.loads(line)
                known[entry["uid"]] = features(entry["request"])
                book = {key: value for key, value in entry["request"]["projects"][0].items() if key not in ("id", "created_at", "updated_at")}
                digests[entry["uid"]] = hashlib.sha256(json.dumps(book, sort_keys=True).encode("utf-8")).digest()
            except (ValueError, KeyError, IndexError, TypeError, AttributeError):
                pass

books, current, starts = {}, {}, {}
for path in sorted(glob.glob(os.path.join(directory, "????-??-??.jsonl"))):
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                event = json.loads(line)
                pod, generation = event["pod"], int(event["generation"])
            except (ValueError, KeyError, TypeError):
                continue
            if not re.fullmatch(r"wikipedia2book-[A-Za-z0-9-]+", str(pod)) or not re.fullmatch(r"[0-9T:+-]+", str(event.get("at", ""))):
                continue
            run = str(event.get("run") or "")
            key = (pod, run, generation)
            book = current.setdefault(key, {"articles": 0, "documents": 0})
            meta = event.get("meta")
            if isinstance(meta, dict) and run:
                try:
                    starts[(pod, run, generation)] = datetime.fromisoformat(str(event["at"]))
                except ValueError:
                    pass
            if isinstance(meta, dict):
                book["format"] = meta.get("page_format")
                book["orientation"] = meta.get("orientation")
                book["chapters"] = meta.get("chapters")
            elif event.get("stage") == "download" and event.get("kind") in ("article", "document"):
                book["articles" if event["kind"] == "article" else "documents"] += 1
            elif event.get("stage") == "merge_parts":
                book["pages"] = event.get("pages")
            elif "status" in event:
                current.pop(key, None)
                if event["status"] == "done" and isinstance(book.get("pages"), int):
                    at = str(event["at"])
                    uid = f"{run}-{generation}" if re.fullmatch(r"[A-Za-z0-9]+", run) else at[:19].replace(":", "") + f"-{generation}"
                    page_format = book.get("format") if isinstance(book.get("format"), str) and re.fullmatch(r"[A-Za-z0-9]{1,10}", book["format"]) else "-"
                    orientation = book.get("orientation") if book.get("orientation") in ("portrait", "landscape") else "-"
                    chapters = book.get("chapters") if isinstance(book.get("chapters"), int) else "-"
                    twin = "-"
                    previous = f"{run}-{generation - 1}"
                    if run and uid in digests and digests.get(previous) == digests[uid] and (pod, run, generation - 1) in starts and (pod, run, generation) in starts:
                        twin = max(0, round((starts[(pod, run, generation)] - starts[(pod, run, generation - 1)]).total_seconds()))
                    books[uid] = ";".join(str(value) for value in (pod, at[:13], uid, book["pages"], book["articles"], book["documents"], chapters, page_format, orientation, known.get(uid, "?"), twin))
for line in sorted(books.values()):
    print(line)
'
fi
echo "END-BOOKS"
