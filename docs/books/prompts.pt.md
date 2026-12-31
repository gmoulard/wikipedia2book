---
title: Instruções para livros
---

# Instruções para fazer um livro sobre um tema

## 1. Instalar o servidor MCP do Wikipedia2Book

O MCP permite que um assistente de IA use o Wikipedia2Book. Não instala nada no seu computador e não precisa de conta nem de chave. Endereço do servidor:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, computador, telefone): abra as definições, depois «Conectores», adicione um conector personalizado e cole o endereço.
- **Claude Code**: execute este comando.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Outros assistentes**: adicione um servidor MCP remoto (tipo «Streamable HTTP») com este endereço e sem autenticação.

Para verificar a ligação, pergunte: «Que versão do Wikipedia2Book estás a usar?»

[Guia completo](../mcp.html?lang=pt)

## 2. Colar a instrução

Substitua os dois valores entre parênteses retos.

```text
Faz um livro sobre o tema: [TEMA], em [LÍNGUA], com o Wikipedia2Book (MCP).

Conteúdo
- Inclui TODOS os artigos da Wikipédia relacionados com o tema: parte dos artigos
  principais e segue as suas ligações. Para espécies, lugares ou objetos, procura
  a lista mais completa possível.
- Exclui datas, países, listas, páginas de desambiguação, páginas de
  identificadores e tudo o que for alheio ao tema. Verifica que cada artigo
  existe, sem duplicados.
- Se o livro ultrapassar o limite de artigos, divide-o em volumes.

Apresentação
- Título e subtítulo.
- Usa capítulos quando ajudarem a organizar o livro (territórios, famílias,
  temas, ou o essencial primeiro).
- Autor: «Gerado pelo Wikipedia2Book - MCP».
- Nota de capa na primeira página: algumas frases sobre o tema e o seu interesse.
- Introdução: entre 300 e 350 palavras, numa só página, que explique a escolha
  dos artigos, a organização do livro, os seus limites e a sua licença. Escreve
  apenas o que for verdade para este livro.
- Uma bela foto do tema na primeira página e outra diferente na última (endereço
  da página do ficheiro na Wikipédia).
- Como conclusão, o TEXTO de um poema existente sobre o tema, retirado do
  Wikisource, com título, autor e endereço da fonte. Nunca escrevas tu um poema,
  não o adiciones como artigo e verifica que a página contém os versos e não uma
  lista de versões. Se não houver nenhum, di-lo.

Entrega
- Dá-me o link do PDF de cada volume e o link que abre o livro.
- Entrega também o JSON e o YAML de cada livro.
- Gera pelo menos um volume para verificar que não há erros.
- Diz com honestidade o que falta, o que não foi verificado e os limites.
```

## 3. Adicionar o livro a esta biblioteca

Com o Claude Code, acrescente:

```text
Guarda o JSON e o YAML em docs/books do repositório gmoulard/wikipedia2book,
adiciona à página do seu tema (não ao README do projeto) um cartão: uma foto que
abre o livro, um botão «Abrir» e um link YAML, sem link de transferência direta
do PDF, e faz push para main.
```

## Limites

- As ferramentas MCP normalmente não devolvem o texto de uma página do Wikisource. O assistente precisa de outra forma de a ler (acesso à web); sem isso, não pode copiar o poema.
- Nenhuma instrução garante «todos os artigos»: seguir as ligações deixa escapar páginas e traz outras alheias ao tema.
