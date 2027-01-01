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

## Frequenza (approvata da Jonny il 19/12/2026)
- 1 video a settimana, esce la domenica alle 9:12 (ora italiana), sul Metodo Zen della settimana.
- Attività "Regista Approfondimento YouTube" (venerdì): prepara il video e lo mette in youtube/CODA_YOUTUBE.txt come
  in_attesa per la domenica dopo (silenzio-assenso: esce salvo STOP di Jonny).
- Attività "Pubblicatore Approfondimento YouTube" (domenica 9:12): pubblica la riga di oggi della coda.
- Windsor gratuito: dal 30/12/2026 1 solo upload YouTube A SETTIMANA (riparte il lunedì alle 9:00 italiane; prima era 1 al giorno). La domenica lo usa l'approfondimento:
  il Pubblicatore scrive una riga "youtube | saltato: approfondimento" in reels/ESITI_PIATTAFORME.txt, così lo Short
  della domenica non parte e il Pubblicatore TikTok/YouTube lo recupera lunedì.
- La voce costa 3-4 richieste Gemini TTS (limite gratuito: 10 al giorno per modello; il Regista dei Reel ne usa 1).
  Per le ancore usare gemini-3.5-flash-lite: gemini-flash-latest ha solo 20 richieste al giorno.

## Come si fa
1. Contenuto: `reels/src/yt_<data>_<tema>.py` (modello: yt_2026-12-15_scarica_dividi_scegli.py).
2. Voce: `python3 reels/src/yt_approfondimento.py voce <contenuto.py> <cartella>`
3. Controllo sincronia: trascrivere le frasi sospette (durata anomala); un taglio sbagliato si corregge con TAGLI
   (la coda passa alla riga dopo) o RIPRENDI (l'inizio della riga dopo torna indietro).
4. Video: `python3 reels/src/yt_approfondimento.py video <contenuto.py> <cartella> youtube/<data>_approfondimento_zenN.mp4`
   (scrive anche i capitoli). Descrizione in `youtube/<data>_approfondimento_zenN_youtube.txt` (riga 1 = titolo).
5. Pubblicazione: Windsor `youtube_upload_video`, account 199659, URL raw GitHub da main, public,
   made_for_kids false, category_id 27 (Istruzione).

## Registro
| data | file | stato |
|---|---|---|
| 2026-12-15 | 2026-12-15_approfondimento_zen3.mp4 | pubblicato 20/12 09:13, id 2rltNQvtXcs (https://www.youtube.com/watch?v=2rltNQvtXcs) |
| 2026-12-23 | 2026-12-23_approfondimento_zen13.mp4 | pubblicato 23/12 12:13, id uAtkvRlB5U4 (https://www.youtube.com/watch?v=uAtkvRlB5U4); uscita extra chiesta da Jonny, la domenica resta invariata |
| 2026-12-25 | 2026-12-25_approfondimento_zen11.mp4 | pubblicato 27/12 09:14, id tYhUcxEQyIk (https://www.youtube.com/watch?v=tYhUcxEQyIk); Metodo Zen #11, spese annuali |
| 2027-01-01 | 2027-01-01_approfondimento_zen16.mp4 | in_attesa per il 10/01; Metodo Zen #16, palestra e abbonamenti (il 3/1 Windsor rifiuterebbe: limite 1 upload a settimana) |
