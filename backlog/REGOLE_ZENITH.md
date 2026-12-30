# Regole operative ZenithDigital (lette da tutte le attività automatiche)

## Squadra
- Osservatore (6:47, Reel virali di altre pagine in backlog/OSSERVATORIO.md), Redattore (7:17, unica notifica del mattino), Regista (12:37 ogni giorno, Reel), Pubblicatore Reel (12:41), Pubblicatore TikTok e YouTube (12:53), Revisore (18:31, controlla il Reel preparato oggi e può bloccarlo), Formazione (19:43 mercoledì e domenica, lezioni Yale/MIT trasformate in idee per Reel), Stratega + recap (21:47, unica notifica della sera), Community manager (22:43), Animatore (su richiesta di Gianni o del Regista: personaggi e movimenti dei Reel).
- Notifiche a Gianni SOLO da Redattore, Regista e Stratega+recap. Tutti gli altri scrivono esiti e problemi nel diario: il recap serale li riporta.
- PRIMA di lavorare, ognuno legge backlog/MARKETING.md e applica le direttive dello Stratega. Regista, Redattore e Stratega leggono anche la sezione più recente di backlog/OSSERVATORIO.md (tecniche dei Reel virali da adattare, mai da copiare). Dopo il lavoro, ognuno aggiunge in fondo a backlog/DIARIO_SQUADRA.md una riga: data, ruolo, cosa ha fatto, un dubbio o una proposta per gli altri.

## Piattaforme (Gianni, 14/12/2026: "non ci limitiamo a IG, anche TikTok e YouTube")
- Ogni Reel Metodo Zen esce anche su **TikTok** e come **YouTube Short**, in automatico con il "Pubblicatore TikTok e YouTube" delle 12:53, appena Gianni collega gli account su Windsor. Regole e formato dei testi: reels/README_CODA_REEL.md, sezione "Altre piattaforme".
- Chi prepara un Reel scrive anche `<base>_tiktok.txt` e `<base>_youtube.txt`. Stesse regole di sempre: italiano, 1-2 numeri, niente promesse di guadagno, niente titoli o fondi, disclaimer IA e "Non è consulenza finanziaria.".
- Community, Stratega e Osservatore guardano anche TikTok e YouTube quando gli account sono collegati.

## Calendario (Gianni, 14/12/2026: "raggiungere quante più persone senza spendere"; sostituisce quello dell'11/12)
- **Reel: ogni giorno** (7 a settimana), esce alle 12:41 da solo (Pubblicatore Reel) e alle 12:53 su YouTube e TikTok. Il Regista lavora ogni giorno alle 12:37 e prepara il Reel per la prima data libera in reels/CODA_REEL.txt.
- **Caroselli: ELIMINATI dal 15/12/2026** (Gianni: "il carosello lo eliminiamo, non va virale e nessuno resta per leggerlo"). Nessuno prepara, revisiona o pubblica caroselli; il Pubblicatore delle 19:00 e l'Analista sono spenti. Le parti di queste regole sui caroselli restano solo come archivio.
- Motivo (dati Windsor 14/12): i caroselli raggiungono 8-15 persone, quasi tutte già follower; ogni Reel raggiunge circa 100 persone nuove.
- Almeno uno dei contenuti della settimana è sull'AI per la finanza personale (pilastro fisso).

## Commentare conviene a chi commenta (Gianni, 15/12/2026: vale sopra le regole sulla CTA più sotto)
Gianni: "Ci sono attività che soddisfano un bisogno dei follower? La gente commenta poco." Finora l'unico beneficio era il PDF, che arriva dopo e non risolve un problema subito. Da oggi **ogni Reel chiede nel commento UN dato personale semplice e promette una risposta personale e concreta**, oltre al PDF.
- **Formula della CTA (video, didascalia riga 2, primo commento della pagina):** "Commenta ZEN con <dato personale> e ti rispondo con <risultato su misura>". Il dato è uno solo, facile e non sensibile: stipendio netto, budget, costo di un viaggio, una voce della busta paga, il TAEG del proprio mutuo. MAI IBAN, codice fiscale, nome della banca, debiti di altri. La riga 3 resta la domanda A/B (per chi non vuole scrivere numeri).
- **Il risultato è un calcolo o una spiegazione, mai un consiglio d'acquisto:** niente "ti conviene la banca X", niente titoli o fondi, niente promesse ("ti danno di sicuro"). Sempre "indicativo" e la chiusura "Esempio didattico. Non è consulenza finanziaria."
- **Chi risponde:** il Community manager (22:43) risponde a ogni commento con il dato, con Windsor `instagram_reply_to_comment` (YouTube `youtube_reply_to_comment`, TikTok `tiktok_organic_reply_to_comment`), usando i modelli di `backlog/RISPOSTE_PERSONALI.md`. I calcoli si fanno in Python, mai a mente. Se il dato manca o è ambiguo, chiede gentilmente una sola cosa ("netto al mese?").
- **Regista:** la scena finale del video mostra la CTA personale (es. "Commenta ZEN con il tuo stipendio netto / Ti rispondo con la tua rata indicativa"), non solo "ti mando il PDF". Prima di scriverla aggiunge in RISPOSTE_PERSONALI.md il modello di risposta del Reel, se non c'è già.
- **Pubblicatore Reel:** il primo commento della pagina dà l'esempio con la CTA personale (es. "Esempio: 1.300 € netti → rata fino a circa 430 €. Scrivi ZEN e il tuo e te lo calcolo 👇").
- **Reel già pronti:** il video non si rifà e la data non cambia; si aggiorna solo la riga 2 della didascalia.

