# Note technique : lien Wikipedia2Book dans les modèles de livre des wikis

Relevé du 01/01/2027, lu par l'API des wikis, pour les 20 langues de l'interface. Rien n'a été modifié sur les wikis pour ce relevé. Détail et suite : lot LOT-65 du [TODO](TODO.md), fiche du [relevé](item/TODO-1jan27-17h08-851.md), fiche des [projets frères](item/TODO-1jan27-17h08-460.md).

## De quoi il s'agit

Sur chaque page de livre enregistré, un modèle affiche un bandeau. Là où le lien est posé, ce bandeau propose deux actions sur le livre affiché :

- télécharger son PDF : `https://wikipedia2book.toolforge.org/api/pdf/from-source?source=<adresse de la page>&language=<langue>` ;
- l'ouvrir dans l'application : `https://wikipedia2book.toolforge.org/?source=<adresse de la page>`.

Sur Wikilivres (Wikibooks), deux modèles sont concernés : celui des compilations (l'équivalent des livres enregistrés de Wikipédia) et celui des versions imprimables, propre à Wikilivres.

## Tableau par langue

« Pages » : pages qui incluent le modèle. « Lien PDF mort » : le modèle mène encore à `render_collection`, l'ancien service PDF, arrêté.

| Langue | Wikipédia, livre enregistré | Wikilivres, compilation | Wikilivres, version imprimable |
|---|---|---|---|
| français (fr) | [Modèle:Livre sauvegardé](https://fr.wikipedia.org/wiki/Mod%C3%A8le:Livre_sauvegard%C3%A9) : **présent** | [Modèle:Compilation](https://fr.wikibooks.org/wiki/Mod%C3%A8le:Compilation) : **présent** ; 154 pages ; non protégé | [Modèle:Version imprimable](https://fr.wikibooks.org/wiki/Mod%C3%A8le:Version_imprimable) : absent ; 182 pages ; non protégé |
| anglais (en) | [Template:Saved book](https://en.wikipedia.org/wiki/Template:Saved_book) : **présent** | [Template:Saved book](https://en.wikibooks.org/wiki/Template:Saved_book) : absent ; 0 pages ; protégé (`autoconfirmed`) ; lien PDF mort | [Template:Print version](https://en.wikibooks.org/wiki/Template:Print_version) : absent ; plus de 500 pages ; protégé (`sysop`) |
| espagnol (es) | [Plantilla:Libro guardado](https://es.wikipedia.org/wiki/Plantilla:Libro_guardado) : **présent** | [Plantilla:Colecciones](https://es.wikibooks.org/wiki/Plantilla:Colecciones) : absent ; 29 pages ; non protégé ; lien PDF mort | [Plantilla:Versión imprimible](https://es.wikibooks.org/wiki/Plantilla:Versi%C3%B3n_imprimible) : absent ; 8 pages ; non protégé |
| italien (it) | [Template:Libro salvato](https://it.wikipedia.org/wiki/Template:Libro_salvato) : absent | [Template:Raccolta salvata](https://it.wikibooks.org/wiki/Template:Raccolta_salvata) : absent ; 90 pages ; non protégé ; lien PDF mort | [Template:Versione stampabile](https://it.wikibooks.org/wiki/Template:Versione_stampabile) : absent ; 14 pages ; non protégé |
| allemand (de) | [Vorlage:Gespeichertes Buch](https://de.wikipedia.org/wiki/Vorlage:Gespeichertes_Buch) : absent | [Vorlage:Gespeicherte Sammlung](https://de.wikibooks.org/wiki/Vorlage:Gespeicherte_Sammlung) : absent ; 320 pages ; non protégé | [Vorlage:Druckversion](https://de.wikibooks.org/wiki/Vorlage:Druckversion) : absent ; 124 pages ; non protégé |
| chinois (zh) | aucun modèle | aucun modèle trouvé | [Template:Print version](https://zh.wikibooks.org/wiki/Template:Print_version) : absent ; 9 pages ; non protégé |
| portugais (pt) | [Predefinição:Livro gravado](https://pt.wikipedia.org/wiki/Predefini%C3%A7%C3%A3o:Livro_gravado) : absent | [Predefinição:Livro gravado](https://pt.wikibooks.org/wiki/Predefini%C3%A7%C3%A3o:Livro_gravado) : absent ; plus de 500 pages ; non protégé ; lien PDF mort | aucun modèle trouvé |
| japonais (ja) | [Template:保存済みブック](https://ja.wikipedia.org/wiki/Template:%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%83%96%E3%83%83%E3%82%AF) : **présent** | [テンプレート:保存済みブック](https://ja.wikibooks.org/wiki/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88:%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%83%96%E3%83%83%E3%82%AF) : absent ; 7 pages ; non protégé ; lien PDF mort | aucun modèle trouvé |
| coréen (ko) | [틀:책 완성본](https://ko.wikipedia.org/wiki/%ED%8B%80:%EC%B1%85_%EC%99%84%EC%84%B1%EB%B3%B8) : **présent** | aucun modèle trouvé | aucun modèle trouvé |
| néerlandais (nl) | [Sjabloon:Hoofding opgeslagen boek](https://nl.wikipedia.org/wiki/Sjabloon:Hoofding_opgeslagen_boek) : absent | [Sjabloon:Opgeslagen collectie](https://nl.wikibooks.org/wiki/Sjabloon:Opgeslagen_collectie) : absent ; 55 pages ; non protégé ; lien PDF mort | aucun modèle trouvé |
| arabe (ar) | [قالب:كتاب محفوظ](https://ar.wikipedia.org/wiki/%D9%82%D8%A7%D9%84%D8%A8:%D9%83%D8%AA%D8%A7%D8%A8_%D9%85%D8%AD%D9%81%D9%88%D8%B8) : absent | [قالب:كتاب محفوظ](https://ar.wikibooks.org/wiki/%D9%82%D8%A7%D9%84%D8%A8:%D9%83%D8%AA%D8%A7%D8%A8_%D9%85%D8%AD%D9%81%D9%88%D8%B8) : absent ; 12 pages ; non protégé | [قالب:نسخة للطباعة](https://ar.wikibooks.org/wiki/%D9%82%D8%A7%D9%84%D8%A8:%D9%86%D8%B3%D8%AE%D8%A9_%D9%84%D9%84%D8%B7%D8%A8%D8%A7%D8%B9%D8%A9) : absent ; 7 pages ; non protégé |
| persan (fa) | [الگو:کتاب ذخیره‌شده](https://fa.wikipedia.org/wiki/%D8%A7%D9%84%DA%AF%D9%88:%DA%A9%D8%AA%D8%A7%D8%A8_%D8%B0%D8%AE%DB%8C%D8%B1%D9%87%E2%80%8C%D8%B4%D8%AF%D9%87) : absent | [الگو:کتاب ذخیره‌شده](https://fa.wikibooks.org/wiki/%D8%A7%D9%84%DA%AF%D9%88:%DA%A9%D8%AA%D8%A7%D8%A8_%D8%B0%D8%AE%DB%8C%D8%B1%D9%87%E2%80%8C%D8%B4%D8%AF%D9%87) : absent ; 14 pages ; non protégé ; lien PDF mort | [الگو:نسخه چاپی](https://fa.wikibooks.org/wiki/%D8%A7%D9%84%DA%AF%D9%88:%D9%86%D8%B3%D8%AE%D9%87_%DA%86%D8%A7%D9%BE%DB%8C) : absent ; 11 pages ; non protégé |
| tchèque (cs) | [Šablona:Uložená kniha](https://cs.wikipedia.org/wiki/%C5%A0ablona:Ulo%C5%BEen%C3%A1_kniha) : absent | aucun modèle trouvé | aucun modèle trouvé |
| indonésien (id) | [Templat:Buku tersimpan](https://id.wikipedia.org/wiki/Templat:Buku_tersimpan) : absent | [Templat:Buku tersimpan](https://id.wikibooks.org/wiki/Templat:Buku_tersimpan) : absent ; 14 pages ; non protégé ; lien PDF mort | [Templat:Print version](https://id.wikibooks.org/wiki/Templat:Print_version) : absent ; 3 pages ; non protégé |
| hongrois (hu) | [Sablon:Elmentett könyv](https://hu.wikipedia.org/wiki/Sablon:Elmentett_k%C3%B6nyv) : absent | [Sablon:Elmentett könyv](https://hu.wikibooks.org/wiki/Sablon:Elmentett_k%C3%B6nyv) : absent ; 7 pages ; non protégé | aucun modèle trouvé |
| russe (ru) | [Шаблон:Сохранённая книга](https://ru.wikipedia.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%A1%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%91%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0) : absent | [Шаблон:Сохранённая книга](https://ru.wikibooks.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%A1%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%91%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0) : absent ; 34 pages ; non protégé ; lien PDF mort | aucun modèle trouvé |
| ukrainien (uk) | [Шаблон:Збережена книга](https://uk.wikipedia.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%97%D0%B1%D0%B5%D1%80%D0%B5%D0%B6%D0%B5%D0%BD%D0%B0_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0) : absent | aucun modèle trouvé | aucun modèle trouvé |
| vietnamien (vi) | [Bản mẫu:Sách đã lưu](https://vi.wikipedia.org/wiki/B%E1%BA%A3n_m%E1%BA%ABu:S%C3%A1ch_%C4%91%C3%A3_l%C6%B0u) : absent | [Bản mẫu:Sách đã lưu](https://vi.wikibooks.org/wiki/B%E1%BA%A3n_m%E1%BA%ABu:S%C3%A1ch_%C4%91%C3%A3_l%C6%B0u) : absent ; 7 pages ; non protégé ; lien PDF mort | [Bản mẫu:Phiên bản in](https://vi.wikibooks.org/wiki/B%E1%BA%A3n_m%E1%BA%ABu:Phi%C3%AAn_b%E1%BA%A3n_in) : absent ; 11 pages ; non protégé |
| turc (tr) | [Şablon:Kaydedilmiş kitap](https://tr.wikipedia.org/wiki/%C5%9Eablon:Kaydedilmi%C5%9F_kitap) : absent | [Şablon:Kaydedilmiş kitap](https://tr.wikibooks.org/wiki/%C5%9Eablon:Kaydedilmi%C5%9F_kitap) : absent ; 8 pages ; non protégé ; lien PDF mort | [Şablon:Yazdırılabilir sürüm](https://tr.wikibooks.org/wiki/%C5%9Eablon:Yazd%C4%B1r%C4%B1labilir_s%C3%BCr%C3%BCm) : absent ; 10 pages ; non protégé |
| polonais (pl) | [Szablon:Zapisane książki](https://pl.wikipedia.org/wiki/Szablon:Zapisane_ksi%C4%85%C5%BCki) : absent | [Szablon:Zapisane książki](https://pl.wikibooks.org/wiki/Szablon:Zapisane_ksi%C4%85%C5%BCki) : absent ; 114 pages ; non protégé ; lien PDF mort | [Szablon:Wersja do druku](https://pl.wikibooks.org/wiki/Szablon:Wersja_do_druku) : absent ; 40 pages ; non protégé |

## Ce qui en ressort

- **Wikipédia** : lien présent en français, anglais, espagnol, coréen et japonais ; absent dans 14 langues ; sans objet en chinois (pas de page de livre).
- **Wikilivres** : lien présent seulement en français, dans Modèle:Compilation. Aucun modèle de version imprimable ne le porte.
- **Compilations, par nombre de pages** : portugais (plus de 500), allemand (320), polonais (114), italien (90), néerlandais (55), russe (34), espagnol (29). Les autres ont moins de 15 pages.
- **Anglais** : Template:Saved book de Wikilivres n'est inclus dans aucune page : y poser le lien ne servirait à rien. Le modèle utile est Template:Print version (plus de 500 pages), réservé aux administrateurs ; JackPotte s'y est opposé le 06/12/2026.
- **Allemand** : le modèle des compilations cite déjà mediawiki2latex ; proposer Wikipedia2Book à côté, sans le remplacer.
- **Arabe et hongrois** : le bandeau des compilations n'a aucun lien d'action.

## Limites

- « Aucun modèle trouvé » : ni le titre relié à Wikidata, ni celui de Wikipédia, ni le titre anglais n'existent sur ce wiki. Un modèle sous un autre nom reste possible.
- Le compte des pages s'arrête à 500.
- Non lus : les Wikilivres en bengali, catalan, finnois, hindi, singhalais et suédois, qui ont un modèle de compilation mais ne sont pas des langues de l'interface.
- Les liens n'ont pas été suivis jusqu'au PDF.

## Avant de poser un lien

Accord de l'utilisateur wiki par wiki, conflit d'intérêts signalé, un ou deux wikis par jour, relecture du modèle juste avant. Marche à suivre complète dans la fiche des projets frères. Messages, modifications avant/après et ordre conseillé pour les 14 Wikipédias sans lien : [textes prêts à publier](textes-liens-wikis.md).
