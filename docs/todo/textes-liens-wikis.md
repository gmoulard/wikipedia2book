# Textes prêts à publier : lien Wikipedia2Book dans les modèles de livre

<!-- {% raw %} -->

Préparé le 02/01/2027 pour le lot LOT-65 du [TODO](TODO.md), à partir de l'état des modèles lu le même jour par l'API. **Dépassé en partie** : le 02/01/2027, l'utilisateur a fait modifier directement les modèles non protégés et publier les demandes pt et ru ; ne rien reposter sans lire l'état dans la note technique. Les constats par langue sont dans la [note technique](note-technique-liens-wikis.md).

## Mode d'emploi

1. Ouvrir la page de discussion du wiki, coller le titre et le message, regarder l'aperçu, publier. Le code proposé est déjà dans le message.
2. Attendre une réponse. Accord, ou silence de deux semaines là où c'est indiqué : ouvrir le modèle, remplacer le passage, prévisualiser, coller le résumé et enregistrer.
3. Vérifier les deux liens sur le livre d'essai, puis noter le diff dans la fiche de l'action.
4. En cas d'annulation ou de refus : ne pas remettre le lien, répondre poliment et clore.

Juste avant de publier, vérifier que le passage « Chercher » est toujours dans le modèle : il a pu changer depuis.

## Ne pas solliciter tous les wikis à la fois

Quatorze demandes du même auteur en quelques jours passeraient pour du démarchage. Ordre conseillé : une vague de deux ou trois wikis, un seul par jour, puis attendre environ deux semaines avant la suivante. Les premières vagues vont aux wikis où le lien est mort ou l'accueil déjà bon ; leurs réponses serviront d'appui ensuite.

- **Demandes délicates, en dernier** : it et de, où des administrateurs ont déjà refusé une mention voisine.
- **Demander sans modifier soi-même** : it, de, hu (lien PDF retiré volontairement en 2025) et ru (liens PDF mis en commentaire volontairement).
- **Objection possible partout** : Izno, sur en.wikipedia, a refusé le 25/12/2026 une mention dans un message système, car Toolforge n'a pas la même politique de confidentialité que les wikis. Répondre que l'outil n'a ni compte ni traceur, et accepter un refus.
- **Traduction** : ces textes n'ont pas été relus par une personne qui parle la langue ; les messages le disent.

## Contrôles faits

- Le passage « Chercher » a été trouvé une seule fois dans chaque modèle le 02/01/2027.
- Le modèle modifié a été rendu par chaque wiki sur son livre d'essai, sans rien enregistrer (`action=parse` avec `templatesandboxtext`) : les liens mènent au bon livre, avec la bonne langue.
- L'outil a lu les 14 livres d'essai et le lien direct a donné un PDF pour 14 d'entre eux (de, it, ru, tr, hu, uk, pl, vi, fa, ar, pt, nl, cs, id).
- Les pages de discussion générales citées existent. Celles des modèles n'existent pas encore, sauf en allemand, en portugais et en turc : le message créera la page, sans doute peu suivie.

Le nombre de pages facultatif de l'ancien lien PDF (it, pt, tr, uk, vi) n'est pas repris : il décrivait l'ancien PDF.

## État des wikis

