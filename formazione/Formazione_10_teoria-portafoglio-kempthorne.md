# Formazione n. 10 – Teoria del portafoglio: Markowitz, correlazione e frontiera efficiente (Peter Kempthorne, MIT)

## Scheda
- **Titolo:** Lecture 14: Portfolio Theory
- **Relatore:** Peter Kempthorne (docente del corso, MIT)
- **Corso:** 18.S096 Topics in Mathematics with Applications in Finance, MIT OpenCourseWare
- **Anno:** autunno 2013 (nella lezione cita il Nobel a Fama "di due settimane fa", annunciato a ottobre 2013)
- **Link:** https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-14-portfolio-theory/
- **Trascrizione:** https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/1d785287f238bbd6ef61d14ad727085b_ywl3pq6yc54.pdf (25 pagine, completa)
- **Punteggio: 10/10** – istituzione riconosciuta (MIT) e docente del corso; pertinenza +3 (teoria del portafoglio e diversificazione); trascrizione completa +2; nessuna vendita di corsi +2; teoria che non invecchia +2; inglese +1.

## Le idee chiave (fatti della lezione)
1. **Un portafoglio è un insieme di pesi che sommano a 1.** Il rendimento atteso è la media pesata dei rendimenti; il rischio (varianza) dipende anche da come i titoli si muovono insieme, cioè dalle covarianze. Kempthorne la definisce "uno degli argomenti più importanti della finanza".
2. **L'esempio a due titoli.** Titolo 1: rendimento atteso 15%, volatilità 25%. Titolo 2: 20% e 30%. Se i due sono incorrelati, combinarli dà un portafoglio meno volatile di entrambi, con un rendimento in mezzo. Con correlazione zero, il peso che minimizza il rischio è inversamente proporzionale alla varianza di ciascun titolo.
3. **La correlazione decide quanto vale la diversificazione.** Con correlazione positiva (0,4 e 0,8) il beneficio si riduce; con correlazione negativa (−0,4, −0,8) cresce; a −1 si può costruire un portafoglio a varianza zero, che è il principio delle coperture. Uno studente chiede se varianza zero significhi valore costante: sì, e in assenza di attriti dovrebbe rendere quanto il tasso privo di rischio. Il docente avverte però che "quasi niente ha volatilità zero".
4. **Portafogli dominati e frontiera efficiente.** Tenere tutto nel titolo 1 è una scelta inefficiente se esiste una combinazione con più rendimento e meno rischio. La frontiera efficiente è il bordo superiore delle combinazioni possibili: il meglio che si ottiene per ogni livello di rischio. Il problema di Markowitz (minimo rischio per un rendimento obiettivo) è un'ottimizzazione quadratica convessa, equivalente a massimizzare il rendimento a rischio dato.
5. **Le stime sono il punto debole.** Nelle simulazioni le medie campionarie si allontanano parecchio dai valori veri, mentre covarianze e correlazioni si stimano con più precisione. Il messaggio: bisogna essere "molto sensibili" alle stime che si usano; aiutano medie esponenziali e modelli a fattori.
6. **Con il titolo privo di rischio, tutti scelgono lo stesso mix rischioso.** Aggiungendo la liquidità remunerata, i portafogli ottimali sono tutti combinazioni di liquidità e di un unico portafoglio rischioso (il portafoglio di mercato): cambia solo la dose (separazione di Tobin). La retta che li unisce è la capital market line; la sua pendenza è l'extra-rendimento per unità di rischio del portafoglio di mercato, cioè il suo indice di Sharpe. Prendendo a prestito al tasso privo di rischio si va oltre il portafoglio di mercato: questa è la leva.
7. **Perché media e varianza bastano (quasi sempre).** Secondo la teoria dell'utilità attesa di von Neumann e Morgenstern, l'utilità cresce con la ricchezza ma sempre meno (avversione al rischio). Con un'approssimazione di secondo ordine, l'utilità attesa diventa "rendimento atteso meno un multiplo della varianza". L'analisi media-varianza è esatta con utilità quadratica o con rendimenti gaussiani; asimmetria e code grasse la rompono.
8. **Nella realtà ci sono i vincoli.** Niente vendite allo scoperto, tetti per singolo titolo, liquidità e volumi scambiati, limiti al turnover, scostamento dal benchmark (tracking error), neutralità ai fattori, lotti minimi e numeri interi di azioni (l'esempio: un'azione Google a circa 800 dollari). Quasi tutti si scrivono come vincoli lineari o quadratici. Sulla liquidità: se devi vendere, "non ci sarà liquidità".
9. **Esempio con i 9 ETF settoriali Usa (dal 2009, tetto 30% per settore).** Il peso più alto va ai beni di consumo di base, poi energia e sanità; consumi discrezionali e tecnologia entrano solo con obiettivi di rendimento alti. Alzando il tetto al 50% la frontiera cambia forma e a rendimenti alti scende. Con strategie long/short settoriali, poco correlate fra loro, il beneficio della diversificazione diventa "piuttosto drammatico". Il docente precisa che un test storico così "non è un contesto realistico" per decidere l'allocazione futura.
10. **Misure di rischio alternative alla varianza.** Deviazione assoluta media (adatta a distribuzioni con code più pesanti), semi-varianza (proposta dallo stesso Markowitz per guardare solo ai ribassi), VaR (la soglia di perdita al 5% o all'1%, che però non dice quanto si perde oltre) e CVaR (la perdita media quando si supera il VaR). Per i derivati, con payoff non lineari, serve cautela caso per caso.

**Il calcolo per i caroselli (mio, con i parametri della lezione).** Portafoglio a minimo rischio con i due titoli dell'esempio, rendimento atteso tra parentesi:

| Correlazione | Peso titolo 1 | Volatilità | Rendimento atteso |
| --- | --- | --- | --- |
| +0,8 | 92% | 25,0% | 15,4% |
| +0,4 | 65% | 22,6% | 16,8% |
| 0 | 59% | 19,2% | 17,1% |
| −0,4 | 57% | 14,9% | 17,2% |
| −0,8 | 55% | 8,6% | 17,3% |
| −1 | 55% | 0,0% | 17,3% |

Con correlazione zero il mix 59/41 ha meno rischio del titolo più tranquillo (19,2% contro 25%) e rende di più (17,1% contro 15%). Calcolo fatto in Python sulla formula della varianza a due titoli; nella lezione i grafici sono simulati e non riportano questa tabella.

## E in Italia? (verificato con fonti)
- **Il concetto meno conosciuto è proprio la diversificazione.** Nel Rapporto Consob 2024 sulle scelte di investimento delle famiglie italiane (indagine gennaio-marzo 2024, 2.011 investitori), solo il **58%** risponde correttamente alla domanda sulla diversificazione di portafoglio, il valore più basso dei cinque concetti testati; escludendo chi non risponde la quota sale dal 73% del 2022 al 77% del 2024. Il rischio di liquidità è conosciuto dal 54%. Fonte: Consob, Rapporto 2024 (PDF ripreso da dirittobancario.it, Fig. 2.1 e 2.5); pagina Consob del rapporto.
- **Comprare "la Borsa italiana" non basta a diversificare.** A fine marzo 2026 il settore bancario pesava il **36,74%** del FTSE MIB (40,78% a fine 2025); UniCredit e Intesa Sanpaolo da sole il 26,97%. Fonte: Milano Finanza, 24/4/2026. Un ETF sul solo FTSE MIB è quindi molto concentrato su un settore, cioè su titoli fortemente correlati tra loro.
- **I prodotti più diffusi sono a basso rischio.** Sempre nel Rapporto Consob 2024: certificati di deposito e buoni postali 48% degli investitori, titoli di Stato 39%, fondi comuni 36%, obbligazioni 35%, PIR circa 7%.
- **Da verificare:** la correlazione storica tra BTP e azioni italiane (in Italia spesso positiva nelle crisi dello spread, il che ridurrebbe il beneficio del classico mix azioni/BTP); il dato Consob 2024 sul numero medio di prodotti in portafoglio (Fig. 4.2, non letto); i pesi settoriali FTSE MIB aggiornati a dicembre 2026.

## Cosa significa per te (opinioni, con livello di fiducia)
- **Conta come si muovono insieme, non quanti titoli hai.** Dieci azioni bancarie italiane sono quasi un solo investimento. Fiducia alta.
- **Un fondo o ETF globale fa per te il lavoro di Markowitz** meglio di qualsiasi ottimizzazione fatta in casa, proprio perché le stime dei rendimenti attesi sono inaffidabili. Fiducia alta.
- **La leva non migliora il portafoglio, ne aumenta la dose.** Se il mix rischioso è già quello giusto, per avere meno rischio si aggiunge liquidità o BOT, non si cambiano i titoli. Fiducia media-alta (in pratica prendere a prestito costa più del tasso privo di rischio).
- **Diffida di chi ti mostra un "portafoglio ottimale" calcolato sul passato.** Lo dice lo stesso docente: un test storico non è realistico per il futuro. Fiducia alta.
- **Il rischio non è solo volatilità.** Liquidità (riuscire a vendere) e perdite estreme (CVaR) vanno guardate a parte. Fiducia alta.

## Idee per Zenith
1. **Due investimenti rischiosi insieme rischiano meno di ciascuno da solo. Il segreto si chiama correlazione** – l'esempio della lezione (15%/25% e 20%/30%) con la tabella: correlazione 0 → 19,2% di volatilità, −0,8 → 8,6%, +0,8 → nessun beneficio.
2. **Hai comprato "l'Italia" con un ETF FTSE MIB? Più di un euro su tre è in banca** – 36,74% al settore bancario a marzo 2026 (Milano Finanza), perché un solo Paese e un solo settore non sono diversificazione.
3. **Solo il 58% degli investitori italiani sa cos'è la diversificazione. Tu rispondi giusto?** – quiz A/B sul modello della domanda Consob (Rapporto 2024), poi la spiegazione con la frontiera efficiente.

## Limiti
- Lezione del 2013 con dati Usa (ETF settoriali dal 2009 al 2013): la teoria resta valida, gli esempi numerici no.
- È una lezione matematica: dimensionamento delle posizioni (Kelly), risk parity e drawdown non vengono trattati.
- Si sovrappone in parte alla Formazione n. 3 (Shiller, CAPM e diversificazione); qui la novità è la parte quantitativa (correlazione, stime, vincoli, misure di rischio).
- La trascrizione ha errori di trascrizione automatica e rimanda a slide non incluse; i pesi esatti del portafoglio al 10% di volatilità non sono detti a voce.
- La tabella delle correlazioni è un mio calcolo con i parametri della lezione, non un dato del docente.

## Fonti
- MIT OCW, 18.S096 Lecture 14 e trascrizione PDF (link nella scheda)
- Consob, Rapporto 2024 sulle scelte di investimento delle famiglie italiane: https://www.consob.it/web/area-pubblica/abs-rf/-/asset_publisher/Ir0V5xvz7Z8K/content/report-famiglie-2024/11973 · PDF: https://dirittobancario.it/wp-content/uploads/2024/07/Rapporto-sulle-scelte-di-investimento-delle-famiglie-italiane.pdf
- Milano Finanza, 24/4/2026: https://www.milanofinanza.it/news/sul-ftse-mib-le-banche-stanno-perdendo-la-loro-egemonia-ecco-i-nuovi-leader-che-guidano-l-indice-202604241719572961
