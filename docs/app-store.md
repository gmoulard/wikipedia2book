# Fiche App Store / App Store listing

<!-- {% raw %} -->

Textes à recopier dans App Store Connect pour l'application iOS `org.toolforge.wikipedia2book` (section 1.7 de la spécification technique, « Application iOS (App Store) »). Limites d'Apple : nom 30 caractères, sous-titre 30, texte promotionnel 170, description 4 000, mots-clés 100 (séparés par des virgules, sans espace).

## 1. Fiche principale — français (France)

**Nom**

```text
Wikipedia2Book
```

**Sous-titre**

```text
Livres PDF depuis Wikipédia
```

**Texte promotionnel**

```text
Transformez des articles Wikipédia en un livre PDF prêt à imprimer : couverture, table des matières, chapitres. Gratuit, sans compte, sans publicité.
```

**Description**

```text
Wikipedia2Book transforme des pages Wikipédia en un vrai livre PDF, prêt à imprimer ou à lire hors ligne.

1. Ajoutez vos sources : des articles Wikipédia, un livre Wikipédia entier, des pages de Wikisource, Wikilivres, Wikivoyage, Wikiversité, Wikiquote, Wiktionnaire ou Wikinews, dans toutes leurs langues, mais aussi vos propres photos, vos PDF ou n'importe quelle page web.
2. Organisez le livre : déplacez les pages, créez des chapitres et des volumes.
3. Générez le PDF : couverture avec image de fond, introduction, table des matières cliquable, numéros de page, format A4, Letter et autres, portrait ou paysage, page de licence ajoutée automatiquement.

Le PDF obtenu s'enregistre dans Fichiers, s'ouvre dans Livres, s'imprime ou se partage directement depuis l'application.

Chaque article garde le texte, les images et les références de la version PDF officielle de Wikipédia.

Gratuit, sans inscription, sans compte et sans publicité. Le livre reste sur votre appareil : enregistrez-le en fichier JSON pour le reprendre plus tard, sur n'importe quel appareil. Le serveur ne garde ni le livre ni le PDF.

Interface en 20 langues. Jusqu'à 300 articles par livre ; au-delà, l'application découpe le livre en plusieurs volumes.

Les textes de Wikipédia sont sous licence Creative Commons CC BY-SA 4.0 : vous pouvez imprimer, partager et même vendre votre livre en gardant la page de licence et les crédits.

Wikipedia2Book est un logiciel libre (AGPL-3.0), hébergé par Wikimedia Cloud (Toolforge). Ce n'est pas une application officielle de Wikipédia ni de la Wikimedia Foundation. Code source : https://github.com/gmoulard/wikipedia2book
```

**Mots-clés**

```text
wikipédia,livre,pdf,imprimer,ebook,wikisource,wikilivres,article,encyclopédie,chapitre
```

## 2. Traduction — anglais (États-Unis)

**Name**

```text
Wikipedia2Book
```

**Subtitle**

```text
PDF books from Wikipedia
```

**Promotional text**

```text
Turn Wikipedia articles into a print-ready PDF book: cover, table of contents, chapters. Free, with no account and no ads.
```

**Description**

```text
Wikipedia2Book turns Wikipedia pages into a real PDF book, ready to print or to read offline.

1. Add your sources: Wikipedia articles, a whole Wikipedia book, pages from Wikisource, Wikibooks, Wikivoyage, Wikiversity, Wikiquote, Wiktionary or Wikinews, in all their languages, and also your own photos, your PDFs or any web page.
2. Organize the book: move pages around, create chapters and volumes.
3. Generate the PDF: cover with a background image, introduction, clickable table of contents, page numbers, A4, Letter and other paper sizes, portrait or landscape, license page added automatically.

Save the PDF to Files, open it in Books, print it or share it right from the app.

Each article keeps the text, images and references of Wikipedia's official PDF version.

Free, with no sign-up, no account and no ads. The book stays on your device: save it as a JSON file to continue later, on any device. The server keeps neither the book nor the PDF.

Interface in 20 languages. Up to 300 articles per book; beyond that, the app splits the book into several volumes.

Wikipedia texts are under the Creative Commons CC BY-SA 4.0 license: you can print, share and even sell your book as long as you keep the license page and the credits.

Wikipedia2Book is free software (AGPL-3.0), hosted by Wikimedia Cloud (Toolforge). It is not an official app of Wikipedia or of the Wikimedia Foundation. Source code: https://github.com/gmoulard/wikipedia2book
```

