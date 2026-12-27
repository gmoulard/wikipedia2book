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
    title "Hourly generations (UTC) 25/12 05h - 27/12 04h"
    x-axis ["25/12", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "26/12", "01", "02", "03", "04", "05", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "27/12", "01​", "02​", "03​", "04​"]
    y-axis "Generations" 0 --> 15
    bar [0, 2, 11, 2, 2, 3, 0, 2, 0, 2, 2, 3, 2, 1, 0, 0, 9, 0, 4, 3, 0, 0, 0, 0, 1, 1, 4, 13, 4, 2, 0, 0, 5, 7, 0, 0, 2, 2, 2, 2, 0, 0, 0, 2, 0, 0, 0, 3]
```

### Daily PDF generations / Générations de PDF par jour (39 days)

Since 2026-11-19: **2566** generations, 2124 finished, 44 with an error, 398 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **2566** générations, 2124 terminées, 44 en erreur, 398 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 27/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20​", "21​", "22​", "23​", "24​", "25​", "26​", "27​"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 71, 98, 95, 125, 59, 72, 74, 66, 61, 138, 33, 94, 89, 52, 48, 5]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 2752
    bar [173, 2393]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (26 days / jours)

996486 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

996486 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 27/12/2026"
    x-axis ["fr", "en", "hu", "de", "it", "es", "cs", "pl", "ja", "zh", "tr", "pt", "nl", "mk"]
    y-axis "Pages" 0 --> 1080799
    bar [939825, 37464, 8052, 3379, 3267, 2774, 1091, 249, 106, 88, 61, 59, 41, 30]
```

### Statistics by language / Statistiques par langue (26 days / jours)

14 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 939825 | 94.3 % | 244007 | 26 | 36147 | 02/12/2026 | 27/12/2026 |
| en | 37464 | 3.8 % | 1165 | 19 | 1972 | 03/12/2026 | 26/12/2026 |
| hu | 8052 | 0.8 % | 0 | 2 | 4026 | 13/12/2026 | 19/12/2026 |
| de | 3379 | 0.3 % | 2214 | 18 | 188 | 03/12/2026 | 26/12/2026 |
| it | 3267 | 0.3 % | 3267 | 2 | 1634 | 21/12/2026 | 25/12/2026 |
| es | 2774 | 0.3 % | 1726 | 7 | 396 | 11/12/2026 | 24/12/2026 |
| cs | 1091 | 0.1 % | 0 | 1 | 1091 | 14/12/2026 | 14/12/2026 |
| pl | 249 | < 0.1 % | 0 | 1 | 249 | 03/12/2026 | 03/12/2026 |
| ja | 106 | < 0.1 % | 0 | 1 | 106 | 16/12/2026 | 16/12/2026 |
| zh | 88 | < 0.1 % | 11 | 2 | 44 | 07/12/2026 | 22/12/2026 |
| tr | 61 | < 0.1 % | 0 | 1 | 61 | 16/12/2026 | 16/12/2026 |
| pt | 59 | < 0.1 % | 2 | 2 | 30 | 08/12/2026 | 26/12/2026 |
| nl | 41 | < 0.1 % | 0 | 1 | 41 | 20/12/2026 | 20/12/2026 |
| mk | 30 | < 0.1 % | 0 | 1 | 30 | 17/12/2026 | 17/12/2026 |

### Pages in generated books per hour / Pages des livres générés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per hour (UTC) 25/12 05h - 27/12 04h"
    x-axis ["25/12", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "26/12", "01", "02", "03", "04", "05", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "27/12", "01​", "02​", "03​", "04​"]
    y-axis "Pages" 0 --> 13531
    bar [0, 832, 11766, 4004, 1284, 1926, 0, 760, 0, 62, 3728, 1069, 215, 36, 0, 0, 3871, 0, 3272, 2257, 0, 0, 0, 0, 57, 28, 4464, 8678, 3644, 1822, 0, 0, 227, 1380, 0, 0, 2652, 551, 72, 2116, 0, 0, 0, 134, 0, 0, 0, 595]
