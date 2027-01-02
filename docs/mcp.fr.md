# Wikipedia2Book dans un assistant IA (MCP)

Claude, ou tout autre assistant compatible MCP, peut chercher les pages, organiser le livre et vous donner un lien vers le PDF. MCP (Model Context Protocol) est un standard ouvert qui permet à un assistant IA d'utiliser des services externes.

## Se connecter

Donnez cette adresse à votre assistant. Il n'y a rien à installer, et il ne faut ni compte ni clé.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, ordinateur, téléphone) : ouvrez les paramètres, puis « Connecteurs », ajoutez un connecteur personnalisé et collez l'adresse.
- **Claude Code** : lancez `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Autres assistants** : ajoutez un serveur MCP distant (type « Streamable HTTP ») avec cette adresse, sans authentification.

## Exemples de demandes

- « Fais un livre A5 sur les volcans des Caraïbes, avec un chapitre par île. »
- « Fais un PDF de cette page de livre Wikipédia : `https://fr.wikipedia.org/wiki/Livre:Animaux`. »
- « Ajoute à mon livre les pages liées à l'article Volcan, puis redonne-moi le lien. »

## Bon à savoir

- L'assistant vous donne un lien. Le PDF est généré quand vous ouvrez le lien, ce qui peut prendre plusieurs minutes pour un gros livre.
- La couverture et la dernière page reçoivent les deux premières images du premier article. Vous pouvez demander à l'assistant d'autres images, ou aucune. Une image manquante est prise dans les articles suivants.
- Le lien contient tout le livre : ses pages, ses chapitres, ses textes, sa couverture et son format. Le serveur n'en garde pas de copie. Toute personne qui a le lien peut générer le même livre.
- Un lien contient environ 250 articles avec leurs chapitres. De longs textes réduisent ce nombre.
- Les images et les documents doivent avoir une adresse internet. Pour ajouter un fichier de votre ordinateur, utilisez le [site](https://wikipedia2book.toolforge.org/app).
- Les limites du site valent aussi ici : 300 articles au plus par PDF, et un livre plus gros est généré en volumes. Les [règles de confidentialité](privacy.md) s'appliquent.
