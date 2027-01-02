# Wikipedia2Book in un assistente IA (MCP)

Claude, o qualsiasi altro assistente compatibile con MCP, può cercare le pagine, organizzare il libro e darti un link al PDF. MCP (Model Context Protocol) è uno standard aperto che permette a un assistente IA di usare servizi esterni.

## Collegarsi

Dai questo indirizzo al tuo assistente. Non c'è nulla da installare e non servono né account né chiave.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, computer, telefono): apri le impostazioni, poi "Connettori", aggiungi un connettore personalizzato e incolla l'indirizzo.
- **Claude Code**: esegui `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Altri assistenti**: aggiungi un server MCP remoto (tipo "Streamable HTTP") con questo indirizzo e senza autenticazione.

## Esempi di richieste

- "Crea un libro A5 sui vulcani dei Caraibi, con un capitolo per isola."
- "Crea un PDF di questa pagina di libro di Wikipedia: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Aggiungi al mio libro le pagine collegate dalla voce Vulcano, poi ridammi il link."

## Buono a sapersi

- L'assistente ti dà un link. Il PDF viene generato quando apri il link, e per un libro grande possono servire diversi minuti.
- La copertina e l'ultima pagina ricevono le prime due immagini del primo articolo. Può chiedere all'assistente altre immagini, o nessuna. Un'immagine mancante viene presa dagli articoli successivi.
- Il link contiene tutto il libro: pagine, capitoli, testi, copertina e formato. Il server non ne conserva alcuna copia. Chiunque abbia il link può generare lo stesso libro.
- Un link contiene circa 250 voci con i loro capitoli. Testi lunghi riducono questo numero.
- Le immagini e i documenti devono avere un indirizzo internet. Per aggiungere un file dal tuo computer, usa il [sito](https://wikipedia2book.toolforge.org/app).
- I limiti del sito valgono anche qui: un PDF contiene al massimo 300 voci e un libro più grande viene generato in volumi. Si applica l'[informativa sulla privacy](privacy.md) (in inglese).