| Vague | Wiki | Modèle | Protection | Dernière modification | Lien PDF actuel | Action |
|---|---|---|---|---|---|---|
| 1 | [nl.wikipedia](#nlwikipedia) | Sjabloon:Hoofding opgeslagen boek | aucune | 02/05/2024 ([version lue](https://nl.wikipedia.org/w/index.php?oldid=67470803)) | aucun | [TODO-1jan27-17:08-698](item/TODO-1jan27-17h08-698.md) |
| 1 | [cs.wikipedia](#cswikipedia) | Šablona:Uložená kniha | aucune | 06/01/2022 ([version lue](https://cs.wikipedia.org/w/index.php?oldid=20796267)) | mort (`render_collection`) | [TODO-1jan27-17:08-698](item/TODO-1jan27-17h08-698.md) |
| 1 | [id.wikipedia](#idwikipedia) | Templat:Buku tersimpan | aucune | 11/03/2022 ([version lue](https://id.wikipedia.org/w/index.php?oldid=20828328)) | mort (`render_collection`) | [TODO-1jan27-17:08-698](item/TODO-1jan27-17h08-698.md) |
| 2 | [tr.wikipedia](#trwikipedia) | Şablon:Kaydedilmiş kitap | aucune | 04/10/2025 ([version lue](https://tr.wikipedia.org/w/index.php?oldid=36119145)) | mort (`render_collection`) | [TODO-1jan27-17:08-395](item/TODO-1jan27-17h08-395.md) |
| 2 | [fa.wikipedia](#fawikipedia) | الگو:کتاب ذخیره‌شده | aucune | 16/03/2022 ([version lue](https://fa.wikipedia.org/w/index.php?oldid=34299040)) | mort (`render_collection`) | [TODO-1jan27-17:08-696](item/TODO-1jan27-17h08-696.md) |
| 2 | [vi.wikipedia](#viwikipedia) | Bản mẫu:Sách đã lưu | aucune | 01/09/2025 ([version lue](https://vi.wikipedia.org/w/index.php?oldid=73813458)) | mort (`render_collection`) | [TODO-1jan27-17:08-395](item/TODO-1jan27-17h08-395.md) |
| 3 | [pt.wikipedia](#ptwikipedia) | Predefinição:Livro gravado | `autoconfirmed` | 04/07/2022 ([version lue](https://pt.wikipedia.org/w/index.php?oldid=63928711)) | mort (`render_collection`) | [TODO-1jan27-17:08-698](item/TODO-1jan27-17h08-698.md) |
| 3 | [pl.wikipedia](#plwikipedia) | Szablon:Zapisane książki | aucune | 17/01/2015 ([version lue](https://pl.wikipedia.org/w/index.php?oldid=41543258)) | mort (`render_collection`) | [TODO-1jan27-17:08-395](item/TODO-1jan27-17h08-395.md) |
| 3 | [uk.wikipedia](#ukwikipedia) | Шаблон:Збережена книга | aucune | 22/06/2023 ([version lue](https://uk.wikipedia.org/w/index.php?oldid=39761209)) | mort (`render_collection`) | [TODO-1jan27-17:08-395](item/TODO-1jan27-17h08-395.md) |
| 4 | [ar.wikipedia](#arwikipedia) | قالب:كتاب محفوظ | aucune | 18/02/2023 ([version lue](https://ar.wikipedia.org/w/index.php?oldid=61222228)) | aucun | [TODO-1jan27-17:08-696](item/TODO-1jan27-17h08-696.md) |
| 4 | [ru.wikipedia](#ruwikipedia) | Шаблон:Сохранённая книга | `autoconfirmed` | 05/03/2025 ([version lue](https://ru.wikipedia.org/w/index.php?oldid=143839155)) | mis en commentaire | [TODO-1jan27-17:08-395](item/TODO-1jan27-17h08-395.md) |
| 4 | [hu.wikipedia](#huwikipedia) | Sablon:Elmentett könyv | aucune | 13/10/2026 ([version lue](https://hu.wikipedia.org/w/index.php?oldid=29429720)) | aucun | [TODO-1jan27-17:08-395](item/TODO-1jan27-17h08-395.md) |
| 5 | [it.wikipedia](#itwikipedia) | Template:Libro salvato | aucune | 25/07/2021 ([version lue](https://it.wikipedia.org/w/index.php?oldid=122113169)) | mort (`render_collection`) | [TODO-1jan27-17:08-198](item/TODO-1jan27-17h08-198.md) |
| 5 | [de.wikipedia](#dewikipedia) | Vorlage:Gespeichertes Buch | `editeditorprotected` | 28/05/2025 ([version lue](https://de.wikipedia.org/w/index.php?oldid=256423455)) | aucun | [TODO-1jan27-17:08-706](item/TODO-1jan27-17h08-706.md) |

## nl.wikipedia

Néerlandais, vague 1. Accueil favorable : MartinD et Bertux ont essayé l'outil avec succès (De kroeg, 13 et 14/11/2026) ; Bertux a aussi relevé la question du logo Wikipédia dans les PDF. Le modèle n'a pas de lien PDF : c'est un ajout, pas une réparation. La proposition du 10/12/2026 sur Overleg help:Boeken est sans réponse.

- **Page où écrire** : [Overleg sjabloon:Hoofding opgeslagen boek](https://nl.wikipedia.org/w/index.php?title=Overleg_sjabloon:Hoofding_opgeslagen_boek&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Sjabloon:Hoofding opgeslagen boek](https://nl.wikipedia.org/wiki/Sjabloon:Hoofding_opgeslagen_boek).
- **Sans réponse après deux semaines** : signaler la demande sur Wikipedia:De kroeg en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://nl.wikipedia.org/wiki/Gebruiker:Rogo20mw/Boeken/12d_kroatie>.

Titre de la section :

```
Link naar een pdf van het boek
```

Message :

```
Hallo. Dit sjabloon staat op elke opgeslagen boekpagina en biedt nu alleen "boek laden" aan. Wie het boek als pdf wil hebben, vindt hier geen weg meer, want [[Speciaal:Collectie]] maakt zelf geen pdf's meer.

Ik stel voor één zin toe te voegen, met twee koppelingen naar [[toolforge:wikipedia2book/|Wikipedia2Book]]: de ene geeft direct de pdf van het boek, de andere opent het boek in het hulpmiddel. Aan de rest van het sjabloon verandert niets.

'''Nu:'''
<syntaxhighlight lang="wikitext">
boek laden] uit het navigatieblok. Zie ook [[Help:Boeken]]
</syntaxhighlight>
'''Voorstel:'''
<syntaxhighlight lang="wikitext">
boek laden] uit het navigatieblok. Voor een pdf van het hele boek: [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=nl}} pdf downloaden] of [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} openen in Wikipedia2Book]. Zie ook [[Help:Boeken]]
</syntaxhighlight>

'''Belangenverstrengeling:''' ik ben de maker van Wikipedia2Book, een vrij hulpmiddel (AGPL) op Toolforge, zonder account en zonder tracking. Daarom vraag ik het eerst hier. MartinD en Bertux hebben het in november getest in [[Wikipedia:De kroeg/Archief/20261123|De kroeg]]. Een andere formulering of een afwijzing is natuurlijk ook goed. ''Automatisch vertaald bericht, excuses voor eventuele fouten.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://nl.wikipedia.org/w/index.php?title=Sjabloon:Hoofding_opgeslagen_boek&action=edit). Chercher :

```wikitext
boek laden] uit het navigatieblok. Zie ook [[Help:Boeken]]
```

Remplacer par :

```wikitext
boek laden] uit het navigatieblok. Voor een pdf van het hele boek: [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=nl}} pdf downloaden] of [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} openen in Wikipedia2Book]. Zie ook [[Help:Boeken]]
```

Résumé de modification :

```
Link toegevoegd naar een pdf van het boek (zie overleg). Belangenverstrengeling: ik ben de maker van Wikipedia2Book
```

## cs.wikipedia

Tchèque, vague 1. Cas le plus simple : lien mort, modèle court, aucune opposition. L'annonce du 12/12/2026 (Pod lípou, technika) est restée sans réponse.

- **Page où écrire** : [Diskuse k šabloně:Uložená kniha](https://cs.wikipedia.org/w/index.php?title=Diskuse_k_%C5%A1ablon%C4%9B:Ulo%C5%BEen%C3%A1_kniha&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Šablona:Uložená kniha](https://cs.wikipedia.org/wiki/%C5%A0ablona:Ulo%C5%BEen%C3%A1_kniha).
- **Sans réponse après deux semaines** : signaler la demande sur Wikipedie:Pod lípou (technika) en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://cs.wikipedia.org/wiki/Wikipedie:Knihy/Tramvaje_vyroben%C3%A9_smluvn%C3%AD_alianc%C3%AD_TW_Team>.

Titre de la section :

```
Nefunkční odkaz PDF
```

Message :

```
Dobrý den. Odkaz „PDF“ v této šabloně vede na <code>Special:Collection/render_collection</code>. Tato služba byla ukončena, takže odkaz na žádné stránce s knihou už PDF nevytvoří.

Navrhuji ho nahradit odkazem, který funguje: [[toolforge:wikipedia2book/|Wikipedia2Book]] sestaví PDF celé knihy z oficiálních PDF jednotlivých článků a přidá obálku, obsah a čísla stran. Druhý odkaz knihu v nástroji otevře, aby se dala před vytvořením PDF uspořádat. Odkaz „Nahrát knihu“ zůstává.

'''Nyní:'''
<syntaxhighlight lang="wikitext">
*[{{fullurl:Special:Collection/render_collection/|colltitle={{FULLPAGENAMEE}}&writer=rl}} PDF]
</syntaxhighlight>
'''Návrh:'''
<syntaxhighlight lang="wikitext">
*[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=cs}} Stáhnout PDF (Wikipedia2Book)]
*[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Otevřít ve Wikipedia2Book]
</syntaxhighlight>

'''Střet zájmů:''' jsem autorem nástroje Wikipedia2Book (svobodný software, AGPL, běží na Toolforge, bez účtu a bez sledování). Proto změnu nejdříve navrhuji zde; klidně ji upravte nebo odmítněte. ''Zpráva byla přeložena strojově, omlouvám se za případné chyby.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://cs.wikipedia.org/w/index.php?title=%C5%A0ablona:Ulo%C5%BEen%C3%A1_kniha&action=edit). Chercher :

```wikitext
*[{{fullurl:Special:Collection/render_collection/|colltitle={{FULLPAGENAMEE}}&writer=rl}} PDF]
```

Remplacer par :

```wikitext
*[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=cs}} Stáhnout PDF (Wikipedia2Book)]
*[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Otevřít ve Wikipedia2Book]
```

Résumé de modification :

```
Nefunkční odkaz PDF (render_collection) nahrazen funkčním, viz diskuse. Střet zájmů: jsem autorem nástroje Wikipedia2Book
```

## id.wikipedia

Indonésien, vague 1. Accueil ouvert : PinkDash a répondu « Okay, we'll consider about the tool! » au Warung Kopi le 13/12/2026. Le lien direct donne du A4 : le choix du format Letter passe par l'outil.

- **Page où écrire** : [Pembicaraan Templat:Buku tersimpan](https://id.wikipedia.org/w/index.php?title=Pembicaraan_Templat:Buku_tersimpan&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Templat:Buku tersimpan](https://id.wikipedia.org/wiki/Templat:Buku_tersimpan).
- **Sans réponse après deux semaines** : signaler la demande sur Wikipedia:Warung Kopi (Teknis) en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://id.wikipedia.org/wiki/Pengguna:Abenq/Buku/Uskup_Katolik>.

Titre de la section :

```
Pranala unduh PDF tidak berfungsi lagi
```

Message :

```
Halo. Pada templat ini, baris "Pilih format untuk diunduh" berisi dua pranala, "PDF (A4)" dan "PDF (Letter)". Keduanya menuju <code>bookcmd=render_collection</code>, layanan yang sudah dihentikan, sehingga tidak ada lagi PDF yang dihasilkan.

Saya mengusulkan menggantinya dengan dua pranala ke [[toolforge:wikipedia2book/|Wikipedia2Book]]: yang pertama langsung memberikan PDF buku (A4), yang kedua membuka buku di alat tersebut untuk mengatur urutan dan memilih ukuran kertas, termasuk Letter. Baris lain tidak berubah.

'''Sekarang:'''
<syntaxhighlight lang="wikitext">
<span class="plainlinks" title="Download a PDF version of this book, optimized for A4 paper (8.3 × 11.7 in, 210 × 297 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=a4}} PDF&nbsp;(A4)]</span>{{·}}<!--
--><span class="plainlinks" title="Download a PDF version of this book, optimized for Letter paper (8.5 × 11 in, 216 × 279 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=letter}} PDF&nbsp;(Letter)]</span>
</syntaxhighlight>
'''Usulan:'''
<syntaxhighlight lang="wikitext">
<span class="plainlinks" title="Unduh PDF buku ini, dibuat oleh Wikipedia2Book (sampul, daftar isi, nomor halaman); dapat memakan waktu satu menit.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=id}} PDF&nbsp;(Wikipedia2Book)]</span>{{·}}<!--
--><span class="plainlinks" title="Buka buku ini di Wikipedia2Book untuk menata ulang dan memilih ukuran kertas sebelum membuat PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Buka&nbsp;di&nbsp;Wikipedia2Book]</span>
</syntaxhighlight>

'''Konflik kepentingan:''' saya pembuat Wikipedia2Book (perangkat lunak bebas, AGPL, di Toolforge, tanpa akun dan tanpa pelacakan), jadi saya menanyakannya di sini dahulu. Terima kasih kepada PinkDash atas jawabannya di [[Wikipedia:Warung Kopi (Teknis)|Warung Kopi]]. Silakan ubah atau tolak usulan ini. ''Pesan ini diterjemahkan dengan mesin; mohon maaf atas kesalahan.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://id.wikipedia.org/w/index.php?title=Templat:Buku_tersimpan&action=edit). Chercher :

```wikitext
<span class="plainlinks" title="Download a PDF version of this book, optimized for A4 paper (8.3 × 11.7 in, 210 × 297 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=a4}} PDF&nbsp;(A4)]</span>{{·}}<!--
--><span class="plainlinks" title="Download a PDF version of this book, optimized for Letter paper (8.5 × 11 in, 216 × 279 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=letter}} PDF&nbsp;(Letter)]</span>
```

Remplacer par :

```wikitext
<span class="plainlinks" title="Unduh PDF buku ini, dibuat oleh Wikipedia2Book (sampul, daftar isi, nomor halaman); dapat memakan waktu satu menit.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=id}} PDF&nbsp;(Wikipedia2Book)]</span>{{·}}<!--
--><span class="plainlinks" title="Buka buku ini di Wikipedia2Book untuk menata ulang dan memilih ukuran kertas sebelum membuat PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Buka&nbsp;di&nbsp;Wikipedia2Book]</span>
```

Résumé de modification :

```
Mengganti pranala PDF yang mati (render_collection), lihat halaman pembicaraan. Konflik kepentingan: saya pembuat Wikipedia2Book
```

## tr.wikipedia

Turc, vague 2. Point d'appui : la page de discussion contient déjà la demande d'un contributeur, « İngilizce Vikipedi », qui souhaite un modèle comme celui d'en.wikipedia. Le message y renvoie. Annonce de novembre et proposition du 10/12/2026 sans réponse.

- **Page où écrire** : [Şablon tartışma:Kaydedilmiş kitap](https://tr.wikipedia.org/w/index.php?title=%C5%9Eablon_tart%C4%B1%C5%9Fma:Kaydedilmi%C5%9F_kitap&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Şablon:Kaydedilmiş kitap](https://tr.wikipedia.org/wiki/%C5%9Eablon:Kaydedilmi%C5%9F_kitap).
- **Sans réponse après deux semaines** : signaler la demande sur Vikipedi:Köy çeşmesi (teknik) en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://tr.wikipedia.org/wiki/Kullan%C4%B1c%C4%B1:Arturo_Ungaro/Kitaplar/Airport_A.%C5%9E.>.

Titre de la section :

```
Çalışmayan PDF bağlantısı
```

Message :

```
Merhaba. Bu şablondaki "PDF" bağlantısı <code>Special:Book/render_collection</code> adresine gidiyor. Bu hizmet kapatıldığı için bağlantı artık hiçbir kitap sayfasında PDF oluşturmuyor.

Yukarıdaki başlıkta şablonun İngilizce Vikipedi'deki gibi olması istenmişti. Oradaki [[:en:Template:Saved book]] şablonuna 31 Aralık 2026'da başka bir kullanıcı, benim isteğim üzerine çalışan bir PDF bağlantısı ekledi. Aynısını burada da öneriyorum: ilk bağlantı kitabın PDF'ini [[toolforge:wikipedia2book/|Wikipedia2Book]] ile oluşturur, ikincisi kitabı düzenlemek için araçta açar. Diğer bağlantılar değişmez.

'''Şu anki hâli:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}|writer=rl}} PDF{{#ifexpr: {{{pagine|0}}}>0|&nbsp;({{{pagine}}} pagine)}}] ]
</syntaxhighlight>
'''Öneri:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=tr}} PDF indir (Wikipedia2Book)] ]&nbsp;&nbsp;[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book'ta aç] ]
</syntaxhighlight>

'''Çıkar çatışması:''' Wikipedia2Book'un geliştiricisiyim (özgür yazılım, AGPL, Toolforge üzerinde, hesap ve izleme yok). Bu yüzden önce burada soruyorum; öneriyi değiştirebilir veya reddedebilirsiniz. ''Mesaj otomatik olarak çevrilmiştir, olası hatalar için özür dilerim.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://tr.wikipedia.org/w/index.php?title=%C5%9Eablon:Kaydedilmi%C5%9F_kitap&action=edit). Chercher :

```wikitext
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}|writer=rl}} PDF{{#ifexpr: {{{pagine|0}}}>0|&nbsp;({{{pagine}}} pagine)}}] ]
```

Remplacer par :

```wikitext
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=tr}} PDF indir (Wikipedia2Book)] ]&nbsp;&nbsp;[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book'ta aç] ]
```

Résumé de modification :

```
Çalışmayan PDF bağlantısı (render_collection) değiştirildi, bkz. tartışma. Çıkar çatışması: Wikipedia2Book'un geliştiricisiyim
```

## fa.wikipedia

Persan, vague 2. Accueil intéressé : WolfCapitan, en français, a demandé le persan puis suggéré des réglages de mise en page (قهوه‌خانه/فنی, 13/11/2026). Discussion archivée sans opposition. Le lien direct donne du A4. Affichage de droite à gauche contrôlé sur une copie locale du rendu.

- **Page où écrire** : [بحث الگو:کتاب ذخیره‌شده](https://fa.wikipedia.org/w/index.php?title=%D8%A8%D8%AD%D8%AB_%D8%A7%D9%84%DA%AF%D9%88:%DA%A9%D8%AA%D8%A7%D8%A8_%D8%B0%D8%AE%DB%8C%D8%B1%D9%87%E2%80%8C%D8%B4%D8%AF%D9%87&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [الگو:کتاب ذخیره‌شده](https://fa.wikipedia.org/wiki/%D8%A7%D9%84%DA%AF%D9%88:%DA%A9%D8%AA%D8%A7%D8%A8_%D8%B0%D8%AE%DB%8C%D8%B1%D9%87%E2%80%8C%D8%B4%D8%AF%D9%87).
- **Sans réponse après deux semaines** : signaler la demande sur ویکی‌پدیا:قهوه‌خانه/فنی en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://fa.wikipedia.org/wiki/%DA%A9%D8%A7%D8%B1%D8%A8%D8%B1:Ali_asghar_bayat/%DA%A9%D8%AA%D8%A7%D8%A8%E2%80%8C%D9%87%D8%A7/%D8%AC%D9%86%D8%B3%DB%8C%D8%AA>.

Titre de la section :

```
پیوندهای دریافت PDF کار نمی‌کنند
```

Message :

```
درود. در این الگو، دو پیوند «PDF (آ۴)» و «PDF (نامه)» به <code>bookcmd=render_collection</code> می‌روند. این سرویس متوقف شده است و این پیوندها دیگر PDF نمی‌سازند.

پیشنهاد می‌کنم به جای آن‌ها دو پیوند به [[toolforge:wikipedia2book/|Wikipedia2Book]] بیاید: اولی PDF کتاب را (آ۴) مستقیم می‌سازد و دومی کتاب را در ابزار باز می‌کند تا بتوان ترتیب مقاله‌ها و اندازهٔ کاغذ را پیش از ساخت PDF تغییر داد. ردیف‌های دیگر تغییری نمی‌کنند.

'''اکنون:'''
<syntaxhighlight lang="wikitext">
<span class="plainlinks" title="دانلود نسخه PDF, ساخته شده برای کاغذ A4 (8.3 × 11.7 in, 210 × 297 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=a4}} PDF&nbsp;(آ۴)]</span>{{·}}<!--
--><span class="plainlinks" title="دانلود نسخه PDF, ساخته شده برای کاغذ نامه (8.5 × 11 in, 216 × 279 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=letter}} PDF&nbsp;(نامه)]</span>
</syntaxhighlight>
'''پیشنهاد:'''
<syntaxhighlight lang="wikitext">
<span class="plainlinks" title="دریافت PDF این کتاب، ساختهٔ Wikipedia2Book (جلد، فهرست مطالب، شمارهٔ صفحه)؛ ممکن است یک دقیقه طول بکشد.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=fa}} PDF&nbsp;(Wikipedia2Book)]</span>{{·}}<!--
--><span class="plainlinks" title="باز کردن این کتاب در Wikipedia2Book برای تغییر ترتیب مقاله‌ها پیش از ساخت PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} باز&nbsp;کردن&nbsp;در&nbsp;Wikipedia2Book]</span>
</syntaxhighlight>

'''تعارض منافع:''' من سازندهٔ Wikipedia2Book هستم (نرم‌افزار آزاد، AGPL، روی Toolforge، بدون نیاز به حساب و بدون ردیابی)؛ به همین دلیل نخست اینجا می‌پرسم. رابط فارسی ابزار پس از پیشنهاد WolfCapitan در قهوه‌خانهٔ فنی افزوده شد. لطفاً پیشنهاد را آزادانه تغییر دهید یا رد کنید. ''این پیام به‌صورت خودکار ترجمه شده است؛ بابت اشتباهات احتمالی پوزش می‌خواهم.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://fa.wikipedia.org/w/index.php?title=%D8%A7%D9%84%DA%AF%D9%88:%DA%A9%D8%AA%D8%A7%D8%A8_%D8%B0%D8%AE%DB%8C%D8%B1%D9%87%E2%80%8C%D8%B4%D8%AF%D9%87&action=edit). Chercher :

```wikitext
<span class="plainlinks" title="دانلود نسخه PDF, ساخته شده برای کاغذ A4 (8.3 × 11.7 in, 210 × 297 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=a4}} PDF&nbsp;(آ۴)]</span>{{·}}<!--
--><span class="plainlinks" title="دانلود نسخه PDF, ساخته شده برای کاغذ نامه (8.5 × 11 in, 216 × 279 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rdf2latex&amp;papersize=letter}} PDF&nbsp;(نامه)]</span>
```

Remplacer par :

```wikitext
<span class="plainlinks" title="دریافت PDF این کتاب، ساختهٔ Wikipedia2Book (جلد، فهرست مطالب، شمارهٔ صفحه)؛ ممکن است یک دقیقه طول بکشد.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=fa}} PDF&nbsp;(Wikipedia2Book)]</span>{{·}}<!--
--><span class="plainlinks" title="باز کردن این کتاب در Wikipedia2Book برای تغییر ترتیب مقاله‌ها پیش از ساخت PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} باز&nbsp;کردن&nbsp;در&nbsp;Wikipedia2Book]</span>
```

Résumé de modification :

```
جایگزینی پیوندهای ازکارافتادهٔ PDF (render_collection)، بحث را ببینید. تعارض منافع: من سازندهٔ Wikipedia2Book هستم
```

## vi.wikipedia

Vietnamien, vague 2. Lien mort, aucune opposition ; les deux messages du 12/12/2026 sont sans réponse.

- **Page où écrire** : [Thảo luận Bản mẫu:Sách đã lưu](https://vi.wikipedia.org/w/index.php?title=Th%E1%BA%A3o_lu%E1%BA%ADn_B%E1%BA%A3n_m%E1%BA%ABu:S%C3%A1ch_%C4%91%C3%A3_l%C6%B0u&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Bản mẫu:Sách đã lưu](https://vi.wikipedia.org/wiki/B%E1%BA%A3n_m%E1%BA%ABu:S%C3%A1ch_%C4%91%C3%A3_l%C6%B0u).
- **Sans réponse après deux semaines** : signaler la demande sur Wikipedia:Thảo luận en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://vi.wikipedia.org/wiki/Th%C3%A0nh_vi%C3%AAn:Nguy%E1%BB%85n_Kim_V%E1%BB%B9/S%C3%A1ch/H%E1%BA%A1t_s%C6%A1_c%E1%BA%A5p>.

Titre de la section :

```
Liên kết PDF không còn hoạt động
```

Message :

```
Xin chào. Liên kết "PDF" trong bản mẫu này dẫn tới <code>Special:Book/render_collection</code>. Dịch vụ đó đã ngừng, nên liên kết không còn tạo được tệp PDF trên các trang sách.

Tôi đề nghị thay bằng hai liên kết tới [[toolforge:wikipedia2book/|Wikipedia2Book]]: một liên kết tải PDF của cả cuốn sách (ghép từ PDF chính thức của từng bài, có bìa, mục lục và số trang), một liên kết mở sách trong công cụ để sắp xếp lại trước. Các liên kết "tải sách", "đặt sách in" và "tủ sách" giữ nguyên.

'''Hiện tại:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}&writer=rl}} PDF{{#ifexpr: {{{seiten|0}}}>0|&nbsp;({{{pages}}} trang)}}] ]
</syntaxhighlight>
'''Đề nghị:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=vi}} tải PDF (Wikipedia2Book)] ]&#32;&#32;<!--
-->[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} mở trong Wikipedia2Book] ]
</syntaxhighlight>

'''Xung đột lợi ích:''' tôi là tác giả của Wikipedia2Book (phần mềm tự do, AGPL, chạy trên Toolforge, không cần tài khoản, không theo dõi), vì vậy tôi hỏi ý kiến tại đây trước. Xin cứ sửa hoặc từ chối đề nghị này. ''Tin nhắn này được dịch bằng máy, xin thứ lỗi nếu có sai sót.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://vi.wikipedia.org/w/index.php?title=B%E1%BA%A3n_m%E1%BA%ABu:S%C3%A1ch_%C4%91%C3%A3_l%C6%B0u&action=edit). Chercher :

```wikitext
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}&writer=rl}} PDF{{#ifexpr: {{{seiten|0}}}>0|&nbsp;({{{pages}}} trang)}}] ]
```

Remplacer par :

```wikitext
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=vi}} tải PDF (Wikipedia2Book)] ]&#32;&#32;<!--
-->[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} mở trong Wikipedia2Book] ]
```

Résumé de modification :

```
Thay liên kết PDF đã hỏng (render_collection), xem thảo luận. Xung đột lợi ích: tôi là tác giả của Wikipedia2Book
```

## pt.wikipedia

Portugais, vague 3. Modèle semi-protégé : un compte confirmé localement peut le modifier, mais la demande passe d'abord par la discussion. Page de discussion sans message depuis 2010 : prévoir de signaler la demande sur l'Esplanada. Proposition du 10/12/2026 sur Ajuda Discussão:Livros sans réponse.

- **Page où écrire** : [Predefinição Discussão:Livro gravado](https://pt.wikipedia.org/w/index.php?title=Predefini%C3%A7%C3%A3o_Discuss%C3%A3o:Livro_gravado&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Predefinição:Livro gravado](https://pt.wikipedia.org/wiki/Predefini%C3%A7%C3%A3o:Livro_gravado).
- **Sans réponse après deux semaines** : signaler la demande sur Wikipédia:Esplanada/geral en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://pt.wikipedia.org/wiki/Livro:Sistema_Internacional_de_Unidades>.

Titre de la section :

```
O link "Baixar PDF" não funciona mais
```

Message :

```
Olá. O link "Baixar PDF" desta predefinição usa <code>bookcmd=render_collection</code>, serviço que foi desativado. Em todas as páginas de livro, ele já não gera nenhum PDF.

Proponho manter o botão no mesmo lugar e trocar apenas o destino: o PDF passaria a ser feito pelo [[toolforge:wikipedia2book/|Wikipedia2Book]], a partir dos PDF oficiais dos artigos, com capa, índice e números de página. Um segundo link abre o livro na ferramenta para reorganizá-lo antes. "Abrir no Criador de Livros" e a versão impressa não mudam. O número de páginas opcional sai, porque se referia ao PDF antigo.

'''Atual:'''
<syntaxhighlight lang="wikitext">
<span class="plainlinks" title="Baixar uma versão deste livro no formato PDF, otimizada para o tamanho de papel A4 (8.3 × 11.7 in, 210 × 297 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rl}} Baixar PDF{{#ifexpr: {{{seiten|0}}}>0|&nbsp;({{{páginas}}} páginas)}}]</span>
</syntaxhighlight>
'''Proposta:'''
<syntaxhighlight lang="wikitext">
<span class="plainlinks" title="Baixar o PDF deste livro, criado pelo Wikipedia2Book (capa, índice, números de página); pode demorar um minuto.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=pt}} Baixar PDF]</span> com o <span class="plainlinks" title="Abrir este livro no Wikipedia2Book, ferramenta livre hospedada no Toolforge, para reorganizá-lo antes de criar o PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book]</span>
</syntaxhighlight>

'''Conflito de interesses:''' sou o autor do Wikipedia2Book (software livre, AGPL, no Toolforge, sem conta e sem rastreamento). Por isso peço a opinião de vocês antes de qualquer edição; fiquem à vontade para adaptar ou recusar. ''Mensagem traduzida automaticamente, desculpem os erros.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://pt.wikipedia.org/w/index.php?title=Predefini%C3%A7%C3%A3o:Livro_gravado&action=edit). Chercher :

```wikitext
<span class="plainlinks" title="Baixar uma versão deste livro no formato PDF, otimizada para o tamanho de papel A4 (8.3 × 11.7 in, 210 × 297 mm).">[{{fullurl:Special:Book|bookcmd=render_collection&amp;colltitle={{FULLPAGENAMEE}}&amp;writer=rl}} Baixar PDF{{#ifexpr: {{{seiten|0}}}>0|&nbsp;({{{páginas}}} páginas)}}]</span>
```

Remplacer par :

```wikitext
<span class="plainlinks" title="Baixar o PDF deste livro, criado pelo Wikipedia2Book (capa, índice, números de página); pode demorar um minuto.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=pt}} Baixar PDF]</span> com o <span class="plainlinks" title="Abrir este livro no Wikipedia2Book, ferramenta livre hospedada no Toolforge, para reorganizá-lo antes de criar o PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book]</span>
```

Résumé de modification :

```
Link PDF desativado (render_collection) substituído, ver discussão. Conflito de interesses: sou o autor do Wikipedia2Book
```

## pl.wikipedia

Polonais, vague 3. Modèle inchangé depuis 2015 et sans page de discussion : peu de chances d'une réponse sur place. Proposition du 10/12/2026 sur Dyskusja pomocy:Książki sans réponse.

- **Page où écrire** : [Dyskusja szablonu:Zapisane książki](https://pl.wikipedia.org/w/index.php?title=Dyskusja_szablonu:Zapisane_ksi%C4%85%C5%BCki&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Szablon:Zapisane książki](https://pl.wikipedia.org/wiki/Szablon:Zapisane_ksi%C4%85%C5%BCki).
- **Sans réponse après deux semaines** : signaler la demande sur Wikipedia:Kawiarenka/Kwestie techniczne en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://pl.wikipedia.org/wiki/Wikipedysta:Durski/Ksi%C4%85%C5%BCki/Pompeje>.

Titre de la section :

```
Niedziałający link PDF
```

Message :

```
Dzień dobry. Link „PDF” w tym szablonie prowadzi do <code>Specjalna:Książka/render_collection</code>. Ta usługa została wyłączona, więc link nie tworzy już pliku PDF.

Proponuję zastąpić go dwoma linkami do [[toolforge:wikipedia2book/|Wikipedia2Book]]: pierwszy tworzy PDF całej książki z oficjalnych plików PDF artykułów (z okładką, spisem treści i numerami stron), drugi otwiera książkę w narzędziu, aby najpierw ją uporządkować. „Załaduj w kolekcję” i „Pomoc” zostają bez zmian.

'''Obecnie:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:Specjalna:Książka/render_collection/|colltitle={{FULLPAGENAMEE}}|writer=rl}} PDF] ]
</syntaxhighlight>
'''Propozycja:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=pl}} PDF (Wikipedia2Book)] ] [ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Otwórz w Wikipedia2Book] ]
</syntaxhighlight>

