# Usage statistics / Statistiques d'utilisation

Wikipedia2Book on Toolforge, 2026-11-01 → 2026-12-04: **49227** hits.

Source: [Toolviews](https://toolviews.toolforge.org/), updated daily ([toolviews.csv](https://github.com/gmoulard/wikipedia2book/blob/main/docs/toolviews.csv)). Hits are HTTP requests, not people (page, static files, API calls).

Les hits sont des requêtes HTTP, pas des personnes. Mise à jour quotidienne.

## Hourly hits / Hits par heure (UTC, last 36 hours / 36 dernières heures)

Source: Toolforge webservice logs, read every day and just before each deployment, since they are erased at each restart. Every request seen by the application counts, static files included; an hour whose logs were lost before being read shows 0.

Source : journaux du webservice Toolforge, relevés chaque jour et juste avant chaque déploiement. Une heure dont les journaux ont été perdus avant d'être relevés vaut 0. À l'ouverture de la page, les heures plus récentes sont ajoutées en direct depuis l'application.

<div id="hourly-data" hidden data-hours='{"2026-11-28T16":13,"2026-11-28T17":180,"2026-11-28T18":194,"2026-11-28T19":32,"2026-11-28T20":16,"2026-11-28T21":11,"2026-11-28T22":16,"2026-11-28T23":2,"2026-11-29T00":1,"2026-11-29T01":3,"2026-11-29T02":3,"2026-11-29T03":1,"2026-11-29T04":1,"2026-11-29T05":10,"2026-11-29T06":11,"2026-11-29T07":12,"2026-11-29T09":4,"2026-11-29T10":39,"2026-11-29T11":12,"2026-11-29T12":62,"2026-11-29T13":2,"2026-11-29T14":13,"2026-11-29T15":1,"2026-11-29T16":10,"2026-11-29T17":42,"2026-11-29T18":13,"2026-11-29T19":10,"2026-11-29T20":56,"2026-11-29T22":24,"2026-11-29T23":10,"2026-11-30T00":5,"2026-11-30T01":1,"2026-11-30T02":5,"2026-11-30T03":1,"2026-11-30T04":21,"2026-11-30T05":4,"2026-11-30T06":1,"2026-11-30T07":3,"2026-11-30T08":5,"2026-11-30T18":10,"2026-11-30T19":7,"2026-11-30T20":3,"2026-11-30T21":93,"2026-11-30T22":5,"2026-11-30T23":13,"2026-12-01T00":14,"2026-12-01T01":11,"2026-12-01T02":2,"2026-12-01T03":2,"2026-12-01T04":3,"2026-12-01T05":128,"2026-12-01T06":136,"2026-12-01T07":44,"2026-12-01T08":12,"2026-12-01T09":1,"2026-12-01T10":45,"2026-12-01T12":46,"2026-12-01T13":1,"2026-12-01T14":41,"2026-12-01T15":4,"2026-12-01T16":51,"2026-12-01T17":86,"2026-12-01T18":35,"2026-12-01T19":12,"2026-12-01T20":2,"2026-12-01T21":2,"2026-12-01T22":34,"2026-12-01T23":2,"2026-12-02T00":25,"2026-12-02T01":6,"2026-12-02T02":4,"2026-12-02T03":5,"2026-12-02T04":1,"2026-12-02T05":2,"2026-12-02T06":7,"2026-12-02T08":2,"2026-12-02T09":7,"2026-12-02T10":55,"2026-12-02T11":1,"2026-12-02T12":4,"2026-12-02T13":28,"2026-12-02T14":137,"2026-12-02T15":9,"2026-12-02T16":100,"2026-12-02T17":8,"2026-12-02T18":9,"2026-12-02T19":4,"2026-12-02T20":16,"2026-12-02T21":152,"2026-12-02T22":39,"2026-12-02T23":53,"2026-12-03T00":17,"2026-12-03T01":12,"2026-12-03T02":3,"2026-12-03T03":17,"2026-12-03T04":18,"2026-12-03T05":23,"2026-12-03T06":13,"2026-12-03T07":28,"2026-12-03T08":15,"2026-12-03T09":6,"2026-12-03T10":37,"2026-12-03T11":4,"2026-12-03T12":120,"2026-12-03T13":550,"2026-12-03T14":84,"2026-12-03T15":103,"2026-12-03T16":210,"2026-12-03T17":307,"2026-12-03T18":15,"2026-12-03T19":39,"2026-12-03T20":34,"2026-12-03T21":6,"2026-12-03T22":16,"2026-12-03T23":37,"2026-12-04T00":6,"2026-12-04T01":2,"2026-12-05T05":4358,"2026-12-05T06":4274,"2026-12-05T07":4220,"2026-12-05T08":4725,"2026-12-05T09":4836,"2026-12-05T10":4610,"2026-12-05T11":4872,"2026-12-05T12":4869,"2026-12-05T13":4556,"2026-12-05T14":4626,"2026-12-05T15":4889,"2026-12-05T16":2661}'></div>

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Hourly hits (UTC) 04/12 05h - 05/12 16h"
    x-axis ["05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16"]
    y-axis "Hits" 0 --> 5623
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4358, 4274, 4220, 4725, 4836, 4610, 4872, 4869, 4556, 4626, 4889, 2661]
```

## Daily PDF generations / Générations de PDF par jour (17 days)

Since 2026-11-19: **402** generations, 390 finished, 11 with an error, 1 abandoned. A book in volumes counts one generation per volume.

Depuis le 19/11/2026 : **402** générations, 390 terminées, 11 en erreur, 1 abandonnées. Un livre en volumes compte une génération par volume. Source : journaux du webservice Toolforge, relevés comme les hits par heure.

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Daily generations 19/11/2026 - 05/12/2026"
    x-axis ["19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1", "2", "3", "4", "5"]
    y-axis "Generations" 0 --> 79
    bar [11, 22, 14, 19, 10, 11, 11, 9, 13, 5, 33, 15, 40, 55, 68, 34, 32]
```

## Daily hits / Hits par jour (34 days)

```mermaid
%%{init: {"xyChart": {"width": 1000, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Daily hits 01/11/2026 - 04/12/2026"
    x-axis ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "1", "2", "3", "4"]
    y-axis "Hits" 0 --> 29666
    bar [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 287, 2153, 1433, 1144, 4769, 2125, 730, 2696, 413, 178, 1222, 1221, 532, 186, 412, 751, 503, 249, 239, 413, 380, 1395, 25796]
```

## Monthly hits / Hits par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#3366cc"}}}}%%
xychart-beta
    title "Monthly hits"
    x-axis ["2026-11", "2026-12"]
    y-axis "Hits" 0 --> 32182
    bar [21243, 27984]
```

## Monthly PDF generations / Générations de PDF par mois (2 months / mois)

```mermaid
%%{init: {"xyChart": {"width": 700, "showDataLabel": true, "showDataLabelOutsideBar": true}, "themeVariables": {"xyChart": {"plotColorPalette": "#2e9e44"}}}}%%
xychart-beta
    title "Monthly PDF generations"
    x-axis ["2026-11", "2026-12"]
    y-axis "Generations" 0 --> 264
    bar [173, 229]
```
