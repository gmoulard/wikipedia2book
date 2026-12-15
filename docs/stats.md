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
    title "Hourly generations (UTC) 13/12 20h - 15/12 19h"
    x-axis ["13/12", "21", "22", "23", "14/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21​", "22​", "23​", "15/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​"]
    y-axis "Generations" 0 --> 20
    bar [1, 4, 7, 0, 0, 0, 17, 0, 0, 0, 0, 1, 8, 9, 0, 14, 7, 2, 2, 4, 2, 2, 4, 7, 0, 12, 4, 0, 1, 2, 7, 3, 2, 5, 8, 5, 4, 13, 13, 3, 11, 11, 6, 2, 0, 5, 0, 2]
```

### Daily PDF generations / Générations de PDF par jour (27 days)

Since 2026-11-19: **1753** generations, 1323 finished, 37 with an error, 393 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **1753** générations, 1323 terminées, 37 en erreur, 393 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 15/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 61, 140, 71, 98, 95, 103]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 1817
    bar [173, 1580]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (14 days / jours)

507852 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

507852 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 15/12/2026"
    x-axis ["fr", "en", "hu", "cs", "de", "es", "pl", "zh", "pt"]
    y-axis "Pages" 0 --> 538766
    bar [468492, 28482, 7668, 1091, 955, 781, 249, 77, 57]
```

### Statistics by language / Statistiques par langue (14 days / jours)

9 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 468492 | 92.2 % | 263465 | 14 | 33464 | 02/12/2026 | 15/12/2026 |
| en | 28482 | 5.6 % | 10141 | 11 | 2589 | 03/12/2026 | 15/12/2026 |
| hu | 7668 | 1.5 % | 7668 | 1 | 7668 | 13/12/2026 | 13/12/2026 |
| cs | 1091 | 0.2 % | 1091 | 1 | 1091 | 14/12/2026 | 14/12/2026 |
| de | 955 | 0.2 % | 512 | 11 | 87 | 03/12/2026 | 14/12/2026 |
| es | 781 | 0.2 % | 781 | 4 | 195 | 11/12/2026 | 15/12/2026 |
| pl | 249 | < 0.1 % | 0 | 1 | 249 | 03/12/2026 | 03/12/2026 |
| zh | 77 | < 0.1 % | 0 | 1 | 77 | 07/12/2026 | 07/12/2026 |
| pt | 57 | < 0.1 % | 0 | 1 | 57 | 08/12/2026 | 08/12/2026 |

### Pages in generated books per hour / Pages des livres générés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per hour (UTC) 13/12 18h - 15/12 17h"
    x-axis ["13/12", "19", "20", "21", "22", "23", "14/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19​", "20​", "21​", "22​", "23​", "15/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​"]
    y-axis "Pages" 0 --> 15850
    bar [0, 480, 87, 708, 1883, 0, 0, 0, 7366, 0, 0, 0, 0, 1190, 2630, 2477, 0, 13782, 1633, 75, 0, 1091, 722, 0, 3038, 1866, 0, 7122, 490, 0, 3, 0, 8974, 67, 0, 2786, 2933, 909, 953, 7145, 6305, 1223, 2482, 6822, 156, 0, 0, 814]
