# Wikipedia2Book in einem KI-Assistenten (MCP)

Claude oder jeder andere Assistent, der MCP unterstützt, kann die Seiten finden, das Buch gliedern und Ihnen einen Link zum PDF geben. MCP (Model Context Protocol) ist ein offener Standard, mit dem ein KI-Assistent externe Dienste nutzen kann.

## Verbinden

Geben Sie Ihrem Assistenten diese Adresse. Sie müssen nichts installieren und brauchen weder ein Konto noch einen Schlüssel.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (Web, Computer, Telefon): Öffnen Sie die Einstellungen, dann „Konnektoren“, fügen Sie einen benutzerdefinierten Konnektor hinzu und fügen Sie die Adresse ein.
- **Claude Code**: Führen Sie `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp` aus.
- **Andere Assistenten**: Fügen Sie einen entfernten MCP-Server (Typ „Streamable HTTP“) mit dieser Adresse und ohne Authentifizierung hinzu.

## Beispiele für Anfragen

- „Erstelle ein Buch im Format A5 über die Vulkane der Karibik, mit einem Kapitel pro Insel.“
- „Erstelle ein PDF aus dieser Wikipedia-Buchseite: `https://fr.wikipedia.org/wiki/Livre:Animaux`.“
- „Füge meinem Buch die Seiten hinzu, die im Artikel Vulkan verlinkt sind, und gib mir dann den Link noch einmal.“

## Gut zu wissen

- Der Assistent gibt Ihnen einen Link. Das PDF wird erstellt, wenn Sie den Link öffnen. Bei einem großen Buch kann das mehrere Minuten dauern.
- Titelseite und letzte Seite erhalten die ersten beiden Bilder des ersten Artikels. Sie können den Assistenten um andere Bilder oder um keine bitten. Fehlt ein Bild, wird es den folgenden Artikeln entnommen.
- Der Link enthält das ganze Buch: Seiten, Kapitel, Texte, Umschlag und Format. Der Server behält keine Kopie. Jeder, der den Link hat, kann dasselbe Buch erstellen.
- Ein Link fasst etwa 250 Artikel mit ihren Kapiteln. Lange Texte verringern diese Zahl.
- Bilder und Dokumente müssen eine Internetadresse haben. Um eine Datei von Ihrem Computer hinzuzufügen, nutzen Sie die [Website](https://wikipedia2book.toolforge.org/app).
- Die Grenzen der Website gelten auch hier: Ein PDF enthält höchstens 300 Artikel, ein größeres Buch wird in Bänden erstellt. Es gilt die [Datenschutzerklärung](privacy.md) (auf Englisch).
