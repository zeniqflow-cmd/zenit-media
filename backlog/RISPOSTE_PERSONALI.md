# Risposte personali ai commenti "ZEN + dato" (Gianni, 15/12/2026)

Le usa il Community manager (22:43) per rispondere sotto i Reel. Regole in backlog/REGOLE_ZENITH.md, sezione "Commentare conviene a chi commenta".
Sempre: calcolo in Python, tono da amica, una risposta breve (massimo 3 frasi), "indicativo", chiusura "Esempio didattico. Non è consulenza finanziaria.". Mai nomi di banche, prodotti, titoli o fondi. Se il dato è sensibile (IBAN, codice fiscale, nome della banca) non lo ripeti e suggerisci di cancellarlo.

## Dati in uso (aggiornare l'11 di ogni mese: Redattore)
- TAEG medio nuovi mutui per la casa: **4,16%** (ottobre 2026). TAEG medio nuovo credito al consumo: **10,84%** (ottobre 2026).
- Fonte: Banca d'Italia, Banche e moneta: serie nazionali, 10/12/2026 (dati provvisori). Se bancaditalia.it non si apre: `https://data-api.ecb.europa.eu/service/data/MIR/M.IT.B.A2C+A2B.A.C.A.2250.EUR.N?lastNObservations=1&format=csvdata` (fonte IT2 = Banca d'Italia), letto con Apify `apify--web-fetch` se il proxy blocca.
- Regole fisse: rata entro un terzo del reddito netto; la banca finanzia di solito fino all'80% del valore di perizia (Banca d'Italia, L'economia per tutti, pagina "Mutuo ipotecario", letta il 15/12/2026).
- Dopo l'aggiornamento cambiare anche TAEG_MUTUO, TAEG_CONSUMO e MESE_DATI in tools/risposta_rata.py.

## Modelli per Reel
- **#3 Scarica, Dividi, Scegli (15/12)** · dato: il desiderio da ridurre · risposta: un primo passo concreto per ridurlo di metà il mese prossimo (es. "Abbonamenti: tieni quello che usi di più e metti in pausa gli altri per un mese"), più il PDF.
- **#4 ETF o estinguere il mutuo (16/12)** · dato: TAEG del mutuo e anni che mancano · risposta: quanti interessi si evitano rimborsando 1.000 € in anticipo e tenendo la stessa rata (calcolo in Python con rata costante; dire che dipende dal contratto e dalle penali, che per i mutui prima casa di solito non ci sono: verificare la norma prima di scriverlo, altrimenti toglierlo).
- **#5 Quanto ti presta la banca? Rata, Anni, Anticipo (17/12)** · dato: stipendio netto (ed eventuali rate già in corso) · risposta: `python3 tools/risposta_rata.py <netto> [--rate <rate già pagate>]`, testo pronto.
- **#6 Compra ora, paghi dopo: Lista, Tetto, Attesa (18/12)** · dato: stipendio netto e totale delle rate che paga ogni mese · risposta: quota delle rate sul netto calcolata in Python (rate ÷ netto, arrotondata) e se è sotto o sopra un terzo (riferimento indicativo: Banca d'Italia, Economia per tutti, rata entro un terzo del reddito disponibile), più l'invito a fissare il proprio tetto con il PDF. Sempre "indicativo"; mai nominare app, negozi o finanziarie, mai dire di fare o non fare un acquisto. (Aggiunto dal Revisore il 17/12: mancava.)
- **Regali di Natale (19/12)** · dato: budget totale e numero di persone · risposta: divisione in 3 fasce (persone vicine, amici, pensierini) con le cifre per persona.
- **Fondo vacanze (18/12)** · dato: costo del viaggio e mese di partenza · risposta: quanto mettere da parte ogni mese da gennaio (costo diviso i mesi che mancano), con il consiglio del bonifico automatico del Metodo Zen #2.
- **Mutuo con 1.650 € senza anticipo (20/12, puntata 2 della serie)** · dato: stipendio netto · risposta come il #5, più la frase sulla garanzia pubblica per giovani solo se verificata quel giorno sulla pagina Consap.
- **Abbonamenti dell'anno nuovo (21/12)** · dato: gli abbonamenti e quanto costano al mese · risposta: la spesa in un anno (somma per 12) e quale mettere in pausa per primo (quello usato meno, scelto da chi commenta).
- **#7 Busta paga: Sopra, In mezzo, In fondo (19/12)** · dato: la voce della busta paga che non si capisce · risposta: cos'è in una riga, solo da fonti INPS, Agenzia delle Entrate, MEF o dalla legge su Normattiva; se la voce dipende dal contratto o dall'azienda, dirlo e suggerire di chiedere all'ufficio del personale. Mai chiedere o ripetere cifre, nome dell'azienda o dati personali.
- **#8 La tredicesima: Decidi, Sposta, Goditi (20/12)** · dato: la tredicesima (netta, anche approssimativa) e la quota che vuole mettere da parte (in euro o come parte: metà, un terzo…) · risposta: le due cifre calcolate in Python, "X € sul conto a parte il giorno stesso, Y € da spendere sereno", più il consiglio di mettere un promemoria per il giorno di paga. Se manca la quota, chiedi solo quella ("quanto vuoi mettere da parte?"): la quota la sceglie chi commenta, mai noi. Sempre "indicativo"; mai nominare banche, conti o prodotti.

Se un Reel nuovo non ha il suo modello, il Regista lo aggiunge qui prima di mettere il Reel in coda.