```

### Pages in generated books per day / Pages des livres générés par jour (14 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 15/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24513, 45304, 30555, 52857, 43482, 41572]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 584030
    bar [507852]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | hu | cs | de | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-15T17 | 814 | 814 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T14 | 156 | 156 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T13 | 6822 | 6822 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T12 | 2482 | 2482 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T11 | 1223 | 1216 | 7 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T10 | 6305 | 6305 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T09 | 7145 | 6995 | 136 | 0 | 0 | 0 | 14 | 0 |
| 2026-12-15T08 | 953 | 953 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T07 | 909 | 909 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T06 | 2933 | 2513 | 420 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T05 | 2786 | 2786 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T03 | 67 | 0 | 67 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T02 | 8974 | 8974 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T00 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T22 | 490 | 0 | 0 | 0 | 0 | 0 | 490 | 0 |
| 2026-12-14T21 | 7122 | 7120 | 0 | 0 | 0 | 2 | 0 | 0 |
| 2026-12-14T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T19 | 1866 | 1838 | 0 | 0 | 0 | 0 | 28 | 0 |
| 2026-12-14T18 | 3038 | 3038 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T16 | 722 | 608 | 114 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T15 | 1091 | 0 | 0 | 0 | 1091 | 0 | 0 | 0 |
| 2026-12-14T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T13 | 75 | 75 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T12 | 1633 | 1380 | 253 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T11 | 13782 | 13782 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T09 | 2477 | 2477 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T08 | 2630 | 2630 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T07 | 1190 | 1190 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T02 | 7366 | 7366 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T22 | 1883 | 1770 | 0 | 0 | 0 | 0 | 113 | 0 |
| 2026-12-13T21 | 708 | 708 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T20 | 87 | 87 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T19 | 480 | 480 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (14 days) / Par jour (14 jours)</summary>

| Period / Période | Total | fr | en | hu | cs | de | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-15 | 41572 | 40928 | 630 | 0 | 0 | 0 | 14 | 0 |
| 2026-12-14 | 43482 | 41504 | 367 | 0 | 1091 | 2 | 518 | 0 |
| 2026-12-13 | 52857 | 39296 | 5270 | 7668 | 0 | 410 | 213 | 0 |
| 2026-12-12 | 30555 | 29901 | 622 | 0 | 0 | 32 | 0 | 0 |
| 2026-12-11 | 45304 | 42032 | 3176 | 0 | 0 | 60 | 36 | 0 |
| 2026-12-10 | 24513 | 24513 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 45375 | 45291 | 76 | 0 | 0 | 8 | 0 | 0 |
| 2026-12-08 | 17479 | 15478 | 1825 | 0 | 0 | 119 | 0 | 57 |
| 2026-12-07 | 61869 | 58543 | 3129 | 0 | 0 | 120 | 0 | 77 |
| 2026-12-06 | 37133 | 36993 | 112 | 0 | 0 | 28 | 0 | 0 |
| 2026-12-05 | 20191 | 20189 | 0 | 0 | 0 | 2 | 0 | 0 |
| 2026-12-04 | 19318 | 9586 | 9624 | 0 | 0 | 108 | 0 | 0 |
| 2026-12-03 | 33440 | 29474 | 3651 | 0 | 0 | 66 | 0 | 249 |
| 2026-12-02 | 34764 | 34764 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | en | hu | cs | de | es | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 507852 | 468492 | 28482 | 7668 | 1091 | 955 | 781 | 383 |

### Interface language / Langue de l'interface (14 days / jours)

1100 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

1100 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 15/12/2026"
    x-axis ["fr", "zh", "en", "de", "es", "pt", "cs", "hu", "ar"]
    y-axis "Generations" 0 --> 853
    bar [741, 272, 52, 14, 13, 3, 2, 2, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 741 | 67.4 % | 468170 | 632 | 14 |
| zh | 272 | 24.7 % | 6187 | 23 | 11 |
| en | 52 | 4.7 % | 26317 | 506 | 13 |
| de | 14 | 1.3 % | 2932 | 209 | 6 |
| es | 13 | 1.2 % | 959 | 74 | 4 |
| pt | 3 | 0.3 % | 464 | 155 | 2 |
| cs | 2 | 0.2 % | 1091 | 546 | 1 |
| hu | 2 | 0.2 % | 7668 | 3834 | 1 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-15T17 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T14 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T13 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T12 | 11 | 9 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T11 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-15T10 | 13 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T09 | 13 | 10 | 0 | 1 | 0 | 2 | 0 | 0 |
| 2026-12-15T08 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T07 | 5 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T06 | 8 | 7 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-15T05 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T03 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-15T02 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T00 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T22 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 2026-12-14T21 | 10 | 8 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T19 | 5 | 2 | 2 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-14T18 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T16 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-12-14T15 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 2026-12-14T14 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T13 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T12 | 7 | 4 | 0 | 1 | 0 | 2 | 0 | 0 |
| 2026-12-14T11 | 14 | 14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T09 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T08 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T07 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T02 | 17 | 15 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T22 | 7 | 5 | 0 | 0 | 0 | 2 | 0 | 0 |
| 2026-12-13T21 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T20 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T19 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (14 days) / Par jour (14 jours)</summary>

| Period / Période | Total | fr | zh | en | de | es | pt | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-15 | 85 | 75 | 4 | 4 | 0 | 2 | 0 | 0 |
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
| 2026-12 | 1100 | 741 | 272 | 52 | 14 | 13 | 3 | 5 |

### Sources by site / Provenance par site (14 days / jours)

58245 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

58245 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 15/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikiversity", "Wikisource", "Web", "File"]
    y-axis "URLs" 0 --> 62248
    bar [54128, 3743, 166, 117, 85, 4, 2]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 54128 | 92.9 % | 498084 | 7 |
| Wikibooks | 3743 | 6.4 % | 8874 | 4 |
| Commons | 166 | 0.3 % | 5931 | - |
| Wikiversity | 117 | 0.2 % | 315 | 2 |
| Wikisource | 85 | 0.1 % | 579 | 4 |
| Web | 4 | < 0.1 % | 4 | - |
| File / Fichier | 2 | < 0.1 % | 2 | - |

### Sources by site and language / Provenance par site et par langue (14 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 50900 | 87.4 % | 462985 |
| Wikibooks | en | 2670 | 4.6 % | 3093 |
| Wikipedia | en | 2348 | 4.0 % | 25297 |
| Wikibooks | fr | 941 | 1.6 % | 5126 |
| Wikipedia | hu | 600 | 1.0 % | 7668 |
| Wikipedia | cs | 170 | 0.3 % | 1091 |
| Commons | - | 166 | 0.3 % | 5931 |
| Wikibooks | pl | 126 | 0.2 % | 249 |
| Wikiversity | de | 102 | 0.2 % | 232 |
| Wikipedia | es | 91 | 0.2 % | 781 |
| Wikisource | fr | 64 | 0.1 % | 381 |
| Wikisource | de | 16 | < 0.1 % | 112 |
| Wikiversity | en | 15 | < 0.1 % | 83 |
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
    title "URLs per hour (UTC) 13/12 18h - 15/12 17h"
    x-axis ["13/12", "19", "20", "21", "22", "23", "14/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19​", "20​", "21​", "22​", "23​", "15/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​"]
    y-axis "URLs" 0 --> 2360
    bar [0, 96, 11, 136, 367, 0, 0, 0, 600, 0, 0, 0, 0, 200, 364, 292, 0, 2052, 314, 12, 2, 170, 44, 0, 332, 148, 0, 1122, 42, 0, 1, 0, 1372, 5, 0, 428, 283, 104, 76, 572, 450, 85, 306, 1188, 34, 0, 0, 82]
```

