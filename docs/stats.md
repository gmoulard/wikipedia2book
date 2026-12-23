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
    title "Hourly generations (UTC) 21/12 07h - 23/12 06h"
    x-axis ["21/12", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "22/12", "01", "02", "03", "04", "05", "06", "07", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "23/12", "01​", "02​", "03​", "04​", "05​", "06​"]
    y-axis "Generations" 0 --> 73
    bar [3, 0, 2, 3, 9, 6, 63, 0, 2, 0, 1, 6, 0, 0, 2, 8, 11, 0, 8, 1, 0, 6, 3, 0, 0, 0, 1, 0, 0, 2, 0, 1, 1, 0, 3, 5, 1, 0, 1, 0, 0, 3, 0, 1, 2, 0, 6, 1]
```

### Daily PDF generations / Générations de PDF par jour (35 days)

Since 2026-11-19: **2291** generations, 1851 finished, 42 with an error, 398 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **2291** générations, 1851 terminées, 42 en erreur, 398 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 23/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20​", "21​", "22​", "23​"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 71, 98, 95, 125, 59, 72, 74, 66, 61, 138, 33, 13]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 2436
    bar [173, 2118]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (22 days / jours)

823204 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

823204 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 23/12/2026"
    x-axis ["fr", "en", "hu", "de", "it", "cs", "es", "pl", "ja", "zh", "tr", "pt", "nl", "mk"]
    y-axis "Pages" 0 --> 887614
    bar [771838, 36439, 8052, 2464, 1640, 1091, 1048, 249, 106, 88, 61, 57, 41, 30]
```

### Statistics by language / Statistiques par langue (22 days / jours)

14 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 771838 | 93.8 % | 262886 | 22 | 35084 | 02/12/2026 | 23/12/2026 |
| en | 36439 | 4.4 % | 6646 | 17 | 2143 | 03/12/2026 | 23/12/2026 |
| hu | 8052 | 1.0 % | 384 | 2 | 4026 | 13/12/2026 | 19/12/2026 |
| de | 2464 | 0.3 % | 1509 | 15 | 164 | 03/12/2026 | 22/12/2026 |
| it | 1640 | 0.2 % | 1640 | 1 | 1640 | 21/12/2026 | 21/12/2026 |
| cs | 1091 | 0.1 % | 0 | 1 | 1091 | 14/12/2026 | 14/12/2026 |
| es | 1048 | 0.1 % | 0 | 5 | 210 | 11/12/2026 | 16/12/2026 |
| pl | 249 | < 0.1 % | 0 | 1 | 249 | 03/12/2026 | 03/12/2026 |
| ja | 106 | < 0.1 % | 0 | 1 | 106 | 16/12/2026 | 16/12/2026 |
| zh | 88 | < 0.1 % | 11 | 2 | 44 | 07/12/2026 | 22/12/2026 |
| tr | 61 | < 0.1 % | 0 | 1 | 61 | 16/12/2026 | 16/12/2026 |
| pt | 57 | < 0.1 % | 0 | 1 | 57 | 08/12/2026 | 08/12/2026 |
| nl | 41 | < 0.1 % | 41 | 1 | 41 | 20/12/2026 | 20/12/2026 |
| mk | 30 | < 0.1 % | 30 | 1 | 30 | 17/12/2026 | 17/12/2026 |

### Pages in generated books per hour / Pages des livres générés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per hour (UTC) 21/12 07h - 23/12 06h"
    x-axis ["21/12", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "22/12", "01", "02", "03", "04", "05", "06", "07", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "23/12", "01​", "02​", "03​", "04​", "05​", "06​"]
    y-axis "Pages" 0 --> 29143
    bar [1847, 0, 340, 584, 5433, 5496, 25341, 0, 340, 0, 95, 570, 0, 0, 68, 2080, 8454, 0, 3723, 49, 0, 4068, 2034, 0, 0, 0, 21, 0, 0, 38, 0, 56, 11, 0, 2646, 2109, 77, 0, 95, 0, 0, 1457, 0, 73, 2487, 0, 3790, 7]
