# Wikipedia2Book in an AI assistant (MCP) / dans un assistant IA

[English](#english) · [Français](#français)

## English

Wikipedia2Book has an MCP server. MCP (Model Context Protocol) is an open standard that lets an AI assistant use external tools. With it, Claude or any other compatible assistant can find the pages, organize the book and generate the PDF for you.

Examples of requests:

- "Make an A5 book about volcanoes of the Caribbean, with one chapter per island."
- "Make a PDF of this Wikipedia book page: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Make the PDF of the book that I saved from the website, `/Users/me/Downloads/animals.json`."

### Install

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), the tool that runs the server.

2. Declare the server in your assistant.

   For Claude Code, run this command:

   ```bash
   claude mcp add --scope user wikipedia2book -- uv run https://raw.githubusercontent.com/gmoulard/wikipedia2book/main/mcp_server/server.py
   ```

   For Claude Desktop (file `claude_desktop_config.json`) and most other assistants, add this configuration, then restart the assistant:

   ```json
   {
     "mcpServers": {
       "wikipedia2book": {
         "command": "uv",
         "args": ["run", "https://raw.githubusercontent.com/gmoulard/wikipedia2book/main/mcp_server/server.py"]
       }
     }
   }
   ```

You need no account and no key.

### Good to know

- The server is one [small program](https://github.com/gmoulard/wikipedia2book/blob/main/mcp_server/server.py) on your computer. It calls the [public API](https://wikipedia2book.toolforge.org/docs) of the website: each endpoint of the API is a tool.
- PDFs go to your `Downloads` folder. To use another folder, set the environment variable `WIKIPEDIA2BOOK_FOLDER`. An existing file is never replaced.
- The limits of the website also apply here: a PDF holds 300 articles at most, and a larger book is generated in volumes.
- What you send goes to the service, as it does from the website. The [privacy policy](privacy.md) applies.
- To use your own Wikipedia2Book server, set the environment variable `WIKIPEDIA2BOOK_URL` to its address.

## Français

Wikipedia2Book a un serveur MCP. MCP (Model Context Protocol) est un standard ouvert qui permet à un assistant IA d'utiliser des outils externes. Avec lui, Claude ou tout autre assistant compatible peut chercher les pages, organiser le livre et générer le PDF pour vous.

Exemples de demandes :

- « Fais un livre A5 sur les volcans des Caraïbes, avec un chapitre par île. »
- « Fais un PDF de cette page de livre : `https://fr.wikipedia.org/wiki/Livre:Animaux`. »
- « Fais le PDF du livre que j'ai enregistré depuis le site, `/Users/moi/Downloads/animaux.json`. »

### Installer

1. Installez [uv](https://docs.astral.sh/uv/getting-started/installation/), l'outil qui lance le serveur.

2. Déclarez le serveur dans votre assistant.

   Pour Claude Code, lancez cette commande :

   ```bash
   claude mcp add --scope user wikipedia2book -- uv run https://raw.githubusercontent.com/gmoulard/wikipedia2book/main/mcp_server/server.py
   ```

   Pour Claude Desktop (fichier `claude_desktop_config.json`) et la plupart des autres assistants, ajoutez cette configuration, puis redémarrez l'assistant :

   ```json
   {
     "mcpServers": {
       "wikipedia2book": {
         "command": "uv",
         "args": ["run", "https://raw.githubusercontent.com/gmoulard/wikipedia2book/main/mcp_server/server.py"]
       }
     }
   }
   ```

Il ne faut ni compte ni clé.

### Bon à savoir

- Le serveur est un [petit programme](https://github.com/gmoulard/wikipedia2book/blob/main/mcp_server/server.py) sur votre ordinateur. Il appelle l'[API publique](https://wikipedia2book.toolforge.org/docs) du site : chaque adresse de l'API est un outil.
- Les PDF vont dans votre dossier `Downloads` (Téléchargements). Pour un autre dossier, donnez-le dans la variable d'environnement `WIKIPEDIA2BOOK_FOLDER`. Un fichier existant n'est jamais remplacé.
- Les limites du site valent aussi ici : 300 articles au plus par PDF, et un livre plus gros est généré en volumes.
- Ce que vous envoyez va au service, comme depuis le site. Les [règles de confidentialité](privacy.md) s'appliquent.
- Pour utiliser votre propre serveur Wikipedia2Book, donnez son adresse dans la variable d'environnement `WIKIPEDIA2BOOK_URL`.