'''Konflikt interesów:''' jestem autorem Wikipedia2Book (wolne oprogramowanie, AGPL, na Toolforge, bez konta i bez śledzenia), dlatego najpierw pytam tutaj. Proszę śmiało zmienić lub odrzucić tę propozycję. ''Wiadomość przetłumaczona automatycznie – przepraszam za ewentualne błędy.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://pl.wikipedia.org/w/index.php?title=Szablon:Zapisane_ksi%C4%85%C5%BCki&action=edit). Chercher :

```wikitext
[ [{{fullurl:Specjalna:Książka/render_collection/|colltitle={{FULLPAGENAMEE}}|writer=rl}} PDF] ]
```

Remplacer par :

```wikitext
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=pl}} PDF (Wikipedia2Book)] ] [ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Otwórz w Wikipedia2Book] ]
```

Résumé de modification :

```
Niedziałający link PDF (render_collection) zastąpiony, zob. dyskusja. Konflikt interesów: jestem autorem Wikipedia2Book
```

## uk.wikipedia

Ukrainien, vague 3. Peu de livres (141 pages) et page d'aide peu suivie : proposition du 10/12/2026 sans réponse. La ligne des liens est insécable (`nowrap`) : le texte proposé est court pour ne pas déborder.

- **Page où écrire** : [Обговорення шаблону:Збережена книга](https://uk.wikipedia.org/w/index.php?title=%D0%9E%D0%B1%D0%B3%D0%BE%D0%B2%D0%BE%D1%80%D0%B5%D0%BD%D0%BD%D1%8F_%D1%88%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%D1%83:%D0%97%D0%B1%D0%B5%D1%80%D0%B5%D0%B6%D0%B5%D0%BD%D0%B0_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Шаблон:Збережена книга](https://uk.wikipedia.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%97%D0%B1%D0%B5%D1%80%D0%B5%D0%B6%D0%B5%D0%BD%D0%B0_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0).
- **Sans réponse après deux semaines** : signaler la demande sur Вікіпедія:Кнайпа (технічні питання) en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://uk.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B8%D1%81%D1%82%D1%83%D0%B2%D0%B0%D1%87:Qypchak/%D0%9A%D0%BD%D0%B8%D0%B3%D0%B8/%D0%9B%D0%95%D0%9C%D0%9A%D0%86%D0%92%D0%A1%D0%AC%D0%9A%D0%86_%D0%A5%D0%A0%D0%90%D0%9C%D0%98>.

Titre de la section :

```
Посилання PDF не працює
```

Message :

```
Вітаю. Посилання «PDF» у цьому шаблоні веде на <code>Special:Book/render_collection</code>. Цю службу вимкнено, тож на сторінках книг воно більше не створює PDF.

Пропоную залишити кнопку на тому самому місці, але спрямувати її на [[toolforge:wikipedia2book/|Wikipedia2Book]]: інструмент збирає PDF книги з офіційних PDF статей, додаючи обкладинку, зміст і номери сторінок. Слово «Wikipedia2Book» відкриває книгу в інструменті, щоб спершу змінити порядок статей. Рядок навмисно короткий, бо він не переноситься.

'''Зараз:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}&writer=rl}} PDF{{#ifexpr: {{{seiten|0}}}>0|&nbsp;({{{pages}}} стр.)}}] ]
</syntaxhighlight>
'''Пропозиція:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=uk}} PDF] через [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book] ]
</syntaxhighlight>

'''Конфлікт інтересів:''' я автор Wikipedia2Book (вільне ПЗ, AGPL, працює на Toolforge, без облікового запису й стеження), тому спершу питаю тут. Можете змінити або відхилити пропозицію. ''Повідомлення перекладено автоматично, вибачте за можливі помилки.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://uk.wikipedia.org/w/index.php?title=%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%97%D0%B1%D0%B5%D1%80%D0%B5%D0%B6%D0%B5%D0%BD%D0%B0_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0&action=edit). Chercher :

```wikitext
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}&writer=rl}} PDF{{#ifexpr: {{{seiten|0}}}>0|&nbsp;({{{pages}}} стр.)}}] ]
```

Remplacer par :

```wikitext
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=uk}} PDF] через [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book] ]
```

Résumé de modification :

```
Непрацююче посилання PDF (render_collection) замінено, див. обговорення. Конфлікт інтересів: я автор Wikipedia2Book
```

## ar.wikipedia

Arabe, vague 4. Pas de lien mort à réparer : le modèle avertit déjà que le service est arrêté et cite MediaWiki2LaTeX. Demande d'ajout, moins prioritaire (93 pages). Proposition du 10/12/2026 sans réponse. Affichage de droite à gauche contrôlé sur une copie locale du rendu.

- **Page où écrire** : [نقاش القالب:كتاب محفوظ](https://ar.wikipedia.org/w/index.php?title=%D9%86%D9%82%D8%A7%D8%B4_%D8%A7%D9%84%D9%82%D8%A7%D9%84%D8%A8:%D9%83%D8%AA%D8%A7%D8%A8_%D9%85%D8%AD%D9%81%D9%88%D8%B8&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [قالب:كتاب محفوظ](https://ar.wikipedia.org/wiki/%D9%82%D8%A7%D9%84%D8%A8:%D9%83%D8%AA%D8%A7%D8%A8_%D9%85%D8%AD%D9%81%D9%88%D8%B8).
- **Sans réponse après deux semaines** : signaler la demande sur ويكيبيديا:الميدان/تقنية en une phrase avec un lien, ou faire soi-même la modification ci-dessous.
- **Livre d'essai** : <https://ar.wikipedia.org/wiki/%D9%88%D9%8A%D9%83%D9%8A%D8%A8%D9%8A%D8%AF%D9%8A%D8%A7:%D9%83%D8%AA%D8%A8/%D8%A7%D9%84%D9%85%D9%88%D8%B2>.

Titre de la section :

```
إضافة رابط لتنزيل الكتاب بصيغة PDF
```

Message :

```
مرحبًا. يذكر التنبيه في أعلى هذا القالب أن خدمة إنشاء PDF الداخلية سُحبت، ويقترح MediaWiki2LaTeX، لكن القالب لا يقدّم رابطًا مباشرًا لتنزيل الكتاب المعروض.

