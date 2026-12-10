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
        if (!match($0, /"url": "https:\/\/[a-z0-9-]+\.(wikipedia|wikisource|wikibooks|wikivoyage|wikiversity|wikiquote|wiktionary|wikinews)\.org\//)) next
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
