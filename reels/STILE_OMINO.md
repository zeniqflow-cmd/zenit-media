# Scheda di stile: Marco e Sara (rig `reels/src/omino_rig.py`)

Stile "B – illustrazione flat", rifatto da zero su skia-python con contorni lisci e antialias.
Le figure sono in vista frontale e sono illustrazioni editoriali pulite: sagome piene, una sola ombra morbida in basso a destra e nessuna linea di contorno.

## Proporzioni (a `scale = 1`, in px)
| parte | misura |
|---|---|
| altezza totale | circa 480 (Marco), circa 510 (Sara con lo chignon) |
| **scala nei Reel (v2, aggiornata in v3, vedi sotto)** | `scale = 1.35` con il suolo a y = 1380: figure di 650-690 px (35 % di 1920), testa di 49 px su un telefono largo 360 px. È la scala massima compatibile con il monitor (y 420-670) e i sottotitoli (da y 1442). Nelle scene senza monitor si può salire a 1.5-1.6. Il salto alto 125 × 1.35 = 170 px vuole quei 170 px liberi sopra la testa |
| **scala per scena (v3)** | `1.55` nelle scene senza monitor (figure di circa 790 px, 41 %). `1.45` con il monitor alzato verso la barra di Instagram: il bordo inferiore del monitor sta 18 px sopra il punto più alto del dito che indica, calcolato con `joints`. Il suolo resta a y = 1380. Posizioni: a 1.55 Marco x = 275 e Sara x = 745, a 1.45 Marco x = 250 e Sara x = 800. Le mani restano entro x ≤ 990 sopra y = 1000 ed entro x ≤ 930 nella fascia delle icone. Sopra la testa del personaggio che salta servono circa 195 px liberi |
| testa | ovale 108 × 117 (`HEAD_K = 1.1`, v2). Occhi 17 × 24, sopracciglia spesse 6 |
| busto (maglione) | 110 di larghezza alle spalle, 160 di altezza. L'orlo copre la vita dei pantaloni |
| braccio | 84 + 76 (spalla-gomito-polso). Manica da 37 alla spalla, 30 al gomito, 26 al polso |
| gamba | 98 + 92 (anca-ginocchio-caviglia). Pantalone da 44 alla coscia, 34 al ginocchio, 31 alla caviglia |
| mani | sagomate col pollice: aperta, pugno, indice teso, dita aperte. Escono dal polsino |
| scarpe | di tre quarti, con la punta verso l'esterno e la suola chiara |

## Colori
Lo sfondo è NAVY (31,42,68) a puntini (44,56,84). La pelle è (243,220,199) e le ombre si ricavano mescolando ogni colore con INK.
- **Sara** (corporatura 0.93, spalle più strette): maglione SAGE, sciarpa GOLD a due code con righe e frange, pantaloni grigio caldo (118,106,100), scarpe GOLD con suola crema, capelli castano scuro (66,46,40) con chignon ed elastico GOLD_D.
- **Marco** (corporatura 1.04): maglione (112,128,160), sciarpa CREMA, chino (196,180,150), scarpe cuoio (122,84,62), capelli INK corti con ciuffo.

## Regole di disegno (contro l'effetto "trasparente")
1. Ogni capo è **una sola sagoma opaca**. Il maglione è l'unione con PathOps di busto e maniche, i pantaloni di bacino e gambe, la testa di viso e orecchie.
2. L'ombra si disegna **dentro** la sagoma, in un layer con modalità SrcATop. Prima si riempie tutta la sagoma col tono d'ombra, poi ogni pezzo spostato verso la luce (in alto a sinistra) col tono pieno. L'ombra resta solo sul bordo in basso a destra. Nessuna linea interna e nessun pezzo semitrasparente.
3. Ci sono solo dettagli interni voluti: orlo e polsini a coste, ombra dell'avambraccio sul busto (solo quando il braccio passa davanti), suola, righe della sciarpa e riflesso dei capelli. Sono tutti ritagliati dentro la loro sagoma.
4. Gli arti sono tubi affusolati con un raccordo ad arco al gomito e al ginocchio, quindi non si vedono cerchi alle giunture. In vista frontale il ginocchio è in scorcio: si accorcia e si apre al massimo di 14 px, così le gambe non diventano storte.

