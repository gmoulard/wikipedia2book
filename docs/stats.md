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
    title "Hourly generations (UTC) 16/12 05h - 18/12 04h"
    x-axis ["16/12", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "17/12", "01", "02", "03", "04", "05", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "18/12", "01​", "02​", "03​", "04​"]
    y-axis "Generations" 0 --> 18
    bar [1, 13, 3, 2, 1, 4, 2, 0, 0, 0, 1, 9, 9, 4, 3, 3, 0, 0, 4, 3, 1, 0, 2, 2, 1, 1, 0, 6, 2, 14, 9, 2, 0, 1, 4, 0, 15, 7, 0, 0, 0, 0, 2, 0, 0, 2, 6, 2]
```

### Daily PDF generations / Générations de PDF par jour (30 days)

Since 2026-11-19: **1916** generations, 1477 finished, 41 with an error, 398 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **1916** générations, 1477 terminées, 41 en erreur, 398 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 18/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 71, 98, 95, 125, 59, 72, 10]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 2005
    bar [173, 1743]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (17 days / jours)

615485 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

615485 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 18/12/2026"
    x-axis ["fr", "en", "hu", "de", "cs", "es", "pl", "ja", "zh", "tr", "pt", "mk"]
    y-axis "Pages" 0 --> 657520
    bar [571756, 32182, 7668, 1160, 1091, 1048, 249, 106, 77, 61, 57, 30]
```

### Statistics by language / Statistiques par langue (17 days / jours)

12 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 571756 | 92.9 % | 254893 | 17 | 33633 | 02/12/2026 | 18/12/2026 |
| en | 32182 | 5.2 % | 10589 | 13 | 2476 | 03/12/2026 | 17/12/2026 |
| hu | 7668 | 1.2 % | 7668 | 1 | 7668 | 13/12/2026 | 13/12/2026 |
| de | 1160 | 0.2 % | 649 | 12 | 97 | 03/12/2026 | 17/12/2026 |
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
    title "Pages in generated books per hour (UTC) 16/12 04h - 18/12 03h"
    x-axis ["16/12", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "17/12", "01", "02", "03", "04", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "18/12", "01​", "02​", "03​"]
    y-axis "Pages" 0 --> 14960
    bar [0, 916, 3749, 348, 1832, 173, 810, 136, 0, 0, 0, 431, 6355, 6671, 146, 39, 7692, 0, 0, 696, 295, 295, 0, 196, 590, 111, 295, 0, 13008, 4336, 11199, 6255, 2033, 0, 1871, 744, 0, 8459, 5549, 0, 0, 0, 0, 2344, 0, 0, 1116, 6732]
