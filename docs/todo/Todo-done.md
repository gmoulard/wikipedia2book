# Actions réalisées

Actions de la [feuille de route](TODO.md) réalisées et validées (`[x]`) ; les actions faites dont seul un constat humain reste (`[?]`) sont dans [Actions à valider](Todo-a-valider.md) et arrivent ici une fois le constat fait, retirées du TODO pour le garder lisible. Une action réalisée dont un point reste ouvert reste dans le TODO. Reprises le 2026-12-22 de l'ancien fichier `todo.md`, avec la version ou la date qui les a faites.

## Lots réalisés

| Lot | Titre | Actions | Dépend de |
|-----|-------|---------|-----------|
| LOT-1 | Étape Édition : sélecteur de mode | TODO-22dec26-04:40-940 | aucun |
| LOT-2 | Livres mécanique et navigation à la voile | TODO-30dec26-00:14-120, TODO-30dec26-00:14-882, TODO-30dec26-00:14-750, TODO-30dec26-00:14-796 | aucun |
| LOT-3 | Livres : Histoire | TODO-30dec26-00:25-355, TODO-30dec26-00:25-398, TODO-30dec26-00:25-828, TODO-30dec26-00:25-819, TODO-30dec26-00:25-546, TODO-30dec26-00:25-449, TODO-30dec26-00:25-172, TODO-30dec26-00:25-526, TODO-30dec26-00:25-642, TODO-30dec26-00:25-378, TODO-30dec26-00:25-478, TODO-30dec26-00:25-729, TODO-30dec26-00:25-859, TODO-30dec26-00:25-462, TODO-30dec26-00:25-458 | aucun |
| LOT-23 | Livres : Aviation | TODO-30dec26-00:26-988, TODO-30dec26-00:26-858, TODO-30dec26-00:26-64 | aucun |
| LOT-49 | Outils des livres générés : 20 langues et adaptation d'un livre français existant | TODO-30dec26-16:50-975 | aucun |

## 0. Suivi et statistiques

- [x] **Admin : trier les générations** par date de début, de la plus récente à la plus ancienne — déjà en place dans le code (2/12/2026) : `all_generations()` trie par `started`, `admin_summary_payload()` l'inverse, et `admin.js` affiche `data.recent` tel quel ; non vérifié sur la production ni par les tests (WeasyPrint absent de ce poste Windows).
- [x] **Diagrammes d'utilisation sur la page de statistiques** (https://gmoulard.github.io/wikipedia2book/stats.html, pas sur l'admin) — hits en bleu, générations de PDF en vert ; par jour sur 60 jours, par mois sur 36 mois (`scripts/toolviews_chart.py`, 2/12/2026). Ajoutés d'abord à l'admin en 1.16.5, retirés ensuite à la demande.
- [x] **Garder sur disque le JSON des requêtes** de génération, pour qu'il soit persistant comme le journal — déjà en place dans le code (2/12/2026) : fichiers `AAAA-MM-JJ.requests.jsonl` dans `WIKIPEDIA2BOOK_GENERATION_LOG_DIR`, 30 jours gardés comme le journal, demandes de plus de 1 Mo non gardées ; non vérifié sur la production.

## 1. Nouvelles fonctionnalités

