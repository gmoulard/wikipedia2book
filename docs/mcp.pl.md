# Wikipedia2Book w asystencie AI (MCP)

Claude lub dowolny inny asystent obsługujący MCP może znaleźć strony, ułożyć książkę i podać link do pliku PDF. MCP (Model Context Protocol) to otwarty standard, który pozwala asystentowi AI korzystać z usług zewnętrznych.

## Połączenie

Podaj ten adres swojemu asystentowi. Niczego nie trzeba instalować, nie potrzeba też konta ani klucza.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (przeglądarka, komputer, telefon): otwórz ustawienia, następnie „Connectors”, dodaj własny łącznik i wklej adres.
- **Claude Code**: uruchom `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Inni asystenci**: dodaj zdalny serwer MCP (typ „Streamable HTTP”) z tym adresem i bez uwierzytelniania.

## Przykłady poleceń

- „Zrób książkę A5 o wulkanach Karaibów, z jednym rozdziałem na wyspę.”
- „Zrób PDF z tej strony książki Wikipedii: `https://fr.wikipedia.org/wiki/Livre:Animaux`.”
- „Dodaj do mojej książki strony, do których odsyła artykuł Wulkan, a potem podaj mi link ponownie.”

## Warto wiedzieć

- Asystent podaje link. Plik PDF powstaje po otwarciu linku, co przy dużej książce może potrwać kilka minut.
- Okładka i ostatnia strona otrzymują dwie pierwsze ilustracje z pierwszego artykułu. Możesz poprosić asystenta o inne obrazy lub o ich brak. Brakujący obraz jest pobierany z kolejnych artykułów.
- Link zawiera całą książkę: strony, rozdziały, teksty, okładkę i format. Serwer nie zachowuje kopii. Każdy, kto ma link, może wygenerować tę samą książkę.
- Link mieści około 250 artykułów z rozdziałami. Długie teksty zmniejszają tę liczbę.
- Obrazy i dokumenty muszą mieć adres internetowy. Aby dodać plik z komputera, skorzystaj ze [strony](https://wikipedia2book.toolforge.org/app).
- Ograniczenia strony obowiązują także tutaj: PDF zawiera najwyżej 300 artykułów, a większa książka powstaje w tomach. Obowiązuje [polityka prywatności](privacy.md) (po angielsku).
