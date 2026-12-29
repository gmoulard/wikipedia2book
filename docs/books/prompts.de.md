---
title: Buch-Vorlagen
---

# Vorlagen für ein Buch zu einem Thema

## 1. Den MCP-Server von Wikipedia2Book einrichten

Über MCP kann ein KI-Assistent Wikipedia2Book nutzen. Sie installieren nichts auf Ihrem Computer und brauchen weder Konto noch Schlüssel. Adresse des Servers:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (Web, Computer, Telefon): Einstellungen öffnen, dann „Konnektoren“, einen eigenen Konnektor hinzufügen und die Adresse einfügen.
- **Claude Code**: diesen Befehl ausführen.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Andere Assistenten**: einen entfernten MCP-Server (Typ „Streamable HTTP“) mit dieser Adresse und ohne Anmeldung hinzufügen.

Zum Prüfen der Verbindung fragen Sie: „Welche Version von Wikipedia2Book verwendest du?“

[Vollständige Anleitung](../mcp.html?lang=de)

## 2. Die Vorlage einfügen

Ersetzen Sie die beiden Werte in eckigen Klammern.

```text
Erstelle ein Buch zum Thema: [THEMA], in [SPRACHE], mit Wikipedia2Book (MCP).

Inhalt
- Nimm ALLE Wikipedia-Artikel zum Thema auf: Beginne mit den Hauptartikeln und
  folge ihren Links. Bei Arten, Orten oder Objekten soll die Liste so vollständig
  wie möglich sein.
- Lass Daten, Länder, Listen, Begriffsklärungen, Seiten zu Kennungen und alles
  Themenfremde weg. Prüfe, dass jeder Artikel existiert, ohne Doppelungen.
- Übersteigt das Buch die Artikelgrenze, teile es in Bände.

Gestaltung
- Titel und Untertitel.
- Verwende Kapitel, wenn sie das Buch ordnen (Gebiete, Familien, Themen oder das
  Wichtigste zuerst).
- Autor: „Erstellt von Wikipedia2Book - MCP“.
- Umschlagtext auf der ersten Seite: einige Sätze zum Thema und warum es
  interessant ist.
- Einleitung: 300 bis 350 Wörter auf einer einzigen Seite; erkläre die Auswahl
  der Artikel, den Aufbau, die Grenzen und die Lizenz. Schreibe nur, was für
  dieses Buch zutrifft.
- Ein schönes Foto zum Thema auf der ersten Seite und ein anderes auf der letzten
  (Adresse der Dateiseite auf Wikipedia).
- Als Schluss der TEXT eines vorhandenen Gedichts zum Thema von Wikisource, mit
  Titel, Autor und Quellenadresse. Schreibe niemals selbst ein Gedicht, füge es
  nicht als Artikel ein und prüfe, dass die Seite die Verse enthält und keine
  Liste von Fassungen. Gibt es keines, sage es.

Ergebnis
- Gib mir den PDF-Link jedes Bandes und den Link, der das Buch öffnet.
- Liefere auch JSON und YAML jedes Buches.
- Erzeuge mindestens einen Band, um Fehler auszuschließen.
- Sage ehrlich, was fehlt, was nicht geprüft wurde und wo die Grenzen liegen.
```

## 3. Das Buch in diese Bibliothek aufnehmen

Mit Claude Code zusätzlich:

```text
Speichere JSON und YAML in docs/books des Repositorys gmoulard/wikipedia2book,
füge auf der Seite des Themas (nicht in der README des Projekts) eine Karte
hinzu: ein Foto, das das Buch öffnet, eine Schaltfläche „Öffnen“ und einen
YAML-Link, ohne direkten PDF-Download. Pushe dann nach main.
```

## Grenzen

- Die MCP-Werkzeuge liefern den Text einer Wikisource-Seite meist nicht. Der Assistent braucht einen anderen Weg, sie zu lesen (Webzugriff), sonst kann er das Gedicht nicht kopieren.
- Keine Vorlage garantiert „alle Artikel“: Beim Folgen der Links fehlen manche Seiten, und themenfremde kommen dazu.
