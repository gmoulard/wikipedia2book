---
title: Pokyny pro knihy
---

# Pokyny pro vytvoření knihy na dané téma

## 1. Nainstalujte server MCP Wikipedia2Book

MCP umožňuje asistentovi s umělou inteligencí používat Wikipedia2Book. Nic se neinstaluje do počítače a nepotřebujete účet ani klíč. Adresa serveru:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, počítač, telefon): otevřete nastavení, potom „Konektory“, přidejte vlastní konektor a vložte adresu.
- **Claude Code**: spusťte tento příkaz.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Ostatní asistenti**: přidejte vzdálený server MCP (typ „Streamable HTTP“) s touto adresou a bez ověřování.

Spojení ověříte otázkou: „Jakou verzi Wikipedia2Book používáš?“

[Úplný návod](../mcp.html?lang=cs)

## 2. Vložte pokyn

Nahraďte dvě hodnoty v hranatých závorkách.

```text
Vytvoř knihu na téma [TÉMA] v jazyce [JAZYK] pomocí Wikipedia2Book (MCP).

Obsah
- Zahrň VŠECHNY články Wikipedie k tématu: začni hlavními články a sleduj jejich
  odkazy. U druhů, míst nebo předmětů hledej co nejúplnější seznam.
- Vyřaď data, státy, seznamy, rozcestníky, stránky identifikátorů a vše, co
  s tématem nesouvisí. Ověř, že každý článek existuje, bez duplicit.
- Pokud kniha překročí limit článků, rozděl ji na svazky.

Úprava
- Název a podtitul.
- Použij kapitoly, pokud pomohou knihu uspořádat.
- Autor: „Vygenerováno Wikipedia2Book - MCP“.
- Text na první straně: několik vět o tématu a jeho zajímavosti.
- Úvod: 300 až 350 slov na jedné straně, který vysvětlí výběr článků, uspořádání
  knihy, její meze a licenci. Piš jen to, co o této knize platí.
- Pěkný obrázek k tématu na první straně a jiný na poslední (adresa stránky
  souboru na Wikipedii).
- Na závěr TEXT existující básně k tématu z Wikizdrojů s názvem, autorem
  a adresou zdroje. Báseň nikdy nevymýšlej, nepřidávej ji jako článek a ověř, že
  stránka obsahuje verše, ne seznam verzí. Pokud žádná není, řekni to.

Předání
- Dej mi odkaz na PDF každého svazku a odkaz, který knihu otevře.
- Dodej také JSON a YAML každé knihy.
- Vygeneruj aspoň jeden svazek a zkontroluj, že je bez chyb.
- Upřímně řekni, co chybí, co nebylo ověřeno a jaké jsou meze.
```

## 3. Přidejte knihu do této knihovny

V Claude Code doplňte:

```text
Ulož JSON a YAML do docs/books repozitáře gmoulard/wikipedia2book,
přidej na stránku příslušného tématu (ne do README projektu) kartu: obrázek,
který otevře knihu, tlačítko „Otevřít“ a odkaz YAML, bez přímého odkazu na
stažení PDF,
a proveď push do main.
```

## Meze

- Nástroje MCP obvykle nevracejí text stránky z Wikizdrojů. Asistent ho musí umět přečíst jinak (přístup na web), jinak báseň nezkopíruje.
- Žádný pokyn nezaručí „všechny články“: sledování odkazů některé stránky vynechá a jiné, nesouvisející, přidá.
