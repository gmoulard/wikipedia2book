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
    title "Hourly generations (UTC) 17/12 04h - 19/12 03h"
    x-axis ["17/12", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "18/12", "01", "02", "03", "04", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "19/12", "01​", "02​", "03​"]
    y-axis "Generations" 0 --> 18
    bar [2, 1, 1, 0, 6, 2, 14, 9, 2, 0, 1, 4, 0, 15, 7, 0, 0, 0, 0, 2, 0, 0, 2, 6, 2, 0, 0, 1, 8, 0, 2, 7, 0, 0, 10, 8, 3, 8, 0, 2, 0, 5, 1, 9, 0, 2, 4, 9]
```

### Daily PDF generations / Générations de PDF par jour (31 days)

Since 2026-11-19: **1995** generations, 1555 finished, 42 with an error, 398 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **1995** générations, 1555 terminées, 42 en erreur, 398 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 19/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 71, 98, 95, 125, 59, 72, 74, 15]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 2096
    bar [173, 1822]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (18 days / jours)

666128 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

666128 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 19/12/2026"
    x-axis ["fr", "en", "hu", "de", "cs", "es", "pl", "ja", "zh", "tr", "pt", "mk"]
    y-axis "Pages" 0 --> 715633
    bar [622289, 32292, 7668, 1160, 1091, 1048, 249, 106, 77, 61, 57, 30]
```

### Statistics by language / Statistiques par langue (18 days / jours)

12 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 622289 | 93.4 % | 275525 | 18 | 34572 | 02/12/2026 | 19/12/2026 |
| en | 32292 | 4.8 % | 10077 | 14 | 2307 | 03/12/2026 | 19/12/2026 |
| hu | 7668 | 1.2 % | 7668 | 1 | 7668 | 13/12/2026 | 13/12/2026 |
| de | 1160 | 0.2 % | 617 | 12 | 97 | 03/12/2026 | 17/12/2026 |
| cs | 1091 | 0.2 % | 1091 | 1 | 1091 | 14/12/2026 | 14/12/2026 |
| es | 1048 | 0.2 % | 1012 | 5 | 210 | 11/12/2026 | 16/12/2026 |
| pl | 249 | < 0.1 % | 0 | 1 | 249 | 03/12/2026 | 03/12/2026 |
| ja | 106 | < 0.1 % | 106 | 1 | 106 | 16/12/2026 | 16/12/2026 |
| zh | 77 | < 0.1 % | 0 | 1 | 77 | 07/12/2026 | 07/12/2026 |
| tr | 61 | < 0.1 % | 61 | 1 | 61 | 16/12/2026 | 16/12/2026 |
| pt | 57 | < 0.1 % | 0 | 1 | 57 | 08/12/2026 | 08/12/2026 |
| mk | 30 | < 0.1 % | 30 | 1 | 30 | 17/12/2026 | 17/12/2026 |

### Pages in generated books per hour / Pages des livres générés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per hour (UTC) 17/12 04h - 19/12 03h"
    x-axis ["17/12", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "18/12", "01", "02", "03", "04", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "19/12", "01​", "02​", "03​"]
    y-axis "Pages" 0 --> 14960
    bar [590, 111, 295, 0, 13008, 4336, 11199, 6255, 2033, 0, 1871, 744, 0, 8459, 5549, 0, 0, 0, 0, 2344, 0, 0, 1116, 6732, 0, 0, 0, 4, 8064, 0, 688, 3458, 0, 0, 5489, 3745, 1693, 1240, 0, 394, 0, 5541, 197, 6056, 0, 334, 5452, 8288]