```

### Pages in generated books per day / Pages des livres générés par jour (17 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 18/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 30555, 52857, 43482, 53783, 29994, 57580, 7848]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 707808
    bar [615485]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | hu | de | cs | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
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
| 2026-12-17T03 | 196 | 196 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T01 | 295 | 295 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T00 | 295 | 295 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T23 | 696 | 590 | 0 | 0 | 0 | 0 | 0 | 106 |
| 2026-12-16T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T20 | 7692 | 7692 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T19 | 39 | 0 | 39 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T18 | 146 | 20 | 65 | 0 | 0 | 0 | 0 | 61 |
| 2026-12-16T17 | 6671 | 6671 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T16 | 6355 | 6088 | 0 | 0 | 0 | 0 | 267 | 0 |
| 2026-12-16T15 | 431 | 0 | 431 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T11 | 136 | 136 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T10 | 810 | 204 | 606 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T09 | 173 | 173 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T08 | 1832 | 1832 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T07 | 348 | 348 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T06 | 3749 | 3749 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T05 | 916 | 916 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (17 days) / Par jour (17 jours)</summary>

| Period / Période | Total | fr | en | hu | de | cs | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-18 | 7848 | 7848 | 0 | 0 | 0 | 0 | 0 | 0 |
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
| 2026-12 | 615485 | 571756 | 32182 | 7668 | 1160 | 1091 | 1048 | 580 |

### Interface language / Langue de l'interface (17 days / jours)

1254 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

1254 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 18/12/2026"
    x-axis ["fr", "zh", "en", "de", "es", "pt", "cs", "hu", "ja", "ar", "tr"]
    y-axis "Generations" 0 --> 1015
    bar [882, 272, 61, 14, 14, 3, 2, 2, 2, 1, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 882 | 70.3 % | 571439 | 648 | 17 |
| zh | 272 | 21.7 % | 6187 | 23 | 11 |
| en | 61 | 4.9 % | 30247 | 496 | 15 |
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
| 2026-12-17T03 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T01 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T00 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T23 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| 2026-12-16T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T20 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T19 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-16T18 | 4 | 2 | 0 | 1 | 0 | 0 | 0 | 1 |
| 2026-12-16T17 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T16 | 9 | 8 | 0 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-16T15 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-16T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T11 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T10 | 4 | 3 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-16T09 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T08 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T07 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T06 | 13 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T05 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (17 days) / Par jour (17 jours)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-18 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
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
| 2026-12 | 1254 | 882 | 272 | 61 | 14 | 14 | 3 | 8 |

### Sources by site / Provenance par site (17 days / jours)

70739 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

70739 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 18/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikiversity", "Wikisource", "Web", "File"]
    y-axis "URLs" 0 --> 76480
    bar [66504, 3842, 166, 117, 104, 4, 2]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 66504 | 94.0 % | 605219 | 9 |
| Wikibooks | 3842 | 5.4 % | 9199 | 5 |
| Commons | 166 | 0.2 % | 5931 | - |
| Wikiversity | 117 | 0.2 % | 315 | 2 |
| Wikisource | 104 | 0.1 % | 752 | 4 |
| Web | 4 | < 0.1 % | 4 | - |
| File / Fichier | 2 | < 0.1 % | 2 | - |

### Sources by site and language / Provenance par site et par langue (17 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 62898 | 88.9 % | 566056 |
| Wikipedia | en | 2693 | 3.8 % | 28958 |
| Wikibooks | en | 2672 | 3.8 % | 3132 |
| Wikibooks | fr | 945 | 1.3 % | 5146 |
| Wikipedia | hu | 600 | 0.8 % | 7668 |
| Wikipedia | cs | 170 | 0.2 % | 1091 |
| Commons | - | 166 | 0.2 % | 5931 |
| Wikibooks | pl | 126 | 0.2 % | 249 |
| Wikipedia | es | 108 | 0.2 % | 1048 |
| Wikiversity | de | 102 | 0.1 % | 232 |
| Wikisource | fr | 83 | 0.1 % | 554 |
| Wikibooks | de | 82 | 0.1 % | 611 |
| Wikibooks | tr | 17 | < 0.1 % | 61 |
| Wikisource | de | 16 | < 0.1 % | 112 |
| Wikiversity | en | 15 | < 0.1 % | 83 |
| Wikipedia | de | 13 | < 0.1 % | 205 |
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
    title "URLs per hour (UTC) 16/12 04h - 18/12 03h"
    x-axis ["16/12", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "17/12", "01", "02", "03", "04", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "18/12", "01​", "02​", "03​"]
    y-axis "URLs" 0 --> 2035
    bar [0, 196, 580, 30, 392, 19, 79, 18, 0, 0, 0, 35, 1384, 1769, 26, 2, 600, 0, 0, 43, 17, 17, 0, 8, 34, 23, 17, 0, 672, 224, 747, 1007, 207, 0, 207, 59, 0, 1383, 410, 0, 0, 0, 0, 400, 0, 0, 48, 438]
```

