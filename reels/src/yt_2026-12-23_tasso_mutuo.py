"""Approfondimento Zen #13 (YouTube, orizzontale): "Blocca, Segui, Limita", tasso fisso, variabile e variabile con
tetto, 23/12/2026. Chiesto da Jonny; gemello del Reel reel_2026-12-23_tasso_mutuo.py.
Fonti lette il 23/12/2026:
- Banca d'Italia, guida "Comprare una casa: il mutuo ipotecario in parole semplici" (febbraio 2026)
- Banca d'Italia, L'economia per tutti: "Mutuo ipotecario" (Euribor + spread, nessuno puo' prevedere i tassi, portabilita'
  senza spese) e "Mutui: non solo tasso fisso o variabile" (cap = limite massimo, di solito costo iniziale piu' alto)
- BCE, ECB Data Portal, Euribor a 3 mesi, media mensile: sotto zero da maggio 2015 a giugno 2022, 3,97 % a novembre 2023
Numeri detti: quasi il 4 % e circa 165 euro (150.000 euro, 25 anni, rata costante: 711,32 al 3 %, 876,89 al 5 %).
Uso: vedi yt_approfondimento.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt_approfondimento import (W, CX, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, RED, GREY, PANEL,
                                text, spaced, rrect, chip, tag, passo, fonte, check, pop, stroke_paint,
                                _paint, _ease_out, _smooth, _clamp, impact)
from grafici_tassi import pannello, casa, euribor
import skia

TITOLO_SERIE = "APPROFONDIMENTO · METODO ZEN #13"
EUR = euribor()


def rata(c, tasso, anni):
    i = tasso / 1200; return c * i / (1 - (1 + i) ** (-anni * 12))


assert round(rata(150000, 3, 25)) == 711 and round(rata(150000, 5, 25)) == 877


def dopo(L, i, tl): return tl - L[i] if i < len(L) else -1


def curva(cv, k, linee, u, tetto=False, y=590, h=380):
    pannello(cv, text, CX, y, 960, h, k, linee, u, tetto, size=30, spessore=10)


def titolo(cv, s, tl, y=200):
    """titolo di capitolo senza numero: i numeri restano ai 3 passi del metodo"""
    k = pop(tl, 0.35)
    if k > 0: text(cv, s, CX, y, 66 * k, CREMA)


def nota(cv, s, tl, strong=True, col=GOLD, y=838, size=30):
    if tl > 0: tag(cv, CX, y, s, strong, col, int(size * pop(tl, 0.3)))


# ---------------------------------------------------------------- disegni delle scene
def s_gancio(cv, tl, L, r, t):
    a = pop(tl, 0.4) * (1 + impact(tl - 0.4, 0.05, rise=0.05, decay=7, freq=12))
    text(cv, "Che tasso scegli per il mutuo?", CX, 200, 74 * a, CREMA)
    if dopo(L, 1, tl) <= 0:
        casa(cv, CX, 640, 1.9, pop(tl - 0.2, 0.3))
        for i, (s, c, f) in enumerate([("Fisso", SAGE, NAVY), ("Variabile", RED, CREMA), ("Con tetto", GOLD, NAVY)]):
            chip(cv, CX + (i - 1) * 330, 760, s, c, f, k=pop(tl - 0.7 - 0.5 * i, 0.3), size=44)
        return
    text(cv, "Conta quanto può salire la rata.", CX, 310, 58 * pop(dopo(L, 1, tl), 0.3), GOLD)
    if dopo(L, 2, tl) > 0:
        for i, (s, q, c, f) in enumerate([("Non può salire", "parti dal fisso", SAGE, NAVY),
                                          ("Può salire", "valuta gli altri due", GOLD, NAVY)]):
            k = pop(dopo(L, 2, tl) - 1.6 * i, 0.3)
            if k <= 0: continue
            cv.save(); cv.translate(CX - 250 + 500 * i, 500); cv.scale(k, k)
            rrect(cv, 0, 0, 460, 190, 28, PANEL); rrect(cv, 0, 0, 460, 190, 28, c, stroke=4)
            text(cv, s, 0, -38, 46, CREMA); text(cv, q, 0, 38, 38, c, "Inter-SemiBold.otf"); cv.restore()
    if dopo(L, 4, tl) > 0: nota(cv, "IL TETTO PROTEGGE, MA NON È GRATIS", dopo(L, 4, tl), y=740, size=32)
    elif dopo(L, 3, tl) > 0:
        fonte(cv, ["Banca d'Italia: \"Comprare una casa. Il mutuo ipotecario\"", "Guida in parole semplici, febbraio 2026"],
              dopo(L, 3, tl), 760)


def s_fisso(cv, tl, L, r, t):
    passo(cv, 1, "BLOCCA", "il tasso fisso", tl)
    curva(cv, pop(tl - 0.4, 0.35), ["fisso"] if dopo(L, 4, tl) <= 0 else ["variabile", "fisso"],
          _smooth(_clamp((tl - L[1]) / max(1, L[3] - L[1]))) if dopo(L, 4, tl) <= 0 else 1)
    if dopo(L, 4, tl) > 0: nota(cv, "SE IL MERCATO SCENDE, LA RATA RESTA LÌ", dopo(L, 4, tl), False)
    elif dopo(L, 3, tl) > 0: nota(cv, "DI SOLITO ALL'INIZIO COSTA PIÙ DEL VARIABILE", dopo(L, 3, tl), True, SAGE)
    elif dopo(L, 2, tl) > 0: nota(cv, "RATA CERTA FINO ALLA FINE", dopo(L, 2, tl))


def s_variabile(cv, tl, L, r, t):
    passo(cv, 2, "SEGUI", "il tasso variabile", tl)
    if dopo(L, 4, tl) > 0:
        curva(cv, 1, ["variabile"], _smooth(_clamp(dopo(L, 4, tl) / 2.8)))
        nota(cv, "SCENDE: PAGHI MENO · SALE: PAGHI DI PIÙ", dopo(L, 4, tl), True, RED); return
    for i, (s, q, c) in enumerate([("Euribor", "indice di mercato, cambia", RED), ("Spread", "margine della banca, fisso", SAGE)]):
        k = pop(dopo(L, 2 + i, tl), 0.35)
        if k <= 0: continue
        cv.save(); cv.translate(CX - 275 + 550 * i, 560); cv.scale(k, k)
        rrect(cv, 0, 0, 460, 220, 28, PANEL); rrect(cv, 0, 0, 460, 220, 28, c, stroke=4)
        text(cv, s, 0, -35, 64, CREMA); text(cv, q, 0, 50, 30, c, "Inter-SemiBold.otf"); cv.restore()
    if dopo(L, 3, tl) > 0: text(cv, "+", CX, 560, 80 * pop(dopo(L, 3, tl), 0.3), GOLD)
    if dopo(L, 1, tl) > 0: nota(cv, "TASSO = INDICE + SPREAD", dopo(L, 1, tl), y=770, size=36)


def s_storia(cv, tl, L, r, t):
    titolo(cv, "Quanto può muoversi?", tl, 185)
    k = pop(tl - 0.2, 0.35)
    if k <= 0: return
    cv.save(); cv.translate(CX, 540); cv.scale(k, k); cv.translate(-CX, -540)
    rrect(cv, CX, 540, 980, 520, 28, PANEL)
    text(cv, "Euribor a 3 mesi, media mensile", CX - 450, 318, 28, CREMA, "Inter-SemiBold.otf", align="l")
    t0, t1 = 2014.0, EUR[-1][0]; X = lambda a: CX - 390 + (a - t0) / (t1 - t0) * 820
    Y = lambda v: 700 - v * 72
    for v in (0, 2, 4):
        cv.drawLine(X(t0), Y(v), X(t1), Y(v), stroke_paint(GREY if v == 0 else (52, 64, 94), 3 if v == 0 else 2))
        text(cv, f"{v}%", CX - 412, Y(v), 26, GREY, "Inter-SemiBold.otf", align="r")
    for a in range(2014, 2027, 4): text(cv, str(a), X(a) + (20 if a == 2014 else 0), 770, 26, GREY, "Inter-SemiBold.otf")
    fermo = 2022.45                                # la linea arriva fin qui nella frase "sotto lo zero", poi sale
    if dopo(L, 2, tl) <= 0: lim = t0 + (fermo - t0) * _smooth(_clamp(tl / max(1, L[2])))
    else: lim = fermo + (t1 - fermo) * _smooth(_clamp(dopo(L, 2, tl) / 3.5))
    prima = None
    for a, v in EUR:
        if a < t0 or a > lim: continue
        if prima: cv.drawLine(X(prima[0]), Y(prima[1]), X(a), Y(v), stroke_paint(GOLD, 8))
        prima = (a, v)
    if dopo(L, 1, tl) > 0:
        chip(cv, X(2018.6), Y(0) - 42, "sotto lo zero", SAGE, NAVY, k=pop(dopo(L, 1, tl), 0.3), size=28)
    if dopo(L, 2, tl) > 2.0:
        cv.drawCircle(X(2023.875), Y(3.97), 13, _paint(CREMA))
        chip(cv, X(2020.3), Y(3.97) + 6, "quasi 4%, fine 2023", RED, CREMA, k=pop(dopo(L, 2, tl) - 2.0, 0.3), size=28)
    cv.restore()
    text(cv, "Fonte: BCE, ECB Data Portal. Dati fino a novembre 2026.", CX, 826, 24, GREY, "Inter-Regular.otf")
    if dopo(L, 4, tl) > 0: nota(cv, "NESSUNO PUÒ PREVEDERE I TASSI", dopo(L, 4, tl), y=880, size=30)


def barra(cv, x, v, base, col, nome, k):
    if k <= 0: return
    h = v * 0.33 * k
    rrect(cv, x, base - h / 2, 170, h, 16, col)
    text(cv, nome, x, base + 32, 30, CREMA, "Inter-SemiBold.otf")


def s_errore(cv, tl, L, r, t):
    spaced(cv, "L'ERRORE DA EVITARE", CX, 150, 36, RED, 0.25, "InterDisplay-Bold.otf")
    if dopo(L, 3, tl) > 0:                         # le due rate dell'esempio, altezze in proporzione
        u = dopo(L, 3, tl)
        text(cv, "Con due punti in più", CX, 245, 64 * pop(u, 0.3), CREMA)
        base = 720
        barra(cv, CX - 260, rata(150000, 3, 25), base, SAGE, "oggi", pop(u, 0.5))
        barra(cv, CX, rata(150000, 5, 25), base, RED, "tasso salito", pop(u - 0.5, 0.5))
        if u > 1.2:
            text(cv, "+165 €", CX + 290, 540, 76 * pop(u - 1.2, 0.3), GOLD)
            text(cv, "al mese, circa", CX + 290, 605, 32, GOLD, "Inter-SemiBold.otf")
        text(cv, "Esempio ipotetico: 150.000 €, 25 anni, tasso dal 3% al 5% a inizio mutuo", CX, 806, 25, GREY, "Inter-Regular.otf")
        nota(cv, "FAI QUESTO CONTO CON LA TUA RATA", dopo(L, 4, tl), y=868)
        return
    if dopo(L, 1, tl) > 0:
        text(cv, "\"La prima rata è più bassa.\"", CX, 300, 66 * pop(dopo(L, 1, tl), 0.3), CREMA)
        curva(cv, pop(dopo(L, 1, tl) - 0.2, 0.3), ["variabile"], 0.35 + 0.3 * _smooth(_clamp(dopo(L, 2, tl) / 1.5)), y=570, h=340)
    if dopo(L, 2, tl) > 0: nota(cv, "SE LA RATA SALE, CE LA FACCIO?", dopo(L, 2, tl), y=815, size=38)


def s_tetto(cv, tl, L, r, t):
    passo(cv, 3, "LIMITA", "il variabile con tetto (cap)", tl)
    if dopo(L, 1, tl) <= 0: u = 0.12 * _smooth(_clamp(tl / 2))
    else: u = 0.12 + 0.60 * _smooth(_clamp(dopo(L, 1, tl) / max(1, L[3] - L[1]))) + 0.28 * _smooth(_clamp(dopo(L, 3, tl) / 1.8))
    curva(cv, pop(tl - 0.4, 0.35), ["variabile", "tetto"], u, True)
    if dopo(L, 1, tl) > 0: chip(cv, CX - 300, 522, "tasso massimo", CREMA, NAVY, k=pop(dopo(L, 1, tl) - 1.0, 0.3), size=28)
    if dopo(L, 4, tl) > 0: nota(cv, "DI SOLITO COSTA PIÙ DI UN VARIABILE SENZA TETTO", dopo(L, 4, tl))
    elif dopo(L, 3, tl) > 0: nota(cv, "SE I TASSI SCENDONO, SCENDE ANCHE LA RATA", dopo(L, 3, tl), True, SAGE)
    elif dopo(L, 2, tl) > 0: nota(cv, "OLTRE QUEL LIMITE NON SALE", dopo(L, 2, tl))
    elif tl > 0.8:
        chip(cv, CX - 150, 838, "con tetto", GOLD, NAVY, k=pop(tl - 0.8, 0.3), size=28)
        chip(cv, CX + 150, 838, "senza tetto", RED, CREMA, k=pop(tl - 1.0, 0.3), size=28)


def s_domande(cv, tl, L, r, t):
    titolo(cv, "Tre domande sul tetto", tl)
    for i, s in enumerate(["Qual è il tasso massimo nel contratto?", "Quanto costa in più del variabile senza tetto?",
                           "Quanto diventa la rata se arrivo al tetto?"]):
        k = pop(dopo(L, i + 1, tl), 0.35)
        if k <= 0: continue
        y = 370 + 150 * i
        cv.save(); cv.translate(CX, y); cv.scale(k, k)
        rrect(cv, 0, 0, 1000, 116, 28, PANEL); rrect(cv, 0, 0, 1000, 116, 28, GOLD, stroke=3)
        rrect(cv, -430, 0, 70, 70, 35, GOLD); text(cv, str(i + 1), -430, 0, 42, NAVY)
        text(cv, s, -365, 0, 38, CREMA, "Inter-SemiBold.otf", align="l"); cv.restore()


def s_scelta(cv, tl, L, r, t):
    titolo(cv, "Quale scegliere?", tl)
    text(cv, "Quanto può salire la tua rata?", CX, 305, 46 * pop(tl - 0.4, 0.3), GOLD, "Inter-SemiBold.otf")
    righe = [("Non può salire", "fisso", SAGE, NAVY), ("Può salire senza problemi", "variabile", RED, CREMA),
             ("Può salire, ma fino a un limite", "con tetto", GOLD, NAVY)]
    for i, (s, q, c, f) in enumerate(righe):
        k = pop(dopo(L, i + 1, tl), 0.35)
        if k <= 0: continue
        cv.save(); cv.translate(CX, 415 + 128 * i); cv.scale(k, k)
        rrect(cv, 0, 0, 1000, 104, 28, PANEL)
        text(cv, s, -460, 0, 40, CREMA, "Inter-SemiBold.otf", align="l"); chip(cv, 360, 0, q, c, f, size=38); cv.restore()
    if dopo(L, 4, tl) > 0: nota(cv, "PUOI SPOSTARE IL MUTUO SENZA SPESE", dopo(L, 4, tl), False, y=815, size=32)


def s_riepilogo(cv, tl, L, r, t):
    spaced(cv, "IL METODO IN 3 PASSI", CX, 160, 32, SAGE, 0.3)
    for i, (q, a) in enumerate([("Blocca", "fisso: la rata non cambia"), ("Segui", "variabile: va con il mercato"),
                                ("Limita", "con tetto: ha un massimo")]):
        k = pop(tl - 0.35 * i, 0.3); y = 290 + 140 * i
        if k <= 0: continue
        rrect(cv, 450, y, 92 * k, 92 * k, 46 * k, GOLD); text(cv, str(i + 1), 450, y, 54 * k, NAVY)
        text(cv, q, 525, y, 64 * k, CREMA, align="l")
        text(cv, a, 1385, y, 38 * k, GOLD, "Inter-SemiBold.otf", align="r")
    if dopo(L, 2, tl) > 0: tag(cv, CX, 730, "PRIMA LA RATA, POI IL TASSO", True, SAGE, int(38 * pop(dopo(L, 2, tl), 0.3)))


def s_finale(cv, tl, L, r, t):
    a = pop(tl)
    text(cv, "Nella descrizione", CX, 220, 70 * a, CREMA)
    rrect(cv, CX, 340, 900, 100, 50, GOLD, stroke=5)
    text(cv, "PDF gratuito: la tabella delle rate", CX, 340, 40 * a, CREMA, "Inter-SemiBold.otf")
    if dopo(L, 1, tl) > 0:
        k = pop(dopo(L, 1, tl), 0.3)
        text(cv, "Fisso, variabile o con tetto?", CX, 495, 56 * k, GOLD)
    if dopo(L, 2, tl) > 0:
        k = pop(dopo(L, 2, tl), 0.3)
        tag(cv, CX, 640, "ISCRIVITI · PROSSIMO APPROFONDIMENTO ZEN", True, GOLD, int(32 * k))
        text(cv, "Anche su Instagram: @zeni_thdigital", CX, 740, 34 * k, SAGE, "Inter-SemiBold.otf")
    if dopo(L, 3, tl) > 0:
        text(cv, "Esempio didattico. Non è consulenza finanziaria.", CX, 820, 34, CREMA, "Inter-SemiBold.otf")


def stelline_sara(cv, tl, L, r, t):
    if dopo(L, 2, tl) > 0.3: r.stelline(cv, t, "sara")


# ---------------------------------------------------------------- copione
SCENE = [
    dict(capitolo="Fisso, variabile o con tetto?", disegna=s_gancio,
         marco={0: "think", 2: "surprised", 4: "think"}, sara={0: "pleased", 1: "explain", 3: "point", 4: "explain"},
         righe=["Mutuo: tasso fisso, variabile, o variabile con tetto?",
                "La regola è una: conta quanto può salire la tua rata.",
                "Se non può salire, parti dal fisso. Se può salire, valuta gli altri due.",
                "Vediamo come funzionano, con le guide della Banca d'Italia.",
                "E resta fino al tetto: protegge, ma non è gratis."]),
    dict(capitolo="Passo 1: Blocca (tasso fisso)", disegna=s_fisso,
         marco={0: "idle", 2: "pleased", 3: "think"}, sara={0: "press_button", 1: "explain", 3: "point", 4: "explain"},
         righe=["Passo 1, blocca: è il tasso fisso.",
                "Il tasso resta quello del contratto, e la rata non cambia mai.",
                "Sai dal primo giorno quanto pagherai fino all'ultima rata.",
                "La tranquillità ha un prezzo: di solito all'inizio costa più del variabile.",
                "E se i tassi di mercato scendono, la tua rata resta dov'è."]),
    dict(capitolo="Passo 2: Segui (tasso variabile)", disegna=s_variabile,
         marco={0: "think", 4: "surprised"}, sara={0: "explain", 2: "point", 4: "explain"},
         righe=["Passo 2, segui: è il tasso variabile.",
                "Qui il tasso è la somma di due pezzi.",
                "Il primo è un indice di mercato, come l'Euribor.",
                "Il secondo è lo spread, il margine della banca, che non cambia.",
                "Se l'indice scende, paghi meno. Se sale, paghi di più."]),
    dict(capitolo="Quanto può muoversi l'Euribor", disegna=s_storia,
         marco={0: "think", 1: "pleased", 2: "surprised", 3: "sad"}, sara={0: "point", 2: "explain", 4: "think"},
         righe=["Quanto può muoversi? Guarda la storia dell'Euribor a tre mesi.",
                "Per anni è rimasto sotto lo zero.",
                "Poi, tra il 2022 e il 2023, è salito fino a quasi il 4%.",
                "Chi aveva un variabile senza tetto ha visto crescere la rata.",
                "E nessuno può prevedere i tassi: lo ricorda anche la Banca d'Italia."]),
    dict(capitolo="L'errore da evitare", disegna=s_errore,
         marco={0: "idle", 1: "pleased", 2: "think", 3: "surprised", 4: "think"}, sara={0: "explain", 2: "point", 3: "explain"},
         righe=["Ed ecco l'errore da evitare.",
                "Marco vuole il variabile solo perché la prima rata è più bassa.",
                "Ma la domanda giusta è un'altra: se la rata sale, ce la faccio?",
                "In un esempio, con due punti in più la rata cresce di circa 165 euro al mese.",
                "Prima di firmare, fai questo conto con la tua rata."]),
    dict(capitolo="Passo 3: Limita (variabile con tetto)", disegna=s_tetto,
         marco={0: "think", 2: "pleased", 4: "surprised"}, sara={0: "press_button", 1: "point", 2: "explain", 4: "explain"},
         righe=["Passo 3, limita: è il variabile con tetto, chiamato anche cap.",
                "Si muove come un variabile, ma il contratto fissa un tasso massimo.",
                "Se il mercato supera quel limite, il tuo tasso si ferma lì.",
                "Se invece i tassi scendono, scende anche la tua rata.",
                "Ma niente è gratis: di solito all'inizio costa più di un variabile senza tetto."]),
    dict(capitolo="Tre domande sul tetto", disegna=s_domande,
         marco={0: "idle", 1: "think", 3: "pleased"}, sara={0: "explain", 1: "point", 3: "explain"},
         righe=["Se ti propongono un tetto, fai tre domande alla banca.",
                "Qual è il tasso massimo scritto nel contratto?",
                "Quanto costa in più rispetto al variabile senza tetto?",
                "E quanto diventa la mia rata, se arrivo proprio al tetto?"]),
    dict(capitolo="Quale scegliere?", disegna=s_scelta,
         marco={0: "think", 3: "pleased"}, sara={0: "explain", 1: "point", 4: "explain"},
         righe=["Allora, quale scegliere? Parti da quanto può salire la tua rata.",
                "Non può salire? Il fisso ti dà la certezza.",
                "Può salire senza problemi? Puoi valutare il variabile.",
                "Può salire, ma solo fino a un certo punto? Guarda quello con tetto.",
                "E non è per sempre: se un'altra banca ti accetta, sposti il mutuo senza spese."]),
    dict(capitolo="Riepilogo", disegna=s_riepilogo, dopo=stelline_sara,
         marco={0: "pleased"}, sara={0: "explain", 2: "happy_jump"},
         righe=["Ricapitoliamo: blocca, segui, limita.",
                "Il fisso blocca la rata, il variabile segue il mercato, il tetto limita la salita.",
                "Prima guarda quanto può salire la rata, poi scegli il tasso."]),
    dict(capitolo="Il regalo", disegna=s_finale,
         marco={0: "pleased", 1: "think"}, sara={0: "point", 2: "happy", 3: "pleased"},
         righe=["Nella descrizione trovi il PDF gratuito, con la tabella delle rate.",
                "Scrivimi nei commenti: fisso, variabile o con tetto?",
                "Iscriviti per il prossimo approfondimento Zen.",
                "Esempio didattico. Non è consulenza finanziaria."]),
]

PARLATO = {"Passo 1, blocca: è il tasso fisso.": "Passo uno, blocca: è il tasso fisso.",
           "Passo 2, segui: è il tasso variabile.": "Passo due, segui: è il tasso variabile.",
           "Passo 3, limita: è il variabile con tetto, chiamato anche cap.":
               "Passo tre, limita: è il variabile con tetto, chiamato anche cap.",
           "Poi, tra il 2022 e il 2023, è salito fino a quasi il 4%.":
               "Poi, tra il duemilaventidue e il duemilaventitré, è salito fino a quasi il quattro per cento.",
           "In un esempio, con due punti in più la rata cresce di circa 165 euro al mese.":
               "In un esempio, con due punti in più la rata cresce di circa centosessantacinque euro al mese.",
           "Nella descrizione trovi il PDF gratuito, con la tabella delle rate.":
               "Nella descrizione trovi il pdf gratuito, con la tabella delle rate."}

# tagli corretti a mano dopo la trascrizione di controllo (valgono per questa ripresa della voce)
TAGLI = {3: 3.19, 37: 4.22}      # "...Banca d'Italia. | E resta fino al tetto" · "...con tetto. | E non è per sempre"
RIPRENDI = {39: 2.27}            # "Ricapitoliamo: blocca, segui, limita. | Il fisso blocca la rata"
