---
title: Prompts pour les livres
---

# Prompts pour faire un livre sur un thème

## 1. Installer le serveur MCP de Wikipedia2Book

MCP permet à un assistant IA d'utiliser Wikipedia2Book. Vous n'installez rien sur votre ordinateur, et il ne faut ni compte ni clé. Adresse du serveur :

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, ordinateur, téléphone) : ouvrez les réglages, puis « Connecteurs », ajoutez un connecteur personnalisé et collez l'adresse.
- **Claude Code** : lancez cette commande.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Autres assistants** : ajoutez un serveur MCP distant (type « Streamable HTTP ») avec cette adresse, sans authentification.

Pour vérifier la connexion, demandez : « Quelle version de Wikipedia2Book utilises-tu ? »

[Guide complet](../mcp.html?lang=fr)

## 2. Coller le prompt

Remplacez les deux valeurs entre crochets.

```text
Fais un livre sur le thème : [THÈME], en [LANGUE], avec Wikipedia2Book (MCP).

Contenu
- Mets TOUS les articles Wikipédia concernés par le sujet : pars des articles
  principaux, puis suis leurs liens. Pour des espèces, des lieux ou des objets,
  vise la liste la plus complète possible.
- Écarte les dates, pays, listes, pages d'homonymie, pages d'identifiants et tout
  ce qui est hors sujet. Vérifie que chaque article existe, sans doublon.
- Si le livre dépasse la limite d'articles, découpe-le en tomes.

Présentation
- Titre et sous-titre.
- Utilise des chapitres quand cela aide à organiser le livre (territoires,
  familles, thèmes, ou l'essentiel d'abord).
- Auteur : « Généré par Wikipedia2Book - MCP ».
- Note de couverture en première page : quelques phrases sur le sujet et ce qui
  fait son intérêt.
- Introduction : entre 300 et 350 mots, sur une seule page, qui explique le choix
  des articles, l'organisation du livre, ses limites et sa licence. N'écris que
  ce qui est vrai pour ce livre.
- Une belle photo du sujet en première page et une autre, différente, en dernière
  page (adresse de la page du fichier sur Wikipédia).
- En conclusion, le TEXTE d'un poème existant sur le thème, pris sur Wikisource,
  avec son titre, son auteur et l'adresse de la source. N'écris jamais de poème
  toi-même, ne le mets pas comme article, et vérifie que la page contient bien
  les vers et non une liste de versions. S'il n'y en a pas, dis-le.

Rendu
- Donne-moi le lien PDF de chaque tome et le lien pour ouvrir le livre.
- Fournis aussi le JSON et le YAML de chaque livre.
- Génère au moins un tome pour vérifier qu'il n'y a pas d'erreur.
- Dis honnêtement ce qui manque, ce qui n'a pas été vérifié et les limites.
```

## 3. Ajouter le livre à cette bibliothèque

Avec Claude Code, ajoutez :

```text
Enregistre le JSON et le YAML dans docs/books du dépôt gmoulard/wikipedia2book,
ajoute à la page de son thème (pas au README du projet) une carte : une photo
qui ouvre le livre, un bouton « Ouvrir » et un lien YAML, sans lien de
téléchargement direct du PDF,
puis pousse sur main.
```

## Limites

- Les outils MCP ne rendent en général pas le texte d'une page Wikisource. L'assistant a besoin d'un autre moyen de la lire (accès au web), sinon il ne peut pas copier le poème.
- Aucun prompt ne garantit « tous les articles » : suivre les liens oublie des pages et en ramène hors sujet.
