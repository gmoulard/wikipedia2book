# Wikipedia2Book en un asistente de IA (MCP)

Claude, o cualquier otro asistente compatible con MCP, puede buscar las páginas, organizar el libro y darle un enlace al PDF. MCP (Model Context Protocol) es un estándar abierto que permite a un asistente de IA usar servicios externos.

## Conectarse

Dé esta dirección a su asistente. No hay que instalar nada y no hace falta cuenta ni clave.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, ordenador, teléfono): abra los ajustes, luego «Conectores», añada un conector personalizado y pegue la dirección.
- **Claude Code**: ejecute `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Otros asistentes**: añada un servidor MCP remoto (tipo «Streamable HTTP») con esta dirección y sin autenticación.

## Ejemplos de peticiones

- «Haz un libro A5 sobre los volcanes del Caribe, con un capítulo por isla.»
- «Haz un PDF de esta página de libro de Wikipedia: `https://fr.wikipedia.org/wiki/Livre:Animaux`.»
- «Añade a mi libro las páginas enlazadas desde el artículo Volcán y dame de nuevo el enlace.»

## Conviene saber

- El asistente le da un enlace. El PDF se genera cuando usted abre el enlace, lo que puede tardar varios minutos si el libro es grande.
- La portada y la última página reciben las dos primeras imágenes del primer artículo. Puede pedir al asistente otras imágenes o ninguna. Si falta una imagen, se toma de los artículos siguientes.
- El enlace contiene todo el libro: sus páginas, capítulos, textos, cubierta y formato. El servidor no guarda ninguna copia. Cualquier persona que tenga el enlace puede generar el mismo libro.
- Un enlace contiene unos 250 artículos con sus capítulos. Los textos largos reducen este número.
- Las imágenes y los documentos deben tener una dirección de internet. Para añadir un archivo de su ordenador, use el [sitio web](https://wikipedia2book.toolforge.org/app).
- Los límites del sitio web también se aplican aquí: un PDF contiene como máximo 300 artículos y un libro más grande se genera en volúmenes. Se aplica la [política de privacidad](privacy.md) (en inglés).