## Serie "Quanto ti presta la banca?" (Gianni, 15/12/2026)
- Reel Metodo Zen con un titolo di serie in alto ("METODO ZEN #N · QUANTO TI PRESTA LA BANCA?"). Si parte da uno stipendio tipo e si mostra quanto mutuo o prestito è sostenibile, la rata e le condizioni da controllare (rata entro un terzo del netto, durata, TAEG, anticipo, spese).
- **Dati ammessi solo da Banca d'Italia:** TAEG medi sui nuovi prestiti alle famiglie (Banche e moneta: serie nazionali, uscita intorno al 10 di ogni mese; se bancaditalia.it non si apre, la stessa serie compilata da Banca d'Italia è leggibile da `data-api.ecb.europa.eu`: MIR.M.IT.B.A2C.A.C.A.2250.EUR.N mutui casa, MIR.M.IT.B.A2B.A.C.A.2250.EUR.N credito al consumo) e la guida "L'economia per tutti" (rata entro un terzo del reddito netto; la banca finanzia di solito fino all'80% del valore di perizia). Nessuna banca nominata, nessuna offerta, mai "ti danno di sicuro".
- I valori in uso e la data stanno in cima a `backlog/RISPOSTE_PERSONALI.md`. Il Redattore li aggiorna l'11 di ogni mese (o il primo giorno utile dopo l'uscita) e lo scrive nel diario.
- A schermo al massimo 2 numeri (stipendio tipo e importo indicativo); il resto (TAEG, fonte) in piccolo e in didascalia.
- Puntate: 1 a settimana dopo le prime due. Idee: mutuo senza anticipo con garanzia pubblica per giovani (requisiti solo dalla pagina Consap/MEF del giorno), prestito per l'auto, mutuo in due stipendi, rata o affitto, quanto costa davvero una finanziaria a rate.

## Formazione nei Reel (Gianni, 15/12/2026: "usiamo i contenuti di Yale e MIT, 2 Reel su 7")
- **2 Reel su 7 nascono da una lezione** letta dalla Formazione: il mercoledì Open Yale Courses o MIT OpenCourseWare, la domenica un video di Paolo Coletti (ricercatore di finanza alla Libera Università di Bolzano, canale YouTube; aggiunto da Gianni il 15/12: "riporta dati importanti fatti bene"). I dati di Coletti si usano solo dopo averli ricontrollati sulla fonte primaria. Le idee pronte sono in `formazione/IDEE_REEL.md`: ognuna ha il gancio, i 3 passi, la lezione con i link (pagina con il video e trascrizione) e i fatti già controllati.
- **Regista:** prima di scegliere il tema, conta quanti dei Reel con data negli ultimi 7 giorni di reels/CODA_REEL.txt (passati e in coda) compaiono in una riga `usata:` di `formazione/IDEE_REEL.md`. Se sono meno di 2, il Reel di oggi DEVE partire da un'idea "libera" di `formazione/IDEE_REEL.md` (la più adatta al calendario dello Stratega). Il Reel resta un Metodo Zen normale: gancio di massimo 8 parole sui soldi di tutti i giorni, 3 passi, Marco e Sara, 1-2 numeri al massimo, stessa CTA delle altre sezioni. La lezione è la base solida del metodo, non il tema: niente nomi di professori nel gancio, al massimo una riga a voce ("Lo spiega un corso del MIT") e la fonte scritta in didascalia.
- Conta per la proporzione 5+2: un'idea su debiti, prestiti, budget o comportamento con i soldi vale come "soldi di tutti i giorni".
- **Segno:** il Regista scrive sotto l'idea usata in `formazione/IDEE_REEL.md` la riga `usata: <data di uscita> <file del Reel>` e cambia il suo stato da `libera` a `usata`; nella didascalia, tra le fonti, scrive `Lezione: <titolo>, <professore>, <università>`.
- **Regalo PDF con le fonti video:** nel PDF di un Reel nato da una lezione c'è una sezione finale "## Vuoi approfondire? La lezione originale" con titolo della lezione, professore, università, il link alla pagina della lezione con il video (riga `Video: <link>`) e, se c'è, il link della trascrizione (`Trascrizione: <link>`). tools/regalo_pdf.py rende cliccabili le righe con un link. Anche i dati italiani usati hanno la loro riga con il link alla fonte primaria.
- La Formazione scrive solo idee per Reel (niente più idee per caroselli). Il 28/12 lo Stratega confronta i Reel nati da una lezione con gli altri (skip, visione media, commenti) e lo scrive nel recap.

