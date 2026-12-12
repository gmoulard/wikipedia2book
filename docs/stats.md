# Usage statistics / Statistiques d'utilisation
{: .no_toc }

<details open markdown="block">
<summary>Contents / Sommaire</summary>
{: .text-delta }
- TOC
{:toc}
</details>

## 1. PDF generations / Générations de PDF

### Hourly PDF generations / Générations de PDF par heure (UTC, last 48 hours / 48 dernières heures)

Finished, failed and abandoned generations together, from the same Toolforge logs as the daily chart.

Générations terminées, en erreur et abandonnées ensemble, d'après les mêmes journaux que le graphique par jour.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Hourly generations (UTC) 10/12 15h - 12/12 14h"
    x-axis ["10/12", "16", "17", "18", "19", "20", "21", "22", "23", "11/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "12/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "Generations" 0 --> 26
    bar [2, 0, 0, 2, 2, 0, 0, 2, 1, 3, 0, 8, 0, 2, 2, 8, 22, 2, 4, 1, 0, 0, 4, 14, 10, 11, 2, 0, 4, 3, 7, 11, 22, 2, 0, 0, 0, 4, 5, 13, 4, 7, 1, 0, 0, 0, 0, 3]
```

### Daily PDF generations / Générations de PDF par jour (24 days)

Since 2026-11-19: **1425** generations, 1056 finished, 31 with an error, 338 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **1425** générations, 1056 terminées, 31 en erreur, 338 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 12/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 39]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 1440
    bar [173, 1252]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (11 days / jours)

346229 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

346229 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 12/12/2026"
    x-axis ["fr", "en", "de", "pl", "zh", "pt", "es"]
    y-axis "Pages" 0 --> 371654
    bar [323177, 22092, 541, 249, 77, 57, 36]
```

### Statistics by language / Statistiques par langue (11 days / jours)

7 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 323177 | 93.3 % | 229164 | 11 | 29380 | 02/12/2026 | 12/12/2026 |
| en | 22092 | 6.4 % | 8817 | 8 | 2762 | 03/12/2026 | 12/12/2026 |
| de | 541 | 0.2 % | 365 | 9 | 60 | 03/12/2026 | 12/12/2026 |
| pl | 249 | 0.1 % | 0 | 1 | 249 | 03/12/2026 | 03/12/2026 |
| zh | 77 | < 0.1 % | 77 | 1 | 77 | 07/12/2026 | 07/12/2026 |
| pt | 57 | < 0.1 % | 57 | 1 | 57 | 08/12/2026 | 08/12/2026 |
| es | 36 | < 0.1 % | 36 | 1 | 36 | 11/12/2026 | 11/12/2026 |

### Pages in generated books per hour / Pages des livres générés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per hour (UTC) 10/12 15h - 12/12 14h"
    x-axis ["10/12", "16", "17", "18", "19", "20", "21", "22", "23", "11/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "12/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "Pages" 0 --> 17372
    bar [0, 0, 0, 0, 0, 0, 0, 0, 199, 25, 0, 2704, 0, 227, 160, 2097, 4276, 0, 500, 507, 0, 0, 585, 3399, 2665, 1563, 374, 0, 2, 13, 2532, 8569, 15106, 4, 0, 0, 0, 172, 3578, 2203, 260, 491, 111, 0, 0, 0, 0, 24]
```

### Pages in generated books per day / Pages des livres générés par jour (11 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 12/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 6843]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 398164
    bar [346229]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | de | pl | zh | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-12T14 | 24 | 0 | 0 | 24 | 0 | 0 | 0 | 0 |
| 2026-12-12T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T09 | 111 | 111 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T08 | 491 | 489 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-12T07 | 260 | 260 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T06 | 2203 | 1962 | 241 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T05 | 3578 | 3492 | 86 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T04 | 172 | 0 | 172 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T00 | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| 2026-12-11T23 | 15106 | 15106 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T22 | 8569 | 8569 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T21 | 2532 | 2532 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T20 | 13 | 0 | 0 | 2 | 0 | 0 | 0 | 11 |
| 2026-12-11T19 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-11T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T17 | 374 | 0 | 374 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T16 | 1563 | 574 | 989 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T15 | 2665 | 2665 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T14 | 3399 | 1597 | 1746 | 56 | 0 | 0 | 0 | 0 |
| 2026-12-11T13 | 585 | 585 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T10 | 507 | 507 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T09 | 500 | 500 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T07 | 4276 | 4276 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T06 | 2097 | 2097 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T05 | 160 | 160 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T04 | 227 | 160 | 67 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T02 | 2704 | 2704 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T00 | 25 | 0 | 0 | 0 | 0 | 0 | 0 | 25 |
| 2026-12-10T23 | 199 | 199 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (11 days) / Par jour (11 jours)</summary>

| Period / Période | Total | fr | en | de | pl | zh | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-12 | 6843 | 6314 | 499 | 30 | 0 | 0 | 0 | 0 |
| 2026-12-11 | 45304 | 42032 | 3176 | 60 | 0 | 0 | 0 | 36 |
| 2026-12-10 | 24513 | 24513 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 45375 | 45291 | 76 | 8 | 0 | 0 | 0 | 0 |
| 2026-12-08 | 17479 | 15478 | 1825 | 119 | 0 | 0 | 57 | 0 |
| 2026-12-07 | 61869 | 58543 | 3129 | 120 | 0 | 77 | 0 | 0 |
| 2026-12-06 | 37133 | 36993 | 112 | 28 | 0 | 0 | 0 | 0 |
| 2026-12-05 | 20191 | 20189 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-04 | 19318 | 9586 | 9624 | 108 | 0 | 0 | 0 | 0 |
| 2026-12-03 | 33440 | 29474 | 3651 | 66 | 249 | 0 | 0 | 0 |
| 2026-12-02 | 34764 | 34764 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | en | de | pl | zh | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 346229 | 323177 | 22092 | 541 | 249 | 77 | 57 | 36 |

### Interface language / Langue de l'interface (11 days / jours)

833 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

833 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 12/12/2026"
    x-axis ["fr", "zh", "en", "de", "pt", "es", "ar"]
    y-axis "Generations" 0 --> 610
    bar [530, 248, 41, 8, 3, 2, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 530 | 63.6 % | 322855 | 609 | 11 |
| zh | 248 | 29.8 % | 5359 | 22 | 8 |
| en | 41 | 4.9 % | 20114 | 491 | 10 |
| de | 8 | 1.0 % | 2516 | 314 | 5 |
| pt | 3 | 0.4 % | 464 | 155 | 2 |
| es | 2 | 0.2 % | 36 | 18 | 1 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | pt | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-12T14 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T09 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T08 | 5 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T07 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T06 | 11 | 9 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-12T05 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-12T04 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-12T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T00 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T23 | 16 | 14 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T22 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T21 | 6 | 4 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T20 | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 0 |
| 2026-12-11T19 | 4 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T17 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-11T16 | 10 | 6 | 0 | 2 | 0 | 2 | 0 | 0 |
| 2026-12-11T15 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T14 | 14 | 7 | 0 | 6 | 1 | 0 | 0 | 0 |
| 2026-12-11T13 | 4 | 3 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-11T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T10 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T09 | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T07 | 14 | 12 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-11T06 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T05 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T04 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-11T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T02 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T00 | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 0 |
| 2026-12-10T23 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T19 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (11 days) / Par jour (11 jours)</summary>

| Period / Période | Total | fr | zh | en | de | pt | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-12 | 28 | 17 | 6 | 5 | 0 | 0 | 0 | 0 |
| 2026-12-11 | 119 | 86 | 14 | 14 | 1 | 2 | 2 | 0 |
| 2026-12-10 | 51 | 49 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 48 | 42 | 4 | 1 | 0 | 0 | 0 | 1 |
| 2026-12-08 | 127 | 55 | 66 | 4 | 1 | 1 | 0 | 0 |
| 2026-12-07 | 187 | 68 | 116 | 2 | 1 | 0 | 0 | 0 |
| 2026-12-06 | 97 | 59 | 36 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-05 | 41 | 36 | 4 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-04 | 34 | 28 | 0 | 4 | 2 | 0 | 0 | 0 |
| 2026-12-03 | 68 | 59 | 0 | 6 | 3 | 0 | 0 | 0 |
| 2026-12-02 | 33 | 31 | 0 | 2 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | zh | en | de | pt | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 833 | 530 | 248 | 41 | 8 | 3 | 2 | 1 |

### Sources by site / Provenance par site (11 days / jours)

39959 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

39959 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 12/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikiversity", "Wikisource", "Web", "File"]
    y-axis "URLs" 0 --> 41455
    bar [36047, 3564, 150, 109, 84, 4, 1]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 36047 | 90.2 % | 337980 | 5 |
| Wikibooks | 3564 | 8.9 % | 7372 | 3 |
| Commons | 150 | 0.4 % | 5111 | - |
| Wikiversity | 109 | 0.3 % | 307 | 2 |
| Wikisource | 84 | 0.2 % | 570 | 3 |
| Web | 4 | < 0.1 % | 4 | - |
| File / Fichier | 1 | < 0.1 % | 1 | - |

### Sources by site and language / Provenance par site et par langue (11 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 34193 | 85.6 % | 318766 |
| Wikibooks | en | 2670 | 6.7 % | 3093 |
| Wikipedia | en | 1832 | 4.6 % | 18916 |
| Wikibooks | fr | 768 | 1.9 % | 4030 |
| Commons | - | 150 | 0.4 % | 5111 |
| Wikibooks | pl | 126 | 0.3 % | 249 |
| Wikiversity | de | 94 | 0.2 % | 224 |
| Wikisource | fr | 64 | 0.2 % | 381 |
| Wikisource | de | 16 | < 0.1 % | 112 |
| Wikiversity | en | 15 | < 0.1 % | 83 |
| Wikipedia | de | 13 | < 0.1 % | 205 |
| Wikipedia | pt | 6 | < 0.1 % | 57 |
| Web | - | 4 | < 0.1 % | 4 |
| Wikisource | zh | 4 | < 0.1 % | 77 |
| Wikipedia | es | 3 | < 0.1 % | 36 |
| File / Fichier | - | 1 | < 0.1 % | 1 |

### URLs per hour / Adresses par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per hour (UTC) 10/12 15h - 12/12 14h"
    x-axis ["10/12", "16", "17", "18", "19", "20", "21", "22", "23", "11/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "12/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "URLs" 0 --> 2250
    bar [0, 0, 0, 0, 2, 0, 0, 0, 18, 4, 0, 464, 0, 51, 34, 505, 1304, 0, 114, 115, 0, 0, 110, 1956, 408, 759, 299, 0, 4, 3, 118, 945, 1682, 2, 0, 0, 0, 22, 203, 138, 54, 122, 2, 0, 0, 0, 0, 2]
```

### URLs per day / Adresses par jour (11 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 12/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]
    y-axis "URLs" 0 --> 10207
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 545]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 45953
    bar [39959]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-12T14 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-12T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T09 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T08 | 122 | 0 | 120 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-12T07 | 54 | 54 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T06 | 107 | 107 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T05 | 192 | 192 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T04 | 22 | 22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T00 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-11T23 | 1682 | 1680 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-11T22 | 945 | 945 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T21 | 118 | 116 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-11T20 | 3 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-11T19 | 4 | 0 | 0 | 2 | 2 | 0 | 0 | 0 |
| 2026-12-11T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T17 | 299 | 0 | 284 | 0 | 15 | 0 | 0 | 0 |
| 2026-12-11T16 | 94 | 90 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T15 | 408 | 233 | 175 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T14 | 252 | 199 | 45 | 0 | 0 | 8 | 0 | 0 |
| 2026-12-11T13 | 110 | 0 | 110 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T10 | 115 | 115 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T09 | 114 | 112 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-11T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T07 | 1304 | 1224 | 80 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T06 | 505 | 505 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T05 | 34 | 0 | 34 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T04 | 34 | 0 | 34 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T02 | 464 | 464 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T00 | 4 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-10T23 | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T19 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-10T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (11 days) / Par jour (11 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-12 | 503 | 377 | 120 | 0 | 6 | 0 | 0 | 0 |
| 2026-12-11 | 6489 | 5686 | 766 | 10 | 19 | 8 | 0 | 0 |
| 2026-12-10 | 2090 | 2077 | 11 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 4444 | 4439 | 0 | 2 | 2 | 0 | 0 | 1 |
| 2026-12-08 | 2114 | 1997 | 51 | 54 | 12 | 0 | 0 | 0 |
| 2026-12-07 | 5806 | 5651 | 0 | 68 | 44 | 39 | 4 | 0 |
| 2026-12-06 | 3633 | 3492 | 76 | 12 | 24 | 29 | 0 | 0 |
| 2026-12-05 | 3000 | 2992 | 4 | 2 | 2 | 0 | 0 | 0 |
| 2026-12-04 | 1565 | 1533 | 24 | 0 | 0 | 8 | 0 | 0 |
| 2026-12-03 | 4303 | 4177 | 126 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | 2924 | 2924 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 36871 | 35345 | 1178 | 150 | 109 | 84 | 4 | 1 |

## 3. Books / Livres

### Pages per book / Pages par livre (1025 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 1025 | 190 | 436 | 3 | 4790 | 446407 |
| Articles | 1025 | 21 | 48 | 0 | 300 | 49140 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 12/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 317
    bar [275, 55, 191, 226, 137, 104, 37]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 814 | 98.8 % |
| A5 portrait | 5 | 0.6 % |
| Letter portrait | 3 | 0.4 % |
| custom portrait | 2 | 0.2 % |

### Features used / Fonctions utilisées (824 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (824 of 1025) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (824 sur 1025) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Subtitle / Sous-titre | 231 | 28.0 % |
| Chapters / Chapitres | 215 | 26.1 % |
| Imported documents / Documents importés | 160 | 19.4 % |
| Documents by address / Documents par adresse | 159 | 19.3 % |
| Author / Auteur | 156 | 18.9 % |
| Introduction | 69 | 8.4 % |
| Conclusion | 11 | 1.3 % |
| Cover font / Police de couverture | 10 | 1.2 % |
| Cover colour / Couleur de couverture | 9 | 1.1 % |
| Exploration of linked articles / Exploration des articles liés | 9 | 1.1 % |
| No cover logo / Sans logo de couverture | 8 | 1.0 % |
| Back colour / Couleur de dernière page | 7 | 0.8 % |
| Back logo / Logo de dernière page | 7 | 0.8 % |
| No table of contents / Sans table des matières | 7 | 0.8 % |
| Back image / Image de dernière page | 6 | 0.7 % |
| Cover image / Image de couverture | 6 | 0.7 % |
| Chapter description / Description de chapitre | 2 | 0.2 % |
| Custom format / Format personnalisé | 2 | 0.2 % |
| Custom margins / Marges modifiées | 2 | 0.2 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |
| Binding margin / Marge de reliure | 0 | 0.0 % |
| Landscape / Paysage | 0 | 0.0 % |
| Sub-chapters / Sous-chapitres | 0 | 0.0 % |
| Table of contents at the end / Table des matières à la fin | 0 | 0.0 % |
| Volumes | 0 | 0.0 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (824) |
|---|--:|
| Subtitle / Sous-titre | 231 (28.0 %) |
| Chapters / Chapitres | 215 (26.1 %) |
| Imported documents / Documents importés | 160 (19.4 %) |
| Documents by address / Documents par adresse | 159 (19.3 %) |
| Author / Auteur | 156 (18.9 %) |
| Introduction | 69 (8.4 %) |
| Conclusion | 11 (1.3 %) |
| Cover font / Police de couverture | 10 (1.2 %) |
| Cover colour / Couleur de couverture | 9 (1.1 %) |
| Exploration of linked articles / Exploration des articles liés | 9 (1.1 %) |
| No cover logo / Sans logo de couverture | 8 (1.0 %) |
| Back colour / Couleur de dernière page | 7 (0.8 %) |
| Back logo / Logo de dernière page | 7 (0.8 %) |
| No table of contents / Sans table des matières | 7 (0.8 %) |
| Back image / Image de dernière page | 6 (0.7 %) |
| Cover image / Image de couverture | 6 (0.7 %) |
| Chapter description / Description de chapitre | 2 (0.2 %) |
| Custom format / Format personnalisé | 2 (0.2 %) |
| Custom margins / Marges modifiées | 2 (0.2 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Binding margin / Marge de reliure | 0 (0.0 %) |
| Landscape / Paysage | 0 (0.0 %) |
| Sub-chapters / Sous-chapitres | 0 (0.0 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |
| Volumes | 0 (0.0 %) |

### Repeated generations / Générations répétées (319 of 824 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 124 |
| 3-10 s | 8 |
| 11-60 s | 91 |
| 1-10 min | 77 |
| > 10 min | 19 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 10/12 15h - 12/12 14h"
    x-axis ["10/12", "16", "17", "18", "19", "20", "21", "22", "23", "11/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "12/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "Pages" 0 --> 17471
    bar [0, 0, 0, 0, 6, 0, 0, 0, 202, 81, 0, 2736, 0, 238, 173, 2170, 4477, 0, 794, 523, 0, 0, 601, 3484, 2696, 1614, 389, 0, 82, 20, 2700, 8626, 15192, 8, 0, 0, 0, 184, 3626, 2249, 274, 507, 114, 0, 0, 0, 0, 28]
```

### Pages of finished books per day / Pages des livres terminés par jour (23 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 12/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 6990]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 453510
    bar [52051, 394356]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-12T14 | 2 | 28 | 14 | 14 | 14 | 2 |
| 2026-12-12T13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T09 | 1 | 114 | 114 | 114 | 114 | 2 |
| 2026-12-12T08 | 5 | 507 | 167 | 101 | 167 | 122 |
| 2026-12-12T07 | 2 | 274 | 137 | 137 | 137 | 54 |
| 2026-12-12T06 | 11 | 2249 | 232 | 204 | 232 | 138 |
| 2026-12-12T05 | 3 | 3626 | 1766 | 1209 | 1766 | 203 |
| 2026-12-12T04 | 2 | 184 | 92 | 92 | 92 | 22 |
| 2026-12-12T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T00 | 2 | 8 | 4 | 4 | 4 | 2 |
| 2026-12-11T23 | 16 | 15192 | 879 | 950 | 1359 | 1680 |
| 2026-12-11T22 | 9 | 8626 | 638 | 958 | 1359 | 945 |
| 2026-12-11T21 | 6 | 2700 | 638 | 450 | 638 | 116 |
| 2026-12-11T20 | 3 | 20 | 3 | 7 | 14 | 3 |
| 2026-12-11T19 | 4 | 82 | 20 | 20 | 38 | 2 |
| 2026-12-11T18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T17 | 2 | 389 | 194 | 194 | 302 | 299 |
| 2026-12-11T16 | 6 | 1614 | 291 | 269 | 302 | 755 |
| 2026-12-11T15 | 10 | 2696 | 291 | 270 | 459 | 403 |
| 2026-12-11T14 | 9 | 3484 | 302 | 387 | 1406 | 1951 |
| 2026-12-11T13 | 4 | 601 | 188 | 150 | 208 | 110 |
| 2026-12-11T12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T10 | 1 | 523 | 523 | 523 | 523 | 115 |
| 2026-12-11T09 | 4 | 794 | 198 | 198 | 255 | 112 |
| 2026-12-11T08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T07 | 14 | 4477 | 170 | 320 | 628 | 1304 |
| 2026-12-11T06 | 7 | 2170 | 124 | 310 | 628 | 505 |
| 2026-12-11T05 | 2 | 173 | 86 | 86 | 116 | 34 |
| 2026-12-11T04 | 2 | 238 | 119 | 119 | 165 | 51 |
| 2026-12-11T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T02 | 8 | 2736 | 342 | 342 | 342 | 464 |
| 2026-12-11T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T00 | 3 | 81 | 26 | 27 | 29 | 2 |
| 2026-12-10T23 | 1 | 202 | 202 | 202 | 202 | 18 |
| 2026-12-10T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T19 | 2 | 6 | 3 | 3 | 3 | 0 |
| 2026-12-10T18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T15 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (23 days) / Par jour (23 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-12 | 28 | 6990 | 137 | 250 | 1766 | 545 |
| 2026-12-11 | 110 | 46596 | 302 | 424 | 1406 | 8851 |
| 2026-12-10 | 51 | 24833 | 481 | 487 | 836 | 2088 |
| 2026-12-09 | 48 | 45853 | 934 | 955 | 2434 | 4448 |
| 2026-12-08 | 127 | 19396 | 82 | 153 | 1764 | 2222 |
| 2026-12-07 | 187 | 65691 | 38 | 351 | 2433 | 5919 |
| 2026-12-06 | 97 | 37727 | 248 | 389 | 1981 | 3642 |
| 2026-12-05 | 41 | 20418 | 451 | 498 | 1359 | 2998 |
| 2026-12-04 | 34 | 19471 | 267 | 573 | 4790 | 1566 |
| 2026-12-03 | 68 | 33879 | 473 | 498 | 1226 | 4587 |
| 2026-12-02 | 55 | 47497 | 750 | 864 | 2476 | 4265 |
| 2026-12-01 | 40 | 26005 | 107 | 650 | 1719 | 3084 |
| 2026-11-30 | 15 | 2778 | 107 | 185 | 427 | 379 |
| 2026-11-29 | 33 | 30606 | 288 | 927 | 4619 | 2568 |
| 2026-11-28 | 5 | 475 | 107 | 95 | 107 | 41 |
| 2026-11-27 | 12 | 1475 | 107 | 123 | 203 | 160 |
| 2026-11-26 | 9 | 829 | 107 | 92 | 253 | 89 |
| 2026-11-25 | 11 | 3869 | 107 | 352 | 921 | 563 |
| 2026-11-24 | 11 | 4665 | 121 | 424 | 2371 | 411 |
| 2026-11-23 | 10 | 4367 | 107 | 437 | 1751 | 410 |
| 2026-11-22 | 18 | 1772 | 107 | 98 | 202 | 180 |
| 2026-11-21 | 9 | 780 | 107 | 87 | 107 | 73 |
| 2026-11-20 | 6 | 435 | 88 | 72 | 107 | 51 |

</details>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12 | 886 | 394356 | 218 | 445 | 4790 | 44215 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-11: **238441** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-05T15":4889,"2026-12-05T16":2661,"2026-12-06T07":2807,"2026-12-06T08":5072,"2026-12-06T09":4799,"2026-12-06T10":4492,"2026-12-06T11":4538,"2026-12-06T12":4157,"2026-12-06T13":3426,"2026-12-06T14":3420,"2026-12-06T15":3302,"2026-12-06T16":3326,"2026-12-06T17":3167,"2026-12-06T18":2968,"2026-12-06T19":2574,"2026-12-06T20":2414,"2026-12-06T21":1898,"2026-12-06T22":1664,"2026-12-06T23":1572,"2026-12-07T00":1238,"2026-12-07T01":1032,"2026-12-07T02":849,"2026-12-07T03":817,"2026-12-07T04":535,"2026-12-07T05":590,"2026-12-07T06":339,"2026-12-07T07":230,"2026-12-07T08":287,"2026-12-07T09":188,"2026-12-07T10":269,"2026-12-07T11":243,"2026-12-07T12":212,"2026-12-07T13":131,"2026-12-07T14":138,"2026-12-07T15":133,"2026-12-07T16":162,"2026-12-07T17":287,"2026-12-07T18":122,"2026-12-07T19":131,"2026-12-07T20":178,"2026-12-07T21":242,"2026-12-07T22":167,"2026-12-07T23":219,"2026-12-08T00":219,"2026-12-08T01":269,"2026-12-08T02":286,"2026-12-08T03":245,"2026-12-08T04":200,"2026-12-08T05":227,"2026-12-08T06":219,"2026-12-08T07":148,"2026-12-08T08":157,"2026-12-08T09":138,"2026-12-08T10":444,"2026-12-08T11":193,"2026-12-08T12":241,"2026-12-08T13":144,"2026-12-08T14":194,"2026-12-08T15":191,"2026-12-08T16":56,"2026-12-08T17":90,"2026-12-08T18":54,"2026-12-08T19":76,"2026-12-08T20":150,"2026-12-08T21":23,"2026-12-08T22":101,"2026-12-08T23":21,"2026-12-09T00":45,"2026-12-09T01":39,"2026-12-09T02":44,"2026-12-09T03":17,"2026-12-09T04":12,"2026-12-09T05":9,"2026-12-09T06":92,"2026-12-09T07":219,"2026-12-09T08":25,"2026-12-09T09":168,"2026-12-09T10":51,"2026-12-09T11":129,"2026-12-09T17":11,"2026-12-09T18":251,"2026-12-09T19":114,"2026-12-09T20":30,"2026-12-09T21":23,"2026-12-09T22":17,"2026-12-09T23":14,"2026-12-10T00":54,"2026-12-10T01":22,"2026-12-10T02":57,"2026-12-10T03":27,"2026-12-10T04":39,"2026-12-10T05":47,"2026-12-10T06":16,"2026-12-10T07":8,"2026-12-10T08":15,"2026-12-10T09":24,"2026-12-10T10":8,"2026-12-10T11":86,"2026-12-10T12":264,"2026-12-10T13":247,"2026-12-10T14":112,"2026-12-10T15":129,"2026-12-10T16":175,"2026-12-10T17":117,"2026-12-10T18":148,"2026-12-10T19":172,"2026-12-10T20":129,"2026-12-10T21":75,"2026-12-10T22":127,"2026-12-10T23":109,"2026-12-11T00":162,"2026-12-11T01":108,"2026-12-11T02":106,"2026-12-11T03":181,"2026-12-11T04":231,"2026-12-11T05":172,"2026-12-11T06":116,"2026-12-11T07":127,"2026-12-11T08":71,"2026-12-11T09":40,"2026-12-11T10":21,"2026-12-11T11":23,"2026-12-11T12":24,"2026-12-11T13":111,"2026-12-11T14":173,"2026-12-11T15":130,"2026-12-11T16":104,"2026-12-11T17":496,"2026-12-11T18":406,"2026-12-11T19":458,"2026-12-11T20":434,"2026-12-11T21":476,"2026-12-11T22":411,"2026-12-11T23":432,"2026-12-12T00":389,"2026-12-12T01":447,"2026-12-12T02":255,"2026-12-12T03":249,"2026-12-12T04":456,"2026-12-12T05":81,"2026-12-12T06":60,"2026-12-12T07":54,"2026-12-12T08":63,"2026-12-12T09":18,"2026-12-12T10":68,"2026-12-12T11":55,"2026-12-12T12":94,"2026-12-12T13":487,"2026-12-12T14":526}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 10/12 15h - 12/12 14h"
    x-axis ["10/12", "16", "17", "18", "19", "20", "21", "22", "23", "11/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "12/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "Hits" 0 --> 605
    bar [129, 175, 117, 148, 172, 129, 75, 127, 109, 162, 108, 106, 181, 231, 172, 116, 127, 71, 40, 21, 23, 24, 111, 173, 130, 104, 496, 406, 458, 434, 476, 411, 432, 389, 447, 255, 249, 456, 81, 60, 54, 63, 18, 68, 55, 94, 487, 526]
```

### Daily hits / Hits par jour (41 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 11/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 249778
    bar [21243, 217198]
```
