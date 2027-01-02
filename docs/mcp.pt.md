# Wikipedia2Book num assistente de IA (MCP)

O Claude, ou qualquer outro assistente compatível com MCP, pode procurar as páginas, organizar o livro e dar-lhe um link para o PDF. O MCP (Model Context Protocol) é um padrão aberto que permite a um assistente de IA usar serviços externos.

## Ligar

Dê este endereço ao seu assistente. Não é preciso instalar nada, nem ter conta ou chave.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, computador, telefone): abra as definições, depois "Conectores", adicione um conector personalizado e cole o endereço.
- **Claude Code**: execute `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Outros assistentes**: adicione um servidor MCP remoto (tipo "Streamable HTTP") com este endereço e sem autenticação.

## Exemplos de pedidos

- "Faz um livro A5 sobre os vulcões das Caraíbas, com um capítulo por ilha."
- "Faz um PDF desta página de livro da Wikipédia: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Adiciona ao meu livro as páginas ligadas a partir do artigo Vulcão e dá-me o link outra vez."

## Bom saber

- O assistente dá-lhe um link. O PDF é gerado quando abre o link, o que pode demorar vários minutos para um livro grande.
- A capa e a última página recebem as duas primeiras imagens do primeiro artigo. Pode pedir ao assistente outras imagens, ou nenhuma. Uma imagem em falta é tirada dos artigos seguintes.
- O link contém o livro inteiro: páginas, capítulos, textos, capa e formato. O servidor não guarda nenhuma cópia. Qualquer pessoa que tenha o link pode gerar o mesmo livro.
- Um link contém cerca de 250 artigos com os seus capítulos. Textos longos reduzem este número.
- As imagens e os documentos devem ter um endereço na internet. Para adicionar um ficheiro do seu computador, use o [site](https://wikipedia2book.toolforge.org/app).
- Os limites do site também se aplicam aqui: um PDF contém no máximo 300 artigos e um livro maior é gerado em volumes. Aplica-se a [política de privacidade](privacy.md) (em inglês).
