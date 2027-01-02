# Wikipedia2Book v asistentovi AI (MCP)

Claude nebo jakýkoli jiný asistent, který podporuje MCP, umí najít stránky, uspořádat knihu a dát vám odkaz na PDF. MCP (Model Context Protocol) je otevřený standard, který asistentovi AI umožňuje používat externí služby.

## Připojení

Dejte tuto adresu svému asistentovi. Nic se neinstaluje a není potřeba účet ani klíč.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, počítač, telefon): otevřete nastavení, potom „Connectors“, přidejte vlastní konektor a vložte adresu.
- **Claude Code**: spusťte `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Ostatní asistenti**: přidejte vzdálený server MCP (typ „Streamable HTTP“) s touto adresou a bez ověřování.

## Příklady požadavků

- „Udělej knihu A5 o sopkách Karibiku, s jednou kapitolou na každý ostrov.“
- „Udělej PDF z této stránky knihy na Wikipedii: `https://fr.wikipedia.org/wiki/Livre:Animaux`.“
- „Přidej do mé knihy stránky, na které odkazuje článek Sopka, a pak mi znovu dej odkaz.“

## Dobré vědět

- Asistent vám dá odkaz. PDF se vytvoří, když odkaz otevřete, což u velké knihy může trvat několik minut.
- Obálka a poslední strana dostanou první dva obrázky z prvního článku. Můžete asistenta požádat o jiné obrázky, nebo o žádné. Chybí-li obrázek, vezme se z dalších článků.
- Odkaz obsahuje celou knihu: stránky, kapitoly, texty, obálku a formát. Server si neponechává žádnou kopii. Stejnou knihu může vytvořit každý, kdo má odkaz.
- Do odkazu se vejde asi 250 článků i s kapitolami. Dlouhé texty tento počet snižují.
- Obrázky a dokumenty musí mít internetovou adresu. Soubor z počítače přidáte na [webu](https://wikipedia2book.toolforge.org/app).
- Omezení webu platí i zde: PDF obsahuje nejvýše 300 článků a větší kniha se vytvoří ve svazcích. Platí [zásady ochrany osobních údajů](privacy.md) (v angličtině).
