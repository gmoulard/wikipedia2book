# Usage statistics / Statistiques d'utilisation

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-06: **222201** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

## Hourly hits / Hits par heure (UTC, last 36 hours / 36 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-11-30T08":5,"2026-11-30T18":10,"2026-11-30T19":7,"2026-11-30T20":3,"2026-11-30T21":93,"2026-11-30T22":5,"2026-11-30T23":13,"2026-12-01T00":14,"2026-12-01T01":11,"2026-12-01T02":2,"2026-12-01T03":2,"2026-12-01T04":3,"2026-12-01T05":128,"2026-12-01T06":136,"2026-12-01T07":44,"2026-12-01T08":12,"2026-12-01T09":1,"2026-12-01T10":45,"2026-12-01T12":46,"2026-12-01T13":1,"2026-12-01T14":41,"2026-12-01T15":4,"2026-12-01T16":51,"2026-12-01T17":86,"2026-12-01T18":35,"2026-12-01T19":12,"2026-12-01T20":2,"2026-12-01T21":2,"2026-12-01T22":34,"2026-12-01T23":2,"2026-12-02T00":25,"2026-12-02T01":6,"2026-12-02T02":4,"2026-12-02T03":5,"2026-12-02T04":1,"2026-12-02T05":2,"2026-12-02T06":7,"2026-12-02T08":2,"2026-12-02T09":7,"2026-12-02T10":55,"2026-12-02T11":1,"2026-12-02T12":4,"2026-12-02T13":28,"2026-12-02T14":137,"2026-12-02T15":9,"2026-12-02T16":100,"2026-12-02T17":8,"2026-12-02T18":9,"2026-12-02T19":4,"2026-12-02T20":16,"2026-12-02T21":152,"2026-12-02T22":39,"2026-12-02T23":53,"2026-12-03T00":17,"2026-12-03T01":12,"2026-12-03T02":3,"2026-12-03T03":17,"2026-12-03T04":18,"2026-12-03T05":23,"2026-12-03T06":13,"2026-12-03T07":28,"2026-12-03T08":15,"2026-12-03T09":6,"2026-12-03T10":37,"2026-12-03T11":4,"2026-12-03T12":120,"2026-12-03T13":550,"2026-12-03T14":84,"2026-12-03T15":103,"2026-12-03T16":210,"2026-12-03T17":307,"2026-12-03T18":15,"2026-12-03T19":39,"2026-12-03T20":34,"2026-12-03T21":6,"2026-12-03T22":16,"2026-12-03T23":37,"2026-12-04T00":6,"2026-12-04T01":2,"2026-12-05T05":4358,"2026-12-05T06":4274,"2026-12-05T07":4220,"2026-12-05T08":4725,"2026-12-05T09":4836,"2026-12-05T10":4610,"2026-12-05T11":4872,"2026-12-05T12":4869,"2026-12-05T13":4556,"2026-12-05T14":4626,"2026-12-05T15":4889,"2026-12-05T16":2661,"2026-12-06T07":2807,"2026-12-06T08":5072,"2026-12-06T09":4799,"2026-12-06T10":4492,"2026-12-06T11":4538,"2026-12-06T12":4157,"2026-12-06T13":3426,"2026-12-06T14":3420,"2026-12-06T15":3302,"2026-12-06T16":3326,"2026-12-06T17":3167,"2026-12-06T18":2968,"2026-12-06T19":2574,"2026-12-06T20":2414,"2026-12-06T21":1898,"2026-12-06T22":1664,"2026-12-06T23":1572,"2026-12-07T00":1238,"2026-12-07T01":1032,"2026-12-07T02":849,"2026-12-07T03":817,"2026-12-07T04":535,"2026-12-07T05":590,"2026-12-07T06":339,"2026-12-07T07":230,"2026-12-07T08":227}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 05/12 21h - 07/12 08h"
    x-axis ["5/12", "22", "23", "6/12", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22​", "23​", "7/12", "01​", "02​", "03​", "04​", "05​", "06​", "07​", "08​"]
    y-axis "Hits" 0 --> 5833
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2807, 5072, 4799, 4492, 4538, 4157, 3426, 3420, 3302, 3326, 3167, 2968, 2574, 2414, 1898, 1664, 1572, 1238, 1032, 849, 817, 535, 590, 339, 230, 227]
```

## Daily PDF generations / Générations de PDF par jour (19 days)

Since 2026-11-19: **667** generations, 572 finished, 18 with an error, 77 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **667** générations, 572 terminées, 18 en erreur, 77 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 07/12/2026"
    x-axis ["19/11", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2", "3", "4", "5", "6", "7"]
    y-axis "Generations" 0 --> 164
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 47, 142, 108]
```

## Daily hits / Hits par jour (36 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 06/12/2026"
    x-axis ["1/11", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1/12", "2​", "3​", "4​", "5​", "6​"]
    y-axis "Hits" 0 --> 106579
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796, 92677, 80297]
```

## Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 231102
    bar [21243, 200958]
```

## Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 569
    bar [173, 494]
```
