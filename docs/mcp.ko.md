# AI 어시스턴트에서 Wikipedia2Book 사용하기 (MCP)

Claude 또는 MCP를 지원하는 다른 어시스턴트는 문서를 찾고, 책을 구성하고, PDF 링크를 줄 수 있습니다. MCP(Model Context Protocol)는 AI 어시스턴트가 외부 서비스를 사용할 수 있게 하는 개방형 표준입니다.

## 연결하기

이 주소를 어시스턴트에게 알려 주세요. 설치할 것이 없고, 계정이나 키도 필요하지 않습니다.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude**(웹, 컴퓨터, 휴대전화): 설정을 열고 "커넥터"에서 사용자 지정 커넥터를 추가한 뒤 주소를 붙여 넣으세요.
- **Claude Code**: `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp` 명령을 실행하세요.
- **다른 어시스턴트**: 이 주소로 원격 MCP 서버("Streamable HTTP" 유형)를 인증 없이 추가하세요.

## 요청 예시

- "카리브해의 화산에 관한 A5 책을 섬마다 한 장씩으로 만들어 줘."
- "이 위키백과 책 페이지를 PDF로 만들어 줘: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "화산 문서에서 링크된 문서들을 내 책에 추가하고 링크를 다시 줘."

## 알아 두기

- 어시스턴트가 링크를 줍니다. PDF는 링크를 열 때 만들어지며, 큰 책은 몇 분이 걸릴 수 있습니다.
- 링크에는 책 전체, 즉 문서, 장, 글, 표지, 판형이 들어 있습니다. 서버는 사본을 보관하지 않습니다. 링크가 있는 사람은 누구나 같은 책을 만들 수 있습니다.
- 링크 하나에는 장을 포함해 약 250개의 문서가 들어갑니다. 긴 글이 있으면 이 수가 줄어듭니다.
- 이미지와 문서 파일에는 인터넷 주소가 있어야 합니다. 컴퓨터에 있는 파일을 추가하려면 [웹사이트](https://wikipedia2book.toolforge.org/app)를 사용하세요.
- 웹사이트의 제한이 여기에도 적용됩니다. PDF 하나에는 최대 300개의 문서가 들어가고, 더 큰 책은 여러 권으로 만들어집니다. [개인정보 처리방침](privacy.md)(영어)이 적용됩니다.