```

### Pages in generated books per day / Pages des livres générés par jour (22 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 23/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 30555, 52857, 43482, 53783, 29994, 57580, 44417, 60246, 31794, 56369, 14927, 7814]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 946685
    bar [823204]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | hu | de | it | cs | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-23T06 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T05 | 3790 | 3790 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T03 | 2487 | 2487 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T02 | 73 | 0 | 73 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T00 | 1457 | 1457 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T21 | 95 | 95 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T19 | 77 | 77 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T18 | 2109 | 1046 | 0 | 0 | 1063 | 0 | 0 | 0 |
| 2026-12-22T17 | 2646 | 2646 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T15 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 11 |
| 2026-12-22T14 | 56 | 0 | 0 | 0 | 56 | 0 | 0 | 0 |
| 2026-12-22T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T12 | 38 | 38 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T09 | 21 | 21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T05 | 2034 | 2034 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T04 | 4068 | 4068 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T02 | 49 | 49 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T01 | 3723 | 3667 | 0 | 0 | 56 | 0 | 0 | 0 |
| 2026-12-22T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T23 | 8454 | 8454 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T22 | 2080 | 2080 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T21 | 68 | 0 | 0 | 0 | 68 | 0 | 0 | 0 |
| 2026-12-21T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T18 | 570 | 514 | 0 | 0 | 56 | 0 | 0 | 0 |
| 2026-12-21T17 | 95 | 95 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T15 | 340 | 340 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T13 | 25341 | 25341 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T12 | 5496 | 5496 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T11 | 5433 | 5433 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T10 | 584 | 584 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T09 | 340 | 340 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T07 | 1847 | 207 | 0 | 0 | 0 | 1640 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (22 days) / Par jour (22 jours)</summary>

| Period / Période | Total | fr | en | hu | de | it | cs | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-23 | 7814 | 7741 | 73 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22 | 14927 | 13741 | 0 | 0 | 1175 | 0 | 0 | 11 |
| 2026-12-21 | 56369 | 54538 | 67 | 0 | 124 | 1640 | 0 | 0 |
| 2026-12-20 | 31794 | 31722 | 31 | 0 | 0 | 0 | 0 | 41 |
| 2026-12-19 | 60246 | 55771 | 4086 | 384 | 5 | 0 | 0 | 0 |
| 2026-12-18 | 44417 | 44417 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17 | 57580 | 54956 | 2389 | 0 | 205 | 0 | 0 | 30 |
| 2026-12-16 | 29994 | 28419 | 1141 | 0 | 0 | 0 | 0 | 434 |
| 2026-12-15 | 53783 | 52969 | 800 | 0 | 0 | 0 | 0 | 14 |
| 2026-12-14 | 43482 | 41504 | 367 | 0 | 2 | 0 | 1091 | 518 |
| 2026-12-13 | 52857 | 39296 | 5270 | 7668 | 410 | 0 | 0 | 213 |
| 2026-12-12 | 30555 | 29901 | 622 | 0 | 32 | 0 | 0 | 0 |
| 2026-12-11 | 45304 | 42032 | 3176 | 0 | 60 | 0 | 0 | 36 |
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

| Period / Période | Total | fr | en | hu | de | it | cs | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 823204 | 771838 | 36439 | 8052 | 2464 | 1640 | 1091 | 1680 |

### Interface language / Langue de l'interface (22 days / jours)

1628 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

1628 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 23/12/2026"
    x-axis ["fr", "zh", "en", "de", "es", "pt", "cs", "hu", "ja", "ar", "nl", "tr"]
    y-axis "Generations" 0 --> 1418
    bar [1233, 273, 72, 23, 15, 3, 2, 2, 2, 1, 1, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 1233 | 75.7 % | 773161 | 627 | 22 |
| zh | 273 | 16.8 % | 6198 | 23 | 12 |
| en | 72 | 4.4 % | 34888 | 485 | 19 |
| de | 23 | 1.4 % | 4236 | 184 | 9 |
| es | 15 | 0.9 % | 1235 | 82 | 6 |
| pt | 3 | 0.2 % | 464 | 155 | 2 |
| cs | 2 | 0.1 % | 1091 | 546 | 1 |
| hu | 2 | 0.1 % | 7668 | 3834 | 1 |
| ja | 2 | 0.1 % | 106 | 53 | 1 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |
| nl | 1 | 0.1 % | 41 | 41 | 1 |
| tr | 1 | 0.1 % | 61 | 61 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-23T06 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T05 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T03 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T02 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-23T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T00 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T21 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T19 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T18 | 5 | 2 | 0 | 0 | 3 | 0 | 0 | 0 |
| 2026-12-22T17 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T15 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T14 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2026-12-22T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T12 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-22T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T09 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T05 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T04 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T02 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T01 | 8 | 7 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2026-12-22T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T23 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T22 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T21 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-21T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T18 | 6 | 5 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2026-12-21T17 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T15 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T13 | 63 | 63 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T12 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T11 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T10 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T09 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T07 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (22 days) / Par jour (22 jours)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-23 | 13 | 12 | 0 | 1 | 0 | 0 | 0 | 0 |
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
| 2026-12 | 1628 | 1233 | 273 | 72 | 23 | 15 | 3 | 9 |

### Sources by site / Provenance par site (22 days / jours)

96941 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

96941 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 23/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikisource", "Wikiversity", "Wikivoyage", "Web", "File"]
    y-axis "URLs" 0 --> 106197
    bar [92345, 4167, 166, 128, 117, 11, 5, 2]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 92345 | 95.3 % | 810487 | 11 |
| Wikibooks | 4167 | 4.3 % | 11394 | 6 |
| Commons | 166 | 0.2 % | 5931 | - |
| Wikisource | 128 | 0.1 % | 920 | 4 |
| Wikiversity | 117 | 0.1 % | 315 | 2 |
| Wikivoyage | 11 | < 0.1 % | 88 | 1 |
| Web | 5 | < 0.1 % | 13 | - |
| File / Fichier | 2 | < 0.1 % | 2 | - |

### Sources by site and language / Provenance par site et par langue (22 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 88079 | 90.9 % | 765650 |
| Wikipedia | en | 2951 | 3.0 % | 33060 |
| Wikibooks | en | 2689 | 2.8 % | 3199 |
| Wikibooks | fr | 1087 | 1.1 % | 5634 |
| Wikipedia | hu | 654 | 0.7 % | 8052 |
| Wikipedia | de | 352 | 0.4 % | 1341 |
| Wikipedia | cs | 170 | 0.2 % | 1091 |
| Commons | - | 166 | 0.2 % | 5931 |
| Wikibooks | it | 166 | 0.2 % | 1640 |
| Wikibooks | pl | 126 | 0.1 % | 249 |
| Wikipedia | es | 108 | 0.1 % | 1048 |
| Wikiversity | de | 102 | 0.1 % | 232 |
| Wikisource | fr | 83 | 0.1 % | 554 |
| Wikibooks | de | 82 | 0.1 % | 611 |
| Wikisource | de | 40 | < 0.1 % | 280 |
| Wikibooks | tr | 17 | < 0.1 % | 61 |
| Wikiversity | en | 15 | < 0.1 % | 83 |
| Wikivoyage | en | 11 | < 0.1 % | 88 |
| Wikipedia | ja | 9 | < 0.1 % | 106 |
| Wikipedia | nl | 8 | < 0.1 % | 41 |
| Wikipedia | mk | 7 | < 0.1 % | 30 |
| Wikipedia | pt | 6 | < 0.1 % | 57 |
| Web | - | 5 | < 0.1 % | 13 |
| Wikisource | zh | 4 | < 0.1 % | 77 |
| File / Fichier | - | 2 | < 0.1 % | 2 |
| Wikipedia | zh | 1 | < 0.1 % | 11 |
| Wikisource | en | 1 | < 0.1 % | 9 |

### URLs per hour / Adresses par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per hour (UTC) 21/12 07h - 23/12 06h"
    x-axis ["21/12", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "22/12", "01", "02", "03", "04", "05", "06", "07", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "23/12", "01​", "02​", "03​", "04​", "05​", "06​"]
    y-axis "URLs" 0 --> 2767
    bar [177, 0, 8, 26, 254, 236, 2406, 0, 8, 0, 17, 73, 0, 0, 10, 177, 1754, 0, 360, 4, 0, 642, 321, 0, 0, 0, 2, 0, 0, 12, 0, 8, 1, 0, 568, 408, 9, 0, 28, 0, 0, 111, 0, 3, 226, 0, 659, 1]
```

