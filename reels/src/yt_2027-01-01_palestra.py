"""Approfondimento Zen #16 (YouTube, orizzontale): "Conta, Dividi, Disdici", palestra e abbonamenti, 1/1/2027.
Approfondisce il Reel Metodo Zen #16 con due studi della lezione 5 "Time Preferences (Applications) I" di Frank
Schilbach, corso MIT 14.13 Psychology and Economics (primavera 2020). Riascoltata l'1/1 (65:13-71:18) e riassunti riletti:
- DellaVigna e Malmendier, "Paying Not to Go to the Gym", American Economic Review 96(3), 2006: tre palestre dell'area di
  Boston; chi sceglie il mensile (oltre 70 dollari) ci va in media 4,3 volte al mese, oltre 17 dollari a ingresso contro i
  10 del carnet; tra l'ultimo ingresso e la disdetta passano in media 2,31 mesi. Spiegazione principale degli autori: si
  sopravvaluta il proprio impegno futuro.
- Milkman, Minson e Volpp, "Holding the Hunger Games Hostage at the Gym", Management Science 60(2), 2014: persone
  assegnate a caso; audiolibri avvincenti solo in palestra, all'inizio piu' ingressi del gruppo di controllo, poi l'effetto cala.
Numeri detti: "quattro volte al mese" e "due mesi". L'esempio 40 euro (2 o 8 ingressi) e' solo a schermo, dichiarato inventato.
Non citato di proposito Ariely e Wertenbroch (stessa lezione): repliche recenti con risultati piu' deboli.
Uso: vedi yt_approfondimento.py."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt_approfondimento import (W, CX, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, RED, GREY, PANEL,
                                text, spaced, rrect, chip, tag, passo, fonte, check, pop, stroke_paint,
                                _paint, _ease_out, _smooth, _clamp, impact)
import skia
from omino_rig import INK

TITOLO_SERIE = "APPROFONDIMENTO · METODO ZEN #16"
CASELLA = (44, 56, 84)
SLATE = (112, 128, 160)


def dopo(L, i, tl): return tl - L[i] if i < len(L) else -1


def titolo(cv, s, tl, y=190):
    k = pop(tl, 0.35)
    if k > 0: text(cv, s, CX, y, 66 * k, CREMA)


def nota(cv, s, tl, strong=True, col=GOLD, y=838, size=32):
    if tl > 0: tag(cv, CX, y, s, strong, col, int(size * pop(tl, 0.3)))


def riquadro(cv, x, y, w, h, k, bordo, disegno=None, fondo=PANEL):
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, w, h, 28, fondo); rrect(cv, 0, 0, w, h, 28, bordo, stroke=4)
    if disegno: disegno()
    cv.restore()


def manubrio(cv, x, y, s=1.0, c1=SLATE, c2=GREY):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    rrect(cv, 0, 0, 200, 18, 9, c2)
    for d in (-1, 1):
        rrect(cv, 78 * d, 0, 30, 104, 10, c1); rrect(cv, 110 * d, 0, 24, 74, 10, c1)
    cv.restore()


def tessera(cv, x, y, k=1.0, s=1.0, scritta="PALESTRA", col=GOLD, rot=0.0):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(k * s, k * s)
    rrect(cv, 6, 8, 310, 190, 24, INK); rrect(cv, 0, 0, 310, 190, 24, col)
    text(cv, scritta, 0, -50, 40, NAVY); manubrio(cv, 0, 25, 0.42, NAVY, NAVY)
    cv.restore()


SEGNI = [4, 16, 9, 22, 1, 12, 19, 25]


def calendario(cv, x, y, k=1.0, s=1.0, segni=2.0, testa="INGRESSI"):
    """un mese a caselle; segni = quanti giorni in palestra (anche frazionario)"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k * s, k * s)
    rrect(cv, 6, 8, 330, 230, 20, INK); rrect(cv, 0, 0, 330, 230, 20, CREMA)
    rrect(cv, 0, -89, 330, 52, 20, RED); rrect(cv, 0, -74, 330, 22, 0, RED)
    text(cv, testa, 0, -88, 28, CREMA)
    for i in range(28):
        xx, yy = -129 + 43 * (i % 7), -38 + 40 * (i // 7)
        rrect(cv, xx, yy, 34, 32, 6, (222, 214, 196))
        if i in SEGNI:
            e = _clamp(segni - SEGNI.index(i))
            if e > 0: rrect(cv, xx, yy, 34 * e, 32 * e, 6, SAGE); check(cv, xx, yy, 24 * e, NAVY)
    cv.restore()


def cuffie(cv, x, y, s, col=CREMA):
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 62 * s, y - 70 * s, x + 62 * s, y + 54 * s), 180, 180)
    cv.drawPath(p, stroke_paint(col, 12 * s))
    for d in (-1, 1): rrect(cv, x + 62 * s * d, y + 20 * s, 34 * s, 70 * s, 14 * s, col)


