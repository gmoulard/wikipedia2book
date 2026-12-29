# Wikipedia2Book

<table><tr><td>
<a href="https://wikipedia2book.toolforge.org/"><img src="https://gmoulard.github.io/wikipedia2book/static/Wikipedia2bookLogo.png" alt="Wikipedia2Book logo"></a>
</td><td><a href="https://wikipedia2book.toolforge.org/"><strong>Wikipedia2Book</strong></a> is a web application that allows you to compile a book in a printable PDF format.
Users can select a Wikipedia book or specific articles, explore related links, organize content into chapters and volumes, and configure the layout before exporting the final PDF file.
Available for: Wikipedia, Wikisource, Wikibooks, Wikivoyage, Wikiversity, Wikiquote, Wiktionary, and Wikinews.
</td></tr></table>

## Features

Assemble the official PDFs of Wikipedia (and other Wikimedia projects) pages into a single printable book.

* A single input field takes an article URL, a Wikipedia "book" page or a plain title; the page type is detected automatically, and the full content is only downloaded at generation time.
* Import the articles of a Wikipedia "book" page in their original order.
* Pages from Wikisource, Wikibooks, Wikivoyage, Wikiversity, Wikiquote, Wiktionary and Wikinews are accepted by URL or interwiki prefix (`b:Title`, `voy:fr:Title`), using each project's official PDF.
* Explore internal links with a configurable depth and number of articles; discovered articles are never added automatically, you pick the ones to keep.
* Organize articles into chapters and volumes with drag and drop.
* Add your own images or PDF files alongside the articles.
* Customize the title, author, table of contents, page format and cover image.
* Generate the book with navigation bookmarks, continuous page numbering and a table of contents.
* Interface in 20 languages: French, English, Spanish, Portuguese, Italian, German, Dutch, Turkish, Chinese, Japanese, Arabic, Persian, Russian, Polish, Indonesian, Czech, Korean, Vietnamese, Ukrainian and Hungarian (right-to-left for Arabic and Persian). The headings the app adds to the PDF (table of contents, chapters, conclusion, license, bookmarks…) follow the interface language.

* Use it from an AI assistant such as Claude, through the MCP server ([guide](docs/mcp.en.md)).

## Paper

