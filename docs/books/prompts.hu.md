---
title: Utasítások könyvkészítéshez
---

# Utasítások egy témakönyv elkészítéséhez

## 1. Telepítse a Wikipedia2Book MCP-kiszolgálót

Az MCP segítségével egy MI-asszisztens használni tudja a Wikipedia2Bookot. A számítógépére semmit sem kell telepítenie, és nem kell sem fiók, sem kulcs. A kiszolgáló címe:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, asztali gép, telefon): nyissa meg a beállításokat, majd a „Csatlakozók” részt, adjon hozzá egyéni csatlakozót, és illessze be a címet.
- **Claude Code**: futtassa ezt a parancsot.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Más asszisztensek**: adjon hozzá egy távoli MCP-kiszolgálót („Streamable HTTP” típus) ezzel a címmel, hitelesítés nélkül.

A kapcsolat ellenőrzéséhez kérdezze meg: „A Wikipedia2Book melyik verzióját használod?”

[Teljes útmutató](../mcp.html?lang=hu)

## 2. Illessze be az utasítást

Cserélje ki a szögletes zárójelben lévő két értéket.

```text
Készíts könyvet a következő témáról: [TÉMA], [NYELV] nyelven, a Wikipedia2Book (MCP) segítségével.

Tartalom
- Vedd fel a témához tartozó ÖSSZES Wikipédia-szócikket: indulj ki a fő
  szócikkekből, majd kövesd a hivatkozásaikat. Fajoknál, helyeknél vagy
  tárgyaknál törekedj a lehető legteljesebb listára.
- Hagyd ki a dátumokat, országokat, listákat, egyértelműsítő lapokat,
  azonosítókról szóló lapokat és minden témán kívülit. Ellenőrizd, hogy minden
  szócikk létezik, és nincs ismétlés.
- Ha a könyv meghaladja a szócikkek korlátját, oszd kötetekre.

Megjelenés
- Cím és alcím.
- Használj fejezeteket, ha segítenek rendezni a könyvet.
- Szerző: „Készítette: Wikipedia2Book - MCP”.
- Szöveg az első oldalon: néhány mondat a témáról és arról, miért érdekes.
- Bevezetés: 300–350 szó egyetlen oldalon arról, hogyan választottad ki a
  szócikkeket, hogyan épül fel a könyv, mik a korlátai és mi a licence.
  Csak azt írd le, ami erre a könyvre igaz.
- Egy szép fénykép a témáról az első oldalon, egy másik az utolsón (a fájllap
  címe a Wikipédián).
- Zárásként egy létező, a témához illő vers SZÖVEGE a Wikiforrásból, a
  címével, szerzőjével és forráscímével. Verset soha ne találj ki, ne vedd fel
  szócikként, és ellenőrizd, hogy a lap verssorokat tartalmaz, nem
  változatlistát. Ha nincs ilyen, mondd meg.

Átadás
- Add meg minden kötet PDF-linkjét és a könyvet megnyitó linket.
- Add meg minden könyv JSON- és YAML-fájlját is.
- Generálj legalább egy kötetet, és ellenőrizd, hogy hibátlan.
- Mondd meg őszintén, mi hiányzik, mit nem ellenőriztél, és mik a korlátok.
```

## 3. Adja hozzá a könyvet ehhez a könyvtárhoz

Claude Code-ban tegye hozzá:

```text
Mentsd a JSON- és YAML-fájlt a gmoulard/wikipedia2book tárhely docs/books
mappájába, adj hozzá egy kártyát a téma oldalához (ne a projekt README-jéhez):
a könyvet megnyitó kép, egy „Megnyitás” gomb és egy YAML-link, közvetlen
PDF-letöltési link nélkül, majd pushold a main ágra.
```

## Korlátok

- Az MCP-eszközök általában nem adják vissza egy Wikiforrás-lap szövegét. Az asszisztensnek más módon kell elolvasnia (webes hozzáférés), különben nem tudja bemásolni a verset.
- Egyetlen utasítás sem garantálja az „összes szócikket”: a hivatkozások követése kihagy lapokat, és témán kívülieket is behoz.
