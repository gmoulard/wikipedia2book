# Wikipedia2Book in an AI assistant (MCP) / dans un assistant IA

[English](#english) · [Français](#français)

## English

Claude, or any other assistant that supports MCP, can find the pages, organize the book and give you a link to the PDF. MCP (Model Context Protocol) is an open standard that lets an AI assistant use external services.

### Connect

Give this address to your assistant. You install nothing, and you need no account and no key.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, desktop, phone): open the settings, then "Connectors", add a custom connector and paste the address.
- **Claude Code**: run `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Other assistants**: add a remote MCP server (type "Streamable HTTP") with this address and no authentication.

### Examples of requests

- "Make an A5 book about volcanoes of the Caribbean, with one chapter per island."
- "Make a PDF of this Wikipedia book page: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Add the pages linked from the article Volcano to my book, then give me the link again."

### Good to know

- The assistant gives you a link. The PDF is generated when you open the link, which can take several minutes for a large book.
- The link holds the whole book: its pages, chapters, texts, cover and format. The server keeps no copy. Anyone who has the link can generate the same book.
- A link holds about 250 articles with their chapters. Long texts reduce this number.
- Images and documents must have an internet address. To add a file from your computer, use the [website](https://wikipedia2book.toolforge.org/app).
- The limits of the website also apply here: a PDF holds 300 articles at most, and a larger book is generated in volumes. The [privacy policy](privacy.md) applies.

## Français

Claude, ou tout autre assistant compatible MCP, peut chercher les pages, organiser le livre et vous donner un lien vers le PDF. MCP (Model Context Protocol) est un standard ouvert qui permet à un assistant IA d'utiliser des services externes.

### Se connecter

Donnez cette adresse à votre assistant. Il n'y a rien à installer, et il ne faut ni compte ni clé.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, ordinateur, téléphone) : ouvrez les paramètres, puis « Connecteurs », ajoutez un connecteur personnalisé et collez l'adresse.
- **Claude Code** : lancez `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Autres assistants** : ajoutez un serveur MCP distant (type « Streamable HTTP ») avec cette adresse, sans authentification.

### Exemples de demandes

- « Fais un livre A5 sur les volcans des Caraïbes, avec un chapitre par île. »
- « Fais un PDF de cette page de livre : `https://fr.wikipedia.org/wiki/Livre:Animaux`. »
- « Ajoute à mon livre les pages liées à l'article Volcan, puis redonne-moi le lien. »

### Bon à savoir

- L'assistant vous donne un lien. Le PDF est généré quand vous ouvrez le lien, ce qui peut prendre plusieurs minutes pour un gros livre.
- Le lien contient tout le livre : ses pages, ses chapitres, ses textes, sa couverture et son format. Le serveur n'en garde pas de copie. Toute personne qui a le lien peut générer le même livre.
- Un lien contient environ 250 articles avec leurs chapitres. De longs textes réduisent ce nombre.
- Les images et les documents doivent avoir une adresse internet. Pour ajouter un fichier de votre ordinateur, utilisez le [site](https://wikipedia2book.toolforge.org/app).
- Les limites du site valent aussi ici : 300 articles au plus par PDF, et un livre plus gros est généré en volumes. Les [règles de confidentialité](privacy.md) s'appliquent.