## Pose disponibili
`idle` (fermo), `sad` (triste), `happy_jump` (anticipazione, salto, atterraggio e poi felice), `happy`, `point` (indica in diagonale verso il lato in cui guarda), `point_up` (indica il monitor sopra di sé), `press_button` (carica, spinta, rilascio, e poi la mano torna aperta), `surprised` (sorpreso), `explain` (spiega a braccia aperte, con la bocca che parla), `think` (pensa, col pugno al mento), `count_coins` (conta le monete: una moneta in più ogni 0,5 s, fino a 5), `walk` (passo sul posto: lo spostamento in x lo fa il Regista).

Nelle pose di gesto il canale `turn` gira testa e busto di tre quarti verso il lato in cui il personaggio guarda.

Oggetti di scena nel modulo:
- `rain_cloud(canvas, x, y, t, s)`: la nuvola sopra chi è triste
- `sparkles(canvas, x, y, t, s)`: le stelline di chi è felice

Tempi utili per sincronizzare la scena:
- `JUMP_TAKEOFF = 0.32 s`: stacco da terra
- `JUMP_LAND = 0.80 s`: atterraggio
- `PRESS_CONTACT = 0.45 s`: il dito tocca il pulsante

Tutti i tempi partono dall'inizio della posa.

## Regole di movimento
- **Transizioni**: una molla smorzata fa partire lentamente il movimento, con un piccolo rimbalzo (3-9 %) e poi l'assestamento. La durata dipende dalla posa (`ENTER`): in genere 0,45-0,5 s, triste 0,7 s, preme 0,35 s, salto 0,22 s, sorpreso 0,3 s.
- **Azione sovrapposta**: il viso cambia per primo, poi corpo e testa (+0,05 s), braccia (+0,08 s) e mani (+0,12 s). Le braccia hanno una piccola anticipazione in senso contrario.
- **Salto**: 0,24 s di carica (scende di 30 px e si schiaccia del 7 %), spinta con allungamento dell'8 % e braccia che salgono ad arco, parabola di 125 px con le gambe raccolte, atterraggio con schiacciamento e ginocchia che assorbono, poi un piccolo saltellare felice.
- **Moto secondario**: la sciarpa è una catena Verlet che oscilla al massimo di 55° e non sale mai sopra il nodo. Chignon e ciuffo seguono una molla guidata dall'accelerazione della testa. Se il personaggio si sposta, la sciarpa resta indietro.
- **Da fermo** (v2, ben visibile): il busto respira del 2,5 % ogni 3 s e le spalle si muovono di ±3 px. Il bacino oscilla di ±6,5 px ogni 4,2 s, il busto si inclina di ±2°, la testa di ±3°. Il primo battito di ciglia arriva entro 0,8 s, poi uno ogni 2,3-4,5 s (a volte doppio) e uno a ogni cambio di posa.
- **Triste**: il sospiro parte a 0,3 s (spalle su di 10 px, poi giù più di prima, testa che cade). La nuvola la disegna il Regista con `rain_cloud`.
- **Stacco al cambio scena** (v3): `(t, "posa", 0)` fa partire la posa nuova senza transizione. Va usato quando le braccia, passando da una posa all'altra, farebbero un arco largo verso il bordo (per esempio da braccia in alto a "preme"). Altrimenti va lasciata la transizione a molla.
- **Contatori**: i numeri sul monitor contano da 0 al valore in 0,8 s, rallentando alla fine, e chiudono con un piccolo rimbalzo. Il conteggio parte nell'istante `PRESS_CONTACT`.
- **Regole di regia**: la posa cambia nello stesso istante del cambio scena e l'anticipazione sta dentro la scena. C'è una sola differenza per scena: i due non fanno la stessa emozione insieme. Il gesto di indicare spetta a chi possiede il numero.
- **Espressioni**: sopracciglia, occhi (aperti, chiusi felici, sgranati) e bocca (chiusa, aperta col sorriso, a O) sono canali continui, quindi cambiano in modo fluido.

