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

## Fonti primarie bloccate da curl e WebFetch (29/12)
- economiapertutti.bancaditalia.it, commissariatodips.it, normattiva.it (link "uri-res/N2Ls?urn:nir:..."), mimit.gov.it ed europa.eu si leggono con `apify--web-fetch`, formats "text", unwrap true.

## Finanza personale in italiano (priorità)
- chiarapieralli | risparmio e budget, ganci "perché X ≠ Y" | https://www.instagram.com/reel/Dhdk8gjimnP/ (visto 28/12: differenze tra le carte con parola chiave CARTA, 476 like e 345 commenti in 11 ore, virale per i commenti; gli altri tra 182 e 273 like con 0-2 commenti; l'elenco dei Reel ora si legge anche dalla pagina di un suo Reel; visto 20/12 tramite ricerca: Reel sponsorizzato del 18/12, like nascosti, 10 commenti; il Reel NATALE del 15/12 è a 207 like e 267 commenti; la pagina non mostra l'elenco dei Reel: si trova con "site:instagram.com/reel chiarapieralli") (visto 22/12: nessun Reel dopo il 18/12 nell'elenco; il Reel VIDEO del 16/12 è a 116 like e 58 commenti)
- michelemadonnareal | regole di finanza in lista; i Reel-notizia (sentenze) vanno molto più dei consigli sponsorizzati | https://www.instagram.com/reel/DhdyrbZxMrJ/ (visto 28/12: debiti e intestazioni ai parenti, 5 like e 0 commenti in 9 ore; visto 26/12: Reel sponsorizzato del 25/12, 2 like e 2 commenti; auguri 10 like, cenone 7; visto 25/12: il Reel sulla Cassazione DhS76k7oNx0 è a 1.406 like; visto 24/12: Reel sulla Cassazione a 734 like in 14 ore, virale; gli altri a 12, 18 e 29; visto 22/12: 23 like e 10 commenti con PIANO; il Reel del 19/12 con CONTO è a 23 like e 19 commenti. Pubblicità su conti e investimenti: solo confronto di CTA, mai modello di contenuto)
- startingfinance | notizie di economia con ironia e meme, migliaia di like; alcuni Reel sponsorizzati o "contenuto AI" (aggiunta 17/12) | https://www.instagram.com/reel/DhdakpgS3Mi/ (visto 29/12: multa per i richiami auto, 634 like e 12 commenti; Canva in Borsa DhfDy00tCrN 572 e 15, promuove un master; tredicesime Dha1sf7SVGK a 632; visto 27/12: tredicesime Nord e Sud, 461 like e 8 commenti in 12 ore; voli di Natale DhXsjvitsGb a 481; visto 26/12: costo dei voli di Natale, 417 like e 15 commenti in 18 ore; caffè al banco DhU5kqONmJ1 a 1.991 like; visto 24/12: Reel sull'Argentina, 3.108 like e 190 commenti di litigi politici, non un modello; visto 23/12: 68 like dopo 12 ore; il meme del 21/12 DhPkw8HSh1g è a 7.976 like, virale; gli altri a 514 e 848)
- economika___ | divulgazione economica con meme e schede bianche a parole evidenziate; Reel sulla tredicesima a 1.101 like; alcuni Reel sponsorizzati, corso in bio (aggiunta 18/12) | https://www.instagram.com/reel/DhdbP-wxrXX/ (visto 29/12: skipass a circa 2.700 like e 10 commenti, l'elenco dei Reel si legge anche da qui, nessuno nuovo dopo il 27/12; visto 28/12: nuovo Reel sullo skipass DhdbP-wxrXX, like nascosti e 3 commenti; battuta sulle ferie a 3.055 like; visto 27/12: da qui l'elenco dei Reel si legge, nessuno nuovo dopo il 24/12; battuta sulle ferie a 2.909 like; visto 26/12, partendo da DhVi7mwxO8L: like nascosti e nessun elenco di Reel, riprovare domani o partire da DhSoskzofFK; visto 25/12: battuta sulle ferie DhSoskzofFK a 2.675 like, circa 2,4 volte la mediana; cenone a like nascosti; visto 23/12: like nascosti, 21 commenti sullo stipendio del data scientist, promuove un corso; l'altro Reel del 22/12 è #adv)
- investitore.efficace | budget e spese annuali: liste complete a schermo su uno sfondo quotidiano (1.324 like il 20/12) e tabella per stipendio (170 like l'11/12); parole chiave BUDGET, DIVANO (aggiunta 21/12) | https://www.instagram.com/reel/DhfzHlGppif/ (visto 29/12: tre Reel del 28/12 a 31, 19 e 7 like; simulazione di rendimento Dhd1_qQPnK2 296 like e 102 commenti con la parola PAC, mai come modello; 7 lezioni Dhan_AXpIK2 a 597; visto 27/12: 7 lezioni scritte a schermo, 423 like e 0 commenti, virale; gli altri cinque tra 7 e 116, mediana 24; visto 26/12, piano di coppia DhVa_0LpN5x: ancora il più recente, 83 like e 2 commenti; visto 25/12: piano di coppia per il 2027, 49 like e 1 commento; visto 24/12: "primi 10.000 €" animato in blu e oro a 113 like, virale; gli altri quattro tra 10 e 49; visto 22/12: 7 Reel letti, mediana 50 like. I Reel sul PAC mostrano simulazioni di rendimento: mai come modello; se diventano la maggioranza, si toglie)
- (da trovare con la ricerca) ioinvesto (su TikTok dal 20/12), pilloledieconomia, 2cents di Assogestioni

## Formato (animazione con personaggio, come Marco e Sara)
- curiosita.lab | spiegazioni animate con omino, 68K follower con 73 post; temi generici, non di finanza: solo come modello di formato | https://www.instagram.com/reel/DhgcJZuoadY/ (visto 29/12: atterraggio DhdzOUCNiV3 circa 64.700 like e 1.300 commenti, virale; profumo DhfZfgGtBcP 40.400 e 117 in 18 ore, virale; fari 5.300 e 17 in 8 ore; varici Dhf6UKAoNbc 1.300 e 2; visto 28/12: pilota famoso 20.500 like e 183 commenti in 19 ore, virale; gallina DhbOwu-tg7d 1.810 e 3; tatuaggio DhdTqKbN8Em 228 e 7; da aprire domani DhdzOUCNiV3; visto 27/12: formiche 17.600 like e 72 commenti in 13 ore, virale; serpente e topi DhaKga6tK1M 7.890 e 139, litigi politici; da aprire domani DhbOwu-tg7d; visto 26/12: pesi o corsa 2.352 like e 26 commenti; corrente in mare DhU6RfKtDsO 6.581 e 35; autostrada DhVbw62NumO 263 e 23; visto 25/12: sonno a 656 like, videogiochi a 2.838, 11 commenti ciascuno; il test del fiato DhQRkmrtDeI è a circa 12.000 like e 1.455 commenti; visto 23/12: test del fiato con barra a livelli, 5.514 like e 559 commenti; gatto del 21/12 a 9.984 like; tutti "AI content")

## YouTube Shorts (canali italiani)
- Economia Svelata | animazione illustrata, sottotitoli con parole chiave gialle, liste "7 principi" | https://www.youtube.com/shorts/Z2PHvWx0TQY
- Conti Chiari | omino stilizzato su sfondo crema, mito-domanda + "QUASI…", fonte nel primo fotogramma (aggiunto 15/12) | https://www.youtube.com/shorts/dMlzLXKGgAg
- C.V.86 (dott.ssa Denise Pannozzo, commercialista) | busta paga e scadenze, grafica blu notte e oro con una cifra grande "in tasca", CTA "seguici per le prossime scadenze" (aggiunto 16/12) | https://www.youtube.com/shorts/h2h9wwK6YWI
- Nota 17/12: per "risparmiare stipendio 2027" e "come risparmiare ogni mese" escono soprattutto Short di notizie fiscali, negozi e canali anonimi con immagini AI e dati senza fonte (es. Pr8eWxYu6Js): non aggiunti.
- poggileonardo_finanza | schede ferme di 11 s con una cifra grande e domanda al pubblico, serie "Stipendi, conti chiari"; CTA consulenza (solo come modello di grafica, aggiunto 18/12) | https://www.youtube.com/shorts/vUVTOjD_dt0
- Nota 18/12: per "tredicesima 2026" i primi 3 risultati sono schede ferme di 6-11 s (anche UkVj_k3q2JE, canale non visibile).
- canale con logo "BS" (nome non leggibile) | intervista doppia a schermo diviso: due strumenti diventano due persone con le stesse domande (aggiunto 19/12) | https://www.youtube.com/shorts/6ODyqpQD53Q
- Nota 19/12: per "conto deposito o investire" il primo risultato è di Facile.it (azienda di confronto, non un modello).
- serie "Il perché delle cose" (nome del canale non visibile) | omini stilizzati bianchi su fondo scuro, domanda "perché X guadagna anche se…", "trucco" a metà, CTA "mandalo a chi…"; il formato più vicino a Marco e Sara (aggiunto 20/12) | https://www.youtube.com/shorts/JDzvS5Hfjgk
- Nota 20/12: per "bolletta luce come leggerla" il primo risultato è di Roberto Usai (aEClwTlABNs, 81 s, bolletta di esempio evidenziata dall'alto); per "abbonamento palestra soldi" il primo è startingfinance (-hPHFOOKX20), lo stesso video uscito su Instagram e TikTok a giugno.
- Nota 21/12: per "speso troppo a Natale" il primo è GlbJbrOWEKw (logo "Omney", probabilmente un marchio: solo come modello di CTA di salvataggio); per "risparmiare per le vacanze" il secondo è di Cofidis (31cmuLCFkqo, finanziaria: non un modello). Per "spese annuali" esce solo un video sui depositi postali, fuori tema.
- Destinazione Patrimonio | voce narrante senza volto, sfondi scuri con testo bianco e oro, fonti in descrizione; troppi numeri (solo come modello di grafica, aggiunto 22/12) | https://www.youtube.com/shorts/s0Pe5IBFyD8
- Nota 23/12: per "mutuo tasso fisso o variabile 2026" il primo è lWwh7BJ51xA (variabile con tetto, 2:52, canale non visibile), il secondo è futurascf (società di consulenza, tassi di novembre 2025: superato). Per "bilancio fine anno" esce solo M_6I0UTvWvc, scheda di 6 s.
- Nota 24/12: per "affitto o mutuo conviene" escono due Short di metaskill/ioinvesto (YbblAPL1dIg, i6r5TrzhgE4) e zfYD_MeYDuw, canale non visibile: lavagna, 2-3 minuti, nessuno aggiunto. Per "ChatGPT spese" esce solo un video sugli investimenti; per "bilancio spese 2026" solo la Legge di Bilancio.
- Nota 25/12: per "abbonamento palestra non ci vai" escono ioinvesto (neJNVDxhFeE), la serie "Ti stanno fregando" (DXWoUAv4DMA, 32 s, canale non visibile) e TommyInveste (05DkPPovGMM, ragazzo a cartoni, molte cifre senza fonte): nessuno aggiunto. Per "soldi regalati a Natale" esce solo un quiz in inglese e una promozione bancaria.
- Soldi Smart | schede beige su fondo scuro con oggetti disegnati, risposta netta a 4-5 s, eccezioni a metà, CTA "salva"; norme citate da verificare sempre (aggiunto 26/12) | https://www.youtube.com/shorts/BW9J0cdwJCU
- Nota 26/12: per "aumento stipendio" escono jTBn27TYp2M (parla di entrate passive e crescita patrimoniale: non un modello) e EvUhkpw068M (stipendi e potere d'acquisto, 96 s, canale non visibile): nessuno aggiunto.
- theitalianmoney | ragazzo a cartoni su blu scuro e oro, 25 s, risposta a 6 s; il più simile a Marco e Sara, ma da metà video vende un kit: solo come modello di ritmo, tenere la nostra grafica distinguibile (aggiunto 27/12) | https://www.youtube.com/shorts/5WpooyrrD_k
- Nota 27/12: per "saldi invernali come non farsi fregare" esce solo risparmiofacile (See8m62AVck, 51 s, primo consiglio a 8 s), non aggiunto: al massimo un canale nuovo al giorno.
- Nota 28/12: per "soldi in coppia dividere le spese" esce solo cG2LeisAdcI (93 s, canale non visibile, parola chiave COPPIA); per "truffa sms banca" WalyIcw03rI e aDG76fyvZpA (Grandi Terre Reggiane, consigli contro le truffe, non di finanza personale): nessuno aggiunto.
- Nota 29/12: per "aumento affitto ISTAT inquilino" esce solo un'agenzia immobiliare (wTsQYsLUax0, 59 s, parla ai proprietari); per "risparmiare sulla spesa al supermercato" MoltoFood Leggo (bs9PCut1A_4, scheda muta di 5 s) e un quotidiano: nessuno aggiunto.
- (da trovare con la ricerca) altri canali italiani di risparmio, budget, ETF e PAC spiegati

## TikTok (da costruire con la ricerca)
- mikypacia | tredicesima e regali a fasce di budget (aggiunto 15/12) | https://www.tiktok.com/@mikypacia/video/7714589786027216161
- Nota 15/12: l'oEmbed di TikTok ora restituisce solo il player, senza titolo né copertina; la data si ricava dall'ID del video (ID >> 32 = secondi Unix).
- finanzasenzaparoloni | post a foto sulla tredicesima divisa in percentuali (aggiunta 17/12) | https://www.tiktok.com/@finanzasenzaparoloni/photo/7715499576957947158
- nundiniconsulting | consulenza del lavoro, titoli-avviso con ⚠️ su tredicesima e busta paga (aggiunto 18/12) | https://www.tiktok.com/@nundiniconsulting/video/7717619099278265639
- budgeting.with.eofficial | budget dei regali per persona, video-risposta ai commenti (aggiunta 19/12) | https://www.tiktok.com/@budgeting.with.eofficial/video/7712904269963267367
- ioinvesto_official | calcoli di tutti i giorni (costo a volta dell'abbonamento in palestra) (aggiunta 20/12) | https://www.tiktok.com/@ioinvesto_official/video/7707300930601094402
- Nota 20/12: "risparmiare vacanze estate" su TikTok dà solo agenzie di viaggio e giornali: nessun creator di finanza.
- lesslydaily | spese annuali divise in 12 quote, carosello di foto con domanda finale (aggiunta 21/12) | https://www.tiktok.com/@lesslydaily/photo/7719949343620468007
- Nota 22/12: per "affitto o mutuo" escono ascesa.mind (21/12, non aggiunta: non sappiamo che cosa vende), un video lexplain del 2023 e marchi del settore casa.
- Nota 23/12: per "sfida risparmio 2027" esce cashstuffingwithg (buste di contanti e sfide, 12/12), non aggiunta: non sappiamo che cosa propone. Per "budget regali Natale" escono un programma TV (mattino5tv) e idee regalo: nessun creator di finanza.
- Nota 24/12: per il bilancio di fine anno escono giuseppe_marcozzi (3 domande, 18/12) e dimmicosacerchi (riepilogo cashback), non aggiunti: non sappiamo che cosa propongono. ioinvesto_official ha un video del 10/12 sulla tredicesima in 3 modi.
- Nota 25/12: per la palestra a gennaio esce simonebrio_ (25/11), non aggiunto: non sappiamo che cosa propone. Per i soldi ricevuti a Natale escono solo idee regalo, un negozio di portafogli (frattolab) e gobravoitalia (azienda, stime sulle spese: da non usare).
- Nota 26/12: per "aumento stipendio" esce larivincitadelrisparmio (7/11, oltre 30 giorni: non aggiunta); per carte regalo e commissioni di prelievo solo video del 2024-2025 o di testate giornalistiche; per i propositi 2027 di nuovo giuseppe_marcozzi.
- Nota 27/12: per i saldi esce riccardo_senzacqua (25/12, date e regole del cartellino), non aggiunto: non sappiamo che cosa propone. Per cashback e rimborsi solo dimmicosacerchi (settembre) e un video di viaggi.
- Nota 28/12: per le spese di coppia escono solo una pagina di ricerca di TikTok e un video del Corriere del 2025; per gli SMS truffa TG1 (10/12), un'azienda (17/11) e sai_cosa_ti_spetta (22/12, euro digitale), non aggiunto: non sappiamo che cosa propone.
- Nota 29/12: per la spesa al supermercato escono clarissa.eats (11/12) e mealswith.bazzi (7/12), creator di cucina; per l'aumento dell'affitto solo avvocati e un video sui negozi, due su tre del 2025: nessuno aggiunto.
- (da trovare) altri creator italiani di finanza personale per giovani

## Pagine tolte
- alfiobardolla (15/12): Reel del 13/12 su quanto può salire Bitcoin e vendita di eventi "libertà finanziaria"; contro la regola "mai crypto facili o promesse di guadagno".
- giadas_pretties (25/12): da oltre una settimana pubblica solo annunci della sua app (20 like), nessuna idea utile. Si può riprendere dopo il lancio di gennaio, se torna a parlare di risparmio.
- pecuniami (26/12): nessun Reel nuovo dal 14/12 in sei giri, pubblica solo post. Si può riprendere se torna a fare Reel: ultimo https://www.instagram.com/reel/Dg97QrXBUp5/.

## Regole della lista
- Al massimo 12 pagine per piattaforma. Una pagina che per 7 giorni non porta nessuna idea utile si toglie (scrivilo nel diario).
- Ogni giorno si può aggiungere 1 pagina nuova trovata con la ricerca (Reel italiani di finanza personale con molti commenti).
- Mai pagine che vendono trading, segnali, crypto "facili" o promettono guadagni: non sono un modello per noi.
