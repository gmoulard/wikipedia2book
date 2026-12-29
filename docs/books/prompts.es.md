---
title: Instrucciones para libros
---

# Instrucciones para crear un libro sobre un tema

## 1. Instalar el servidor MCP de Wikipedia2Book

MCP permite que un asistente de IA use Wikipedia2Book. No instala nada en su ordenador y no necesita cuenta ni clave. Dirección del servidor:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, ordenador, teléfono): abra los ajustes, luego «Conectores», añada un conector personalizado y pegue la dirección.
- **Claude Code**: ejecute este comando.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Otros asistentes**: añada un servidor MCP remoto (tipo «Streamable HTTP») con esta dirección y sin autenticación.

Para comprobar la conexión, pregunte: «¿Qué versión de Wikipedia2Book usas?»

[Guía completa](../mcp.html?lang=es)

## 2. Pegar la instrucción

Sustituya los dos valores entre corchetes.

```text
Haz un libro sobre el tema: [TEMA], en [IDIOMA], con Wikipedia2Book (MCP).

Contenido
- Incluye TODOS los artículos de Wikipedia relacionados con el tema: parte de los
  artículos principales y sigue sus enlaces. Para especies, lugares u objetos,
  busca la lista más completa posible.
- Excluye fechas, países, listas, páginas de desambiguación, páginas de
  identificadores y todo lo ajeno al tema. Comprueba que cada artículo existe,
  sin duplicados.
- Si el libro supera el límite de artículos, divídelo en tomos.

Presentación
- Título y subtítulo.
- Usa capítulos cuando ayuden a organizar el libro (territorios, familias, temas,
  o lo esencial primero).
- Autor: «Generado por Wikipedia2Book - MCP».
- Nota de cubierta en la primera página: unas frases sobre el tema y su interés.
- Introducción: entre 300 y 350 palabras, en una sola página, que explique la
  elección de los artículos, la organización del libro, sus límites y su
  licencia. Escribe solo lo que sea cierto para este libro.
- Una foto bonita del tema en la primera página y otra distinta en la última
  (dirección de la página del archivo en Wikipedia).
- Como conclusión, el TEXTO de un poema existente sobre el tema, tomado de
  Wikisource, con título, autor y dirección de la fuente. No escribas nunca un
  poema, no lo añadas como artículo y comprueba que la página contiene los versos
  y no una lista de versiones. Si no hay ninguno, dilo.

Entrega
- Dame el enlace PDF de cada tomo y el enlace que abre el libro.
- Entrega también el JSON y el YAML de cada libro.
- Genera al menos un tomo para comprobar que no hay errores.
- Di con sinceridad qué falta, qué no se ha comprobado y los límites.
```

## 3. Añadir el libro a esta biblioteca

Con Claude Code, añada:

```text
Guarda el JSON y el YAML en docs/books del repositorio gmoulard/wikipedia2book,
añade a la página de su tema (no al README del proyecto) una ficha: una foto que
abre el libro, un botón «Abrir» y un enlace YAML, sin enlace de descarga directa
del PDF,
y haz push a main.
```

## Límites

- Las herramientas MCP normalmente no devuelven el texto de una página de Wikisource. El asistente necesita otra forma de leerla (acceso a la web); si no, no puede copiar el poema.
- Ninguna instrucción garantiza «todos los artículos»: seguir los enlaces omite páginas y trae otras ajenas al tema.
