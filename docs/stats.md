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
    title "Hourly generations (UTC) 18/12 02h - 20/12 01h"
    x-axis ["18/12", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "19/12", "01", "02", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "20/12", "01​"]
    y-axis "Generations" 0 --> 17
    bar [2, 6, 2, 0, 0, 1, 8, 0, 2, 7, 0, 0, 10, 8, 3, 8, 0, 2, 0, 5, 1, 9, 0, 2, 4, 9, 0, 0, 2, 0, 2, 0, 2, 0, 3, 1, 0, 10, 1, 2, 0, 14, 10, 4, 0, 0, 0, 2]
```

### Daily PDF generations / Générations de PDF par jour (32 days)

Since 2026-11-19: **2048** generations, 1608 finished, 42 with an error, 398 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **2048** générations, 1608 terminées, 42 en erreur, 398 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 20/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20​"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 71, 98, 95, 125, 59, 72, 74, 66, 2]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 2157
    bar [173, 1875]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (19 days / jours)

712328 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

712328 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 20/12/2026"
    x-axis ["fr", "en", "hu", "de", "cs", "es", "pl", "ja", "zh", "tr", "pt", "mk"]
    y-axis "Pages" 0 --> 763743
    bar [664124, 36268, 8052, 1165, 1091, 1048, 249, 106, 77, 61, 57, 30]
```

### Statistics by language / Statistiques par langue (19 days / jours)

12 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 664124 | 93.2 % | 278064 | 19 | 34954 | 02/12/2026 | 20/12/2026 |
| en | 36268 | 5.1 % | 8783 | 14 | 2591 | 03/12/2026 | 19/12/2026 |
| hu | 8052 | 1.1 % | 384 | 2 | 4026 | 13/12/2026 | 19/12/2026 |
| de | 1165 | 0.2 % | 212 | 13 | 90 | 03/12/2026 | 19/12/2026 |
| cs | 1091 | 0.2 % | 1091 | 1 | 1091 | 14/12/2026 | 14/12/2026 |
| es | 1048 | 0.1 % | 799 | 5 | 210 | 11/12/2026 | 16/12/2026 |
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
    title "Pages in generated books per hour (UTC) 18/12 02h - 20/12 01h"
    x-axis ["18/12", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "19/12", "01", "02", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "20/12", "01​"]
    y-axis "Pages" 0 --> 16605
    bar [1116, 6732, 0, 0, 0, 4, 8064, 0, 688, 3458, 0, 0, 5489, 3745, 1693, 1240, 0, 394, 0, 5541, 197, 6056, 0, 334, 5452, 8288, 0, 0, 3726, 0, 196, 0, 484, 0, 426, 84, 0, 5266, 384, 3892, 0, 14439, 13075, 4200, 0, 0, 0, 28]
