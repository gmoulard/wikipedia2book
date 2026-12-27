# Règles de confidentialité / Privacy policy

<!-- {% raw %} -->

[Français](#français) · [English](#english)

## Français

Dernière mise à jour : 27 décembre 2026.

Ces règles s'appliquent au site https://wikipedia2book.toolforge.org/ et aux applications Android et iOS « Wikipedia2Book » (`org.toolforge.wikipedia2book`), qui ouvrent ce même site. Wikipedia2Book est un logiciel libre (licence AGPL-3.0), sans compte, sans publicité et sans outil de mesure d'audience ni traceur. Ce n'est pas un service de la Wikimedia Foundation.

### Ce que l'application garde sur votre appareil

- Le livre en cours n'existe que dans la page ouverte : il disparaît quand vous la fermez, sauf si vous l'enregistrez vous-même avec « Enregistrer » (fichier JSON sur votre appareil).
- Le stockage local du navigateur garde la langue de l'interface choisie et un identifiant tiré au hasard, qui ne sert qu'à limiter le nombre de générations par appareil (protection contre les abus).
- Le PDF généré est téléchargé sur votre appareil ; le serveur n'en garde aucune copie.

### Ce que le serveur reçoit et combien de temps il le garde

Le serveur n'a pas de base de données. Pour construire un livre, il reçoit sa description (titres des pages, textes que vous avez saisis, images ou documents importés) et télécharge les pages auprès de Wikimédia ou aux adresses que vous avez données.

- **Fichiers de la génération** : les PDF téléchargés et le livre final sont écrits dans un dossier temporaire, supprimé dès la fin de la génération, en cas d'erreur ou si vous abandonnez.
- **Journal de diagnostic** : pour comprendre un échec, le serveur garde en mémoire les dernières générations (au plus 1 000) : étapes, durées, mémoire utilisée, adresses téléchargées et description du livre demandé, sans le contenu des fichiers importés. Sur Toolforge, une copie est écrite sur le disque du service et effacée au bout de 30 jours ; les adresses téléchargées et la description du livre n'en sortent jamais vers les journaux de la plateforme. Seuls les administrateurs du service peuvent la lire. La copie en mémoire disparaît au redémarrage du serveur, qui a lieu au moins à chaque nouvelle version.
- **Assistant IA et liens de livre** : un assistant IA relié au serveur (adresse `/mcp`) lui envoie la description du livre et reçoit un lien qui la contient en entier. Le serveur ne garde ni l'une ni l'autre et n'écrit pas le contenu du lien dans ses journaux. Toute personne qui a le lien peut lire ce contenu et générer le livre.
- **Statistiques** : un compteur de requêtes par heure (48 heures, sans adresse IP ni page demandée) et, pour chaque génération, des données techniques sans titre, adresse ni donnée identifiante (étapes, durée, taille, résultat, pages par langue, d'après l'adresse des pages téléchargées). Ces données sont aussi additionnées en totaux (requêtes par heure et par jour, générations par heure et par jour et par résultat, pages par langue, générations par langue de l'interface, nombre d'adresses par type de site et par langue, sans les adresses ; pour chaque livre terminé, son nombre de pages et d'articles, son format et les fonctions utilisées, en oui/non, sans titre ni texte) publiés dans le [dépôt du projet](https://github.com/gmoulard/wikipedia2book/tree/main/docs) et sur la page de statistiques ; ces totaux ne permettent de retrouver personne.
- **Adresse IP** : jamais enregistrée en clair. Pour limiter les abus, le serveur garde au plus une minute après votre dernière génération une empreinte irréversible de votre adresse et de l'identifiant de l'appareil, calculée avec une clé aléatoire changée à chaque démarrage.

Aucune de ces données n'est vendue, partagée ni utilisée pour de la publicité ou du profilage.

### Services tiers

- **Wikimédia** : le serveur demande les pages et leurs PDF aux sites Wikimédia (Wikipédia, Wikisource, etc.) ; pour une page de fichier, votre navigateur interroge directement l'API du wiki. Ces sites appliquent la [politique de confidentialité de la Wikimedia Foundation](https://foundation.wikimedia.org/wiki/Policy:Privacy_policy).
- **Hébergement** : le service est hébergé par Wikimedia Cloud Services (Toolforge), dont l'infrastructure peut journaliser les connexions selon ses [conditions d'utilisation](https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Cloud_Services_terms_of_use).
- **Adresses que vous donnez** : une image, un PDF ou une page web donnés par leur adresse sont téléchargés par le serveur auprès du site concerné.
- **Application Android** : elle affiche le site dans Chrome (ou le navigateur par défaut), qui applique ses propres règles. Elle ne demande aucune autorisation particulière et ne collecte rien elle-même.
- **Application iOS** : elle affiche le site dans une vue web d'iOS (WebKit). Elle n'utilise l'appareil photo, vos photos ou vos fichiers que lorsque vous choisissez d'importer une image ou un document, et ne collecte rien elle-même ; le PDF et le livre enregistrés restent sur votre appareil.

### Vos droits

Le service ne connaît pas votre identité et ne garde rien qui permette de vous retrouver : il n'y a pas de compte à supprimer. Les données temporaires décrites plus haut s'effacent d'elles-mêmes. Pour toute question : [ouvrir un ticket sur GitHub](https://github.com/gmoulard/wikipedia2book/issues).

### Enfants

Le service ne demande aucune donnée personnelle et ne s'adresse pas spécifiquement aux enfants.

### Modifications

Toute modification de ces règles est publiée sur cette page, avec sa date ; l'historique est visible dans le [dépôt du projet](https://github.com/gmoulard/wikipedia2book/commits/main/docs/privacy.md).

## English

Last updated: 27 December 2026.

This policy covers the website https://wikipedia2book.toolforge.org/ and the Android and iOS applications "Wikipedia2Book" (`org.toolforge.wikipedia2book`), which open the same website. Wikipedia2Book is free software (AGPL-3.0 license), with no account, no ads, and no audience measurement or tracker. It is not a service of the Wikimedia Foundation.

### What the application keeps on your device

- The book you are working on only exists in the open page: it is gone when you close it, unless you save it yourself with "Save" (JSON file on your device).
- The browser's local storage keeps the interface language you chose and a random identifier, used only to limit the number of generations per device (abuse protection).
- The generated PDF is downloaded to your device; the server keeps no copy of it.

### What the server receives and how long it keeps it

The server has no database. To build a book, it receives its description (page titles, texts you typed, imported images or documents) and downloads the pages from Wikimedia or from the addresses you gave.

- **Generation files**: the downloaded PDFs and the final book are written to a temporary folder, deleted as soon as the generation ends, fails or is abandoned.
- **Diagnostic log**: to understand a failure, the server keeps in memory the latest generations (at most 1,000): stages, durations, memory used, downloaded addresses and the description of the requested book, without the content of imported files. On Toolforge, a copy is written to the service's disk and erased after 30 days; the downloaded addresses and the book description never go out to the platform's logs. Only the service administrators can read it. The in-memory copy disappears when the server restarts, which happens at least with every new version.
- **AI assistant and book links**: an AI assistant connected to the server (address `/mcp`) sends it the description of the book and receives a link that holds all of it. The server keeps neither of them and does not write the content of the link to its logs. Anyone who has the link can read this content and generate the book.
- **Statistics**: a count of requests per hour (48 hours, no IP address or requested page) and, for each generation, technical data with no title, address or identifying data (stages, duration, size, result, pages per language, from the address of the downloaded pages). This data is also added up into totals (requests per hour and per day, generations per hour and per day and per result, pages per language) published in the [project repository](https://github.com/gmoulard/wikipedia2book/tree/main/docs) and on the statistics page; these totals cannot be traced back to anyone.
- **IP address**: never recorded in clear. To limit abuse, the server keeps, at most one minute after your last generation, an irreversible fingerprint of your address and of the device identifier, computed with a random key changed at every start.

None of this data is sold, shared, or used for advertising or profiling.

### Third-party services

- **Wikimedia**: the server requests pages and their PDFs from Wikimedia sites (Wikipedia, Wikisource, etc.); for a file page, your browser queries the wiki's API directly. These sites apply the [Wikimedia Foundation privacy policy](https://foundation.wikimedia.org/wiki/Policy:Privacy_policy).
- **Hosting**: the service is hosted by Wikimedia Cloud Services (Toolforge), whose infrastructure may log connections under its [terms of use](https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Cloud_Services_terms_of_use).
- **Addresses you give**: an image, a PDF or a web page given by its address is downloaded by the server from the site concerned.
- **Android application**: it shows the website in Chrome (or the default browser), which applies its own policy. It asks for no special permission and collects nothing itself.
- **iOS application**: it shows the website in an iOS web view (WebKit). It only uses the camera, your photos or your files when you choose to import an image or a document, and collects nothing itself; the PDF and the saved book stay on your device.

### Your rights

The service does not know who you are and keeps nothing that could identify you: there is no account to delete. The temporary data described above is erased on its own. For any question: [open an issue on GitHub](https://github.com/gmoulard/wikipedia2book/issues).

### Children

The service asks for no personal data and is not specifically aimed at children.

### Changes

Any change to this policy is published on this page, with its date; the history is visible in the [project repository](https://github.com/gmoulard/wikipedia2book/commits/main/docs/privacy.md).

<!-- {% endraw %} -->