```

### Pages in generated books per day / Pages des livres générés par jour (18 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 19/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 30555, 52857, 43482, 53783, 29994, 57580, 44417, 14074]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 766048
    bar [666128]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | hu | de | cs | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-19T03 | 8288 | 8178 | 110 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T02 | 5452 | 5452 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T01 | 334 | 334 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T23 | 6056 | 6056 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T22 | 197 | 197 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T21 | 5541 | 5541 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T19 | 394 | 394 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T17 | 1240 | 1240 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T16 | 1693 | 1693 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T15 | 3745 | 3745 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T14 | 5489 | 5489 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T11 | 3458 | 3458 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T10 | 688 | 688 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T08 | 8064 | 8064 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T07 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T03 | 6732 | 6732 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T02 | 1116 | 1116 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T23 | 2344 | 2344 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T18 | 5549 | 5549 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T17 | 8459 | 8459 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T15 | 744 | 231 | 513 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T14 | 1871 | 0 | 1871 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T12 | 2033 | 2003 | 0 | 0 | 0 | 0 | 0 | 30 |
| 2026-12-17T11 | 6255 | 6255 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T10 | 11199 | 10989 | 5 | 0 | 205 | 0 | 0 | 0 |
| 2026-12-17T09 | 4336 | 4336 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T08 | 13008 | 13008 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T06 | 295 | 295 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T05 | 111 | 111 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T04 | 590 | 590 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (18 days) / Par jour (18 jours)</summary>

| Period / Période | Total | fr | en | hu | de | cs | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-19 | 14074 | 13964 | 110 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18 | 44417 | 44417 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17 | 57580 | 54956 | 2389 | 0 | 205 | 0 | 0 | 30 |
| 2026-12-16 | 29994 | 28419 | 1141 | 0 | 0 | 0 | 267 | 167 |
| 2026-12-15 | 53783 | 52969 | 800 | 0 | 0 | 0 | 14 | 0 |
| 2026-12-14 | 43482 | 41504 | 367 | 0 | 2 | 1091 | 518 | 0 |
| 2026-12-13 | 52857 | 39296 | 5270 | 7668 | 410 | 0 | 213 | 0 |
| 2026-12-12 | 30555 | 29901 | 622 | 0 | 32 | 0 | 0 | 0 |
| 2026-12-11 | 45304 | 42032 | 3176 | 0 | 60 | 0 | 36 | 0 |
| 2026-12-10 | 24513 | 24513 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 45375 | 45291 | 76 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-08 | 17479 | 15478 | 1825 | 0 | 119 | 0 | 0 | 57 |
| 2026-12-07 | 61869 | 58543 | 3129 | 0 | 120 | 0 | 0 | 77 |
| 2026-12-06 | 37133 | 36993 | 112 | 0 | 28 | 0 | 0 | 0 |
| 2026-12-05 | 20191 | 20189 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-04 | 19318 | 9586 | 9624 | 0 | 108 | 0 | 0 | 0 |
| 2026-12-03 | 33440 | 29474 | 3651 | 0 | 66 | 0 | 0 | 249 |
| 2026-12-02 | 34764 | 34764 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | en | hu | de | cs | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 666128 | 622289 | 32292 | 7668 | 1160 | 1091 | 1048 | 580 |

### Interface language / Langue de l'interface (18 days / jours)

1332 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

1332 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 19/12/2026"
    x-axis ["fr", "zh", "en", "de", "es", "pt", "cs", "hu", "ja", "ar", "tr"]
    y-axis "Generations" 0 --> 1101
    bar [957, 272, 64, 14, 14, 3, 2, 2, 2, 1, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 957 | 71.8 % | 621972 | 650 | 18 |
| zh | 272 | 20.4 % | 6187 | 23 | 11 |
| en | 64 | 4.8 % | 30357 | 474 | 16 |
| de | 14 | 1.1 % | 2932 | 209 | 6 |
| es | 14 | 1.1 % | 1226 | 88 | 5 |
| pt | 3 | 0.2 % | 464 | 155 | 2 |
| cs | 2 | 0.2 % | 1091 | 546 | 1 |
| hu | 2 | 0.2 % | 7668 | 3834 | 1 |
| ja | 2 | 0.2 % | 106 | 53 | 1 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |
| tr | 1 | 0.1 % | 61 | 61 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-19T03 | 9 | 6 | 0 | 3 | 0 | 0 | 0 | 0 |
| 2026-12-19T02 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T01 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T23 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T22 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T21 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T19 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T17 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T16 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T15 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T14 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T11 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T10 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T08 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T07 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T03 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T02 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T23 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T18 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T17 | 15 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T15 | 4 | 3 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-17T14 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-17T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T12 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-17T11 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T10 | 13 | 12 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-17T09 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T08 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T06 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T05 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T04 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (18 days) / Par jour (18 jours)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-19 | 15 | 12 | 0 | 3 | 0 | 0 | 0 | 0 |
| 2026-12-18 | 71 | 71 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17 | 69 | 65 | 0 | 4 | 0 | 0 | 0 | 0 |
| 2026-12-16 | 57 | 49 | 0 | 4 | 0 | 1 | 0 | 3 |
| 2026-12-15 | 105 | 94 | 4 | 5 | 0 | 2 | 0 | 0 |
| 2026-12-14 | 83 | 66 | 8 | 2 | 0 | 5 | 0 | 2 |
| 2026-12-13 | 77 | 53 | 8 | 4 | 6 | 4 | 0 | 2 |
| 2026-12-12 | 50 | 34 | 10 | 6 | 0 | 0 | 0 | 0 |
| 2026-12-11 | 119 | 86 | 14 | 14 | 1 | 2 | 2 | 0 |
| 2026-12-10 | 51 | 49 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 48 | 42 | 4 | 1 | 0 | 0 | 0 | 1 |
| 2026-12-08 | 127 | 55 | 66 | 4 | 1 | 0 | 1 | 0 |
| 2026-12-07 | 187 | 68 | 116 | 2 | 1 | 0 | 0 | 0 |
| 2026-12-06 | 97 | 59 | 36 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-05 | 41 | 36 | 4 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-04 | 34 | 28 | 0 | 4 | 2 | 0 | 0 | 0 |
| 2026-12-03 | 68 | 59 | 0 | 6 | 3 | 0 | 0 | 0 |
| 2026-12-02 | 33 | 31 | 0 | 2 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 1332 | 957 | 272 | 64 | 14 | 14 | 3 | 8 |

### Sources by site / Provenance par site (18 days / jours)

77073 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

77073 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 19/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikiversity", "Wikisource", "Wikivoyage", "Web", "File"]
    y-axis "URLs" 0 --> 83729
    bar [72807, 3862, 166, 117, 104, 11, 4, 2]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 72807 | 94.5 % | 655746 | 9 |
| Wikibooks | 3862 | 5.0 % | 9227 | 5 |
| Commons | 166 | 0.2 % | 5931 | - |
| Wikiversity | 117 | 0.2 % | 315 | 2 |
| Wikisource | 104 | 0.1 % | 752 | 4 |
| Wikivoyage | 11 | < 0.1 % | 88 | 1 |
| Web | 4 | < 0.1 % | 4 | - |
| File / Fichier | 2 | < 0.1 % | 2 | - |

### Sources by site and language / Provenance par site et par langue (18 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 69197 | 89.8 % | 616561 |
| Wikipedia | en | 2697 | 3.5 % | 28980 |
| Wikibooks | en | 2672 | 3.5 % | 3132 |
| Wikibooks | fr | 965 | 1.3 % | 5174 |
| Wikipedia | hu | 600 | 0.8 % | 7668 |
| Wikipedia | cs | 170 | 0.2 % | 1091 |
| Commons | - | 166 | 0.2 % | 5931 |
| Wikibooks | pl | 126 | 0.2 % | 249 |
| Wikipedia | es | 108 | 0.1 % | 1048 |
| Wikiversity | de | 102 | 0.1 % | 232 |
| Wikisource | fr | 83 | 0.1 % | 554 |
| Wikibooks | de | 82 | 0.1 % | 611 |
| Wikibooks | tr | 17 | < 0.1 % | 61 |
| Wikisource | de | 16 | < 0.1 % | 112 |
| Wikiversity | en | 15 | < 0.1 % | 83 |
| Wikipedia | de | 13 | < 0.1 % | 205 |
| Wikivoyage | en | 11 | < 0.1 % | 88 |
| Wikipedia | ja | 9 | < 0.1 % | 106 |
| Wikipedia | mk | 7 | < 0.1 % | 30 |
| Wikipedia | pt | 6 | < 0.1 % | 57 |
| Web | - | 4 | < 0.1 % | 4 |
| Wikisource | zh | 4 | < 0.1 % | 77 |
| File / Fichier | - | 2 | < 0.1 % | 2 |
| Wikisource | en | 1 | < 0.1 % | 9 |

### URLs per hour / Adresses par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per hour (UTC) 17/12 04h - 19/12 03h"
    x-axis ["17/12", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "18/12", "01", "02", "03", "04", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "19/12", "01​", "02​", "03​"]
    y-axis "URLs" 0 --> 1591
    bar [34, 23, 17, 0, 672, 224, 747, 1007, 207, 0, 207, 59, 0, 1383, 410, 0, 0, 0, 0, 400, 0, 0, 48, 438, 0, 0, 0, 1, 344, 0, 113, 665, 0, 0, 504, 591, 261, 200, 0, 56, 0, 334, 28, 1144, 0, 88, 796, 1209]
```