أقترح إضافة صف واحد قبل صف النسخة المطبوعة، فيه رابطان إلى [[toolforge:wikipedia2book/|Wikipedia2Book]]: الأول ينشئ ملف PDF للكتاب من ملفات PDF الرسمية للمقالات مع غلاف وفهرس وأرقام صفحات، والثاني يفتح الكتاب في الأداة لإعادة ترتيبه أولًا. يبقى التنبيه ورابط MediaWiki2LaTeX كما هما.

'''الحالي:'''
<syntaxhighlight lang="wikitext">
<tr style="text-align:center;vertical-align:middle;">
<td class=nowrap;>''اطلب نسخة مطبوعة من الكتاب من:''</td>
</syntaxhighlight>
'''المقترح:'''
<syntaxhighlight lang="wikitext">
<tr style="text-align:center;vertical-align:middle;">
<td class=nowrap;>''نزّل هذا الكتاب بصيغة PDF:''</td>
<td class=nowrap;><span style="font-size:larger"><span class="plainlinks" title="تنزيل ملف PDF لهذا الكتاب من إنشاء Wikipedia2Book (غلاف وفهرس وأرقام صفحات)؛ قد يستغرق ذلك دقيقة.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=ar}} Wikipedia2Book]</span> • <span class="plainlinks" title="فتح هذا الكتاب في Wikipedia2Book لإعادة ترتيبه قبل إنشاء ملف PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} تخصيص&nbsp;الكتاب]</span></span></td>
</tr>
<tr style="text-align:center;vertical-align:middle;">
<td class=nowrap;>''اطلب نسخة مطبوعة من الكتاب من:''</td>
</syntaxhighlight>

