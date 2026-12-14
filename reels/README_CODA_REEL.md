# Coda dei Reel (pubblicazione automatica)

Modalità: silenzio-assenso
(Scelta di Gianni il 13/12/2026. "silenzio-assenso": esce anche "in_attesa", come i caroselli, a meno che Gianni non scriva STOP. "vai esplicito": esce solo "approvato".)

Il Pubblicatore Reel (attività programmata, ogni giorno alle 12:41 ora italiana) legge `reels/CODA_REEL.txt`:
una riga per Reel, campi separati da ` | `:

    AAAA-MM-GG | file video in reels/ | didascalia in reels/ | stato

Stato (ultimo campo):
- `in_attesa`: pronto, aspetta il "vai" di Gianni (o esce da solo in modalità silenzio-assenso).
- `approvato`: Gianni ha detto "vai". Esce il giorno indicato.
- `bloccato`: non esce.
- `pubblicato HH:MM media_id <id>` / `errore: <motivo>`: scritto dal Pubblicatore Reel.

Regole: al massimo 1 Reel al giorno, solo la riga con la data di oggi. Video MP4 1080x1920, 3 s - 15 min, sotto 100 MB.
Instagram via API non permette di aggiungere un brano della libreria: l'audio è quello del file (voce).
Chi prepara un Reel (Regista o altri) aggiunge la riga in coda con la prima data libera e stato `in_attesa`.

## Voce (dal 13/12/2026)
Voce ufficiale: **Google Gemini TTS, voce Leda** (scelta da Gianni il 13/12/2026 tra Aoede, Leda e Sulafat):
`python3 reels/src/voce_gemini.py <script> <out> Leda gemini-3.1-flash-tts-preview` (stesso timeline.json di voce_reel.py; file finale `_voce_sara.mp4`).
Il piano gratuito concede circa 10 richieste al giorno per modello: lo script fa UNA richiesta per Reel e taglia le frasi sulle pause. Se dice "finite le richieste gratuite di oggi", riprova il giorno dopo.
Dopo il render controlla che i sottotitoli cadano sulle frasi giuste (lo script stampa la durata di ogni frase).
Kokoro (voce_reel.py) NON si usa più: Gianni l'ha trovata troppo artefatta. Se Gemini non risponde (chiave o rete), non pubblicare con Kokoro: segnalalo.
Serve l'ambiente cloud "zenit-media" con la variabile d'ambiente GEMINI_API_KEY (il segreto di rete non funziona: il modulo non accetta l'header senza prefisso).

## Altre piattaforme: TikTok e YouTube Shorts (dal 14/12/2026)
Gianni (14/12/2026): "Il lavoro della Zenith non si deve limitare a IG ma anche a TikTok e YouTube."
Lo stesso Reel (stesso MP4 verticale con la voce) esce anche su TikTok e come YouTube Short, con l'attività "Pubblicatore TikTok e YouTube" delle 12:53, dopo l'uscita su Instagram delle 12:41. Instagram resta la piattaforma principale.

**Attivazione:** una piattaforma si usa solo se su Windsor (get_connectors) c'è un account collegato per `tiktok_organic` o `youtube`. Se non c'è, si salta in silenzio (riga "non collegato" nel diario, nessun errore, nessuna notifica). Il collegamento lo fa Gianni dal link di Windsor: noi non apriamo né colleghiamo account.

**Testi per piattaforma** (li scrive chi prepara il Reel, accanto alla didascalia IG, stesso nome base):
- `reels/<base>_tiktok.txt`: didascalia TikTok, massimo circa 800 caratteri. Gancio nella prima riga, i 3 passi in breve, domanda A/B, "🎁 Commenta ZEN: ti dico dove scaricare gratis <regalo> in PDF", "Voce sintetica creata con l'IA. Esempio didattico. Non è consulenza finanziaria.", 4-5 hashtag (#finanzapersonale #risparmio #soldi … #imparacontiktok).
- `reels/<base>_youtube.txt`: riga 1 = titolo dello Short (massimo 100 caratteri, gancio + "| Metodo Zen #N #Shorts"), riga vuota, poi la descrizione: metodo in 3 passi, domanda A/B, link diretto al PDF regalo (`https://github.com/zeniqflow-cmd/zenit-media/blob/main/regali/<file>.pdf`), "Iscriviti per il prossimo", "Anche su Instagram: @zeni_thdigital", disclaimer IA e "Non è consulenza finanziaria.", 3 hashtag.
- Se un file manca, il Pubblicatore TikTok e YouTube lo ricava dalla didascalia IG (TikTok: prime righe fino a circa 800 caratteri + disclaimer + hashtag; YouTube: titolo = prima frase della didascalia accorciata + " | Metodo Zen #N #Shorts") e lo scrive nel diario.

**Parametri:**
- TikTok: Windsor `tiktok_organic` → `create_video_post` con `video_url` = URL raw GitHub del video, `caption` = file _tiktok. Pubblica subito (TikTok non programma).
- YouTube: Windsor `youtube` → `upload_video` con `video_url` = URL raw, `title` = riga 1, `description` = resto del file, `made_for_kids` false, `privacy_status` public, `category_id` 27 (Istruzione), `tags` dagli hashtag senza #. Video verticale sotto i 3 minuti = YouTube Short.

**Esiti:** `reels/ESITI_PIATTAFORME.txt`, una riga per Reel e piattaforma: `AAAA-MM-GG | video | tiktok|youtube | pubblicato HH:MM id <id>` oppure `errore: <motivo>`. La riga di CODA_REEL.txt resta solo per Instagram.

**Recupero:** al massimo 1 video al giorno per piattaforma. Se oggi non c'è un Reel nuovo (o Instagram non l'ha pubblicato), il Pubblicatore TikTok e YouTube pubblica sulla piattaforma il Reel più vecchio di CODA_REEL.txt già "pubblicato" su Instagram e non ancora presente in ESITI_PIATTAFORME.txt per quella piattaforma. Così, quando Gianni collega un account, i Metodo Zen già usciti arrivano anche lì, uno al giorno.

**Regalo "Commenta ZEN" fuori da Instagram:** su TikTok e YouTube non c'è il messaggio privato automatico. Il Community manager risponde ai commenti "ZEN": su YouTube con il link diretto al PDF; su TikTok (i link nei commenti non si aprono) con "Il PDF è gratis: scrivi ZEN sotto lo stesso video su Instagram @zeni_thdigital e te lo mando in privato".

**TikTok IN PAUSA (14/12/2026):** il primo tentativo è stato rifiutato da TikTok: "The video URL must be on a domain or URL prefix verified for Windsor's TikTok app" (raw.githubusercontent.com non è verificato). Finché questa riga c'è, il Pubblicatore TikTok e YouTube NON tenta TikTok: scrive nel diario "TikTok in pausa (dominio non verificato)", senza notifica. YouTube funziona (primo Short 14/12, id YypkcbK-fJc).

**Limite noto:** TikTok scarica il video solo da domini verificati per l'app di Windsor. Se rifiuta l'URL di raw.githubusercontent.com, l'esito sarà "errore: dominio non verificato" e va trovata un'altra strada (il Pubblicatore TikTok e YouTube lo scrive nel diario, lo Stratega lo porta a Gianni).