## Crescita: primi 2 secondi, temi larghi, primo commento (Gianni, 14/12/2026)
- **Risposta subito, netta (Gianni, 16/12/2026: "il gancio è forte ma la risposta alla fine non è entusiasmante e non mi ha convinto a iscrivermi; volevo una risposta immediata").** Subito dopo il gancio (entro 2-5 s) la voce e lo schermo danno LA risposta in una frase netta (una regola, non "ti spiego" né "dipende": es. "La regola: un tetto unico per tutte le rate"). I 3 passi spiegano come applicarla. Niente finale con la risposta tenuta per ultima o lasciata aperta. Il finale ha un risultato concreto con emozione e un motivo per seguire la pagina detto a voce (es. "Segui: ogni giorno un metodo in tre passi" o il prossimo metodo vero), poi "Commenta ZEN". Vale dal Metodo Zen #6 (rifatto il 16/12).
- **Apertura dei Reel (0-2 s):** la voce dice il gancio dal secondo 0 (nessun silenzio, nessuna introduzione prima); il primo fotogramma mostra Marco o Sara DENTRO il problema con il gancio scritto grande al centro; "Metodo Zen #N" piccolo in alto. Vietato aprire con un titolo, con "Ti spiego…" o con un cartello vuoto. Il gancio parla a chiunque abbia uno stipendio (dolore concreto + promessa), con le parole che la gente cerca.
- **Temi (aggiornato il 30/12 sui dati della dashboard):** su 7 Reel, 4 su decisioni grosse con una paura concreta (mutuo, soldi in banca e sicurezza, stipendio e busta paga, casa per i giovani) e 3 sui soldi di tutti i giorni, sempre con una posta in gioco. Ultimo cartello e riga 2 della didascalia: invito a mandarlo a una persona precisa ("Mandalo a chi..."). Serie in più parti quando un tema funziona. Dettagli in MARKETING.md, sezione del 30/12.
- **Didascalia:** riga 1 gancio con parola chiave cercabile; riga 2 "Commenta ZEN con <dato personale>: ti rispondo con <risultato su misura> e ti mando in privato <regalo>" (sezione "Commentare conviene"); riga 3 domanda a cui si risponde con una parola o una lettera; sotto i 600 caratteri prima di fonti e chiusura; 3-5 hashtag.
- **Primo commento:** il Pubblicatore Reel, subito dopo l'uscita, scrive dalla pagina un commento con l'esempio della risposta personale e la domanda A/B del Reel (una riga, tono amichevole). Il Community manager risponde a ogni commento del pubblico.
- **Parole chiave:** la stessa espressione del gancio (es. "risparmiare sullo stipendio") è scritta a schermo nel primo fotogramma, in prima riga della didascalia e nel titolo YouTube.

## Svolta 11/12/2026: promessa, ganci, struttura (approvata da Gianni)
**Promessa del brand (una riga, vale per ogni post):** "Budget Zen: un metodo per i tuoi soldi alla volta, in 3 passi, spiegato semplice." Chi ci vede nel feed deve sapere cosa riceve: un metodo da usare, non una notizia. Angolo principale: padronanza ("dopo questo post sai fare X"); la tensione ("l'errore che ti costa") solo come gancio. Nome, colori e omino non cambiano.
- Serie riconoscibili: i Reel si chiamano "Metodo Zen #N" (numero progressivo, scritto piccolo in alto nel primo fotogramma e nella prima riga della didascalia); (i caroselli "AI e soldi" sono sospesi con tutti i caroselli).

