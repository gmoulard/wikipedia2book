# Pomoc: co można wpisać w polu „Zbuduj książkę”?

<!-- {% raw %} -->

Pole pierwszego etapu przyjmuje znacznie więcej niż tytuł artykułu: adres, całą książkę, listę stron albo tekst strony książki. Wpisz lub wklej to, co chcesz dodać, a potem kliknij „Dodaj”. Dodane strony pojawiają się pod polem; ułożysz je w następnym etapie.

## W skrócie

| Chcesz dodać… | Wpisz… | Przykład |
|---|---|---|
| artykuł, którego tytuł znasz | jego tytuł | `Montagne Pelée` |
| konkretną stronę | jej adres | `https://fr.wikipedia.org/wiki/Épaves_de_la_rade_de_Saint-Pierre` |
| artykuł w innym języku | kod języka, dwukropek, tytuł | `nl:Rotterdam` |
| stronę innego projektu Wikimedia | prefiks projektu, potem tytuł | `voy:en:Lyon` |
| obraz, PDF lub stronę internetową z innej witryny albo plik z Wikimedia Commons | jego adres: staje się dokumentem książki, oznaczonym „Adres internetowy” | `https://commons.wikimedia.org/wiki/File:Montagne_Pelée_1902.jpg` |
| całą książkę | adres jej spisu treści lub strony książki | `https://fr.wikibooks.org/wiki/Cosmologie` |
| kilka stron naraz | jedną stronę w wierszu | zobacz „Kilka stron naraz” |
| książkę przygotowaną na stronie „Książka:” | tekst tej strony | zobacz „Wklejanie tekstu strony książki” |

## Wyszukiwanie artykułu

- Wpisz kilka liter: pod polem pojawią się podpowiedzi.
- Lista obok pola wybiera język Wikipedii, w którym szukasz. Przy „Wszystkie” tytuł jest szukany w każdym języku z listy, a każdy wynik pokazuje swój język.
- Jeśli tytuł dokładnie odpowiada artykułowi, zostaje on od razu dodany. Tytuł będący przekierowaniem dodaje artykuł docelowy: `Napoléon Bonaparte` dodaje „Napoléon Ier”.
- W przeciwnym razie pod polem pojawiają się wyniki wyszukiwania: kliknij właściwy.
- Dla pierwszego dodanego artykułu jego wstęp i twórca strony są proponowane jako wstęp i autor książki w etapie Wydanie. Możesz je zmienić.

## Strony w innym języku lub z innego projektu

Pełny adres zawsze działa, na przykład `https://fr.wikivoyage.org/wiki/Lyon`. Przed tytułem możesz postawić prefiks języka, prefiks projektu albo oba:

| Projekt | Prefiks | Przykład |
|---|---|---|
| Wikipedia w innym języku | kod języka | `nl:Rotterdam` |
| Wikiźródła | `s:` | `s:Les Misérables` |
| Wikibooks | `b:` | `b:Cosmologie` |
| Wikipodróże | `voy:` | `voy:en:Lyon` |
| Wikiwersytet | `v:` | `v:Python` |
| Wikicytaty | `q:` | `q:Victor Hugo` |
| Wikisłownik | `wikt:` | `fr:wikt:chat` |
| Wikinews | `n:` | `n:Accueil` |

Bez kodu języka używany jest język wybrany obok pola. Kolejność prefiksów nie ma znaczenia. Każda strona zachowuje na swojej karcie nazwę projektu i język.

## Całe książki

- **Strona książki Wikipedii**: wpisz jej adres lub nazwę, na przykład `Utilisateur:Alexbzh972/Livres/Martinique`. Wszystkie jej artykuły są dodawane w kolejności strony, z rozdziałami, tytułem i podtytułem.
- **Kompilacja Wikibooks**: wpisz adres kompilacji, na przykład `https://fr.wikibooks.org/wiki/Wikilivres:Compilations/Programmation_C`. Jej strony są dodawane w kolejności listy, jak dla strony książki Wikipedii.
- **Książka Wikibooks lub dzieło z Wikiźródeł**: wpisz adres lub tytuł spisu treści, na przykład `https://fr.wikibooks.org/wiki/Cosmologie` lub `s:Les Misérables`. Okno zapyta, czego chcesz:
  - „Całą książkę”: wszystkie jej strony, ułożone w rozdziały;
  - „Całą książkę i jej spis treści”: to samo, ze spisem treści na początku;
  - „Tylko tę stronę”: sam spis treści;
  - „Anuluj”: nic nie zostaje dodane.
