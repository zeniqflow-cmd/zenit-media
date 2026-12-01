# Formazione n. 9 – Value at Risk: quanto puoi perdere in un giorno storto (Kenneth Abbott, MIT)

Doc: https://claude.ai/artifact/MvgGBZATjkGMUAk5Gqpbf1
Data: 01/12/2026

## Scheda

- **Titolo:** Lecture 7 – Value at Risk (VaR) Models
- **Corso:** 18.S096 Topics in Mathematics with Applications in Finance, MIT OpenCourseWare
- **Relatore:** Kenneth Abbott, responsabile operativo del Firm Risk Management di Morgan Stanley, docente di risk management alla NYU
- **Anno:** autunno 2013
- **Link:** [pagina della lezione](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-7-value-at-risk-var-models) · [trascrizione completa (PDF)](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/b75eea7a3809f49267f2d8ab1e5b64c6_92WaNz9mPeY.pdf) · [appunti della lezione](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/mit18_s096f13_lecnote7/)
- **Punteggio:** 9/10 (istituzione riconosciuta e relatore che insegna risk management; pertinenza +2 su 3 perché la parte matematica è pensata per banche, non per piccoli risparmiatori; trascrizione completa +2; nessuna vendita +2; teoria che non invecchia +2; inglese +1)

## Le idee chiave (fatti della lezione)

1. **Il risk manager ha tre compiti.** Far sapere al vertice quale rischio sta correndo l'azienda, impedire concentrazioni troppo grandi e, soprattutto, evitare le sorprese.
2. **"Quanto è grande grande?"** Stabilire se un'esposizione è eccessiva resta in parte una questione di giudizio ed esperienza. Il numero da solo non basta: va spiegato a chi decide con parole semplici e grafici.
3. **Il VaR guarda solo la coda.** Il Value at Risk risponde a una domanda: quale perdita viene superata solo nell'1% (o nel 5%) dei casi peggiori? Non dice quanto si perde oltre quella soglia.
4. **L'esempio di calcolo.** Se un titolo oscilla in media dell'1,8% al giorno (deviazione standard), con l'ipotesi di distribuzione normale la perdita giornaliera che viene superata solo una volta su cento è circa 2,33 × 1,8% ≈ 4,2%.
5. **La normale è solo un punto di partenza.** Secondo Abbott circa tre serie finanziarie su quattro hanno "code grasse": gli eventi estremi capitano più spesso di quanto la campana preveda. In un suo esempio la soglia dell'1% veniva superata nell'1,5% dei giorni.
6. **Le correlazioni contano quanto le volatilità.** Il rischio di un portafoglio dipende da quanto i titoli si muovono insieme. Con molti strumenti si usa la matrice delle covarianze, oppure si simulano migliaia di scenari (Monte Carlo) e si legge il risultato peggiore all'1%: su 10.000 scenari, il centesimo peggiore.
7. **Ogni stima ha un errore.** Anche la volatilità è stimata e può sbagliare. Cambiare il peso dato ai dati recenti può spostare molto il risultato: se un'ipotesi tecnica cambia tutto, è un campanello d'allarme.
8. **Dati e unità di misura sono le trappole più comuni.** Abbott racconta errori suoi su segni, unità e cambi quotati al contrario. Il consiglio: disegnare sempre i dati e controllare tutto, anche il software degli altri.
9. **La leva decide quanto si può perdere prima di saltare.** Il bilancio conta: con più debito, la stessa perdita consuma più rapidamente il capitale.

## E in Italia? (verificato con fonti)

- **Il VaR è già nei documenti dei prodotti che compri.** Nel KID dei prodotti d'investimento preconfezionati (PRIIPs) l'indicatore sintetico di rischio da 1 a 7 parte da una misura di rischio di mercato basata sul VaR al 97,5% sul periodo di detenzione raccomandato, convertita in una "volatilità equivalente". Le soglie: classe 1 sotto lo 0,5%, classe 4 tra 12% e 20%, classe 7 oltre l'80% ([Regolamento delegato UE 2017/653, Allegato II](https://www.dirittobancario.it/wp-content/uploads/sites/default/files/allegati/regolamento_delegato_ue_2017-653.pdf)).
- **Le code grasse si sono viste a Piazza Affari.** Il 12 marzo 2020 il FTSE MIB ha perso circa il 17% in una sola seduta, la peggiore della sua storia ([ANSA](https://ansa.it/amp/english/news/business/2020/03/12/milan-bourse-closes-almost-17-down_cd2da817-ad7d-46c8-a2ae-74071926e96c.html), [Il Sole 24 Ore](https://en.ilsole24ore.com/art/12-march-2020-1692percent-covid-AGTuUPyD)). Con una volatilità giornaliera "normale" dell'ordine dell'1-1,5%, un calo così è molte deviazioni standard oltre la media: secondo la campana non dovrebbe praticamente mai accadere (stima nostra, da verificare con i dati storici dell'indice).
- **Quante volte il VaR dei KID viene superato nella realtà:** da verificare, non ho trovato una fonte ufficiale italiana con questo dato.

## Cosa significa per te (opinioni, con livello di fiducia)

- **Prima di comprare, chiediti "quanto perdo in un anno brutto?" e non solo "quanto rende?".** Fiducia alta: è il cuore della lezione e vale per qualsiasi portafoglio.
- **Tratta il numero di rischio come un minimo, non come un massimo.** Il VaR dice dove inizia la zona dei disastri, non dove finisce. Fiducia alta.
- **Guarda l'indicatore da 1 a 7 del KID, ma non fermarti lì.** È utile per confrontare prodotti, però si basa su dati passati e su un modello. Fiducia media-alta.
- **Dimensiona le posizioni sulla perdita che sopporti.** Se un'azione può perdere il 40% e tu non reggi più di 2.000 euro di perdita su quella posizione, l'importo massimo è circa 5.000 euro. Fiducia media: è una regola pratica, non viene dalla lezione.
- **Diffida della leva.** Con prodotti a leva le code grasse colpiscono il capitale molto prima. Fiducia alta.

## Idee per Zenith

1. "Quanto puoi perdere in un giorno storto? Il numero che usano le banche (e che trovi nel KID)"
2. "La campana mente: perché i crolli di Borsa arrivano più spesso del previsto"
3. "Il rischio da 1 a 7 sui tuoi fondi: cosa misura davvero e cosa non ti dice"

## Limiti

- Lezione molto tecnica (matrici, autovalori, simulazioni): utile come fondamento, va tradotta molto per il pubblico di Zenith.
- Il relatore è un professionista di banca, non un accademico di ruolo; la lezione è del 2013 e non tratta in dettaglio stress test, crisi 2008 o Expected Shortfall, la misura che i regolatori hanno affiancato al VaR negli anni successivi.
- La stima su quante deviazioni standard valga il calo del 12 marzo 2020 è nostra e va verificata con i dati storici.
- La regola di dimensionamento delle posizioni è un'aggiunta nostra, non un contenuto della lezione.
