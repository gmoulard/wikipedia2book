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
    title "Hourly generations (UTC) 11/12 14h - 13/12 13h"
    x-axis ["11/12", "15", "16", "17", "18", "19", "20", "21", "22", "23", "12/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "13/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​"]
    y-axis "Generations" 0 --> 26
    bar [14, 10, 11, 2, 0, 4, 3, 7, 11, 22, 2, 0, 0, 0, 4, 5, 13, 4, 7, 1, 0, 0, 0, 0, 3, 4, 0, 2, 1, 3, 2, 4, 4, 12, 3, 11, 12, 8, 6, 1, 6, 2, 7, 3, 6, 0, 5, 1]
```

### Daily PDF generations / Générations de PDF par jour (25 days)

Since 2026-11-19: **1528** generations, 1140 finished, 31 with an error, 357 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **1528** générations, 1140 terminées, 31 en erreur, 357 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 13/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 71, 71]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 1559
    bar [173, 1355]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (12 days / jours)

419638 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

419638 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 13/12/2026"
    x-axis ["fr", "en", "hu", "de", "pl", "es", "zh", "pt"]
    y-axis "Pages" 0 --> 440468
    bar [383015, 27485, 7668, 951, 249, 136, 77, 57]
```

### Statistics by language / Statistiques par langue (12 days / jours)

8 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 383015 | 91.3 % | 252009 | 12 | 31918 | 02/12/2026 | 13/12/2026 |
| en | 27485 | 6.5 % | 14098 | 9 | 3054 | 03/12/2026 | 13/12/2026 |
| hu | 7668 | 1.8 % | 7668 | 1 | 7668 | 13/12/2026 | 13/12/2026 |
| de | 951 | 0.2 % | 747 | 10 | 95 | 03/12/2026 | 13/12/2026 |
| pl | 249 | 0.1 % | 0 | 1 | 249 | 03/12/2026 | 03/12/2026 |
| es | 136 | < 0.1 % | 136 | 2 | 68 | 11/12/2026 | 13/12/2026 |
| zh | 77 | < 0.1 % | 77 | 1 | 77 | 07/12/2026 | 07/12/2026 |
| pt | 57 | < 0.1 % | 57 | 1 | 57 | 08/12/2026 | 08/12/2026 |

### Pages in generated books per hour / Pages des livres générés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per hour (UTC) 11/12 14h - 13/12 13h"
    x-axis ["11/12", "15", "16", "17", "18", "19", "20", "21", "22", "23", "12/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "13/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​"]
    y-axis "Pages" 0 --> 25317
    bar [3399, 2665, 1563, 374, 0, 2, 13, 2532, 8569, 15106, 4, 0, 0, 0, 172, 3578, 2203, 260, 491, 111, 0, 0, 0, 0, 24, 690, 0, 2182, 1265, 2653, 0, 2, 0, 16920, 230, 22014, 2732, 10347, 3120, 919, 7675, 0, 1485, 297, 249, 0, 309, 320]
```

### Pages in generated books per day / Pages des livres générés par jour (12 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 13/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 30555, 49697]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 482584
    bar [419638]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | hu | de | pl | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-13T13 | 320 | 0 | 0 | 0 | 320 | 0 | 0 | 0 |
| 2026-12-13T12 | 309 | 300 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T10 | 249 | 0 | 63 | 0 | 86 | 0 | 100 | 0 |
| 2026-12-13T09 | 297 | 297 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T08 | 1485 | 1485 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T06 | 7675 | 7 | 0 | 7668 | 0 | 0 | 0 | 0 |
| 2026-12-13T05 | 919 | 919 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T04 | 3120 | 3120 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T03 | 10347 | 5379 | 4968 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T02 | 2732 | 2730 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-13T01 | 22014 | 22014 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T00 | 230 | 0 | 230 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T23 | 16920 | 16920 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T21 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-12T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T19 | 2653 | 2530 | 123 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T18 | 1265 | 1265 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T17 | 2182 | 2182 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T15 | 690 | 690 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T14 | 24 | 0 | 0 | 0 | 24 | 0 | 0 | 0 |
| 2026-12-12T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T09 | 111 | 111 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T08 | 491 | 489 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-12T07 | 260 | 260 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T06 | 2203 | 1962 | 241 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T05 | 3578 | 3492 | 86 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T04 | 172 | 0 | 172 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T00 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| 2026-12-11T23 | 15106 | 15106 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T22 | 8569 | 8569 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T21 | 2532 | 2532 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T20 | 13 | 0 | 0 | 0 | 2 | 0 | 11 | 0 |
| 2026-12-11T19 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-11T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T17 | 374 | 0 | 374 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T16 | 1563 | 574 | 989 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T15 | 2665 | 2665 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T14 | 3399 | 1597 | 1746 | 0 | 56 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (12 days) / Par jour (12 jours)</summary>

| Period / Période | Total | fr | en | hu | de | pl | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-13 | 49697 | 36251 | 5270 | 7668 | 408 | 0 | 100 | 0 |
| 2026-12-12 | 30555 | 29901 | 622 | 0 | 32 | 0 | 0 | 0 |
| 2026-12-11 | 45304 | 42032 | 3176 | 0 | 60 | 0 | 36 | 0 |
| 2026-12-10 | 24513 | 24513 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 45375 | 45291 | 76 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-08 | 17479 | 15478 | 1825 | 0 | 119 | 0 | 0 | 57 |
| 2026-12-07 | 61869 | 58543 | 3129 | 0 | 120 | 0 | 0 | 77 |
| 2026-12-06 | 37133 | 36993 | 112 | 0 | 28 | 0 | 0 | 0 |
| 2026-12-05 | 20191 | 20189 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-04 | 19318 | 9586 | 9624 | 0 | 108 | 0 | 0 | 0 |
| 2026-12-03 | 33440 | 29474 | 3651 | 0 | 66 | 249 | 0 | 0 |
| 2026-12-02 | 34764 | 34764 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | en | hu | de | pl | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 419638 | 383015 | 27485 | 7668 | 951 | 249 | 136 | 134 |

### Interface language / Langue de l'interface (12 days / jours)

917 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

917 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 13/12/2026"
    x-axis ["fr", "zh", "en", "de", "es", "pt", "hu", "ar"]
    y-axis "Generations" 0 --> 678
    bar [589, 258, 46, 14, 4, 3, 2, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 589 | 64.2 % | 382693 | 650 | 12 |
| zh | 258 | 28.1 % | 5965 | 23 | 9 |
| en | 46 | 5.0 % | 25498 | 554 | 11 |
| de | 14 | 1.5 % | 2932 | 209 | 6 |
| es | 4 | 0.4 % | 136 | 34 | 2 |
| pt | 3 | 0.3 % | 464 | 155 | 2 |
| hu | 2 | 0.2 % | 7668 | 3834 | 1 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-13T13 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2026-12-13T12 | 5 | 4 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2026-12-13T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T10 | 6 | 0 | 0 | 1 | 3 | 2 | 0 | 0 |
| 2026-12-13T09 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T08 | 7 | 5 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T06 | 5 | 1 | 2 | 0 | 0 | 0 | 0 | 2 |
| 2026-12-13T05 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T04 | 6 | 5 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2026-12-13T03 | 8 | 6 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-13T02 | 12 | 10 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T01 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T00 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-12T23 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T21 | 4 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T19 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-12T18 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T17 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T15 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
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
| 2026-12-11T20 | 3 | 0 | 2 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-11T19 | 4 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T17 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-11T16 | 10 | 6 | 0 | 2 | 0 | 0 | 2 | 0 |
| 2026-12-11T15 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11T14 | 14 | 7 | 0 | 6 | 1 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (12 days) / Par jour (12 jours)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-13 | 62 | 42 | 6 | 4 | 6 | 2 | 0 | 2 |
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
| 2026-12 | 917 | 589 | 258 | 46 | 14 | 4 | 3 | 3 |

### Sources by site / Provenance par site (12 days / jours)

46953 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

46953 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 13/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikiversity", "Wikisource", "Web", "File"]
    y-axis "URLs" 0 --> 49414
    bar [42968, 3625, 156, 113, 85, 4, 2]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 42968 | 91.5 % | 410643 | 6 |
| Wikibooks | 3625 | 7.7 % | 8105 | 4 |
| Commons | 156 | 0.3 % | 5713 | - |
| Wikiversity | 113 | 0.2 % | 311 | 2 |
| Wikisource | 85 | 0.2 % | 579 | 4 |
| Web | 4 | < 0.1 % | 4 | - |
| File / Fichier | 2 | < 0.1 % | 2 | - |

### Sources by site and language / Provenance par site et par langue (12 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 40078 | 85.4 % | 378277 |
| Wikibooks | en | 2670 | 5.7 % | 3093 |
| Wikipedia | en | 2257 | 4.8 % | 24300 |
| Wikibooks | fr | 823 | 1.8 % | 4357 |
| Wikipedia | hu | 600 | 1.3 % | 7668 |
| Commons | - | 156 | 0.3 % | 5713 |
| Wikibooks | pl | 126 | 0.3 % | 249 |
| Wikiversity | de | 98 | 0.2 % | 228 |
| Wikisource | fr | 64 | 0.1 % | 381 |
| Wikisource | de | 16 | < 0.1 % | 112 |
| Wikiversity | en | 15 | < 0.1 % | 83 |
| Wikipedia | es | 14 | < 0.1 % | 136 |
| Wikipedia | de | 13 | < 0.1 % | 205 |
| Wikibooks | de | 6 | < 0.1 % | 406 |
| Wikipedia | pt | 6 | < 0.1 % | 57 |
| Web | - | 4 | < 0.1 % | 4 |
| Wikisource | zh | 4 | < 0.1 % | 77 |
| File / Fichier | - | 2 | < 0.1 % | 2 |
| Wikisource | en | 1 | < 0.1 % | 9 |

### URLs per hour / Adresses par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per hour (UTC) 11/12 14h - 13/12 13h"
    x-axis ["11/12", "15", "16", "17", "18", "19", "20", "21", "22", "23", "12/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "13/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​"]
    y-axis "URLs" 0 --> 2300
    bar [1956, 408, 759, 299, 0, 4, 3, 118, 945, 1682, 2, 0, 0, 0, 22, 203, 138, 54, 122, 2, 0, 0, 0, 0, 2, 143, 0, 324, 160, 336, 0, 4, 0, 2000, 5, 1332, 402, 873, 256, 70, 603, 0, 352, 70, 18, 0, 45, 1]
```

### URLs per day / Adresses par jour (12 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 13/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"]
    y-axis "URLs" 0 --> 10207
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 3512, 4027]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 53996
    bar [46953]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-13T13 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T12 | 45 | 44 | 0 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-13T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T10 | 16 | 11 | 5 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T09 | 70 | 70 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T08 | 352 | 350 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-13T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T06 | 602 | 600 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-13T05 | 70 | 70 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T04 | 256 | 244 | 11 | 0 | 0 | 0 | 0 | 1 |
| 2026-12-13T03 | 471 | 471 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T02 | 402 | 400 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-13T01 | 1332 | 1332 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T00 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T23 | 2000 | 2000 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T21 | 4 | 0 | 0 | 2 | 2 | 0 | 0 | 0 |
| 2026-12-12T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T19 | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T18 | 160 | 160 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T17 | 324 | 324 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T15 | 143 | 99 | 44 | 0 | 0 | 0 | 0 | 0 |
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

</details>

<details markdown="1">
<summary>Per day (12 days) / Par jour (12 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-13 | 3622 | 3597 | 17 | 4 | 2 | 1 | 0 | 1 |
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
| 2026-12 | 43444 | 41845 | 1239 | 156 | 113 | 85 | 4 | 2 |

## 3. Books / Livres

### Pages per book / Pages par livre (1109 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 1109 | 203 | 470 | 3 | 4790 | 521040 |
| Articles | 1109 | 22 | 51 | 0 | 300 | 56127 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 13/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 334
    bar [290, 61, 193, 248, 147, 120, 50]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 897 | 98.8 % |
| A5 portrait | 6 | 0.7 % |
| Letter portrait | 3 | 0.3 % |
| custom portrait | 2 | 0.2 % |

### Features used / Fonctions utilisées (908 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (908 of 1109) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (908 sur 1109) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Subtitle / Sous-titre | 269 | 29.6 % |
| Chapters / Chapitres | 248 | 27.3 % |
| Author / Auteur | 173 | 19.1 % |
| Imported documents / Documents importés | 167 | 18.4 % |
| Documents by address / Documents par adresse | 165 | 18.2 % |
| Introduction | 80 | 8.8 % |
| Conclusion | 12 | 1.3 % |
| Exploration of linked articles / Exploration des articles liés | 12 | 1.3 % |
| Cover font / Police de couverture | 11 | 1.2 % |
| Cover colour / Couleur de couverture | 10 | 1.1 % |
| No cover logo / Sans logo de couverture | 9 | 1.0 % |
| Back colour / Couleur de dernière page | 8 | 0.9 % |
| Back logo / Logo de dernière page | 8 | 0.9 % |
| No table of contents / Sans table des matières | 7 | 0.8 % |
| Back image / Image de dernière page | 6 | 0.7 % |
| Cover image / Image de couverture | 6 | 0.7 % |
| Chapter description / Description de chapitre | 3 | 0.3 % |
| Custom format / Format personnalisé | 2 | 0.2 % |
| Custom margins / Marges modifiées | 2 | 0.2 % |
| Volumes | 2 | 0.2 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |
| Binding margin / Marge de reliure | 0 | 0.0 % |
| Landscape / Paysage | 0 | 0.0 % |
| Sub-chapters / Sous-chapitres | 0 | 0.0 % |
| Table of contents at the end / Table des matières à la fin | 0 | 0.0 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (908) |
|---|--:|
| Subtitle / Sous-titre | 269 (29.6 %) |
| Chapters / Chapitres | 248 (27.3 %) |
| Author / Auteur | 173 (19.1 %) |
| Imported documents / Documents importés | 167 (18.4 %) |
| Documents by address / Documents par adresse | 165 (18.2 %) |
| Introduction | 80 (8.8 %) |
| Conclusion | 12 (1.3 %) |
| Exploration of linked articles / Exploration des articles liés | 12 (1.3 %) |
| Cover font / Police de couverture | 11 (1.2 %) |
| Cover colour / Couleur de couverture | 10 (1.1 %) |
| No cover logo / Sans logo de couverture | 9 (1.0 %) |
| Back colour / Couleur de dernière page | 8 (0.9 %) |
| Back logo / Logo de dernière page | 8 (0.9 %) |
| No table of contents / Sans table des matières | 7 (0.8 %) |
| Back image / Image de dernière page | 6 (0.7 %) |
| Cover image / Image de couverture | 6 (0.7 %) |
| Chapter description / Description de chapitre | 3 (0.3 %) |
| Custom format / Format personnalisé | 2 (0.2 %) |
| Custom margins / Marges modifiées | 2 (0.2 %) |
| Volumes | 2 (0.2 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Binding margin / Marge de reliure | 0 (0.0 %) |
| Landscape / Paysage | 0 (0.0 %) |
| Sub-chapters / Sous-chapitres | 0 (0.0 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |

### Repeated generations / Générations répétées (344 of 908 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 129 |
| 3-10 s | 8 |
| 11-60 s | 101 |
| 1-10 min | 86 |
| > 10 min | 20 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 11/12 14h - 13/12 13h"
    x-axis ["11/12", "15", "16", "17", "18", "19", "20", "21", "22", "23", "12/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "13/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​"]
    y-axis "Pages" 0 --> 25420
    bar [3484, 2696, 1614, 389, 0, 82, 20, 2700, 8626, 15192, 8, 0, 0, 0, 184, 3626, 2249, 274, 507, 114, 0, 0, 0, 0, 28, 699, 0, 2244, 1272, 2674, 0, 606, 0, 17000, 236, 22104, 2776, 10447, 3178, 944, 7707, 0, 1518, 302, 268, 0, 335, 323]
```

### Pages of finished books per day / Pages des livres terminés par jour (24 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 13/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 31485, 50138]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 539338
    bar [52051, 468989]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-13T13 | 1 | 323 | 323 | 323 | 323 | 1 |
| 2026-12-13T12 | 5 | 335 | 81 | 67 | 81 | 45 |
| 2026-12-13T11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T10 | 6 | 268 | 38 | 45 | 101 | 18 |
| 2026-12-13T09 | 1 | 302 | 302 | 302 | 302 | 70 |
| 2026-12-13T08 | 7 | 1518 | 302 | 217 | 302 | 350 |
| 2026-12-13T07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T06 | 5 | 7707 | 9 | 1541 | 3846 | 601 |
| 2026-12-13T05 | 1 | 944 | 944 | 944 | 944 | 70 |
| 2026-12-13T04 | 6 | 3178 | 785 | 530 | 785 | 255 |
| 2026-12-13T03 | 8 | 10447 | 785 | 1306 | 2494 | 873 |
| 2026-12-13T02 | 12 | 2776 | 277 | 231 | 277 | 402 |
| 2026-12-13T01 | 9 | 22104 | 2456 | 2456 | 2456 | 1332 |
| 2026-12-13T00 | 1 | 236 | 236 | 236 | 236 | 5 |
| 2026-12-12T23 | 10 | 17000 | 1700 | 1700 | 1700 | 2000 |
| 2026-12-12T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T21 | 4 | 606 | 152 | 152 | 300 | 2 |
| 2026-12-12T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T19 | 3 | 2674 | 1272 | 891 | 1272 | 336 |
| 2026-12-12T18 | 1 | 1272 | 1272 | 1272 | 1272 | 160 |
| 2026-12-12T17 | 2 | 2244 | 1122 | 1122 | 1122 | 324 |
| 2026-12-12T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-12T15 | 2 | 699 | 350 | 350 | 400 | 143 |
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

</details>

<details markdown="1">
<summary>Per day (24 days) / Par jour (24 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-13 | 62 | 50138 | 290 | 809 | 3846 | 4022 |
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
| 2026-12 | 970 | 468989 | 243 | 483 | 4790 | 51202 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-12: **242346** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-06T13":3426,"2026-12-06T14":3420,"2026-12-06T15":3302,"2026-12-06T16":3326,"2026-12-06T17":3167,"2026-12-06T18":2968,"2026-12-06T19":2574,"2026-12-06T20":2414,"2026-12-06T21":1898,"2026-12-06T22":1664,"2026-12-06T23":1572,"2026-12-07T00":1238,"2026-12-07T01":1032,"2026-12-07T02":849,"2026-12-07T03":817,"2026-12-07T04":535,"2026-12-07T05":590,"2026-12-07T06":339,"2026-12-07T07":230,"2026-12-07T08":287,"2026-12-07T09":188,"2026-12-07T10":269,"2026-12-07T11":243,"2026-12-07T12":212,"2026-12-07T13":131,"2026-12-07T14":138,"2026-12-07T15":133,"2026-12-07T16":162,"2026-12-07T17":287,"2026-12-07T18":122,"2026-12-07T19":131,"2026-12-07T20":178,"2026-12-07T21":242,"2026-12-07T22":167,"2026-12-07T23":219,"2026-12-08T00":219,"2026-12-08T01":269,"2026-12-08T02":286,"2026-12-08T03":245,"2026-12-08T04":200,"2026-12-08T05":227,"2026-12-08T06":219,"2026-12-08T07":148,"2026-12-08T08":157,"2026-12-08T09":138,"2026-12-08T10":444,"2026-12-08T11":193,"2026-12-08T12":241,"2026-12-08T13":144,"2026-12-08T14":194,"2026-12-08T15":191,"2026-12-08T16":56,"2026-12-08T17":90,"2026-12-08T18":54,"2026-12-08T19":76,"2026-12-08T20":150,"2026-12-08T21":23,"2026-12-08T22":101,"2026-12-08T23":21,"2026-12-09T00":45,"2026-12-09T01":39,"2026-12-09T02":44,"2026-12-09T03":17,"2026-12-09T04":12,"2026-12-09T05":9,"2026-12-09T06":92,"2026-12-09T07":219,"2026-12-09T08":25,"2026-12-09T09":168,"2026-12-09T10":51,"2026-12-09T11":129,"2026-12-09T17":11,"2026-12-09T18":251,"2026-12-09T19":114,"2026-12-09T20":30,"2026-12-09T21":23,"2026-12-09T22":17,"2026-12-09T23":14,"2026-12-10T00":54,"2026-12-10T01":22,"2026-12-10T02":57,"2026-12-10T03":27,"2026-12-10T04":39,"2026-12-10T05":47,"2026-12-10T06":16,"2026-12-10T07":8,"2026-12-10T08":15,"2026-12-10T09":24,"2026-12-10T10":8,"2026-12-10T11":86,"2026-12-10T12":264,"2026-12-10T13":247,"2026-12-10T14":112,"2026-12-10T15":129,"2026-12-10T16":175,"2026-12-10T17":117,"2026-12-10T18":148,"2026-12-10T19":172,"2026-12-10T20":129,"2026-12-10T21":75,"2026-12-10T22":127,"2026-12-10T23":109,"2026-12-11T00":162,"2026-12-11T01":108,"2026-12-11T02":106,"2026-12-11T03":181,"2026-12-11T04":231,"2026-12-11T05":172,"2026-12-11T06":116,"2026-12-11T07":127,"2026-12-11T08":71,"2026-12-11T09":40,"2026-12-11T10":21,"2026-12-11T11":23,"2026-12-11T12":24,"2026-12-11T13":111,"2026-12-11T14":173,"2026-12-11T15":130,"2026-12-11T16":104,"2026-12-11T17":496,"2026-12-11T18":406,"2026-12-11T19":458,"2026-12-11T20":434,"2026-12-11T21":476,"2026-12-11T22":411,"2026-12-11T23":432,"2026-12-12T00":389,"2026-12-12T01":447,"2026-12-12T02":255,"2026-12-12T03":249,"2026-12-12T04":456,"2026-12-12T05":81,"2026-12-12T06":60,"2026-12-12T07":54,"2026-12-12T08":63,"2026-12-12T09":18,"2026-12-12T10":68,"2026-12-12T11":55,"2026-12-12T12":94,"2026-12-12T13":487,"2026-12-12T14":526,"2026-12-12T19":73,"2026-12-12T20":87,"2026-12-12T21":113,"2026-12-12T22":253,"2026-12-12T23":1619,"2026-12-13T00":468,"2026-12-13T01":278,"2026-12-13T02":291,"2026-12-13T03":102,"2026-12-13T04":45,"2026-12-13T05":162,"2026-12-13T06":1025,"2026-12-13T07":514,"2026-12-13T08":450,"2026-12-13T09":510,"2026-12-13T10":671,"2026-12-13T11":310,"2026-12-13T12":52,"2026-12-13T13":49}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 11/12 14h - 13/12 13h"
    x-axis ["11/12", "15", "16", "17", "18", "19", "20", "21", "22", "23", "12/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "13/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​"]
    y-axis "Hits" 0 --> 1862
    bar [173, 130, 104, 496, 406, 458, 434, 476, 411, 432, 389, 447, 255, 249, 456, 81, 60, 54, 63, 18, 68, 55, 94, 487, 526, 0, 0, 0, 0, 73, 87, 113, 253, 1619, 468, 278, 291, 102, 45, 162, 1025, 514, 450, 510, 671, 310, 52, 49]
```

### Daily hits / Hits par jour (42 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 12/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​", "12​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539, 3905]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 254269
    bar [21243, 221103]
```
