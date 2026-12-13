# Coda dei Reel (pubblicazione automatica)

(Scelta di Gianni il 13/12/2026. "silenzio-assenso": esce anche "in_attesa", come i caroselli, a meno che Gianni non scriva STOP. "vai esplicito": esce solo "approvato".)
(Gianni sceglie la modalità. "vai esplicito": esce solo una riga "approvato". "silenzio-assenso": esce anche "in_attesa", come i caroselli.)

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
