# Usage statistics / Statistiques d'utilisation

## 1. PDF generations / Générations de PDF

### Hourly PDF generations / Générations de PDF par heure (UTC, last 48 hours / 48 dernières heures)

Finished, failed and abandoned generations together, from the same Toolforge logs as the daily chart.

Générations terminées, en erreur et abandonnées ensemble, d'après les mêmes journaux que le graphique par jour.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Hourly generations (UTC) 07/12 19h - 09/12 18h"
    x-axis ["7/12", "20", "21", "22", "23", "8/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20​", "21​", "22​", "23​", "9/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​"]
    y-axis "Generations" 0 --> 23
    bar [17, 16, 18, 16, 16, 8, 20, 11, 10, 18, 18, 12, 14, 20, 18, 12, 9, 10, 20, 16, 3, 0, 7, 0, 10, 3, 4, 3, 0, 0, 4, 0, 0, 1, 0, 9, 2, 1, 4, 5, 15, 4, 0, 1, 2, 0, 2, 2]
```

### Daily PDF generations / Générations de PDF par jour (21 days)

Since 2026-11-19: **1177** generations, 854 finished, 23 with an error, 300 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **1177** générations, 854 terminées, 23 en erreur, 300 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 09/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7", "8", "9"]
    y-axis "Generations" 0 --> 368
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 320, 246, 52]
```

### Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 1155
    bar [173, 1004]
```

## 2. Languages / Langues

### Pages by language / Pages par langue (last 62 days / 62 derniers jours)

263923 pages of Wikimedia articles in finished books since 2026-10-09, by language of the article (PDF pages as downloaded, before any change of format). Imported files are not counted.

263923 pages d'articles Wikimédia dans les livres terminés depuis le 09/10/2026, par langue de l'article (pages des PDF téléchargés, avant la mise au format). Les fichiers importés ne sont pas comptés. Source : adresses des pages téléchargées dans les journaux de génération du disque de Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages by language 09/10/2026 - 09/12/2026"
    x-axis ["fr", "en", "de", "pl", "zh", "pt"]
    y-axis "Pages" 0 --> 281373
    bar [244672, 18417, 451, 249, 77, 57]
```

### Pages history / Historique des pages (62 days / jours)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#e08a1e"}}}}%%
xychart-beta
    title "Pages in generated books per day 09/10/2026 - 09/12/2026"
    x-axis ["9/10", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​", "20​", "21​", "22​", "23​", "24​", "25​", "26​", "27​", "28​", "29​", "30​", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​", "9​"]
    y-axis "Pages" 0 --> 71150
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 34764, 33440, 19318, 20191, 37133, 61869, 17479, 39729]
```

## 3. Hits

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-08: **232861** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

### Hourly hits / Hits par heure (UTC, last 48 hours / 48 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-12-02T19":4,"2026-12-02T20":16,"2026-12-02T21":152,"2026-12-02T22":39,"2026-12-02T23":53,"2026-12-03T00":17,"2026-12-03T01":12,"2026-12-03T02":3,"2026-12-03T03":17,"2026-12-03T04":18,"2026-12-03T05":23,"2026-12-03T06":13,"2026-12-03T07":28,"2026-12-03T08":15,"2026-12-03T09":6,"2026-12-03T10":37,"2026-12-03T11":4,"2026-12-03T12":120,"2026-12-03T13":550,"2026-12-03T14":84,"2026-12-03T15":103,"2026-12-03T16":210,"2026-12-03T17":307,"2026-12-03T18":15,"2026-12-03T19":39,"2026-12-03T20":34,"2026-12-03T21":6,"2026-12-03T22":16,"2026-12-03T23":37,"2026-12-04T00":6,"2026-12-04T01":2,"2026-12-05T05":4358,"2026-12-05T06":4274,"2026-12-05T07":4220,"2026-12-05T08":4725,"2026-12-05T09":4836,"2026-12-05T10":4610,"2026-12-05T11":4872,"2026-12-05T12":4869,"2026-12-05T13":4556,"2026-12-05T14":4626,"2026-12-05T15":4889,"2026-12-05T16":2661,"2026-12-06T07":2807,"2026-12-06T08":5072,"2026-12-06T09":4799,"2026-12-06T10":4492,"2026-12-06T11":4538,"2026-12-06T12":4157,"2026-12-06T13":3426,"2026-12-06T14":3420,"2026-12-06T15":3302,"2026-12-06T16":3326,"2026-12-06T17":3167,"2026-12-06T18":2968,"2026-12-06T19":2574,"2026-12-06T20":2414,"2026-12-06T21":1898,"2026-12-06T22":1664,"2026-12-06T23":1572,"2026-12-07T00":1238,"2026-12-07T01":1032,"2026-12-07T02":849,"2026-12-07T03":817,"2026-12-07T04":535,"2026-12-07T05":590,"2026-12-07T06":339,"2026-12-07T07":230,"2026-12-07T08":287,"2026-12-07T09":188,"2026-12-07T10":269,"2026-12-07T11":243,"2026-12-07T12":212,"2026-12-07T13":131,"2026-12-07T14":138,"2026-12-07T15":133,"2026-12-07T16":162,"2026-12-07T17":287,"2026-12-07T18":122,"2026-12-07T19":131,"2026-12-07T20":178,"2026-12-07T21":242,"2026-12-07T22":167,"2026-12-07T23":219,"2026-12-08T00":219,"2026-12-08T01":269,"2026-12-08T02":286,"2026-12-08T03":245,"2026-12-08T04":200,"2026-12-08T05":227,"2026-12-08T06":219,"2026-12-08T07":148,"2026-12-08T08":157,"2026-12-08T09":138,"2026-12-08T10":444,"2026-12-08T11":193,"2026-12-08T12":241,"2026-12-08T13":144,"2026-12-08T14":194,"2026-12-08T15":191,"2026-12-08T16":56,"2026-12-08T17":90,"2026-12-08T18":54,"2026-12-08T19":76,"2026-12-08T20":150,"2026-12-08T21":23,"2026-12-08T22":101,"2026-12-08T23":21,"2026-12-09T00":45,"2026-12-09T01":39,"2026-12-09T02":44,"2026-12-09T03":17,"2026-12-09T04":12,"2026-12-09T05":9,"2026-12-09T06":92,"2026-12-09T07":219,"2026-12-09T08":25,"2026-12-09T09":168,"2026-12-09T10":51,"2026-12-09T11":129,"2026-12-09T17":11,"2026-12-09T18":251,"2026-12-09T19":59}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 07/12 20h - 09/12 19h"
    x-axis ["7/12", "21", "22", "23", "8/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21​", "22​", "23​", "9/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​", "09​", "10​", "11​", "12​", "13​", "14​", "15​", "16​", "17​", "18​", "19​"]
    y-axis "Hits" 0 --> 511
    bar [178, 242, 167, 219, 219, 269, 286, 245, 200, 227, 219, 148, 157, 138, 444, 193, 241, 144, 194, 191, 56, 90, 54, 76, 150, 23, 101, 21, 45, 39, 44, 17, 12, 9, 92, 219, 25, 168, 51, 129, 0, 0, 0, 0, 0, 11, 251, 59]
```

### Daily hits / Hits par jour (38 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 08/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​", "7​", "8​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297, 7374, 3286]
```

### Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 243361
    bar [21243, 211618]
```