def croce(cv, x, y, r, k):
    if k > 0.02:
        for d in (-1, 1): cv.drawLine(x - r * k, y - r * k * d, x + r * k, y + r * k * d, stroke_paint(RED, 18))


# ---------------------------------------------------------------- disegni delle scene
def s_gancio(cv, tl, L, r, t):
    a = max(0.6, pop(tl, 0.4)) * (1 + impact(tl - 0.4, 0.05, rise=0.05, decay=7, freq=12))
    u = dopo(L, 1, tl)
    if u <= 0:
        text(cv, "Paghi la palestra", CX, 190, 92 * a, CREMA); text(cv, "e non ci vai?", CX, 300, 92 * a, GOLD)
    else:
        b = max(0.5, pop(u, 0.3))
        text(cv, "Dividi il prezzo", CX, 190, 92 * b, CREMA); text(cv, "per le volte che ci vai.", CX, 300, 78 * b, GOLD)
        text(cv, "÷", CX, 520, 130 * pop(u, 0.3), CREMA)
    tessera(cv, CX - 250, 520, max(0.7, pop(tl, 0.4)), 1.15, rot=-4 + 2 * math.sin(t * 3) if u <= 0 else 0)
    calendario(cv, CX + 250, 520, max(0.7, pop(tl, 0.4)), 1.15, segni=2)
    if dopo(L, 4, tl) > 0: nota(cv, "IL PASSO 3 È QUELLO DECISIVO", dopo(L, 4, tl), y=760, size=36)
    elif dopo(L, 3, tl) > 0: nota(cv, "DUE STUDI · UNA LEZIONE DEL MIT", dopo(L, 3, tl), False, y=760, size=36)
    elif dopo(L, 2, tl) > 0: nota(cv, "VALE PER OGNI ABBONAMENTO", dopo(L, 2, tl), True, SAGE, y=760, size=36)
    r.nuvola(cv, t, 0.0, r.scene[0] + L[1])


