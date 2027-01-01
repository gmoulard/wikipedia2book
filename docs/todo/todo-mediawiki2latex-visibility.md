# Visibilité de Wikipedia2Book là où mediawiki2latex est cité

Relevé du 17/11/2026, mis à jour le 01/01/2027. Le premier relevé cherchait « mediawiki2latex » dans tous les espaces de noms de 19 wikis Wikimédia. La mise à jour a relu par l'API les pages et les discussions suivies sur en, fr, de, es, it, ko et ja.wikipedia et sur fr, en et de.wikibooks ; les autres wikis n'étaient pas accessibles (section « Non revérifié »). La recherche n'a pas été refaite : des pages nouvelles ont pu apparaître.

« m2l » et « w2b » : nombre de fois où « mediawiki2latex » et « wikipedia2book » figurent dans le wikitexte, adresses comprises.

Ne sont pas retenus : les fichiers, les archives de discussions, les bulletins Tech/News, les pages « Livres » d'utilisateurs et les `common.js` personnels. Le lien dans les modèles de livre, langue par langue, a son propre tableau : [note technique](note-technique-liens-wikis.md).

Règles communes avant toute modification :

- **Conflit d'intérêts** : en tant qu'auteur de l'outil, le dire dans le résumé de modification ou sur la page de discussion ; pour une page d'aide très suivie, proposer d'abord le texte en page de discussion et laisser un autre contributeur l'intégrer.
- **Ton neutre** : présenter Wikipedia2Book comme une option parmi d'autres (mediawiki2latex, WS Export, Special:DownloadAsPdf), sans comparaison avantageuse ; renvoyer vers https://wikipedia2book.toolforge.org/ et sa documentation https://gmoulard.github.io/wikipedia2book/.
- **Pages `MediaWiki:`** (gadgets, `Common.js`, messages système) : seuls les administrateurs d'interface peuvent les modifier ; passer par une demande de modification (`{{Edit request}}` ou équivalent local) après accord de la communauté (Bistro / Village pump / Rundschau).

## À faire

1. fr.wikipedia : relancer la demande sur les deux messages système et le gadget.
2. de.wikibooks : proposer le paragraphe exact pour Hilfe:Sammlungen et demander l'installation du gadget.
3. en.wikipedia : signaler le conflit d'intérêts sur Wikipedia talk:Books.
4. Revoir vers le 08/01/2027 les modèles modifiés le 31/12/2026 (en, es, ko, ja).
5. meta : relancer la brève de Tech/News mi-janvier 2027.

Chaque publication demande l'accord de l'utilisateur.

## Pages où Wikipedia2Book est cité

