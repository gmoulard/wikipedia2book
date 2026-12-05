# Nápověda: co lze zadat do pole „Sestavte knihu“?

<!-- {% raw %} -->

Pole prvního kroku přijímá mnohem víc než název článku: adresu, celou knihu, seznam stránek nebo text stránky knihy. Napište nebo vložte, co chcete přidat, a klikněte na „Přidat“. Přidané stránky se objeví pod polem; uspořádáte je v dalším kroku.

## Ve zkratce

| Chcete přidat… | Zadejte… | Příklad |
|---|---|---|
| článek, jehož název znáte | jeho název | `Montagne Pelée` |
| konkrétní stránku | její adresu | `https://fr.wikipedia.org/wiki/Épaves_de_la_rade_de_Saint-Pierre` |
| článek v jiném jazyce | kód jazyka, dvojtečku, název | `nl:Rotterdam` |
| stránku jiného projektu Wikimedia | předponu projektu, pak název | `voy:en:Lyon` |
| obrázek, PDF nebo webovou stránku z jiného webu, nebo soubor z Wikimedia Commons | jeho adresu: stane se dokumentem knihy označeným „Internetová adresa“ | `https://commons.wikimedia.org/wiki/File:Montagne_Pelée_1902.jpg` |
| celou knihu | adresu jejího obsahu nebo stránky knihy | `https://fr.wikibooks.org/wiki/Cosmologie` |
| několik stránek najednou | jednu stránku na řádek | viz „Několik stránek najednou“ |
| knihu připravenou na stránce „Kniha:“ | text této stránky | viz „Vložení textu stránky knihy“ |

## Hledání článku

- Napište několik písmen: pod polem se objeví návrhy.
- Seznam vedle pole vybírá jazyk Wikipedie, ve kterém se hledá. S volbou „Všechny“ se název hledá v každém jazyce seznamu a každý výsledek ukazuje svůj jazyk.
- Pokud název přesně odpovídá článku, přidá se hned. Název, který přesměrovává na jiný článek, přidá cílový článek: `Napoléon Bonaparte` přidá „Napoléon Ier“.
- Jinak se pod polem objeví výsledky hledání: klikněte na ten, který chcete.
- U prvního přidaného článku se jeho úvod a tvůrce stránky navrhnou jako úvod a autor knihy v kroku Úprava. Můžete je změnit.

## Stránky v jiném jazyce nebo z jiného projektu

Celá adresa funguje vždy, například `https://fr.wikivoyage.org/wiki/Lyon`. Před název můžete dát předponu jazyka, předponu projektu nebo obojí:

| Projekt | Předpona | Příklad |
|---|---|---|
| Wikipedie v jiném jazyce | kód jazyka | `nl:Rotterdam` |
| Wikizdroje | `s:` | `s:Les Misérables` |
| Wikiknihy | `b:` | `b:Cosmologie` |
| Wikicesty | `voy:` | `voy:en:Lyon` |
| Wikiverzita | `v:` | `v:Python` |
| Wikicitáty | `q:` | `q:Victor Hugo` |
| Wikislovník | `wikt:` | `fr:wikt:chat` |
| Wikizprávy | `n:` | `n:Accueil` |

Bez kódu jazyka se použije jazyk zvolený vedle pole. Na pořadí předpon nezáleží. Každá stránka má na své kartě název projektu a jazyk.

## Celé knihy

- **Stránka knihy Wikipedie**: zadejte její adresu nebo název, například `Utilisateur:Alexbzh972/Livres/Martinique`. Všechny její články se přidají v pořadí stránky, s kapitolami, názvem a podtitulem.
- **Kompilace Wikiknih**: zadejte adresu kompilace, například `https://fr.wikibooks.org/wiki/Wikilivres:Compilations/Programmation_C`. Její stránky se přidají v pořadí seznamu, jako u stránky knihy Wikipedie.
- **Kniha z Wikiknih nebo dílo z Wikizdrojů**: zadejte adresu nebo název stránky s obsahem, například `https://fr.wikibooks.org/wiki/Cosmologie` nebo `s:Les Misérables`. Okno se zeptá, co chcete:
  - „Celou knihu“: všechny její stránky, rozdělené do kapitol;
  - „Celou knihu a její obsah“: totéž, se stránkou obsahu na začátku;
  - „Jen tuto stránku“: samotná stránka obsahu;
  - „Zrušit“: nic se nepřidá.