### URLs per day / Adresses par jour (22 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 23/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]
    y-axis "URLs" 0 --> 10207
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 3512, 4639, 5694, 6389, 5173, 5432, 4727, 8049, 4739, 5810, 2363, 1000]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 111483
    bar [96941]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikisource | Wikiversity | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-23T06 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T05 | 659 | 659 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T03 | 226 | 154 | 72 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T02 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T00 | 111 | 111 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T21 | 28 | 28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T19 | 9 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T18 | 80 | 80 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T17 | 568 | 568 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T15 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T14 | 8 | 0 | 0 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-22T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T12 | 12 | 0 | 11 | 0 | 0 | 0 | 0 | 1 |
| 2026-12-22T11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T09 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T05 | 321 | 321 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T04 | 642 | 642 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T02 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T01 | 360 | 352 | 0 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-22T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T23 | 1754 | 1754 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T22 | 177 | 177 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T21 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T18 | 73 | 65 | 0 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-21T17 | 17 | 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T15 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T13 | 2406 | 2406 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T12 | 236 | 236 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T11 | 254 | 254 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T10 | 26 | 26 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T09 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T07 | 177 | 11 | 166 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (22 days) / Par jour (22 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikisource | Wikiversity | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-23 | 1000 | 928 | 72 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22 | 2035 | 1998 | 20 | 0 | 16 | 0 | 0 | 1 |
| 2026-12-21 | 5810 | 5619 | 183 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-20 | 4575 | 4545 | 30 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-19 | 8044 | 8033 | 0 | 0 | 0 | 0 | 11 | 0 |
| 2026-12-18 | 4727 | 4707 | 20 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-17 | 5202 | 5126 | 76 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-16 | 5066 | 5028 | 19 | 0 | 19 | 0 | 0 | 0 |
| 2026-12-15 | 6315 | 6303 | 8 | 4 | 0 | 0 | 0 | 0 |
| 2026-12-14 | 5658 | 5551 | 99 | 6 | 0 | 2 | 0 | 0 |
| 2026-12-13 | 4207 | 4169 | 28 | 4 | 1 | 4 | 0 | 1 |
| 2026-12-12 | 3454 | 3280 | 164 | 2 | 0 | 8 | 0 | 0 |
| 2026-12-11 | 6489 | 5686 | 766 | 10 | 8 | 19 | 0 | 0 |
| 2026-12-10 | 2090 | 2077 | 11 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 4444 | 4439 | 0 | 2 | 0 | 2 | 0 | 1 |
| 2026-12-08 | 2114 | 1997 | 51 | 54 | 0 | 12 | 0 | 0 |
| 2026-12-07 | 5806 | 5651 | 0 | 68 | 39 | 44 | 0 | 4 |
| 2026-12-06 | 3633 | 3492 | 76 | 12 | 29 | 24 | 0 | 0 |
| 2026-12-05 | 3000 | 2992 | 4 | 2 | 0 | 2 | 0 | 0 |
| 2026-12-04 | 1565 | 1533 | 24 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-03 | 4303 | 4177 | 126 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | 2924 | 2924 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikisource | Wikiversity | Wikivoyage | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 92461 | 90255 | 1777 | 166 | 128 | 117 | 11 | 7 |

## 3. Books / Livres

### Pages per book / Pages par livre (1820 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 1820 | 291 | 511 | 3 | 4790 | 930912 |
| Articles | 1820 | 34 | 58 | 0 | 300 | 106104 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 23/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 492
    bar [358, 135, 256, 427, 340, 234, 70]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 1605 | 99.1 % |
| A5 portrait | 6 | 0.4 % |
| Letter portrait | 4 | 0.2 % |
| custom portrait | 3 | 0.2 % |
| A4 landscape | 1 | 0.1 % |

### Features used / Fonctions utilisées (1619 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (1619 of 1820) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (1619 sur 1820) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Chapters / Chapitres | 608 | 37.6 % |
| Subtitle / Sous-titre | 559 | 34.5 % |
| Author / Auteur | 227 | 14.0 % |
| Imported documents / Documents importés | 178 | 11.0 % |
| Documents by address / Documents par adresse | 176 | 10.9 % |
| Introduction | 125 | 7.7 % |
| Exploration of linked articles / Exploration des articles liés | 18 | 1.1 % |
| Cover colour / Couleur de couverture | 14 | 0.9 % |
| Cover font / Police de couverture | 13 | 0.8 % |
| Conclusion | 12 | 0.7 % |
| Back logo / Logo de dernière page | 11 | 0.7 % |
| No cover logo / Sans logo de couverture | 11 | 0.7 % |
| Back colour / Couleur de dernière page | 10 | 0.6 % |
| Custom margins / Marges modifiées | 9 | 0.6 % |
| Cover image / Image de couverture | 8 | 0.5 % |
| No table of contents / Sans table des matières | 8 | 0.5 % |
| Back image / Image de dernière page | 7 | 0.4 % |
| Binding margin / Marge de reliure | 5 | 0.3 % |
| Chapter description / Description de chapitre | 4 | 0.2 % |
| Sub-chapters / Sous-chapitres | 4 | 0.2 % |
| Custom format / Format personnalisé | 3 | 0.2 % |
| Volumes | 2 | 0.1 % |
| Landscape / Paysage | 1 | 0.1 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |
| Table of contents at the end / Table des matières à la fin | 0 | 0.0 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (1619) |
|---|--:|
| Chapters / Chapitres | 608 (37.6 %) |
| Subtitle / Sous-titre | 559 (34.5 %) |
| Author / Auteur | 227 (14.0 %) |
| Imported documents / Documents importés | 178 (11.0 %) |
| Documents by address / Documents par adresse | 176 (10.9 %) |
| Introduction | 125 (7.7 %) |
| Exploration of linked articles / Exploration des articles liés | 18 (1.1 %) |
| Cover colour / Couleur de couverture | 14 (0.9 %) |
| Cover font / Police de couverture | 13 (0.8 %) |
| Conclusion | 12 (0.7 %) |
| Back logo / Logo de dernière page | 11 (0.7 %) |
| No cover logo / Sans logo de couverture | 11 (0.7 %) |
| Back colour / Couleur de dernière page | 10 (0.6 %) |
| Custom margins / Marges modifiées | 9 (0.6 %) |
| Cover image / Image de couverture | 8 (0.5 %) |
| No table of contents / Sans table des matières | 8 (0.5 %) |
| Back image / Image de dernière page | 7 (0.4 %) |
| Binding margin / Marge de reliure | 5 (0.3 %) |
| Chapter description / Description de chapitre | 4 (0.2 %) |
| Sub-chapters / Sous-chapitres | 4 (0.2 %) |
| Custom format / Format personnalisé | 3 (0.2 %) |
| Volumes | 2 (0.1 %) |
| Landscape / Paysage | 1 (0.1 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |

### Repeated generations / Générations répétées (492 of 1619 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 137 |
| 3-10 s | 16 |
| 11-60 s | 177 |
| 1-10 min | 129 |
| > 10 min | 33 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 21/12 07h - 23/12 06h"
    x-axis ["21/12", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "22/12", "01", "02", "03", "04", "05", "06", "07", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "23/12", "01​", "02​", "03​", "04​", "05​", "06​"]
    y-axis "Pages" 0 --> 29518
    bar [1864, 0, 346, 593, 5484, 5534, 25667, 0, 346, 0, 98, 587, 0, 0, 76, 2132, 8527, 0, 3827, 52, 0, 4122, 2061, 0, 0, 0, 24, 0, 0, 56, 0, 59, 14, 0, 2670, 2168, 80, 0, 99, 0, 0, 1468, 0, 77, 2505, 0, 3829, 9]
```

### Pages of finished books per day / Pages des livres terminés par jour (34 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 23/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21​", "22​", "23​"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 31485, 53385, 44501, 54581, 30470, 58373, 45029, 61103, 32362, 57086, 15232, 7888]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 1010691
    bar [52051, 878861]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-23T06 | 1 | 9 | 9 | 9 | 9 | 1 |
| 2026-12-23T05 | 6 | 3829 | 588 | 638 | 1011 | 659 |
| 2026-12-23T04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T03 | 2 | 2505 | 1252 | 1252 | 2214 | 226 |
| 2026-12-23T02 | 1 | 77 | 77 | 77 | 77 | 3 |
| 2026-12-23T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-23T00 | 3 | 1468 | 690 | 489 | 690 | 111 |
| 2026-12-22T23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T21 | 1 | 99 | 99 | 99 | 99 | 28 |
| 2026-12-22T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T19 | 1 | 80 | 80 | 80 | 80 | 9 |
| 2026-12-22T18 | 5 | 2168 | 402 | 434 | 528 | 408 |
| 2026-12-22T17 | 3 | 2670 | 1011 | 890 | 1011 | 568 |
| 2026-12-22T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T15 | 1 | 14 | 14 | 14 | 14 | 1 |
| 2026-12-22T14 | 1 | 59 | 59 | 59 | 59 | 8 |
| 2026-12-22T13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T12 | 2 | 56 | 28 | 28 | 45 | 11 |
| 2026-12-22T11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T09 | 1 | 24 | 24 | 24 | 24 | 2 |
| 2026-12-22T08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T05 | 3 | 2061 | 687 | 687 | 687 | 321 |
| 2026-12-22T04 | 6 | 4122 | 687 | 687 | 687 | 642 |
| 2026-12-22T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-22T02 | 1 | 52 | 52 | 52 | 52 | 4 |
| 2026-12-22T01 | 8 | 3827 | 400 | 478 | 1028 | 360 |
| 2026-12-22T00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T23 | 11 | 8527 | 807 | 775 | 807 | 1754 |
| 2026-12-21T22 | 8 | 2132 | 302 | 266 | 302 | 177 |
| 2026-12-21T21 | 2 | 76 | 38 | 38 | 38 | 10 |
| 2026-12-21T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T19 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T18 | 6 | 587 | 129 | 98 | 129 | 73 |
| 2026-12-21T17 | 1 | 98 | 98 | 98 | 98 | 17 |
| 2026-12-21T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T15 | 2 | 346 | 173 | 173 | 173 | 8 |
| 2026-12-21T14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T13 | 63 | 25667 | 164 | 407 | 3691 | 2406 |
| 2026-12-21T12 | 6 | 5534 | 1297 | 922 | 1297 | 236 |
| 2026-12-21T11 | 9 | 5484 | 72 | 609 | 1297 | 254 |
| 2026-12-21T10 | 3 | 593 | 210 | 198 | 210 | 26 |
| 2026-12-21T09 | 2 | 346 | 173 | 173 | 173 | 8 |
| 2026-12-21T08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-21T07 | 3 | 1864 | 827 | 621 | 827 | 177 |

</details>

<details markdown="1">
<summary>Per day (34 days) / Par jour (34 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-23 | 13 | 7888 | 528 | 607 | 2214 | 1000 |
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
| 2026-12 | 1681 | 878861 | 300 | 523 | 4790 | 101179 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-22: **280894** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-16T06":26,"2026-12-16T07":35,"2026-12-16T08":31,"2026-12-16T09":73,"2026-12-16T10":87,"2026-12-16T11":69,"2026-12-16T17":193,"2026-12-16T18":599,"2026-12-16T19":521,"2026-12-16T20":438,"2026-12-16T21":441,"2026-12-16T22":432,"2026-12-16T23":492,"2026-12-17T00":357,"2026-12-17T01":440,"2026-12-17T02":385,"2026-12-17T03":347,"2026-12-17T04":292,"2026-12-17T05":252,"2026-12-17T06":302,"2026-12-17T07":76,"2026-12-17T08":71,"2026-12-17T09":40,"2026-12-17T10":185,"2026-12-17T11":50,"2026-12-17T12":78,"2026-12-17T13":54,"2026-12-17T14":312,"2026-12-17T15":88,"2026-12-17T16":57,"2026-12-17T17":523,"2026-12-17T18":478,"2026-12-17T19":480,"2026-12-17T20":443,"2026-12-17T21":478,"2026-12-17T22":468,"2026-12-17T23":459,"2026-12-18T00":397,"2026-12-18T01":297,"2026-12-18T02":326,"2026-12-18T03":287,"2026-12-18T04":403,"2026-12-18T05":340,"2026-12-18T06":44,"2026-12-18T07":38,"2026-12-18T08":65,"2026-12-18T09":83,"2026-12-18T10":93,"2026-12-18T11":52,"2026-12-18T12":40,"2026-12-18T13":60,"2026-12-18T14":24,"2026-12-18T15":55,"2026-12-18T16":157,"2026-12-18T17":451,"2026-12-18T18":326,"2026-12-18T19":379,"2026-12-18T20":339,"2026-12-18T21":367,"2026-12-18T22":333,"2026-12-18T23":387,"2026-12-19T00":344,"2026-12-19T01":294,"2026-12-19T02":416,"2026-12-19T03":318,"2026-12-19T04":651,"2026-12-19T05":616,"2026-12-19T06":39,"2026-12-19T07":32,"2026-12-19T08":43,"2026-12-19T09":20,"2026-12-19T10":30,"2026-12-19T11":37,"2026-12-19T12":22,"2026-12-19T13":62,"2026-12-19T14":25,"2026-12-19T15":12,"2026-12-19T16":111,"2026-12-19T17":532,"2026-12-19T18":365,"2026-12-19T19":487,"2026-12-19T20":314,"2026-12-19T21":367,"2026-12-19T22":357,"2026-12-19T23":367,"2026-12-20T00":337,"2026-12-20T01":396,"2026-12-20T02":277,"2026-12-20T03":305,"2026-12-20T04":516,"2026-12-20T05":44,"2026-12-20T23":153,"2026-12-21T00":382,"2026-12-21T01":268,"2026-12-21T02":266,"2026-12-21T03":216,"2026-12-21T04":817,"2026-12-21T05":190,"2026-12-21T06":47,"2026-12-21T07":20,"2026-12-21T08":14,"2026-12-21T09":18,"2026-12-21T10":21,"2026-12-21T11":35,"2026-12-21T12":21,"2026-12-21T13":8083,"2026-12-21T14":20,"2026-12-21T15":74,"2026-12-21T16":18,"2026-12-21T17":164,"2026-12-21T18":205,"2026-12-21T19":65,"2026-12-21T20":156,"2026-12-21T21":56,"2026-12-21T22":244,"2026-12-21T23":103,"2026-12-22T00":187,"2026-12-22T01":193,"2026-12-22T02":165,"2026-12-22T03":167,"2026-12-22T04":921,"2026-12-22T05":653,"2026-12-22T06":300,"2026-12-22T07":189,"2026-12-22T08":339,"2026-12-22T09":199,"2026-12-22T10":41,"2026-12-22T11":22,"2026-12-22T12":63,"2026-12-22T13":64,"2026-12-22T14":40,"2026-12-22T15":33,"2026-12-22T16":63,"2026-12-22T17":1096,"2026-12-22T18":165,"2026-12-22T19":203,"2026-12-22T20":170,"2026-12-22T21":181,"2026-12-22T22":293,"2026-12-22T23":290,"2026-12-23T00":266,"2026-12-23T01":272,"2026-12-23T02":289,"2026-12-23T03":240,"2026-12-23T04":563,"2026-12-23T05":386,"2026-12-23T06":19}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 21/12 07h - 23/12 06h"
    x-axis ["21/12", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "22/12", "01", "02", "03", "04", "05", "06", "07", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "23/12", "01​", "02​", "03​", "04​", "05​", "06​"]
    y-axis "Hits" 0 --> 9296
    bar [20, 14, 18, 21, 35, 21, 8083, 20, 74, 18, 164, 205, 65, 156, 56, 244, 103, 187, 193, 165, 167, 921, 653, 300, 189, 339, 199, 41, 22, 63, 64, 40, 33, 63, 1096, 165, 203, 170, 181, 293, 290, 266, 272, 289, 240, 563, 386, 19]
```

### Daily hits / Hits par jour (52 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 22/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539, 3905, 4775, 4767, 4639, 4076, 3821, 2921, 3201, 2535, 4494, 3319]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 298599
    bar [21243, 259651]
```