```

### Pages in generated books per day / Pages des livres générés par jour (26 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 27/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27"]
    y-axis "Pages" 0 --> 87267
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 30555, 52857, 43482, 53783, 29994, 57580, 44417, 60246, 31794, 56369, 14927, 75884, 38264, 38271, 27948, 729]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 1145959
    bar [996486]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | hu | de | it | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-27T04 | 595 | 595 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T00 | 134 | 134 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T20 | 2116 | 2116 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T19 | 72 | 72 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T18 | 551 | 551 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T17 | 2652 | 2652 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T14 | 1380 | 1202 | 120 | 0 | 56 | 0 | 0 | 2 |
| 2026-12-26T13 | 227 | 107 | 120 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T10 | 1822 | 1822 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T09 | 3644 | 3644 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T08 | 8678 | 8678 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T07 | 4464 | 4464 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T06 | 28 | 0 | 28 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T05 | 57 | 57 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T00 | 2257 | 2257 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T23 | 3272 | 3272 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T21 | 3871 | 3871 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T18 | 36 | 0 | 36 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T17 | 215 | 215 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T16 | 1069 | 1069 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T15 | 3728 | 3728 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T14 | 62 | 62 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T12 | 760 | 760 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T10 | 1926 | 1926 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T09 | 1284 | 1284 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T08 | 4004 | 4004 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T07 | 11766 | 11702 | 64 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T06 | 832 | 832 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (26 days) / Par jour (26 jours)</summary>

| Period / Période | Total | fr | en | hu | de | it | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-27 | 729 | 729 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26 | 27948 | 27622 | 268 | 0 | 56 | 0 | 0 | 2 |
| 2026-12-25 | 38271 | 35891 | 753 | 0 | 0 | 1627 | 0 | 0 |
| 2026-12-24 | 38264 | 37028 | 0 | 0 | 56 | 0 | 1180 | 0 |
| 2026-12-23 | 75884 | 74458 | 77 | 0 | 803 | 0 | 546 | 0 |
| 2026-12-22 | 14927 | 13741 | 0 | 0 | 1175 | 0 | 0 | 11 |
| 2026-12-21 | 56369 | 54538 | 67 | 0 | 124 | 1640 | 0 | 0 |
| 2026-12-20 | 31794 | 31722 | 31 | 0 | 0 | 0 | 0 | 41 |
| 2026-12-19 | 60246 | 55771 | 4086 | 384 | 5 | 0 | 0 | 0 |
| 2026-12-18 | 44417 | 44417 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17 | 57580 | 54956 | 2389 | 0 | 205 | 0 | 0 | 30 |
| 2026-12-16 | 29994 | 28419 | 1141 | 0 | 0 | 0 | 267 | 167 |
| 2026-12-15 | 53783 | 52969 | 800 | 0 | 0 | 0 | 14 | 0 |
| 2026-12-14 | 43482 | 41504 | 367 | 0 | 2 | 0 | 518 | 1091 |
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

| Period / Période | Total | fr | en | hu | de | it | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 996486 | 939825 | 37464 | 8052 | 3379 | 3267 | 2774 | 1725 |

### Interface language / Langue de l'interface (26 days / jours)

1901 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

1901 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 27/12/2026"
    x-axis ["fr", "zh", "en", "de", "es", "pt", "cs", "hu", "ja", "ar", "it", "nl", "tr"]
    y-axis "Generations" 0 --> 1699
    bar [1477, 273, 84, 29, 24, 4, 2, 2, 2, 1, 1, 1, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 1477 | 77.7 % | 941148 | 637 | 26 |
| zh | 273 | 14.4 % | 6198 | 23 | 12 |
| en | 84 | 4.4 % | 35269 | 420 | 21 |
| de | 29 | 1.5 % | 5151 | 178 | 12 |
| es | 24 | 1.3 % | 2979 | 124 | 9 |
| pt | 4 | 0.2 % | 466 | 116 | 3 |
| cs | 2 | 0.1 % | 1091 | 546 | 1 |
| hu | 2 | 0.1 % | 7668 | 3834 | 1 |
| ja | 2 | 0.1 % | 106 | 53 | 1 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |
| it | 1 | 0.1 % | 2271 | 2271 | 1 |
| nl | 1 | 0.1 % | 41 | 41 | 1 |
| tr | 1 | 0.1 % | 61 | 61 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-27T04 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T00 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T20 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T19 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T18 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T17 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T14 | 7 | 2 | 0 | 3 | 1 | 0 | 1 | 0 |
| 2026-12-26T13 | 5 | 1 | 0 | 3 | 0 | 1 | 0 | 0 |
| 2026-12-26T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T10 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T09 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T08 | 13 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T07 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T06 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-26T05 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T00 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T23 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T21 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T18 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-25T17 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T16 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T15 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T14 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T12 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T10 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T09 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T08 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T07 | 11 | 9 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-25T06 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (26 days) / Par jour (26 jours)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-27 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26 | 48 | 38 | 0 | 7 | 1 | 1 | 1 | 0 |
| 2026-12-25 | 52 | 47 | 0 | 4 | 0 | 0 | 0 | 1 |
| 2026-12-24 | 89 | 83 | 0 | 0 | 1 | 5 | 0 | 0 |
| 2026-12-23 | 94 | 85 | 0 | 2 | 4 | 3 | 0 | 0 |
| 2026-12-22 | 33 | 26 | 1 | 0 | 5 | 1 | 0 | 0 |
| 2026-12-21 | 138 | 134 | 0 | 1 | 3 | 0 | 0 | 0 |
| 2026-12-20 | 61 | 58 | 0 | 2 | 0 | 0 | 0 | 1 |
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
| 2026-12 | 1901 | 1477 | 273 | 84 | 29 | 24 | 4 | 10 |

### Sources by site / Provenance par site (26 days / jours)

116549 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

116549 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 27/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Wikisource", "Commons", "Wikiversity", "Wikivoyage", "Web", "File"]
    y-axis "URLs" 0 --> 128078
    bar [111372, 4700, 173, 166, 117, 11, 6, 4]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 111372 | 95.6 % | 979521 | 12 |
| Wikibooks | 4700 | 4.0 % | 15271 | 6 |
| Wikisource | 173 | 0.1 % | 1291 | 4 |
| Commons | 166 | 0.1 % | 5931 | - |
| Wikiversity | 117 | 0.1 % | 315 | 2 |
| Wikivoyage | 11 | < 0.1 % | 88 | 1 |
| Web | 6 | < 0.1 % | 22 | - |
| File / Fichier | 4 | < 0.1 % | 11 | - |

### Sources by site and language / Provenance par site et par langue (26 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 106530 | 91.4 % | 929676 |
| Wikipedia | en | 3007 | 2.6 % | 34085 |
| Wikibooks | en | 2689 | 2.3 % | 3199 |
| Wikibooks | fr | 1589 | 1.4 % | 9336 |
| Wikipedia | hu | 654 | 0.6 % | 8052 |
| Wikipedia | de | 426 | 0.4 % | 1969 |
| Wikipedia | es | 397 | 0.3 % | 2774 |
| Wikipedia | cs | 170 | 0.1 % | 1091 |
| Commons | - | 166 | 0.1 % | 5931 |
| Wikibooks | it | 166 | 0.1 % | 1640 |
| Wikipedia | it | 156 | 0.1 % | 1627 |
| Wikibooks | pl | 126 | 0.1 % | 249 |
| Wikibooks | de | 113 | 0.1 % | 786 |
| Wikisource | fr | 112 | 0.1 % | 813 |
| Wikiversity | de | 102 | 0.1 % | 232 |
| Wikisource | de | 56 | < 0.1 % | 392 |
| Wikibooks | tr | 17 | < 0.1 % | 61 |
| Wikiversity | en | 15 | < 0.1 % | 83 |
| Wikivoyage | en | 11 | < 0.1 % | 88 |
| Wikipedia | ja | 9 | < 0.1 % | 106 |
| Wikipedia | nl | 8 | < 0.1 % | 41 |
| Wikipedia | mk | 7 | < 0.1 % | 30 |
| Wikipedia | pt | 7 | < 0.1 % | 59 |
| Web | - | 6 | < 0.1 % | 22 |
| File / Fichier | - | 4 | < 0.1 % | 11 |
| Wikisource | zh | 4 | < 0.1 % | 77 |
| Wikipedia | zh | 1 | < 0.1 % | 11 |
| Wikisource | en | 1 | < 0.1 % | 9 |

### URLs per hour / Adresses par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per hour (UTC) 25/12 05h - 27/12 04h"
    x-axis ["25/12", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "26/12", "01", "02", "03", "04", "05", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "27/12", "01​", "02​", "03​", "04​"]
    y-axis "URLs" 0 --> 1420
    bar [0, 96, 1234, 400, 210, 315, 0, 194, 0, 14, 398, 52, 14, 1, 0, 0, 148, 0, 390, 310, 0, 0, 0, 0, 3, 1, 541, 1134, 600, 300, 0, 0, 18, 96, 0, 0, 400, 90, 18, 400, 0, 0, 0, 22, 0, 0, 0, 53]
```