- [x] **[TODO-2jan27-08:09-412](item/TODO-2jan27-08h09-412.md)**: Images par défaut du livre tirées du premier article, puis des suivants (1.36.0, 1.36.1).
- [x] **[TODO-2jan27-09:15-384](item/TODO-2jan27-09h15-384.md)**: Statistiques de la bibliothèque déplacées dans la page des statistiques.
- [x] **[TODO-2jan27-09:02-627](item/TODO-2jan27-09h02-627.md)**: Accueil : bouton « Exemple » retiré, « FAQ » en haut à gauche d'« Ouvrir » (1.36.2).
- [x] Accepter les langues de Wikilivres (DE, IT, JA, ID, HI, HU, ZH, PL, EN), exemple d'erreur https://de.wikibooks.org/wiki/Tauchen_in_Hilfeleistungsunternehmen:_-Teil_D-_Tauchermedizin — déjà accepté : vérifié le 17/11/2026 sur Toolforge (1.12.4), dans le navigateur et par l'API, PDF généré.
- [x] Accepter les langues de Wikipédia, Wikiversité, Wikivoyage, Wikisource, Wikiquote, Wiktionnaire et Wikinews, exemple d'erreur https://fr.wikiversity.org/wiki/D%C3%A9veloppement_durable — déjà accepté : vérifié le 17/11/2026, même méthode.
- [x] Dresser la liste des pages de la planète Wikipédia qui citent mediawiki2latex dans `docs/todo/todo-mediawiki2latex-visibility.md` — fait le 17/11/2026 (recherche sur 19 wikis).
- [x] Pour chaque ligne de `docs/todo/todo-mediawiki2latex-visibility.md`, regarder comment ajouter une information sur Wikipedia2Book — fait le 17/11/2026 ; les modifications des wikis restent à faire à la main (section 1).
- [x] Garder, en plus du journal, le JSON de la demande de génération, téléchargeable à côté du journal — 1.12.5.
- [x] Garder un tableau des adresses refusées par Wikipedia2Book — 1.12.5 (page d'admin).
- [x] Proposer dans l'interface des couleurs pour la première et la dernière page, et le logo Wikipédia sur ces deux pages — 1.12.5.
- [x] Intégrer n'importe quelle page HTML, convertie en PDF par le serveur et intégrée comme un PDF — étape Organisation, champ d'adresse (1.13.0).
- [x] Pouvoir renommer une photo ou un document importé, pour ne pas voir le nom du fichier à l'impression — titre modifiable à l'étape Organisation (1.13.0).
- [x] Accepter les compilations de Wikilivres (`Wikilivres:Compilations/…`) et lire comme un livre toute page faite de lignes `: [[…]]` (1.13.0).
- [x] Logo de la licence à fond transparent (fichiers d'origine gardés), dernière page sans numéro, logo Wikipédia en bas à droite (1.13.0) ; le logo Wikipedia2Book sur la couverture et la dernière page, ajouté en 1.13.0, est retiré à la demande.
- [x] **Étape Édition en deux modes, « Simple » et « Étendu »** — 1.24.0 (17/12/2026), d'après la maquette du 17/12/2026 « Wikipedia2Book – étape Édition simplifiée » : sélecteur de mode, encadré « Le reste est déjà réglé » avec le nombre de réglages étendus modifiés et « Revenir aux valeurs par défaut », quatre blocs repliables avec leur résumé, aperçu de la couverture ; libellés dans les 20 langues ; modèle `Project`, JSON et API inchangés ; décrit aux sections 11.1 et 12 des spécifications et en 8.11 à 8.14 des tests manuels. Choix de l'utilisateur : l'étape s'ouvre toujours en mode « Simple » (rien n'est gardé dans le navigateur). Vérifié dans Chromium (clair, sombre, arabe, téléphone) ; pas encore en production.
- [x] **TODO-30dec26-00:51-217** Page d'accueil : boutons Bibliothèque, Exemple, FAQ, Ouvrir et pied de page — 1.29.0 ([fiche](item/TODO-30dec26-00h51-217.md))
- [x] **TODO-22dec26-04:40-940** Étape Édition : sélecteur « Simple » / « Étendu » à côté du titre, tous les réglages étendus affichés — 1.30.0 ([fiche](item/TODO-22dec26-04h40-940.md))
- [x] **TODO-30dec26-00:14-120** Livre « La mécanique des bateaux » en 5 langues, thème Mer et eau ([fiche](item/TODO-30dec26-00h14-120.md))
- [x] **TODO-30dec26-00:14-882** Livre « La mécanique automobile » en 5 langues, thème Transports ([fiche](item/TODO-30dec26-00h14-882.md))
- [x] **TODO-30dec26-00:14-750** Livre « La mécanique » en 5 langues, thème Sciences ([fiche](item/TODO-30dec26-00h14-750.md))
- [x] **TODO-30dec26-00:14-796** Livre « Guide de navigation à la voile » en 5 langues, thème Mer et eau ([fiche](item/TODO-30dec26-00h14-796.md))
- [x] **TODO-30dec26-00:25-355** Livre « La Préhistoire » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-355.md))
- [x] **TODO-30dec26-00:25-398** Livre « La Mésopotamie » en 5 langues, thème Antiquité et mythes ([fiche](item/TODO-30dec26-00h25-398.md))
- [x] **TODO-30dec26-00:25-828** Livre « Les Celtes et les Gaulois » en 5 langues, thème Antiquité et mythes ([fiche](item/TODO-30dec26-00h25-828.md))
- [x] **TODO-30dec26-00:25-819** Livre « Byzance » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-819.md))
- [x] **TODO-30dec26-00:25-546** Livre « Les croisades » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-546.md))
- [x] **TODO-30dec26-00:25-449** Livre « La guerre de Cent Ans » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-449.md))
- [x] **TODO-30dec26-00:25-172** Livre « Louis XIV et le Grand Siècle » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-172.md))
- [x] **TODO-30dec26-00:25-526** Livre « Napoléon et l'Empire » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-526.md))
- [x] **TODO-30dec26-00:25-642** Livre « La guerre froide » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-642.md))
- [x] **TODO-30dec26-00:25-378** Livre « La décolonisation » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-378.md))
- [x] **TODO-30dec26-00:25-478** Livre « La guerre de Sécession » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-478.md))
- [x] **TODO-30dec26-00:25-729** Livre « La Chine impériale » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-729.md))
- [x] **TODO-30dec26-00:25-859** Livre « Les civilisations précolombiennes » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-859.md))
- [x] **TODO-30dec26-00:25-462** Livre « La Commune de Paris » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-462.md))
- [x] **TODO-30dec26-00:25-458** Livre « La Résistance » en 5 langues, thème Histoire ([fiche](item/TODO-30dec26-00h25-458.md))
- [x] **[TODO-30dec26-00:26-988](item/TODO-30dec26-00h26-988.md)**: Livre « L'aviation légère » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-00:26-858](item/TODO-30dec26-00h26-858.md)**: Livre « L'histoire de l'aviation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-00:26-64](item/TODO-30dec26-00h26-64.md)**: Livre « Aviation et littérature » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-00:25-324](item/TODO-30dec26-00h25-324.md)**: Livre « Le basket-ball » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-00:25-881](item/TODO-30dec26-00h25-881.md)**: Livre « Le handball » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-06:16-203](item/TODO-30dec26-06h16-203.md)**: Livre « Le ski » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-06:16-686](item/TODO-30dec26-06h16-686.md)**: Livre « Le kayak » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-00:25-738](item/TODO-30dec26-00h25-738.md)**: Livre « Les paquebots » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [x] **TODO-30dec26-00:25-511** Livre « La Corse » en 5 langues, thème Régions de France ([fiche](item/TODO-30dec26-00h25-511.md))
- [x] **TODO-30dec26-00:25-450** Livre « La Normandie » en 5 langues, thème Régions de France ([fiche](item/TODO-30dec26-00h25-450.md))
- [x] **TODO-30dec26-00:25-337** Livre « L'Alsace » en 5 langues, thème Régions de France ([fiche](item/TODO-30dec26-00h25-337.md))
- [x] **TODO-30dec26-00:25-163** Livre « Le Pays basque » en 5 langues, thème Régions de France ([fiche](item/TODO-30dec26-00h25-163.md))
- [x] **TODO-30dec26-00:25-159** Livre « La Savoie et le Mont-Blanc » en 5 langues, thème Régions de France ([fiche](item/TODO-30dec26-00h25-159.md))
- [x] **[TODO-30dec26-10:03-930](item/TODO-30dec26-10h03-930.md)**: Bibliothèque en français : les livres des contributeurs restants sur Wikilivres, inachevés compris (demande du 30/12/2026). Dépend de : aucune.
- [x] **[TODO-30dec26-16:50-975](item/TODO-30dec26-16h50-975.md)**: Outils des livres générés : 20 langues et adaptation d'un livre français existant (demande du 30/12/2026). Dépend de : aucune.