### URLs per day / Adresses par jour (18 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 19/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19"]
    y-axis "URLs" 0 --> 10207
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 3512, 4639, 5694, 6389, 5173, 5432, 4727, 2093]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 88634
    bar [77073]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-19T03 | 1205 | 1194 | 0 | 0 | 0 | 0 | 11 | 0 |
| 2026-12-19T02 | 796 | 796 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T01 | 88 | 88 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T23 | 1144 | 1144 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T22 | 28 | 28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T21 | 334 | 314 | 20 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T19 | 56 | 56 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T17 | 200 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T16 | 261 | 261 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T15 | 591 | 591 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T14 | 504 | 504 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T11 | 665 | 665 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T10 | 113 | 113 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T08 | 344 | 344 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T07 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T03 | 438 | 438 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T02 | 48 | 48 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T23 | 400 | 400 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T18 | 410 | 410 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T17 | 1383 | 1383 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T15 | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T14 | 207 | 207 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T12 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T11 | 1007 | 1007 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T10 | 746 | 670 | 76 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T09 | 224 | 224 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T08 | 672 | 672 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T06 | 17 | 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T05 | 23 | 23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T04 | 34 | 34 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (18 days) / Par jour (18 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-19 | 2089 | 2078 | 0 | 0 | 0 | 0 | 11 | 0 |
| 2026-12-18 | 4727 | 4707 | 20 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17 | 5202 | 5126 | 76 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16 | 5066 | 5028 | 19 | 0 | 0 | 19 | 0 | 0 |
| 2026-12-15 | 6315 | 6303 | 8 | 4 | 0 | 0 | 0 | 0 |
| 2026-12-14 | 5658 | 5551 | 99 | 6 | 2 | 0 | 0 | 0 |
| 2026-12-13 | 4207 | 4169 | 28 | 4 | 4 | 1 | 0 | 1 |
| 2026-12-12 | 3454 | 3280 | 164 | 2 | 8 | 0 | 0 | 0 |
| 2026-12-11 | 6489 | 5686 | 766 | 10 | 19 | 8 | 0 | 0 |
| 2026-12-10 | 2090 | 2077 | 11 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 4444 | 4439 | 0 | 2 | 2 | 0 | 0 | 1 |
| 2026-12-08 | 2114 | 1997 | 51 | 54 | 12 | 0 | 0 | 0 |
| 2026-12-07 | 5806 | 5651 | 0 | 68 | 44 | 39 | 0 | 4 |
| 2026-12-06 | 3633 | 3492 | 76 | 12 | 24 | 29 | 0 | 0 |
| 2026-12-05 | 3000 | 2992 | 4 | 2 | 2 | 0 | 0 | 0 |
| 2026-12-04 | 1565 | 1533 | 24 | 0 | 0 | 8 | 0 | 0 |
| 2026-12-03 | 4303 | 4177 | 126 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | 2924 | 2924 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 73086 | 71210 | 1472 | 166 | 117 | 104 | 11 | 6 |

## 3. Books / Livres

### Pages per book / Pages par livre (1524 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 1524 | 283 | 506 | 3 | 4790 | 771455 |
| Articles | 1524 | 34 | 57 | 0 | 300 | 86237 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 19/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 402
    bar [328, 97, 227, 349, 279, 179, 65]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 1310 | 99.0 % |
| A5 portrait | 6 | 0.5 % |
| Letter portrait | 3 | 0.2 % |
| custom portrait | 3 | 0.2 % |
| A4 landscape | 1 | 0.1 % |

### Features used / Fonctions utilisées (1323 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (1323 of 1524) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (1323 sur 1524) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Subtitle / Sous-titre | 447 | 33.8 % |
| Chapters / Chapitres | 446 | 33.7 % |
| Author / Auteur | 207 | 15.6 % |
| Imported documents / Documents importés | 177 | 13.4 % |
| Documents by address / Documents par adresse | 175 | 13.2 % |
| Introduction | 109 | 8.2 % |
| Exploration of linked articles / Exploration des articles liés | 16 | 1.2 % |
| Cover colour / Couleur de couverture | 14 | 1.1 % |
| Cover font / Police de couverture | 13 | 1.0 % |
| Conclusion | 12 | 0.9 % |
| Back logo / Logo de dernière page | 11 | 0.8 % |
| No cover logo / Sans logo de couverture | 11 | 0.8 % |
| Back colour / Couleur de dernière page | 10 | 0.8 % |
| Cover image / Image de couverture | 8 | 0.6 % |
| Back image / Image de dernière page | 7 | 0.5 % |
| No table of contents / Sans table des matières | 7 | 0.5 % |
| Chapter description / Description de chapitre | 4 | 0.3 % |
| Custom margins / Marges modifiées | 4 | 0.3 % |
| Custom format / Format personnalisé | 3 | 0.2 % |
| Volumes | 2 | 0.2 % |
| Landscape / Paysage | 1 | 0.1 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |
| Sub-chapters / Sous-chapitres | 1 | 0.1 % |
| Binding margin / Marge de reliure | 0 | 0.0 % |
| Table of contents at the end / Table des matières à la fin | 0 | 0.0 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (1323) |
|---|--:|
| Subtitle / Sous-titre | 447 (33.8 %) |
| Chapters / Chapitres | 446 (33.7 %) |
| Author / Auteur | 207 (15.6 %) |
| Imported documents / Documents importés | 177 (13.4 %) |
| Documents by address / Documents par adresse | 175 (13.2 %) |
| Introduction | 109 (8.2 %) |
| Exploration of linked articles / Exploration des articles liés | 16 (1.2 %) |
| Cover colour / Couleur de couverture | 14 (1.1 %) |
| Cover font / Police de couverture | 13 (1.0 %) |
| Conclusion | 12 (0.9 %) |
| Back logo / Logo de dernière page | 11 (0.8 %) |
| No cover logo / Sans logo de couverture | 11 (0.8 %) |
| Back colour / Couleur de dernière page | 10 (0.8 %) |
| Cover image / Image de couverture | 8 (0.6 %) |
| Back image / Image de dernière page | 7 (0.5 %) |
| No table of contents / Sans table des matières | 7 (0.5 %) |
| Chapter description / Description de chapitre | 4 (0.3 %) |
| Custom margins / Marges modifiées | 4 (0.3 %) |
| Custom format / Format personnalisé | 3 (0.2 %) |
| Volumes | 2 (0.2 %) |
| Landscape / Paysage | 1 (0.1 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Sub-chapters / Sous-chapitres | 1 (0.1 %) |
| Binding margin / Marge de reliure | 0 (0.0 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |

### Repeated generations / Générations répétées (453 of 1323 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 137 |
| 3-10 s | 13 |
| 11-60 s | 156 |
| 1-10 min | 121 |
| > 10 min | 26 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 17/12 04h - 19/12 03h"
    x-axis ["17/12", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "18/12", "01", "02", "03", "04", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "19/12", "01​", "02​", "03​"]
    y-axis "Pages" 0 --> 15125
    bar [596, 120, 298, 0, 13152, 4384, 11254, 6336, 2048, 0, 1881, 757, 0, 8814, 5575, 0, 0, 0, 0, 2360, 0, 0, 1122, 6756, 0, 0, 0, 6, 8128, 0, 696, 3493, 0, 0, 5528, 3833, 1734, 1340, 0, 438, 0, 5568, 219, 6168, 0, 342, 5500, 8372]
```

### Pages of finished books per day / Pages des livres terminés par jour (30 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 19/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 31485, 53385, 44501, 54581, 30470, 58373, 45029, 14214]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 827315
    bar [52051, 719404]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-19T03 | 9 | 8372 | 1375 | 930 | 1375 | 1209 |
| 2026-12-19T02 | 4 | 5500 | 1375 | 1375 | 1375 | 796 |
| 2026-12-19T01 | 2 | 342 | 171 | 171 | 171 | 88 |
| 2026-12-19T00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T23 | 8 | 6168 | 771 | 771 | 771 | 1144 |
| 2026-12-18T22 | 1 | 219 | 219 | 219 | 219 | 28 |
| 2026-12-18T21 | 5 | 5568 | 146 | 1114 | 2692 | 334 |
| 2026-12-18T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T19 | 2 | 438 | 219 | 219 | 219 | 56 |
| 2026-12-18T18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T17 | 8 | 1340 | 168 | 168 | 219 | 200 |
| 2026-12-18T16 | 3 | 1734 | 727 | 578 | 727 | 261 |
| 2026-12-18T15 | 8 | 3833 | 727 | 479 | 727 | 591 |
| 2026-12-18T14 | 10 | 5528 | 596 | 553 | 596 | 504 |
| 2026-12-18T13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T11 | 7 | 3493 | 499 | 499 | 499 | 665 |
| 2026-12-18T10 | 2 | 696 | 348 | 348 | 499 | 113 |
| 2026-12-18T09 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T08 | 8 | 8128 | 1016 | 1016 | 1016 | 344 |
| 2026-12-18T07 | 1 | 6 | 6 | 6 | 6 | 1 |
| 2026-12-18T06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T03 | 6 | 6756 | 1126 | 1126 | 1126 | 438 |
| 2026-12-18T02 | 2 | 1122 | 561 | 561 | 561 | 48 |
| 2026-12-18T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-18T00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T23 | 2 | 2360 | 1180 | 1180 | 1180 | 400 |
| 2026-12-17T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T19 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T18 | 7 | 5575 | 594 | 796 | 2011 | 410 |
| 2026-12-17T17 | 15 | 8814 | 873 | 588 | 873 | 1383 |
| 2026-12-17T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T15 | 4 | 757 | 80 | 189 | 517 | 59 |
| 2026-12-17T14 | 1 | 1881 | 1881 | 1881 | 1881 | 207 |
| 2026-12-17T13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T12 | 2 | 2048 | 1024 | 1024 | 2011 | 207 |
| 2026-12-17T11 | 9 | 6336 | 777 | 704 | 777 | 1007 |
| 2026-12-17T10 | 13 | 11254 | 1219 | 866 | 1219 | 747 |
| 2026-12-17T09 | 2 | 4384 | 2192 | 2192 | 2192 | 224 |
| 2026-12-17T08 | 6 | 13152 | 2192 | 2192 | 2192 | 672 |
| 2026-12-17T07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T06 | 1 | 298 | 298 | 298 | 298 | 17 |
| 2026-12-17T05 | 1 | 120 | 120 | 120 | 120 | 23 |
| 2026-12-17T04 | 2 | 596 | 298 | 298 | 298 | 34 |

</details>

<details markdown="1">
<summary>Per day (30 days) / Par jour (30 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-19 | 15 | 14214 | 1375 | 948 | 1375 | 2093 |
| 2026-12-18 | 71 | 45029 | 596 | 634 | 2692 | 4727 |
| 2026-12-17 | 69 | 58373 | 777 | 846 | 2192 | 5432 |
| 2026-12-16 | 57 | 30470 | 377 | 535 | 2621 | 5173 |
| 2026-12-15 | 105 | 54581 | 424 | 520 | 1290 | 6385 |
| 2026-12-14 | 83 | 44501 | 397 | 536 | 1534 | 5688 |
| 2026-12-13 | 77 | 53385 | 277 | 693 | 3846 | 4634 |
| 2026-12-12 | 50 | 31485 | 232 | 630 | 1766 | 3510 |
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
| 2026-12 | 1385 | 719404 | 300 | 519 | 4790 | 81312 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-18: **267345** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-12T05":81,"2026-12-12T06":60,"2026-12-12T07":54,"2026-12-12T08":63,"2026-12-12T09":18,"2026-12-12T10":68,"2026-12-12T11":55,"2026-12-12T12":94,"2026-12-12T13":487,"2026-12-12T14":526,"2026-12-12T19":73,"2026-12-12T20":87,"2026-12-12T21":113,"2026-12-12T22":253,"2026-12-12T23":1619,"2026-12-13T00":468,"2026-12-13T01":278,"2026-12-13T02":291,"2026-12-13T03":102,"2026-12-13T04":45,"2026-12-13T05":162,"2026-12-13T06":1025,"2026-12-13T07":514,"2026-12-13T08":450,"2026-12-13T09":510,"2026-12-13T10":671,"2026-12-13T11":310,"2026-12-13T12":52,"2026-12-13T13":89,"2026-12-13T14":33,"2026-12-13T15":88,"2026-12-13T16":17,"2026-12-13T17":486,"2026-12-13T18":478,"2026-12-13T19":401,"2026-12-13T20":420,"2026-12-13T21":451,"2026-12-13T22":520,"2026-12-13T23":378,"2026-12-14T00":371,"2026-12-14T01":332,"2026-12-14T02":347,"2026-12-14T03":350,"2026-12-14T04":365,"2026-12-14T05":150,"2026-12-14T06":21,"2026-12-14T07":47,"2026-12-14T08":68,"2026-12-14T09":44,"2026-12-14T10":25,"2026-12-14T11":106,"2026-12-14T12":78,"2026-12-14T13":43,"2026-12-14T14":49,"2026-12-14T15":438,"2026-12-14T16":70,"2026-12-14T17":814,"2026-12-14T18":834,"2026-12-14T19":839,"2026-12-14T20":829,"2026-12-14T21":808,"2026-12-14T22":857,"2026-12-14T23":677,"2026-12-15T00":836,"2026-12-15T01":803,"2026-12-15T02":467,"2026-12-15T03":551,"2026-12-15T04":737,"2026-12-15T05":194,"2026-12-15T06":67,"2026-12-15T07":64,"2026-12-15T08":44,"2026-12-15T09":99,"2026-12-15T10":36,"2026-12-15T11":46,"2026-12-15T12":39,"2026-12-15T13":40,"2026-12-15T14":20,"2026-12-15T15":49,"2026-12-15T16":104,"2026-12-15T17":753,"2026-12-15T18":628,"2026-12-15T19":631,"2026-12-15T20":643,"2026-12-15T21":648,"2026-12-15T22":618,"2026-12-15T23":640,"2026-12-16T00":684,"2026-12-16T01":574,"2026-12-16T02":658,"2026-12-16T03":413,"2026-12-16T04":603,"2026-12-16T05":74,"2026-12-16T06":26,"2026-12-16T07":35,"2026-12-16T08":31,"2026-12-16T09":73,"2026-12-16T10":87,"2026-12-16T11":69,"2026-12-16T17":193,"2026-12-16T18":599,"2026-12-16T19":521,"2026-12-16T20":438,"2026-12-16T21":441,"2026-12-16T22":432,"2026-12-16T23":492,"2026-12-17T00":357,"2026-12-17T01":440,"2026-12-17T02":385,"2026-12-17T03":347,"2026-12-17T04":292,"2026-12-17T05":252,"2026-12-17T06":302,"2026-12-17T07":76,"2026-12-17T08":71,"2026-12-17T09":40,"2026-12-17T10":185,"2026-12-17T11":50,"2026-12-17T12":78,"2026-12-17T13":54,"2026-12-17T14":312,"2026-12-17T15":88,"2026-12-17T16":57,"2026-12-17T17":523,"2026-12-17T18":478,"2026-12-17T19":480,"2026-12-17T20":443,"2026-12-17T21":478,"2026-12-17T22":468,"2026-12-17T23":459,"2026-12-18T00":397,"2026-12-18T01":297,"2026-12-18T02":326,"2026-12-18T03":287,"2026-12-18T04":403,"2026-12-18T05":340,"2026-12-18T06":44,"2026-12-18T07":38,"2026-12-18T08":65,"2026-12-18T09":83,"2026-12-18T10":93,"2026-12-18T11":52,"2026-12-18T12":40,"2026-12-18T13":60,"2026-12-18T14":24,"2026-12-18T15":55,"2026-12-18T16":157,"2026-12-18T17":451,"2026-12-18T18":326,"2026-12-18T19":379,"2026-12-18T20":339,"2026-12-18T21":367,"2026-12-18T22":333,"2026-12-18T23":387,"2026-12-19T00":344,"2026-12-19T01":294,"2026-12-19T02":416,"2026-12-19T03":318,"2026-12-19T04":651,"2026-12-19T05":502}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 17/12 06h - 19/12 05h"
    x-axis ["17/12", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "18/12", "01", "02", "03", "04", "05", "06", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "19/12", "01​", "02​", "03​", "04​", "05​"]
    y-axis "Hits" 0 --> 749
    bar [302, 76, 71, 40, 185, 50, 78, 54, 312, 88, 57, 523, 478, 480, 443, 478, 468, 459, 397, 297, 326, 287, 403, 340, 44, 38, 65, 83, 93, 52, 40, 60, 24, 55, 157, 451, 326, 379, 339, 367, 333, 387, 344, 294, 416, 318, 651, 502]
```

### Daily hits / Hits par jour (48 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 18/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539, 3905, 4775, 4767, 4639, 4076, 3821, 2921]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 283018
    bar [21243, 246102]
```
