#!/usr/bin/env python3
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

import re
import sys
from pathlib import Path

SCOPE = re.compile(r'^  - scope: \{ path: "([^"]+)" \}\n    values: \{ (.*) \}\n', re.M)
FRONT_MATTER = re.compile(r"\A---\n(.*?)^---\n", re.M | re.S)
UNQUOTED_COLON = re.compile(r"""^(\w+): ([^"'\n].*: .*)$""", re.M)


def pairs(values: str) -> dict[str, str]:
    return dict(pair.split(": ", 1) for pair in values.split(", "))


def apply(docs: Path) -> int:
    config = docs / "_config.yml"
    text = config.read_text(encoding="utf-8")
    scopes = SCOPE.findall(text)
    exact = {path: pairs(values) for path, values in scopes if "*" not in path}
    written = 0
    for pattern, values in ((path, pairs(values)) for path, values in scopes if "*" in path):
        for page in sorted(docs.glob(pattern)):
            own = exact.get(page.relative_to(docs).as_posix(), {})
            source = page.read_text(encoding="utf-8")
            found = FRONT_MATTER.match(source)
            front = UNQUOTED_COLON.sub(r"\1: '\2'", found[1]) if found else ""
            added = "".join(
                f"{key}: {value}\n"
                for key, value in values.items()
                if key not in own and not re.search(rf"^{key}:", front, re.M)
            )
            if added:
                body = source[found.end():] if found else source
                page.write_text(f"---\n{front}{added}---\n{body}", encoding="utf-8")
                written += 1
    config.write_text(SCOPE.sub(lambda match: "" if "*" in match[1] else match[0], text), encoding="utf-8")
    return written


if __name__ == "__main__":
    print(f"{apply(Path(sys.argv[1]))} pages translated: front matter written")