## 2. Améliorations possibles

- [x] **[TODO-2jan27-07:28-816](item/TODO-2jan27-07h28-816.md)**: Page d'accueil : informations de la bibliothèque pour les trois livres (spécification fonctionnelle, « Page d'accueil et FAQ »). Dépend de : aucune. 1.35.1, validé par l'utilisateur le 02/01/2027.
- [x] **Caractères chinois rares dans le PDF officiel de Wikisource** : signalé à Wikimédia le 18/11/2026, https://phabricator.wikimedia.org/T445303 (étiquettes Proton et All-and-every-Wikisource) ; suivre la réponse (section 18 des spécifications).

## 3. Problèmes et bugs

- [x] creéer un type d'issues BUG dans github avec comme champs : platform, gravity, JSON file, text with a screenshot. (formulaire `.github/ISSUE_TEMPLATE/bug.yml`, 20/11/2026)
- [x] regarder les issues dans github et chercher la les corriger. Le 20/11/2026 : #2 (PDF d'une page renommée : redirection suivie), #3 (spécification technique numérotée à partir de 1), #4 (page web convertie : second rendu sans styles, erreur qui nomme le document) ; publiés en 1.14.1 (déployée), issues fermées.
- [x] faire une homepage épuré au site. elle doit comporter le logo, un diagramme simple sur les fonctionnalités en trois étapes étape une les différentes sources rentrent dans la machine. les sources sont des pages wikipédia des boucs wikipédia des textes des images des PDF des pages Web. l'état de l'organisation des PDF il faut reprendre un peu un logo avec les cartes que l'on déplace de haut en bas l'étape 3 c'est la génération du PDF avec quelques réglages. un gros bouton de lien pour dire créer gratuitement votre premier Pdf. un peu en dessous un lien vers la FAQ qu'il faut créer.
dans la FAQ il faut répondre aux questions combien ça coûte, est-ce que je peux garder mon PDF. peut-être toi claudz,tu as d'autres idées 
  Fait en 1.15.0 (23/11/2026) : accueil à `/`, application à `/app` (anciens liens `/?json=`, `/?source=`, `/?wiki=` redirigés), FAQ à `/faq`, dans les 12 langues ; déployée le 23/11/2026. Application installable (PWA) et lien « Wikipedia2Book sur mobile » en 1.16.0, déployée le même jour.
