# Pagine da osservare (Osservatore, aggiornata ogni mattina)

Piattaforme (Gianni, 14/12/2026: "il lavoro di Zenith non si deve limitare a IG ma anche a TikTok e YouTube"): Instagram, YouTube Shorts, TikTok. Ogni giorno almeno 1 Reel/video per piattaforma.

Come si legge una pagina senza login: Instagram mostra i numeri solo nella pagina di un singolo Reel. Consiglio 15/12: con formats "text" la risposta è 10 volte più corta; il numero attaccato a "N days ago" in fondo è il numero di like.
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
- pecuniami | finanza personale, CTA a parola chiave con moltissimi commenti | https://www.instagram.com/reel/DgK_6MWuAEE/
- chiarapieralli | risparmio e budget, ganci "perché X ≠ Y" | https://www.instagram.com/reel/Dg8Da50CW_c/
- michelemadonnareal | regole di finanza in lista | https://www.instagram.com/reel/Dg7XbOjB3X1/
- giadas_pretties | risparmio mensile, domanda nel gancio | https://www.instagram.com/reel/Dg7qhxRt8Ag/
- (da trovare con la ricerca) startingfinance, ioinvesto, pilloledieconomia, 2cents di Assogestioni

## Formato (animazione con personaggio, come Marco e Sara)
- curiosita.lab | spiegazioni animate con omino, 68K follower con 73 post | https://www.instagram.com/reel/DgFtJj4N2ye/

## YouTube Shorts (canali italiani)
- Economia Svelata | animazione illustrata, sottotitoli con parole chiave gialle, liste "7 principi" | https://www.youtube.com/shorts/Z2PHvWx0TQY
- Conti Chiari | omino stilizzato su sfondo crema, mito-domanda + "QUASI…", fonte nel primo fotogramma (aggiunto 15/12) | https://www.youtube.com/shorts/dMlzLXKGgAg
- (da trovare con la ricerca) altri canali italiani di risparmio, budget, ETF e PAC spiegati

## TikTok (da costruire con la ricerca)
- mikypacia | tredicesima e regali a fasce di budget (aggiunto 15/12) | https://www.tiktok.com/@mikypacia/video/7714589786027216161
- Nota 15/12: l'oEmbed di TikTok ora restituisce solo il player, senza titolo né copertina; la data si ricava dall'ID del video (ID >> 32 = secondi Unix).
- (da trovare) altri creator italiani di finanza personale per giovani

## Pagine tolte
- alfiobardolla (15/12): Reel del 13/12 su quanto può salire Bitcoin e vendita di eventi "libertà finanziaria"; contro la regola "mai crypto facili o promesse di guadagno".

## Regole della lista
- Al massimo 12 pagine per piattaforma. Una pagina che per 7 giorni non porta nessuna idea utile si toglie (scrivilo nel diario).
- Ogni giorno si può aggiungere 1 pagina nuova trovata con la ricerca (Reel italiani di finanza personale con molti commenti).
- Mai pagine che vendono trading, segnali, crypto "facili" o promettono guadagni: non sono un modello per noi.
