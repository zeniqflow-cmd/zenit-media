# Pagine da osservare (Osservatore, aggiornata ogni mattina)

Come si legge una pagina senza login: Instagram mostra i numeri solo nella pagina di un singolo Reel.
Si apre un Reel della pagina con lo strumento Apify `apify--web-fetch` (formato markdown):
nella descrizione ci sono like, commenti, data e didascalia; in fondo "More posts from" elenca gli ultimi 9 Reel.
La copertina si guarda con `apify--screenshot-url` (URL dell'immagine og:image) e poi `get-key-value-store-record`.
Il profilo (instagram.com/<nome>/) NON funziona senza login: serve sempre un Reel di partenza.

Formato: nome | perché la seguiamo | Reel di partenza (aggiornalo con il più recente visto)

## Finanza personale in italiano (priorità)
- pecuniami | finanza personale, CTA a parola chiave con moltissimi commenti | https://www.instagram.com/reel/DgK_6MWuAEE/
- chiarapieralli | risparmio e budget, ganci "perché X ≠ Y" | https://www.instagram.com/reel/Df4ublggZys/
- michelemadonnareal | regole di finanza in lista | https://www.instagram.com/reel/Dgr0EQKo82q/
- giadas_pretties | risparmio mensile, domanda nel gancio | https://www.instagram.com/reel/DghspO_MnxT/
- alfiobardolla | grande pagina italiana, metodi di risparmio | https://www.instagram.com/reel/DW9KW1RAmw-/
- (da trovare con la ricerca) startingfinance, ioinvesto, pilloledieconomia, 2cents di Assogestioni

## Formato (animazione con personaggio, come Marco e Sara)
- curiosita.lab | spiegazioni animate con omino, 68K follower con 73 post | https://www.instagram.com/reel/DgFtJj4N2ye/

## TikTok e YouTube Shorts (dal 14/12/2026)
Gianni vuole Zenith anche su TikTok e YouTube: l'Osservatore guarda anche lì. Ogni giorno 1-2 ricerche (es. "tiktok finanza personale risparmio stipendio", "youtube shorts risparmio budget italiano") con apify--rag-web-browser; i video TikTok si leggono con apify--web-fetch sull'URL del video (like, commenti, didascalia). Se una piattaforma non si apre, scriverlo nel diario e restare su Instagram.
- (da trovare con la ricerca: pagine italiane di finanza personale su TikTok e canali Shorts, stesse regole della lista)

## Regole della lista
- Al massimo 12 pagine. Una pagina che per 7 giorni non porta nessuna idea utile si toglie (scrivilo nel diario).
- Ogni giorno si può aggiungere 1 pagina nuova trovata con la ricerca (Reel italiani di finanza personale con molti commenti).
- Mai pagine che vendono trading, segnali, crypto "facili" o promettono guadagni: non sono un modello per noi.