- **Wersja do druku Wikibooks**: wpisz adres strony „wersji do druku” książki, na przykład `https://fr.wikibooks.org/wiki/Programmation_C/Version_imprimable`. Jeśli ta strona jest napisana ręcznie, jej strony są dodawane z jednym rozdziałem na nagłówek; jeśli powstaje ze spisu treści, otwiera się okno wyboru książki.
- **Szablon nawigacyjny**: wpisz nazwę lub adres szablonu, na przykład `Modèle:Palette …` (lub `en:Template:…` po angielsku); mały link w nagłówku szablonu („p”, „podgląd”) prowadzi do tej strony. Wszystkie jego artykuły są dodawane w kolejności szablonu, a jego grupy stają się rozdziałami. Nazwa szablonu staje się tytułem książki tylko wtedy, gdy książka jest jeszcze pusta.

## Kilka stron naraz

Wklej listę, jedną stronę w wierszu (aby zacząć nowy wiersz podczas pisania, użyj Shift+Enter). Każdy wiersz może być tytułem, adresem lub stroną z prefiksem, a także linkiem wiki, linkiem Markdown albo elementem listy numerowanej lub punktowanej:

```
[[Brest]]
[[nl:Amsterdam]]
[Suchet](https://fr.wikipedia.org/wiki/Suchet_(navire))
1. Lorient
* Concarneau
[[voy:en:Lyon]]
fr:wikt:chat
```

Na końcu komunikat podaje, ile stron dodano, ile już było w książce i ilu nie znaleziono. Nieznalezione wiersze zostają w polu, by można je poprawić. Spis treści książki na liście otwiera opisane wyżej okno wyboru.

## Wklejanie tekstu strony książki

Możesz wkleić zawartość strony Wikipedii „Książka:”: `== … ==` daje tytuł, `=== … ===` podtytuł, każdy wiersz `;` zaczyna rozdział, a każdy link `[[…]]` dodaje artykuł.

```
== Ports bretons ==
=== Guide des ports ===
:[[Brest]]
;Finistère
:[[Concarneau]]
:[[Douarnenez]]
;Morbihan
:[[Lorient]]
```

Tekst wersji do druku Wikibooks, złożony z dołączeń `{{:…}}`, jest przyjmowany w ten sam sposób: każdy nagłówek `= … =` staje się rozdziałem.

## Otwieranie zapisanej lub udostępnionej książki

- Przycisk „Zapisz” pobiera książkę do pliku; przycisk „Otwórz” wczytuje ją później. Na serwerze nic nie jest przechowywane: ten plik to Twoja jedyna kopia zapasowa.
- Link w postaci `https://wikipedia2book.toolforge.org/?json=https://…` otwiera książkę zapisaną w sieci (tylko adresy `https://`).
- Link w postaci `https://wikipedia2book.toolforge.org/?source=…` dodaje swoje źródła tak, jakbyś je wpisał: wygodne do udostępniania wyboru stron.

## Czego pole nie przyjmuje

- stron, które nie są stronami z treścią (dyskusje, pomoc lub strony społeczności);
- stron, które nie istnieją.

Komunikat o błędzie wyjaśnia, co jest nie tak. Pochodzi z serwera i pozostaje po francusku, niezależnie od języka interfejsu.

## Co dalej?

- **Układ**: ułóż strony, utwórz rozdziały, dodaj własne obrazy lub pliki PDF, podziel książkę na tomy. Powyżej 300 artykułów książka jest dzielona na tomy automatycznie.
- **Wydanie**: tytuł, okładka, obrazy tła, spis treści, format strony i marginesy.
- **Utwórz PDF**: każdy artykuł jest brany w takiej postaci, w jakiej drukuje go Wikipedia, a całość tworzy jedną książkę gotową do druku.

<!-- {% endraw %} -->
