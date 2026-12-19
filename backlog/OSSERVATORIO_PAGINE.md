# Pagine da osservare (Osservatore, aggiornata ogni mattina)

Piattaforme (Gianni, 14/12/2026: "il lavoro di Zenith non si deve limitare a IG ma anche a TikTok e YouTube"): Instagram, YouTube Shorts, TikTok. Ogni giorno almeno 1 Reel/video per piattaforma.

Come si legge una pagina senza login: Instagram mostra i numeri solo nella pagina di un singolo Reel. Consiglio 15/12: con formats "text" la risposta è 10 volte più corta. **Correzione 16/12:** il numero in fondo prima di "N days ago" è LIKE + COMMENTI attaccati (es. "115"+"84"+"12 hours ago" = 115 like, 84 commenti); se mancano commenti c'è solo il numero dei like. Nei casi dubbi si separa così: i commenti sono almeno quanti se ne leggono nella pagina; per la certezza si usa formats "html" (due span vicini: like, poi commenti) o l'og:description del risultato di rag-web-browser ("N likes, M comments"). Per la lista dei Reel recenti serve formats "links" (in "text" non compaiono).
Si apre un Reel della pagina con lo strumento Apify `apify--web-fetch` (formato markdown):
nella descrizione ci sono like, commenti, data e didascalia; in fondo "More posts from" elenca gli ultimi 9 Reel.
La copertina si guarda con `apify--screenshot-url` (URL dell'immagine og:image) e poi `get-key-value-store-record`.
Il profilo (instagram.com/<nome>/) NON funziona senza login: serve sempre un Reel di partenza.

## Come si legge YouTube Shorts (il più completo: si GUARDA il video)
- Ricerca: apify--rag-web-browser con "site:youtube.com/shorts <tema>" (titolo, descrizione, og:image della copertina).
- Video con audio: Gemini lo guarda davvero. `curl` a generativelanguage.googleapis.com, modello gemini-flash-lite-latest (se 503 riprova dopo 20 s), chiave nella variabile GEMINI_API_KEY, body {"contents":[{"parts":[{"file_data":{"file_uri":"https://www.youtube.com/shorts/<id>"}},{"text":"<domande>"}]}]}. Chiedi: durata, gancio dei primi 3 s (parole esatte), testo a schermo, grafica, ritmo dei tagli, rilancio a metà, CTA. Massimo 4 video al giorno (piano gratuito; il modello TTS del Regista è un altro e non viene toccato).
- Le visualizzazioni non si leggono da qui: "virale" su YouTube = tra i primi risultati della ricerca per il tema, canale italiano, uscito negli ultimi 30 giorni.

## Come si legge TikTok (solo copertina e testo)
- Il profilo e la pagina del video chiedono il login: niente numeri e niente video.
- Ricerca: apify--rag-web-browser con "site:tiktok.com <tema>" (titolo e descrizione da Google). Copertina e titolo: apify--web-fetch su https://www.tiktok.com/oembed?url=<link del video> (thumbnail_url, title, author_name), poi screenshot della thumbnail.
- Si usa per capire i TEMI e i GANCI che girano; mai dedurre il contenuto del video.

Formato: nome | perché la seguiamo | Reel di partenza (aggiornalo con il più recente visto)

## Finanza personale in italiano (priorità)
- pecuniami | finanza personale, CTA a parola chiave con moltissimi commenti | https://www.instagram.com/reel/Dg97QrXBUp5/ (visto 19/12: ancora il più recente, 47 like e 1 commento; terzo giro senza Reel nuovi: se il 26/12 è ancora fermo, si toglie)
- chiarapieralli | risparmio e budget, ganci "perché X ≠ Y" | https://www.instagram.com/reel/DhBKYWYCbPs/ (visto 19/12: 106 like e 44 commenti; la pagina non mostra l'elenco dei Reel, il prossimo giro cercarne uno nuovo con la ricerca)
- michelemadonnareal | regole di finanza in lista; i Reel-notizia (sentenze) vanno molto più dei consigli sponsorizzati | https://www.instagram.com/reel/DhD1p_EIKCT/ (visto 18/12; i Reel sponsorizzati con parola chiave PIANO restano a 5-17 like)
- giadas_pretties | risparmio mensile, domanda nel gancio | https://www.instagram.com/reel/DhDvyEONPYo/ (visto 18/12)
- startingfinance | notizie di economia con ironia e meme, migliaia di like; alcuni Reel sponsorizzati o "contenuto AI" (aggiunta 17/12) | https://www.instagram.com/reel/DhGP5aFNAHD/ (visto 19/12, virale: 2.354 like)
- economika___ | divulgazione economica con meme e schede bianche a parole evidenziate; Reel sulla tredicesima a 1.101 like; alcuni Reel sponsorizzati, corso in bio (aggiunta 18/12) | https://www.instagram.com/reel/DhDNyQyRe03/ (visto 18/12)
- (da trovare con la ricerca) ioinvesto, pilloledieconomia, 2cents di Assogestioni

## Formato (animazione con personaggio, come Marco e Sara)
- curiosita.lab | spiegazioni animate con omino, 68K follower con 73 post; temi generici, non di finanza: solo come modello di formato | https://www.instagram.com/reel/DhGv9WgNo2O/ (visto 19/12; i Reel recenti sono segnati "AI content")

## YouTube Shorts (canali italiani)
- Economia Svelata | animazione illustrata, sottotitoli con parole chiave gialle, liste "7 principi" | https://www.youtube.com/shorts/Z2PHvWx0TQY
- Conti Chiari | omino stilizzato su sfondo crema, mito-domanda + "QUASI…", fonte nel primo fotogramma (aggiunto 15/12) | https://www.youtube.com/shorts/dMlzLXKGgAg
- C.V.86 (dott.ssa Denise Pannozzo, commercialista) | busta paga e scadenze, grafica blu notte e oro con una cifra grande "in tasca", CTA "seguici per le prossime scadenze" (aggiunto 16/12) | https://www.youtube.com/shorts/h2h9wwK6YWI
- Nota 17/12: per "risparmiare stipendio 2027" e "come risparmiare ogni mese" escono soprattutto Short di notizie fiscali, negozi e canali anonimi con immagini AI e dati senza fonte (es. Pr8eWxYu6Js): non aggiunti.
- poggileonardo_finanza | schede ferme di 11 s con una cifra grande e domanda al pubblico, serie "Stipendi, conti chiari"; CTA consulenza (solo come modello di grafica, aggiunto 18/12) | https://www.youtube.com/shorts/vUVTOjD_dt0
- Nota 18/12: per "tredicesima 2026" i primi 3 risultati sono schede ferme di 6-11 s (anche UkVj_k3q2JE, canale non visibile).
- canale con logo "BS" (nome non leggibile) | intervista doppia a schermo diviso: due strumenti diventano due persone con le stesse domande (aggiunto 19/12) | https://www.youtube.com/shorts/6ODyqpQD53Q
- Nota 19/12: per "conto deposito o investire" il primo risultato è di Facile.it (azienda di confronto, non un modello).
- (da trovare con la ricerca) altri canali italiani di risparmio, budget, ETF e PAC spiegati

## TikTok (da costruire con la ricerca)
- mikypacia | tredicesima e regali a fasce di budget (aggiunto 15/12) | https://www.tiktok.com/@mikypacia/video/7714589786027216161
- Nota 15/12: l'oEmbed di TikTok ora restituisce solo il player, senza titolo né copertina; la data si ricava dall'ID del video (ID >> 32 = secondi Unix).
- finanzasenzaparoloni | post a foto sulla tredicesima divisa in percentuali (aggiunta 17/12) | https://www.tiktok.com/@finanzasenzaparoloni/photo/7715499576957947158
- nundiniconsulting | consulenza del lavoro, titoli-avviso con ⚠️ su tredicesima e busta paga (aggiunto 18/12) | https://www.tiktok.com/@nundiniconsulting/video/7717619099278265639
- budgeting.with.eofficial | budget dei regali per persona, video-risposta ai commenti (aggiunta 19/12) | https://www.tiktok.com/@budgeting.with.eofficial/video/7712904269963267367
- (da trovare) altri creator italiani di finanza personale per giovani

## Pagine tolte
- alfiobardolla (15/12): Reel del 13/12 su quanto può salire Bitcoin e vendita di eventi "libertà finanziaria"; contro la regola "mai crypto facili o promesse di guadagno".

## Regole della lista
- Al massimo 12 pagine per piattaforma. Una pagina che per 7 giorni non porta nessuna idea utile si toglie (scrivilo nel diario).
- Ogni giorno si può aggiungere 1 pagina nuova trovata con la ricerca (Reel italiani di finanza personale con molti commenti).
- Mai pagine che vendono trading, segnali, crypto "facili" o promettono guadagni: non sono un modello per noi.
