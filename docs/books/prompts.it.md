---
title: Prompt per i libri
---

# Prompt per creare un libro su un tema

## 1. Installare il server MCP di Wikipedia2Book

MCP permette a un assistente IA di usare Wikipedia2Book. Non si installa nulla sul computer e non servono né account né chiave. Indirizzo del server:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, computer, telefono): apri le impostazioni, poi «Connettori», aggiungi un connettore personalizzato e incolla l'indirizzo.
- **Claude Code**: esegui questo comando.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Altri assistenti**: aggiungi un server MCP remoto (tipo «Streamable HTTP») con questo indirizzo e senza autenticazione.

Per verificare la connessione, chiedi: «Quale versione di Wikipedia2Book stai usando?»

[Guida completa](../mcp.html?lang=it)

## 2. Incollare il prompt

Sostituisci i due valori tra parentesi quadre.

```text
Crea un libro sul tema: [TEMA], in [LINGUA], con Wikipedia2Book (MCP).

Contenuto
- Inserisci TUTTE le voci di Wikipedia che riguardano l'argomento: parti dalle
  voci principali e segui i loro collegamenti. Per specie, luoghi o oggetti,
  punta all'elenco più completo possibile.
- Escludi date, paesi, liste, pagine di disambiguazione, pagine di identificatori
  e tutto ciò che è fuori tema. Verifica che ogni voce esista, senza doppioni.
- Se il libro supera il limite di voci, dividilo in volumi.

Presentazione
- Titolo e sottotitolo.
- Usa i capitoli quando aiutano a organizzare il libro (territori, famiglie,
  temi, o prima l'essenziale).
- Autore: «Generato da Wikipedia2Book - MCP».
- Nota di copertina nella prima pagina: alcune frasi sull'argomento e sul suo
  interesse.
- Introduzione: tra 300 e 350 parole, in una sola pagina, che spieghi la scelta
  delle voci, l'organizzazione del libro, i suoi limiti e la licenza. Scrivi solo
  ciò che è vero per questo libro.
- Una bella foto del soggetto nella prima pagina e un'altra, diversa, nell'ultima
  (indirizzo della pagina del file su Wikipedia).
- Come conclusione, il TESTO di una poesia esistente sul tema, presa da
  Wikisource, con titolo, autore e indirizzo della fonte. Non scrivere mai una
  poesia, non aggiungerla come voce e verifica che la pagina contenga i versi e
  non un elenco di versioni. Se non ce n'è, dillo.

Consegna
- Dammi il link PDF di ogni volume e il link che apre il libro.
- Fornisci anche il JSON e lo YAML di ogni libro.
- Genera almeno un volume per controllare che non ci siano errori.
- Di' onestamente che cosa manca, che cosa non è stato verificato e i limiti.
```

## 3. Aggiungere il libro a questa biblioteca

Con Claude Code, aggiungi:

```text
Salva il JSON e lo YAML in docs/books del repository gmoulard/wikipedia2book,
aggiungi alla pagina del suo tema (non al README del progetto) una scheda: una
foto che apre il libro, un pulsante «Apri» e un collegamento YAML, senza link di
download diretto del PDF,
poi fai push su main.
```

## Limiti

- Gli strumenti MCP di solito non restituiscono il testo di una pagina di Wikisource. L'assistente ha bisogno di un altro modo per leggerla (accesso al web), altrimenti non può copiare la poesia.
- Nessun prompt garantisce «tutte le voci»: seguire i collegamenti tralascia alcune pagine e ne porta altre fuori tema.