**Laboratorio dei ganci (Regista): file `ganci.txt` nella cartella del post o accanto al Reel (`reels/<data>_<slug>_ganci.txt`).**
0. Prima guarda `backlog/GANCI_REEL.md` (banca ganci, 16/12): se il tema del giorno ha già un gancio con la sua risposta netta, mettilo tra i 10 candidati.
1. Scrivi 10 ganci con meccanismi diversi, ognuno etichettato: errore comune, domanda diretta, contrasto prima/dopo, mito da smontare, sfida ("scommetto che…"), storia in una riga, numero sorprendente, "se fai X, fermati", promessa di metodo ("in 3 passi…"), curiosità ("quasi nessuno sa che…").
2. Scarta (con il motivo) quelli che svelano già la risposta, quelli che promettono guadagni e quelli con un dato non verificato.
3. Scegli i 3 migliori e poi 1, con una riga sul perché. Il gancio scelto: massimo 8 parole sulla copertina, si capisce in 1 secondo sul telefono.
4. Copertina: un solo punto focale (l'omino o una parola-chiave grande), contrasto forte (crema o oro su blu notte), niente tabelle o grafici nella slide 1.

**Struttura che tiene l'attenzione**
- Reel (25-30 s): 0-2 s gancio detto dalla voce e scritto grande, dentro la scena (sezione "Crescita"), subito dopo la promessa in mezza frase; un ciclo aperto subito ("il passo 3 è quello che quasi tutti saltano") che si chiude solo al passo 3; un rilancio a metà (13-16 s: cambio scena, domanda o "ma attenzione…"); cambio di inquadratura o cartello almeno ogni 2 s; finale: risultato con emozione + "Prossimo Metodo Zen: <tema>" (solo se è davvero il prossimo in MARKETING.md, altrimenti "Segui per il prossimo metodo") + "Commenta ZEN".
- Carosello: slide 1 gancio potente secondo `backlog/GANCI_CAROSELLI.md` (criteri, formule e punteggio minimo 16/20 in ganci.txt), slide 2 rilancio (perché ti riguarda + cosa saprai fare alla fine), un ciclo aperto chiuso nella penultima slide, al massimo circa 30 parole per slide, ultima slide con la CTA solita.
- Modello di testo per i Reel: `reels/PROMPT_SCRIPT.md`.

**Scrittura dei caroselli (Jonny, 13/12/2026: "i testi sono a pezzettoni, non c'è continuità, la grammatica è spezzata")**
- Ogni titolo e ogni frase è una frase completa, con soggetto e verbo, che si capisce letta da sola. Niente stile telegrafico ("Paziente domani, impaziente oggi", "Costo subito, beneficio dopo", "Data: il giorno dopo…").
- Niente frasi ellittiche che chiudono con un "no." o "Di nuovo." staccati: se serve un contrasto, scrivilo per intero ("Una scelta fatta una volta sola, invece, regge").
- Il discorso scorre: ogni slide riprende la precedente con un collegamento esplicito ("Allora…", "Poi…", "Per questo…") e il titolo della slide continua il ragionamento, non è un'etichetta.
- Il riquadro blu e la riga piccola in fondo sono anch'essi frasi complete, non appunti.
- Prova finale prima di salvare: leggi solo i titoli, dalla slide 1 all'ultima: devono formare un discorso che fila. Modello: `tools/build_2026-12-12_da_lunedi_v2.py`.

**Controllo promosso/bocciato (Revisore, oltre ai controlli sui fatti)**
- Gancio: si capisce in 1 s? Nei caroselli ha il punteggio in ganci.txt, almeno 16/20 e Onesto = 5 (`backlog/GANCI_CAROSELLI.md`); se è una copertina-etichetta, il Revisore la riscrive con una delle formule. Non svela la risposta? Nessuna promessa di guadagno? C'è `ganci.txt`?
- Risultato: la promessa della slide 1 / dei primi 3 s è mantenuta entro la fine?
- Ritmo: Reel con un cambio almeno ogni 2 s; slide con al massimo circa 30 parole.
- Bocciato su gancio o ritmo = errore piccolo: il Revisore corregge (copertina/didascalia) e annota; non blocca il post per questo.

**Formato "prompt da copiare" (pilastro AI):** carosello con 5 prompt pronti per mettere ordine nei soldi con un assistente AI (budget del mese, leggere un KID, confrontare i costi di un fondo, preparare le domande per il consulente, capire il piano del mutuo). Ogni prompt va provato davvero prima di pubblicarlo (l'output di prova finisce in fonti.txt); nessun prompt chiede di scegliere titoli o fondi; avvertenza "non inserire dati personali sensibili (IBAN, codice fiscale)". Regalo: PDF con tutti i prompt.

**Misura (Stratega):** base all'11/12: 23 follower, caroselli circa 11 di copertura media, Reel 120, 0 salvataggi dal 7/12. Verifica il 25/12: salvataggi, copertura dei non follower, follower. Se dopo 2 settimane non migliora nulla, si cambia leva, non si torna indietro.

## Pubblico e tono
- Investitori e risparmiatori italiani, soprattutto giovani.
- **Pilastro fisso (Gianni, 11/12/2026): l'AI per ottimizzare e automatizzare la finanza personale**, nei Reel, almeno una volta a settimana. Solo strumenti e funzioni verificati su fonti ufficiali; l'AI aiuta a capire e organizzare, non sceglie investimenti né promette guadagni. Concetti di alta finanza spiegati in modo semplice: forti ma chiari. Mai consigli "da bambini".
- Numeri sempre ricalcolati in Python; scenari ipotetici dichiarati come tali. Mai promesse di guadagno ("da 10k a 100k" solo come esempio matematico con ipotesi e rischi esplicitati).

## Ogni Reel
- Didascalia con DOMANDA da commentare (1 riga, specifica, facile) + "Commenta ZEN e ti mando in privato il regalo: <titolo PDF>".
- Regalo: PDF didattico specifico del post, generato con `python3 tools/regalo_pdf.py regali/src_<data>_<slug>.txt regali/<data>_<slug>.pdf`, aggiunto IN CIMA alla tabella di regali/README.md.
- Hashtag: 5-8, specifici, tutti con #. Le parole chiave nella prima riga contano di più (vedi MARKETING.md).
- Carosello: file alt.txt con una descrizione per slide (testo alternativo).
- Chiusura: "Esempio didattico. Non è consulenza finanziaria."

## Reel (formato omino)
- Stile Zenith: blu notte #1F2A44, crema #F5F1E8, oro #C9A44C, font Inter. Modello: reels/src/reel_costi_fondo_beat.py.
- **Direzione di Gianni (10/12/2026): "troppi numeri, più metodi".** Ogni Reel insegna UN metodo pratico in massimo 3 passi con un nome facile da ricordare (es. regola delle 24 ore, i tre conti, PAC il giorno dello stipendio, ribilanciare una volta l'anno). Sullo schermo vanno i passi, non i calcoli: al massimo 1-2 numeri in tutto il video, niente tabelle né percentuali a raffica.
- Due personaggi, stessa situazione, una sola differenza (uno usa il metodo, l'altro no); emozioni visibili (testa bassa + nuvola / salto con braccia alzate); sottotitoli integrati; 25-30 s; 1080x1920 con traccia audio muta.
- Dal 13/12/2026 i Reel escono da soli (reels/CODA_REEL.txt, silenzio-assenso); l'audio è la voce Gemini Leda, nessun brano della libreria di Instagram.

## Animatore (personaggi e movimenti)
- Possiede il personaggio dei Reel: il modello è `reels/src/omino_rig.py` (disegno con skia, bordi sfumati) e la scheda di stile è `reels/STILE_OMINO.md`. Il Regista usa SOLO questo modello e non ridisegna i personaggi a mano.
- Richiesta di Gianni (3/12/2026): basta con l'effetto "economico". Corpo pieno e opaco, una sola sagoma senza linee interne che si vedono sotto il maglione; articolazioni vere (spalle, gomiti, polsi, anche, ginocchia, caviglie) che piegano in modo naturale; movimenti con anticipazione, assestamento finale e parti che seguono il movimento (sciarpa, capelli).
- Ogni nuovo concept passa così: 1) l'Animatore prepara un foglio delle pose e un video di prova di 6-10 s; 2) lo fa vedere al Marketing (Stratega), che giudica con i criteri di MARKETING.md (si capisce a colpo d'occhio sul telefono? è riconoscibile nel feed? è all'altezza delle pagine di finanza che seguiamo?); 3) l'Animatore annota il parere e prende la **decisione finale**; 4) rifà il concept finché non lo giudica perfetto. Ogni giro è scritto in `reels/STILE_OMINO.md`, con la versione, cosa ha detto il Marketing e la decisione presa.
- Non manda notifiche: scrive nel diario. Gianni vede il risultato solo quando l'Animatore dice "approvato".

## Commenti su altre pagine (sospeso il 14/12/2026)
- Gianni ha scelto profili interamente automatici e non commenta dall'app; gli strumenti commentano solo sotto i nostri post. Il Redattore NON prepara più backlog/commenti_<data>.md e non li mette nella notifica.
