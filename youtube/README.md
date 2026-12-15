# YouTube: Approfondimenti Zen (video lunghi orizzontali)

Dal 15/12/2026. Oltre agli Short (ogni Reel IG ripubblicato, vedi reels/README_CODA_REEL.md), il canale ha un
video lungo che approfondisce il tema di un Metodo Zen già uscito.

## Formato
- 1920x1080, 3-4 minuti, 8-10 capitoli (vanno nella descrizione come capitoli YouTube).
- Marco e Sara (reels/STILE_OMINO.md), palette NAVY/GOLD/SAGE/CREAM, font Inter, voce Leda (Gemini TTS).
- Struttura: gancio (max 8 parole a schermo) · 1-2 studi dalle lezioni di Yale/MIT della cartella formazione/ ·
  i 3 passi del Metodo · rilancio a metà ("l'errore di quasi tutti") · riepilogo · regalo PDF e domanda nei commenti.
- Regole Zenith: max 1-2 numeri detti, niente promesse né titoli/fondi, fonti primarie con link nella descrizione
  (video della lezione + studio), chiusura "Esempio didattico. Non è consulenza finanziaria.", voce IA dichiarata.

## Frequenza proposta
- 1 video a settimana, la domenica alle 10:30 (ora italiana), sul Metodo Zen della settimana.
- La voce costa 3-4 richieste Gemini TTS (limite gratuito: 10 al giorno per modello; il Regista ne usa 1 al giorno).

## Come si fa
1. Contenuto: `reels/src/yt_<data>_<tema>.py` (modello: yt_2026-12-15_scarica_dividi_scegli.py).
2. Voce: `python3 reels/src/yt_approfondimento.py voce <contenuto.py> <cartella>`
3. Controllo sincronia: trascrivere le frasi sospette (durata anomala); un taglio sbagliato si corregge con TAGLI.
4. Video: `python3 reels/src/yt_approfondimento.py video <contenuto.py> <cartella> youtube/<data>_approfondimento_zenN.mp4`
   (scrive anche i capitoli). Descrizione in `youtube/<data>_approfondimento_zenN_youtube.txt` (riga 1 = titolo).
5. Pubblicazione: Windsor `youtube_upload_video`, account 199659, URL raw GitHub da main, public,
   made_for_kids false, category_id 27 (Istruzione).

## Registro
| data | file | stato |
|---|---|---|
| 2026-12-15 | 2026-12-15_approfondimento_zen3.mp4 | prova, in attesa del "vai" di Jonny |
