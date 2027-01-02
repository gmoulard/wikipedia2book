# Note technique : Wikipedia2Book sur les wikis Wikimédia

Ce document réunit le lien dans les modèles de livre, langue par langue, et la visibilité de l'outil là où mediawiki2latex est cité. Modèles relevés le 01/01/2027 par l'API des wikis et mis à jour le 02/01/2027 après les publications. Détail et suite : lot LOT-65 du [TODO](TODO.md). Textes préparés pour les pages de discussion : [textes-liens-wikis.md](textes-liens-wikis.md).

## De quoi il s'agit

Sur chaque page de livre enregistré, un modèle affiche un bandeau. Là où le lien est posé, ce bandeau propose deux actions sur le livre affiché :

- télécharger son PDF : `https://wikipedia2book.toolforge.org/api/pdf/from-source?source=<adresse de la page>&language=<langue>` ;
- l'ouvrir dans l'application : `https://wikipedia2book.toolforge.org/?source=<adresse de la page>`.

Sur Wikilivres (Wikibooks), deux modèles sont concernés : celui des compilations (l'équivalent des livres enregistrés de Wikipédia) et celui des versions imprimables, propre à Wikilivres.

## Modèles de livre, par langue

« Pages » : pages qui incluent le modèle. « Lien PDF mort » : le modèle mène encore à `render_collection`, l'ancien service PDF, arrêté.

| Langue | Wikipédia, livre enregistré | Wikilivres, compilation | Wikilivres, version imprimable |
|---|---|---|---|
| français (fr) | [Modèle:Livre sauvegardé](https://fr.wikipedia.org/wiki/Mod%C3%A8le:Livre_sauvegard%C3%A9) : **présent** | [Modèle:Compilation](https://fr.wikibooks.org/wiki/Mod%C3%A8le:Compilation) : **présent** ; 154 pages ; non protégé | [Modèle:Version imprimable](https://fr.wikibooks.org/wiki/Mod%C3%A8le:Version_imprimable) : **présent** (posé le 02/01/2027, version 777575 ; annoncé en page de discussion, version 777576) ; 182 pages ; non protégé |
| anglais (en) | [Template:Saved book](https://en.wikipedia.org/wiki/Template:Saved_book) : **présent** | [Template:Saved book](https://en.wikibooks.org/wiki/Template:Saved_book) : absent ; 0 pages ; protégé (`autoconfirmed`) ; lien PDF mort | [Template:Print version](https://en.wikibooks.org/wiki/Template:Print_version) : absent ; plus de 500 pages ; protégé (`sysop`) |
| espagnol (es) | [Plantilla:Libro guardado](https://es.wikipedia.org/wiki/Plantilla:Libro_guardado) : **présent** | [Plantilla:Colecciones](https://es.wikibooks.org/wiki/Plantilla:Colecciones) : **présent** (posé le 02/01/2027, version 440443) ; 29 pages ; non protégé | [Plantilla:Versión imprimible](https://es.wikibooks.org/wiki/Plantilla:Versi%C3%B3n_imprimible) : absent ; 8 pages ; non protégé |
| italien (it) | [Template:Libro salvato](https://it.wikipedia.org/wiki/Template:Libro_salvato) : absent ; abandonné (décision du 02/01/2027) | [Template:Raccolta salvata](https://it.wikibooks.org/wiki/Template:Raccolta_salvata) : absent ; 90 pages ; non protégé ; lien PDF mort | [Template:Versione stampabile](https://it.wikibooks.org/wiki/Template:Versione_stampabile) : absent ; 14 pages ; non protégé |
| allemand (de) | [Vorlage:Gespeichertes Buch](https://de.wikipedia.org/wiki/Vorlage:Gespeichertes_Buch) : absent ; abandonné (décision du 02/01/2027) | [Vorlage:Gespeicherte Sammlung](https://de.wikibooks.org/wiki/Vorlage:Gespeicherte_Sammlung) : absent ; 320 pages ; non protégé | [Vorlage:Druckversion](https://de.wikibooks.org/wiki/Vorlage:Druckversion) : absent ; 124 pages ; non protégé |
| chinois (zh) | aucun modèle | aucun modèle trouvé | [Template:Print version](https://zh.wikibooks.org/wiki/Template:Print_version) : absent ; 9 pages ; non protégé |
| portugais (pt) | [Predefinição:Livro gravado](https://pt.wikipedia.org/wiki/Predefini%C3%A7%C3%A3o:Livro_gravado) : absent ; modèle protégé, demande publiée en page de discussion le 02/01/2027 | [Predefinição:Livro gravado](https://pt.wikibooks.org/wiki/Predefini%C3%A7%C3%A3o:Livro_gravado) : **présent** (posé le 02/01/2027, version 590647) ; plus de 500 pages ; non protégé | aucun modèle trouvé |
| japonais (ja) | [Template:保存済みブック](https://ja.wikipedia.org/wiki/Template:%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%83%96%E3%83%83%E3%82%AF) : **présent** | [テンプレート:保存済みブック](https://ja.wikibooks.org/wiki/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88:%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%83%96%E3%83%83%E3%82%AF) : absent ; 7 pages ; non protégé ; lien PDF mort | aucun modèle trouvé |
| coréen (ko) | [틀:책 완성본](https://ko.wikipedia.org/wiki/%ED%8B%80:%EC%B1%85_%EC%99%84%EC%84%B1%EB%B3%B8) : **présent** | aucun modèle trouvé | aucun modèle trouvé |
| néerlandais (nl) | [Sjabloon:Hoofding opgeslagen boek](https://nl.wikipedia.org/wiki/Sjabloon:Hoofding_opgeslagen_boek) : **présent** (posé le 02/01/2027) | [Sjabloon:Opgeslagen collectie](https://nl.wikibooks.org/wiki/Sjabloon:Opgeslagen_collectie) : **présent** (posé le 02/01/2027, version 437423) ; 55 pages ; non protégé | aucun modèle trouvé |
| arabe (ar) | [قالب:كتاب محفوظ](https://ar.wikipedia.org/wiki/%D9%82%D8%A7%D9%84%D8%A8:%D9%83%D8%AA%D8%A7%D8%A8_%D9%85%D8%AD%D9%81%D9%88%D8%B8) : **présent** (posé le 02/01/2027) | [قالب:كتاب محفوظ](https://ar.wikibooks.org/wiki/%D9%82%D8%A7%D9%84%D8%A8:%D9%83%D8%AA%D8%A7%D8%A8_%D9%85%D8%AD%D9%81%D9%88%D8%B8) : absent ; 12 pages ; non protégé | [قالب:نسخة للطباعة](https://ar.wikibooks.org/wiki/%D9%82%D8%A7%D9%84%D8%A8:%D9%86%D8%B3%D8%AE%D8%A9_%D9%84%D9%84%D8%B7%D8%A8%D8%A7%D8%B9%D8%A9) : absent ; 7 pages ; non protégé |
| persan (fa) | [الگو:کتاب ذخیره‌شده](https://fa.wikipedia.org/wiki/%D8%A7%D9%84%DA%AF%D9%88:%DA%A9%D8%AA%D8%A7%D8%A8_%D8%B0%D8%AE%DB%8C%D8%B1%D9%87%E2%80%8C%D8%B4%D8%AF%D9%87) : **présent** (posé le 02/01/2027) | [الگو:کتاب ذخیره‌شده](https://fa.wikibooks.org/wiki/%D8%A7%D9%84%DA%AF%D9%88:%DA%A9%D8%AA%D8%A7%D8%A8_%D8%B0%D8%AE%DB%8C%D8%B1%D9%87%E2%80%8C%D8%B4%D8%AF%D9%87) : **présent** (posé le 02/01/2027, version 136596) ; 14 pages ; non protégé | [الگو:نسخه چاپی](https://fa.wikibooks.org/wiki/%D8%A7%D9%84%DA%AF%D9%88:%D9%86%D8%B3%D8%AE%D9%87_%DA%86%D8%A7%D9%BE%DB%8C) : absent ; 11 pages ; non protégé |
| tchèque (cs) | [Šablona:Uložená kniha](https://cs.wikipedia.org/wiki/%C5%A0ablona:Ulo%C5%BEen%C3%A1_kniha) : **présent** (posé le 02/01/2027) | aucun modèle trouvé | aucun modèle trouvé |
| indonésien (id) | [Templat:Buku tersimpan](https://id.wikipedia.org/wiki/Templat:Buku_tersimpan) : **présent** (posé le 02/01/2027) | [Templat:Buku tersimpan](https://id.wikibooks.org/wiki/Templat:Buku_tersimpan) : **présent** (posé le 02/01/2027, version 124084) ; 14 pages ; non protégé | [Templat:Print version](https://id.wikibooks.org/wiki/Templat:Print_version) : absent ; 3 pages ; non protégé |
| hongrois (hu) | [Sablon:Elmentett könyv](https://hu.wikipedia.org/wiki/Sablon:Elmentett_k%C3%B6nyv) : **présent** (posé le 02/01/2027) | [Sablon:Elmentett könyv](https://hu.wikibooks.org/wiki/Sablon:Elmentett_k%C3%B6nyv) : absent ; 7 pages ; non protégé | aucun modèle trouvé |
| russe (ru) | [Шаблон:Сохранённая книга](https://ru.wikipedia.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%A1%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%91%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0) : absent ; modèle protégé, demande publiée en page de discussion le 02/01/2027 | [Шаблон:Сохранённая книга](https://ru.wikibooks.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%A1%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%91%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0) : absent ; 34 pages ; non protégé ; lien PDF mort | aucun modèle trouvé |
| ukrainien (uk) | [Шаблон:Збережена книга](https://uk.wikipedia.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%97%D0%B1%D0%B5%D1%80%D0%B5%D0%B6%D0%B5%D0%BD%D0%B0_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0) : **présent** (posé le 02/01/2027) | aucun modèle trouvé | aucun modèle trouvé |
| vietnamien (vi) | [Bản mẫu:Sách đã lưu](https://vi.wikipedia.org/wiki/B%E1%BA%A3n_m%E1%BA%ABu:S%C3%A1ch_%C4%91%C3%A3_l%C6%B0u) : **présent** (posé le 02/01/2027) | [Bản mẫu:Sách đã lưu](https://vi.wikibooks.org/wiki/B%E1%BA%A3n_m%E1%BA%ABu:S%C3%A1ch_%C4%91%C3%A3_l%C6%B0u) : absent ; 7 pages ; non protégé ; lien PDF mort | [Bản mẫu:Phiên bản in](https://vi.wikibooks.org/wiki/B%E1%BA%A3n_m%E1%BA%ABu:Phi%C3%AAn_b%E1%BA%A3n_in) : absent ; 11 pages ; non protégé |
| turc (tr) | [Şablon:Kaydedilmiş kitap](https://tr.wikipedia.org/wiki/%C5%9Eablon:Kaydedilmi%C5%9F_kitap) : **présent** (posé le 02/01/2027) | [Şablon:Kaydedilmiş kitap](https://tr.wikibooks.org/wiki/%C5%9Eablon:Kaydedilmi%C5%9F_kitap) : absent ; 8 pages ; non protégé ; lien PDF mort | [Şablon:Yazdırılabilir sürüm](https://tr.wikibooks.org/wiki/%C5%9Eablon:Yazd%C4%B1r%C4%B1labilir_s%C3%BCr%C3%BCm) : absent ; 10 pages ; non protégé |
| polonais (pl) | [Szablon:Zapisane książki](https://pl.wikipedia.org/wiki/Szablon:Zapisane_ksi%C4%85%C5%BCki) : **présent** (posé le 02/01/2027) | [Szablon:Zapisane książki](https://pl.wikibooks.org/wiki/Szablon:Zapisane_ksi%C4%85%C5%BCki) : **présent** (posé le 02/01/2027, version 562766) ; 114 pages ; non protégé | [Szablon:Wersja do druku](https://pl.wikibooks.org/wiki/Szablon:Wersja_do_druku) : absent ; 40 pages ; non protégé |

### Ce qui en ressort

- **Wikipédia** : lien présent en français, anglais, espagnol, coréen, japonais, néerlandais, tchèque, hongrois, polonais, turc, ukrainien, vietnamien, indonésien, arabe et persan ; abandonné en italien et en allemand ; demandé en portugais et en russe ; sans objet en chinois (pas de page de livre).
- **Wikilivres** : lien présent dans les compilations en français, portugais, polonais, néerlandais, espagnol, persan et indonésien (les six derniers posés le 02/01/2027 ; en portugais, relecture possible avant affichage). Parmi les modèles de version imprimable, seul le français le porte (posé le 02/01/2027, à surveiller : JackPotte avait refusé le même ajout en anglais).
- **Compilations, par nombre de pages** : portugais (plus de 500), allemand (320), polonais (114), italien (90), néerlandais (55), russe (34), espagnol (29). Les autres ont moins de 15 pages.
- **Anglais** : Template:Saved book de Wikilivres n'est inclus dans aucune page : y poser le lien ne servirait à rien. Le modèle utile est Template:Print version (plus de 500 pages), réservé aux administrateurs ; JackPotte s'y est opposé le 06/12/2026.
- **Allemand** : le modèle des compilations cite déjà mediawiki2latex ; proposer Wikipedia2Book à côté, sans le remplacer.
- **Arabe et hongrois** : le bandeau des compilations n'a aucun lien d'action.
- **Publications du 02/01/2027** : modèle modifié directement sur nl, cs, hu, pl, tr, uk, vi, id, ar et fa.wikipedia. Sur hu, pl, tr, uk et ar, la modification peut attendre une relecture avant d'être visible des lecteurs. Demandes publiées en page de discussion pour pt ([version 74008658](https://pt.wikipedia.org/w/index.php?oldid=74008658)) et ru ([version 156985361](https://ru.wikipedia.org/w/index.php?oldid=156985361)), dont le modèle est protégé. Surveiller les annulations et les réponses jusqu'au 09/01/2027.
- **hu.wikipedia** : le lien PDF y avait été retiré volontairement en 2025 et [textes-liens-wikis.md](textes-liens-wikis.md) conseillait de demander avant ; le modèle a été modifié directement.
- **PDF vérifiés le 02/01/2027** sur un vrai livre de cs, hu, pl, tr, uk, vi, id et ar (et de nl) : tous obtenus. Persan non essayé.
- **Wikilivres en arabe** : Wikipedia2Book refuse (422) la plupart des compilations essayées (1 acceptée sur 9) ; y poser le lien ne servirait guère tant que ce n'est pas compris.
- **Défaut de l'outil** : une compilation de quelques articles est refusée si elle se termine par une ligne de catégorie, comptée comme un lien hors liste (`is_book_listing`, constaté sur ru.wikibooks).

## Autres pages où Wikipedia2Book est cité

« m2l » et « w2b » : nombre de fois où « mediawiki2latex » et « wikipedia2book » figurent dans le wikitexte, adresses comprises. Relevé du 17/11/2026 mis à jour le 01/01/2027 ; ne sont pas retenus les fichiers, les archives de discussions, les bulletins Tech/News, les pages « Livres » d'utilisateurs et les `common.js` personnels. La recherche n'a pas été refaite depuis le 17/11/2026.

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

## À faire

1. fr.wikipedia : relancer la demande sur les deux messages système et le gadget.
2. de.wikibooks : proposer le paragraphe exact pour Hilfe:Sammlungen et demander l'installation du gadget.
3. en.wikipedia : signaler le conflit d'intérêts sur Wikipedia talk:Books.
4. Revoir vers le 08/01/2027 les modèles modifiés le 31/12/2026 (en, es, ko, ja).
5. meta : relancer la brève de Tech/News mi-janvier 2027.
6. Revoir vers le 09/01/2027 les modèles modifiés et les demandes publiées le 02/01/2027.
7. Wikilivres : compilations en russe (aperçu du lien à mettre au point) et en arabe (livres refusés par l'outil) ; versions imprimables des autres langues, après la réaction sur le modèle français.

Chaque publication demande l'accord de l'utilisateur.

## Avant toute modification

- **Conflit d'intérêts** : en tant qu'auteur de l'outil, le dire dans le résumé de modification ou sur la page de discussion ; pour une page d'aide très suivie, proposer d'abord le texte en page de discussion et laisser un autre contributeur l'intégrer.
- **Ton neutre** : présenter Wikipedia2Book comme une option parmi d'autres (mediawiki2latex, WS Export, Special:DownloadAsPdf), sans comparaison avantageuse ; renvoyer vers https://wikipedia2book.toolforge.org/ et sa documentation https://gmoulard.github.io/wikipedia2book/.
- **Pages `MediaWiki:`** (gadgets, `Common.js`, messages système) : seuls les administrateurs d'interface peuvent les modifier ; passer par une demande de modification (`{{Edit request}}` ou équivalent local) après accord de la communauté (Bistro / Village pump / Rundschau).
- **Rythme** : un ou deux wikis par jour, relecture du modèle juste avant ; marche à suivre complète dans la fiche des projets frères.

## Limites

- « Aucun modèle trouvé » : ni le titre relié à Wikidata, ni celui de Wikipédia, ni le titre anglais n'existent sur ce wiki. Un modèle sous un autre nom reste possible.
- Le compte des pages s'arrête à 500.
- Non lus : les Wikilivres en bengali, catalan, finnois, hindi, singhalais et suédois, qui ont un modèle de compilation mais ne sont pas des langues de l'interface.
- Le relevé du 01/01/2027 n'a suivi aucun lien jusqu'au PDF ; seuls ceux cités plus haut l'ont été depuis.