| Wiki | Page | m2l | w2b | État |
|---|---|---|---|---|
| en.wikipedia | [Help:Books](https://en.wikipedia.org/wiki/Help:Books) | 4 | 4 | Rien à faire ; vérifier de temps en temps que la description reste exacte (limite de 300 articles, projets acceptés). |
| en.wikipedia | [Help:Download as PDF](https://en.wikipedia.org/wiki/Help:Download_as_PDF) | 2 | 2 | Rien à faire. |
| en.wikipedia | [Wikipedia:Books](https://en.wikipedia.org/wiki/Wikipedia:Books) | 7 | 4 | Ajouté par l'auteur le 18/11/2026 ([diff](https://en.wikipedia.org/w/index.php?diff=1386351738&oldid=1383219292)), toujours en place. **Conflit d'intérêts non signalé** : [Wikipedia talk:Books](https://en.wikipedia.org/wiki/Wikipedia_talk:Books) ne cite toujours pas l'outil ; le signaler là. |
| en.wikipedia | [Help:Books/FAQ](https://en.wikipedia.org/wiki/Help:Books/FAQ) | 4 | 2 | **Nouveau** : proposé le 18/11/2026 ([diff](https://en.wikipedia.org/w/index.php?diff=1386398091)), ajouté par Moxy le 31/12/2026. |
| en.wikipedia | [Template:Saved book](https://en.wikipedia.org/wiki/Template:Saved_book) | 3 | 7 | **Nouveau** : demandé le 31/12/2026 ([diff](https://en.wikipedia.org/w/index.php?diff=1394191429)), posé le jour même par Moxy, avec un remerciement. |
| fr.wikipedia | [Aide:Livres](https://fr.wikipedia.org/wiki/Aide:Livres) | 0 | 4 | Rien à faire ; complété le 11/12/2026. |
| fr.wikipedia | [Modèle:Livre sauvegardé](https://fr.wikipedia.org/wiki/Mod%C3%A8le:Livre_sauvegard%C3%A9) (plus de 500 livres) | 2 | 8 | Modifié le 18/11/2026 ([diff](https://fr.wikipedia.org/w/index.php?diff=241445507&oldid=234005981)) : PDF direct par `/api/pdf/from-source`, ou livre ouvert dans l'outil par `?source=`. Aucune annulation. |
| de.wikipedia | [Hilfe:Buchfunktion](https://de.wikipedia.org/wiki/Hilfe:Buchfunktion) | 3 | 3 | Rien à faire. Le 24/11/2026, PerfektesChaos a retiré les noms d'outils de l'introduction ; la section sur Wikipedia2Book reste. |
| de.wikipedia | [Wikipedia:Technik/Text/Konverter](https://de.wikipedia.org/wiki/Wikipedia:Technik/Text/Konverter) | 4 | 1 | Ajouté le 18/11/2026 ([diff](https://de.wikipedia.org/w/index.php?diff=272261518)), repris le jour même par PerfektesChaos, qui a aussi créé la page de l'outil, [Wikipedia:Technik/Cloud/wikipedia2book](https://de.wikipedia.org/wiki/Wikipedia:Technik/Cloud/wikipedia2book). |
| es.wikipedia | [Plantilla:Libro guardado](https://es.wikipedia.org/wiki/Plantilla:Libro_guardado) | 2 | 4 | **Nouveau** : modifié le 31/12/2026 ([diff](https://es.wikipedia.org/w/index.php?diff=176973300)). Aucune annulation. |
| es.wikipedia | [MediaWiki:Coll-unknown subpage text](https://es.wikipedia.org/wiki/MediaWiki:Coll-unknown_subpage_text) et [MediaWiki:Coll-notice-download-pdf-text](https://es.wikipedia.org/wiki/MediaWiki:Coll-notice-download-pdf-text) | 0 | 2 et 2 | **Nouveau** : messages de la page spéciale des livres, créés par Ezarate le 10/12/2026 à notre demande. |
| ko.wikipedia | [틀:책 완성본](https://ko.wikipedia.org/wiki/%ED%8B%80:%EC%B1%85_%EC%99%84%EC%84%B1%EB%B3%B8) | — | oui | **Nouveau** : modifié le 31/12/2026 ([diff](https://ko.wikipedia.org/w/index.php?diff=43062472)). Aucune annulation. |
| ja.wikipedia | [Template:保存済みブック](https://ja.wikipedia.org/wiki/Template:%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%83%96%E3%83%83%E3%82%AF) | — | oui | **Nouveau** : modifié le 31/12/2026 ([diff](https://ja.wikipedia.org/w/index.php?diff=112357115)). Aucune annulation. |
| it.wikipedia | [Aiuto:Versione stampabile](https://it.wikipedia.org/wiki/Aiuto:Versione_stampabile) | 0 | 1 | **Nouveau** : lien vers [m:Wikipedia2Book](https://meta.wikimedia.org/wiki/Wikipedia2Book) ajouté par valepert le 11/12/2026. |
| fr.wikibooks | [Modèle:Compilation](https://fr.wikibooks.org/wiki/Mod%C3%A8le:Compilation) (154 pages) | 0 | 8 | Modifié le 18/11/2026 ([diff](https://fr.wikibooks.org/w/index.php?diff=776032&oldid=650383)) : PDF direct et ouverture dans l'outil. Aucune annulation. |
| fr.wikibooks | [Wikilivres/Créer la version imprimable d'un livre](https://fr.wikibooks.org/wiki/Wikilivres/Cr%C3%A9er_la_version_imprimable_d%27un_livre) | 0 | 7 | Section ajoutée le 16/11/2026. Remplace l'action prévue sur « Aide:Version imprimable », page qui n'existe pas. |
| fr.wikibooks | [MediaWiki:Coll-unknown subpage text](https://fr.wikibooks.org/wiki/MediaWiki:Coll-unknown_subpage_text) et [MediaWiki:Coll-notice-download-pdf-text](https://fr.wikibooks.org/wiki/MediaWiki:Coll-notice-download-pdf-text) | 0 | 2 et 2 | **Nouveau** : créés par JackPotte le 13/12/2026 à notre demande. |
| en.wikibooks | [Help:Print versions](https://en.wikibooks.org/wiki/Help:Print_versions) | 2 | 2 | Section ajoutée par l'auteur le 18/11/2026, toujours en place. |

## En attente

| Wiki | Page | m2l | w2b | État |
|---|---|---|---|---|
| fr.wikipedia | [MediaWiki:Coll-notice-download-pdf-text](https://fr.wikipedia.org/wiki/MediaWiki:Coll-notice-download-pdf-text) et [MediaWiki:Coll-unknown subpage text](https://fr.wikipedia.org/wiki/MediaWiki:Coll-unknown_subpage_text) | — | — | Messages toujours absents. Demande relancée le 11/12/2026 sur [Wikipédia:Demande d'intervention sur un message système](https://fr.wikipedia.org/wiki/Wikip%C3%A9dia:Demande_d%27intervention_sur_un_message_syst%C3%A8me), sans réponse depuis. Relancer : es.wikipedia et fr.wikibooks ont accepté la même demande. |
| fr.wikipedia | [MediaWiki:Gadget-Wikipedia2Book.js](https://fr.wikipedia.org/wiki/MediaWiki:Gadget-Wikipedia2Book.js) | 0 | 4 | Gadget créé par Escargot bleu le 18/11/2026, mais absent de MediaWiki:Gadgets-definition : il ne sert qu'à ceux qui l'ajoutent à leur `common.js`. Traité dans la demande ci-dessus. |
| es.wikipedia | [Ayuda:Libros](https://es.wikipedia.org/wiki/Ayuda:Libros) | 0 | 0 | Proposé le 18/11/2026 ([diff](https://es.wikipedia.org/w/index.php?diff=176350693)), rappelé le 10/12/2026, sans réponse. |
| de.wikibooks | [Hilfe:Sammlungen](https://de.wikibooks.org/wiki/Hilfe:Sammlungen) | 3 | 0 | Proposé sur Hilfe Diskussion:Sammlungen ([diff](https://de.wikibooks.org/w/index.php?diff=1094419)), où l'outil est cité 24 fois : Klaus Eifert le recommande, Bert Niehaus soutient un second moteur de PDF (18/12/2026). La page d'aide n'a pas changé : proposer le paragraphe exact à ajouter. |
| de.wikibooks | [MediaWiki:Gadgets-definition](https://de.wikibooks.org/wiki/MediaWiki:Gadgets-definition) | 2 | 0 | Gadget `addWikipedia2BookLink` proposé le 18/11/2026 ([diff](https://de.wikibooks.org/w/index.php?diff=1094422)), rappelé le 10/12/2026 : toujours pas installé. Demander à un administrateur d'interface. |
| en.wikibooks | [RAC Attack…/Create Full Book](https://en.wikibooks.org/wiki/RAC_Attack_-_Oracle_Cluster_Database_at_Home/Create_Full_Book) | 2 | 0 | Proposé en page de discussion le 18/11/2026 ([diff](https://en.wikibooks.org/w/index.php?diff=4682775)), sans réponse. |
| en.wikibooks | [Chatbots For Social Change/Building on this WikiBook](https://en.wikibooks.org/wiki/Chatbots_For_Social_Change/Building_on_this_WikiBook) | 2 | 0 | Proposé en page de discussion le 18/11/2026 ([diff](https://en.wikibooks.org/w/index.php?diff=4682776)), sans réponse. |

## Refusé ou clos

| Wiki | Page | m2l | w2b | État |
|---|---|---|---|---|
| en.wikipedia | [MediaWiki:Coll-unknown subpage text](https://en.wikipedia.org/wiki/MediaWiki:Coll-unknown_subpage_text) | — | — | Refusé par Izno le 25/12/2026 : Toolforge n'a pas la même politique de confidentialité que les wikis ; il demande un consensus préalable, par exemple au Village pump (proposals). Discussion : [MediaWiki talk:Coll-unknown subpage text](https://en.wikipedia.org/wiki/MediaWiki_talk:Coll-unknown_subpage_text). Ne pas redemander sans ce consensus. |
| en.wikipedia | [User:Steelpillow/Wikipedia Books](https://en.wikipedia.org/wiki/User:Steelpillow/Wikipedia_Books) | 6 | 0 | Page personnelle, à ne pas modifier. Message laissé le 18/11/2026 ([diff](https://en.wikipedia.org/w/index.php?diff=1386398092)), relance le 10/12/2026. Steelpillow a remanié sa page le 15/12/2026 sans citer l'outil. |
| de.wikipedia | [MediaWiki:Coll-unknown subpage text](https://de.wikipedia.org/wiki/MediaWiki:Coll-unknown_subpage_text) | 0 | 0 | Clos le 27/11/2026 : le message renvoie à Hilfe:Buchfunktion, qui présente l'outil. DerHexer ne veut pas d'un seul outil cité. |
| it.wikipedia | [Aiuto:Libri](https://it.wikipedia.org/wiki/Aiuto:Libri) | 0 | 0 | Clos : valepert juge la page obsolète et s'oppose aux messages système ; il a ajouté le lien dans Aiuto:Versione stampabile (plus haut). |
| en.wikibooks | [Template:Print version](https://en.wikibooks.org/wiki/Template:Print_version) (plus de 500 pages, protégé) | 0 | 0 | Refusé par JackPotte le 06/12/2026 : le modèle ne doit parler que de la version imprimable. Demande retirée le 11/12/2026. |
| meta.wikimedia | [Grants:IEG/LaTeX Export](https://meta.wikimedia.org/wiki/Grants:IEG/LaTeX_Export) | 1 | 0 | Dossier archivé de mediawiki2latex : rien à ajouter. |

## Non revérifié le 01/01/2027

Wikis non accessibles ce jour-là : état d'après `communication/communication-brouillons.md` et le relevé du 18/11/2026.

| Wiki | Page | m2l | w2b | État |
|---|---|---|---|---|
| de.wikiversity | [MediaWiki:Common.js](https://de.wikiversity.org/wiki/MediaWiki:Common.js) | 2 | ? | Proposé à la Cafeteria le 18/11/2026 ([diff](https://de.wikiversity.org/w/index.php?diff=1119930)) ; lien installé dans le menu Outils par Ralf Roletschek le 21/11/2026. |
| de.wikiversity | [Vorlage:Gespeichertes Buch](https://de.wikiversity.org/wiki/Vorlage:Gespeichertes_Buch) | 1 | 0 | Rien demandé encore ; suivi dans le lot LOT-65. |
| de.wikisource | [MediaWiki:Common.js](https://de.wikisource.org/wiki/MediaWiki:Common.js) | 2 | 0 | Proposé au Skriptorium le 18/11/2026 ([diff](https://de.wikisource.org/w/index.php?diff=5101954)) ; aucune réponse notée. |
| en.wikiversity | [Open Educational Resources/Tailored WikiBooks](https://en.wikiversity.org/wiki/Open_Educational_Resources/Tailored_WikiBooks) | 3 | oui | Sous-section ajoutée le 18/11/2026 ([diff](https://en.wikiversity.org/w/index.php?diff=2846695)), Bert Niehaus prévenu ([diff](https://en.wikiversity.org/w/index.php?diff=2846698)). |
| en.wikiversity | [Risk Management/Tailored Wikibooks](https://en.wikiversity.org/wiki/Risk_Management/Tailored_Wikibooks) | 1 | oui | Mention ajoutée le 18/11/2026 ([diff](https://en.wikiversity.org/w/index.php?diff=2846696)). |
| en.wikiversity | [Wikibooks](https://en.wikiversity.org/wiki/Wikibooks) | 1 | oui | Mention ajoutée le 18/11/2026 ([diff](https://en.wikiversity.org/w/index.php?diff=2846697)). |
| en.wikiversity | [User:Bert Niehaus/2021/Multi-Format Export](https://en.wikiversity.org/wiki/User:Bert_Niehaus/2021/Multi-Format_Export) | 4 | 0 | Page personnelle : ne pas modifier ; Bert Niehaus a été prévenu le 18/11/2026. |
| mediawiki.org | [Reading/Web/PDF Functionality](https://www.mediawiki.org/wiki/Reading/Web/PDF_Functionality) | 2 | oui | Tableau ajouté le 18/11/2026 ; conflit d'intérêts signalé après coup sur Talk:Reading/Web ([diff](https://www.mediawiki.org/w/index.php?diff=8734535)). En attente du marquage pour traduction. |
| mediawiki.org | [PDF export](https://www.mediawiki.org/wiki/PDF_export) | 2 | oui | Ligne ajoutée dans les deux tableaux par l'auteur le 18/11/2026. |

## Hors des wikis

| Endroit | État | Comment ajouter Wikipedia2Book |
|---|---|---|
| [Toolhub](https://toolhub.wikimedia.org/) | Wikipedia2Book y est déjà (2 fiches trouvées par la recherche du 17/11/2026) ; mediawiki2latex n'y est pas | Rien à ajouter ; garder `toolinfo.json` à jour à chaque version. |
| Wikidata | Q130455252 est l'article scientifique de 2024 sur mediawiki2latex (« Wikipedia to LaTeX, PDF, EPUB and ODT ») | Créer un élément « Wikipedia2Book » (logiciel, licence AGPL-3.0, dépôt GitHub, site officiel, SWHID) ; la notoriété de Wikidata est plus souple que celle de Wikipédia pour un outil de Toolforge. [x] 18/11/2026 : [Q142203097](https://www.wikidata.org/wiki/Q142203097) créé (action 13a). |
| Tech/News (meta) | mediawiki2latex y a été annoncé en 2019 et en 2024 | Proposer une brève pour une nouvelle version importante (page de proposition de Tech News sur meta), une fois par grande nouveauté. [x] 18/11/2026 : brève proposée sur Talk:Tech/News ([diff](https://meta.wikimedia.org/w/index.php?diff=31307984)). STei (WMF) attend la conclusion de [T224922](https://phabricator.wikimedia.org/T224922) (23/11/2026) : relancer mi-janvier 2027. |