### URLs per day / Adresses par jour (14 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 15/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
    y-axis "URLs" 0 --> 10207
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2090, 8875, 3512, 4639, 5694, 4986]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 66982
    bar [58245]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-15T17 | 82 | 82 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T14 | 34 | 26 | 8 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T13 | 1188 | 1188 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T12 | 306 | 304 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-15T11 | 84 | 84 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T10 | 450 | 450 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T09 | 546 | 546 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T08 | 76 | 76 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T07 | 104 | 102 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-15T06 | 252 | 252 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T05 | 428 | 428 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T03 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T02 | 1372 | 1372 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T00 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T22 | 42 | 42 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T21 | 1122 | 1120 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-14T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T19 | 142 | 140 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-14T18 | 332 | 332 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T16 | 42 | 42 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T15 | 170 | 170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T14 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-14T13 | 12 | 1 | 11 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T12 | 286 | 198 | 88 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T11 | 2052 | 2052 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T09 | 292 | 292 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T08 | 364 | 364 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T07 | 200 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T02 | 600 | 598 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-14T01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T22 | 340 | 340 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T21 | 136 | 136 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T20 | 11 | 0 | 11 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T19 | 96 | 96 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (14 days) / Par jour (14 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-15 | 4928 | 4916 | 8 | 4 | 0 | 0 | 0 | 0 |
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
| 2026-12 | 54615 | 52884 | 1357 | 166 | 117 | 85 | 4 | 2 |

## 3. Books / Livres

### Pages per book / Pages par livre (1292 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 1292 | 243 | 473 | 3 | 4790 | 611060 |
| Articles | 1292 | 28 | 52 | 0 | 300 | 67409 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 15/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 362
    bar [313, 81, 201, 314, 190, 143, 50]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 1079 | 98.9 % |
| A5 portrait | 6 | 0.5 % |
| Letter portrait | 3 | 0.3 % |
| custom portrait | 2 | 0.2 % |
| A4 landscape | 1 | 0.1 % |

### Features used / Fonctions utilisées (1091 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (1091 of 1292) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (1091 sur 1292) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Chapters / Chapitres | 361 | 33.1 % |
| Subtitle / Sous-titre | 347 | 31.8 % |
| Author / Auteur | 191 | 17.5 % |
| Imported documents / Documents importés | 177 | 16.2 % |
| Documents by address / Documents par adresse | 175 | 16.0 % |
| Introduction | 97 | 8.9 % |
| Exploration of linked articles / Exploration des articles liés | 14 | 1.3 % |
| Cover font / Police de couverture | 13 | 1.2 % |
| Conclusion | 12 | 1.1 % |
| Cover colour / Couleur de couverture | 12 | 1.1 % |
| Back logo / Logo de dernière page | 11 | 1.0 % |
| No cover logo / Sans logo de couverture | 11 | 1.0 % |
| Back colour / Couleur de dernière page | 10 | 0.9 % |
| Back image / Image de dernière page | 7 | 0.6 % |
| No table of contents / Sans table des matières | 7 | 0.6 % |
| Cover image / Image de couverture | 6 | 0.5 % |
| Chapter description / Description de chapitre | 3 | 0.3 % |
| Custom margins / Marges modifiées | 3 | 0.3 % |
| Custom format / Format personnalisé | 2 | 0.2 % |
| Volumes | 2 | 0.2 % |
| Landscape / Paysage | 1 | 0.1 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |
| Sub-chapters / Sous-chapitres | 1 | 0.1 % |
| Binding margin / Marge de reliure | 0 | 0.0 % |
| Table of contents at the end / Table des matières à la fin | 0 | 0.0 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (1091) |
|---|--:|
| Chapters / Chapitres | 361 (33.1 %) |
| Subtitle / Sous-titre | 347 (31.8 %) |
| Author / Auteur | 191 (17.5 %) |
| Imported documents / Documents importés | 177 (16.2 %) |
| Documents by address / Documents par adresse | 175 (16.0 %) |
| Introduction | 97 (8.9 %) |
| Exploration of linked articles / Exploration des articles liés | 14 (1.3 %) |
| Cover font / Police de couverture | 13 (1.2 %) |
| Conclusion | 12 (1.1 %) |
| Cover colour / Couleur de couverture | 12 (1.1 %) |
| Back logo / Logo de dernière page | 11 (1.0 %) |
| No cover logo / Sans logo de couverture | 11 (1.0 %) |
| Back colour / Couleur de dernière page | 10 (0.9 %) |
| Back image / Image de dernière page | 7 (0.6 %) |
| No table of contents / Sans table des matières | 7 (0.6 %) |
| Cover image / Image de couverture | 6 (0.5 %) |
| Chapter description / Description de chapitre | 3 (0.3 %) |
| Custom margins / Marges modifiées | 3 (0.3 %) |
| Custom format / Format personnalisé | 2 (0.2 %) |
| Volumes | 2 (0.2 %) |
| Landscape / Paysage | 1 (0.1 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Sub-chapters / Sous-chapitres | 1 (0.1 %) |
| Binding margin / Marge de reliure | 0 (0.0 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |

### Repeated generations / Générations répétées (371 of 1091 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 136 |
| 3-10 s | 9 |
| 11-60 s | 112 |
| 1-10 min | 91 |
| > 10 min | 23 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 13/12 18h - 15/12 17h"
    x-axis ["13/12", "19", "20", "21", "22", "23", "14/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19​", "20​", "21​", "22​", "23​", "15/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​"]
    y-axis "Pages" 0 --> 16117
    bar [0, 504, 90, 722, 1925, 0, 0, 0, 7666, 0, 0, 0, 0, 1207, 2716, 2562, 0, 14014, 1661, 85, 48, 1103, 739, 0, 3068, 1926, 0, 7206, 500, 0, 5, 0, 9030, 71, 0, 2811, 3000, 962, 964, 7255, 6419, 1252, 2619, 6877, 172, 0, 0, 835]
```

### Pages of finished books per day / Pages des livres terminés par jour (26 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 15/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24833, 46596, 31485, 53385, 44501, 42272]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 642861
    bar [52051, 559009]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-15T17 | 3 | 835 | 312 | 278 | 312 | 82 |
| 2026-12-15T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T14 | 4 | 172 | 43 | 43 | 54 | 34 |
| 2026-12-15T13 | 9 | 6877 | 967 | 764 | 967 | 1188 |
| 2026-12-15T12 | 11 | 2619 | 296 | 238 | 312 | 304 |
| 2026-12-15T11 | 3 | 1252 | 621 | 417 | 621 | 85 |
| 2026-12-15T10 | 13 | 6419 | 312 | 494 | 799 | 450 |
| 2026-12-15T09 | 13 | 7255 | 753 | 558 | 799 | 572 |
| 2026-12-15T08 | 2 | 964 | 482 | 482 | 753 | 76 |
| 2026-12-15T07 | 5 | 962 | 312 | 192 | 312 | 102 |
| 2026-12-15T06 | 8 | 3000 | 368 | 375 | 424 | 283 |
| 2026-12-15T05 | 5 | 2811 | 77 | 562 | 1290 | 428 |
| 2026-12-15T04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T03 | 1 | 71 | 71 | 71 | 71 | 5 |
| 2026-12-15T02 | 7 | 9030 | 1290 | 1290 | 1290 | 1372 |
| 2026-12-15T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-15T00 | 1 | 5 | 5 | 5 | 5 | 1 |
| 2026-12-14T23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T22 | 2 | 500 | 250 | 250 | 468 | 42 |
| 2026-12-14T21 | 10 | 7206 | 900 | 721 | 900 | 1122 |
| 2026-12-14T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T19 | 5 | 1926 | 32 | 385 | 944 | 146 |
| 2026-12-14T18 | 2 | 3068 | 1534 | 1534 | 1534 | 332 |
| 2026-12-14T17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T16 | 2 | 739 | 370 | 370 | 621 | 44 |
| 2026-12-14T15 | 2 | 1103 | 552 | 552 | 1084 | 170 |
| 2026-12-14T14 | 2 | 48 | 24 | 24 | 24 | 0 |
| 2026-12-14T13 | 2 | 85 | 42 | 42 | 45 | 12 |
| 2026-12-14T12 | 7 | 1661 | 299 | 237 | 400 | 314 |
| 2026-12-14T11 | 14 | 14014 | 1375 | 1001 | 1375 | 2052 |
| 2026-12-14T10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T09 | 9 | 2562 | 266 | 285 | 350 | 292 |
| 2026-12-14T08 | 8 | 2716 | 350 | 340 | 350 | 364 |
| 2026-12-14T07 | 1 | 1207 | 1207 | 1207 | 1207 | 200 |
| 2026-12-14T06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T02 | 17 | 7666 | 397 | 451 | 620 | 598 |
| 2026-12-14T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-14T00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-13T22 | 7 | 1925 | 361 | 275 | 361 | 367 |
| 2026-12-13T21 | 2 | 722 | 361 | 361 | 361 | 136 |
| 2026-12-13T20 | 1 | 90 | 90 | 90 | 90 | 11 |
| 2026-12-13T19 | 3 | 504 | 168 | 168 | 168 | 96 |
| 2026-12-13T18 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (26 days) / Par jour (26 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-15 | 85 | 42272 | 312 | 497 | 1290 | 4982 |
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
| 2026-12 | 1153 | 559009 | 267 | 485 | 4790 | 62484 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-14: **251888** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-08T19":76,"2026-12-08T20":150,"2026-12-08T21":23,"2026-12-08T22":101,"2026-12-08T23":21,"2026-12-09T00":45,"2026-12-09T01":39,"2026-12-09T02":44,"2026-12-09T03":17,"2026-12-09T04":12,"2026-12-09T05":9,"2026-12-09T06":92,"2026-12-09T07":219,"2026-12-09T08":25,"2026-12-09T09":168,"2026-12-09T10":51,"2026-12-09T11":129,"2026-12-09T17":11,"2026-12-09T18":251,"2026-12-09T19":114,"2026-12-09T20":30,"2026-12-09T21":23,"2026-12-09T22":17,"2026-12-09T23":14,"2026-12-10T00":54,"2026-12-10T01":22,"2026-12-10T02":57,"2026-12-10T03":27,"2026-12-10T04":39,"2026-12-10T05":47,"2026-12-10T06":16,"2026-12-10T07":8,"2026-12-10T08":15,"2026-12-10T09":24,"2026-12-10T10":8,"2026-12-10T11":86,"2026-12-10T12":264,"2026-12-10T13":247,"2026-12-10T14":112,"2026-12-10T15":129,"2026-12-10T16":175,"2026-12-10T17":117,"2026-12-10T18":148,"2026-12-10T19":172,"2026-12-10T20":129,"2026-12-10T21":75,"2026-12-10T22":127,"2026-12-10T23":109,"2026-12-11T00":162,"2026-12-11T01":108,"2026-12-11T02":106,"2026-12-11T03":181,"2026-12-11T04":231,"2026-12-11T05":172,"2026-12-11T06":116,"2026-12-11T07":127,"2026-12-11T08":71,"2026-12-11T09":40,"2026-12-11T10":21,"2026-12-11T11":23,"2026-12-11T12":24,"2026-12-11T13":111,"2026-12-11T14":173,"2026-12-11T15":130,"2026-12-11T16":104,"2026-12-11T17":496,"2026-12-11T18":406,"2026-12-11T19":458,"2026-12-11T20":434,"2026-12-11T21":476,"2026-12-11T22":411,"2026-12-11T23":432,"2026-12-12T00":389,"2026-12-12T01":447,"2026-12-12T02":255,"2026-12-12T03":249,"2026-12-12T04":456,"2026-12-12T05":81,"2026-12-12T06":60,"2026-12-12T07":54,"2026-12-12T08":63,"2026-12-12T09":18,"2026-12-12T10":68,"2026-12-12T11":55,"2026-12-12T12":94,"2026-12-12T13":487,"2026-12-12T14":526,"2026-12-12T19":73,"2026-12-12T20":87,"2026-12-12T21":113,"2026-12-12T22":253,"2026-12-12T23":1619,"2026-12-13T00":468,"2026-12-13T01":278,"2026-12-13T02":291,"2026-12-13T03":102,"2026-12-13T04":45,"2026-12-13T05":162,"2026-12-13T06":1025,"2026-12-13T07":514,"2026-12-13T08":450,"2026-12-13T09":510,"2026-12-13T10":671,"2026-12-13T11":310,"2026-12-13T12":52,"2026-12-13T13":89,"2026-12-13T14":33,"2026-12-13T15":88,"2026-12-13T16":17,"2026-12-13T17":486,"2026-12-13T18":478,"2026-12-13T19":401,"2026-12-13T20":420,"2026-12-13T21":451,"2026-12-13T22":520,"2026-12-13T23":378,"2026-12-14T00":371,"2026-12-14T01":332,"2026-12-14T02":347,"2026-12-14T03":350,"2026-12-14T04":365,"2026-12-14T05":150,"2026-12-14T06":21,"2026-12-14T07":47,"2026-12-14T08":68,"2026-12-14T09":44,"2026-12-14T10":25,"2026-12-14T11":106,"2026-12-14T12":78,"2026-12-14T13":43,"2026-12-14T14":49,"2026-12-14T15":438,"2026-12-14T16":70,"2026-12-14T17":814,"2026-12-14T18":834,"2026-12-14T19":839,"2026-12-14T20":829,"2026-12-14T21":808,"2026-12-14T22":857,"2026-12-14T23":677,"2026-12-15T00":836,"2026-12-15T01":803,"2026-12-15T02":467,"2026-12-15T03":551,"2026-12-15T04":737,"2026-12-15T05":194,"2026-12-15T06":67,"2026-12-15T07":64,"2026-12-15T08":44,"2026-12-15T09":99,"2026-12-15T10":36,"2026-12-15T11":46,"2026-12-15T12":39,"2026-12-15T13":40,"2026-12-15T14":20,"2026-12-15T15":49,"2026-12-15T16":104,"2026-12-15T17":753,"2026-12-15T18":628,"2026-12-15T19":523}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 13/12 20h - 15/12 19h"
    x-axis ["13/12", "21", "22", "23", "14/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21​", "22​", "23​", "15/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​"]
    y-axis "Hits" 0 --> 986
    bar [420, 451, 520, 378, 371, 332, 347, 350, 365, 150, 21, 47, 68, 44, 25, 106, 78, 43, 49, 438, 70, 814, 834, 839, 829, 808, 857, 677, 836, 803, 467, 551, 737, 194, 67, 64, 44, 99, 36, 46, 39, 40, 20, 49, 104, 753, 628, 523]
```

### Daily hits / Hits par jour (44 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 14/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444, 1597, 2539, 3905, 4775, 4767]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 265242
    bar [21243, 230645]
```
