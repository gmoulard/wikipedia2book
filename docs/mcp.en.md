# Wikipedia2Book in an AI assistant (MCP)

Claude, or any other assistant that supports MCP, can find the pages, organize the book and give you a link to the PDF. MCP (Model Context Protocol) is an open standard that lets an AI assistant use external services.

## Connect

Give this address to your assistant. You install nothing, and you need no account and no key.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, desktop, phone): open the settings, then "Connectors", add a custom connector and paste the address.
- **Claude Code**: run `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Other assistants**: add a remote MCP server (type "Streamable HTTP") with this address and no authentication.

## Examples of requests

- "Make an A5 book about volcanoes of the Caribbean, with one chapter per island."
- "Make a PDF of this Wikipedia book page: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Add the pages linked from the article Volcano to my book, then give me the link again."

## Good to know

- The assistant gives you a link. The PDF is generated when you open the link, which can take several minutes for a large book.
- The cover and the last page get the first two images of the first article. You can ask the assistant for other images, or none. A missing image is taken from the following articles.
- The link holds the whole book: its pages, chapters, texts, cover and format. The server keeps no copy. Anyone who has the link can generate the same book.
- A link holds about 250 articles with their chapters. Long texts reduce this number.
- Images and documents must have an internet address. To add a file from your computer, use the [website](https://wikipedia2book.toolforge.org/app).
- The limits of the website also apply here: a PDF holds 300 articles at most, and a larger book is generated in volumes. The [privacy policy](privacy.md) applies.
