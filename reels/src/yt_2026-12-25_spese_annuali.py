"""Approfondimento Zen #11 (YouTube, orizzontale): "Elenca, Dividi, Sposta", le spese annuali, 25/12/2026.
Approfondisce il Reel Metodo Zen #11 con due studi della lezione 6 "Time Preferences (Applications) II" di Frank
Schilbach, corso MIT 14.13 Psychology and Economics (primavera 2020, MIT OpenCourseWare). Riassunti riletti il 25/12:
- Duflo, Kremer e Robinson, "Nudging Farmers to Use Fertilizer", American Economic Review 101(6), 2011: un piccolo
  sconto a tempo (consegna gratis) subito dopo il raccolto aumenta gli acquisti; gli sconti offerti dopo hanno meno effetto.
- Ashraf, Karlan e Yin, "Tying Odysseus to the Mast", Quarterly Journal of Economics 121(2), 2006: conto con prelievi
  bloccati fino a una data o a una cifra, offerto a clienti scelti a caso; lo apre circa uno su quattro; dopo dodici mesi
  i risparmi medi di chi ha ricevuto l'offerta sono cresciuti di piu' rispetto al gruppo di controllo.
Metodo: Banca d'Italia, L'economia per tutti, "Pianificazione" (spese a bassa frequenza convertite in spese mensili).
Un solo numero detto (dividi per 12); l'esempio 1.200 / 12 = 100 e' solo a schermo, dichiarato come esempio.
Uso: vedi yt_approfondimento.py."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt_approfondimento import (W, CX, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, RED, GREY, PANEL,
                                text, spaced, rrect, chip, tag, passo, fonte, check, pop, stroke_paint,
                                _paint, _ease_out, _smooth, _clamp, impact)
import skia

TITOLO_SERIE = "APPROFONDIMENTO · METODO ZEN #11"
MESI = "GFMAMGLASOND"
CASELLA = (44, 56, 84)


def dopo(L, i, tl): return tl - L[i] if i < len(L) else -1


def titolo(cv, s, tl, y=190):
    """titolo di capitolo senza numero: i numeri restano ai 3 passi del metodo"""
    k = pop(tl, 0.35)
    if k > 0: text(cv, s, CX, y, 66 * k, CREMA)


def nota(cv, s, tl, strong=True, col=GOLD, y=838, size=32):
    if tl > 0: tag(cv, CX, y, s, strong, col, int(size * pop(tl, 0.3)))


def riquadro(cv, x, y, w, h, k, bordo, disegno=None, fondo=PANEL):
    """pannello che entra con un piccolo rimbalzo; disegno() lavora con l'origine al centro del pannello"""
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, w, h, 28, fondo); rrect(cv, 0, 0, w, h, 28, bordo, stroke=4)
    if disegno: disegno()
    cv.restore()


def moneta(cv, x, y, r=24):
    cv.drawCircle(x, y, r, _paint(GOLD)); cv.drawCircle(x, y, r * 0.62, _paint(GOLD_D))


def mesi(cv, cx, cy, pieno, cella=62, gap=12):
    """12 caselle dei mesi; pieno = quante sono riempite d'oro (0-12, anche frazionario)"""
    x0 = cx - (12 * cella + 11 * gap) / 2 + cella / 2
    for i in range(12):
        x = x0 + i * (cella + gap); f = _clamp(pieno - i)
        rrect(cv, x, cy, cella, cella, 12, CASELLA)
        if f > 0: rrect(cv, x, cy + cella / 2 * (1 - f), cella, cella * f, 12, GOLD)
        text(cv, MESI[i], x, cy, cella * 0.42, NAVY if f > 0.5 else CREMA, "Inter-SemiBold.otf")


def soldi_nel_tempo(cv, k, u, inizio, fine):
    """schema: i soldi (colonne) ci sono all'inizio e calano fino al giorno della spesa; u = quanto e' disegnato (0-1)"""
    if k <= 0: return
    cv.save(); cv.translate(CX, 490); cv.scale(k, k)
    rrect(cv, 0, 0, 1000, 400, 28, PANEL)
    text(cv, "Soldi disponibili (schema)", -460, -160, 28, GREY, "Inter-SemiBold.otf", align="l")
    n = 10
    for i in range(n):
        a = _clamp(u * n - i)
        if a <= 0: continue
        h = (150 * (1 - i / (n - 0.6)) + 8) * _ease_out(a)
        rrect(cv, -405 + 90 * i, 100 - h / 2, 58, h, 10, GOLD if i < 3 else (GOLD_D if i < 7 else RED))
    cv.drawLine(-460, 104, 460, 104, stroke_paint(GREY, 4))
    text(cv, inizio, -460, 150, 32, GOLD, align="l")
    if u > 0.9: text(cv, fine, 460, 150, 32 * pop((u - 0.9) * 10, 1), RED, align="r")
    cv.restore()