'''تضارب مصالح:''' أنا مطوّر Wikipedia2Book (برنامج حر برخصة AGPL على Toolforge، بلا حساب وبلا تتبع)، لذلك أسأل هنا أولًا. يمكنكم تعديل الاقتراح أو رفضه. ''هذه الرسالة مترجمة آليًا، أعتذر عن أي أخطاء.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://ar.wikipedia.org/w/index.php?title=%D9%82%D8%A7%D9%84%D8%A8:%D9%83%D8%AA%D8%A7%D8%A8_%D9%85%D8%AD%D9%81%D9%88%D8%B8&action=edit). Chercher :

```wikitext
<tr style="text-align:center;vertical-align:middle;">
<td class=nowrap;>''اطلب نسخة مطبوعة من الكتاب من:''</td>
```

Remplacer par :

```wikitext
<tr style="text-align:center;vertical-align:middle;">
<td class=nowrap;>''نزّل هذا الكتاب بصيغة PDF:''</td>
<td class=nowrap;><span style="font-size:larger"><span class="plainlinks" title="تنزيل ملف PDF لهذا الكتاب من إنشاء Wikipedia2Book (غلاف وفهرس وأرقام صفحات)؛ قد يستغرق ذلك دقيقة.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=ar}} Wikipedia2Book]</span> • <span class="plainlinks" title="فتح هذا الكتاب في Wikipedia2Book لإعادة ترتيبه قبل إنشاء ملف PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} تخصيص&nbsp;الكتاب]</span></span></td>
</tr>
<tr style="text-align:center;vertical-align:middle;">
<td class=nowrap;>''اطلب نسخة مطبوعة من الكتاب من:''</td>
```