## Come si usa (per il Regista)
```python
import skia
from omino_rig import Character, SARA, MARCO, dotted_background, characters_layer, PRESS_CONTACT

marco = Character(MARCO, facing=1,  timeline=[(0, "idle"), (1.7, "sad"), (5.1, "surprised")])
sara  = Character(SARA,  facing=-1, timeline=[(0, "idle"), (1.7, "explain"), (3.4, "happy_jump"), (5.1, "press_button")])
# oppure: sara.at(6.0, "press_button", dur=0.4)

# A) fotogramma tutto in skia
surf = skia.Surface(1080, 1920); cv = surf.getCanvas()
marco.draw(cv, 270, 1380, 1.35, t); sara.draw(cv, 800, 1380, 1.35, t)

# B) fotogramma fatto in PIL: livello trasparente da comporre
layer = characters_layer(1080, 1920, [(marco, 270, 1380, 1.35, t), (sara, 800, 1380, 1.35, t)])
frame = Image.alpha_composite(frame.convert("RGBA"), layer)

# punti utili: mani, punta del dito, testa, piedi (coordinate schermo)
j = sara.joints(5.1 + PRESS_CONTACT, 800, 1380, 1.35)   # j["tipL"], j["head_top"], ...
```
- Con `facing=1` il personaggio guarda a destra, con `facing=-1` a sinistra. Indica, preme e lo sguardo vanno da quel lato.
- Chiamate `draw` con `t` crescente fotogramma per fotogramma, così sciarpa e chignon si simulano bene. Se si salta avanti o indietro nel tempo, il rig si "riscalda" da solo (1,5 s di simulazione).
- Costo: circa 10 ms per fotogramma con due personaggi. 8,5 s a 1080×1920 si rendono in circa 6 s.
- Prova: `python3 reels/src/omino_rig_prova.py CARTELLA v2` produce `foglio_v2.png` e `prova_v2.mp4`. Con `--mini 1.0,2.4` produce una striscia a 360 px di larghezza per il controllo a misura telefono.

