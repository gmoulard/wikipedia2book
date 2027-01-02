# Wikipedia2Book egy MI-asszisztensben (MCP)

A Claude vagy bármely más, MCP-t támogató asszisztens meg tudja keresni az oldalakat, össze tudja állítani a könyvet, és linket ad a PDF-hez. Az MCP (Model Context Protocol) nyílt szabvány, amellyel egy MI-asszisztens külső szolgáltatásokat használhat.

## Csatlakozás

Adja meg ezt a címet az asszisztensének. Semmit sem kell telepíteni, és nincs szükség fiókra vagy kulcsra.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, számítógép, telefon): nyissa meg a beállításokat, majd a „Connectors” részt, adjon hozzá egyéni összekötőt, és illessze be a címet.
- **Claude Code**: futtassa ezt: `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Más asszisztensek**: adjon hozzá egy távoli MCP-kiszolgálót („Streamable HTTP” típus) ezzel a címmel, hitelesítés nélkül.

## Példák kérésekre

- „Készíts A5-ös könyvet a Karib-térség vulkánjairól, szigetenként egy fejezettel.”
- „Készíts PDF-et ebből a Wikipédia-könyvoldalból: `https://fr.wikipedia.org/wiki/Livre:Animaux`.”
- „Add hozzá a könyvemhez a Vulkán szócikkből hivatkozott oldalakat, majd add meg újra a linket.”

## Jó tudni

- Az asszisztens egy linket ad. A PDF akkor készül el, amikor megnyitja a linket, ami nagy könyvnél több percig is tarthat.
- A borító és az utolsó oldal az első cikk első két képét kapja. Kérhet az asszisztenstől más képeket, vagy kép nélküli változatot. A hiányzó kép a következő cikkekből származik.
- A link az egész könyvet tartalmazza: az oldalakat, a fejezeteket, a szövegeket, a borítót és a formátumot. A kiszolgáló nem őriz meg másolatot. Bárki, akinek megvan a link, elkészítheti ugyanazt a könyvet.
- Egy linkbe körülbelül 250 szócikk fér a fejezeteivel együtt. A hosszú szövegek csökkentik ezt a számot.
- A képeknek és a dokumentumoknak internetes címmel kell rendelkezniük. A saját számítógépén lévő fájl hozzáadásához használja a [weboldalt](https://wikipedia2book.toolforge.org/app).
- A weboldal korlátai itt is érvényesek: egy PDF legfeljebb 300 szócikket tartalmaz, a nagyobb könyv kötetekben készül el. Az [adatvédelmi szabályzat](privacy.md) (angolul) érvényes.
