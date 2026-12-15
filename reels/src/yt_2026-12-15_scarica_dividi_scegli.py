"""Approfondimento Zen #3 (YouTube, orizzontale): "Scarica, Dividi, Scegli", 15/12/2026.
Approfondisce il Reel Metodo Zen #3 con due studi spiegati da Frank Schilbach nel corso MIT 14.13
Psychology and Economics (primavera 2020, MIT OpenCourseWare):
- lezione 14 "Limited Attention": Chetty, Looney e Kroft, "Salience and Taxation", American Economic Review 99(4), 2009:
  prezzi con imposta scritta sul cartellino per tre settimane -> vendite dei prodotti trattati circa -8 %.
- lezione 5 "Time Preferences (Applications) I": DellaVigna e Malmendier, "Paying Not to Go to the Gym",
  American Economic Review 96(3), 2006: con l'abbonamento mensile ogni ingresso costava piu' del biglietto
  da 10 ingressi; gli iscritti sopravvalutano quanto ci andranno. Vincoli scelti da se': spesso troppo ambiziosi.
Un solo numero detto (circa l'8 %). Uso: vedi yt_approfondimento.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt_approfondimento import (W, CX, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, RED, GREY, PANEL, INK,
                                text, spaced, rrect, chip, tag, capitolo, passo, fonte, check, pop, stroke_paint,
                                _paint, _ease_out, _smooth, _clamp, impact)
import skia

TITOLO_SERIE = "APPROFONDIMENTO · METODO ZEN #3"


def dopo(L, i, tl): return tl - L[i] if i < len(L) else -1


# ---------------------------------------------------------------- disegni delle scene
def s_gancio(cv, tl, L, r, t):
    a = pop(tl, 0.4) * (1 + impact(tl - 0.4, 0.05, rise=0.05, decay=7, freq=12))
    text(cv, "Lo stipendio sparisce?", CX, 260, 104 * a, CREMA)
    if dopo(L, 1, tl) > 0: text(cv, "Non è colpa tua.", CX, 390, 76 * pop(dopo(L, 1, tl), 0.3), GOLD)
    if dopo(L, 2, tl) > 0: tag(cv, CX, 520, "DUE STUDI · UNA LEZIONE DEL MIT", False, size=int(34 * pop(dopo(L, 2, tl), 0.3)))
    if dopo(L, 3, tl) > 0:
        for i, s in enumerate(["Scarica", "Dividi", "Scegli"]):
            k = pop(dopo(L, 3, tl) - 0.2 * i, 0.3)
            chip(cv, CX + (i - 1) * 300, 650, f"{i + 1}. {s}", GOLD if i == 2 else SAGE, NAVY, k=k, size=40,
                 ring=pop(dopo(L, 4, tl), 0.3) if i == 2 and dopo(L, 4, tl) > 0 else 0)
    r.nuvola(cv, t, 0.3, r.scene[0] + L[2])


def cartellino(cv, x, y, k, testo, sotto, col):
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k); cv.rotate(-4)
    p = skia.Path(); p.moveTo(-170, -95); p.lineTo(130, -95); p.lineTo(190, 0); p.lineTo(130, 95); p.lineTo(-170, 95); p.close()
    cv.drawPath(p, _paint(CREMA)); cv.drawCircle(140, 0, 14, _paint(NAVY))
    text(cv, testo, -20, -22, 44, NAVY); text(cv, sotto, -20, 38, 28, col, "Inter-SemiBold.otf")
    cv.restore()


def s_cartellini(cv, tl, L, r, t):
    capitolo(cv, 1, "Quello che non vedi pesa meno", tl)
    # prima: prezzo sul cartellino, imposta alla cassa
    if dopo(L, 0, tl) > 0:
        k = pop(dopo(L, 0, tl), 0.35)
        cartellino(cv, CX - 250, 430, k, "PREZZO", "senza imposta", GREY)
    if dopo(L, 1, tl) > 0:
        k = pop(dopo(L, 1, tl), 0.35)
        rrect(cv, CX + 250, 430, 360 * k, 150 * k, 30 * k, PANEL); rrect(cv, CX + 250, 430, 360 * k, 150 * k, 30 * k, GOLD, stroke=4)
        text(cv, "CASSA", CX + 250, 395, 40 * k, GOLD); text(cv, "+ imposta", CX + 250, 455, 36 * k, CREMA, "Inter-SemiBold.otf")
    if dopo(L, 3, tl) > 0:                         # la prova: imposta scritta sul cartellino
        k = pop(dopo(L, 3, tl), 0.35)
        rrect(cv, CX, 430, 1000, 230, 30, (31, 42, 68)); cartellino(cv, CX - 120, 430, k, "PREZZO", "imposta inclusa", GOLD_D)
        if dopo(L, 4, tl) > 0: tag(cv, CX + 250, 430, "STESSO PREZZO", True, SAGE, int(32 * pop(dopo(L, 4, tl), 0.3)))
    if dopo(L, 5, tl) > 0:
        k = pop(dopo(L, 5, tl), 0.35) * (1 + impact(dopo(L, 5, tl) - 0.35, 0.05, rise=0.05, decay=7, freq=12))
        rrect(cv, CX, 640, 520, 120, 60, GOLD)
        text(cv, "vendite: circa −8%", CX, 640, 54 * k, NAVY)
    if dopo(L, 7, tl) > 0:
        fonte(cv, ["Frank Schilbach, MIT 14.13, lezione 14: Limited Attention",
                   "Studio: Chetty, Looney e Kroft, American Economic Review, 2009"], dopo(L, 7, tl), 790)
    elif dopo(L, 2, tl) > 0:
        fonte(cv, ["Chetty, Looney e Kroft: \"Salience and Taxation\"", "American Economic Review, 2009"], dopo(L, 2, tl), 790)


SPESE = ["Caffè", "Abbonamento", "Consegna", "App", "Aperitivo", "Taxi"]


def s_invisibili(cv, tl, L, r, t):
    capitolo(cv, 2, "Le spese che non senti", tl)
    vis = pop(dopo(L, 3, tl), 0.5) if dopo(L, 3, tl) > 0 else 0.0
    for i, s in enumerate(SPESE):
        ti = dopo(L, 1, tl) - 0.15 * i
        if ti <= 0: continue
        x = CX + ((i % 3) - 1) * 330; y = 400 + 140 * (i // 3) + 8 * __import__("math").sin(t * 1.3 + i)
        a = 70 + 185 * vis
        chip(cv, x, y, s, GOLD if vis > 0.5 else (90, 100, 125), NAVY if vis > 0.5 else CREMA, k=pop(ti, 0.3), size=38, alpha=a)
    if dopo(L, 0, tl) > 0 and vis == 0:
        spaced(cv, "CARTA · APP · ADDEBITI AUTOMATICI", CX, 300, 26, SAGE, 0.25)
    if vis > 0: tag(cv, CX, 700, "RENDILE VISIBILI", True, GOLD, int(40 * vis))


def estratto(cv, x, y, tl):
    pw, ph = 760, 300; k = pop(tl, 0.35)
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, pw, ph, 36, (14, 20, 36)); rrect(cv, 0, 0, pw - 22, ph - 22, 28, (238, 234, 226))
    spaced(cv, "ESTRATTO CONTO · ULTIMO MESE", -60, -ph / 2 + 46, 22, GREY, 0.15)
    for i, wl in enumerate([360, 290, 400, 250, 330]):
        ti = tl - 0.45 - 0.18 * i
        if ti <= 0: continue
        a = _smooth(_clamp(ti / 0.25)); yy = -78 + 42 * i
        rrect(cv, -300, yy, 22, 22, 11, SAGE if i % 2 == 0 else GOLD)
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-275, yy - 8, wl * a, 16), 8, 8), _paint((200, 196, 188)))
    bx, by = 280, 30; rrect(cv, bx, by, 110, 110, 55, GOLD)
    dy = 6 * __import__("math").sin(tl * 7) if tl < 1.2 else 0
    cv.drawLine(bx, by - 26 + dy, bx, by + 16 + dy, stroke_paint(NAVY, 10))
    p = skia.Path(); p.moveTo(bx - 20, by + 2 + dy); p.lineTo(bx, by + 24 + dy); p.lineTo(bx + 20, by + 2 + dy)
    cv.drawPath(p, stroke_paint(NAVY, 10))
    if tl > 1.3: check(cv, bx + 58, by - 58, 34 * pop(tl - 1.3, 0.25), SAGE_D)
    cv.restore()


def s_passo1(cv, tl, L, r, t):
    passo(cv, 1, "SCARICA", "l'estratto conto dell'ultimo mese", tl, 230)
    estratto(cv, CX, 590, tl - 0.5)
    if dopo(L, 2, tl) > 0: tag(cv, CX, 790, "NIENTE APP NUOVE", False, size=int(30 * pop(dopo(L, 2, tl), 0.3)))


NEED = ["Affitto", "Bollette", "Spesa", "Trasporti"]
WANT = ["Uscite", "Abbonamenti", "Shopping", "Consegne"]


def colonne(cv, tl0, L, tl, dim_want=False):
    for side, (lab, col, items) in enumerate([("NECESSITÀ", SAGE, NEED), ("DESIDERI", GOLD, WANT)]):
        cx = CX - 260 + 520 * side
        k = pop(tl0 - 0.15 * side, 0.3)
        if k <= 0: continue
        cv.save(); cv.translate(cx, 580); cv.scale(k, k)
        rrect(cv, 0, 0, 470, 380, 28, PANEL); rrect(cv, 0, 0, 470, 380, 28, col, stroke=5)
        spaced(cv, lab, 0, -145, 30, col, 0.2, "InterDisplay-Bold.otf"); cv.restore()
        start = dopo(L, 1 + side, tl)
        for i, s in enumerate(items):
            ti = start - 0.25 * i
            if ti <= 0: continue
            a = _ease_out(_clamp(ti / 0.3))
            chip(cv, cx, 500 + 68 * i - 40 * (1 - a), s, col, NAVY, k=a, size=32)


def s_passo2(cv, tl, L, r, t):
    passo(cv, 2, "DIVIDI", "ogni spesa in due colonne", tl, 230)
    colonne(cv, tl - 0.4, L, tl)
    if dopo(L, 3, tl) > 0: tag(cv, CX, 815, "NEL DUBBIO: SCEGLI E VAI AVANTI", False, size=int(28 * pop(dopo(L, 3, tl), 0.3)))


def s_rilancio(cv, tl, L, r, t):
    spaced(cv, "MA ATTENZIONE…", CX, 150, 36, RED, 0.25, "InterDisplay-Bold.otf")
    k = pop(tl, 0.35)
    text(cv, "E adesso tagli tutto?", CX, 260, 92 * k, CREMA)
    for i, s in enumerate(WANT):
        ti = dopo(L, 1, tl) - 0.12 * i
        if ti <= 0: continue
        st = _smooth(_clamp((dopo(L, 2, tl) - 0.25 * i) / 0.3)) if dopo(L, 2, tl) > 0 else 0
        chip(cv, CX + (i - 1.5) * 285, 450, s, GOLD, NAVY, k=pop(ti, 0.3), size=34, strike=st)
    if dopo(L, 3, tl) > 0:
        a = pop(dopo(L, 3, tl), 0.3)
        tag(cv, CX, 620, "DI SOLITO DURA POCO", True, RED, int(36 * a))


def calendario(cv, x, y, tl, giorni, col):
    cw, chh = 64, 56
    for d in range(28):
        cxx = x + (d % 7 - 3) * cw; cyy = y + (d // 7 - 1.5) * chh
        rrect(cv, cxx, cyy, cw - 10, chh - 10, 10, (44, 56, 84))
        if d in giorni:
            ti = tl - 0.12 * giorni.index(d)
            if ti > 0: check(cv, cxx, cyy, 26 * pop(ti, 0.25), col)


def s_palestra(cv, tl, L, r, t):
    capitolo(cv, 3, "La palestra pagata e non usata", tl)
    if dopo(L, 1, tl) > 0:
        k = pop(dopo(L, 1, tl), 0.35)
        cv.save(); cv.translate(CX - 250, 500); cv.scale(k, k)
        rrect(cv, 0, 0, 500, 330, 28, PANEL); rrect(cv, 0, 0, 500, 330, 28, GOLD, stroke=4)
        text(cv, "Abbonamento mensile", 0, -125, 32, GOLD, "Inter-SemiBold.otf")
        calendario(cv, 0, 35, dopo(L, 1, tl) - 0.4, [2, 9, 17, 24], GOLD); cv.restore()
    if dopo(L, 2, tl) > 0:
        k = pop(dopo(L, 2, tl), 0.35)
        cv.save(); cv.translate(CX + 260, 500); cv.scale(k, k)
        rrect(cv, 0, 0, 420, 330, 28, PANEL); rrect(cv, 0, 0, 420, 330, 28, SAGE, stroke=4)
        text(cv, "Ingresso singolo", 0, -110, 32, SAGE, "Inter-SemiBold.otf")
        text(cv, "costava", 0, -10, 52, CREMA); text(cv, "meno", 0, 60, 52, SAGE); cv.restore()
    if dopo(L, 4, tl) > 0:
        tag(cv, CX, 720, "IL NOSTRO IO DI DOMANI LO SOPRAVVALUTIAMO", True, GOLD, int(28 * pop(dopo(L, 4, tl), 0.3)))
    if dopo(L, 4, tl) > 0:
        fonte(cv, ["Frank Schilbach, MIT 14.13, lezione 5: Time Preferences (Applications) I",
                   "Studio: DellaVigna e Malmendier, American Economic Review, 2006"], dopo(L, 4, tl), 830)
    elif dopo(L, 0, tl) > 0:
        fonte(cv, ["DellaVigna e Malmendier: \"Paying Not to Go to the Gym\"", "American Economic Review, 2006"], dopo(L, 0, tl), 830)


def s_passo3(cv, tl, L, r, t):
    passo(cv, 3, "SCEGLI", "un solo desiderio da ridurre", tl, 230)
    for i, s in enumerate(WANT):
        ti = tl - 0.5 - 0.1 * i
        if ti <= 0: continue
        on = dopo(L, 1, tl) > 0
        ring = pop(dopo(L, 1, tl), 0.3) if (i == 0 and on) else 0.0
        dim = (i != 0 and on)
        chip(cv, CX + (i - 1.5) * 285, 470, s, (110, 104, 92) if dim else GOLD, CREMA if dim else NAVY,
             k=pop(ti, 0.3), size=34, ring=ring)
    if dopo(L, 1, tl) > 0: tag(cv, CX - 428, 580, "SOLO QUESTO", True, GOLD, int(26 * pop(dopo(L, 1, tl) - 0.3, 0.3)) + 1)
    if dopo(L, 2, tl) > 0: tag(cv, CX + 135, 580, "IL RESTO RESTA COM'È", False, size=int(26 * pop(dopo(L, 2, tl), 0.3)) + 1)
    if dopo(L, 3, tl) > 0:
        k = pop(dopo(L, 3, tl), 0.35)
        text(cv, "Un impegno piccolo che mantieni", CX, 700, 44 * k, CREMA, "Inter-SemiBold.otf")
        text(cv, "batte un grande piano che molli.", CX, 760, 44 * k, GOLD, "Inter-SemiBold.otf")


def s_riepilogo(cv, tl, L, r, t):
    spaced(cv, "IL METODO IN 3 PASSI", CX, 160, 32, SAGE, 0.3)
    rows = [("1", "Scarica", "rendi visibili le spese"), ("2", "Dividi", "necessità e desideri"),
            ("3", "Scegli", "un solo desiderio")]
    for i, (n, q, a) in enumerate(rows):
        ti = tl - 0.35 * i
        if ti <= 0: continue
        y = 290 + 140 * i; k = pop(ti, 0.3)
        rrect(cv, 560, y, 92 * k, 92 * k, 46 * k, GOLD); text(cv, n, 560, y, 54 * k, NAVY)
        text(cv, q, 640, y, 64 * k, CREMA, align="l")
        text(cv, a, 1380, y, 40 * k, GOLD, "Inter-SemiBold.otf", align="r")
    if dopo(L, 2, tl) > 0:
        tag(cv, CX, 720, "SAI DOVE VANNO I TUOI SOLDI. DECIDI TU.", True, SAGE, int(32 * pop(dopo(L, 2, tl), 0.3)))


def s_finale(cv, tl, L, r, t):
    a = pop(tl)
    text(cv, "Nella descrizione", CX, 220, 70 * a, CREMA)
    rrect(cv, CX, 340, 900, 100, 50, GOLD, stroke=5)
    text(cv, "PDF gratuito + link alle lezioni del MIT", CX, 340, 38 * a, CREMA, "Inter-SemiBold.otf")
    if dopo(L, 1, tl) > 0:
        k = pop(dopo(L, 1, tl), 0.3)
        text(cv, "Nei commenti: quale desiderio riduci?", CX, 500, 50 * k, GOLD)
    if dopo(L, 2, tl) > 0:
        k = pop(dopo(L, 2, tl), 0.3)
        tag(cv, CX, 640, "ISCRIVITI · PROSSIMO APPROFONDIMENTO ZEN", True, GOLD, int(32 * k))
        text(cv, "Anche su Instagram: @zeni_thdigital", CX, 740, 34 * k, SAGE, "Inter-SemiBold.otf")
    if dopo(L, 3, tl) > 0:
        text(cv, "Esempio didattico. Non è consulenza finanziaria.", CX, 820, 34, CREMA, "Inter-SemiBold.otf")


def stelline_sara(cv, tl, L, r, t):
    if dopo(L, 2, tl) > 0.3: r.stelline(cv, t, "sara")


def stelline_marco(cv, tl, L, r, t):
    if dopo(L, 3, tl) > 0.3: r.stelline(cv, t, "marco")


# ---------------------------------------------------------------- copione
SCENE = [
    dict(capitolo="Lo stipendio sparisce?", disegna=s_gancio,
         marco={0: "sad", 3: "think", 4: "surprised"}, sara={0: "pleased", 1: "explain", 3: "point", 4: "explain"},
         righe=["Lo stipendio arriva, e a fine mese non sai dove è finito.",
                "Non è colpa tua: è il modo in cui funziona la nostra attenzione.",
                "Lo mostrano due studi spiegati in una lezione del MIT.",
                "Te li racconto, e poi ti do un metodo in tre passi.",
                "Resta fino al terzo passo: è quello che sbagliano quasi tutti."]),
    dict(capitolo="Quello che non vedi pesa meno", disegna=s_cartellini,
         marco={0: "idle", 1: "think", 5: "surprised", 6: "think"},
         sara={0: "explain", 3: "point", 5: "point", 6: "explain"},
         righe=["Negli Stati Uniti, sul cartellino, il prezzo è senza l'imposta sulle vendite.",
                "L'imposta si aggiunge alla cassa, quando paghi.",
                "Tre economisti, Chetty, Looney e Kroft, hanno fatto una prova in un supermercato.",
                "Per tre settimane, su alcuni prodotti, hanno scritto il prezzo con l'imposta già dentro.",
                "Alla cassa si pagava esattamente come prima.",
                "Eppure le vendite di quei prodotti sono calate di circa l'8%.",
                "Lo stesso costo, solo reso visibile, ha cambiato le scelte.",
                "Il professor Frank Schilbach, al MIT, la chiama attenzione limitata."]),
    dict(capitolo="Le spese che non senti", disegna=s_invisibili,
         marco={0: "think", 2: "sad", 3: "pleased"}, sara={0: "explain", 3: "point"},
         righe=["Con i tuoi soldi succede la stessa cosa.",
                "Carta, app, addebiti automatici: un caffè, un abbonamento, una consegna.",
                "Non li senti uscire, e quindi pesano meno nelle tue scelte.",
                "La prima mossa allora è semplice: renderli visibili."]),
    dict(capitolo="Passo 1: Scarica", disegna=s_passo1,
         marco={0: "idle", 1: "think", 3: "pleased"}, sara={0: "press_button", 1: "explain", 3: "point"},
         righe=["Passo 1: scarica l'estratto conto dell'ultimo mese.",
                "Lo trovi nell'app o nel sito della tua banca.",
                "Non serve un'app nuova, né un foglio complicato.",
                "Leggilo tutto, riga per riga, senza giudicarti."]),
    dict(capitolo="Passo 2: Dividi", disegna=s_passo2,
         marco={0: "think", 2: "surprised", 3: "pleased"}, sara={0: "explain", 1: "point", 3: "explain"},
         righe=["Passo 2: dividi ogni spesa in due colonne.",
                "Necessità: affitto, bollette, spesa, trasporti.",
                "Desideri: uscite, abbonamenti, shopping, consegne.",
                "Se non sai dove mettere una spesa, scegli una colonna e vai avanti.",
                "Adesso vedi il tuo mese con occhi nuovi."]),
    dict(capitolo="L'errore di quasi tutti", disegna=s_rilancio,
         marco={0: "surprised", 1: "idle", 2: "happy", 3: "sad"}, sara={0: "idle", 1: "explain", 3: "think"},
         righe=["Ed ecco l'errore di quasi tutti.",
                "Vedi i desideri in colonna, e decidi di tagliarli tutti insieme.",
                "Da lunedì niente uscite, niente abbonamenti, niente shopping.",
                "Di solito dura poco. E c'è uno studio che spiega perché."]),
    dict(capitolo="La palestra pagata e non usata", disegna=s_palestra,
         marco={0: "think", 2: "surprised", 4: "think"}, sara={0: "explain", 1: "point", 4: "explain"},
         righe=["DellaVigna e Malmendier hanno studiato gli iscritti di alcune palestre americane.",
                "Chi sceglieva l'abbonamento mensile ci andava meno di quanto pensava.",
                "Così poco che pagare ogni ingresso a parte gli sarebbe costato meno.",
                "Quando firmavano, erano sicuri che ci sarebbero andati spesso.",
                "Schilbach lo spiega così: sopravvalutiamo l'autocontrollo del nostro io di domani.",
                "E quando ci diamo una regola da soli, spesso la facciamo troppo ambiziosa."]),
    dict(capitolo="Passo 3: Scegli", disegna=s_passo3, dopo=stelline_marco,
         marco={0: "think", 1: "pleased", 3: "happy_jump", 4: "happy"}, sara={0: "explain", 2: "pleased", 3: "explain"},
         righe=["Passo 3: scegli un solo desiderio da ridurre.",
                "Solo uno, e solo per il mese prossimo.",
                "Il resto resta com'è, senza sensi di colpa.",
                "Un impegno piccolo che riesci a mantenere batte un grande piano che molli.",
                "Il mese dopo rifai i tre passi, e decidi se sceglierne un altro."]),
    dict(capitolo="Riepilogo", disegna=s_riepilogo, dopo=stelline_sara,
         marco={0: "pleased"}, sara={0: "explain", 2: "happy_jump"},
         righe=["Ricapitoliamo: scarica, dividi, scegli.",
                "Prima rendi visibili le spese, poi le ordini, poi cambi una cosa sola.",
                "Così sai dove vanno i tuoi soldi, e decidi tu."]),
    dict(capitolo="Il regalo", disegna=s_finale,
         marco={0: "pleased", 1: "think"}, sara={0: "point", 2: "happy", 3: "pleased"},
         righe=["Nella descrizione trovi il PDF gratuito e i link alle lezioni del MIT.",
                "Scrivimi nei commenti: quale desiderio sceglieresti di ridurre?",
                "Iscriviti per il prossimo approfondimento Zen.",
                "Esempio didattico. Non è consulenza finanziaria."]),
]

PARLATO = {"Passo 1: scarica l'estratto conto dell'ultimo mese.": "Passo uno: scarica l'estratto conto dell'ultimo mese.",
           "Passo 2: dividi ogni spesa in due colonne.": "Passo due: dividi ogni spesa in due colonne.",
           "Passo 3: scegli un solo desiderio da ridurre.": "Passo tre: scegli un solo desiderio da ridurre.",
           "Eppure le vendite di quei prodotti sono calate di circa l'8%.":
               "Eppure le vendite di quei prodotti sono calate di circa l'otto per cento.",
           "Lo mostrano due studi spiegati in una lezione del MIT.": "Lo mostrano due studi spiegati in una lezione del M.I.T.",
           "Il professor Frank Schilbach, al MIT, la chiama attenzione limitata.":
               "Il professor Frank Schilbach, al M.I.T., la chiama attenzione limitata.",
           "Nella descrizione trovi il PDF gratuito e i link alle lezioni del MIT.":
               "Nella descrizione trovi il pdf gratuito e i link alle lezioni del M.I.T."}

# tagli corretti a mano dopo la trascrizione di controllo (valgono per questa ripresa della voce):
# riga 10 -> 11 "come prima. | Eppure" (pausa a 2,30 s); riga 36 -> 37 "troppo ambiziosa. | Passo tre" (4,36 s)
TAGLI = {9: 2.30, 35: 4.36}
