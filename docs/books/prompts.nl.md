---
title: Prompts voor een boek
---

# Prompts om een boek over een thema te maken

## 1. De MCP-server van Wikipedia2Book installeren

Met MCP kan een AI-assistent Wikipedia2Book gebruiken. Je installeert niets op je computer en je hebt geen account of sleutel nodig. Adres van de server:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, computer, telefoon): open de instellingen, dan ‘Connectors’, voeg een aangepaste connector toe en plak het adres.
- **Claude Code**: voer deze opdracht uit.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Andere assistenten**: voeg een externe MCP-server (type ‘Streamable HTTP’) toe met dit adres en zonder aanmelding.

Controleer de verbinding met de vraag: ‘Welke versie van Wikipedia2Book gebruik je?’

[Volledige handleiding](../mcp.html?lang=nl)

## 2. De prompt plakken

Vervang de twee waarden tussen vierkante haken.

```text
Maak een boek over het thema: [THEMA], in het [TAAL], met Wikipedia2Book (MCP).

Inhoud
- Neem ALLE Wikipedia-artikelen over het onderwerp op: begin met de hoofdartikelen
  en volg hun links. Streef bij soorten, plaatsen of voorwerpen naar een zo
  volledig mogelijke lijst.
- Laat data, landen, lijsten, doorverwijspagina’s, identificatiepagina’s en alles
  buiten het onderwerp weg. Controleer dat elk artikel bestaat, zonder dubbele.
- Komt het boek boven de artikellimiet, verdeel het dan in delen.

Vormgeving
- Titel en ondertitel.
- Gebruik hoofdstukken als ze het boek ordenen (plaatsen, families, thema’s of
  eerst het belangrijkste).
- Auteur: ‘Gemaakt door Wikipedia2Book - MCP’.
- Tekst op de eerste pagina: een paar zinnen over het onderwerp en waarom het
  boeiend is.
- Inleiding: 300 tot 350 woorden op één pagina; leg uit hoe de artikelen gekozen
  zijn, hoe het boek is opgebouwd, wat de grenzen zijn en welke licentie geldt.
  Schrijf alleen wat voor dit boek waar is.
- Een mooie foto van het onderwerp op de eerste pagina en een andere op de
  laatste (adres van de bestandspagina op Wikipedia).
- Als slot de TEKST van een bestaand gedicht over het thema, van Wikisource, met
  titel, auteur en bronadres. Schrijf zelf nooit een gedicht, voeg het niet als
  artikel toe en controleer dat de pagina de verzen bevat en geen lijst van
  versies. Is er geen, zeg dat dan.

Oplevering
- Geef me de PDF-link van elk deel en de link die het boek opent.
- Lever ook de JSON en YAML van elk boek.
- Genereer minstens één deel om te controleren dat er geen fout is.
- Zeg eerlijk wat ontbreekt, wat niet is nagekeken en wat de grenzen zijn.
```

## 3. Het boek aan deze bibliotheek toevoegen

Voeg met Claude Code toe:

```text
Bewaar de JSON en YAML in docs/books van de repository gmoulard/wikipedia2book,
voeg een kaart toe aan de themapagina (niet aan de README van het project): een
foto die het boek opent, een knop ‘Openen’ en een YAML-link, zonder directe
PDF-downloadlink, en push daarna naar main.
```

## Grenzen

- De MCP-hulpmiddelen geven de tekst van een Wikisource-pagina meestal niet terug. De assistent heeft een andere manier nodig om die te lezen (toegang tot het web), anders kan hij het gedicht niet overnemen.
- Geen enkele prompt garandeert ‘alle artikelen’: links volgen mist sommige pagina’s en brengt andere mee die niet bij het onderwerp horen.
