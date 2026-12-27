# Limit test on Toolforge

Maximum size of a book that the Toolforge instance (`https://wikipedia2book.toolforge.org`) can generate, version by version. Procedure, script and precautions: section 1.12 of the [technical specification](TechnicalSpec.en.md).

Settings common to all the measurements: `scripts/limit_check.py`, pages linked from the article *France* in French (existing pages, in alphabetical order), A4 format, page numbering and table of contents, generation from a client computer through `POST /api/pdf/stream`. A failure means that the stream was interrupted during the generation: the server restarted.

## Table of contents

- [Summary](#summary)
- [Version 1.9.5, 1,500 articles in 6 volumes (2026-11-16, 14:27 UTC)](#version-195-1500-articles-in-6-volumes-2026-11-16-1427-utc)
	- [Result](#result)
	- [Generation logs](#generation-logs)
	- [Container memory](#container-memory)
	- [Simultaneous generations](#simultaneous-generations)
- [Version 1.8.9, 1,500 articles (2026-11-16, 11:08 UTC)](#version-189-1500-articles-2026-11-16-1108-utc)
	- [Result](#result-1)
	- [Generation log](#generation-log)
	- [Container memory](#container-memory-1)
	- [Simultaneous generations](#simultaneous-generations-1)
	- [Comparison](#comparison)
- [Version 1.8.9, 1,000 articles (2026-11-16, 09:42 UTC)](#version-189-1000-articles-2026-11-16-0942-utc)
	- [Result](#result-2)
	- [Generation log](#generation-log-1)
	- [Container memory](#container-memory-2)
	- [Simultaneous generations](#simultaneous-generations-2)
	- [Resulting PDF](#resulting-pdf)
	- [Comparison](#comparison-1)
- [Version 1.8.9 (2026-11-16, 08:41 UTC)](#version-189-2026-11-16-0841-utc)
	- [Result](#result-3)
	- [Generation log](#generation-log-2)
	- [Container memory](#container-memory-3)
	- [Simultaneous generations](#simultaneous-generations-3)
	- [Comparison with 1.8.6](#comparison-with-186)
- [Version 1.8.6 (2026-11-16, 04:35 UTC)](#version-186-2026-11-16-0435-utc)
- [Local measurements of the assembly (2026-11-16)](#local-measurements-of-the-assembly-2026-11-16)
	- [PyMuPDF instead of qpdf (2026-11-16)](#pymupdf-instead-of-qpdf-2026-11-16)
- [Version 1.8.5 (2026-11-15, 22:58 UTC)](#version-185-2026-11-15-2258-utc)
- [Version 1.8.3 (2026-11-15, 22:17 UTC)](#version-183-2026-11-15-2217-utc)
- [Version 1.8.2 (2026-11-15, 21:52 UTC)](#version-182-2026-11-15-2152-utc)
- [Version 1.8.0 (2026-11-15, 21:12 UTC)](#version-180-2026-11-15-2112-utc)
- [Version 1.7.10 (2026-11-15)](#version-1710-2026-11-15)
- [Version 1.7.9 (2026-11-15)](#version-179-2026-11-15)
- [Version 1.7.7 (2026-11-15)](#version-177-2026-11-15)
- [Version 1.7.5 (2026-11-15)](#version-175-2026-11-15)

## Summary

| Version | Limit found                               | First failed step                               |
|---------|-------------------------------------------|-------------------------------------------------|
| 1.7.5   | 100 articles                              | 150                                             |
| 1.7.7   | 200 articles                              | 300                                             |
| 1.7.9   | not measured below 300                    | 300                                             |
| 1.7.10  | 100 articles                              | 150                                             |
| 1.8.0   | 100 articles                              | 150                                             |
| 1.8.2   | 100 articles                              | 150                                             |
| 1.8.3   | 150 articles                              | 200                                             |
| 1.8.5   | at least 150 articles                     | test stopped before 200                         |
| 1.8.6   | 800 articles                              | 1,000 (error without a restart)                 |
| 1.8.9   | 1,000 articles                            | 1,500 (restart during the page numbering)       |
| 1.9.5   | deliberate limit of 300 articles per book | none: 1,500 articles passed in 6 volumes of 250 |

## Version 1.9.5, 1,500 articles in 6 volumes (2026-11-16, 14:27 UTC)

The same 1,500 articles as the failed step of 1.8.9, this time in volumes. Since 1.9.5, Toolforge refuses any book of more than 300 articles (`WIKIPEDIA2BOOK_ARTICLE_LIMIT=300`, HTTP 413 `too_many_articles`): 3 manual volumes of 500 articles would each be cut in two again by the interface (`planVolumes`), that is 6 generations of 250 articles. The test runs them one after the other (articles 1 to 250, 251 to 500, etc.), without the "Volume N" title or the distribution of the introduction and the conclusion done by `volumeProject`: only the split is the same. PDFs kept in `./tmp/volumes-1500-v<N>.pdf` (ignored by git). Server started at 12:24:33 UTC, no restart during the test.

### Result

| Volume    | Articles (first to last)                         | Pages      | PDF size       | Wikipedia     | Application | Transfer    | Total         | Result       |
|-----------|--------------------------------------------------|------------|----------------|---------------|-------------|-------------|---------------|--------------|
| 1         | *.eu* to *Aéroport de Paris-Charles-de-Gaulle*   | 4,344      | 247.2 MB       | 285.9 s       | 80.4 s      | 69.3 s      | 435.6 s       | passed       |
| 2         | *Aéroport de Paris-Orly* to *Clermont-Ferrand*   | 4,974      | 292.9 MB       | 298.3 s       | 102.7 s     | 72.1 s      | 473.1 s       | passed       |
| 3         | *Climat de la France* to *Délinquance en France* | 3,769      | 190.8 MB       | 258.5 s       | 65.4 s      | 46.1 s      | 369.9 s       | passed       |
| 4         | *Délocalisation* to *Georges Clemenceau*         | 4,360      | 219.8 MB       | 276.5 s       | 81.7 s      | 44.9 s      | 403.1 s       | passed       |
| 5         | *Georges Didi-Huberman* to *Illettrisme*         | 5,553      | 278.0 MB       | 315.4 s       | 98.3 s      | 53.7 s      | 467.3 s       | passed       |
| 6         | *Immigration* to *Liechtenstein*                 | 5,072      | 238.3 MB       | 293.6 s       | 98.4 s      | 51.2 s      | 443.3 s       | passed       |
| **total** | **1,500**                                        | **28,072** | **1,467.0 MB** | **1,728.2 s** | **526.9 s** | **337.3 s** | **2,592.3 s** | **6 passed** |

From 14:27:59 to 15:11:41 UTC: 43 min 42 s for the 1,500 articles, against a failure after 58 minutes for the book in one piece in 1.8.9.

### Generation logs

Generations no. 12, 15 and 18 to 21 (`GET /api/health/generations`), in MB:

| Volume | Generation | Article pages | Downloads | Assembly (peak) | Server (peak) | Container (log peak) | Page numbering |
|--------|------------|---------------|-----------|-----------------|---------------|----------------------|----------------|
| 1      | 12         | 4,334         | 285.0 s   | 482             | 297           | 1,275                | 42.4 s         |
| 2      | 15         | 4,964         | 297.4 s   | 546             | 318           | 1,450                | 57.1 s         |
| 3      | 18         | 3,759         | 257.6 s   | 476             | 329           | 1,190                | 34.5 s         |
| 4      | 19         | 4,347         | 275.6 s   | 485             | 363           | 1,291                | 43.0 s         |
| 5      | 20         | 5,511         | 314.4 s   | 517             | 364           | 1,438                | 51.1 s         |
| 6      | 21         | 5,062         | 292.8 s   | 584             | 385           | 1,449                | 54.7 s         |

The assembly process stays under 600 MB (1.5 GB at 1,000 articles in one piece), and the page numbering takes less than one minute per volume (628 s for 17,518 pages in one piece).

### Container memory

254 readings of `GET /api/health/details`, from 14:27:55 to 15:11:52 UTC:

| Time (UTC) | Generations | Container | Server | Files | Phase               |
|------------|-------------|-----------|--------|-------|---------------------|
| 14:27:55   | 0           | 250       | 177    | 0     | before the test     |
| 14:32:15   | 1           | 584       | 285    | 220   | volume 1, downloads |
| 14:41:00   | 1           | 818       | 318    | 278   | volume 2, end       |
| 14:49:40   | 1           | 404       | 329    | 3     | start of volume 4   |
| 15:02:41   | 1           | 1,034     | 364    | 263   | volume 5, assembly  |
| 15:11:21   | 1           | 927       | 385    | 453   | volume 6, end       |
| 15:12:02   | 0           | 458       | 385    | 0     | after the test      |

- Peak container memory: 1,185 MB (58%), never at 100%; peak temporary files: 557 MB; peak server memory: 385 MB, which rises by about 35 MB per volume without going back down (177 MB before, 385 MB after).

### Simultaneous generations

One generation in progress in 243 readings, two in 2 (14:35:02 and 14:40:40 UTC), none in 10. Four small user books were generated during the test (generations no. 13, 14, 16 and 17: 3, 5, 5 and 1 articles, from 4 to 14 s), with no visible disturbance.

**Conclusion**: 1,500 articles pass without difficulty in 6 volumes of 250: 28,072 pages, 1.47 GB of PDF, 44 minutes, container at 58% at most. The split into volumes that the limit of 300 articles imposes removes the memory problem of the page numbering, and the whole is faster than the book in one piece. Only point to watch: the server memory, which increases from one volume to the next.

## Version 1.8.9, 1,500 articles (2026-11-16, 11:08 UTC)

Third step on 1.8.9, started after the 1,000 article step to get close to the limit, with `--save-pdf ./tmp`. Same server, still the one started at 08:40:01 UTC; three small user books (22, 18 and 80 articles) were generated between 10:53 and 10:59 UTC, before this step.

### Result

| Articles | Pages | PDF size | Wikipedia | Application | Transfer | Total     | Result                                                                   |
|----------|-------|----------|-----------|-------------|----------|-----------|--------------------------------------------------------------------------|
| 1,500    | -     | -        | -         | -           | -        | 3,481.0 s | failed: `GenerationError: flux interrompu avant la fin de la génération` |

The server restarted at 12:06:15 UTC (new start time in `GET /api/health/details`), 3,481 s after the beginning, during the page numbering. The generation log, kept in memory, is lost at the restart: the stages below come from the last reading before it (12:06:00 UTC), where generation no. 10 was still `running`. No PDF was received.

### Generation log

Generation no. 10, started at 11:08:14 UTC, in MB, same columns as for 1,000 articles:

| Elapsed time | Stage               | Process  | Assembly (peak) | Server | Container | Detail                                                                    |
|--------------|---------------------|----------|-----------------|--------|-----------|---------------------------------------------------------------------------|
| 0.0 s        | `start`             | server   | -               | 346    | 412       | 1,500 articles, A4 portrait, page numbering and table of contents, French |
| 1,713.4 s    | `downloads_done`    | server   | -               | 403    | 2,048     | 27,976 article pages                                                      |
| 1,713.5 s    | `assembly_start`    | assembly | 90              | 403    | 2,048     |                                                                           |
| 1,713.6 s    | `render_cover`      | assembly | 101             | 403    | 2,048     |                                                                           |
| 1,718.7 s    | `render_toc_count`  | assembly | 119             | 403    | 2,048     | 15 blocks, 45 table of contents pages                                     |
| 1,726.4 s    | `render_toc`        | assembly | 125             | 403    | 2,048     | 15 blocks                                                                 |
| 1,728.2 s    | `render_chapters`   | assembly | 127             | 403    | 2,048     | no chapter                                                                |
| 1,792.9 s    | `render_license`    | assembly | 178             | 403    | 2,048     | 15 blocks                                                                 |
| 2,436.9 s    | `merge_parts`       | assembly | 382 (433)       | 403    | 1,993     | 1,531 parts, 28,178 pages                                                 |
| 2,437.0 s    | `merge_reopen`      | assembly | 382 (433)       | 403    | 2,001     |                                                                           |
| 2,646.1 s    | `outline_and_links` | assembly | 520             | 403    | 2,048     |                                                                           |
| 3,481 s      | restart             |          |                 |        |           | `stamp_page_numbers` never reached                                        |

Duration of each stage of the assembly: generated pages 79 s; merge of the 1,531 parts 644 s; bookmarks and links 209 s; page numbering of the 28,178 pages interrupted after 835 s (628 s for the 17,518 pages of the 1,000 step).

### Container memory

347 readings of `GET /api/health/details`, from 11:08:06 to 12:08:10 UTC:

| Time (UTC) | Generations | Container | Server | Files | Phase                                           |
|------------|-------------|-----------|--------|-------|-------------------------------------------------|
| 11:08:06   | 0           | 412       | 346    | 0     | before the step                                 |
| 11:16:48   | 1           | 905       | 335    | 483   | downloads                                       |
| 11:25:36   | 1           | 1,387     | 356    | 926   | downloads                                       |
| 11:34:24   | 1           | 1,935     | 403    | 1,410 | downloads                                       |
| 11:38:43   | 1           | 2,048     | 403    | 1,728 | end of the downloads                            |
| 11:47:20   | 1           | 2,048     | 403    | 2,858 | merge                                           |
| 11:51:38   | 1           | 2,048     | 403    | 1,397 | merge finished, parts deleted                   |
| 12:06:06   | 1           | 2,048     | 403    | 1,397 | page numbering, last reading before the restart |
| 12:06:17   | 0           | 105       | 126    | 0     | server restarted at 12:06:15                    |

- Container at 100% in 165 readings, from 11:36:41 to 12:06:06 UTC (30 minutes), against 14 minutes at 1,000 articles: from the end of the downloads, then during the whole merge and page numbering.
- Peak temporary files: 2,922 MB; peak server memory: 403 MB. The temporary folder was deleted with the process.

### Simultaneous generations

Only one generation in progress in 334 readings, none in 13 (before the beginning and after the restart): the step was alone on the server, the failure does not come from another generation.

### Comparison

| Stage (assembly, MB) | 900 (1.8.9)   | 1,000 (1.8.9)  | 1,500 (1.8.9)         |
|----------------------|---------------|----------------|-----------------------|
| article pages        | 15,540        | 17,403         | 27,976                |
| merge of the parts   | 325           | 321 (peak 389) | 382 (peak 433), 644 s |
| bookmarks and links  | 358           | 384            | 520, 209 s            |
| page numbering       | 1,390 (565 s) | 1,504 (628 s)  | restart after 835 s   |
| container peak       | 2,048         | 2,048          | 2,048                 |
| client-side total    | 3,608.6 s     | 4,153.3 s      | failed at 3,481.0 s   |

**Conclusion**: 1,500 articles do not pass on Toolforge in 1.8.9. At the rate measured at 1,000 articles (about 0.086 MB per page for the page numbering), the 28,178 pages would require nearly 2.4 GB for the assembly process alone, beyond the 2 GB of the container: the server is stopped during `stamp_page_numbers`. The real limit is between 1,000 (passed) and 1,500 articles; it is the page numbering that sets it, not the downloads or the merge.

## Version 1.8.9, 1,000 articles (2026-11-16, 09:42 UTC)

Second step on 1.8.9, started as soon as the 900 article step ended, with `--save-pdf ./tmp` (the received PDF is kept in `./tmp/limite-1000-articles.pdf`, ignored by git). Same server, still the one started at 08:40:01 UTC. The first 1,000 links of the article *France* contain the two titles with the same key, "France Info" (no. 900) and "France info" (no. 907): this step puts the 1.8.9 fix to the test.

### Result

| Articles | Pages  | PDF size | Wikipedia | Application | Transfer  | Total     | Result |
|----------|--------|----------|-----------|-------------|-----------|-----------|--------|
| 1,000    | 17,518 | 949.2 MB | 1,104.6 s | 986.9 s     | 2,061.8 s | 4,153.3 s | passed |

No server restart: 403 readings of `GET /api/health/details`, from 09:42:24 to 10:52:06 UTC, without an interruption of more than 30 s, all with the start time 08:40:01 UTC. **The fix for the duplicate parts works**: the merge of the 1,021 parts passes without `FileNotFoundError`, unlike in 1.8.6.

### Generation log

Generation no. 6 (`GET /api/health/generations`), in MB, same columns as for 900 articles:

| Elapsed time | Stage                | Process  | Assembly (peak) | Server | Container | Detail                                                                    |
|--------------|----------------------|----------|-----------------|--------|-----------|---------------------------------------------------------------------------|
| 0.0 s        | `start`              | server   | -               | 304    | 373       | 1,000 articles, A4 portrait, page numbering and table of contents, French |
| 1,103.5 s    | `downloads_done`     | server   | -               | 346    | 1,436     | 17,403 article pages                                                      |
| 1,103.6 s    | `assembly_start`     | assembly | 89              | 346    | 1,447     |                                                                           |
| 1,103.7 s    | `render_cover`       | assembly | 102             | 346    | 1,459     |                                                                           |
| 1,107.2 s    | `render_toc_count`   | assembly | 119 (120)       | 346    | 1,504     | 10 blocks, 30 table of contents pages                                     |
| 1,112.3 s    | `render_toc`         | assembly | 123 (124)       | 346    | 1,508     | 10 blocks                                                                 |
| 1,113.4 s    | `render_chapters`    | assembly | 125             | 346    | 1,510     | no chapter                                                                |
| 1,155.9 s    | `render_license`     | assembly | 174             | 346    | 1,559     | 10 blocks                                                                 |
| 1,388.9 s    | `merge_parts`        | assembly | 321 (389)       | 346    | 1,610     | 1,021 parts, 17,518 pages                                                 |
| 1,389.0 s    | `merge_reopen`       | assembly | 321 (389)       | 346    | 1,609     |                                                                           |
| 1,444.1 s    | `outline_and_links`  | assembly | 384 (389)       | 346    | 1,673     |                                                                           |
| 2,071.7 s    | `stamp_page_numbers` | assembly | 1,504           | 346    | 2,048     |                                                                           |
| 2,089.2 s    | `save`               | assembly | 1,530           | 346    | 2,048     | 949,212,479 bytes                                                         |
| 4,149.7 s    | end (`done`)         |          |                 |        |           | server-side duration                                                      |

Duration of each stage of the assembly: generated pages 52 s; merge of the 1,021 parts 233 s; bookmarks and links 55 s; **page numbering of the 17,518 pages 628 s**; writing 18 s.

### Container memory

| Time (UTC) | Generations | Container | Server | Files | Phase                                           |
|------------|-------------|-----------|--------|-------|-------------------------------------------------|
| 09:42:24   | 0           | 373       | 304    | 0     | before the step (cache of the 900 article book) |
| 09:50:04   | 1           | 851       | 328    | 437   | downloads                                       |
| 10:00:02   | 1           | 1,387     | 340    | 943   | downloads                                       |
| 10:03:09   | 1           | 2,048     | 346    | 1,453 | end of the downloads, merge                     |
| 10:05:02   | 1           | 2,048     | 346    | 1,808 | merge                                           |
| 10:07:07   | 1           | 1,836     | 346    | 904   | merge finished, parts deleted                   |
| 10:15:06   | 1           | 2,048     | 346    | 904   | page numbering                                  |
| 10:20:06   | 1           | 652       | 346    | 1,809 | PDF written, assembly process ended, sending    |
| 10:35:07   | 1           | 1,052     | 346    | 1,809 | sending                                         |
| 10:50:02   | 1           | 1,419     | 347    | 1,809 | end of the sending                              |

- Container at 100% in 65 readings, from 10:02:59 to 10:17:20 UTC (merge then page numbering, 14 minutes), without being stopped.
- Peak temporary files: 1,873 MB; peak server memory: 357 MB.

### Simultaneous generations

Only one generation in progress in 399 readings, none in 4: no other book was generated during this step, at most 1 generation at a time.

### Resulting PDF

Checked with PyMuPDF on `./tmp/limite-1000-articles.pdf`: 17,518 pages, last page number "17518"; 1,003 bookmarks (book, table of contents, 1,000 articles, license); "France Info" on page 15,572 and "France info" on page 15,729; 4,014 internal links in the 30 table of contents pages, no provisional link left. The two "France Info" entries of the table of contents point to the same page, the first one: they share the article key, hence 999 target pages for 1,000 entries.

### Comparison

| Stage (assembly, MB) | 800 (1.8.6)   | 900 (1.8.9)   | 1,000 (1.8.9)  |
|----------------------|---------------|---------------|----------------|
| merge of the parts   | 283           | 325           | 321 (peak 389) |
| page numbering       | 1,295 (428 s) | 1,390 (565 s) | 1,504 (628 s)  |
| writing              | 1,316         | 1,415         | 1,530          |
| container peak       | 2,048         | 2,048         | 2,048          |
| client-side total    | 3,468.8 s     | 3,608.6 s     | 4,153.3 s      |

**Conclusion**: 1,000 articles pass (17,518 pages, 949 MB of PDF, 69 minutes), without a restart, alone on the server. The assembly process peaks at 1.5 GB during the page numbering, and the container stays at its limit for 14 minutes: the margin is thin, and another large book generated at the same time would push it over. For the page numbering, about 0.086 MB per page.

## Version 1.8.9 (2026-11-16, 08:41 UTC)

Fix for the duplicate parts (two titles with the same article key deleted the same part twice, the cause of the failure at 1,000 articles in 1.8.6) and Toolforge limit raised from 300 to 2,000 articles per book. A single step, 900 articles, started 64 s after the server start (08:40:01 UTC, restart from the deployment of 1.8.9). Followed through `GET /api/health/generations` (log saved every 15 s) and `GET /api/health/details` (348 readings, every 10 s, from 08:41:01 to 09:41:24 UTC).

The first 900 links of the article *France* (no. 0 to 899) do not contain the two titles with the same key, "France Info" and "France info", which are links no. 900 and 907: this step does not yet put the fix to the test, the 1,000 article step does.

### Result

| Articles | Pages  | PDF size | Wikipedia | Application | Transfer  | Total     | Result |
|----------|--------|----------|-----------|-------------|-----------|-----------|--------|
| 900      | 15,641 | 855.8 MB | 1,021.2 s | 897.5 s     | 1,689.9 s | 3,608.6 s | passed |

No server restart during the whole test: the start time stays 08:40:01 UTC in the 348 readings. Only one monitoring request failed (09:48:49, local time of the computer, TLS connection timeout exceeded), followed by a normal response 13 s later: a passing network incident, without a restart.

### Generation log

Stages of generation no. 1 (`GET /api/health/generations`). *Assembly*: memory (RSS) of the assembly process; *server*: memory of the server; *container*: total memory of the container, file cache included (limit 2,048 MB). In MB.

| Elapsed time | Stage                | Process  | Assembly (peak) | Server | Container | Detail                                                                  |
|--------------|----------------------|----------|-----------------|--------|-----------|-------------------------------------------------------------------------|
| 0.0 s        | `start`              | server   | -               | 124    | 96        | 900 articles, A4 portrait, page numbering and table of contents, French |
| 1,018.8 s    | `downloads_done`     | server   | -               | 310    | 1,188     | 15,540 article pages                                                    |
| 1,020.2 s    | `assembly_start`     | assembly | 89              | 311    | 1,286     |                                                                         |
| 1,020.4 s    | `render_cover`       | assembly | 100             | 311    | 1,296     |                                                                         |
| 1,023.4 s    | `render_toc_count`   | assembly | 119             | 310    | 1,332     | 9 blocks, 27 table of contents pages                                    |
| 1,027.9 s    | `render_toc`         | assembly | 123             | 310    | 1,333     | 9 blocks                                                                |
| 1,029.0 s    | `render_chapters`    | assembly | 124             | 310    | 1,332     | no chapter                                                              |
| 1,067.0 s    | `render_license`     | assembly | 173             | 310    | 1,369     | 9 blocks                                                                |
| 1,291.6 s    | `merge_parts`        | assembly | 325 (345)       | 308    | 1,482     | 919 parts, 15,641 pages                                                 |
| 1,291.6 s    | `merge_reopen`       | assembly | 325 (345)       | 308    | 1,481     |                                                                         |
| 1,336.6 s    | `outline_and_links`  | assembly | 358             | 308    | 1,514     |                                                                         |
| 1,901.4 s    | `stamp_page_numbers` | assembly | 1,390           | 308    | 2,048     |                                                                         |
| 1,916.3 s    | `save`               | assembly | 1,415           | 308    | 2,048     | 855,777,235 bytes                                                       |
| 3,605.4 s    | end (`done`)         |          |                 |        |           | server-side duration                                                    |

Duration of each stage of the assembly: generated pages (cover, table of contents in 2 renders of 9 blocks, license in 9 blocks) 47 s; merge of the 919 parts 225 s; bookmarks and table of contents links 45 s; **page numbering of the 15,641 pages 565 s**; writing 15 s.

### Container memory

Readings of `GET /api/health/details` at the key moments (MB; *files* = temporary folder of the generation):

| Time (UTC) | Generations | Container | Server | Files | Phase                                        |
|------------|-------------|-----------|--------|-------|----------------------------------------------|
| 08:41:01   | 0           | 95        | 123    | 0     | before the test                              |
| 08:45:00   | 1           | 453       | 267    | 205   | downloads                                    |
| 08:50:06   | 1           | 784       | 289    | 502   | downloads                                    |
| 08:55:07   | 1           | 1,046     | 296    | 755   | downloads                                    |
| 09:00:00   | 1           | 1,802     | 308    | 1,270 | end of the downloads                         |
| 09:02:03   | 1           | 2,048     | 308    | 1,612 | merge                                        |
| 09:03:08   | 1           | 1,512     | 308    | 814   | merge finished, parts deleted                |
| 09:10:01   | 1           | 2,048     | 308    | 814   | page numbering                               |
| 09:15:03   | 1           | 729       | 308    | 1,630 | PDF written, assembly process ended, sending |
| 09:30:00   | 2           | 1,229     | 308    | 1,677 | sending, plus another generation             |
| 09:40:09   | 1           | 1,421     | 308    | 1,630 | end of the sending                           |

- The container was at 100% of its memory in 47 readings, from 09:01:12 to 09:13:00 UTC (merge then page numbering), without being stopped: part of this memory is file cache, which the system takes back.
- Peak temporary files: 1,692 MB (parts of 900 articles, then merged file and final PDF).
- Peak server memory: 311 MB; it stays stable during the whole assembly, which runs in its own process.
- During the sending, the container memory goes back up from 729 to 1,421 MB: this is the cache of the final PDF (816 MiB) read for the sending.

### Simultaneous generations

Number of generations in progress in the 348 readings: 0 in 3 readings, 1 in 310, 2 in 35 (at most 2 at a time, from 09:28:17 to 09:37:44 UTC). Four other books were generated during the sending of ours, all in German, A4, with page numbering and table of contents:

| Generation | Start (UTC) | Articles | Server-side duration | Size     | Result |
|------------|-------------|----------|----------------------|----------|--------|
| no. 2      | 09:28:14    | 133      | 188.5 s              | 23.5 MiB | passed |
| no. 3      | 09:31:54    | 5        | 7.8 s                | 1.4 MiB  | passed |
| no. 4      | 09:33:38    | 70       | 61.0 s               | 13.5 MiB | passed |
| no. 5      | 09:36:08    | 107      | 95.9 s               | 19.2 MiB | passed |

None overlapped the assembly of the 900 article book, which ended before 09:15 UTC.

### Comparison with 1.8.6

| Stage (assembly, MB) | 800 articles (1.8.6) | 900 articles (1.8.9) |
|----------------------|----------------------|----------------------|
| merge of the parts   | 283                  | 325                  |
| page numbering       | 1,295 (428 s)        | 1,390 (565 s)        |
| writing              | 1,316                | 1,415                |
| container peak       | 2,048                | 2,048                |
| client-side total    | 3,468.8 s            | 3,608.6 s            |

**Conclusion**: 900 articles pass (15,641 pages, 856 MB of PDF, one hour from end to end), without a restart, with at most 2 simultaneous generations. The page numbering remains the heaviest stage: about 0.09 MB per page and 9 and a half minutes at 900 articles. The container works at its memory limit for 12 minutes: 1,000 articles are on the edge of the limit, and another large book at the same time would exceed it.

## Version 1.8.6 (2026-11-16, 04:35 UTC)

Assembly by PyMuPDF: merge in batches of 20 with incremental updates, bookmarks, links, numbers through `insert_text`, writing. Test in two parts (steps 100 to 600, then 800 to 1,500), followed through `GET /api/health/generations` and `GET /api/health/details`. The server did not restart at any time (started at 04:34:06 UTC). During the test, other users generated books (7 generations of 12 to 200 articles): the container memory adds up their books and ours.

| Articles | Pages  | PDF size | Wikipedia | Application | Transfer  | Total     | Result |
|----------|--------|----------|-----------|-------------|-----------|-----------|--------|
| 100      | 1,637  | 93.2 MB  | 127.5 s   | 25.4 s      | 58.8 s    | 211.8 s   | passed |
| 200      | 3,435  | 195.7 MB | 215.6 s   | 62.1 s      | 365.4 s   | 643.0 s   | passed |
| 300      | 5,119  | 290.0 MB | 264.0 s   | 117.3 s     | 570.4 s   | 951.8 s   | passed |
| 400      | 7,305  | 420.6 MB | 246.5 s   | 216.0 s     | 960.2 s   | 1,422.7 s | passed |
| 600      | 10,629 | 603.6 MB | 663.4 s   | 425.0 s     | 1,323.2 s | 2,411.6 s | passed |
| 800      | 14,092 | 778.6 MB | 886.0 s   | 670.7 s     | 1,912.1 s | 3,468.8 s | passed |
| 1,000    | -      | -        | -         | -           | -         | 1,403.8 s | failed |

Assembly log, memory of the assembly process (RSS), in MB:

| Stage              | 100 | 300   | 400   | 600   | 800   |
|--------------------|-----|-------|-------|-------|-------|
| license page       | 160 | 162   | 169   | 173   | 173   |
| merge of the parts | 222 | 231   | 253   | 264   | 283   |
| page numbering     | 292 | 551   | 719   | 1,010 | 1,295 |
| writing            | 292 | 559   | 730   | 1,022 | 1,316 |
| container peak     | 740 | 1,448 | 1,936 | 2,048 | 2,048 |

**Limit: about 800 articles (14,000 pages, 780 MB of PDF), against 150 in 1.8.5.** The merge by PyMuPDF now costs almost nothing (283 MB at 800 articles, against more than 1 GB at 100 articles with qpdf). The new main cost is the page numbering: `insert_text` keeps each modified page in memory (about 0.09 MB per page) and takes 7 minutes at 800 articles. The container reaches its limit of 2 GiB from 600 articles without being stopped, since part of it is recoverable file cache.

At 1,000 articles, the generation fails with an error message, without a server restart: `FileNotFoundError` just after the merge, before the `merge_parts` stage of the log. Probable cause: the same part appears twice in the list to merge (two titles with the same article key), and the deletion of the part files after the merge fails on the second one. To be fixed; the page numbering would have exceeded the memory anyway (1,806 MB for the container as early as the license page).

Next leads: number the pages during the merge, batch by batch, to free the memory every 20 articles; fix the double deletion of the parts.

## Local measurements of the assembly (2026-11-16)

To understand the merge peak seen on Toolforge in 1.8.5, measurement on this computer (Windows, pikepdf 10.18.1, qpdf 12.4.2) with real article PDFs: the first 100 pages linked from the article *France*, downloaded by `MediaWikiClient` and resized by `fit_pdf_to_format` as in the application (97.7 MB of parts, 1,625 pages). Each variant runs in a new process; memory = private memory of the process. On Windows, freed memory is given back to the system immediately, unlike with the Linux allocator.

Merge by qpdf, memory peak:

| Variant (100 articles)                            | Peak                                                      | Duration |
|---------------------------------------------------|-----------------------------------------------------------|----------|
| current (`--stream-data=preserve`)                | 938 MB                                                    | 9.6 s    |
| `--remove-unreferenced-resources=no`              | 941 MB                                                    | 9.9 s    |
| `--keep-files-open=y`                             | 939 MB                                                    | 10.0 s   |
| `--object-streams=disable`                        | 938 MB                                                    | 9.6 s    |
| default options                                   | 938 MB                                                    | 9.9 s    |
| in batches of 20 files, then merge of the batches | 938 MB                                                    | 15.7 s   |
| copy of the pages by pikepdf (`pages.extend`)     | 756 MB                                                    | 6.2 s    |
| compressed parts (`compress_content_streams`)     | not applicable: the parts weigh 97.7 MB compressed or not |          |

The peak grows with the book, about 10 times its size: 141 MB for 25 articles (10.6 MB), 411 MB for 50 (36 MB), 938 MB for 100 (95.6 MB). qpdf keeps all the objects of all the pages in memory (93,000 objects for 100 articles, about 3.4 kB each once read); no qpdf option, nor the merge in batches, changes this. The Wikipedia PDFs are already in A4 format and compressed: the page resizing leaves them as they are, there is nothing to compress.

Page numbering (after the merge, 100 articles):

| Method                                                                 | PDF size | Memory after | Duration |
|------------------------------------------------------------------------|----------|--------------|----------|
| overlay of a page of numbers (`add_overlay`, up to 1.8.5)              | 173.2 MB | 418 MB       | 1.6 s    |
| two small streams around the existing content (since this measurement) | 96.0 MB  | 378 MB       | 1.0 s    |

The overlay rewrote the content of each page without compressing it: **numbered books weighed almost twice their real size** (hence the 182 MB on Toolforge for 100 articles). The new method neither reads nor rewrites the content of the pages. The memory gain is small (the cost comes from reading all the pages, not from their content), and the merge peak remains the limiting factor.

Remaining leads for the merge: write the book ourselves as a stream, part by part (renumbered objects, only one part in memory at a time), or give more memory to the Toolforge container (`--mem`).

### PyMuPDF instead of qpdf (2026-11-16)

Same test bench, PyMuPDF 2.1 (MuPDF 1.28.6), installed only in the local environment for the trial.

Merge only:

| Variant (100 articles)                                          | Peak   | Duration | Merged size |
|-----------------------------------------------------------------|--------|----------|-------------|
| qpdf (current)                                                  | 938 MB | 9.6 s    | 95.6 MB     |
| PyMuPDF, `insert_pdf` of all the parts then writing             | 211 MB | 10.1 s   | 88.7 MB     |
| PyMuPDF, in batches of 20, incremental writing after each batch | 119 MB | 10.5 s   | 88.7 MB     |
| PyMuPDF, in batches of 20, complete rewrite after each batch    | 162 MB | 11.8 s   | 88.7 MB     |

With PyMuPDF all at once, the peak follows the book about 4.5 times more slowly than with qpdf: 67 MB for 25 articles, 113 MB for 50, 211 MB for 100.

Complete assembly with PyMuPDF (merge in incremental batches, bookmarks through `set_toc`, 40 internal links through `insert_link`, numbers through `insert_text`, writing):

| Stage               | qpdf + pikepdf (current) | PyMuPDF     |
|---------------------|--------------------------|-------------|
| merge               | peak 957 MB              | peak 131 MB |
| bookmarks and links | 80 MB                    | 72 MB       |
| page numbering      | 378 MB                   | 193 MB      |
| writing             | 382 MB                   | 62 MB       |
| **assembly peak**   | **957 MB**               | **196 MB**  |
| duration            | 11.6 s                   | 15.0 s      |
| size of the book    | 96.0 MB                  | 89.3 MB     |

Produced book checked: opened without error by pikepdf, 1,625 pages, 100 bookmarks, numbers "2", "501" and "1625" found in the text of the corresponding pages. Not checked: visual rendering, preservation of the internal links and annotations of the articles by `insert_pdf`, behavior on Linux. PyMuPDF is under the AGPL-3.0 license, compatible with Wikipedia2Book; binary wheels available for Linux (Docker, Toolforge).

## Version 1.8.5 (2026-11-15, 22:58 UTC)

Table of contents and license rendered in blocks, without a flexbox or `overflow-wrap: anywhere`, DejaVu fonts enforced; first test with the `GET /api/health/generations` log. Test stopped on request after the 150 article step (the 200 step did not start).

| Articles | Pages | PDF size | Server-side duration | Result |
|----------|-------|----------|----------------------|--------|
| 100      | -     | 182.2 MB | 176.1 s              | passed |
| 150      | -     | 280.4 MB | 168.7 s              | passed |

Assembly log (memory of the assembly process, RSS; container memory in parentheses), in MB:

| Stage                         | 100 articles      | 150 articles      |
|-------------------------------|-------------------|-------------------|
| end of the downloads (server) | 267 (340)         | 341 (546)         |
| start of the assembly         | 76 (422)          | 76 (554)          |
| cover and table of contents   | 101 (471)         | 101 (602)         |
| license page                  | 149 (519)         | 150 (653)         |
| **merge (qpdf `--pages`)**    | **1,042 (1,407)** | **1,538 (1,933)** |
| bookmarks and links           | 1,042 (1,407)     | 1,538 (2,022)     |
| page numbering                | 1,043 (1,408)     | 1,539 (2,022)     |
| writing of the final PDF      | 1,043 (1,585)     | 1,537 (2,048)     |

**The peak comes from the merge, not from WeasyPrint**: all the WeasyPrint renders fit in 150 MB, and the merge adds about 900 MB for 100 articles and 1,390 MB for 150, that is about 5 times the size of the book. The 1.8.2 diagnosis ("jump at the beginning of the *Application* phase, WeasyPrint suspected") confused the renders and the merge, which follow each other within a few seconds: only the log by stage separates them. At 150 articles, the container reaches its limit of 2 GiB during the writing (cache of the final PDF of 280 MB) without being stopped. Next lead: reduce the memory of the merge (qpdf option `--remove-unreferenced-resources=no`, compressed parts, a single qpdf pass), to be measured locally first.

## Version 1.8.3 (2026-11-15, 22:17 UTC)

Once the articles are downloaded, the assembly (WeasyPrint renders, merge, bookmarks, page numbering, writing) is done in a separate process that gives back its memory when it ends. Test started 6 s after the server start (22:17:11 UTC), followed through `GET /api/health/details` every 10 s.

| Articles | Pages | PDF size | Wikipedia | Application | Transfer | Total   | Result |
|----------|-------|----------|-----------|-------------|----------|---------|--------|
| 100      | 1,637 | 181.8 MB | 115.5 s   | 11.8 s      | 26.6 s   | 154.0 s | passed |
| 150      | 2,586 | 280.0 MB | 93.5 s    | 21.9 s      | 48.1 s   | 163.5 s | passed |
| 200      | -     | -        | -         | -           | -        | 217.2 s | failed |

Memory readings (MB; the container counts the server, the assembly process and the cache of the temporary files):

| Time (UTC) | Moment                                | Container | Server (RSS) | Temporary files |
|------------|---------------------------------------|-----------|--------------|-----------------|
| 22:19:19   | 100 articles, end of the downloads    | 311       | 248          | 88              |
| 22:19:30   | 100 articles, assembly                | 1,472     | 258          | 183             |
| 22:20:01   | generation finished                   | 304       | 257          | 0               |
| 22:21:37   | 150 articles, end of the downloads    | 605       | 348          | 149             |
| 22:21:47   | 150 articles, assembly                | 2,048     | 348          | 186             |
| 22:22:50   | generation finished                   | 399       | 348          | 5               |
| 22:26:07   | 200 articles, end of the downloads    | 627       | 374          | 200             |
| 22:26:18   | 200 articles, assembly (last reading) | 1,137     | 374          | 204             |
| 22:26:28   | after the restart (22:26:26 UTC)      | 75        | 103          | 0               |

Findings:

1. **The memory kept between two generations has disappeared**: the server stays between 250 and 375 MB during the whole test, against 1.4 GB after each generation in 1.8.2, and the container goes back down to 300 to 400 MB once the book is sent.
2. **The limit goes back up from 100 to 150 articles**, without yet returning to the 200 articles of 1.7.7.
3. **The assembly itself still uses too much memory**: about 1.2 GB in the separate process for 100 articles, and the container reaches its limit of 2 GiB at 150 articles (it holds, since part of it is recoverable file cache). At 200 articles, it is **the whole container** that is stopped, not only the assembly process: the server restarts (22:26:26 UTC) and the client does not receive the message "The assembly of the book stopped…". On Toolforge, the separation therefore frees the memory between two generations, but does not protect the server from an assembly that exceeds the limit.

Next lead: measure which stage of the assembly causes this peak (WeasyPrint renders of the table of contents and of the license, merge by qpdf, or page numbering).

## Version 1.8.2 (2026-11-15, 21:52 UTC)

First test followed live through `GET /api/health/details` (reading every 10 s during the test; container memory limited to 2 GiB).

| Articles | Pages | PDF size | Wikipedia | Application | Transfer | Total   | Result |
|----------|-------|----------|-----------|-------------|----------|---------|--------|
| 100      | 1,637 | 182.2 MB | 119.4 s   | 11.4 s      | 27.1 s   | 158.0 s | passed |
| 150      | -     | -        | -         | -           | -        | 105.3 s | failed |

Memory readings (MB):

| Time (UTC) | Moment                                     | Container | Process (RSS) | Temporary files |
|------------|--------------------------------------------|-----------|---------------|-----------------|
| 21:52:43   | before the test                            | 572       | 589           | 0               |
| 21:54:39   | 100 articles, end of the downloads         | 668       | 596           | 85              |
| 21:54:55   | 100 articles, assembly                     | 1,585     | 1,399         | 191             |
| 21:55:05   | 100 articles, peak                         | 1,664     | 1,399         | 270             |
| 21:55:26   | generation finished                        | 1,382     | 1,396         | 0               |
| 21:57:01   | 150 articles, last reading before the stop | 1,540     | 1,402         | 147             |

Two findings:

1. **During the downloads, the process memory stays stable** (about 590 MB, the page resizing of the articles does not make it rise). It **jumps by about 800 MB in less than 16 s at the beginning of the *Application* phase** (pages generated by WeasyPrint, merge, page numbering).
2. **This memory is not given back to the system after the generation**: the process stays at 1.4 GB once the book is sent, with no application cache to explain it; it is probably the allocator (glibc `malloc`: fragmentation, one arena per `asyncio.to_thread` thread) and the caches of the C libraries (WeasyPrint, Pango, fontconfig, qpdf). During the 150 article step, the process stays at 1.4 GB during the downloads: this memory is reused, it does not add up. The container is stopped during this step (HTTP 503 at 21:57:10 UTC, restart at 21:57:12 UTC). Nothing yet makes it possible to say whether 150 articles also fail just after a restart: the share of the memory kept between two generations in the limit remains to be measured.

## Version 1.8.0 (2026-11-15, 21:12 UTC)

Measurement planned to confirm the one of 1.7.10; in the meantime, Toolforge had moved to 1.8.0 (commit `94cb666`, server started at 21:03:32 UTC). 1.8.0 adds other Wikimedia projects and does not change the assembly of the book. The Toolforge network was slow, hence a long transfer, unrelated to the application.

| Articles | Pages | PDF size | Wikipedia | Application | Transfer | Total   | Result |
|----------|-------|----------|-----------|-------------|----------|---------|--------|
| 100      | 1,637 | 182.0 MB | 116.1 s   | 8.8 s       | 322.9 s  | 447.8 s | passed |
| 150      | -     | -        | -         | -           | -        | 94.2 s  | failed |

**Limit: about 100 articles**, as in 1.7.10. At 150 articles, the server restarts (start time of `GET /api/stats/hourly` reset to 21:21:17 UTC), earlier than at 19:00 (94 s instead of 159 s). Cause identified since then in the Grafana data: `OOMKilled` stop of the container, limited to 2 GiB (see `docs/todo/Todo-done.md`).

## Version 1.7.10 (2026-11-15)

The temporary files of the parts are deleted as soon as the merge is done: the temporary space of a generation goes from three times to twice the size of the book.

| Articles | Pages | PDF size | Wikipedia | Application | Transfer | Total   | Result |
|----------|-------|----------|-----------|-------------|----------|---------|--------|
| 100      | 1,637 | 182.0 MB | 36.2 s    | 13.3 s      | 24.3 s   | 73.8 s  | passed |
| 150      | -     | -        | -         | -           | -        | 159.0 s | failed |
| 200      | -     | -        | -         | -           | -        | 249.8 s | failed |

**Limit: about 100 articles, that is 1,600 pages and 180 MB of PDF: a regression compared with 1.7.7**, which passed 200 articles. At 150 and 200 articles, the server restarts (start time of `GET /api/stats/hourly` reset to 19:04:37 then 19:09:07 UTC, "no healthy upstream" response just after the failure). The *Application* phase at 100 articles takes 13.3 s, against 7.1 s in 1.7.7.

Both failures occur near the end of the downloads or during the assembly (the *Wikipedia* phase lasted 137 to 144 s for 150 to 200 articles in 1.7.7). The changes since 1.7.7 are the merge by qpdf and the download slot kept until the page resizing (1.7.9), then the deletion of the parts after the merge (1.7.10). The temporary space hypothesis, adopted after the failure of 1.7.9, is not enough: 1.7.10 does not use more temporary space than 1.7.7. Cause to be looked for in the Toolforge logs (`toolforge webservice logs`, Kubernetes events of the pod).

## Version 1.7.9 (2026-11-15)

Merge by qpdf (`--pages`) instead of `pages.extend`; peak memory measured locally: 262 MB for 300 articles.

| Articles | Total | Result |
|----------|-------|--------|
| 300      | 347 s | failed |

The server still restarts at 300 articles. Since the memory measured locally stays low, the lead adopted is the temporary space: the part files, the merged file and the final PDF existed at the same time, that is about three times the size of the book. The exact cause (memory or temporary space quota of the pod) could not be read in the Kubernetes events of Toolforge.

## Version 1.7.7 (2026-11-15)

Book assembled on temporary disk. The Toolforge network was slow that day, hence long transfers, unrelated to the application.

| Articles | Pages | PDF size | Wikipedia | Application | Transfer | Total     | Result |
|----------|-------|----------|-----------|-------------|----------|-----------|--------|
| 100      | 1,637 | 181.8 MB | 116.2 s   | 7.1 s       | 390.1 s  | 513.5 s   | passed |
| 150      | 2,586 | 280.0 MB | 144.3 s   | 9.0 s       | 814.2 s  | 967.5 s   | passed |
| 200      | 3,435 | 375.5 MB | 137.0 s   | 11.5 s      | 911.6 s  | 1,060.1 s | passed |
| 300      | -     | -        | -         | -           | -        | 174 s     | failed |

**Limit: about 200 articles, that is 3,400 pages and 375 MB of PDF.**

## Version 1.7.5 (2026-11-15)

Book assembled entirely in memory.

| Articles | Pages | PDF size | Wikipedia | Application | Transfer | Total   | Result |
|----------|-------|----------|-----------|-------------|----------|---------|--------|
| 25       | 202   | 20.4 MB  | 24.7 s    | 5.6 s       | 4.1 s    | 34.3 s  | passed |
| 50       | 684   | 73.6 MB  | 33.2 s    | 17.1 s      | 15.1 s   | 65.3 s  | passed |
| 100      | 1,636 | 182.4 MB | 107.6 s   | 42.7 s      | 37.5 s   | 187.8 s | passed |
| 150      | -     | -        | -         | -           | -        | 181 s   | failed |
| 200      | -     | -        | -         | -           | -        | 266 s   | failed |

**Limit: about 100 articles, that is 1,600 pages and 180 MB of PDF.**