### URLs per day / Adresses par jour (26 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 27/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27"]
    y-axis "URLs" 0 --> 10278
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 3512, 4639, 5694, 6389, 5173, 5432, 4727, 8049, 4739, 5810, 2363, 8937, 3726, 3959, 3911, 75]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 134032
    bar [116549]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Wikisource | Commons | Wikiversity | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-27T04 | 53 | 53 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T00 | 22 | 22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T20 | 400 | 400 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T19 | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T18 | 90 | 46 | 44 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T17 | 400 | 400 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T14 | 9 | 1 | 0 | 8 | 0 | 0 | 0 | 0 |
| 2026-12-26T13 | 18 | 3 | 14 | 0 | 0 | 0 | 0 | 1 |
| 2026-12-26T12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T10 | 300 | 300 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T09 | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T08 | 1134 | 1134 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T07 | 541 | 541 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T06 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T05 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T00 | 310 | 310 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T23 | 390 | 390 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T21 | 148 | 148 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T18 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T17 | 14 | 14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T16 | 52 | 52 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T15 | 398 | 398 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T14 | 14 | 4 | 10 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T12 | 194 | 194 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T10 | 315 | 315 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T09 | 210 | 210 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T08 | 400 | 400 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T07 | 1232 | 1232 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T06 | 96 | 96 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (26 days) / Par jour (26 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Wikisource | Commons | Wikiversity | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-27 | 75 | 75 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26 | 3824 | 3757 | 58 | 8 | 0 | 0 | 0 | 1 |
| 2026-12-25 | 3912 | 3902 | 10 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-24 | 3514 | 3080 | 424 | 8 | 0 | 0 | 0 | 2 |
| 2026-12-23 | 8787 | 8645 | 113 | 29 | 0 | 0 | 0 | 0 |
| 2026-12-22 | 2035 | 1998 | 20 | 16 | 0 | 0 | 0 | 1 |
| 2026-12-21 | 5810 | 5619 | 183 | 8 | 0 | 0 | 0 | 0 |
| 2026-12-20 | 4575 | 4545 | 30 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19 | 8044 | 8033 | 0 | 0 | 0 | 0 | 11 | 0 |
| 2026-12-18 | 4727 | 4707 | 20 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17 | 5202 | 5126 | 76 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16 | 5066 | 5028 | 19 | 19 | 0 | 0 | 0 | 0 |
| 2026-12-15 | 6315 | 6303 | 8 | 0 | 4 | 0 | 0 | 0 |
| 2026-12-14 | 5658 | 5551 | 99 | 0 | 6 | 2 | 0 | 0 |
| 2026-12-13 | 4207 | 4169 | 28 | 1 | 4 | 4 | 0 | 1 |
| 2026-12-12 | 3454 | 3280 | 164 | 0 | 2 | 8 | 0 | 0 |
| 2026-12-11 | 6489 | 5686 | 766 | 8 | 10 | 19 | 0 | 0 |
| 2026-12-10 | 2090 | 2077 | 11 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-09 | 4444 | 4439 | 0 | 0 | 2 | 2 | 0 | 1 |
| 2026-12-08 | 2114 | 1997 | 51 | 0 | 54 | 12 | 0 | 0 |
| 2026-12-07 | 5806 | 5651 | 0 | 39 | 68 | 44 | 0 | 4 |
| 2026-12-06 | 3633 | 3492 | 76 | 29 | 12 | 24 | 0 | 0 |
| 2026-12-05 | 3000 | 2992 | 4 | 0 | 2 | 2 | 0 | 0 |
| 2026-12-04 | 1565 | 1533 | 24 | 8 | 0 | 0 | 0 | 0 |
| 2026-12-03 | 4303 | 4177 | 126 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | 2924 | 2924 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | Wikipedia | Wikibooks | Wikisource | Commons | Wikiversity | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 111573 | 108786 | 2310 | 173 | 166 | 117 | 11 | 10 |

## 3. Books / Livres

### Pages per book / Pages par livre (2092 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 2092 | 298 | 529 | 3 | 4790 | 1105956 |
| Articles | 2092 | 34 | 60 | 0 | 300 | 125708 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 27/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 577
    bar [386, 163, 279, 501, 393, 282, 88]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 1870 | 98.9 % |
| A5 portrait | 13 | 0.7 % |
| Letter portrait | 4 | 0.2 % |
| custom portrait | 3 | 0.2 % |
| A4 landscape | 1 | 0.1 % |

### Features used / Fonctions utilisées (1891 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (1891 of 2092) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (1891 sur 2092) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Chapters / Chapitres | 692 | 36.6 % |
| Subtitle / Sous-titre | 669 | 35.4 % |
| Author / Auteur | 253 | 13.4 % |
| Imported documents / Documents importés | 180 | 9.5 % |
| Documents by address / Documents par adresse | 177 | 9.4 % |
| Introduction | 147 | 7.8 % |
| Exploration of linked articles / Exploration des articles liés | 22 | 1.2 % |
| Cover colour / Couleur de couverture | 19 | 1.0 % |
| Custom margins / Marges modifiées | 19 | 1.0 % |
| Back logo / Logo de dernière page | 17 | 0.9 % |
| Binding margin / Marge de reliure | 15 | 0.8 % |
| Back colour / Couleur de dernière page | 13 | 0.7 % |
| Conclusion | 13 | 0.7 % |
| Cover font / Police de couverture | 13 | 0.7 % |
| Cover image / Image de couverture | 13 | 0.7 % |
| Back image / Image de dernière page | 11 | 0.6 % |
| No cover logo / Sans logo de couverture | 11 | 0.6 % |
| No table of contents / Sans table des matières | 8 | 0.4 % |
| Chapter description / Description de chapitre | 6 | 0.3 % |
| Table of contents at the end / Table des matières à la fin | 5 | 0.3 % |
| Sub-chapters / Sous-chapitres | 4 | 0.2 % |
| Custom format / Format personnalisé | 3 | 0.2 % |
| Volumes | 2 | 0.1 % |
| Landscape / Paysage | 1 | 0.1 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (1891) |
|---|--:|
| Chapters / Chapitres | 692 (36.6 %) |
| Subtitle / Sous-titre | 669 (35.4 %) |
| Author / Auteur | 253 (13.4 %) |
| Imported documents / Documents importés | 180 (9.5 %) |
| Documents by address / Documents par adresse | 177 (9.4 %) |
| Introduction | 147 (7.8 %) |
| Exploration of linked articles / Exploration des articles liés | 22 (1.2 %) |
| Cover colour / Couleur de couverture | 19 (1.0 %) |
| Custom margins / Marges modifiées | 19 (1.0 %) |
| Back logo / Logo de dernière page | 17 (0.9 %) |
| Binding margin / Marge de reliure | 15 (0.8 %) |
| Back colour / Couleur de dernière page | 13 (0.7 %) |
| Conclusion | 13 (0.7 %) |
| Cover font / Police de couverture | 13 (0.7 %) |
| Cover image / Image de couverture | 13 (0.7 %) |
| Back image / Image de dernière page | 11 (0.6 %) |
| No cover logo / Sans logo de couverture | 11 (0.6 %) |
| No table of contents / Sans table des matières | 8 (0.4 %) |
| Chapter description / Description de chapitre | 6 (0.3 %) |
| Table of contents at the end / Table des matières à la fin | 5 (0.3 %) |
| Sub-chapters / Sous-chapitres | 4 (0.2 %) |
| Custom format / Format personnalisé | 3 (0.2 %) |
| Volumes | 2 (0.1 %) |
| Landscape / Paysage | 1 (0.1 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |

### Repeated generations / Générations répétées (579 of 1891 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 137 |
| 3-10 s | 21 |
| 11-60 s | 230 |
| 1-10 min | 156 |
| > 10 min | 35 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 25/12 05h - 27/12 04h"
    x-axis ["25/12", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "26/12", "01", "02", "03", "04", "05", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "27/12", "01​", "02​", "03​", "04​"]
    y-axis "Pages" 0 --> 13605
    bar [0, 852, 11830, 4020, 1296, 1944, 0, 770, 0, 68, 3756, 1082, 223, 39, 0, 0, 3916, 0, 3294, 2280, 0, 0, 0, 0, 61, 31, 4489, 8781, 3696, 1848, 0, 0, 259, 1413, 0, 0, 2680, 597, 82, 2142, 0, 0, 0, 140, 0, 0, 0, 599]
```

### Pages of finished books per day / Pages des livres terminés par jour (38 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 27/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21​", "22​", "23​", "24​", "25​", "26​", "27​"]
    y-axis "Pages" 0 --> 87956
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 31485, 53385, 44501, 54581, 30470, 58373, 45029, 61103, 32362, 57086, 15232, 76483, 38767, 38584, 28359, 739]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 1211991
    bar [52051, 1053905]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-27T04 | 1 | 599 | 599 | 599 | 599 | 53 |
| 2026-12-27T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-27T00 | 2 | 140 | 70 | 70 | 70 | 22 |
| 2026-12-26T23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T20 | 2 | 2142 | 1071 | 1071 | 1071 | 400 |
| 2026-12-26T19 | 2 | 82 | 41 | 41 | 41 | 18 |
| 2026-12-26T18 | 2 | 597 | 298 | 298 | 384 | 90 |
| 2026-12-26T17 | 2 | 2680 | 1340 | 1340 | 1340 | 400 |
| 2026-12-26T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T14 | 7 | 1413 | 48 | 202 | 605 | 96 |
| 2026-12-26T13 | 5 | 259 | 46 | 52 | 110 | 17 |
| 2026-12-26T12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T10 | 2 | 1848 | 924 | 924 | 924 | 300 |
| 2026-12-26T09 | 4 | 3696 | 924 | 924 | 924 | 600 |
| 2026-12-26T08 | 13 | 8781 | 226 | 675 | 1421 | 1134 |
| 2026-12-26T07 | 4 | 4489 | 1421 | 1122 | 1421 | 541 |
| 2026-12-26T06 | 1 | 31 | 31 | 31 | 31 | 1 |
| 2026-12-26T05 | 1 | 61 | 61 | 61 | 61 | 3 |
| 2026-12-26T04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-26T00 | 3 | 2280 | 678 | 760 | 924 | 310 |
| 2026-12-25T23 | 4 | 3294 | 824 | 824 | 1421 | 390 |
| 2026-12-25T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T21 | 9 | 3916 | 530 | 435 | 530 | 148 |
| 2026-12-25T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T19 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T18 | 1 | 39 | 39 | 39 | 39 | 1 |
| 2026-12-25T17 | 2 | 223 | 112 | 112 | 120 | 14 |
| 2026-12-25T16 | 3 | 1082 | 530 | 361 | 530 | 52 |
| 2026-12-25T15 | 2 | 3756 | 1878 | 1878 | 1878 | 398 |
| 2026-12-25T14 | 2 | 68 | 34 | 34 | 40 | 14 |
| 2026-12-25T13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T12 | 2 | 770 | 385 | 385 | 385 | 194 |
| 2026-12-25T11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-25T10 | 3 | 1944 | 648 | 648 | 648 | 315 |
| 2026-12-25T09 | 2 | 1296 | 648 | 648 | 648 | 210 |
| 2026-12-25T08 | 2 | 4020 | 2010 | 2010 | 2010 | 400 |
| 2026-12-25T07 | 11 | 11830 | 648 | 1075 | 2010 | 1234 |
| 2026-12-25T06 | 2 | 852 | 426 | 426 | 426 | 96 |
| 2026-12-25T05 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (38 days) / Par jour (38 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-27 | 3 | 739 | 70 | 246 | 599 | 75 |
| 2026-12-26 | 48 | 28359 | 494 | 591 | 1421 | 3910 |
| 2026-12-25 | 52 | 38584 | 530 | 742 | 2280 | 3959 |
| 2026-12-24 | 88 | 38767 | 307 | 441 | 1580 | 3723 |
| 2026-12-23 | 94 | 76483 | 352 | 814 | 3336 | 8937 |
| 2026-12-22 | 33 | 15232 | 528 | 462 | 1028 | 2362 |
| 2026-12-21 | 138 | 57086 | 210 | 414 | 3691 | 5810 |
| 2026-12-20 | 61 | 32362 | 238 | 531 | 1877 | 4739 |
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
| 2026-12 | 1953 | 1053905 | 302 | 540 | 4790 | 120783 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-26: **300347** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-20T23":153,"2026-12-21T00":382,"2026-12-21T01":268,"2026-12-21T02":266,"2026-12-21T03":216,"2026-12-21T04":817,"2026-12-21T05":190,"2026-12-21T06":47,"2026-12-21T07":20,"2026-12-21T08":14,"2026-12-21T09":18,"2026-12-21T10":21,"2026-12-21T11":35,"2026-12-21T12":21,"2026-12-21T13":8083,"2026-12-21T14":20,"2026-12-21T15":74,"2026-12-21T16":18,"2026-12-21T17":164,"2026-12-21T18":205,"2026-12-21T19":65,"2026-12-21T20":156,"2026-12-21T21":56,"2026-12-21T22":244,"2026-12-21T23":103,"2026-12-22T00":187,"2026-12-22T01":193,"2026-12-22T02":165,"2026-12-22T03":167,"2026-12-22T04":921,"2026-12-22T05":653,"2026-12-22T06":300,"2026-12-22T07":189,"2026-12-22T08":339,"2026-12-22T09":199,"2026-12-22T10":41,"2026-12-22T11":22,"2026-12-22T12":63,"2026-12-22T13":64,"2026-12-22T14":40,"2026-12-22T15":33,"2026-12-22T16":63,"2026-12-22T17":1096,"2026-12-22T18":165,"2026-12-22T19":203,"2026-12-22T20":170,"2026-12-22T21":181,"2026-12-22T22":293,"2026-12-22T23":290,"2026-12-23T00":266,"2026-12-23T01":272,"2026-12-23T02":289,"2026-12-23T03":240,"2026-12-23T04":563,"2026-12-23T05":386,"2026-12-23T06":19,"2026-12-23T17":631,"2026-12-23T18":240,"2026-12-23T19":165,"2026-12-23T20":243,"2026-12-23T21":259,"2026-12-23T22":223,"2026-12-23T23":256,"2026-12-24T00":296,"2026-12-24T01":308,"2026-12-24T02":342,"2026-12-24T03":257,"2026-12-24T04":1041,"2026-12-24T05":609,"2026-12-24T06":473,"2026-12-24T07":837,"2026-12-24T08":544,"2026-12-24T09":489,"2026-12-24T10":388,"2026-12-24T11":276,"2026-12-24T12":459,"2026-12-24T13":422,"2026-12-24T14":389,"2026-12-24T15":302,"2026-12-24T16":333,"2026-12-24T17":1246,"2026-12-24T18":452,"2026-12-24T19":619,"2026-12-24T20":634,"2026-12-24T21":535,"2026-12-24T22":644,"2026-12-24T23":766,"2026-12-25T00":569,"2026-12-25T01":602,"2026-12-25T02":611,"2026-12-25T03":533,"2026-12-25T04":1034,"2026-12-25T05":305,"2026-12-25T06":264,"2026-12-25T07":376,"2026-12-25T08":419,"2026-12-25T09":311,"2026-12-25T10":329,"2026-12-25T11":87,"2026-12-25T12":77,"2026-12-25T13":78,"2026-12-25T14":63,"2026-12-25T15":82,"2026-12-25T16":70,"2026-12-25T17":905,"2026-12-25T18":218,"2026-12-25T19":143,"2026-12-25T20":361,"2026-12-25T21":337,"2026-12-25T22":341,"2026-12-25T23":215,"2026-12-26T00":371,"2026-12-26T01":319,"2026-12-26T02":264,"2026-12-26T03":307,"2026-12-26T04":973,"2026-12-26T05":289,"2026-12-26T06":66,"2026-12-26T17":445,"2026-12-26T18":197,"2026-12-26T19":60,"2026-12-26T20":260,"2026-12-26T21":286,"2026-12-26T22":242,"2026-12-26T23":300,"2026-12-27T00":225,"2026-12-27T01":269,"2026-12-27T02":249,"2026-12-27T03":205,"2026-12-27T04":942,"2026-12-27T05":410,"2026-12-27T06":58}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 25/12 07h - 27/12 06h"
    x-axis ["25/12", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "26/12", "01", "02", "03", "04", "05", "06", "07", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "27/12", "01​", "02​", "03​", "04​", "05​", "06​"]
    y-axis "Hits" 0 --> 1119
    bar [376, 419, 311, 329, 87, 77, 78, 63, 82, 70, 905, 218, 143, 361, 337, 341, 215, 371, 319, 264, 307, 973, 289, 66, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 445, 197, 60, 260, 286, 242, 300, 225, 269, 249, 205, 942, 410, 58]
```

### Daily hits / Hits par jour (56 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 26/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "24​", "25​", "26​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539, 3905, 4775, 4767, 4639, 4076, 3821, 2921, 3201, 2535, 4494, 3319, 2497, 8069, 4870, 4017]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 320970
    bar [21243, 279104]
```