**Keywords**

```text
wikipedia,book,pdf,print,ebook,wikisource,wikibooks,article,encyclopedia,chapter
```

## 3. Informations de l'app

| Champ d'App Store Connect | Valeur |
|---|---|
| Identifiant de lot (bundle ID) | `org.toolforge.wikipedia2book` |
| SKU | `wikipedia2book` |
| Langue principale | Français |
| Catégorie principale | Livres |
| Catégorie secondaire | Productivité |
| Prix | Gratuit |
| URL d'assistance | https://github.com/gmoulard/wikipedia2book/issues |
| URL marketing | https://wikipedia2book.toolforge.org/ |
| URL des règles de confidentialité | https://gmoulard.github.io/wikipedia2book/privacy.html |
| Copyright | 2026 Guillaume Moulard |
| Chiffrement (export) | Déjà déclaré dans l'application (`ITSAppUsesNonExemptEncryption` = non) : HTTPS seulement |

## 4. Éléments graphiques

| Élément | Exigence d'Apple | Source |
|---|---|---|
| Icône | PNG 1024 × 1024 sans transparence, fournie par l'application | `ios/Wikipedia2Book/Assets.xcassets/AppIcon.appiconset/AppIcon.png` |
| Captures d'écran iPhone 6,9 pouces | 1 à 10, 1320 × 2868 (ou 1290 × 2796) en portrait | à prendre dans l'application (simulateur iPhone 16 Pro Max ou TestFlight) : accueil, champ Sources, Organisation, Édition, PDF obtenu |
| Captures d'écran iPad 13 pouces | 1 à 10, 2064 × 2752 en portrait | mêmes écrans sur iPad (exigées car l'application tourne aussi sur iPad) |

## 5. Confidentialité de l'app (« App Privacy »)

D'après les [règles de confidentialité](privacy.md) : le serveur garde la description du livre en mémoire pour le diagnostic, sans la lier à une personne.

| Question | Réponse |
|---|---|
| Collectez-vous des données depuis cette app ? | Oui |
| Types de données | Contenu utilisateur → « Autre contenu utilisateur » (description du livre : titres, textes saisis, adresses données) ; Contenu utilisateur → « Photos ou vidéos » (images importées) |
| Utilisation | Fonctionnalités de l'app |
| Liées à l'identité de l'utilisateur ? | Non |
| Utilisées pour le suivi (tracking) ? | Non |

## 6. Vérification de l'app (« App Review »)

**Connexion requise** : non.

**Notes pour l'examinateur** (en anglais) :

```text
No account is needed. To try the app: tap "Open generator", type "Moon" in the Sources field and tap "Add", then tap "Generate PDF". When the PDF is ready, the share sheet opens: save it to Files, open it in Books or print it.
The app is a native client of the Wikipedia2Book service (free software, AGPL-3.0, hosted by Wikimedia Cloud Services): PDF files are downloaded and handed to iOS (Files, Books, AirPrint), photos and files can be imported from the device, external links open in Safari.
```

**Classification par âge** : aucune des catégories de contenu ; accès web sans restriction : oui (Wikipédia et toute page web donnée par l'utilisateur), d'où « 17+ » si Apple l'impose pour cette réponse.

## 7. Points d'attention

- **Règle 4.2 (fonctionnalités minimales)** : Apple refuse les applications qui ne sont qu'un site emballé. L'application ajoute un comportement natif (PDF et JSON remis à iOS : Fichiers, Livres, impression ; import de photos et de fichiers ; liens externes dans Safari) : le dire dans les notes pour l'examinateur. En cas de refus, répondre dans le Resolution Center en décrivant ces fonctions.
- **Marque « Wikipedia »** (règle 5.2) : « Wikipedia » est une marque de la Wikimedia Foundation, et l'icône reprend le globe de Wikipédia. Apple peut demander une autorisation : la demander à la Wikimedia Foundation (trademarks@wikimedia.org) ou changer le nom et l'icône sur le Store.
- **Première mise en ligne** : créer l'application dans App Store Connect (« Mes apps », « + », bundle ID `org.toolforge.wikipedia2book`) avant le premier envoi du workflow « iOS app » ; chaque envoi apparaît dans TestFlight, puis se choisit dans la version à soumettre.

<!-- {% endraw %} -->
