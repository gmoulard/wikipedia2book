# Súgó: mit lehet beírni az „Állítsa össze a könyvet” mezőbe?

<!-- {% raw %} -->

Az első lépés mezője sokkal többet elfogad egy szócikk címénél: egy címet, egy teljes könyvet, lapok listáját vagy egy könyvlap szövegét. Írja vagy illessze be, amit hozzá szeretne adni, majd kattintson a „Hozzáadás” gombra. A hozzáadott lapok a mező alatt jelennek meg; a következő lépésben rendezheti őket.

## Röviden

| Ezt szeretné hozzáadni… | Írja be… | Példa |
|---|---|---|
| egy szócikket, amelynek ismeri a címét | a címét | `Montagne Pelée` |
| egy adott lapot | a címét (URL) | `https://fr.wikipedia.org/wiki/Épaves_de_la_rade_de_Saint-Pierre` |
| egy más nyelvű szócikket | a nyelvkódot, kettőspontot, a címet | `nl:Rotterdam` |
| egy másik Wikimédia-projekt lapját | a projekt előtagját, majd a címet | `voy:en:Lyon` |
| képet, PDF-et vagy weblapot más webhelyről, vagy Wikimédia Commons-fájlt | a címét: a könyv dokumentuma lesz, „Internetes cím” jelöléssel | `https://commons.wikimedia.org/wiki/File:Montagne_Pelée_1902.jpg` |
| egy teljes könyvet | a tartalomjegyzékének vagy könyvlapjának címét | `https://fr.wikibooks.org/wiki/Cosmologie` |
| egyszerre több lapot | soronként egy lapot | lásd „Egyszerre több lap” |
| egy „Könyv:” lapon előkészített könyvet | a lap szövegét | lásd „Egy könyvlap szövegének beillesztése” |

## Szócikk keresése

- Írjon be néhány betűt: a mező alatt javaslatok jelennek meg.
- A mező melletti lista választja ki, melyik nyelvű Wikipédiában keres. A „Mind” választással a cím a lista minden nyelvén keresődik, és minden találat mutatja a nyelvét.
- Ha a cím pontosan egyezik egy szócikkel, az azonnal bekerül. Egy másik szócikkre átirányító cím a célszócikket adja hozzá: `Napoléon Bonaparte` a „Napoléon Ier” szócikket adja hozzá.
- Egyébként a keresési találatok jelennek meg a mező alatt: kattintson a kívántra.
- Az elsőként hozzáadott szócikk bevezetője és a lap létrehozója a könyv bevezetőjeként és szerzőjeként jelenik meg javaslatként a Kiadás lépésben. Módosíthatja őket.

## Más nyelvű vagy más projektből származó lapok

A teljes cím mindig működik, például `https://fr.wikivoyage.org/wiki/Lyon`. Egy cím elé nyelvi előtagot, projekt-előtagot vagy mindkettőt teheti:

| Projekt | Előtag | Példa |
|---|---|---|
| más nyelvű Wikipédia | nyelvkód | `nl:Rotterdam` |
| Wikiforrás | `s:` | `s:Les Misérables` |
| Wikikönyvek | `b:` | `b:Cosmologie` |
| Wikivoyage | `voy:` | `voy:en:Lyon` |
| Wikiversity | `v:` | `v:Python` |
| Wikidézet | `q:` | `q:Victor Hugo` |
| Wikiszótár | `wikt:` | `fr:wikt:chat` |
| Wikihírek | `n:` | `n:Accueil` |

Nyelvkód nélkül a mező mellett kiválasztott nyelv érvényes. Az előtagok sorrendje nem számít. Minden lap kártyáján látszik a projekt neve és a nyelve.

## Teljes könyvek

- **Wikipédia-könyvlap**: írja be a címét vagy nevét, például `Utilisateur:Alexbzh972/Livres/Martinique`. Minden szócikke a lap sorrendjében kerül be, a fejezetekkel, a címmel és az alcímmel együtt.
- **Wikikönyvek-összeállítás**: írja be az összeállítás címét, például `https://fr.wikibooks.org/wiki/Wikilivres:Compilations/Programmation_C`. A lapjai a lista sorrendjében kerülnek be, mint egy Wikipédia-könyvlapnál.
- **Wikikönyvek-könyv vagy Wikiforrás-mű**: írja be a tartalomjegyzék címét vagy nevét, például `https://fr.wikibooks.org/wiki/Cosmologie` vagy `s:Les Misérables`. Egy ablak megkérdezi, mit szeretne:
  - „Az egész könyvet”: az összes lapját, fejezetekbe rendezve;
  - „Az egész könyvet és a tartalomjegyzékét”: ugyanezt, elöl a tartalomjegyzékkel;
  - „Csak ezt a lapot”: csak a tartalomjegyzéket;
  - „Mégse”: semmi sem kerül be.
