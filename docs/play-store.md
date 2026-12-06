# Fiche Google Play / Google Play listing

<!-- {% raw %} -->

Textes à recopier dans la Play Console pour l'application `org.toolforge.wikipedia2book` (section 1.7 de la spécification technique, « Application Android (Play Store) »). Limites de Google : nom 30 caractères, description courte 80, description complète 4 000.

## 1. Fiche principale — français (fr-FR, langue par défaut)

**Nom de l'application**

```text
Wikipedia2Book
```

**Description courte**

```text
Créez un livre PDF prêt à imprimer à partir de pages Wikipédia, gratuitement.
```

**Description complète**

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

## 2. Traduction — anglais (en-US)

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

## 3. Coordonnées et catégorie

| Champ de la Play Console | Valeur |
|---|---|
| Type | Application |
| Gratuite ou payante | Gratuite (définitif : une application gratuite ne peut plus devenir payante) |
| Catégorie | Livres et références |
| Tags | Livres, Éducation, Productivité |
| Site web | https://wikipedia2book.toolforge.org/ |
| Adresse e-mail | à renseigner : obligatoire et affichée publiquement sur la fiche |
| Règles de confidentialité | https://gmoulard.github.io/wikipedia2book/privacy.html |

## 4. Éléments graphiques

| Élément | Exigence de Google | Source |
|---|---|---|
| Icône | PNG 512 × 512, 1 Mo au plus | `app/static/icon-512.png` |
| Image de présentation | PNG ou JPEG 1024 × 500 | à créer |
| Captures d'écran de téléphone | 2 à 8, côté de 320 à 3 840 px, rapport 16:9 ou 9:16 | à prendre dans l'application installée : accueil, champ Sources, Organisation, Édition, PDF obtenu |

## 5. Contenu de l'application (questionnaires)

**Accès à l'application** : toutes les fonctionnalités sont disponibles sans restriction (pas de connexion).

**Annonces** : l'application ne contient pas d'annonces.

**Classification du contenu (IARC)** : catégorie « Référence, actualités ou éducation ». Ni violence, ni contenu sexuel, ni langage grossier, ni substances, ni jeux d'argent créés par l'application. Interaction entre utilisateurs : non (rien n'est partagé avec d'autres utilisateurs). L'application permet d'accéder à du contenu web non filtré (Wikipédia et toute page web donnée par l'utilisateur) : répondre oui à la question correspondante si elle est posée.

**Public cible** : 13 ans et plus (l'application ne s'adresse pas spécifiquement aux enfants ; choisir moins de 13 ans soumet à la politique Familles).

**Application d'actualités** : non.

**Applications gouvernementales, financières, de santé** : non.

**Sécurité des données** (d'après les [règles de confidentialité](privacy.md)) :

| Question | Réponse |
|---|---|
| L'application collecte-t-elle ou partage-t-elle des données utilisateur ? | Oui |
| Données chiffrées en transit ? | Oui (HTTPS seulement) |
| L'utilisateur peut-il demander la suppression ? | Non applicable : aucune donnée liée à l'utilisateur n'est conservée, tout s'efface de soi-même (mémoire, une minute, 30 jours de statistiques sans donnée identifiante) |
| Données collectées | Activité dans l'application → « Autre contenu généré par l'utilisateur » (description du livre : titres, textes saisis, adresses données) ; Fichiers et documents → « Fichiers et documents » (images et PDF importés) |
| Collecte obligatoire ou facultative | Obligatoire (nécessaire pour construire le livre) |
| Finalités | Fonctionnalités de l'application ; Prévention des fraudes, sécurité et conformité (limitation des abus) |
| Traitement éphémère | Fichiers et documents : oui. Description du livre : non (gardée en mémoire pour le diagnostic jusqu'au redémarrage) |
| Données partagées avec des tiers | Non (les téléchargements auprès de Wikimédia ou des adresses données se font à la demande de l'utilisateur, ce que Google ne compte pas comme un partage) |
| Identifiants de l'appareil | Non déclaré : l'identifiant du navigateur est aléatoire, n'est gardé par le serveur que sous forme d'empreinte pendant une minute et ne sert qu'à limiter les abus |

## 6. Points d'attention

- **Marque « Wikipedia »** : « Wikipedia » est une marque de la Wikimedia Foundation. Google peut refuser une application dont le nom contient une marque tierce (règles sur l'usurpation d'identité et la propriété intellectuelle). La description précise que l'application n'est pas officielle ; en cas de refus, demander une autorisation à la Wikimedia Foundation (trademarks@wikimedia.org) ou renommer l'application sur le Store.
- **Compte personnel récent** : test fermé avec au moins 12 testeurs pendant 14 jours avant de pouvoir demander l'accès à la production.
- **Lien site ↔ application** : après la création de l'application, recopier l'empreinte SHA-256 de la clé de signature de l'application (« Intégrité de l'application ») dans `WIKIPEDIA2BOOK_ANDROID_SHA256` du `Procfile` et déployer, sinon une barre d'adresse s'affiche.

<!-- {% endraw %} -->
