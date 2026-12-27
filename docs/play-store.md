# Google Play listing

<!-- {% raw %} -->

Texts to copy into the Play Console for the application `org.toolforge.wikipedia2book` (section 1.7 of the technical specification, "Android application (Play Store)"). Google's limits: name 30 characters, short description 80, full description 4,000.

## 1. Main listing: French (fr-FR, default language)

**App name**

```text
Wikipedia2Book
```

**Short description**

```text
Créez un livre PDF prêt à imprimer à partir de pages Wikipédia, gratuitement.
```

**Full description**

```text
Wikipedia2Book transforme des pages Wikipédia en un vrai livre PDF, prêt à imprimer ou à lire hors ligne.

1. Ajoutez vos sources : des articles Wikipédia, un livre Wikipédia entier, des pages de Wikisource, Wikilivres, Wikivoyage, Wikiversité, Wikiquote, Wiktionnaire ou Wikinews, dans toutes leurs langues, mais aussi vos propres images, vos PDF ou n'importe quelle page web.
2. Organisez le livre : déplacez les pages, créez des chapitres et des volumes.
3. Générez le PDF : couverture avec image de fond, introduction, table des matières cliquable, numéros de page, format A4, Letter et autres, portrait ou paysage, page de licence ajoutée automatiquement.

Chaque article garde le texte, les images et les références de la version PDF officielle de Wikipédia.

Gratuit, sans inscription, sans compte et sans publicité. Le livre reste sur votre appareil : enregistrez-le en fichier JSON pour le reprendre plus tard, sur n'importe quel appareil. Le serveur ne garde ni le livre ni le PDF.

Interface en 20 langues. Jusqu'à 300 articles par livre ; au-delà, l'application découpe le livre en plusieurs volumes.

Les textes de Wikipédia sont sous licence Creative Commons CC BY-SA 4.0 : vous pouvez imprimer, partager et même vendre votre livre en gardant la page de licence et les crédits.

Wikipedia2Book est un logiciel libre (AGPL-3.0), hébergé par Wikimedia Cloud (Toolforge). Ce n'est pas une application officielle de Wikipédia ni de la Wikimedia Foundation. Code source : https://github.com/gmoulard/wikipedia2book
```

## 2. Translation: English (en-US)

**App name**

```text
Wikipedia2Book
```

**Short description**

```text
Turn Wikipedia pages into a print-ready PDF book, for free.
```

**Full description**

```text
Wikipedia2Book turns Wikipedia pages into a real PDF book, ready to print or to read offline.

1. Add your sources: Wikipedia articles, a whole Wikipedia book, pages from Wikisource, Wikibooks, Wikivoyage, Wikiversity, Wikiquote, Wiktionary or Wikinews, in all their languages, and also your own images, your PDFs or any web page.
2. Organize the book: move pages around, create chapters and volumes.
3. Generate the PDF: cover with a background image, introduction, clickable table of contents, page numbers, A4, Letter and other paper sizes, portrait or landscape, license page added automatically.

Each article keeps the text, images and references of Wikipedia's official PDF version.

Free, with no sign-up, no account and no ads. The book stays on your device: save it as a JSON file to continue later, on any device. The server keeps neither the book nor the PDF.

Interface in 20 languages. Up to 300 articles per book; beyond that, the app splits the book into several volumes.

Wikipedia texts are under the Creative Commons CC BY-SA 4.0 license: you can print, share and even sell your book as long as you keep the license page and the credits.

Wikipedia2Book is free software (AGPL-3.0), hosted by Wikimedia Cloud (Toolforge). It is not an official app of Wikipedia or of the Wikimedia Foundation. Source code: https://github.com/gmoulard/wikipedia2book
```

## 3. Contact details and category

| Play Console field | Value |
|---|---|
| App or game | App |
| Free or paid | Free (final: a free app can no longer become a paid app) |
| Category | Books & Reference |
| Tags | Books, Education, Productivity |
| Website | https://wikipedia2book.toolforge.org/ |
| Email address | to fill in: required and shown publicly on the listing |
| Privacy policy | https://gmoulard.github.io/wikipedia2book/privacy.html |

## 4. Graphics

| Item | Google's requirement | Source |
|---|---|---|
| App icon | PNG 512 × 512, 1 MB at most | `app/static/icon-512.png` |
| Feature graphic | PNG or JPEG 1024 × 500 | to create |
| Phone screenshots | 2 to 8, each side from 320 to 3,840 px, 16:9 or 9:16 aspect ratio | to take in the installed application: home page, Sources field, Organization, Editing, resulting PDF |

## 5. App content (questionnaires)

**App access**: all functionality is available without restrictions (no sign-in).

**Ads**: the app does not contain ads.

**Content rating (IARC)**: category "Reference, News, or Educational". No violence, sexual content, crude language, substances or gambling created by the application. Interaction between users: no (nothing is shared with other users). The application gives access to unfiltered web content (Wikipedia and any web page given by the user): answer yes to the matching question if it is asked.

**Target audience**: 13 and over (the application is not aimed specifically at children; if you choose under 13, the Families policy applies).

**News apps**: no.

**Government apps, financial features, health apps**: no.

**Data safety** (based on the [privacy policy](privacy.md)):

| Question | Answer |
|---|---|
| Does the app collect or share user data? | Yes |
| Is the data encrypted in transit? | Yes (HTTPS only) |
| Can users request that their data is deleted? | Not applicable: no data linked to the user is kept, everything is erased by itself (memory, one minute, 30 days of statistics without identifying data) |
| Data collected | App activity → "Other user-generated content" (description of the book: titles, texts entered, addresses given); Files and docs → "Files and docs" (imported images and PDFs) |
| Is collection required or optional? | Required (needed to build the book) |
| Purposes | App functionality; Fraud prevention, security, and compliance (limiting abuse) |
| Ephemeral processing | Files and docs: yes. Description of the book: no (kept in memory for diagnostics until the restart) |
| Data shared with third parties | No (downloads from Wikimedia or from the addresses given are made at the user's request, which Google does not count as sharing) |
| Device or other IDs | Not declared: the browser identifier is random, the server keeps it only as a hash for one minute, and it is used only to limit abuse |

## 6. Points to watch

- **"Wikipedia" trademark**: "Wikipedia" is a trademark of the Wikimedia Foundation. Google can refuse an application whose name contains a third-party trademark (rules on impersonation and intellectual property). The description states that the application is not official; if it is refused, ask the Wikimedia Foundation for permission (trademarks@wikimedia.org) or rename the application on the Store.
- **Recent personal account**: closed test with at least 12 testers for 14 days before you can apply for production access.
- **Site ↔ application link**: after the application is created, copy the SHA-256 fingerprint of the app signing key ("App integrity") into `WIKIPEDIA2BOOK_ANDROID_SHA256` in the `Procfile` and deploy, otherwise an address bar is shown.

<!-- {% endraw %} -->