Résumé de modification :

```
إضافة رابط لتنزيل الكتاب بصيغة PDF، انظر النقاش. تضارب مصالح: أنا مطوّر Wikipedia2Book
```

## ru.wikipedia

Russe, vague 4. Modèle semi-protégé, où les liens morts ont été volontairement mis en commentaire : demander, ne pas modifier soi-même. Proposition du 10/12/2026 sur Обсуждение Википедии:Книги sans réponse.

- **Page où écrire** : [Обсуждение шаблона:Сохранённая книга](https://ru.wikipedia.org/w/index.php?title=%D0%9E%D0%B1%D1%81%D1%83%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D1%88%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%D0%B0:%D0%A1%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%91%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Шаблон:Сохранённая книга](https://ru.wikipedia.org/wiki/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%A1%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%91%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0).
- **Sans réponse après deux semaines** : signaler la demande sur Википедия:Форум/Технический en une phrase avec un lien, sans modifier soi-même le modèle.
- **Livre d'essai** : <https://ru.wikipedia.org/wiki/%D0%A3%D1%87%D0%B0%D1%81%D1%82%D0%BD%D0%B8%D0%BA:Avas2000/%D0%9A%D0%BD%D0%B8%D0%B3%D0%B8/%D0%93%D0%BE%D1%80%D0%BE%D0%B4%D0%B0_%D0%A0%D0%BE%D1%81%D1%81%D0%B8%D0%B8._%D0%90%D0%BD%D0%B6%D0%B5%D1%80%D0%BE-%D0%A1%D1%83%D0%B4%D0%B6%D0%B5%D0%BD%D1%81%D0%BA_-_%D0%90%D1%80%D1%81%D0%BA>.

Titre de la section :

```
Рабочая ссылка на PDF книги
```

Message :

```
Здравствуйте. В этом шаблоне ссылки на скачивание PDF, ODT и ZIM закомментированы с пометкой «это не работает!»: служба <code>render_collection</code> отключена. Сейчас читатель книги может только открыть её в Book Creator.

Предлагаю добавить одну строку со ссылкой, которая работает: [[toolforge:wikipedia2book/|Wikipedia2Book]] собирает PDF книги из официальных PDF статей и добавляет обложку, оглавление и номера страниц. Закомментированный код я не трогаю.

'''Сейчас:'''
<syntaxhighlight lang="wikitext">
<big>{{nobr|1=[&nbsp;<span class="plainlinks" title="Открыть эту книгу используя
</syntaxhighlight>
'''Предложение''' (новая строка перед существующей):
<syntaxhighlight lang="wikitext">
<big>{{nobr|1=[&nbsp;<span class="plainlinks" title="Скачать PDF этой книги, созданный Wikipedia2Book (обложка, оглавление, номера страниц); это может занять минуту.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=ru}} Скачать PDF]</span> через <span class="plainlinks" title="Открыть эту книгу в Wikipedia2Book, свободном инструменте на Toolforge, чтобы изменить порядок статей перед созданием PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book]</span>&nbsp;]}}</big><br>
<big>{{nobr|1=[&nbsp;<span class="plainlinks" title="Открыть эту книгу используя
</syntaxhighlight>

'''Конфликт интересов:''' я автор Wikipedia2Book (свободная программа, AGPL, работает на Toolforge, без учётной записи и отслеживания), поэтому сам шаблон не правлю и спрашиваю здесь. Если внешний инструмент в этом шаблоне нежелателен, просто откажите. ''Сообщение переведено автоматически, извините за возможные ошибки.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://ru.wikipedia.org/w/index.php?title=%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD:%D0%A1%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%91%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BD%D0%B8%D0%B3%D0%B0&action=edit), seulement si un contributeur local le demande. Chercher :

```wikitext
<big>{{nobr|1=[&nbsp;<span class="plainlinks" title="Открыть эту книгу используя
```

Remplacer par :

```wikitext
<big>{{nobr|1=[&nbsp;<span class="plainlinks" title="Скачать PDF этой книги, созданный Wikipedia2Book (обложка, оглавление, номера страниц); это может занять минуту.">[{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=ru}} Скачать PDF]</span> через <span class="plainlinks" title="Открыть эту книгу в Wikipedia2Book, свободном инструменте на Toolforge, чтобы изменить порядок статей перед созданием PDF.">[{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book]</span>&nbsp;]}}</big><br>
<big>{{nobr|1=[&nbsp;<span class="plainlinks" title="Открыть эту книгу используя
```

Résumé de modification :

```
Добавлена рабочая ссылка на PDF книги, см. обсуждение. Конфликт интересов: я автор Wikipedia2Book
```

## hu.wikipedia

Hongrois, vague 4. Le lien PDF a été **retiré volontairement** par Rpi153 le 14/12/2025 (T150871) : lui répondre, ne pas remettre de lien sans son accord ou celui d'un autre contributeur. Ne pas mettre de logo : un filtre de hu.wikipedia refuse les images des comptes récents. Annonce du 12/12/2026 archivée sans réponse.

- **Page où écrire** : [Sablonvita:Elmentett könyv](https://hu.wikipedia.org/w/index.php?title=Sablonvita:Elmentett_k%C3%B6nyv&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Sablon:Elmentett könyv](https://hu.wikipedia.org/wiki/Sablon:Elmentett_k%C3%B6nyv).
- **Sans réponse après deux semaines** : signaler la demande sur Wikipédia:Kocsmafal (műszaki) en une phrase avec un lien, sans modifier soi-même le modèle.
- **Livre d'essai** : <https://hu.wikipedia.org/wiki/Szerkeszt%C5%91:Sndoor/K%C3%B6nyvek/A_marketing_k%C3%B6r%C3%BClvesz>.

Titre de la section :

```
Működő PDF-letöltés a könyvekhez
```

Message :

```
Szia {{ping|Rpi153}}! 2025 decemberében levetted erről a sablonról a PDF-letöltést, mert a könyvkészítő PDF-mentése 2017-ben megszűnt ([[phab:T150871]]). Ez jogos volt.

Azóta van egy működő megoldás: a [[toolforge:wikipedia2book/|Wikipedia2Book]] a szócikkek hivatalos PDF-jeiből állítja össze a könyvet, borítóval, tartalomjegyzékkel és oldalszámokkal. Mit szólnál két hivatkozáshoz a nyomtatott könyv megrendelése előtt? Az első letölti a PDF-et, a második megnyitja a könyvet az eszközben.

'''Jelenleg:'''
<syntaxhighlight lang="wikitext">
<big><span class="plainlinks" title="">[ [{{fullurl:Special:Book/order_collection/
</syntaxhighlight>
'''Javaslat''' (két új hivatkozás a meglévő sor előtt):
<syntaxhighlight lang="wikitext">
<big><span class="plainlinks" title="">[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=hu}} Letöltés PDF-ben (Wikipedia2Book)] ]&#32;&#32;</span></big><!--
--><big><span class="plainlinks" title="">[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Megnyitás a Wikipedia2Bookban] ]&#32;&#32;</span></big><!--
--><big><span class="plainlinks" title="">[ [{{fullurl:Special:Book/order_collection/
</syntaxhighlight>

'''Összeférhetetlenség:''' én vagyok a Wikipedia2Book fejlesztője (szabad szoftver, AGPL, a Toolforge-on fut, fiók és nyomkövetés nélkül), ezért nem szerkesztem magam a sablont. Nyugodtan módosítsd vagy utasítsd el. ''Gépi fordítás, elnézést a hibákért.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://hu.wikipedia.org/w/index.php?title=Sablon:Elmentett_k%C3%B6nyv&action=edit), seulement si un contributeur local le demande. Chercher :

```wikitext
<big><span class="plainlinks" title="">[ [{{fullurl:Special:Book/order_collection/
```

Remplacer par :

```wikitext
<big><span class="plainlinks" title="">[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=hu}} Letöltés PDF-ben (Wikipedia2Book)] ]&#32;&#32;</span></big><!--
--><big><span class="plainlinks" title="">[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Megnyitás a Wikipedia2Bookban] ]&#32;&#32;</span></big><!--
--><big><span class="plainlinks" title="">[ [{{fullurl:Special:Book/order_collection/
```

Résumé de modification :

```
Működő PDF-letöltés hozzáadása, lásd a vitalapot. Összeférhetetlenség: én vagyok a Wikipedia2Book fejlesztője
```

## it.wikipedia

Italien, vague 5. **Demande délicate.** valepert, administrateur, s'est opposé le 10/12/2026 aux messages système et juge Aiuto:Libri obsolète, puis a ajouté lui-même le lien dans Aiuto:Versione stampabile. Le message propose donc aussi le simple retrait du lien mort. Publier depuis CapitaineCanette, l'ancien compte étant bloqué, et ne pas modifier le modèle soi-même. Un refus clôt l'action.

- **Page où écrire** : [Discussioni template:Libro salvato](https://it.wikipedia.org/w/index.php?title=Discussioni_template:Libro_salvato&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Template:Libro salvato](https://it.wikipedia.org/wiki/Template:Libro_salvato).
- **Sans réponse après deux semaines** : signaler la demande sur Discussioni aiuto:Libri en une phrase avec un lien, sans modifier soi-même le modèle.
- **Livre d'essai** : <https://it.wikipedia.org/wiki/Wikipedia:Libri/Enti_Pubblici>.

Titre de la section :

```
Link PDF non più funzionante
```

Message :

```
Ciao. Il link «PDF» di questo template porta a <code>Special:Book/render_collection</code>, un servizio spento da anni: in tutte le pagine di libro non produce più nessun PDF.

Le possibilità mi sembrano due:
# '''togliere''' il link, se si preferisce non indicare strumenti esterni;
# '''sostituirlo''' con un link funzionante a [[toolforge:wikipedia2book/|Wikipedia2Book]] (già citato in [[Aiuto:Versione stampabile]]), con il codice qui sotto. Gli altri link restano invariati.

'''Adesso:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}|writer=rl}} PDF{{#ifexpr: {{{pagine|0}}}>0|&nbsp;({{{pagine}}} pagine)}}] ]
</syntaxhighlight>
'''Proposta 2:'''
<syntaxhighlight lang="wikitext">
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=it}} PDF con Wikipedia2Book] ]&nbsp;&nbsp;[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} apri in Wikipedia2Book] ]
</syntaxhighlight>

'''Conflitto di interessi:''' sono l'autore di Wikipedia2Book (software libero, AGPL, su Toolforge, senza account e senza tracciamento), perciò non modifico io il template. {{ping|Valepert}} ho tenuto conto della tua risposta di dicembre: qui non si tratta di messaggi di sistema, e anche la sola rimozione va bene. Scrivo con questa utenza perché la precedente (474D6F756C617264) è bloccata per nome utente inappropriato. ''Messaggio tradotto automaticamente, mi scuso per eventuali errori.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://it.wikipedia.org/w/index.php?title=Template:Libro_salvato&action=edit), seulement si un contributeur local le demande. Chercher :

```wikitext
[ [{{fullurl:Special:Book/render_collection/|colltitle={{FULLPAGENAMEE}}|writer=rl}} PDF{{#ifexpr: {{{pagine|0}}}>0|&nbsp;({{{pagine}}} pagine)}}] ]
```

Remplacer par :

```wikitext
[ [{{fullurl:toolforge:wikipedia2book/api/pdf/from-source|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}&language=it}} PDF con Wikipedia2Book] ]&nbsp;&nbsp;[ [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} apri in Wikipedia2Book] ]
```

Résumé de modification :

```
Sostituito il link PDF non funzionante (render_collection), vedi discussione. Conflitto di interessi: sono l'autore di Wikipedia2Book
```

## de.wikipedia

Allemand, vague 5. **Demande délicate.** DerHexer a refusé le 18/11/2026 qu'un seul outil soit cité ; PerfektesChaos a renvoyé les messages système vers Hilfe:Buchfunktion. Le message met donc les deux outils à égalité et propose un simple renvoi vers l'aide. Pas de bouton PDF direct, pour ne pas favoriser un outil : c'est moins que le lien français, mais c'est ce qui a une chance d'être accepté. Modèle protégé (« Sichter ») : ne pas le modifier soi-même. Un refus clôt l'action.

- **Page où écrire** : [Vorlage Diskussion:Gespeichertes Buch](https://de.wikipedia.org/w/index.php?title=Vorlage_Diskussion:Gespeichertes_Buch&action=edit&section=new) (le lien ouvre une nouvelle section).
- **Modèle visé** : [Vorlage:Gespeichertes Buch](https://de.wikipedia.org/wiki/Vorlage:Gespeichertes_Buch).
- **Sans réponse** : ne pas relancer ailleurs.
- **Livre d'essai** : <https://de.wikipedia.org/wiki/Wikipedia:B%C3%BCcher/Otto_Wagner>.

Titre de la section :

```
Hinweis auf PDF-Werkzeuge an Hilfe:Buchfunktion angleichen
```

Message :

```
Hallo {{ping|PerfektesChaos}}, der Kasten „Achtung“ in dieser Vorlage nennt als Alternative nur MediaWiki2LaTeX. [[Hilfe:Buchfunktion]] stellt inzwischen zwei Werkzeuge vor, und die Systemnachrichten verweisen seit November auf diese Hilfeseite.

Vorschlag: die Vorlage genauso halten, also beide Werkzeuge gleichrangig nennen und auf die Hilfeseite verweisen. Der Link zu Wikipedia2Book öffnet gleich das angezeigte Buch.

'''Bisher:'''
<syntaxhighlight lang="wikitext">
Eine quelloffene Alternative ist [https://mediawiki2latex.wmflabs.org/ MediaWiki2LaTeX].}}
</syntaxhighlight>
'''Vorschlag A''' (beide Werkzeuge):
<syntaxhighlight lang="wikitext">
Quelloffene Alternativen zum Erzeugen eines PDF sind [https://mediawiki2latex.wmflabs.org/ MediaWiki2LaTeX] und [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book]; siehe [[Hilfe:Buchfunktion]].}}
</syntaxhighlight>
'''Vorschlag B''' (kein Werkzeug, nur die Hilfeseite):
<syntaxhighlight lang="wikitext">
Möglichkeiten zum Erzeugen eines PDF nennt [[Hilfe:Buchfunktion#download]].}}
</syntaxhighlight>

'''Interessenkonflikt:''' Ich bin der Autor von Wikipedia2Book und ändere die Vorlage deshalb nicht selbst. Mit B oder einer Ablehnung bin ich ebenso einverstanden. ''Maschinell übersetzt, Fehler bitte ich zu entschuldigen.'' ~~~~
```

Modification du modèle, [à ouvrir ici](https://de.wikipedia.org/w/index.php?title=Vorlage:Gespeichertes_Buch&action=edit), seulement si un contributeur local le demande. Chercher :

```wikitext
Eine quelloffene Alternative ist [https://mediawiki2latex.wmflabs.org/ MediaWiki2LaTeX].}}
```

Remplacer par :

```wikitext
Quelloffene Alternativen zum Erzeugen eines PDF sind [https://mediawiki2latex.wmflabs.org/ MediaWiki2LaTeX] und [{{fullurl:toolforge:wikipedia2book/|source={{urlencode:{{canonicalurl:{{FULLPAGENAME}}}}}}}} Wikipedia2Book]; siehe [[Hilfe:Buchfunktion]].}}
```

Résumé de modification :

```
PDF-Werkzeuge wie in Hilfe:Buchfunktion genannt, siehe Diskussion (Interessenkonflikt: Autor von Wikipedia2Book)
```

<!-- {% endraw %} -->