## Registro dei giri
### v1 (3/12/2026)
- **Cosa ho cambiato** rispetto allo stile B in PIL: ho buttato il disegno a "salsicciotti". Ora c'è un rig nuovo in skia con sagome uniche opache e ombra ritagliata dentro: niente busto a due pillole, niente cuciture. Ci sono gomiti e ginocchia veri con raccordo, mani e scarpe sagomate, testa con orecchie e capelli costruiti come forma unica, chignon dietro la testa. Il movimento ha transizioni a molla con rimbalzo, ritardi per gruppo, anticipazione e atterraggio nel salto, sciarpa e chignon che seguono, respiro, peso, ciglia e sospiro. Ci sono 8 pose e l'API `joints` per sincronizzare gli oggetti di scena.
- **Parere del Marketing**: voto 7/10, "quasi". Corpo opaco e senza cuciture, giunture, sciarpa e salto vanno bene. Problemi segnalati:
  1. personaggi troppo piccoli (25 % dell'altezza);
  2. i due fanno sempre la stessa emozione insieme, e Marco indica il numero di Sara;
  3. fermo e triste sembrano un'immagine immobile;
  4. sincronia: il salto parte prima della fine dell'anticipazione e le pose cambiano 0,3-0,5 s dopo il cambio scena;
  5. dopo aver premuto, la mano di Sara resta con l'indice teso;
  6. palette: il salvia sarebbe fuori marchio, il rosso del pulsante è troppo saturo, i pantaloni di Sara sono troppo vicini allo sfondo e al maglione di Marco.

  Richieste: visi più grandi del 30 %, salto e "preme" più scattanti, triste 0,7 s, pose "spiega", "pensa" e "conta le monete".
- **Decisione**: accetto tutto tranne il cambio del maglione salvia. Il salvia (143,169,152) è già il colore secondario dei Reel Zenith ed è il maglione dello stile B scelto da Gianni: cambiarlo lo deve decidere lui. Le altre correzioni sono nella v2.

### v2 (3/12/2026)
- **Cosa ho cambiato**:
  1. Scala a 1.35 con il suolo a y = 1380: figure al 35 %, testa ingrandita del 10 %, testa di 49 px a 360 px. Il 40-45 % chiesto non sta insieme a monitor e sottotitoli, quindi ho fissato la regola della scala per scena: fino a 1.5-1.6 quando la scena non ha il monitor.
  2. Video a 5 scene da 1,7 s con una sola differenza per scena: Marco triste con la nuvola mentre Sara spiega, poi Sara salta, poi Sara preme e Marco è sorpreso, infine Sara indica il proprio numero e Marco pensa.
  3. Respiro al 2,5 %, peso ±6,5 px, primo battito di ciglia entro 0,8 s, sospiro col calo delle spalle, nuvola.
  4. Ogni posa parte esattamente al cambio scena. Ho accorciato l'anticipazione del salto a 0,24 s e ora salta un solo personaggio.
  5. Dopo la pressione la mano torna aperta.
  6. Pantaloni di Sara grigio caldo, rosso del pulsante desaturato (184,104,90).
  7. Occhi, bocca e sopracciglia più grandi del 30 %, bocca triste più marcata.
  8. Transizioni: preme 0,35 s, salto 0,22 s, triste 0,7 s. Salto alto 125 px.
  9. Pose nuove: spiega, pensa, conta le monete, indica su. Testa e busto girati di tre quarti nei gesti, corporature diverse (Sara 0.93, Marco 1.04), mani più grandi del 25 %.
  10. Braccia del triste lasciate cadere invece che incrociate.
- **Parere del Marketing**: voto 8/10, "pronto", nessun blocco. Accetta il salvia (richiesta ritirata) e in parte la scala 1.35. Rifiniture richieste:
  1. applicare la regola 1.5-1.6 nelle scene senza monitor, e alzare il monitor per guadagnare spazio;
  2. in "pensa" l'avambraccio si perde nel maglione e lo sguardo non si legge;
  3. il "4.822 €" deve contare da 0, non ingrandirsi;
  4. il dito di Sara tocca il bordo del monitor;
  5. in "conta le monete" la mano libera ha l'indice teso e le monete sono piccole; in "spiega" la mano di Sara finisce a 80 px dal bordo destro, nella fascia delle icone.
- **Decisione**: accetto tutte e cinque le richieste, monitor alzato compreso. Sono rifiniture coerenti con le regole che avevo scritto io.

### v3 (3/12/2026)
- **Cosa ho cambiato**:
  1. Scala per scena: 1.55 senza monitor (figure al 41 %), 1.45 con il monitor alzato e posizionato in automatico 18 px sopra il dito più alto (API `joints`).
  2. "Pensa": gomito staccato in fuori, avambraccio in diagonale sul petto con un'ombra portata più scura, pugno al mento fuori dalla sagoma, sguardo deciso in alto di lato (spostamento degli occhi aumentato).
  3. Contatore che va da 0 a 4.822 € in 0,8 s, a dimensione fissa, con un piccolo rimbalzo alla fine.
  4. Dito di Sara sotto il monitor: lo garantisce il calcolo del punto 1 su tutta la scena, rimbalzi compresi.
  5. "Conta le monete": mano libera aperta, monete 1,5 volte più grandi. "Spiega" ora è asimmetrico: il braccio vicino si apre verso l'altro personaggio, la mano lontana resta davanti al petto.

  In più:
  - opzione `dur=0` per lo stacco netto al cambio scena;
  - slancio del salto "in avanti", con le braccia in scorcio, così le mani non spazzano più di lato;
  - "sorpreso" più raccolto;
  - verifica numerica delle mani su tutti i fotogrammi: x massima 990 (in alto, durante il salto), 928 nella fascia delle icone; il pulsante non si sovrappone a Marco.
- **Parere del Marketing**: (non necessario per l'approvazione: v2 era già "pronto" e la v3 applica tutte le sue rifiniture)
- **Decisione**: **APPROVATO v3.** Motivi:
  - i difetti di Gianni sono risolti in ogni fotogramma controllato: nessuna trasparenza, nessuna cucitura, articolazioni vere, movimento con anticipazione, assestamento e moto secondario;
  - tutte le richieste del Marketing su v1 e v2 sono applicate o motivate (il salvia è rimasto, il Marketing ha ritirato la richiesta);
  - a 360 px visi ed emozioni si leggono e le mani restano fuori dalla fascia delle icone;
  - il rendering resta veloce (8,5 s di video in circa 6 s).

  Limiti noti, da affrontare solo se un copione li richiede:
  - la camminata è solo frontale, sul posto;
  - nel tre quarti non c'è un vero braccio "dietro" il corpo;
  - nello slancio del salto le mani passano davanti al viso per 2 fotogrammi;
  - in "sorpreso" la mano di Marco sfiora il bordo sinistro per 1-2 fotogrammi (lato senza icone).

### v3.1 (3/12/2026, manutenzione durante il Reel omino_pac)
- **Cosa ho cambiato**: due correzioni del rig, trovate con il controllo automatico della regia sul primo Reel vero. Il disegno e lo stile non cambiano.
  - "sorpreso": i gomiti si piegano prima che le braccia si alzino (`EXTRA_DELAY`).
  - "happy": in entrata le braccia salgono "in avanti", in scorcio e con il gomito che si piega subito (transizione a 0,2 s). Il ritorno a "happy" dopo l'atterraggio del salto non cambia.
  - Senza queste correzioni, nel passaggio dalle braccia lungo i fianchi alle braccia alzate le mani spazzavano di lato fino a x ≈ 1030, nella fascia delle icone di Instagram.
- **Decisione**: approvato, perché è coerente con la v3. Regola per il Regista: ogni Reel fa un controllo delle mani in tutti i fotogrammi (vedi `check_layout()` in `reel_2026-12-03_omino_pac.py`).

### v3.2 (3/12/2026, feedback di Gianni sul Reel omino_pac)
- **Feedback di Gianni** (testuale): "È ancora un po migliorabile l'espressione triste dei personaggi è un po angosciante per lo meno è il feedback personale che ho avuto nel guardarlo. E nel momento in cui la ragazza accumula denaro non è coerente con le mani forse sarebbe meglio far figurare il denaro di lato che cresce."
- **Cosa ho cambiato**:
  1. **Triste**: ora è "deluso, abbacchiato" ma sereno. Le sopracciglia non sono più a tetto (inclinazione da 1.15 a 0.5, alzate di poco), la bocca è appena all'ingiù (sorriso da −1.0 a −0.25), lo sguardo è in basso con gli occhi aperti, le guance hanno un leggero rossore (0.4). Durante il sospiro le palpebre si abbassano per un momento: il rig ora le disegna come occhio pieno tagliato in alto, con l'angolo esterno un po' più basso. La tristezza si legge soprattutto da postura, sospiro e nuvoletta. Ho provato anche gli occhi semichiusi fissi, ma sembravano "seccati" e li ho scartati.
  2. **Posa nuova `pleased`** (contento che guarda di lato e in basso, verso la pila).
  3. **Reel, scena 5**: Sara non conta più le monete in mano. Accanto a lei, verso il centro, c'è una pila di monete oro che cresce con il valore del PAC: una moneta ogni 100 €, da 18 a 48. Le monete cadono e si impilano con un piccolo rimbalzo, nello stesso istante in cui il contatore supera ogni centinaio. Accanto a Marco c'è una pila ferma da 18 monete (1.830 € in contanti), per contrasto. Così resta una sola differenza: la pila di Marco è ferma, quella di Sara cresce. Il salto di gioia finale non cambia.
- **Decisione**: approvato v3.2. `check_layout()` è verde, l'emozione si legge a 360 px (fotogrammi 8,0 / 9,5 / 12,5 / 15,0 / 17,5 / 19,5 s) e le pile si capiscono a colpo d'occhio.
