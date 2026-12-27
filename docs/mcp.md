# Wikipedia2Book in an AI assistant (MCP) / dans un assistant IA

<!-- {% raw %} -->

[English](#english) · [Français](#français)

## English

Wikipedia2Book has an MCP server. MCP (Model Context Protocol) is an open standard that lets an AI assistant use external tools. With it, Claude or any other compatible assistant can find the pages, organize the book and generate the PDF for you.

Examples of requests:

- "Make an A5 book about volcanoes of the Caribbean, with one chapter per island."
- "Add the articles of this Wikipedia book page to my book, then generate the PDF in French: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Open the book that I saved from the website, remove the article about cats and put the table of contents at the end."

### Install

You need [git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/getting-started/installation/). The MCP server runs on your computer and uses the public service https://wikipedia2book.toolforge.org/. It needs no account and no key.

1. Download the source code:

   ```bash
   git clone https://github.com/gmoulard/wikipedia2book.git
   ```

2. Declare the server in your assistant. Replace `/path/to/wikipedia2book` with the full path of the folder.

   For Claude Code, run this command:

   ```bash
   claude mcp add --scope user wikipedia2book -- uv run --no-project --python 3.12 --directory /path/to/wikipedia2book --with-requirements mcp_server/requirements.txt python -m mcp_server
   ```

   For Claude Desktop (file `claude_desktop_config.json`) and most other assistants, add this configuration, then restart the assistant:

   ```json
   {
     "mcpServers": {
       "wikipedia2book": {
         "command": "uv",
         "args": ["run", "--no-project", "--python", "3.12", "--directory", "/path/to/wikipedia2book", "--with-requirements", "mcp_server/requirements.txt", "python", "-m", "mcp_server"]
       }
     }
   }
   ```

To update the server, run `git pull` in the folder, then restart the assistant.

### Tools

| Tool | What it does |
|---|---|
| `search_articles` | Searches pages of Wikipedia or a sister project |
| `get_article_intro` | Reads the introduction of an article and the name of its creator |
| `create_book` | Creates an empty book file |
| `read_book` | Shows the settings, chapters and pages of a book |
| `add_sources` | Adds articles, Wikipedia book pages, navigation templates, or Wikibooks and Wikisource tables of contents |
| `add_wikitext` | Adds the articles listed in the source text of a book page |
| `add_document` | Adds a PDF, an image or a web page |
| `explore_links` | Lists the pages linked from the articles of the book |
| `update_book` | Changes the title, texts, chapters, order, cover, page format, margins and volumes |
| `set_background_image` | Puts an image on the cover or the last page, or removes it |
| `remove_items` | Removes pages or documents |
| `plan_volumes` | Shows how a large book is cut into volumes |
| `generate_pdf` | Generates the PDF and saves it on your computer |
| `service_info` | Shows the version and the article limit of the service |

### Good to know

- The book is a JSON file on your computer, in the format of the "Save" and "Open" buttons of the website. You can start a book with the assistant and finish it in the browser, or the reverse.
- The assistant reads and writes only the files that you name. It does not replace an existing PDF or create a book over an existing file unless you allow it.
- A local PDF or image that you add is copied into the book file, then sent to the service when the PDF is generated. The [privacy policy](privacy.md) applies.
- The limits of the website also apply here: a PDF holds 300 articles at most, and a larger book is generated in volumes.
- To use your own Wikipedia2Book server, set the environment variable `WIKIPEDIA2BOOK_URL` to its address.

## Français

Wikipedia2Book a un serveur MCP. MCP (Model Context Protocol) est un standard ouvert qui permet à un assistant IA d'utiliser des outils externes. Avec lui, Claude ou tout autre assistant compatible peut chercher les pages, organiser le livre et générer le PDF pour vous.

Exemples de demandes :

- « Fais un livre A5 sur les volcans des Caraïbes, avec un chapitre par île. »
- « Ajoute à mon livre les articles de cette page de livre, puis génère le PDF en français : `https://fr.wikipedia.org/wiki/Livre:Animaux`. »
- « Ouvre le livre que j'ai enregistré depuis le site, retire l'article sur les chats et mets la table des matières à la fin. »

### Installer

Il faut [git](https://git-scm.com/) et [uv](https://docs.astral.sh/uv/getting-started/installation/). Le serveur MCP tourne sur votre ordinateur et utilise le service public https://wikipedia2book.toolforge.org/. Il ne demande ni compte ni clé.

1. Téléchargez le code source :

   ```bash
   git clone https://github.com/gmoulard/wikipedia2book.git
   ```

2. Déclarez le serveur dans votre assistant. Remplacez `/chemin/vers/wikipedia2book` par le chemin complet du dossier.

   Pour Claude Code, lancez cette commande :

   ```bash
   claude mcp add --scope user wikipedia2book -- uv run --no-project --python 3.12 --directory /chemin/vers/wikipedia2book --with-requirements mcp_server/requirements.txt python -m mcp_server
   ```

   Pour Claude Desktop (fichier `claude_desktop_config.json`) et la plupart des autres assistants, ajoutez cette configuration, puis redémarrez l'assistant :

   ```json
   {
     "mcpServers": {
       "wikipedia2book": {
         "command": "uv",
         "args": ["run", "--no-project", "--python", "3.12", "--directory", "/chemin/vers/wikipedia2book", "--with-requirements", "mcp_server/requirements.txt", "python", "-m", "mcp_server"]
       }
     }
   }
   ```

Pour mettre le serveur à jour, lancez `git pull` dans le dossier, puis redémarrez l'assistant.

### Outils

| Outil | Ce qu'il fait |
|---|---|
| `search_articles` | Cherche des pages de Wikipédia ou d'un projet frère |
| `get_article_intro` | Lit l'introduction d'un article et le nom de son créateur |
| `create_book` | Crée un fichier de livre vide |
| `read_book` | Montre les réglages, les chapitres et les pages d'un livre |
| `add_sources` | Ajoute des articles, des pages de livre Wikipédia, des palettes de navigation, ou des sommaires de Wikilivres et de Wikisource |
| `add_wikitext` | Ajoute les articles listés dans le texte source d'une page de livre |
| `add_document` | Ajoute un PDF, une image ou une page web |
| `explore_links` | Liste les pages liées aux articles du livre |
| `update_book` | Change le titre, les textes, les chapitres, l'ordre, la couverture, le format, les marges et les volumes |
| `set_background_image` | Met une image sur la couverture ou la dernière page, ou la retire |
| `remove_items` | Retire des pages ou des documents |
| `plan_volumes` | Montre comment un gros livre est découpé en volumes |
| `generate_pdf` | Génère le PDF et l'enregistre sur votre ordinateur |
| `service_info` | Donne la version et la limite d'articles du service |

### Bon à savoir

- Le livre est un fichier JSON sur votre ordinateur, au format des boutons « Enregistrer » et « Ouvrir » du site. Vous pouvez commencer un livre avec l'assistant et le finir dans le navigateur, ou l'inverse.
- L'assistant ne lit et n'écrit que les fichiers que vous nommez. Il ne remplace pas un PDF existant et ne crée pas un livre à la place d'un fichier existant sans votre accord.
- Un PDF ou une image de votre ordinateur que vous ajoutez est copié dans le fichier du livre, puis envoyé au service à la génération du PDF. Les [règles de confidentialité](privacy.md) s'appliquent.
- Les limites du site valent aussi ici : 300 articles au plus par PDF, et un livre plus gros est généré en volumes.
- Pour utiliser votre propre serveur Wikipedia2Book, donnez son adresse dans la variable d'environnement `WIKIPEDIA2BOOK_URL`.

<!-- {% endraw %} -->