- **Verze k tisku z Wikiknih**: zadejte adresu stránky „verze k tisku“ knihy, například `https://fr.wikibooks.org/wiki/Programmation_C/Version_imprimable`. Pokud je tato stránka psaná ručně, její stránky se přidají s jednou kapitolou na nadpis; pokud vzniká z obsahu, otevře se okno s volbou knihy.
- **Navigační šablona**: zadejte název nebo adresu šablony, například `Modèle:Palette …` (nebo `en:Template:…` v angličtině); malý odkaz v záhlaví šablony („z“, „zobrazit“) vede na tuto stránku. Všechny její články se přidají v pořadí šablony a její skupiny se stanou kapitolami. Název šablony se stane názvem knihy, jen pokud je kniha ještě prázdná.

## Několik stránek najednou

Vložte seznam, jednu stránku na řádek (pro nový řádek při psaní použijte Shift+Enter). Každý řádek může být názvem, adresou nebo stránkou s předponou a může být zapsán i jako wikiodkaz, odkaz Markdown nebo položka číslovaného či odrážkového seznamu:

```
[[Brest]]
[[nl:Amsterdam]]
[Suchet](https://fr.wikipedia.org/wiki/Suchet_(navire))
1. Lorient
* Concarneau
[[voy:en:Lyon]]
fr:wikt:chat
```

Na konci zpráva uvede, kolik stránek bylo přidáno, kolik už v knize bylo a kolik se nenašlo. Nenalezené řádky zůstanou v poli, abyste je mohli opravit. Stránka obsahu knihy v seznamu otevře výše popsané okno s volbou.

## Vložení textu stránky knihy

Můžete vložit obsah stránky Wikipedie „Kniha:“: `== … ==` dává název, `=== … ===` podtitul, každý řádek `;` začíná kapitolu a každý odkaz `[[…]]` přidává článek.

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

Stejně se přijímá i text verze k tisku z Wikiknih složený z vložení `{{:…}}`: každý nadpis `= … =` se stane kapitolou.

## Otevření uložené nebo sdílené knihy

- Tlačítko „Uložit“ stáhne knihu do souboru; tlačítko „Otevřít“ ji později znovu načte. Na serveru se nic neukládá: tento soubor je vaše jediná záloha.
- Odkaz ve tvaru `https://wikipedia2book.toolforge.org/?json=https://…` otevře knihu uloženou na internetu (jen adresy `https://`).
- Odkaz ve tvaru `https://wikipedia2book.toolforge.org/?source=…` přidá své zdroje, jako byste je napsali: šikovné pro sdílení výběru stránek.

## Co pole odmítá

- stránky, které nejsou obsahové (diskuse, nápověda nebo komunitní stránky);
- stránky, které neexistují.

Chybová zpráva vysvětlí, co je špatně. Pochází ze serveru a zůstává ve francouzštině bez ohledu na jazyk rozhraní.

## Co dál?

- **Uspořádání**: seřaďte stránky, vytvořte kapitoly, přidejte vlastní obrázky nebo PDF, rozdělte knihu na svazky. Nad 300 článků se kniha rozdělí na svazky automaticky.
- **Úprava**: název, obálka, obrázky pozadí, obsah, formát stránky a okraje.
- **Vytvořit PDF**: každý článek se převezme tak, jak ho tiskne Wikipedie, a vše dohromady tvoří jednu knihu připravenou k tisku.

<!-- {% endraw %} -->
