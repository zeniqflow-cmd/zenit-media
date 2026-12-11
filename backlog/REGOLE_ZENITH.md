# Regole operative ZenithDigital (lette da tutte le attività automatiche)

## Squadra
- Redattore (7:17, unica notifica del mattino), Regista (12:37 mar/gio/sab, Reel), Revisore (18:31, può bloccare il post), Pubblicatore (19:00), Formazione (19:43), Stratega + recap (21:47, unica notifica della sera), Analista (22:23 lun-ven, post del giorno dopo), Community manager (22:43), Animatore (su richiesta di Gianni o del Regista: personaggi e movimenti dei Reel).
- Notifiche a Gianni SOLO da Redattore, Regista e Stratega+recap. Tutti gli altri scrivono esiti e problemi nel diario: il recap serale li riporta.
- PRIMA di lavorare, ognuno legge backlog/MARKETING.md e applica le direttive dello Stratega. Dopo il lavoro, ognuno aggiunge in fondo a backlog/DIARIO_SQUADRA.md una riga: data, ruolo, cosa ha fatto, un dubbio o una proposta per gli altri.

## Pubblico e tono
- Investitori e risparmiatori italiani, soprattutto giovani.
- **Pilastro fisso (Gianni, 11/12/2026): l'AI per ottimizzare e automatizzare la finanza personale**, in Reel e caroselli, almeno una volta a settimana. Solo strumenti e funzioni verificati su fonti ufficiali; l'AI aiuta a capire e organizzare, non sceglie investimenti né promette guadagni. Concetti di alta finanza spiegati in modo semplice: forti ma chiari. Mai consigli "da bambini".
- Numeri sempre ricalcolati in Python; scenari ipotetici dichiarati come tali. Mai promesse di guadagno ("da 10k a 100k" solo come esempio matematico con ipotesi e rischi esplicitati).

## Ogni post (carosello o Reel)
- Didascalia con DOMANDA da commentare (1 riga, specifica, facile) + "Commenta ZEN e ti mando in privato il regalo: <titolo PDF>".
- Regalo: PDF didattico specifico del post, generato con `python3 tools/regalo_pdf.py regali/src_<data>_<slug>.txt regali/<data>_<slug>.pdf`, aggiunto IN CIMA alla tabella di regali/README.md.
- Hashtag: 5-8, specifici, tutti con #. Le parole chiave nella prima riga contano di più (vedi MARKETING.md).
- Carosello: file alt.txt con una descrizione per slide (testo alternativo).
- Chiusura: "Esempio didattico. Non è consulenza finanziaria."

## Reel (formato omino)
- Stile Zenith: blu notte #1F2A44, crema #F5F1E8, oro #C9A44C, font Inter. Modello: reels/src/reel_costi_fondo_beat.py.
- **Direzione di Gianni (10/12/2026): "troppi numeri, più metodi".** Ogni Reel insegna UN metodo pratico in massimo 3 passi con un nome facile da ricordare (es. regola delle 24 ore, i tre conti, PAC il giorno dello stipendio, ribilanciare una volta l'anno). Sullo schermo vanno i passi, non i calcoli: al massimo 1-2 numeri in tutto il video, niente tabelle né percentuali a raffica.
- Due personaggi, stessa situazione, una sola differenza (uno usa il metodo, l'altro no); emozioni visibili (testa bassa + nuvola / salto con braccia alzate); sottotitoli integrati; 25-30 s; 1080x1920 con traccia audio muta.
- Brano scelto: "C'est La Vie" (Jennah Bell), aggiunto da Gianni dall'app. Griglia ritmica: vedi backlog/MARKETING.md (se manca, usa giri regolari da 1,7 s finché non viene misurata).
- Il brano lo aggiunge Gianni dall'app: il Reel NON si pubblica in automatico, si manda a Gianni con notifica.

## Animatore (personaggi e movimenti)
- Possiede il personaggio dei Reel: il modello è `reels/src/omino_rig.py` (disegno con skia, bordi sfumati) e la scheda di stile è `reels/STILE_OMINO.md`. Il Regista usa SOLO questo modello e non ridisegna i personaggi a mano.
- Richiesta di Gianni (3/12/2026): basta con l'effetto "economico". Corpo pieno e opaco, una sola sagoma senza linee interne che si vedono sotto il maglione; articolazioni vere (spalle, gomiti, polsi, anche, ginocchia, caviglie) che piegano in modo naturale; movimenti con anticipazione, assestamento finale e parti che seguono il movimento (sciarpa, capelli).
- Ogni nuovo concept passa così: 1) l'Animatore prepara un foglio delle pose e un video di prova di 6-10 s; 2) lo fa vedere al Marketing (Stratega), che giudica con i criteri di MARKETING.md (si capisce a colpo d'occhio sul telefono? è riconoscibile nel feed? è all'altezza delle pagine di finanza che seguiamo?); 3) l'Animatore annota il parere e prende la **decisione finale**; 4) rifà il concept finché non lo giudica perfetto. Ogni giro è scritto in `reels/STILE_OMINO.md`, con la versione, cosa ha detto il Marketing e la decisione presa.
- Non manda notifiche: scrive nel diario. Gianni vede il risultato solo quando l'Animatore dice "approvato".

## Pagine dove Gianni commenta (10 min al giorno, 5 commenti utili, post usciti da meno di un'ora)
@economiaxfinanza · @pecuniami · @finvestire · @startingfinance