```

### Pages in generated books per day / Pages des livres générés par jour (19 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 20/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 30555, 52857, 43482, 53783, 29994, 57580, 44417, 60246, 28]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 819178
    bar [712328]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | hu | de | cs | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-20T01 | 28 | 28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-20T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T21 | 4200 | 4200 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T20 | 13075 | 13075 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T19 | 14439 | 14434 | 0 | 0 | 5 | 0 | 0 | 0 |
| 2026-12-19T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T17 | 3892 | 0 | 3892 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T16 | 384 | 0 | 0 | 384 | 0 | 0 | 0 | 0 |
| 2026-12-19T15 | 5266 | 5266 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T13 | 84 | 0 | 84 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T12 | 426 | 426 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T10 | 484 | 484 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T08 | 196 | 196 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T06 | 3726 | 3726 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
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

</details>

<details markdown="1">
<summary>Per day (19 days) / Par jour (19 jours)</summary>

| Period / Période | Total | fr | en | hu | de | cs | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-20 | 28 | 28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19 | 60246 | 55771 | 4086 | 384 | 5 | 0 | 0 | 0 |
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
| 2026-12 | 712328 | 664124 | 36268 | 8052 | 1165 | 1091 | 1048 | 580 |

### Interface language / Langue de l'interface (19 days / jours)

1385 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

1385 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 20/12/2026"
    x-axis ["fr", "zh", "en", "de", "es", "pt", "cs", "hu", "ja", "ar", "tr"]
    y-axis "Generations" 0 --> 1156
    bar [1005, 272, 68, 15, 14, 3, 2, 2, 2, 1, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 1005 | 72.6 % | 663807 | 661 | 19 |
| zh | 272 | 19.6 % | 6187 | 23 | 11 |
| en | 68 | 4.9 % | 34717 | 511 | 16 |
| de | 15 | 1.1 % | 2937 | 196 | 7 |
| es | 14 | 1.0 % | 1226 | 88 | 5 |
| pt | 3 | 0.2 % | 464 | 155 | 2 |
| cs | 2 | 0.1 % | 1091 | 546 | 1 |
| hu | 2 | 0.1 % | 7668 | 3834 | 1 |
| ja | 2 | 0.1 % | 106 | 53 | 1 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |
| tr | 1 | 0.1 % | 61 | 61 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-20T01 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-20T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T21 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T20 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T19 | 14 | 13 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2026-12-19T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T17 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-19T16 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-19T15 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T13 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-19T12 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T10 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T08 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T06 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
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

</details>

<details markdown="1">
<summary>Per day (19 days) / Par jour (19 jours)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-20 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19 | 66 | 58 | 0 | 7 | 1 | 0 | 0 | 0 |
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
| 2026-12 | 1385 | 1005 | 272 | 68 | 15 | 14 | 3 | 8 |

### Sources by site / Provenance par site (19 days / jours)

83049 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

83049 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 20/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikiversity", "Wikisource", "Wikivoyage", "Web", "File"]
    y-axis "URLs" 0 --> 90578
    bar [78763, 3882, 166, 117, 104, 11, 4, 2]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 78763 | 94.8 % | 701918 | 9 |
| Wikibooks | 3882 | 4.7 % | 9255 | 5 |
| Commons | 166 | 0.2 % | 5931 | - |
| Wikiversity | 117 | 0.1 % | 315 | 2 |
| Wikisource | 104 | 0.1 % | 752 | 4 |
| Wikivoyage | 11 | < 0.1 % | 88 | 1 |
| Web | 4 | < 0.1 % | 4 | - |
| File / Fichier | 2 | < 0.1 % | 2 | - |

### Sources by site and language / Provenance par site et par langue (19 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 74849 | 90.1 % | 658368 |
| Wikipedia | en | 2946 | 3.5 % | 32956 |
| Wikibooks | en | 2672 | 3.2 % | 3132 |
| Wikibooks | fr | 985 | 1.2 % | 5202 |
| Wikipedia | hu | 654 | 0.8 % | 8052 |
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
| Wikipedia | de | 14 | < 0.1 % | 210 |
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
    title "URLs per hour (UTC) 18/12 02h - 20/12 01h"
    x-axis ["18/12", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "19/12", "01", "02", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "20/12", "01​"]
    y-axis "URLs" 0 --> 2148
    bar [48, 438, 0, 0, 0, 1, 344, 0, 113, 665, 0, 0, 504, 591, 261, 200, 0, 56, 0, 334, 28, 1144, 0, 88, 796, 1209, 0, 0, 398, 0, 22, 0, 134, 0, 24, 2, 0, 1034, 54, 247, 0, 1867, 1700, 474, 0, 0, 0, 20]
```

### URLs per day / Adresses par jour (19 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 20/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20"]
    y-axis "URLs" 0 --> 10207
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 3512, 4639, 5694, 6389, 5173, 5432, 4727, 8049, 20]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 95507
    bar [83049]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-20T01 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-20T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T21 | 474 | 474 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T20 | 1700 | 1700 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T19 | 1866 | 1866 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T17 | 247 | 247 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T16 | 54 | 54 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T15 | 1034 | 1034 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T13 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T12 | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T10 | 134 | 134 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T08 | 22 | 22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T06 | 398 | 398 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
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

</details>