def lucchetto(cv, x, y, s, chiuso=1.0):
    p = skia.Path(); dy = -18 * s * (1 - chiuso)
    p.moveTo(x - 34 * s, y + 10 * s + dy); p.lineTo(x - 34 * s, y - 52 * s + dy)
    p.arcTo(skia.Rect.MakeLTRB(x - 34 * s, y - 90 * s + dy, x + 34 * s, y - 22 * s + dy), 180, 180, False)
    p.lineTo(x + 34 * s, y + 10 * s + dy)
    cv.drawPath(p, stroke_paint(CREMA, 14 * s))
    rrect(cv, x, y + 22 * s, 120 * s, 96 * s, 18 * s, GOLD)
    cv.drawCircle(x, y + 14 * s, 12 * s, _paint(NAVY)); cv.drawLine(x, y + 16 * s, x, y + 42 * s, stroke_paint(NAVY, 9 * s))


# ---------------------------------------------------------------- disegni delle scene
SPESE = [("Assicurazione", "marzo"), ("Bollo auto", "maggio"), ("Abbonamento", "settembre"), ("Regali", "dicembre")]


def s_gancio(cv, tl, L, r, t):
    a = max(0.6, pop(tl, 0.4)) * (1 + impact(tl - 0.4, 0.05, rise=0.05, decay=7, freq=12))
    text(cv, "Spese annuali?", CX, 190, 92 * a, CREMA)
    text(cv, "Non sono imprevisti.", CX, 300, 78 * a, GOLD)
    if dopo(L, 1, tl) <= 0:                        # le spese dell'anno cadono addosso a Marco
        for i, (s, _) in enumerate(SPESE):
            u = _clamp((tl - 0.3 - 0.35 * i) / 0.4)
            if u > 0: chip(cv, CX + (-250 if i % 2 == 0 else 250), 480 + 150 * (i // 2) - 70 * (1 - _ease_out(u)), s, CREMA, NAVY, k=u, size=46)
    else:
        u = dopo(L, 1, tl); v = u - 0.45 * (L[2] - L[1])      # "dividila per 12" arriva a meta' della frase
        if v > 0: text(cv, "Dividile per 12", CX, 455, 84 * pop(v, 0.3), CREMA)
        if v > 0.3: mesi(cv, CX, 590, 12 * _clamp((v - 0.4) / 2.2), 68, 12)
    if dopo(L, 4, tl) > 0: nota(cv, "IL PASSO 3 È QUELLO DECISIVO", dopo(L, 4, tl), y=760, size=36)
    elif dopo(L, 3, tl) > 0: nota(cv, "DUE STUDI · UNA LEZIONE DEL MIT", dopo(L, 3, tl), False, y=760, size=36)
    r.nuvola(cv, t, 0.0, r.scene[0] + L[1])


def s_raccolto(cv, tl, L, r, t):
    titolo(cv, "Il trucco del raccolto", tl)
    u = 0.3 * _smooth(_clamp(tl / 1.2)) if dopo(L, 1, tl) <= 0 else 0.3 + 0.7 * _smooth(_clamp(dopo(L, 1, tl) / 2.5))
    soldi_nel_tempo(cv, pop(tl - 0.3, 0.35), u, "Raccolto", "Serve il concime")
    if dopo(L, 3, tl) > 0:
        chip(cv, CX - 190, 385, "Consegna gratis, pochi giorni", SAGE, NAVY, k=pop(dopo(L, 3, tl), 0.3), size=30)
        if dopo(L, 4, tl) > 0: check(cv, CX + 100, 385, 40 * pop(dopo(L, 4, tl), 0.3), SAGE)
    if dopo(L, 5, tl) > 0: chip(cv, CX + 270, 462, "Sconto più tardi: meno effetto", RED, CREMA, k=pop(dopo(L, 5, tl), 0.3), size=26)
    if dopo(L, 6, tl) > 0: nota(cv, "CONTA IL MOMENTO", dopo(L, 6, tl), y=790, size=42)
    elif dopo(L, 2, tl) > 0:
        fonte(cv, ["Duflo, Kremer e Robinson: \"Nudging Farmers to Use Fertilizer\"",
                   "American Economic Review, 2011 · MIT 14.13, lezione 6"], dopo(L, 2, tl), 800)


def s_stipendio(cv, tl, L, r, t):
    titolo(cv, "Il tuo raccolto è lo stipendio", tl)
    u = 0.3 if dopo(L, 1, tl) <= 0 else 0.3 + 0.7 * _smooth(_clamp(dopo(L, 1, tl) / 2.5))
    soldi_nel_tempo(cv, 1, u, "Stipendio", "Assicurazione")
    if dopo(L, 3, tl) > 0:
        for i, s in enumerate(["Elenca", "Dividi", "Sposta"]):
            chip(cv, CX + (i - 1) * 310, 800, f"{i + 1}. {s}", GOLD if i == 2 else SAGE, NAVY,
                 k=pop(dopo(L, 3, tl) - 0.3 * i, 0.3), size=42)
    elif dopo(L, 2, tl) > 0: nota(cv, "NON ASPETTARE QUEL GIORNO", dopo(L, 2, tl), True, RED, y=800, size=36)


def s_elenca(cv, tl, L, r, t):
    passo(cv, 1, "ELENCA", "le spese che arrivano ogni anno", tl)
    k = pop(tl - 0.5, 0.35)
    if k <= 0: return
    cv.save(); cv.translate(CX, 590); cv.scale(k, k)
    rrect(cv, 0, 0, 940, 390, 28, CREMA)
    for x, s in [(-420, "SPESA"), (60, "MESE"), (290, "IMPORTO")]:
        spaced(cv, s, x, -158, 22, SAGE_D, 0.15, "InterDisplay-Bold.otf", align="l")
    for i, (s, m) in enumerate(SPESE):
        y = -92 + 76 * i
        cv.drawLine(-430, y - 38, 430, y - 38, stroke_paint((214, 208, 194), 3))
        a = _clamp((dopo(L, 2, tl) - 0.7 * i) / 0.3)
        if a > 0: text(cv, s, -420, y, 38 * _ease_out(a), NAVY, align="l")
        b = _clamp((dopo(L, 3, tl) - 0.3 * i) / 0.3)
        if b > 0:
            text(cv, m, 60, y, 34 * _ease_out(b), NAVY, "Inter-SemiBold.otf", align="l")
            rrect(cv, 355, y, 130 * b, 44, 12, GOLD); text(cv, "€", 355, y, 28 * b, NAVY)
    cv.restore()
    if dopo(L, 4, tl) > 0: nota(cv, "DUE VOLTE L'ANNO? SCRIVI IL TOTALE", dopo(L, 4, tl), y=850)
    elif dopo(L, 1, tl) > 0: nota(cv, "GUARDA L'ESTRATTO CONTO DELL'ULTIMO ANNO", dopo(L, 1, tl), False, y=850)


def s_dividi(cv, tl, L, r, t):
    passo(cv, 2, "DIVIDI", "il totale dell'anno per 12", tl)
    mesi(cv, CX, 430, 12 * _smooth(_clamp((tl - 0.6) / 2.5)), 68, 12)
    u = dopo(L, 1, tl)
    if u > 0:
        for i, (s, q, c) in enumerate([("1.200 €", "totale dell'anno", RED), ("100 €", "quota al mese", GOLD)]):
            def d(s=s, q=q, c=c):
                text(cv, s, 0, -25, 72, CREMA); text(cv, q, 0, 48, 32, c, "Inter-SemiBold.otf")
            riquadro(cv, CX - 260 + 520 * i, 605, 380, 190, pop(u - 1.2 * i, 0.35), c, d)
        if u > 0.8: text(cv, "÷ 12", CX, 605, 48 * pop(u - 0.8, 0.3), CREMA)
        text(cv, "Esempio con numeri inventati", CX, 735, 26, GREY, "Inter-Regular.otf")
    if dopo(L, 4, tl) > 0: nota(cv, "IL PRIMO ANNO PUÒ PESARE DI PIÙ", dopo(L, 4, tl), False, y=825)
    elif dopo(L, 3, tl) > 0: nota(cv, "ARRIVA PRESTO? DIVIDI PER I MESI CHE MANCANO", dopo(L, 3, tl), y=825)
    elif dopo(L, 2, tl) > 0: nota(cv, "STESSO TOTALE, MAI TUTTO INSIEME", dopo(L, 2, tl), True, SAGE, y=825)


def s_errore(cv, tl, L, r, t):
    spaced(cv, "L'ERRORE DI QUASI TUTTI", CX, 150, 36, RED, 0.25, "InterDisplay-Bold.otf")
    text(cv, "Fare il conto e fermarsi", CX, 245, 76 * pop(tl, 0.35), CREMA)
    u = dopo(L, 1, tl)
    if u <= 0: return
    v = dopo(L, 2, tl); via = _smooth(_clamp((v - 0.3) / 2.6)) if v > 0 else 0

    def d():
        text(cv, "Conto di tutti i giorni", 0, -85, 40, CREMA)
        rrect(cv, 0, 10, 640, 70, 35, CASELLA)
        w = 640 * (1 - via)
        if w > 70: rrect(cv, -320 + w / 2, 10, w, 70, 35, GOLD)
        if via < 0.45: text(cv, "la quota", -320 + w / 2, 10, 32, NAVY)
        if via >= 0.98: text(cv, "quota finita", 0, 10, 32, RED)
    riquadro(cv, CX, 470, 780, 280, pop(u, 0.35), SAGE, d)
    if v > 0:
        for i, s in enumerate(["una cena", "un acquisto", "un'app"]):
            chip(cv, CX + (i - 1) * 290, 690, s, RED, CREMA, k=pop(v - 0.2 - 0.8 * i, 0.3), size=38)
    if dopo(L, 3, tl) > 0: nota(cv, "COME SI EVITA?", dopo(L, 3, tl), y=815, size=40)
    if v > 0: r.nuvola(cv, t, t - v, t + 1)


def s_lucchetto(cv, tl, L, r, t):
    titolo(cv, "Il conto con il lucchetto", tl)
    v = dopo(L, 1, tl)

    def d():
        text(cv, "Conto speciale", 0, -145, 40, CREMA)
        lucchetto(cv, 0, 20, 1.0, _smooth(_clamp((v - 1.5) / 0.4)) if v > 0 else 0)
        for i in range(5): moneta(cv, -100 + 50 * i, 130, 20)
    alto = dopo(L, 4, tl) > 0
    riquadro(cv, CX - 260, 470, 440, 400, pop(tl - 0.2, 0.35), GOLD, d)
    if alto:
        def g():                                   # confronto senza cifre: conta solo chi e' cresciuto di piu'
            text(cv, "Crescita dei risparmi in un anno (schema)", 0, -160, 22, CREMA, "Inter-SemiBold.otf")
            q = _smooth(_clamp((dopo(L, 4, tl) - 0.5) / 1.2))
            for x, h, c, s in [(-110, 90, GREY, "senza offerta"), (110, 190, GOLD, "con l'offerta")]:
                rrect(cv, x, 130 - h * q / 2, 120, max(2, h * q), 14, c); text(cv, s, x, 162, 26, CREMA, "Inter-SemiBold.otf")
        riquadro(cv, CX + 260, 470, 480, 400, pop(dopo(L, 4, tl), 0.35), SAGE, g)
    elif v > 0:
        for i, s in enumerate(["scegli una data", "o una cifra", "prima, niente prelievi"]):
            chip(cv, CX + 250, 370 + 100 * i, s, SAGE if i < 2 else RED, NAVY if i < 2 else CREMA, k=pop(v - 0.7 * i, 0.3), size=36)
    if dopo(L, 5, tl) > 0:
        fonte(cv, ["Frank Schilbach, MIT 14.13, lezione 6: Time Preferences (Applications) II",
                   "MIT OpenCourseWare, 2020"], dopo(L, 5, tl), 800)
    elif dopo(L, 2, tl) > 0:
        fonte(cv, ["Ashraf, Karlan e Yin: \"Tying Odysseus to the Mast\"", "Quarterly Journal of Economics, 2006"], dopo(L, 2, tl), 800)


def s_sposta(cv, tl, L, r, t):
    passo(cv, 3, "SPOSTA", "la quota su un conto a parte", tl)
    k = pop(tl - 0.5, 0.35)
    riquadro(cv, CX - 330, 560, 340, 220, k, SAGE, lambda: (text(cv, "Conto di", 0, -30, 42, CREMA), text(cv, "tutti i giorni", 0, 30, 42, CREMA)))
    paga = dopo(L, 4, tl) > 0

    def d():
        text(cv, "Conto a parte", 0, -60, 42, NAVY)
        if paga:
            text(cv, "Assicurazione", -20, 30, 36, NAVY, "Inter-SemiBold.otf"); check(cv, 130, 30, 34 * pop(dopo(L, 4, tl) - 0.4, 0.3), SAGE_D)
        else:
            for i in range(min(5, int(max(0, tl - 1.5) / 1.2))): cv.drawCircle(-100 + 50 * i, 35, 23, _paint(NAVY)); moneta(cv, -100 + 50 * i, 35, 19)
    riquadro(cv, CX + 330, 560, 340, 220, k, GOLD_D, d, GOLD)
    if tl > 1.0:
        cv.drawLine(CX - 130, 560, CX + 125, 560, stroke_paint(CREMA, 6))
        cv.drawLine(CX + 105, 540, CX + 128, 560, stroke_paint(CREMA, 6)); cv.drawLine(CX + 105, 580, CX + 128, 560, stroke_paint(CREMA, 6))
        if not paga: moneta(cv, CX - 120 + 220 * _smooth(_clamp(((tl - 1.0) % 1.2) / 1.0)), 560, 24)
    if dopo(L, 2, tl) > 0:
        chip(cv, CX, 485, "in automatico", SAGE, NAVY, k=pop(dopo(L, 2, tl), 0.3), size=30)
        text(cv, "il giorno dopo", CX, 620, 28 * pop(dopo(L, 2, tl) - 0.8, 0.3) + 0.1, CREMA, "Inter-SemiBold.otf")
        text(cv, "lo stipendio", CX, 655, 28 * pop(dopo(L, 2, tl) - 0.8, 0.3) + 0.1, CREMA, "Inter-SemiBold.otf")
    if dopo(L, 5, tl) > 0: nota(cv, "QUOTA ALTA? PARTI DALLA SPESA PIÙ VICINA", dopo(L, 5, tl), y=790)
    elif dopo(L, 4, tl) > 0: nota(cv, "LA SPESA È GIÀ PRONTA", dopo(L, 4, tl), True, SAGE, y=790, size=36)
    elif dopo(L, 3, tl) > 0: nota(cv, "CONTROLLA I COSTI DI CONTO E BONIFICO", dopo(L, 3, tl), False, y=790)
    elif dopo(L, 1, tl) > 0: nota(cv, "LONTANA DALLE SPESE DI OGNI GIORNO", dopo(L, 1, tl), y=790)


def s_riepilogo(cv, tl, L, r, t):
    spaced(cv, "IL METODO IN 3 PASSI", CX, 160, 32, SAGE, 0.3)
    for i, (q, a) in enumerate([("Elenca", "le spese di ogni anno"), ("Dividi", "il totale per 12"),
                                ("Sposta", "la quota su un conto a parte")]):
        k = pop(tl - 0.35 * i, 0.3); y = 290 + 140 * i
        if k <= 0: continue
        rrect(cv, 480, y, 92 * k, 92 * k, 46 * k, GOLD); text(cv, str(i + 1), 480, y, 54 * k, NAVY)
        text(cv, q, 555, y, 64 * k, CREMA, align="l")
        text(cv, a, 1400, y, 40 * k, GOLD, "Inter-SemiBold.otf", align="r")
    if dopo(L, 2, tl) > 0: nota(cv, "NON È PIÙ UN IMPREVISTO", dopo(L, 2, tl), True, SAGE, y=740, size=42)


def s_finale(cv, tl, L, r, t):
    a = pop(tl)
    text(cv, "Nella descrizione", CX, 220, 70 * a, CREMA)
    rrect(cv, CX, 340, 960, 100, 50, GOLD, stroke=5)
    text(cv, "PDF gratuito con la tabella + link alla lezione", CX, 340, 38 * a, CREMA, "Inter-SemiBold.otf")
    if dopo(L, 1, tl) > 0:
        k = pop(dopo(L, 1, tl), 0.3)
        text(cv, "Quale spesa annuale", CX, 460, 54 * k, GOLD); text(cv, "ti sorprende sempre?", CX, 530, 54 * k, GOLD)
    if dopo(L, 2, tl) > 0:
        k = pop(dopo(L, 2, tl), 0.3)
        tag(cv, CX, 650, "ISCRIVITI · PROSSIMO APPROFONDIMENTO ZEN", True, GOLD, int(32 * k))
        text(cv, "Anche su Instagram: @zeni_thdigital", CX, 745, 34 * k, SAGE, "Inter-SemiBold.otf")
    if dopo(L, 3, tl) > 0:
        text(cv, "Esempio didattico. Non è consulenza finanziaria.", CX, 820, 34, CREMA, "Inter-SemiBold.otf")


def stelline_sara(cv, tl, L, r, t):
    if dopo(L, 2, tl) > 0.3: r.stelline(cv, t, "sara")


def stelline_marco(cv, tl, L, r, t):
    if dopo(L, 4, tl) > 0.3: r.stelline(cv, t, "marco")


# ---------------------------------------------------------------- copione
SCENE = [
    dict(capitolo="Spese annuali? Non sono imprevisti", disegna=s_gancio,
         marco={0: "sad", 1: "surprised", 3: "think"}, sara={0: "idle", 1: "explain", 3: "point", 4: "explain"},
         righe=["Arriva l'assicurazione, e il conto si svuota. Un imprevisto?",
                "No, arriva ogni anno. La regola è una: dividila per 12.",
                "Così la paghi un po' al mese, e non tutta insieme.",
                "Sembra facile, eppure spesso non lo facciamo. Lo spiegano due studi.",
                "E resta fino al terzo passo: è quello che quasi tutti saltano."]),
    dict(capitolo="Il trucco del raccolto", disegna=s_raccolto,
         marco={0: "think", 1: "sad", 3: "think", 4: "surprised", 6: "pleased"},
         sara={0: "explain", 2: "point", 4: "explain", 6: "point"},
         righe=["Partiamo dal Kenya, dai contadini che hanno più soldi subito dopo il raccolto.",
                "Il concime però serve mesi dopo, quando spesso quei soldi sono finiti.",
                "Tre economisti, Duflo, Kremer e Robinson, hanno provato con un piccolo aiuto.",
                "La consegna gratis del concime, ma solo per pochi giorni, dopo il raccolto.",
                "Con quell'offerta, più contadini lo hanno comprato.",
                "Gli sconti proposti più tardi, invece, hanno funzionato meno.",
                "Contava il momento: decidere quando i soldi ci sono ancora."]),
    dict(capitolo="Il tuo raccolto è lo stipendio", disegna=s_stipendio,
         marco={0: "pleased", 1: "think", 2: "sad", 3: "idle"}, sara={0: "point", 2: "explain", 3: "pleased"},
         righe=["Il tuo raccolto è il giorno dello stipendio.",
                "L'assicurazione arriva mesi dopo, proprio come il concime.",
                "Se aspetti quel giorno, i soldi potrebbero essere già finiti.",
                "Allora ci pensiamo prima, con un metodo in tre passi."]),
    dict(capitolo="Passo 1: Elenca", disegna=s_elenca,
         marco={0: "idle", 1: "think", 3: "surprised"}, sara={0: "press_button", 1: "explain", 2: "point", 4: "explain"},
         righe=["Passo 1, elenca: scrivi le spese che arrivano una volta l'anno.",
                "Per trovarle, scorri l'estratto conto dell'ultimo anno.",
                "Assicurazione, bollo auto, abbonamenti annuali, regali.",
                "Accanto a ogni spesa scrivi il mese, e quanto hai pagato.",
                "Se una spesa arriva due volte l'anno, segna il totale."]),
    dict(capitolo="Passo 2: Dividi", disegna=s_dividi,
         marco={0: "think", 1: "surprised", 2: "pleased", 3: "think"}, sara={0: "explain", 1: "point", 3: "explain"},
         righe=["Passo 2, dividi: somma tutto e dividi per 12.",
                "Guarda l'esempio: il totale dell'anno diventa una quota al mese.",
                "Spendi la stessa cifra, ma non arriva più tutta insieme.",
                "Se una spesa è vicina, dividila per i mesi che mancano.",
                "Per questo il primo anno la quota può essere più alta."]),
    dict(capitolo="L'errore di quasi tutti", disegna=s_errore,
         marco={0: "pleased", 2: "sad"}, sara={0: "explain", 2: "think", 3: "explain"},
         righe=["Ed ecco l'errore di quasi tutti: fermarsi qui.",
                "Marco ha fatto il conto, ma lascia la quota sul conto di sempre.",
                "Una cena, un acquisto, un'app, e la quota non c'è più.",
                "Come si evita? Ci aiuta il secondo studio."]),
    dict(capitolo="Il conto con il lucchetto", disegna=s_lucchetto,
         marco={0: "think", 1: "surprised", 3: "think", 4: "surprised", 5: "pleased"},
         sara={0: "explain", 1: "point", 2: "explain", 4: "point", 5: "explain"},
         righe=["Nelle Filippine una banca ha proposto un conto speciale a clienti scelti a caso.",
                "Sceglievi una data o una cifra, e fino a quel punto niente prelievi.",
                "Lo hanno studiato tre economisti: Ashraf, Karlan e Yin.",
                "La maggior parte dei clienti ha detto di no.",
                "Eppure, dopo un anno, chi aveva ricevuto l'offerta aveva risparmiato in media di più.",
                "Al MIT il professor Schilbach parla di impegni: decidi oggi, per proteggere domani."]),
    dict(capitolo="Passo 3: Sposta", disegna=s_sposta, dopo=stelline_marco,
         marco={0: "think", 2: "pleased", 3: "think", 4: "happy_jump", 5: "happy"},
         sara={0: "press_button", 1: "explain", 2: "point", 3: "explain", 4: "pleased", 5: "explain"},
         righe=["Passo 3, sposta: la quota va su un conto a parte.",
                "Non serve un lucchetto: tienila lontana dalle spese di tutti i giorni.",
                "Programma un bonifico automatico, il giorno dopo lo stipendio.",
                "Prima controlla quanto costano il conto e il bonifico.",
                "Poi, quando arriva l'assicurazione, la paghi da lì.",
                "E se la quota è troppo alta, parti dalla spesa più vicina."]),
    dict(capitolo="Riepilogo", disegna=s_riepilogo, dopo=stelline_sara,
         marco={0: "pleased"}, sara={0: "explain", 2: "happy_jump"},
         righe=["Ricapitoliamo: elenca, dividi, sposta.",
                "Scrivi le spese dell'anno, trova la quota, e spostala dopo lo stipendio.",
                "Così l'assicurazione arriva, e i soldi sono già lì."]),
    dict(capitolo="Il regalo", disegna=s_finale,
         marco={0: "pleased", 1: "think"}, sara={0: "point", 2: "happy", 3: "pleased"},
         righe=["Nella descrizione trovi la tabella gratuita in PDF e il link alla lezione.",
                "Scrivimi nei commenti: quale spesa annuale ti sorprende sempre?",
                "Iscriviti per il prossimo approfondimento Zen.",
                "Esempio didattico. Non è consulenza finanziaria."]),
]

PARLATO = {"No, arriva ogni anno. La regola è una: dividila per 12.": "No, arriva ogni anno. La regola è una: dividila per dodici.",
           "Passo 1, elenca: scrivi le spese che arrivano una volta l'anno.": "Passo uno, elenca: scrivi le spese che arrivano una volta l'anno.",
           "Passo 2, dividi: somma tutto e dividi per 12.": "Passo due, dividi: somma tutto e dividi per dodici.",
           "Passo 3, sposta: la quota va su un conto a parte.": "Passo tre, sposta: la quota va su un conto a parte.",
           "Al MIT il professor Schilbach parla di impegni: decidi oggi, per proteggere domani.":
               "Al M.I.T. il professor Schilbach parla di impegni: decidi oggi, per proteggere domani.",
           "Nella descrizione trovi la tabella gratuita in PDF e il link alla lezione.":
               "Nella descrizione trovi la tabella gratuita in pdf e il link alla lezione."}

# tagli corretti a mano dopo la trascrizione di controllo (valgono per questa ripresa della voce):
# riga 4 -> 5 "Lo spiegano due studi. | E resta"; righe 17-20 slittate di una frase ("Passo uno, elenca: | scrivi le spese...")
RIPRENDI = {3: 1.36, 16: 2.37, 17: 3.03, 18: 4.30}
