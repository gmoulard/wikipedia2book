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
    title "Hourly generations (UTC) 08/12 16h - 10/12 15h"
    x-axis ["8/12", "17", "18", "19", "20", "21", "22", "23", "9/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "10/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​"]
    y-axis "Generations" 0 --> 18
    bar [0, 7, 0, 10, 3, 4, 3, 0, 0, 4, 0, 0, 1, 0, 9, 2, 1, 4, 5, 15, 4, 0, 1, 2, 0, 2, 2, 0, 4, 2, 2, 0, 6, 1, 0, 2, 6, 0, 1, 0, 10, 0, 0, 2, 7, 11, 6, 2]
```

### Daily PDF generations / Générations de PDF par jour (22 days)

Since 2026-11-19: **1239** generations, 906 finished, 23 with an error, 310 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **1239** générations, 906 terminées, 23 en erreur, 310 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 10/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 60, 54]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 1226
    bar [173, 1066]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (9 days / jours)

293883 pages of Wikimedia articles in finished books since 2026-12-02, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

293883 pages d'articles Wikimédia dans les livres terminés depuis le 02/12/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 02/12/2026 - 10/12/2026"
    x-axis ["fr", "en", "de", "pl", "zh", "pt"]
    y-axis "Pages" 0 --> 315827
    bar [274632, 18417, 451, 249, 77, 57]
```

### Statistics by language / Statistiques par langue (9 days / jours)

6 languages / langues. Share of the pages, pages of the last 7 days, days with at least one page, average pages on those days, first and last day seen.

Part des pages, pages des 7 derniers jours, jours avec au moins une page, moyenne de pages ces jours-là, premier et dernier jour vus.

| Language / Langue | Pages | Share / Part | Last 7 days / 7 derniers jours | Active days / Jours actifs | Pages per active day / Pages par jour actif | First day / Premier jour | Last day / Dernier jour |
|---|--:|--:|--:|--:|--:|---|---|
| fr | 274632 | 93.4 % | 210394 | 9 | 30515 | 02/12/2026 | 10/12/2026 |
| en | 18417 | 6.3 % | 14766 | 6 | 3070 | 03/12/2026 | 09/12/2026 |
| de | 451 | 0.2 % | 385 | 7 | 64 | 03/12/2026 | 09/12/2026 |
| pl | 249 | 0.1 % | 0 | 1 | 249 | 03/12/2026 | 03/12/2026 |
| zh | 77 | < 0.1 % | 77 | 1 | 77 | 07/12/2026 | 07/12/2026 |
| pt | 57 | < 0.1 % | 57 | 1 | 57 | 08/12/2026 | 08/12/2026 |

### Pages in generated books per hour / Pages des livres générés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per hour (UTC) 08/12 15h - 10/12 14h"
    x-axis ["8/12", "16", "17", "18", "19", "20", "21", "22", "23", "9/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "10/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "Pages" 0 --> 24538
    bar [0, 0, 749, 0, 4103, 1006, 456, 87, 0, 0, 448, 0, 0, 13, 0, 5138, 1468, 1091, 4014, 2778, 21337, 902, 0, 0, 0, 0, 2540, 0, 0, 0, 794, 4852, 0, 3546, 591, 0, 0, 540, 0, 87, 0, 5620, 0, 0, 704, 2712, 5522, 4992]
```

### Pages in generated books per day / Pages des livres générés par jour (9 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 02/12/2026 - 10/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10"]
    y-axis "Pages" 0 --> 71150
    bar [34764, 33440, 19318, 20191, 37133, 61869, 17479, 45375, 24314]
```

### Pages in generated books per month / Pages des livres générés par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per month"
    x-axis ["2026-12"]
    y-axis "Pages" 0 --> 337966
    bar [293883]
```

### Pages by language per hour, day and month / Pages par langue par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | en | de | pl | zh | pt |
|---|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-10T14 | 4992 | 4992 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T13 | 5522 | 5522 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T12 | 2712 | 2712 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T11 | 704 | 704 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T08 | 5620 | 5620 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T06 | 87 | 87 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T04 | 540 | 540 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T01 | 591 | 591 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T00 | 3546 | 3546 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T22 | 4852 | 4852 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T21 | 794 | 794 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T17 | 2540 | 2540 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T12 | 902 | 902 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T11 | 21337 | 21337 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T10 | 2778 | 2702 | 76 | 0 | 0 | 0 | 0 |
| 2026-12-09T09 | 4014 | 4006 | 0 | 8 | 0 | 0 | 0 |
| 2026-12-09T08 | 1091 | 1091 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T07 | 1468 | 1468 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T06 | 5138 | 5138 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T04 | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T01 | 448 | 448 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T22 | 87 | 0 | 0 | 87 | 0 | 0 | 0 |
| 2026-12-08T21 | 456 | 456 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T20 | 1006 | 1006 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T19 | 4103 | 4103 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T17 | 749 | 747 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-08T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (9 days) / Par jour (9 jours)</summary>

| Period / Période | Total | fr | en | de | pl | zh | pt |
|---|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-10 | 24314 | 24314 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 45375 | 45291 | 76 | 8 | 0 | 0 | 0 |
| 2026-12-08 | 17479 | 15478 | 1825 | 119 | 0 | 0 | 57 |
| 2026-12-07 | 61869 | 58543 | 3129 | 120 | 0 | 77 | 0 |
| 2026-12-06 | 37133 | 36993 | 112 | 28 | 0 | 0 | 0 |
| 2026-12-05 | 20191 | 20189 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-04 | 19318 | 9586 | 9624 | 108 | 0 | 0 | 0 |
| 2026-12-03 | 33440 | 29474 | 3651 | 66 | 249 | 0 | 0 |
| 2026-12-02 | 34764 | 34764 | 0 | 0 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | en | de | pl | zh | pt |
|---|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 293883 | 274632 | 18417 | 451 | 249 | 77 | 57 |

### Interface language / Langue de l'interface (9 days / jours)

683 finished books since 2026-12-02, by language of the interface used to generate them. Pages: articles and documents of those books (Wikimedia, Commons, other sites, imported files), before the cover, table of contents and licence.

683 livres terminés depuis le 02/12/2026, par langue de l'interface utilisée pour les générer. Pages : articles et documents de ces livres (Wikimédia, Commons, autres sites, fichiers importés), sans la couverture, la table des matières ni la licence. Source : langue de chaque génération dans les journaux de génération du disque de Toolforge.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Generations by interface language 02/12/2026 - 10/12/2026"
    x-axis ["fr", "zh", "en", "de", "ar", "pt"]
    y-axis "Generations" 0 --> 490
    bar [426, 226, 22, 7, 1, 1]
```

| Interface / Interface | Generations / Générations | Share / Part | Pages of articles and documents / Pages d'articles et de documents | Pages per generation / Pages par génération | Active days / Jours actifs |
|---|--:|--:|--:|--:|--:|
| fr | 426 | 62.4 % | 274655 | 645 | 9 |
| zh | 226 | 33.1 % | 4777 | 21 | 5 |
| en | 22 | 3.2 % | 16501 | 750 | 8 |
| de | 7 | 1.0 % | 2460 | 351 | 4 |
| ar | 1 | 0.1 % | 1 | 1 | 1 |
| pt | 1 | 0.1 % | 57 | 57 | 1 |

### Generations by interface language per hour, day and month / Générations par langue de l'interface par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | fr | zh | en | de | ar | pt |
|---|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-10T14 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T13 | 11 | 11 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T12 | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T11 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T08 | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T06 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T04 | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T01 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T00 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T22 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T21 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T17 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T14 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-12-09T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T12 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T11 | 15 | 15 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T10 | 5 | 2 | 2 | 1 | 0 | 0 | 0 |
| 2026-12-09T09 | 4 | 2 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-09T08 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T07 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T06 | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T04 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T01 | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T22 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-08T21 | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T20 | 3 | 0 | 2 | 1 | 0 | 0 | 0 |
| 2026-12-08T19 | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T17 | 7 | 3 | 4 | 0 | 0 | 0 | 0 |
| 2026-12-08T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T15 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (9 days) / Par jour (9 jours)</summary>

| Period / Période | Total | fr | zh | en | de | ar | pt |
|---|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-10 | 48 | 48 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09 | 48 | 42 | 4 | 1 | 0 | 1 | 0 |
| 2026-12-08 | 127 | 55 | 66 | 4 | 1 | 0 | 1 |
| 2026-12-07 | 187 | 68 | 116 | 2 | 1 | 0 | 0 |
| 2026-12-06 | 97 | 59 | 36 | 2 | 0 | 0 | 0 |
| 2026-12-05 | 41 | 36 | 4 | 1 | 0 | 0 | 0 |
| 2026-12-04 | 34 | 28 | 0 | 4 | 2 | 0 | 0 |
| 2026-12-03 | 68 | 59 | 0 | 6 | 3 | 0 | 0 |
| 2026-12-02 | 33 | 31 | 0 | 2 | 0 | 0 | 0 |

</details>

| Period / Période | Total | fr | zh | en | de | ar | pt |
|---|--:|--:|--:|--:|--:|--:|--:|
| 2026-12 | 683 | 426 | 226 | 22 | 7 | 1 | 1 |

### Sources by site / Provenance par site (9 days / jours)

30519 URLs used in finished books since 2026-12-02: each Wikimedia article, each document given by its address (Commons or another web site) and each imported file counts once per book. Pages: PDF pages of these sources, before any change of format.

30519 adresses utilisées dans les livres terminés depuis le 02/12/2026 : chaque article Wikimédia, chaque document donné par son adresse (Commons ou autre site web) et chaque fichier importé compte une fois par livre. Pages : pages des PDF de ces sources, avant la mise au format. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge ; seul le type de site est gardé, jamais l'adresse.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs by site 02/12/2026 - 10/12/2026"
    x-axis ["Wikipedia", "Wikibooks", "Commons", "Wikiversity", "Wikisource", "Web", "File"]
    y-axis "URLs" 0 --> 34413
    bar [29924, 292, 138, 84, 76, 4, 1]
```

| Site | URLs / Adresses | Share / Part | Pages | Languages / Langues |
|---|--:|--:|--:|--:|
| Wikipedia | 29924 | 98.1 % | 291959 | 4 |
| Wikibooks | 292 | 1.0 % | 1220 | 2 |
| Commons | 138 | 0.5 % | 4563 | - |
| Wikiversity | 84 | 0.3 % | 190 | 1 |
| Wikisource | 76 | 0.2 % | 514 | 3 |
| Web | 4 | < 0.1 % | 4 | - |
| File / Fichier | 1 | < 0.1 % | 1 | - |

### Sources by site and language / Provenance par site et par langue (9 days / jours)

| Site | Language / Langue | URLs / Adresses | Share / Part | Pages |
|---|---|--:|--:|--:|
| Wikipedia | fr | 28137 | 92.2 % | 273280 |
| Wikipedia | en | 1768 | 5.8 % | 18417 |
| Wikibooks | fr | 166 | 0.5 % | 971 |
| Commons | - | 138 | 0.5 % | 4563 |
| Wikibooks | pl | 126 | 0.4 % | 249 |
| Wikiversity | de | 84 | 0.3 % | 190 |
| Wikisource | fr | 64 | 0.2 % | 381 |
| Wikipedia | de | 13 | < 0.1 % | 205 |
| Wikisource | de | 8 | < 0.1 % | 56 |
| Wikipedia | pt | 6 | < 0.1 % | 57 |
| Web | - | 4 | < 0.1 % | 4 |
| Wikisource | zh | 4 | < 0.1 % | 77 |
| File / Fichier | - | 1 | < 0.1 % | 1 |

### URLs per hour / Adresses par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per hour (UTC) 08/12 15h - 10/12 14h"
    x-axis ["8/12", "16", "17", "18", "19", "20", "21", "22", "23", "9/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "10/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "URLs" 0 --> 2576
    bar [2, 0, 88, 0, 621, 201, 44, 5, 0, 0, 96, 0, 0, 1, 0, 238, 68, 162, 402, 409, 2240, 180, 0, 1, 0, 0, 122, 0, 0, 0, 136, 396, 0, 210, 35, 0, 0, 96, 0, 11, 0, 570, 0, 0, 42, 175, 493, 438]
```

### URLs per day / Adresses par jour (9 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per day 02/12/2026 - 10/12/2026"
    x-axis ["2/12", "3", "4", "5", "6", "7", "8", "9", "10"]
    y-axis "URLs" 0 --> 6890
    bar [2924, 4587, 1566, 3000, 3654, 5991, 2276, 4451, 2070]
```

### URLs per month / Adresses par mois (1 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "URLs per month"
    x-axis ["2026-12"]
    y-axis "URLs" 0 --> 35097
    bar [30519]
```

### URLs by site per hour, day and month / Adresses par site par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-10T14 | 438 | 438 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T13 | 493 | 493 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T12 | 175 | 175 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T11 | 42 | 42 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T08 | 570 | 570 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T06 | 11 | 0 | 11 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T04 | 96 | 96 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T01 | 35 | 35 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T00 | 210 | 210 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T22 | 396 | 396 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T21 | 136 | 136 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T17 | 122 | 122 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T14 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2026-12-09T13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T12 | 180 | 180 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T11 | 2240 | 2240 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T10 | 402 | 400 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-09T09 | 402 | 400 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-12-09T08 | 162 | 162 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T07 | 68 | 68 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T06 | 238 | 238 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T04 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T01 | 96 | 96 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T22 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T21 | 44 | 44 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T20 | 201 | 199 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2026-12-08T19 | 621 | 621 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T17 | 88 | 44 | 40 | 2 | 2 | 0 | 0 | 0 |
| 2026-12-08T16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T15 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |

</details>

<details markdown="1">
<summary>Per day (9 days) / Par jour (9 jours)</summary>

| Period / Période | Total | Wikipedia | Wikibooks | Commons | Wikiversity | Wikisource | Web | other / autres |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 2026-12-10 | 2070 | 2059 | 11 | 0 | 0 | 0 | 0 | 0 |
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
| 2026-12 | 29859 | 29264 | 292 | 138 | 84 | 76 | 4 | 1 |

## 3. Books / Livres

### Pages per book / Pages par livre (884 books / livres)

Finished books since 2026-11-20; a book in volumes counts once per volume. Pages: the whole book (cover, table of contents, chapters, articles, licence).

Livres terminés depuis le 20/11/2026 ; un livre en volumes compte une fois par volume. Pages : le livre entier (couverture, table des matières, chapitres, articles, licence). Source : journaux de génération du disque de Toolforge.

| | Books / Livres | Median / Médiane | Mean / Moyenne | Min | Max | Total |
|---|--:|--:|--:|--:|--:|--:|
| Pages | 884 | 180 | 444 | 3 | 4790 | 392613 |
| Articles | 884 | 18 | 45 | 0 | 300 | 39726 |

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Books by number of pages 20/11/2026 - 10/12/2026"
    x-axis ["1-50", "51-100", "101-200", "201-500", "501-1000", "1001-2000", "> 2000"]
    y-axis "Books" 0 --> 287
    bar [249, 46, 165, 186, 110, 91, 37]
```

### Page format / Format de page

| Format | Books / Livres | Share / Part |
|---|--:|--:|
| A4 portrait | 679 | 99.4 % |
| A5 portrait | 2 | 0.3 % |
| Letter portrait | 2 | 0.3 % |

### Features used / Fonctions utilisées (683 books / livres)

Share of the finished books whose request is kept on the Toolforge disk (683 of 884) that use each feature. Only yes/no is read from the request, never a title or a text.

Part des livres terminés dont la demande est gardée sur le disque de Toolforge (683 sur 884) qui utilisent chaque fonction. Seul oui/non est lu dans la demande, jamais un titre ni un texte.

| Feature / Fonction | Books / Livres | Share / Part |
|---|--:|--:|
| Chapters / Chapitres | 185 | 27.1 % |
| Subtitle / Sous-titre | 184 | 26.9 % |
| Imported documents / Documents importés | 143 | 20.9 % |
| Documents by address / Documents par adresse | 142 | 20.8 % |
| Author / Auteur | 114 | 16.7 % |
| Introduction | 49 | 7.2 % |
| Exploration of linked articles / Exploration des articles liés | 7 | 1.0 % |
| Conclusion | 6 | 0.9 % |
| Back image / Image de dernière page | 5 | 0.7 % |
| No cover logo / Sans logo de couverture | 5 | 0.7 % |
| Cover font / Police de couverture | 4 | 0.6 % |
| No table of contents / Sans table des matières | 4 | 0.6 % |
| Cover colour / Couleur de couverture | 3 | 0.4 % |
| Back logo / Logo de dernière page | 2 | 0.3 % |
| Chapter description / Description de chapitre | 2 | 0.3 % |
| Cover image / Image de couverture | 2 | 0.3 % |
| Custom margins / Marges modifiées | 2 | 0.3 % |
| Back colour / Couleur de dernière page | 1 | 0.1 % |
| No page numbers / Sans numéros de page | 1 | 0.1 % |
| Binding margin / Marge de reliure | 0 | 0.0 % |
| Custom format / Format personnalisé | 0 | 0.0 % |
| Landscape / Paysage | 0 | 0.0 % |
| Sub-chapters / Sous-chapitres | 0 | 0.0 % |
| Table of contents at the end / Table des matières à la fin | 0 | 0.0 % |
| Volumes | 0 | 0.0 % |

### Features used per month / Fonctions utilisées par mois

| Feature / Fonction | 2026-12 (683) |
|---|--:|
| Chapters / Chapitres | 185 (27.1 %) |
| Subtitle / Sous-titre | 184 (26.9 %) |
| Imported documents / Documents importés | 143 (20.9 %) |
| Documents by address / Documents par adresse | 142 (20.8 %) |
| Author / Auteur | 114 (16.7 %) |
| Introduction | 49 (7.2 %) |
| Exploration of linked articles / Exploration des articles liés | 7 (1.0 %) |
| Conclusion | 6 (0.9 %) |
| Back image / Image de dernière page | 5 (0.7 %) |
| No cover logo / Sans logo de couverture | 5 (0.7 %) |
| Cover font / Police de couverture | 4 (0.6 %) |
| No table of contents / Sans table des matières | 4 (0.6 %) |
| Cover colour / Couleur de couverture | 3 (0.4 %) |
| Back logo / Logo de dernière page | 2 (0.3 %) |
| Chapter description / Description de chapitre | 2 (0.3 %) |
| Cover image / Image de couverture | 2 (0.3 %) |
| Custom margins / Marges modifiées | 2 (0.3 %) |
| Back colour / Couleur de dernière page | 1 (0.1 %) |
| No page numbers / Sans numéros de page | 1 (0.1 %) |
| Binding margin / Marge de reliure | 0 (0.0 %) |
| Custom format / Format personnalisé | 0 (0.0 %) |
| Landscape / Paysage | 0 (0.0 %) |
| Sub-chapters / Sous-chapitres | 0 (0.0 %) |
| Table of contents at the end / Table des matières à la fin | 0 (0.0 %) |
| Volumes | 0 (0.0 %) |

### Repeated generations / Générations répétées (265 of 683 books / livres)

Finished books whose request is identical to the one of the previous generation of the same server process, by time between the two starts.

Livres terminés dont la demande est identique à celle de la génération précédente du même processus serveur, par écart entre les deux débuts.

| Time between starts / Écart entre les débuts | Books / Livres |
|---|--:|
| 0-2 s | 113 |
| 3-10 s | 6 |
| 11-60 s | 71 |
| 1-10 min | 58 |
| > 10 min | 17 |

### Pages of finished books per hour / Pages des livres terminés par heure (UTC, last 48 hours / 48 dernières heures)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per hour (UTC) 08/12 15h - 10/12 14h"
    x-axis ["8/12", "16", "17", "18", "19", "20", "21", "22", "23", "9/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "10/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​"]
    y-axis "Pages" 0 --> 24740
    bar [6, 0, 939, 0, 4152, 1094, 468, 91, 0, 0, 472, 0, 0, 15, 0, 5215, 1490, 1122, 4035, 2820, 21513, 924, 0, 3, 0, 0, 2574, 0, 0, 0, 802, 4868, 0, 3612, 602, 0, 0, 552, 0, 90, 0, 5660, 0, 0, 710, 2737, 5646, 5016]
```

### Pages of finished books per day / Pages des livres terminés par jour (21 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per day 20/11/2026 - 10/12/2026"
    x-axis ["20/11", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    y-axis "Pages" 0 --> 75545
    bar [435, 780, 1772, 4367, 4665, 3869, 829, 1475, 475, 30606, 2778, 26005, 47497, 33879, 19471, 20418, 37727, 65691, 19396, 45853, 24625]
```

### Pages of finished books per month / Pages des livres terminés par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Pages of finished books per month"
    x-axis ["2026-11", "2026-12"]
    y-axis "Pages" 0 --> 391647
    bar [52051, 340562]
```

### Books per hour, day and month / Livres par heure, par jour et par mois

<details markdown="1">
<summary>Per hour (UTC, last 48 hours) / Par heure (UTC, 48 dernières heures)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-10T14 | 6 | 5016 | 836 | 836 | 836 | 438 |
| 2026-12-10T13 | 11 | 5646 | 481 | 513 | 836 | 493 |
| 2026-12-10T12 | 7 | 2737 | 355 | 391 | 481 | 175 |
| 2026-12-10T11 | 2 | 710 | 355 | 355 | 355 | 42 |
| 2026-12-10T10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T09 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T08 | 10 | 5660 | 566 | 566 | 566 | 570 |
| 2026-12-10T07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T06 | 1 | 90 | 90 | 90 | 90 | 11 |
| 2026-12-10T05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T04 | 4 | 552 | 138 | 138 | 138 | 96 |
| 2026-12-10T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-10T01 | 1 | 602 | 602 | 602 | 602 | 35 |
| 2026-12-10T00 | 6 | 3612 | 602 | 602 | 602 | 210 |
| 2026-12-09T23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T22 | 2 | 4868 | 2434 | 2434 | 2434 | 396 |
| 2026-12-09T21 | 2 | 802 | 401 | 401 | 401 | 136 |
| 2026-12-09T20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T19 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T17 | 2 | 2574 | 1287 | 1287 | 1287 | 122 |
| 2026-12-09T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T14 | 1 | 3 | 3 | 3 | 3 | 0 |
| 2026-12-09T13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T12 | 2 | 924 | 462 | 462 | 462 | 180 |
| 2026-12-09T11 | 15 | 21513 | 1500 | 1434 | 1500 | 2240 |
| 2026-12-09T10 | 5 | 2820 | 80 | 564 | 1359 | 407 |
| 2026-12-09T09 | 4 | 4035 | 1008 | 1009 | 2012 | 402 |
| 2026-12-09T08 | 1 | 1122 | 1122 | 1122 | 1122 | 162 |
| 2026-12-09T07 | 2 | 1490 | 745 | 745 | 745 | 68 |
| 2026-12-09T06 | 7 | 5215 | 745 | 745 | 745 | 238 |
| 2026-12-09T05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T04 | 1 | 15 | 15 | 15 | 15 | 1 |
| 2026-12-09T03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-09T01 | 4 | 472 | 118 | 118 | 118 | 96 |
| 2026-12-09T00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T22 | 1 | 91 | 91 | 91 | 91 | 5 |
| 2026-12-08T21 | 4 | 468 | 117 | 117 | 117 | 44 |
| 2026-12-08T20 | 3 | 1094 | 40 | 365 | 1014 | 199 |
| 2026-12-08T19 | 10 | 4152 | 518 | 415 | 518 | 621 |
| 2026-12-08T18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T17 | 7 | 939 | 83 | 134 | 300 | 86 |
| 2026-12-08T16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-08T15 | 2 | 6 | 3 | 3 | 3 | 0 |

</details>

<details markdown="1">
<summary>Per day (21 days) / Par jour (21 jours)</summary>

| Period / Période | Books / Livres | Pages | Median pages / Pages médiane | Mean pages / Pages moyenne | Max pages | Articles |
|---|--:|--:|--:|--:|--:|--:|
| 2026-12-10 | 48 | 24625 | 524 | 513 | 836 | 2070 |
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
| 2026-12 | 745 | 340562 | 209 | 457 | 4790 | 34801 |
| 2026-11 | 139 | 52051 | 107 | 374 | 4619 | 4925 |

## 4. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-09: **234305** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-03T17":307,"2026-12-03T18":15,"2026-12-03T19":39,"2026-12-03T20":34,"2026-12-03T21":6,"2026-12-03T22":16,"2026-12-03T23":37,"2026-12-04T00":6,"2026-12-04T01":2,"2026-12-05T05":4358,"2026-12-05T06":4274,"2026-12-05T07":4220,"2026-12-05T08":4725,"2026-12-05T09":4836,"2026-12-05T10":4610,"2026-12-05T11":4872,"2026-12-05T12":4869,"2026-12-05T13":4556,"2026-12-05T14":4626,"2026-12-05T15":4889,"2026-12-05T16":2661,"2026-12-06T07":2807,"2026-12-06T08":5072,"2026-12-06T09":4799,"2026-12-06T10":4492,"2026-12-06T11":4538,"2026-12-06T12":4157,"2026-12-06T13":3426,"2026-12-06T14":3420,"2026-12-06T15":3302,"2026-12-06T16":3326,"2026-12-06T17":3167,"2026-12-06T18":2968,"2026-12-06T19":2574,"2026-12-06T20":2414,"2026-12-06T21":1898,"2026-12-06T22":1664,"2026-12-06T23":1572,"2026-12-07T00":1238,"2026-12-07T01":1032,"2026-12-07T02":849,"2026-12-07T03":817,"2026-12-07T04":535,"2026-12-07T05":590,"2026-12-07T06":339,"2026-12-07T07":230,"2026-12-07T08":287,"2026-12-07T09":188,"2026-12-07T10":269,"2026-12-07T11":243,"2026-12-07T12":212,"2026-12-07T13":131,"2026-12-07T14":138,"2026-12-07T15":133,"2026-12-07T16":162,"2026-12-07T17":287,"2026-12-07T18":122,"2026-12-07T19":131,"2026-12-07T20":178,"2026-12-07T21":242,"2026-12-07T22":167,"2026-12-07T23":219,"2026-12-08T00":219,"2026-12-08T01":269,"2026-12-08T02":286,"2026-12-08T03":245,"2026-12-08T04":200,"2026-12-08T05":227,"2026-12-08T06":219,"2026-12-08T07":148,"2026-12-08T08":157,"2026-12-08T09":138,"2026-12-08T10":444,"2026-12-08T11":193,"2026-12-08T12":241,"2026-12-08T13":144,"2026-12-08T14":194,"2026-12-08T15":191,"2026-12-08T16":56,"2026-12-08T17":90,"2026-12-08T18":54,"2026-12-08T19":76,"2026-12-08T20":150,"2026-12-08T21":23,"2026-12-08T22":101,"2026-12-08T23":21,"2026-12-09T00":45,"2026-12-09T01":39,"2026-12-09T02":44,"2026-12-09T03":17,"2026-12-09T04":12,"2026-12-09T05":9,"2026-12-09T06":92,"2026-12-09T07":219,"2026-12-09T08":25,"2026-12-09T09":168,"2026-12-09T10":51,"2026-12-09T11":129,"2026-12-09T17":11,"2026-12-09T18":251,"2026-12-09T19":114,"2026-12-09T20":30,"2026-12-09T21":23,"2026-12-09T22":17,"2026-12-09T23":14,"2026-12-10T00":54,"2026-12-10T01":22,"2026-12-10T02":57,"2026-12-10T03":27,"2026-12-10T04":39,"2026-12-10T05":47,"2026-12-10T06":16,"2026-12-10T07":8,"2026-12-10T08":15,"2026-12-10T09":24,"2026-12-10T10":8,"2026-12-10T11":86,"2026-12-10T12":264,"2026-12-10T13":247,"2026-12-10T14":112,"2026-12-10T15":129,"2026-12-10T16":175,"2026-12-10T17":46}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 08/12 18h - 10/12 17h"
    x-axis ["8/12", "19", "20", "21", "22", "23", "9/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19​", "20​", "21​", "22​", "23​", "10/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​"]
    y-axis "Hits" 0 --> 304
    bar [54, 76, 150, 23, 101, 21, 45, 39, 44, 17, 12, 9, 92, 219, 25, 168, 51, 129, 0, 0, 0, 0, 0, 11, 251, 114, 30, 23, 17, 14, 54, 22, 57, 27, 39, 47, 16, 8, 15, 24, 8, 86, 264, 247, 112, 129, 175, 46]
```

### Daily hits / Hits par jour (39 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 09/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286, 1444]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 245022
    bar [21243, 213062]
```