<details markdown="1">
<summary>Per day (19 days) / Par jour (19 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-20 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19 | 8044 | 8033 | 0 | 0 | 0 | 0 | 11 | 0 |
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
| 2026-12 | 79061 | 77165 | 1492 | 166 | 117 | 104 | 11 | 6 |

## 3. Books / Livres

### Pages per book / Pages par livre (1577 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 1577 | 295 | 519 | 3 | 4790 | 818382 |
| Articles | 1577 | 34 | 58 | 0 | 300 | 92213 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 20/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 412
    bar [331, 98, 232, 358, 288, 205, 65]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 1362 | 99.0 % |
| A5 portrait | 6 | 0.4 % |
| Letter portrait | 4 | 0.3 % |
| custom portrait | 3 | 0.2 % |
| A4 landscape | 1 | 0.1 % |

### Features used / Fonctions utilisées (1376 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (1376 of 1577) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (1376 sur 1577) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Chapters / Chapitres | 484 | 35.2 % |
| Subtitle / Sous-titre | 464 | 33.7 % |
| Author / Auteur | 215 | 15.6 % |
| Imported documents / Documents importés | 177 | 12.9 % |
| Documents by address / Documents par adresse | 175 | 12.7 % |
| Introduction | 115 | 8.4 % |
| Exploration of linked articles / Exploration des articles liés | 17 | 1.2 % |
| Cover colour / Couleur de couverture | 14 | 1.0 % |
| Cover font / Police de couverture | 13 | 0.9 % |
| Conclusion | 12 | 0.9 % |
| Back logo / Logo de dernière page | 11 | 0.8 % |
| No cover logo / Sans logo de couverture | 11 | 0.8 % |
| Back colour / Couleur de dernière page | 10 | 0.7 % |
| Cover image / Image de couverture | 8 | 0.6 % |
| Back image / Image de dernière page | 7 | 0.5 % |
| No table of contents / Sans table des matières | 7 | 0.5 % |
| Chapter description / Description de chapitre | 4 | 0.3 % |
| Custom margins / Marges modifiées | 4 | 0.3 % |
| Custom format / Format personnalisé | 3 | 0.2 % |
| Volumes | 2 | 0.1 % |
| Landscape / Paysage | 1 | 0.1 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |
| Sub-chapters / Sous-chapitres | 1 | 0.1 % |
| Binding margin / Marge de reliure | 0 | 0.0 % |
| Table of contents at the end / Table des matières à la fin | 0 | 0.0 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (1376) |
|---|--:|
| Chapters / Chapitres | 484 (35.2 %) |
| Subtitle / Sous-titre | 464 (33.7 %) |
| Author / Auteur | 215 (15.6 %) |
| Imported documents / Documents importés | 177 (12.9 %) |
| Documents by address / Documents par adresse | 175 (12.7 %) |
| Introduction | 115 (8.4 %) |
| Exploration of linked articles / Exploration des articles liés | 17 (1.2 %) |
| Cover colour / Couleur de couverture | 14 (1.0 %) |
| Cover font / Police de couverture | 13 (0.9 %) |
| Conclusion | 12 (0.9 %) |
| Back logo / Logo de dernière page | 11 (0.8 %) |
| No cover logo / Sans logo de couverture | 11 (0.8 %) |
| Back colour / Couleur de dernière page | 10 (0.7 %) |
| Cover image / Image de couverture | 8 (0.6 %) |
| Back image / Image de dernière page | 7 (0.5 %) |
| No table of contents / Sans table des matières | 7 (0.5 %) |
| Chapter description / Description de chapitre | 4 (0.3 %) |
| Custom margins / Marges modifiées | 4 (0.3 %) |
| Custom format / Format personnalisé | 3 (0.2 %) |
| Volumes | 2 (0.1 %) |
| Landscape / Paysage | 1 (0.1 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Sub-chapters / Sous-chapitres | 1 (0.1 %) |
| Binding margin / Marge de reliure | 0 (0.0 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |

### Repeated generations / Générations répétées (457 of 1376 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 137 |
| 3-10 s | 14 |
| 11-60 s | 158 |
| 1-10 min | 121 |
| > 10 min | 27 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 18/12 02h - 20/12 01h"
    x-axis ["18/12", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "19/12", "01", "02", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "20/12", "01​"]
    y-axis "Pages" 0 --> 16795
    bar [1122, 6756, 0, 0, 0, 6, 8128, 0, 696, 3493, 0, 0, 5528, 3833, 1734, 1340, 0, 438, 0, 5568, 219, 6168, 0, 342, 5500, 8372, 0, 0, 3754, 0, 206, 0, 492, 0, 435, 88, 0, 5528, 389, 3906, 0, 14604, 13215, 4272, 0, 0, 0, 38]
```

### Pages of finished books per day / Pages des livres terminés par jour (31 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 20/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 31485, 53385, 44501, 54581, 30470, 58373, 45029, 61103, 38]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 881281
    bar [52051, 766331]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-20T01 | 2 | 38 | 19 | 19 | 19 | 20 |
| 2026-12-20T00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T21 | 4 | 4272 | 1068 | 1068 | 1841 | 474 |
| 2026-12-19T20 | 10 | 13215 | 1322 | 1322 | 1492 | 1700 |
| 2026-12-19T19 | 14 | 14604 | 1151 | 1043 | 1492 | 1867 |
| 2026-12-19T18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T17 | 2 | 3906 | 1953 | 1953 | 1958 | 247 |
| 2026-12-19T16 | 1 | 389 | 389 | 389 | 389 | 54 |
| 2026-12-19T15 | 10 | 5528 | 578 | 553 | 578 | 1034 |
| 2026-12-19T14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T13 | 1 | 88 | 88 | 88 | 88 | 2 |
| 2026-12-19T12 | 3 | 435 | 145 | 145 | 145 | 24 |
| 2026-12-19T11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T10 | 2 | 492 | 246 | 246 | 246 | 134 |
| 2026-12-19T09 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T08 | 2 | 206 | 103 | 103 | 103 | 22 |
| 2026-12-19T07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T06 | 2 | 3754 | 1877 | 1877 | 1877 | 398 |
| 2026-12-19T05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19T04 | 0 | 0 | 0 | 0 | 0 | 0 |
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

</details>

<details markdown="1">
<summary>Per day (31 days) / Par jour (31 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-20 | 2 | 38 | 19 | 19 | 19 | 20 |
| 2026-12-19 | 66 | 61103 | 1151 | 926 | 1958 | 8049 |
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
| 2026-12 | 1438 | 766331 | 302 | 533 | 4790 | 87288 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-19: **270546** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-13T05":162,"2026-12-13T06":1025,"2026-12-13T07":514,"2026-12-13T08":450,"2026-12-13T09":510,"2026-12-13T10":671,"2026-12-13T11":310,"2026-12-13T12":52,"2026-12-13T13":89,"2026-12-13T14":33,"2026-12-13T15":88,"2026-12-13T16":17,"2026-12-13T17":486,"2026-12-13T18":478,"2026-12-13T19":401,"2026-12-13T20":420,"2026-12-13T21":451,"2026-12-13T22":520,"2026-12-13T23":378,"2026-12-14T00":371,"2026-12-14T01":332,"2026-12-14T02":347,"2026-12-14T03":350,"2026-12-14T04":365,"2026-12-14T05":150,"2026-12-14T06":21,"2026-12-14T07":47,"2026-12-14T08":68,"2026-12-14T09":44,"2026-12-14T10":25,"2026-12-14T11":106,"2026-12-14T12":78,"2026-12-14T13":43,"2026-12-14T14":49,"2026-12-14T15":438,"2026-12-14T16":70,"2026-12-14T17":814,"2026-12-14T18":834,"2026-12-14T19":839,"2026-12-14T20":829,"2026-12-14T21":808,"2026-12-14T22":857,"2026-12-14T23":677,"2026-12-15T00":836,"2026-12-15T01":803,"2026-12-15T02":467,"2026-12-15T03":551,"2026-12-15T04":737,"2026-12-15T05":194,"2026-12-15T06":67,"2026-12-15T07":64,"2026-12-15T08":44,"2026-12-15T09":99,"2026-12-15T10":36,"2026-12-15T11":46,"2026-12-15T12":39,"2026-12-15T13":40,"2026-12-15T14":20,"2026-12-15T15":49,"2026-12-15T16":104,"2026-12-15T17":753,"2026-12-15T18":628,"2026-12-15T19":631,"2026-12-15T20":643,"2026-12-15T21":648,"2026-12-15T22":618,"2026-12-15T23":640,"2026-12-16T00":684,"2026-12-16T01":574,"2026-12-16T02":658,"2026-12-16T03":413,"2026-12-16T04":603,"2026-12-16T05":74,"2026-12-16T06":26,"2026-12-16T07":35,"2026-12-16T08":31,"2026-12-16T09":73,"2026-12-16T10":87,"2026-12-16T11":69,"2026-12-16T17":193,"2026-12-16T18":599,"2026-12-16T19":521,"2026-12-16T20":438,"2026-12-16T21":441,"2026-12-16T22":432,"2026-12-16T23":492,"2026-12-17T00":357,"2026-12-17T01":440,"2026-12-17T02":385,"2026-12-17T03":347,"2026-12-17T04":292,"2026-12-17T05":252,"2026-12-17T06":302,"2026-12-17T07":76,"2026-12-17T08":71,"2026-12-17T09":40,"2026-12-17T10":185,"2026-12-17T11":50,"2026-12-17T12":78,"2026-12-17T13":54,"2026-12-17T14":312,"2026-12-17T15":88,"2026-12-17T16":57,"2026-12-17T17":523,"2026-12-17T18":478,"2026-12-17T19":480,"2026-12-17T20":443,"2026-12-17T21":478,"2026-12-17T22":468,"2026-12-17T23":459,"2026-12-18T00":397,"2026-12-18T01":297,"2026-12-18T02":326,"2026-12-18T03":287,"2026-12-18T04":403,"2026-12-18T05":340,"2026-12-18T06":44,"2026-12-18T07":38,"2026-12-18T08":65,"2026-12-18T09":83,"2026-12-18T10":93,"2026-12-18T11":52,"2026-12-18T12":40,"2026-12-18T13":60,"2026-12-18T14":24,"2026-12-18T15":55,"2026-12-18T16":157,"2026-12-18T17":451,"2026-12-18T18":326,"2026-12-18T19":379,"2026-12-18T20":339,"2026-12-18T21":367,"2026-12-18T22":333,"2026-12-18T23":387,"2026-12-19T00":344,"2026-12-19T01":294,"2026-12-19T02":416,"2026-12-19T03":318,"2026-12-19T04":651,"2026-12-19T05":616,"2026-12-19T06":39,"2026-12-19T07":32,"2026-12-19T08":43,"2026-12-19T09":20,"2026-12-19T10":30,"2026-12-19T11":37,"2026-12-19T12":22,"2026-12-19T13":62,"2026-12-19T14":25,"2026-12-19T15":12,"2026-12-19T16":111,"2026-12-19T17":532,"2026-12-19T18":365,"2026-12-19T19":487,"2026-12-19T20":314,"2026-12-19T21":367,"2026-12-19T22":357,"2026-12-19T23":367,"2026-12-20T00":337,"2026-12-20T01":396,"2026-12-20T02":277,"2026-12-20T03":305,"2026-12-20T04":516,"2026-12-20T05":44}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 18/12 06h - 20/12 05h"
    x-axis ["18/12", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "19/12", "01", "02", "03", "04", "05", "06", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "20/12", "01​", "02​", "03​", "04​", "05​"]
    y-axis "Hits" 0 --> 749
    bar [44, 38, 65, 83, 93, 52, 40, 60, 24, 55, 157, 451, 326, 379, 339, 367, 333, 387, 344, 294, 416, 318, 651, 616, 39, 32, 43, 20, 30, 37, 22, 62, 25, 12, 111, 532, 365, 487, 314, 367, 357, 367, 337, 396, 277, 305, 516, 44]
```

### Daily hits / Hits par jour (49 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 19/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539, 3905, 4775, 4767, 4639, 4076, 3821, 2921, 3201]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 286699
    bar [21243, 249303]
```