- [Diff de 2026](https://diff.wikimedia.org/2026/12/16/wikipedia2book-compile-a-book-into-a-printable-pdf/)


## Architecture

- Python and FastAPI for the backend.
- HTML, CSS and JavaScript for the web interface (single page, no framework).
- Official MediaWiki API for search and exploration; official PDF endpoint to fetch full articles at export time.
- JSON exchanged with the API, with no server-side persistence.
- WeasyPrint for the cover, chapter pages, license page (CC BY-SA 4.0, with article sources) and conclusion; pypdf to recompose pages to the book format; PyMuPDF to assemble the book on temporary disk in batches, so that large books do not run out of memory, and to add bookmarks, links and page numbers; reportlab for converting imported images to PDF.
- Docker for deployment.

## Documentation 

- [documentation](https://gmoulard.github.io/wikipedia2book/) on site GitHub Pages

## Deployment

### Production deployment
- [web app](https://wikipedia2book.toolforge.org) - exemple  [PDF](https://wikipedia2book.toolforge.org/api/pdf/from-json?url=https%3A%2F%2Fgmoulard.github.io%2Fwikipedia2book%2Fstatic%2FWrecks-of-Saint-Pierre-harbor.json
) / [website](https://wikipedia2book.toolforge.org/?json=https://gmoulard.github.io/wikipedia2book/static/Wrecks-of-Saint-Pierre-harbor.json)
- Book *La cuisine antillaise*: [PDF](https://wikipedia2book.toolforge.org/api/pdf/from-json?url=https%3A%2F%2Fgmoulard.github.io%2Fwikipedia2book%2Fbooks%2FLa-cuisine-antillaise.json) / [website](https://wikipedia2book.toolforge.org/app?json=https%3A%2F%2Fgmoulard.github.io%2Fwikipedia2book%2Fbooks%2FLa-cuisine-antillaise.json)
- Book *Les champignons de France*: [PDF](https://wikipedia2book.toolforge.org/api/pdf/from-json?url=https%3A%2F%2Fgmoulard.github.io%2Fwikipedia2book%2Fbooks%2FLes-champignons-de-France.json) / [website](https://wikipedia2book.toolforge.org/app?json=https%3A%2F%2Fgmoulard.github.io%2Fwikipedia2book%2Fbooks%2FLes-champignons-de-France.json)
- [API](https://wikipedia2book.toolforge.org/docs)
- [Toolforge usage](https://gmoulard.github.io/wikipedia2book/stats.html)

### How to contribute?

There are several ways to help, depending on the size of your contribution.

**✏️ Small corrections — Open an Issue**

Found a typo, an awkward expression or an incorrect translation?

Simply [open a GitHub Issue](https://github.com/gmoulard/wikipedia2book/issues/new) with:
- The language concerned.
- The original translation.
- Your suggested correction.
- A short explanation (optional).

No GitHub development skills required!

**🐞 Bug — Report a problem**

[Open a bug report](https://github.com/gmoulard/wikipedia2book/issues/new?template=bug.yml) (form in French and English): platform, severity, version (shown in the page footer), the book JSON file and a description with a screenshot.

**🔧 Several corrections — Submit a Pull Request**

If you have identified several improvements, you can directly modify `app/static/i18n.js` and submit a Pull Request.

## Repository structure

```
wikipedia2book/
├── app/                         # FastAPI application (stateless server)
│   ├── main.py                  # API endpoints and PDF assembly (progress streamed as NDJSON)
│   ├── models.py                # Pydantic models: the whole book state (Project, Article, UploadedDocument)
│   ├── wikipedia_api.py         # Single MediaWiki client: search, links, book pages, official PDFs
│   ├── admin.py                 # Administration page: Wikimedia sign-in of administrators
│   ├── explorer.py              # Breadth-first exploration of internal links
│   ├── json_source.py           # Downloads a JSON book from a URL for /api/pdf/from-json
│   ├── book_link.py             # A whole book in a link, for /api/pdf/link and /api/pdf/from-link
│   ├── mcp_server.py            # MCP server for AI assistants, at /mcp
│   ├── book_builder.py          # HTML for cover, table of contents, chapters, license and conclusion
│   ├── pdf_generator.py         # WeasyPrint rendering, page fitting, page numbers, image import
│   ├── isolation.py             # Runs the book assembly in a separate process (memory given back after each book)
│   ├── resource_gate.py           # Makes each generation stage wait while the server lacks memory or disk space
│   ├── request_limits.py        # Abuse protection: request size, generations per client, send timeout, alerts
│   └── static/                  # Single-page web interface (no framework)
│       ├── index.html           # Application, served at /app
│       ├── home.html, faq.html, home.css, home.js   # Home page (/) and FAQ (/faq), 20 languages
│       ├── manifest.webmanifest, sw.js, icon-*.png   # Installable app (PWA): a link to the site, served at /sw.js, no offline cache
│       ├── app.js               # Front-end logic
│       ├── i18n.js              # Interface translations (20 languages)
│       ├── admin.html, admin.js, admin.css   # Administration page (/admin)
│       ├── styles.css
│       ├── Wikipedia2bookLogo.png
│       ├── WikipediaLogo.png  # Wikipedia logo from Commons (CC BY-SA 3.0, Wikimedia trademark), optional on the cover and last page
│       └── testPerformanceReference.json   (reference book of the benchmark)
├── scripts/
│   ├── docker-build.sh          # Docker build with git commit/date/author injected
│   ├── toolforge-deploy.sh      # Deployment script run in the Toolforge tool account
│   ├── toolviews_stats.py       # Daily Toolviews usage statistics (not part of the app)
│   ├── toolforge-hourly.sh, toolforge_hourly.py  # Hits per hour from the Toolforge webservice logs
│   ├── update-stats.sh          # Statistics update run by GitHub Actions (daily and before each deployment)
│   ├── toolviews_chart.py       # Usage charts page for GitHub Pages
│   ├── benchmark.py, benchmark/     # Benchmark run before each production release
│   ├── benchmark_table.py       # Builds the benchmark results table of the specifications from docs/benchmark-results.csv
│   └── limit_check.py           # Limit test: largest book a deployment can generate (section 1.12 of the technical specification)
├── tests/                       # unittest suite (no network, WeasyPrint stubbed when missing)
├── .github/workflows/           # Toolforge deployment, Toolviews stats, GitHub Pages, tag check, benchmark, security, Android app, iOS app
├── android/twa-manifest.json    # Bubblewrap configuration of the Play Store Android app (Trusted Web Activity)
├── ios/                         # App Store iOS app (Swift web view, XcodeGen project.yml, built and uploaded by the "iOS app" workflow)
├── .github/ISSUE_TEMPLATE/bug.yml  # Bug report form (platform, severity, version, book JSON, screenshot)
├── Dockerfile                   # Docker image (your own container)
├── Procfile, Aptfile, .python-version, toolforge-fonts.conf  # Toolforge buildpacks
├── toolinfo.json                # Toolhub metadata
├── CITATION.cff                 # Citation metadata
├── codemeta.json                # CodeMeta software metadata
├── requirements.txt             # Python dependencies
├── .claude/skills/              # Git submodule (gmoulard/claude_skills): generic Claude Code procedures code-style, spec-sync, debug-frontend, release, deploy-production
├── docs/                        # Documentation site (GitHub Pages source)
│   ├── books/                   # Example books saved as JSON (open them with "Load" in the application)
│   ├── FunctionalSpec.fr.md, FunctionalSpec.en.md  # Functional specification (French original, English translation)
│   ├── TechnicalSpec.fr.md, TechnicalSpec.en.md    # Technical specification
│   ├── CHANGELOG.md             # Version history
│   ├── _config.yml              # Just the Docs theme for the site
│   ├── benchmark-results.csv    # Every benchmark measurement, for analysis
│   ├── toolviews.csv, toolforge_hourly.csv, toolforge_generations.csv, toolforge_languages.csv, toolforge_interfaces.csv, toolforge_sources.csv, toolforge_books.csv, toolforge_mcp.csv, stats.md  # Usage statistics and their charts (generated)
│   ├── comparison-mediawiki2latex.md  # Comparison with mediawiki2latex
│   ├── comparison-ws-export.md  # Comparison with WS Export
│   ├── mcp.<lang>.md            # Guide of the MCP server in the 20 interface languages, opened by the home page button (English is the reference)
│   ├── privacy.md               # Privacy policy (website, Android and iOS apps)
│   ├── play-store.md            # Google Play listing texts and questionnaire answers
│   ├── app-store.md             # App Store listing texts and questionnaire answers
│   ├── helpSearch.<lang>.md  # User guide for the source field in the 20 interface languages (French is the reference)
│   ├── tests-manuels.md  # Manual tests of the source field, browser and API
│   ├── testLimitetoolforge.md   # Limit test results on Toolforge, by version
│   └── _includes/head_custom.html  # Mermaid rendering, statistics chart and language selector on the site
├── CODE_OF_CONDUCT.md
└── LICENSE                      # GNU AGPL v3.0
```

## Project status

The repository contains the FastAPI backend and the matching web interface. It lets you build the book in browser memory, search for or add references without downloading the full content, explore Wikipedia links, control the selection, organize chapters and set up the cover. At generation time, the full PDFs of the selected articles are fetched from Wikipedia and merged in memory. The server stores neither the book nor the PDFs: the user explicitly imports and downloads a JSON file from the interface.

## Running the application

With Python 3.12 and the system dependencies required by WeasyPrint installed:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The web interface is available at `http://localhost:8000` and the interactive API documentation at `http://localhost:8000/docs`.

The container can be run directly:

```bash
sh scripts/docker-build.sh
docker run --rm -p 8000:8000 wikipedia2book
```

The `scripts/docker-build.sh` script automatically injects the git commit, date and author into the image via `--build-arg`, so the footer displays the correct version.

The application is then reachable at `http://localhost:8000`.

## Administration page

`/admin` shows the state, usage and performance of the service (memory, generations in progress, requests per hour, durations, limits and alerts) to administrators, who sign in with their Wikimedia account (OAuth 2.0, identification only). Details in section 12.2 of the [functional specification](docs/FunctionalSpec.en.md). To enable it on a deployment:

1. Register an OAuth 2.0 application on [Special:OAuthConsumerRegistration](https://meta.wikimedia.org/wiki/Special:OAuthConsumerRegistration/propose/oauth2): "User identity verification only", callback URL `https://<your-host>/admin/callback`. It is approved automatically.
2. Give the server the client ID, the client secret and the callback URL. On Toolforge, the callback is set in the `Procfile`; the two secrets go in the tool's environment:

   ```bash
   toolforge envvars create WIKIPEDIA2BOOK_OAUTH_CLIENT_ID
   ```

   ```bash
   toolforge envvars create WIKIPEDIA2BOOK_OAUTH_CLIENT_SECRET
   ```

   then restart the webservice. Elsewhere, set `WIKIPEDIA2BOOK_OAUTH_CLIENT_ID`, `WIKIPEDIA2BOOK_OAUTH_CLIENT_SECRET` and `WIKIPEDIA2BOOK_OAUTH_CALLBACK` in the container environment.
3. Optionally list the administrators in `WIKIPEDIA2BOOK_ADMINS`: Wikimedia usernames written in UTF-8 hexadecimal, separated by commas (`python -c "print('Example'.encode().hex())"`).
4. To read the monitoring endpoints `GET /api/health/details` and `GET /api/health/generations` from a script, set `WIKIPEDIA2BOOK_MONITOR_TOKEN` (at least 32 characters, `python -c "import secrets; print(secrets.token_urlsafe(32))"`) and send it as `Authorization: Bearer <token>`; without the variable, these endpoints always answer HTTP 401.

## Privacy and sovereignty

Wikipedia2Book does not store your books. They live in your browser, and the server keeps nothing on disk beyond the temporary files of a PDF being generated, deleted as soon as it is finished. Saving a book is up to you, through the JSON export.

For transparency, we should also say what the service does keep so that it can be operated and repaired. To understand load, to diagnose crashes and to protect the service against abuse, it records short-lived, anonymous technical information: hits per hour, the steps, duration, memory use and outcome of recent generations, and the pages per language. It does not record IP addresses. To investigate failures, the request of a recent generation (the book description, without the content of imported files) and the addresses of files you ask the server to download are also kept, in memory and, on Toolforge, on the service's disk for 30 days, and are read by administrators only. Totals without any personal data (hits, generations and pages per language) are published on the statistics page. The [privacy policy](docs/privacy.md) and the technical specification give the details.

We understand that this may not be enough for everyone, and that some organizations, institutions or individuals need to keep full control of their data. That is why the tool is free software (AGPL-3.0) and designed to be easy to run elsewhere: anyone can deploy their own instance in their own sovereign environment, under their own rules, with their own logging policy, and no data ever leaves it. The next section explains how.

## Deploying your own container

Two settings control how heavy a generation can be. They are environment variables, set in the `Dockerfile` (`ENV` line) and read when the server starts:

| Variable | Default in the `Dockerfile` | Meaning |
|---|---|---|
| `WIKIPEDIA2BOOK_ARTICLE_LIMIT` | `300` (also the default when the variable is not set, on every host) | Maximum number of articles per book. Beyond it, the API refuses the book at once (HTTP 413, code `too_many_articles`); the web interface reads the limit from `/api/version` and generates the book in several volumes instead, each under the limit. `0` lifts the limit. |
| `WIKIPEDIA2BOOK_DOWNLOADS` | `2` | Number of article PDFs downloaded from Wikipedia at the same time for a book. |
| `WIKIPEDIA2BOOK_DOCUMENT_MB` | `100` (default, not set in the `Dockerfile`) | Maximum size in MB (1 MB = 1,000,000 bytes) of a PDF or image that the server downloads for a document given by its address, including a "web page" whose site actually sends a PDF or an image. Beyond it, the generation stops with the address. Files imported from the computer stay limited to 15 MB by the interface, background images to 15 MB. A large PDF takes about 25 times its size in memory while it is refitted: set it according to the container memory. |
| `WIKIPEDIA2BOOK_HTML_PAGE_MB` | `15` (default, not set in the `Dockerfile`) | Maximum size in MB of a web page (HTML) given by its address, before its images and style sheets are downloaded. |
| `WIKIPEDIA2BOOK_MEMORY_RATIO` | `0.95` (default, not set in the `Dockerfile`) | Share of the container memory limit that the generations may use. Before each stage (download, refitting, assembly), a generation estimates the memory it needs from the file sizes and waits, showing "Server busy", while the used memory plus the running reserves plus its estimate would exceed this share. `0` disables the check. |
| `WIKIPEDIA2BOOK_GENERATIONS_RATIO` | `0.5` (default, not set in the `Dockerfile`) | Share of the container memory limit reserved by the generations admitted at once (25 MB + 3 times the base64 data of the book each). Further generations wait at the very start, showing "Server busy", before loading anything. `0` disables the check. |
| `MALLOC_ARENA_MAX` | `2` (set in the `Dockerfile` and the Toolforge `Procfile`) | Limits glibc memory arenas so that the server gives freed memory back to the system. |
| `WIKIPEDIA2BOOK_CLIENT_GENERATIONS` | `5` (default) | Simultaneous generations per client (public IP address, and the random token kept by the browser). Beyond it, HTTP 429 with `Retry-After`; the web interface waits and tries again. `0` lifts the limit. |
| `WIKIPEDIA2BOOK_CLIENT_PER_MINUTE` | `20` (default) | Generations started per client and per minute. `0` lifts the limit. |
| `WIKIPEDIA2BOOK_TOTAL_GENERATIONS` | `0` (default; `50` on Toolforge) | Simultaneous generations for the whole server, for hosts that hide visitors' addresses. `0` lifts the limit. |
| `WIKIPEDIA2BOOK_TOTAL_PER_MINUTE` | `0` (default; `200` on Toolforge) | Generations started per minute for the whole server. `0` lifts the limit. |
| `WIKIPEDIA2BOOK_WAITING_GENERATIONS` | `100` (default) | Generations waiting for admission at the same time; further ones get HTTP 429. `0` lifts the limit. |
| `WIKIPEDIA2BOOK_GENERATION_LOG_DIR` | empty (default) | Persistent folder where the generation journal (stages and status, nothing identifying) is also written, one file per UTC day, 30 days kept. Its parent folder must already exist. Empty: nothing is written to disk. |
| `WIKIPEDIA2BOOK_CLIENT_IP_HEADER` | empty (default) | Header holding the visitor's address when the container runs behind a trusted proxy, for example `x-forwarded-for` (its last value is used). Leave it empty without a proxy: a client could write the header itself. |
| `WIKIPEDIA2BOOK_DISK_RATIO` | `0.95` (default, not set in the `Dockerfile`) | Share of the temporary disk that generations may fill. An article download (30 MB reserved) and the book assembly (50 MB + twice the size of the articles) wait, showing "Server busy", while the used disk space plus the running reserves plus their estimate would exceed this share. `0` disables the check. |

Change them in the `Dockerfile` and rebuild the image, or override them when starting the container, without rebuilding:

```bash
docker run --rm -p 8000:8000 -e WIKIPEDIA2BOOK_ARTICLE_LIMIT=100 -e WIKIPEDIA2BOOK_DOWNLOADS=1 wikipedia2book
```

The server refuses to start with an invalid value and says why.

**Number of parallel downloads.** It can only be lowered, to `1`, not raised above `2`: the [Wikimedia robot policy](https://wikitech.wikimedia.org/wiki/Robot_policy) limits the PDF service to a few simultaneous requests, and the server enforces at most 2 downloads and 25 Mbps for the whole process, whatever this setting. Only the Toolforge instance, which the policy exempts, downloads 4 PDFs at a time. Lower it to `1` to make generation gentler on Wikimedia and on a small server, at the cost of a longer download phase.

**Article limit and container memory.** Lifting the limit (`0`) is safe only if the container has enough memory: a book that does not fit makes the platform stop and restart the whole container, which also cuts the generations of every other user. Set the limit from the memory of your container, with margin for several users at once. Measurements with real articles (about 17 pages per article):

| Container memory | Largest book generated | Notes |
|---|---|---|
| 256 MB | under 20 articles | Restart at 20 articles, already very slow at 10 |
| 2 GiB | about 800 articles (14,000 pages, 780 MB of PDF) | Toolforge: failure at 1,000 articles; the official instance limits books to 300 articles (larger ones are generated in volumes) |

Count about 250 MB for the server and the assembly process themselves, plus roughly 2 to 2.5 MB per article at the peak, and keep the limit well below what your container can hold, for example a third to a half: with 2 GiB, that gives a few hundred articles; with 256 MB, nothing is left for a book of any size. To find the real maximum of your deployment, run the limit test against it (it can make the server restart, so not during busy hours):

```bash
python scripts/limit_check.py --base-url https://your-server --search 50
```

It doubles the number of articles until the first failure, then narrows down by bisection. Add `--save-pdf ./tmp` to keep each generated book (`./tmp` is ignored by git). With the monitoring token (`Authorization: Bearer`, see "Administration page"), `GET /api/health/details` shows the memory of the container and its limit, and `GET /api/health/generations` the memory reached at each stage of the last generations (details in section 1 of the [technical specification](docs/TechnicalSpec.en.md)).

**Viewing alerts.** Each time a limit is crossed (request too large, generations per client or for the whole server, full queue, send timeout, MediaWiki API slowed down), the server writes one JSON line containing `"alert"` to its standard output and counts it in `GET /api/health/details` (field `alerts`, count and last time per type). Both are reset when the server restarts (field `started`). No email is sent. `/api/health/details` needs the monitoring token (`WIKIPEDIA2BOOK_MONITOR_TOKEN`, sent as `Authorization: Bearer`); the administration page `/admin` shows the same counters after a Wikimedia sign-in.

| Environment | Counters | Log lines |
|---|---|---|
| Toolforge | `curl -s -H "Authorization: Bearer $WIKIPEDIA2BOOK_MONITOR_TOKEN" https://wikipedia2book.toolforge.org/api/health/details \| jq '.started, .alerts'` | `ssh <login>@login.toolforge.org`, `become wikipedia2book`, then `toolforge webservice logs \| grep '"alert"'` (`-f` to follow) |
| Docker | `curl -s -H "Authorization: Bearer $WIKIPEDIA2BOOK_MONITOR_TOKEN" http://localhost:8000/api/health/details \| jq .alerts` | `docker logs <container> 2>&1 \| grep '"alert"'` (`-f` to follow) |
| Local `uvicorn` | `curl -s -H "Authorization: Bearer $WIKIPEDIA2BOOK_MONITOR_TOKEN" http://localhost:8000/api/health/details` | The terminal running the server |

Toolforge, counters and log lines (log over SSH, in the tool account):

```bash
curl -s -H "Authorization: Bearer $WIKIPEDIA2BOOK_MONITOR_TOKEN" https://wikipedia2book.toolforge.org/api/health/details | jq '.started, .alerts'
curl -s -H "Authorization: Bearer $WIKIPEDIA2BOOK_MONITOR_TOKEN" https://wikipedia2book.toolforge.org/api/health/details | jq -r '.alerts | to_entries[] | "\(.key)  \(.value.count)  \(.value.last)"'
```

```powershell
(Invoke-RestMethod https://wikipedia2book.toolforge.org/api/health/details -Headers @{Authorization = "Bearer $env:WIKIPEDIA2BOOK_MONITOR_TOKEN"}).alerts
```

```bash
ssh <login>@login.toolforge.org
become wikipedia2book
toolforge webservice logs | grep '"alert"'
toolforge webservice logs -f | grep --line-buffered '"alert"'
for pod in $(kubectl get pods -o name | grep '/wikipedia2book-'); do kubectl logs --timestamps "$pod" | grep '"alert"'; done
for pod in $(kubectl get pods -o name | grep '/wikipedia2book-'); do kubectl logs "$pod" | grep -o '"alert": "[a-z_]*"'; done | sort | uniq -c
```

```bash
ssh <login>@login.toolforge.org 'become wikipedia2book toolforge webservice logs' | grep '"alert"'
```

How to read them: section 2 of the [technical specification](docs/TechnicalSpec.en.md).


## Technology stack

<p align="left">
  <!-- Project status, license & archive -->
  <a href="https://github.com/gmoulard/wikipedia2book/actions/workflows/deploy-toolforge.yml"><img src="https://github.com/gmoulard/wikipedia2book/actions/workflows/deploy-toolforge.yml/badge.svg" alt="Deploy to Toolforge"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-blue" alt="License: AGPL-3.0"></a>
  <a href="https://archive.softwareheritage.org/browse/origin/?origin_url=https://github.com/gmoulard/wikipedia2book"><img src="https://archive.softwareheritage.org/badge/origin/https://github.com/gmoulard/wikipedia2book/" alt="SWH Origin"></a>
  <a href="https://archive.softwareheritage.org/swh:1:dir:9c7c016d9603a4b0201ad64535767a353031bd91;origin=https://github.com/gmoulard/wikipedia2book;visit=swh:1:snp:3b1fa78021c1ad7819b82a6f38f200a9f3bfa85e;anchor=swh:1:rev:d0cd2a14a00fb848f2555a9ee62c4147230e6080"><img src="https://archive.softwareheritage.org/badge/swh:1:dir:9c7c016d9603a4b0201ad64535767a353031bd91/" alt="SWH Directory"></a>
  <a href="./CODE_OF_CONDUCT.md"><img src="https://img.shields.io/badge/Code_of_Conduct-MediaWiki-3366cc" alt="Code of Conduct"></a>
  <img src="https://img.shields.io/badge/vibe-coded-blueviolet" alt="Vibe Coded">
</p>

<p align="left">
  <!-- Frontend -->
  <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript"><img src="https://img.shields.io/badge/JavaScript-vanilla-f7df1e?logo=javascript&logoColor=black" alt="JavaScript"></a>
  <a href="https://developer.mozilla.org/en-US/docs/Web/HTML"><img src="https://img.shields.io/badge/HTML5-e34f26?logo=html5&logoColor=white" alt="HTML5"></a>
  <a href="https://developer.mozilla.org/en-US/docs/Web/CSS"><img src="https://img.shields.io/badge/CSS3-1572b6?logo=css3&logoColor=white" alt="CSS3"></a>
  <img src="https://img.shields.io/badge/i18n-20_languages-green" alt="20 interface languages">
</p>

<p align="left">
  <!-- Backend -->
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.12-3776ab?logo=python&logoColor=white" alt="Python 3.12"></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI"></a>
  <a href="https://docs.pydantic.dev/"><img src="https://img.shields.io/badge/Pydantic-e92063?logo=pydantic&logoColor=white" alt="Pydantic"></a>
  <a href="https://www.uvicorn.org/"><img src="https://img.shields.io/badge/Uvicorn-222" alt="Uvicorn"></a>
</p>

<p align="left">
  <!-- PDF & content -->
  <a href="https://weasyprint.org/"><img src="https://img.shields.io/badge/WeasyPrint-HTML_to_PDF-c03a2b" alt="WeasyPrint"></a>
  <a href="https://pypdf.readthedocs.io/"><img src="https://img.shields.io/badge/pypdf-merge-4b8bbe" alt="pypdf"></a>
  <a href="https://www.reportlab.com/"><img src="https://img.shields.io/badge/ReportLab-page_numbers-6d4c41" alt="ReportLab"></a>
  <a href="https://www.mediawiki.org/wiki/API:Main_page"><img src="https://img.shields.io/badge/MediaWiki-API-36c?logo=mediawiki&logoColor=white" alt="MediaWiki API"></a>
  <a href="https://creativecommons.org/licenses/by-sa/4.0/"><img src="https://img.shields.io/badge/content-CC_BY--SA_4.0-lightgrey?logo=creativecommons" alt="Wikipedia content: CC BY-SA 4.0"></a>
</p>

<p align="left">
  <!-- Deployment & tests -->
  <a href="https://wikipedia2book.toolforge.org"><img src="https://img.shields.io/badge/Toolforge-deployed-3366cc?logo=wikimedia-commons&logoColor=white" alt="Toolforge"></a>
  <a href="https://www.docker.com/"><img src="https://img.shields.io/badge/Docker-2496ed?logo=docker&logoColor=white" alt="Docker"></a>
  <a href="https://github.com/gmoulard/wikipedia2book/actions"><img src="https://img.shields.io/badge/GitHub_Actions-CI%2FCD-2088ff?logo=githubactions&logoColor=white" alt="GitHub Actions"></a>
  <a href="https://docs.python.org/3/library/unittest.html"><img src="https://img.shields.io/badge/tests-unittest-0a9edc" alt="unittest"></a>
</p>

## Code of Conduct

The development of this software is covered by a [Code of Conduct](CODE_OF_CONDUCT.md).

## License

Wikipedia2Book is free software, distributed under the [GNU Affero General Public License v3.0](https://www.gnu.org/licenses/agpl-3.0.html) (AGPL-3.0). The full text is in the [LICENSE](LICENSE) file.

In short, you may use, study, modify and redistribute this software, provided that any modified version you distribute is published under the same license with its source code. Because this is the *Affero* GPL, this obligation also applies when a modified version is only offered as a network service: its users must be able to obtain its source code.

This license covers the application's code only. The books it generates are made of Wikipedia content, published under its own license ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)), which is stated on the license page of each generated PDF.

Each source file starts with a short AGPL-3.0 license header.

## Citation

If you use Wikipedia2Book in your work, please cite the archived release on [Software Heritage](https://archive.softwareheritage.org/swh:1:dir:9c7c016d9603a4b0201ad64535767a353031bd91;origin=https://github.com/gmoulard/wikipedia2book;visit=swh:1:snp:3b1fa78021c1ad7819b82a6f38f200a9f3bfa85e;anchor=swh:1:rev:d0cd2a14a00fb848f2555a9ee62c4147230e6080):

```bibtex
@software{moulard_wikipedia2book_2026,
  author  = {Moulard, Guillaume},
  title   = {Wikipedia2Book},
  version = {v1.6.4},
  year    = {2026},
  url     = {https://github.com/gmoulard/wikipedia2book},
  license = {AGPL-3.0-only},
  note    = {SWHID: swh:1:dir:9c7c016d9603a4b0201ad64535767a353031bd91}
}
```

Machine-readable citation metadata is also available in [`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