def s_palestre(cv, tl, L, r, t):
    titolo(cv, "Tre palestre sotto esame", tl)
    u = dopo(L, 1, tl)
    if u <= 0:
        for i in range(3):
            def d(i=i): manubrio(cv, 0, -18, 0.95); text(cv, f"Palestra {i + 1}", 0, 85, 36, CREMA, "Inter-SemiBold.otf")
            riquadro(cv, CX + (i - 1) * 330, 480, 290, 270, pop(tl - 0.3 - 0.3 * i, 0.35), SAGE, d)
        return
    v, z = dopo(L, 2, tl), dopo(L, 3, tl)

    def mens():
        text(cv, "Mensile fisso", 0, -130, 42, CREMA)
        if v <= 0: text(cv, "entri quando vuoi", 0, 0, 36, GREY, "Inter-SemiBold.otf")
        else: calendario(cv, 0, 30, pop(v, 0.3), 0.95, segni=4 * _clamp((v - 0.6) / 2.0), testa="MEDIA AL MESE")

    def carn():
        text(cv, "Carnet", 0, -130, 42, CREMA)
        for i in range(10):
            rrect(cv, -140 + 70 * (i % 5), -5 + 80 * (i // 5), 56, 62, 10, GOLD); text(cv, str(i + 1), -140 + 70 * (i % 5), -5 + 80 * (i // 5), 28, NAVY)
    riquadro(cv, CX - 260, 460, 460, 350, pop(u, 0.35), RED if z > 0 else GOLD, mens)
    riquadro(cv, CX + 260, 460, 460, 350, pop(u - 0.9, 0.35), SAGE, carn)
    if z > 0:
        chip(cv, CX - 260, 680, "ogni ingresso costa di più", RED, CREMA, k=pop(z, 0.3), size=32)
        chip(cv, CX + 260, 680, "ogni ingresso costa meno", SAGE, NAVY, k=pop(z - 0.5, 0.3), size=32)
    if dopo(L, 4, tl) > 0:
        fonte(cv, ["DellaVigna e Malmendier: \"Paying Not to Go to the Gym\"",
                   "American Economic Review, 2006 · MIT 14.13, lezione 5"], dopo(L, 4, tl), 820)


def s_domani(cv, tl, L, r, t):
    titolo(cv, "Il te stesso di domani", tl)
    u, v, z = dopo(L, 1, tl), dopo(L, 2, tl), dopo(L, 3, tl)
    if dopo(L, 4, tl) > 0:
        q = dopo(L, 4, tl)
        text(cv, "Non le intenzioni: i numeri", CX, 340, 62 * pop(q, 0.3), GOLD)
        for i, s in enumerate(["Conta", "Dividi", "Disdici"]):
            chip(cv, CX + (i - 1) * 320, 520, f"{i + 1}. {s}", GOLD if i == 2 else SAGE, NAVY, k=pop(q - 0.5 - 0.35 * i, 0.3), size=48)
        return
    if u <= 0: text(cv, "?", CX, 480, 260 * pop(tl - 0.3, 0.4), GOLD); return
    calendario(cv, CX - 260, 460, pop(u, 0.35), 1.35, segni=8 * _clamp((u - 0.5) / 2.2), testa="COME TI IMMAGINI")
    if v > 0:
        calendario(cv, CX + 260, 460, pop(v, 0.35), 1.35, segni=2 * _clamp((v - 0.6) / 1.0), testa="COME VA DAVVERO")
        for i, s in enumerate(["pioggia", "lavoro", "divano"]):
            chip(cv, CX + 245 + (i - 1) * 155, 665, s, RED, CREMA, k=pop(v - 0.5 - 0.55 * i, 0.3), size=28)
    if z > 0: nota(cv, "SOPRAVVALUTIAMO L'IMPEGNO FUTURO", z, y=790, size=36)


VOCI = [("Palestra", "ogni mese"), ("Film e serie", "ogni mese"), ("Musica e app", "ogni mese"), ("Prova gratis", "poi si paga"), ("Annuale", "÷ 12 mesi")]


def s_conta(cv, tl, L, r, t):
    passo(cv, 1, "CONTA", "tutti gli abbonamenti che paghi", tl)
    k = pop(tl - 0.5, 0.35)
    if k <= 0: return
    cv.save(); cv.translate(CX, 590); cv.scale(k, k)
    rrect(cv, 0, 0, 860, 400, 28, CREMA)
    for i, (s, n) in enumerate(VOCI):
        y = -152 + 76 * i
        if i: cv.drawLine(-400, y - 38, 400, y - 38, stroke_paint((214, 208, 194), 3))
        q = tl - 1.8 if i == 0 else dopo(L, 2, tl) - 0.6 * i if i < 3 else dopo(L, i, tl)
        a = _ease_out(_clamp(q / 0.3))
        if a <= 0: continue
        check(cv, -370, y, 34 * a, SAGE_D); text(cv, s, -325, y, 40 * a, NAVY, align="l")
        chip(cv, 260, y, n, SLATE if i < 3 else (RED if i == 3 else GOLD), CREMA if i != 4 else NAVY, k=a, size=29)
    cv.restore()
    if dopo(L, 1, tl) > 0: nota(cv, "GUARDA I MOVIMENTI DI CONTO E CARTA", dopo(L, 1, tl), False, y=850)


def s_dividi(cv, tl, L, r, t):
    passo(cv, 2, "DIVIDI", "il costo per le volte che lo usi", tl)
    u = dopo(L, 2, tl)
    if u <= 0:
        k = pop(tl - 0.6, 0.35)
        tessera(cv, CX - 260, 560, k, 1.15); text(cv, "÷", CX, 560, 120 * k + 0.1, CREMA)
        calendario(cv, CX + 260, 560, k, 1.15, segni=2 * _clamp((tl - 1.5) / 1.5), testa="VOLTE VERE")
        if dopo(L, 1, tl) > 0: nota(cv, "LE VOLTE VERE, NON QUELLE IN MENTE", dopo(L, 1, tl), False, y=790)
        return
    for i, (n, q, c) in enumerate([(2, "20 € a ingresso", RED), (8, "5 € a ingresso", SAGE)]):
        def d(n=n, q=q, c=c, i=i):
            text(cv, f"40 € al mese, {n} volte", 0, -135, 34, CREMA, "Inter-SemiBold.otf")
            calendario(cv, 0, 0, 1, 0.82, segni=n); chip(cv, 0, 138, q, c, CREMA if c == RED else NAVY, size=36)
        riquadro(cv, CX + (-250 if i == 0 else 250), 575, 440, 370, pop(u - 1.0 * i, 0.35), c, d)
    text(cv, "Esempio con numeri inventati", CX, 785, 26, GREY, "Inter-Regular.otf")
    if dopo(L, 4, tl) > 0: nota(cv, "CI VAI SPESSO? PUÒ CONVENIRE", dopo(L, 4, tl), True, SAGE, y=850)
    elif dopo(L, 3, tl) > 0: nota(cv, "CONFRONTALO CON L'INGRESSO SINGOLO", dopo(L, 3, tl), y=850)


def s_errore(cv, tl, L, r, t):
    spaced(cv, "L'ERRORE DI QUASI TUTTI", CX, 150, 36, RED, 0.25, "InterDisplay-Bold.otf")
    text(cv, "«Lo disdico il mese prossimo»", CX, 245, 70 * pop(tl, 0.35), CREMA)
    u, v = dopo(L, 1, tl), dopo(L, 2, tl)
    if v <= 0:
        if u > 0:
            for i, m in enumerate(["Gennaio", "Febbraio", "Marzo"]):
                def d(m=m, i=i):
                    text(cv, m, 0, -75, 42, CREMA); text(cv, "zero ingressi", 0, -5, 30, GREY, "Inter-SemiBold.otf")
                    chip(cv, 0, 75, "pagato", RED, CREMA, k=pop(u - 0.5 - 1.1 * i, 0.3), size=34)
                riquadro(cv, CX + (i - 1) * 320, 500, 290, 270, pop(u - 1.1 * i, 0.35), SLATE, d)
            r.nuvola(cv, t, t - u, t + 1)
        else: tessera(cv, CX, 510, pop(tl - 1.2, 0.35), 1.5, col=GREY)
        return
    z = dopo(L, 3, tl)                             # linea del tempo: ultimo ingresso -> disdetta
    riquadro(cv, CX, 490, 1000, 330, pop(v, 0.35), SLATE)
    if v > 0.35:
        cv.drawLine(CX - 380, 500, CX + 380, 500, stroke_paint(CASELLA, 16))
        q = _smooth(_clamp((z - 0.3) / 2.5)) if z > 0 else 0
        if q > 0: cv.drawLine(CX - 380, 500, CX - 380 + 760 * q, 500, stroke_paint(RED, 16))
        cv.drawCircle(CX - 380, 500, 22, _paint(SAGE)); text(cv, "ultimo ingresso", CX - 440, 570, 34, CREMA, "Inter-SemiBold.otf", align="l")
        if q >= 0.98: cv.drawCircle(CX + 380, 500, 22, _paint(GOLD)); text(cv, "disdetta", CX + 440, 570, 34, CREMA, "Inter-SemiBold.otf", align="r")
        if z > 1.2: text(cv, "in media, più di due mesi", CX, 415, 50 * pop(z - 1.2, 0.3), GOLD)
    if dopo(L, 4, tl) > 0: chip(cv, CX, 730, "PAGATI SENZA ENTRARE", RED, CREMA, k=pop(dopo(L, 4, tl), 0.3), size=40)
    if v > 0: text(cv, "DellaVigna e Malmendier, American Economic Review, 2006", CX, 825, 26, GREY, "Inter-SemiBold.otf")


def s_disdici(cv, tl, L, r, t):
    passo(cv, 3, "DISDICI", "oggi, quello che non usi", tl)
    k = pop(tl - 0.4, 0.35)
    fatto = dopo(L, 3, tl)
    tessera(cv, CX - 290, 560, k, 1.2, col=GREY)
    if dopo(L, 1, tl) > 0: croce(cv, CX - 290, 560, 90, pop(dopo(L, 1, tl) - 0.4, 0.3))
    u = dopo(L, 2, tl)
    if u <= 0:
        if k > 0: rrect(cv, CX + 250, 560, 400 * k, 160 * k, 40, GOLD); text(cv, "OGGI", CX + 250, 560, 88 * k, NAVY)
    else:
        def d():
            text(cv, "Prima di inviare", 0, -130, 38, NAVY)
            for i, s in enumerate(["durata minima", "preavviso", "eventuali costi", "conferma salvata"]):
                q = pop(u - 1.1 - 0.7 * i, 0.3) if i < 3 else pop(fatto - 1.2, 0.3)
                y = -65 + 58 * i
                rrect(cv, -185, y, 34, 34, 8, SLATE, stroke=4); text(cv, s, -145, y, 36, NAVY, "Inter-SemiBold.otf", align="l")
                check(cv, -183, y, 34 * q, SAGE_D)
        riquadro(cv, CX + 240, 575, 480, 340, pop(u, 0.35), GOLD_D, d, CREMA)
    if dopo(L, 5, tl) > 0: nota(cv, "SEGNA LA FINE DELLE PROVE GRATIS", dopo(L, 5, tl), y=820)
    elif dopo(L, 4, tl) > 0: nota(cv, "PROMEMORIA PER LA PRIMA DATA UTILE", dopo(L, 4, tl), False, y=820)
    elif fatto > 0: nota(cv, "DISDETTA INVIATA", fatto, True, SAGE, y=820, size=36)


def s_audiolibri(cv, tl, L, r, t):
    titolo(cv, "E se invece vuoi andarci?", tl)
    u, v, z = dopo(L, 1, tl), dopo(L, 2, tl), dopo(L, 4, tl)
    if z > 0 or u <= 0:
        k = pop(z if z > 0 else tl - 0.3, 0.35)
        if z > 0:
            riquadro(cv, CX - 270, 470, 380, 300, k, GOLD, lambda: (cuffie(cv, 0, -20, 1.2), text(cv, "un piacere", 0, 105, 40, GOLD)))
            riquadro(cv, CX + 270, 470, 380, 300, pop(z - 0.8, 0.35), SAGE, lambda: (manubrio(cv, 0, -20, 1.1), text(cv, "un dovere", 0, 105, 40, SAGE)))
            text(cv, "+", CX, 470, 110 * pop(z - 0.8, 0.3) + 0.1, CREMA)
            if dopo(L, 5, tl) > 0: nota(cv, "TRA UN MESE RIFAI LA DIVISIONE", dopo(L, 5, tl), y=760, size=38)
        else: tessera(cv, CX, 480, k, 1.5, col=SAGE)
        return
    def a(): cuffie(cv, 0, -45, 1.15); text(cv, "audiolibri avvincenti", 0, 85, 36, CREMA); text(cv, "solo in palestra", 0, 135, 36, GOLD)
    riquadro(cv, CX - 270, 470, 440, 380, pop(u, 0.35), GOLD, a)
    if v > 0:
        def g():                                   # schema senza cifre: vantaggio all'inizio, poi cala
            text(cv, "Ingressi in palestra (schema)", 0, -155, 25, CREMA, "Inter-SemiBold.otf")
            cala = _smooth(_clamp(dopo(L, 3, tl) / 1.5)) if dopo(L, 3, tl) > 0 else 0
            q = _smooth(_clamp((v - 0.4) / 1.2))
            for x, h, c, s in [(-115, 110, GREY, "gli altri"), (115, 215 - 85 * cala, GOLD, "con audiolibri")]:
                rrect(cv, x, 125 - h * q / 2, 120, max(2, h * q), 14, c); text(cv, s, x, 158, 26, CREMA, "Inter-SemiBold.otf")
            if cala > 0: text(cv, "dopo settimane", 0, -112, 25, RED, "Inter-SemiBold.otf")
            else: text(cv, "all'inizio", 0, -112, 25, GOLD, "Inter-SemiBold.otf")
        riquadro(cv, CX + 250, 470, 480, 380, pop(v, 0.35), SAGE, g)
    fonte(cv, ["Milkman, Minson e Volpp: \"Holding the Hunger Games Hostage at the Gym\"",
               "Management Science, 2014 · MIT 14.13, lezione 5"], u - 0.6, 800)


def s_riepilogo(cv, tl, L, r, t):
    spaced(cv, "IL METODO IN 3 PASSI", CX, 160, 32, SAGE, 0.3)
    for i, (q, a) in enumerate([("Conta", "gli abbonamenti"), ("Dividi", "il costo per le volte"), ("Disdici", "oggi, quello che non usi")]):
        k = pop(tl - 0.35 * i, 0.3); y = 290 + 140 * i
        if k <= 0: continue
        rrect(cv, 480, y, 92 * k, 92 * k, 46 * k, GOLD); text(cv, str(i + 1), 480, y, 54 * k, NAVY)
        text(cv, q, 555, y, 64 * k, CREMA, align="l"); text(cv, a, 1400, y, 40 * k, GOLD, "Inter-SemiBold.otf", align="r")
    if dopo(L, 2, tl) > 0: nota(cv, "PAGHI SOLO QUELLO CHE USI", dopo(L, 2, tl), True, SAGE, y=740, size=42)


def s_finale(cv, tl, L, r, t):
    a = pop(tl)
    text(cv, "Nella descrizione", CX, 220, 70 * a, CREMA)
    rrect(cv, CX, 340, 960, 100, 50, GOLD, stroke=5)
    text(cv, "PDF gratuito con la tabella + link alla lezione", CX, 340, 38 * a, CREMA, "Inter-SemiBold.otf")
    if dopo(L, 1, tl) > 0:
        k = pop(dopo(L, 1, tl), 0.3)
        text(cv, "Quale abbonamento", CX, 460, 54 * k, GOLD); text(cv, "paghi e non usi?", CX, 530, 54 * k, GOLD)
    if dopo(L, 2, tl) > 0:
        k = pop(dopo(L, 2, tl), 0.3)
        tag(cv, CX, 650, "ISCRIVITI · PROSSIMO APPROFONDIMENTO ZEN", True, GOLD, int(32 * k))
        text(cv, "Anche su Instagram: @zeni_thdigital", CX, 745, 34 * k, SAGE, "Inter-SemiBold.otf")
    if dopo(L, 3, tl) > 0: text(cv, "Esempio didattico. Non è consulenza finanziaria.", CX, 820, 34, CREMA, "Inter-SemiBold.otf")


def stelline_sara(cv, tl, L, r, t):
    if dopo(L, 2, tl) > 0.3: r.stelline(cv, t, "sara")


def stelline_marco(cv, tl, L, r, t):
    if dopo(L, 3, tl) > 0.3: r.stelline(cv, t, "marco")


# ---------------------------------------------------------------- copione
SCENE = [
    dict(capitolo="Paghi la palestra e non ci vai?", disegna=s_gancio,
         marco={0: "sad", 1: "surprised", 3: "think"}, sara={0: "idle", 1: "explain", 3: "point", 4: "explain"},
         righe=["Paghi la palestra e non ci vai?",
                "La regola è una: dividi il prezzo per le volte che ci vai.",
                "È il prezzo vero di ogni ingresso, e vale per ogni abbonamento.",
                "Due studi ci aiutano a capire perché paghiamo cose che non usiamo.",
                "E resta fino al terzo passo: è quello che quasi tutti rimandano."]),
    dict(capitolo="Tre palestre sotto esame", disegna=s_palestre,
         marco={0: "think", 2: "idle", 3: "surprised", 4: "think"}, sara={0: "explain", 2: "point", 3: "explain"},
         righe=["Partiamo da tre palestre americane, studiate da due economisti.",
                "Potevi pagare un mensile fisso, oppure un carnet a ingressi.",
                "Con il mensile ci andavano, in media, poco più di quattro volte al mese.",
                "Così ogni ingresso costava più che con il carnet.",
                "Lo studio è di DellaVigna e Malmendier, e al MIT lo spiegano a lezione."]),
    dict(capitolo="Il te stesso di domani", disegna=s_domani,
         marco={0: "think", 1: "pleased", 2: "sad", 4: "idle"}, sara={0: "explain", 2: "think", 3: "explain", 4: "pleased"},
         righe=["Perché succede? Gli autori hanno una spiegazione.",
                "Quando ti iscrivi, ti immagini tra un mese: motivato e costante.",
                "Poi arrivano la pioggia, il lavoro, il divano.",
                "In pratica, sopravvalutiamo il nostro impegno futuro.",
                "Allora non fidarti delle intenzioni: guarda i numeri, in tre passi."]),
    dict(capitolo="Passo 1: Conta", disegna=s_conta,
         marco={0: "idle", 1: "think", 2: "surprised", 4: "think"}, sara={0: "press_button", 1: "explain", 3: "point", 4: "explain"},
         righe=["Passo 1, conta: scrivi tutti gli abbonamenti che paghi.",
                "Scorri i movimenti del conto e della carta dell'ultimo mese.",
                "Palestra, film, musica, app: potrebbero essere più di quanti ricordi.",
                "Aggiungi le prove gratis, con il giorno in cui iniziano a costare.",
                "E quelli annuali? Calcola quanto pesano ogni mese."]),
    dict(capitolo="Passo 2: Dividi", disegna=s_dividi,
         marco={0: "think", 2: "surprised", 3: "think", 4: "pleased"}, sara={0: "explain", 1: "point", 2: "explain", 4: "pleased"},
         righe=["Passo 2, dividi: il costo del mese per le volte che lo usi.",
                "Conta le volte vere dell'ultimo mese, non quelle che avevi in mente.",
                "Guarda l'esempio: se ci vai poco, ogni ingresso costa molto di più.",
                "Ora confrontalo con il prezzo di un ingresso singolo.",
                "Se ci vai spesso, l'abbonamento può convenire. Altrimenti, hai la risposta."]),
    dict(capitolo="L'errore di quasi tutti", disegna=s_errore,
         marco={0: "pleased", 1: "sad", 2: "think", 4: "surprised"}, sara={0: "explain", 1: "think", 2: "explain", 3: "point", 4: "explain"},
         righe=["Ed ecco l'errore di quasi tutti: «Lo disdico il mese prossimo».",
                "Marco lo dice a gennaio, lo ripete a febbraio, e intanto paga.",
                "Nelle palestre dello studio succedeva qualcosa di simile.",
                "Tra l'ultimo ingresso e la disdetta passavano, in media, più di due mesi.",
                "Mesi pagati, senza entrare neanche una volta."]),
    dict(capitolo="Passo 3: Disdici", disegna=s_disdici, dopo=stelline_marco,
         marco={0: "think", 3: "happy_jump", 4: "happy"},
         sara={0: "press_button", 1: "explain", 2: "point", 3: "pleased", 4: "explain"},
         righe=["Passo 3, disdici: oggi, non il mese prossimo.",
                "Parti dall'abbonamento che usi di meno.",
                "Prima leggi il contratto: durata minima, preavviso, eventuali costi.",
                "Poi manda la disdetta, e salva la conferma.",
                "Non puoi ancora disdire? Metti un promemoria per la prima data utile.",
                "E segna sul calendario la fine di ogni prova gratis."]),
    dict(capitolo="E se invece vuoi andarci?", disegna=s_audiolibri,
         marco={0: "think", 1: "surprised", 3: "sad", 4: "pleased"}, sara={0: "explain", 1: "point", 2: "explain", 4: "point", 5: "explain"},
         righe=["E se la palestra vuoi tenerla, e usarla davvero?",
                "Il secondo studio ha usato audiolibri avvincenti, da ascoltare solo in palestra.",
                "All'inizio quelle persone ci sono andate più spesso delle altre.",
                "Poi però, con il passare delle settimane, l'effetto è calato.",
                "L'idea è semplice: abbina un piacere a un dovere.",
                "Provaci, e tra un mese rifai la divisione."]),
    dict(capitolo="Riepilogo", disegna=s_riepilogo, dopo=stelline_sara,
         marco={0: "pleased"}, sara={0: "explain", 2: "happy_jump"},
         righe=["Ricapitoliamo: conta, dividi, disdici.",
                "Scrivi gli abbonamenti, trova il costo a volta, taglia quello che non usi.",
                "Così paghi solo quello che usi davvero."]),
    dict(capitolo="Il regalo", disegna=s_finale,
         marco={0: "pleased", 1: "think"}, sara={0: "point", 2: "happy", 3: "pleased"},
         righe=["Nella descrizione trovi la tabella gratuita in PDF e il link alla lezione.",
                "Scrivimi nei commenti: quale abbonamento paghi e non usi?",
                "Iscriviti per il prossimo approfondimento Zen.",
                "Esempio didattico. Non è consulenza finanziaria."]),
]

PARLATO = {"Passo 1, conta: scrivi tutti gli abbonamenti che paghi.": "Passo uno, conta: scrivi tutti gli abbonamenti che paghi.",
           "Passo 2, dividi: il costo del mese per le volte che lo usi.": "Passo due, dividi: il costo del mese per le volte che lo usi.",
           "Passo 3, disdici: oggi, non il mese prossimo.": "Passo tre, disdici: oggi, non il mese prossimo.",
           "Ed ecco l'errore di quasi tutti: «Lo disdico il mese prossimo».": "Ed ecco l'errore di quasi tutti: lo disdico il mese prossimo.",
           "Lo studio è di DellaVigna e Malmendier, e al MIT lo spiegano a lezione.":
               "Lo studio è di Della Vigna e Malmendier, e al M.I.T. lo spiegano a lezione.",
           "Nella descrizione trovi la tabella gratuita in PDF e il link alla lezione.":
               "Nella descrizione trovi la tabella gratuita in pdf e il link alla lezione."}

# tagli corretti dopo la trascrizione di controllo (valgono per questa ripresa della voce):
# riga 17 "...dell'ultimo mese. | Palestra, film, musica, app"; riga 19 "...a costare. | E quelli annuali?"
TAGLI = {16: 3.21, 18: 3.67}