### URLs per day / Adresses par jour (17 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 18/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18"]
    y-axis "URLs" 0 --> 10207
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 3512, 4639, 5694, 6389, 5173, 5432, 486]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 81350
    bar [70739]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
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
| 2026-12-17T03 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T01 | 17 | 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T00 | 17 | 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T23 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T20 | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T19 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T18 | 22 | 5 | 17 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T17 | 1769 | 1769 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T16 | 1367 | 1367 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T15 | 35 | 35 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T11 | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T10 | 27 | 27 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T09 | 19 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| 2026-12-16T08 | 392 | 392 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T07 | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T06 | 580 | 580 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T05 | 196 | 196 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (17 days) / Par jour (17 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-18 | 486 | 486 | 0 | 0 | 0 | 0 | 0 | 0 |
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
| 2026-12-07 | 5806 | 5651 | 0 | 68 | 44 | 39 | 4 | 0 |
| 2026-12-06 | 3633 | 3492 | 76 | 12 | 24 | 29 | 0 | 0 |
| 2026-12-05 | 3000 | 2992 | 4 | 2 | 2 | 0 | 0 | 0 |
| 2026-12-04 | 1565 | 1533 | 24 | 0 | 0 | 8 | 0 | 0 |
| 2026-12-03 | 4303 | 4177 | 126 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | 2924 | 2924 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 66756 | 64911 | 1452 | 166 | 117 | 104 | 4 | 2 |

## 3. Books / Livres

### Pages per book / Pages par livre (1446 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 1446 | 267 | 498 | 3 | 4790 | 720090 |
| Articles | 1446 | 34 | 55 | 0 | 300 | 79903 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 18/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 383
    bar [323, 93, 218, 333, 255, 161, 63]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 1232 | 99.0 % |
| A5 portrait | 6 | 0.5 % |
| Letter portrait | 3 | 0.2 % |
| custom portrait | 3 | 0.2 % |
| A4 landscape | 1 | 0.1 % |

### Features used / Fonctions utilisées (1245 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (1245 of 1446) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (1245 sur 1446) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Subtitle / Sous-titre | 409 | 32.9 % |
| Chapters / Chapitres | 400 | 32.1 % |
| Author / Auteur | 203 | 16.3 % |
| Imported documents / Documents importés | 177 | 14.2 % |
| Documents by address / Documents par adresse | 175 | 14.1 % |
| Introduction | 105 | 8.4 % |
| Exploration of linked articles / Exploration des articles liés | 15 | 1.2 % |
| Cover colour / Couleur de couverture | 13 | 1.0 % |
| Cover font / Police de couverture | 13 | 1.0 % |
| Conclusion | 12 | 1.0 % |
| Back logo / Logo de dernière page | 11 | 0.9 % |
| No cover logo / Sans logo de couverture | 11 | 0.9 % |
| Back colour / Couleur de dernière page | 10 | 0.8 % |
| Cover image / Image de couverture | 8 | 0.6 % |
| Back image / Image de dernière page | 7 | 0.6 % |
| No table of contents / Sans table des matières | 7 | 0.6 % |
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

| Feature / Fonction | 2026-12 (1245) |
|---|--:|
| Subtitle / Sous-titre | 409 (32.9 %) |
| Chapters / Chapitres | 400 (32.1 %) |
| Author / Auteur | 203 (16.3 %) |
| Imported documents / Documents importés | 177 (14.2 %) |
| Documents by address / Documents par adresse | 175 (14.1 %) |
| Introduction | 105 (8.4 %) |
| Exploration of linked articles / Exploration des articles liés | 15 (1.2 %) |
| Cover colour / Couleur de couverture | 13 (1.0 %) |
| Cover font / Police de couverture | 13 (1.0 %) |
| Conclusion | 12 (1.0 %) |
| Back logo / Logo de dernière page | 11 (0.9 %) |
| No cover logo / Sans logo de couverture | 11 (0.9 %) |
| Back colour / Couleur de dernière page | 10 (0.8 %) |
| Cover image / Image de couverture | 8 (0.6 %) |
| Back image / Image de dernière page | 7 (0.6 %) |
| No table of contents / Sans table des matières | 7 (0.6 %) |
| Chapter description / Description de chapitre | 4 (0.3 %) |
| Custom margins / Marges modifiées | 4 (0.3 %) |
| Custom format / Format personnalisé | 3 (0.2 %) |
| Volumes | 2 (0.2 %) |
| Landscape / Paysage | 1 (0.1 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Sub-chapters / Sous-chapitres | 1 (0.1 %) |
| Binding margin / Marge de reliure | 0 (0.0 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |

### Repeated generations / Générations répétées (434 of 1245 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 136 |
| 3-10 s | 12 |
| 11-60 s | 146 |
| 1-10 min | 115 |
| > 10 min | 25 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 16/12 04h - 18/12 03h"
    x-axis ["16/12", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "17/12", "01", "02", "03", "04", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "18/12", "01​", "02​", "03​"]
    y-axis "Pages" 0 --> 15125
    bar [0, 924, 3829, 357, 1848, 176, 824, 142, 0, 0, 0, 435, 6418, 6743, 161, 42, 7863, 0, 0, 708, 298, 298, 0, 202, 596, 120, 298, 0, 13152, 4384, 11254, 6336, 2048, 0, 1881, 757, 0, 8814, 5575, 0, 0, 0, 0, 2360, 0, 0, 1122, 6756]
```

### Pages of finished books per day / Pages des livres terminés par jour (29 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 18/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 31485, 53385, 44501, 54581, 30470, 58373, 7878]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 768245
    bar [52051, 668039]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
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
| 2026-12-17T03 | 2 | 202 | 101 | 101 | 101 | 8 |
| 2026-12-17T02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17T01 | 1 | 298 | 298 | 298 | 298 | 17 |
| 2026-12-17T00 | 1 | 298 | 298 | 298 | 298 | 17 |
| 2026-12-16T23 | 4 | 708 | 184 | 177 | 298 | 43 |
| 2026-12-16T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T20 | 3 | 7863 | 2621 | 2621 | 2621 | 600 |
| 2026-12-16T19 | 1 | 42 | 42 | 42 | 42 | 2 |
| 2026-12-16T18 | 4 | 161 | 39 | 40 | 69 | 26 |
| 2026-12-16T17 | 9 | 6743 | 713 | 749 | 876 | 1769 |
| 2026-12-16T16 | 9 | 6418 | 876 | 713 | 876 | 1384 |
| 2026-12-16T15 | 1 | 435 | 435 | 435 | 435 | 35 |
| 2026-12-16T14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16T11 | 2 | 142 | 71 | 71 | 71 | 18 |
| 2026-12-16T10 | 4 | 824 | 71 | 206 | 611 | 79 |
| 2026-12-16T09 | 1 | 176 | 176 | 176 | 176 | 19 |
| 2026-12-16T08 | 2 | 1848 | 924 | 924 | 924 | 392 |
| 2026-12-16T07 | 3 | 357 | 119 | 119 | 119 | 30 |
| 2026-12-16T06 | 13 | 3829 | 377 | 295 | 377 | 580 |
| 2026-12-16T05 | 1 | 924 | 924 | 924 | 924 | 196 |
| 2026-12-16T04 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (29 days) / Par jour (29 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-18 | 8 | 7878 | 1126 | 985 | 1126 | 486 |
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
| 2026-12 | 1307 | 668039 | 298 | 511 | 4790 | 74978 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-17: **264424** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-11T05":172,"2026-12-11T06":116,"2026-12-11T07":127,"2026-12-11T08":71,"2026-12-11T09":40,"2026-12-11T10":21,"2026-12-11T11":23,"2026-12-11T12":24,"2026-12-11T13":111,"2026-12-11T14":173,"2026-12-11T15":130,"2026-12-11T16":104,"2026-12-11T17":496,"2026-12-11T18":406,"2026-12-11T19":458,"2026-12-11T20":434,"2026-12-11T21":476,"2026-12-11T22":411,"2026-12-11T23":432,"2026-12-12T00":389,"2026-12-12T01":447,"2026-12-12T02":255,"2026-12-12T03":249,"2026-12-12T04":456,"2026-12-12T05":81,"2026-12-12T06":60,"2026-12-12T07":54,"2026-12-12T08":63,"2026-12-12T09":18,"2026-12-12T10":68,"2026-12-12T11":55,"2026-12-12T12":94,"2026-12-12T13":487,"2026-12-12T14":526,"2026-12-12T19":73,"2026-12-12T20":87,"2026-12-12T21":113,"2026-12-12T22":253,"2026-12-12T23":1619,"2026-12-13T00":468,"2026-12-13T01":278,"2026-12-13T02":291,"2026-12-13T03":102,"2026-12-13T04":45,"2026-12-13T05":162,"2026-12-13T06":1025,"2026-12-13T07":514,"2026-12-13T08":450,"2026-12-13T09":510,"2026-12-13T10":671,"2026-12-13T11":310,"2026-12-13T12":52,"2026-12-13T13":89,"2026-12-13T14":33,"2026-12-13T15":88,"2026-12-13T16":17,"2026-12-13T17":486,"2026-12-13T18":478,"2026-12-13T19":401,"2026-12-13T20":420,"2026-12-13T21":451,"2026-12-13T22":520,"2026-12-13T23":378,"2026-12-14T00":371,"2026-12-14T01":332,"2026-12-14T02":347,"2026-12-14T03":350,"2026-12-14T04":365,"2026-12-14T05":150,"2026-12-14T06":21,"2026-12-14T07":47,"2026-12-14T08":68,"2026-12-14T09":44,"2026-12-14T10":25,"2026-12-14T11":106,"2026-12-14T12":78,"2026-12-14T13":43,"2026-12-14T14":49,"2026-12-14T15":438,"2026-12-14T16":70,"2026-12-14T17":814,"2026-12-14T18":834,"2026-12-14T19":839,"2026-12-14T20":829,"2026-12-14T21":808,"2026-12-14T22":857,"2026-12-14T23":677,"2026-12-15T00":836,"2026-12-15T01":803,"2026-12-15T02":467,"2026-12-15T03":551,"2026-12-15T04":737,"2026-12-15T05":194,"2026-12-15T06":67,"2026-12-15T07":64,"2026-12-15T08":44,"2026-12-15T09":99,"2026-12-15T10":36,"2026-12-15T11":46,"2026-12-15T12":39,"2026-12-15T13":40,"2026-12-15T14":20,"2026-12-15T15":49,"2026-12-15T16":104,"2026-12-15T17":753,"2026-12-15T18":628,"2026-12-15T19":631,"2026-12-15T20":643,"2026-12-15T21":648,"2026-12-15T22":618,"2026-12-15T23":640,"2026-12-16T00":684,"2026-12-16T01":574,"2026-12-16T02":658,"2026-12-16T03":413,"2026-12-16T04":603,"2026-12-16T05":74,"2026-12-16T06":26,"2026-12-16T07":35,"2026-12-16T08":31,"2026-12-16T09":73,"2026-12-16T10":87,"2026-12-16T11":69,"2026-12-16T17":193,"2026-12-16T18":599,"2026-12-16T19":521,"2026-12-16T20":438,"2026-12-16T21":441,"2026-12-16T22":432,"2026-12-16T23":492,"2026-12-17T00":357,"2026-12-17T01":440,"2026-12-17T02":385,"2026-12-17T03":347,"2026-12-17T04":292,"2026-12-17T05":252,"2026-12-17T06":302,"2026-12-17T07":76,"2026-12-17T08":71,"2026-12-17T09":40,"2026-12-17T10":185,"2026-12-17T11":50,"2026-12-17T12":78,"2026-12-17T13":54,"2026-12-17T14":312,"2026-12-17T15":88,"2026-12-17T16":57,"2026-12-17T17":523,"2026-12-17T18":478,"2026-12-17T19":480,"2026-12-17T20":443,"2026-12-17T21":478,"2026-12-17T22":468,"2026-12-17T23":459,"2026-12-18T00":397,"2026-12-18T01":297,"2026-12-18T02":326,"2026-12-18T03":287,"2026-12-18T04":403,"2026-12-18T05":294}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 16/12 06h - 18/12 05h"
    x-axis ["16/12", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "17/12", "01", "02", "03", "04", "05", "06", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "18/12", "01​", "02​", "03​", "04​", "05​"]
    y-axis "Hits" 0 --> 689
    bar [26, 35, 31, 73, 87, 69, 0, 0, 0, 0, 0, 193, 599, 521, 438, 441, 432, 492, 357, 440, 385, 347, 292, 252, 302, 76, 71, 40, 185, 50, 78, 54, 312, 88, 57, 523, 478, 480, 443, 478, 468, 459, 397, 297, 326, 287, 403, 294]
```

### Daily hits / Hits par jour (47 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 17/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539, 3905, 4775, 4767, 4639, 4076, 3821]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 279659
    bar [21243, 243181]
```
