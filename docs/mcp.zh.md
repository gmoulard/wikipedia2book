# 在 AI 助手中使用 Wikipedia2Book（MCP）

Claude 或任何支持 MCP 的助手都可以查找页面、编排图书，并给您一个 PDF 链接。MCP（Model Context Protocol）是一项开放标准，让 AI 助手能够使用外部服务。

## 连接

把这个地址交给您的助手。无需安装任何东西，也不需要账号或密钥。

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude**（网页、电脑、手机）：打开设置，进入“Connectors”，添加自定义连接器并粘贴该地址。
- **Claude Code**：运行 `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **其他助手**：用这个地址添加一个远程 MCP 服务器（类型为“Streamable HTTP”），无需身份验证。

## 请求示例

- “做一本关于加勒比海火山的 A5 图书，每个岛一章。”
- “把这个维基百科图书页面做成 PDF：`https://fr.wikipedia.org/wiki/Livre:Animaux`。”
- “把条目‘火山’中链接的页面加入我的书，然后重新给我链接。”

## 须知

- 助手会给您一个链接。打开链接时才会生成 PDF，大部头的书可能需要几分钟。
- 封面和末页使用第一篇条目的前两张图片。您可以让助手换用其他图片，或不使用图片。缺少的图片从后续条目中选取。
- 链接包含整本书：页面、章节、文字、封面和版式。服务器不保留副本。任何拥有该链接的人都可以生成同一本书。
- 一个链接大约可容纳 250 个条目及其章节。较长的文字会减少这个数量。
- 图片和文档必须有互联网地址。要添加您电脑上的文件，请使用[网站](https://wikipedia2book.toolforge.org/app)。
- 网站的限制在这里同样适用：一个 PDF 最多包含 300 个条目，更大的书会分卷生成。[隐私政策](privacy.md)（英文）适用。