- **Wikikönyvek nyomtatható változata**: írja be a könyv „nyomtatható változat” lapjának címét, például `https://fr.wikibooks.org/wiki/Programmation_C/Version_imprimable`. Ha ez a lap kézzel készült, a lapjai címsoronként egy fejezettel kerülnek be; ha a tartalomjegyzékből készül, megnyílik a könyv választóablaka.
- **Navigációs sablon**: írja be a sablon nevét vagy címét, például `Modèle:Palette …` (angolul `en:Template:…`); a sablon tetején lévő kis hivatkozás („m”, „megtekintés”) erre a lapra vezet. Minden szócikke a sablon sorrendjében kerül be, a csoportjai fejezetek lesznek. A sablon neve csak akkor lesz a könyv címe, ha a könyv még üres.

## Egyszerre több lap

Illesszen be egy listát, soronként egy lapot (gépelés közben új sort a Shift+Enter kezd). Minden sor lehet cím, URL vagy előtagos lap, és írható wikihivatkozásként, Markdown-hivatkozásként vagy számozott, illetve felsorolásjeles listaelemként is:

```
[[Brest]]
[[nl:Amsterdam]]
[Suchet](https://fr.wikipedia.org/wiki/Suchet_(navire))
1. Lorient
* Concarneau
[[voy:en:Lyon]]
fr:wikt:chat
```

A végén egy üzenet jelzi, hány lap került be, hány volt már a könyvben, és hányat nem talált. A nem talált sorok a mezőben maradnak, hogy kijavíthassa őket. A listában szereplő könyv-tartalomjegyzék megnyitja a fent leírt választóablakot.

## Egy könyvlap szövegének beillesztése

Beillesztheti egy Wikipédia „Könyv:” lap tartalmát: `== … ==` adja a címet, `=== … ===` az alcímet, minden `;` sor fejezetet kezd, és minden `[[…]]` hivatkozás egy szócikket ad hozzá.

```
== Ports bretons ==
=== Guide des ports ===
:[[Brest]]
;Finistère
:[[Concarneau]]
:[[Douarnenez]]
;Morbihan
:[[Lorient]]
```

Ugyanígy elfogadja a Wikikönyvek nyomtatható változatának `{{:…}}` beillesztésekből álló szövegét is: minden `= … =` címsor fejezet lesz.

## Mentett vagy megosztott könyv megnyitása

- A „Mentés” gomb fájlba tölti le a könyvet; a „Megnyitás” gomb később újra betölti. A szerveren semmi sem marad: ez a fájl az egyetlen biztonsági másolata.
- Egy `https://wikipedia2book.toolforge.org/?json=https://…` alakú hivatkozás egy interneten mentett könyvet nyit meg (csak `https://` címek).
- Egy `https://wikipedia2book.toolforge.org/?source=…` alakú hivatkozás úgy adja hozzá a forrásait, mintha Ön írta volna be őket: kényelmes lapválogatás megosztására.

## Amit a mező elutasít

- a nem tartalmi lapokat (vitalapok, súgó- vagy közösségi lapok);
- a nem létező lapokat.

A hibaüzenet elmagyarázza, mi a gond. A szervertől érkezik, és a felület nyelvétől függetlenül franciául marad.

## És aztán?

- **Szerkezet**: rendezze a lapokat, hozzon létre fejezeteket, adja hozzá saját képeit vagy PDF-jeit, ossza a könyvet kötetekre. 300 szócikk fölött a könyv automatikusan kötetekre oszlik.
- **Kiadás**: cím, borító, háttérképek, tartalomjegyzék, oldalformátum és margók.
- **PDF készítése**: minden szócikk úgy kerül be, ahogyan a Wikipédia kinyomtatja, és együtt egyetlen nyomtatásra kész könyvet alkotnak.

<!-- {% endraw %} -->
