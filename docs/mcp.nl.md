# Wikipedia2Book in een AI-assistent (MCP)

Claude, of elke andere assistent die MCP ondersteunt, kan de pagina's zoeken, het boek indelen en u een link naar de pdf geven. MCP (Model Context Protocol) is een open standaard waarmee een AI-assistent externe diensten kan gebruiken.

## Verbinden

Geef dit adres aan uw assistent. U hoeft niets te installeren en hebt geen account en geen sleutel nodig.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, computer, telefoon): open de instellingen, kies "Connectors", voeg een aangepaste connector toe en plak het adres.
- **Claude Code**: voer `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp` uit.
- **Andere assistenten**: voeg een externe MCP-server (type "Streamable HTTP") toe met dit adres en zonder authenticatie.

## Voorbeelden van verzoeken

- "Maak een A5-boek over de vulkanen van de Caraïben, met één hoofdstuk per eiland."
- "Maak een pdf van deze Wikipedia-boekpagina: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Voeg de pagina's waarnaar het artikel Vulkaan verwijst toe aan mijn boek en geef me daarna de link opnieuw."

## Goed om te weten

- De assistent geeft u een link. De pdf wordt gemaakt wanneer u de link opent. Voor een groot boek kan dat enkele minuten duren.
- De omslag en de laatste pagina krijgen de eerste twee afbeeldingen van het eerste artikel. U kunt de assistent om andere afbeeldingen vragen, of om geen. Een ontbrekende afbeelding komt uit de volgende artikelen.
- De link bevat het hele boek: pagina's, hoofdstukken, teksten, omslag en formaat. De server bewaart geen kopie. Iedereen die de link heeft, kan hetzelfde boek maken.
- Een link bevat ongeveer 250 artikelen met hun hoofdstukken. Lange teksten verlagen dit aantal.
- Afbeeldingen en documenten moeten een internetadres hebben. Gebruik de [website](https://wikipedia2book.toolforge.org/app) om een bestand van uw computer toe te voegen.
- De limieten van de website gelden ook hier: een pdf bevat hoogstens 300 artikelen en een groter boek wordt in delen gemaakt. Het [privacybeleid](privacy.md) (in het Engels) is van toepassing.
