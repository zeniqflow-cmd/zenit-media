# Reel "Metodo Zen #5 · Quanto ti presta la banca? #1: Rata, Anni, Anticipo" (15/12/2026) - rig v3.2 (omino_rig.py).
# Serie "Quanto ti presta la banca?" (Gianni, 15/12/2026): da uno stipendio tipo, quanto mutuo, che rata, che condizioni.
# Marco guadagna 1.300 EUR netti e non sa quanto puo' chiedere; Sara lo calcola in 3 passi.
# Numeri a schermo: 1.300 EUR (stipendio) e circa 80.000 EUR (mutuo indicativo). Durata 25 anni detta come condizione.
# Fonti (verificate il 15/12/2026):
#  - rata entro un terzo del reddito netto e banca che finanzia di solito fino all'80% del valore di perizia:
#    Banca d'Italia, L'economia per tutti, "Mutuo ipotecario" e "Calcolatore del capitale finanziabile".
#  - TAEG medio sui nuovi mutui per l'acquisto di abitazioni, ottobre 2026: 4,16% (Banca d'Italia, Banche e moneta
#    10/12/2026; serie MIR.M.IT.B.A2C.A.C.A.2250.EUR.N, fonte IT2 = Banca d'Italia, dato provvisorio).
#  - calcolo: rata 1.300/3 = 433 EUR, 300 rate, 4,16%/12 -> capitale 80.739 EUR -> "circa 80.000 EUR".
# Uso: python3 reel_2026-12-17_quanto_ti_presta_mutuo.py OUT.mp4
#      python3 reel_2026-12-17_quanto_ti_presta_mutuo.py --snap CARTELLA 1.0,5.0,...
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, SLATE, INK,
                       dotted_background, rain_cloud, sparkles, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS = 1080, 1920, 30
BEAT = 1.7                                         # griglia regolare (versione muta)
NB = [2, 2, 2, 2, 3, 2, 2, 2]                      # battute per scena
SC = [0.0]
for n in NB: SC.append(SC[-1] + n * BEAT)
B1 = [BEAT] * 8; B2 = [2 * BEAT] * 8               # inizio del 2o e 3o sottotitolo dentro la scena
VOCE = os.environ.get("VOCE")                      # timeline.json di voce_reel.py: i tempi li decide la voce
if VOCE:
    import json
    _v = json.load(open(VOCE)); SC = _v["scenes"]; B1 = _v["b1"]; B2 = _v["b2"]
DUR = SC[-1]                                       # muta: 17 battute = 28,9 s
RED, RED_D = (184, 104, 90), (140, 76, 66)
GREY = (150, 160, 180)
PANEL = (24, 33, 54)

FONT = "/usr/share/fonts/opentype/inter/"
_tf = {}


def font(name, size):
    if name not in _tf: _tf[name] = skia.Typeface.MakeFromFile(FONT + name)
    f = skia.Font(_tf[name], size); f.setEdging(skia.Font.Edging.kAntiAlias); return f


def text(cv, s, x, y, size, col, name="InterDisplay-Bold.otf", align="c"):
    f = font(name, size); w = f.measureText(s)
    x0 = x - w / 2 if align == "c" else x
    cv.drawString(s, x0, y + size * 0.36, f, _paint(col)); return w


def spaced(cv, s, x, y, size, col, sp=0.2, name="Inter-Medium.otf"):
    f = font(name, size); ws = [f.measureText(c) for c in s]; tw = sum(ws) + sp * size * (len(s) - 1)
    x0 = x - tw / 2
    for c, w in zip(s, ws):
        cv.drawString(c, x0, y + size * 0.36, f, _paint(col)); x0 += w + sp * size


def rrect(cv, x, y, w, h, r, col, stroke=None):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), r, r)
    cv.drawRRect(rr, _paint(col, stroke=stroke, cap=False) if stroke else _paint(col))


def tag(cv, x, y, s, strong=False, col=GOLD, size=34):
    f = font("InterDisplay-Bold.otf", size); w = f.measureText(s) + 60
    if strong: rrect(cv, x, y, w, 68, 34, col)
    else: rrect(cv, x, y, w, 68, 34, CREMA, stroke=4)
    text(cv, s, x, y, size, NAVY if strong else CREMA)


def pop(tl, d=0.4): return max(0.05, min(1.05, _ease_out(tl / d)))


def stroke_paint(col, w):
    return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*col),
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def check(cv, x, y, s, col=GOLD):
    p = skia.Path(); p.moveTo(x - 0.5 * s, y); p.lineTo(x - 0.12 * s, y + 0.38 * s); p.lineTo(x + 0.55 * s, y - 0.42 * s)
    cv.drawPath(p, stroke_paint(col, max(2, s * 0.22)))


def step_head(cv, n, verb, sub, tl, extra=""):
    """cartello grande del passo: PASSO n, verbo-nome in grande, sottotitolo oro"""
    k = pop(tl, 0.3) * (1 + impact(tl - 0.3, 0.05, rise=0.05, decay=7, freq=12))
    spaced(cv, "PASSO " + str(n) + extra, W / 2, 215, 30, SAGE, 0.3)
    text(cv, verb, W / 2, 315, max(1, 120 * k), CREMA)
    if tl > 0.35: text(cv, sub, W / 2, 420, 50 * pop(tl - 0.35, 0.3), GOLD, "Inter-SemiBold.otf")


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
SCALE = 1.25
MX, SX = 290, 760
omino_rig.JUMP_HEIGHT = 70

marco = Character(MARCO, facing=1, timeline=[
    (0, "idle"), (0.3, "think"), (B1[0], "sad"),
    (SC[1], "think", 0), (SC[1] + B1[1], "pleased"),
    (SC[2], "think", 0), (SC[2] + B1[2], "happy"),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + B1[3], "sad"),
    (SC[4], "think", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "pleased", 0),
    (SC[6], "idle", 0), (SC[6] + 0.3, "happy_jump"), (SC[6] + 0.3 + 1.2, "happy"),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (B1[0], "explain"),
    (SC[1], "point_up", 0), (SC[1] + B1[1], "explain"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "point"),
    (SC[3], "explain", 0), (SC[3] + B1[3], "point"),
    (SC[4], "point_up", 0), (SC[4] + B1[4], "explain"), (SC[4] + B2[4], "point"),
    (SC[5], "point_up", 0),
    (SC[6], "pleased", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "1.300 € al mese: quanto ti presta la banca?"),
        (SC[0] + BEAT, SC[1], "Lo calcoli da solo, in 3 passi."),
        (SC[1], SC[1] + BEAT, "Passo 1: la rata."),
        (SC[1] + BEAT, SC[2], "Al massimo un terzo dello stipendio netto."),
        (SC[2], SC[2] + BEAT, "Passo 2: gli anni. In 25 anni, ai tassi di oggi…"),
        (SC[2] + BEAT, SC[3], "…sono circa 80.000 € di mutuo."),
        (SC[3], SC[3] + BEAT, "Bastano per comprare casa?"),
        (SC[3] + BEAT, SC[4], "Ma attenzione: la banca non ti presta tutto."),
        (SC[4], SC[4] + BEAT, "Passo 3: l'anticipo."),
        (SC[4] + BEAT, SC[4] + 2 * BEAT, "Di solito un quinto della casa lo metti tu."),
        (SC[4] + 2 * BEAT, SC[5], "Più notaio e perizia. E confronta il TAEG."),
        (SC[5], SC[6], "Rata, anni, anticipo."),
        (SC[6], SC[7], "Entri in banca con i tuoi numeri."),
        (SC[7], SC[8], "Commenta ZEN con il tuo stipendio: ti dico la tua rata.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"1.300 € al mese: quanto ti presta la banca?": "Milletrecento euro al mese: quanto ti presta la banca?",
          "Lo calcoli da solo, in 3 passi.": "Lo calcoli da solo in tre passi.",
          "Passo 1: la rata.": "Passo uno: la rata.",
          "Passo 2: gli anni. In 25 anni, ai tassi di oggi…": "Passo due: gli anni. In venticinque anni, ai tassi di oggi,",
          "…sono circa 80.000 € di mutuo.": "sono circa ottantamila euro di mutuo.",
          "Passo 3: l'anticipo.": "Passo tre: l'anticipo.",
          "Commenta ZEN con il tuo stipendio: ti dico la tua rata.": "Commenta zen con il tuo stipendio: ti dico la tua rata."}


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    for k in range(len(words) - 1, 0, -1):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        if f.measureText(a) <= maxw and f.measureText(b) <= maxw and len(words) - k >= 2:
            return [a, b]
    raise ValueError("sottotitolo troppo lungo: " + s)


def subtitle(cv, t):
    for a, b, s in SUBS:
        if a <= t < b:
            f = font("InterDisplay-Bold.otf", 46); y = 1480
            for line in wrap(s, f):
                tw = f.measureText(line)
                cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(W / 2 - tw / 2 - 24, y - 38, W / 2 + tw / 2 + 24, y + 38), 18, 18), _paint(CREMA))
                text(cv, line, W / 2, y, 46, NAVY); y += 84


def figs(cv, t):
    marco.draw(cv, MX, GY, SCALE, t); sara.draw(cv, SX, GY, SCALE, t)
    for x, n in [(MX, "MARCO"), (SX, "SARA")]:
        spaced(cv, n, x, GY + 38, 30, CREMA, 0.2, "InterDisplay-Bold.otf")


def cloud_over(cv, ch, x, t, t0):
    j = ch.joints(t, x, GY, SCALE); a = _ease_out(_clamp((t - t0) / 0.3))
    if a > 0: rain_cloud(cv, j["head_top"][0], j["head_top"][1] - 80 - 30 * (1 - a), t, 0.7 * a + 0.01)


def sparks_over(cv, ch, x, t, k=0.95):
    j = ch.joints(t, x, GY, SCALE); sparkles(cv, j["H"][0], j["H"][1] + 30, t, k)


# ---------------------------------------------------------------- oggetti di scena
def chip(cv, x, y, s, col, fg, k=1.0, size=30, ring=0.0):
    if k <= 0.02: return
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    if ring > 0: rrect(cv, 0, 0, (w + 26) * ring, 78 * ring, 39 * ring, GOLD, stroke=6)
    rrect(cv, 0, 0, w, 56, 28, col); text(cv, s, 0, 0, size, fg, "Inter-SemiBold.otf")
    cv.restore()


def bank(cv, x, y, tl, s=1.0):
    """facciata stilizzata della banca (frontone e colonne), senza nomi"""
    k = pop(tl, 0.35) * s
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    p = skia.Path(); p.moveTo(-170, -60); p.lineTo(0, -140); p.lineTo(170, -60); p.close()
    cv.drawPath(p, _paint(CREMA))
    rrect(cv, 0, -45, 360, 26, 6, CREMA)
    for i in range(4): rrect(cv, -120 + 80 * i, 40, 34, 150, 8, CREMA_D if False else (214, 206, 190))
    rrect(cv, 0, 128, 380, 28, 6, CREMA)
    rrect(cv, 0, -88, 64, 64, 32, GOLD); text(cv, "€", 0, -88, 44, NAVY)
    cv.restore()


def salary_bar(cv, tl, split):
    """barra dello stipendio divisa in tre: il terzo oro e' la rata"""
    x0, y0, w, h = 140, 540, 800, 120
    k = _smooth(_clamp(tl / 0.4))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w * k, h), 22, 22), _paint(PANEL))
    if k > 0.95: text(cv, "STIPENDIO NETTO", W / 2, y0 - 40, 30, SAGE, "Inter-SemiBold.otf")
    if split > 0:
        a = _ease_out(_clamp(split / 0.4))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w / 3 * a, h), 22, 22), _paint(GOLD))
        xx = x0 + w / 3
        cv.drawLine(xx, y0 + 10, xx, y0 + h - 10, stroke_paint(CREMA, 4))
        if split > 0.4:
            text(cv, "RATA", x0 + w / 6, y0 + h / 2, 44 * pop(split - 0.4, 0.3), NAVY)
            text(cv, "1/3", x0 + w / 6, y0 + h + 40, 34 * pop(split - 0.6, 0.3), GOLD)
            text(cv, "vita, spese, risparmio", x0 + w * 2 / 3, y0 + h / 2, 34 * pop(split - 0.5, 0.3), CREMA, "Inter-SemiBold.otf")


def years(cv, tl, show_amount):
    """linea del tempo: i 25 anni si riempiono, poi compare l'importo"""
    x0, x1, y = 160, 920, 510
    cv.drawLine(x0, y, x1, y, stroke_paint(SLATE, 14))
    a = _smooth(_clamp(tl / 1.2))
    cv.drawLine(x0, y, x0 + (x1 - x0) * a, y, stroke_paint(GOLD, 14))
    for i in range(6):
        xx = x0 + (x1 - x0) * i / 5
        rrect(cv, xx, y, 26, 26, 13, GOLD if i / 5 <= a else SLATE)
    text(cv, "oggi", x0, y + 50, 28, GREY, "Inter-SemiBold.otf")
    text(cv, "25 anni", x1, y + 50, 28, GREY, "Inter-SemiBold.otf")
    if show_amount > 0:
        k = pop(show_amount, 0.35) * (1 + impact(show_amount - 0.35, 0.05, rise=0.05, decay=7, freq=12))
        text(cv, "≈ 80.000 €", W / 2, 620, max(1, 90 * k), GOLD)
        if show_amount > 0.5: text(cv, "TAEG medio mutui, Banca d'Italia, ottobre 2026", W / 2, 700, 24, GREY, "Inter-Regular.otf")


def house(cv, x, y, tl, cover, s=1.0):
    """casa: 4/5 coperti dalla banca (oro), 1/5 a carico tuo (salvia)"""
    k = pop(tl, 0.35) * s
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    p = skia.Path(); p.moveTo(-150, -40); p.lineTo(0, -150); p.lineTo(150, -40); p.close()
    cv.drawPath(p, _paint(CREMA))
    body = skia.Rect.MakeXYWH(-125, -40, 250, 180)
    cv.drawRect(body, _paint((214, 206, 190)))
    if cover > 0:
        c = _smooth(_clamp(cover / 0.6))
        cv.drawRect(skia.Rect.MakeXYWH(-125, -40 + 180 * 0.2 + 180 * 0.8 * (1 - c), 250, 180 * 0.8 * c), _paint(GOLD))
        if cover > 0.6:
            cv.drawRect(skia.Rect.MakeXYWH(-125, -40, 250, 36), _paint(SAGE))
    rrect(cv, 0, 100, 60, 80, 8, NAVY)
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #5 · QUANTO TI PRESTA LA BANCA?", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: Marco davanti alla banca
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        text(cv, "1.300 € al mese:", W / 2, 290, max(1, 80 * a), GOLD)
        text(cv, "quanto ti presta", W / 2, 380, max(1, 80 * a), CREMA)
        text(cv, "la banca?", W / 2, 470, max(1, 80 * a), CREMA)
        bank(cv, W / 2, 625, tl - 0.2, 0.55)
        if tl > B1[sc]: tag(cv, W / 2, 205, "IL PASSO 3 LO SALTANO TUTTI", True, GOLD, int(28 * pop(tl - B1[sc], 0.3)) + 1)
        figs(cv, t)
        if tl > B1[sc]: cloud_over(cv, marco, MX, t, SC[0] + B1[sc])
    elif sc == 1:                                  # passo 1: rata
        step_head(cv, 1, "RATA", "un terzo dello stipendio", tl)
        salary_bar(cv, tl - 0.3, tl - B1[sc])
        figs(cv, t)
    elif sc == 2:                                  # passo 2: anni
        step_head(cv, 2, "ANNI", "più anni, più interessi", tl)
        years(cv, tl - 0.3, tl - B1[sc])
        figs(cv, t)
    elif sc == 3:                                  # rilancio
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Bastano per", W / 2, 285, 80 * k, CREMA)
        if tl > 0.35: text(cv, "comprare casa?", W / 2, 375, 80 * pop(tl - 0.35, 0.3), GOLD)
        house(cv, W / 2, 560, tl - 0.4, 0, 0.55)
        if tl > B1[sc]: tag(cv, W / 2, 680, "LA BANCA NON PRESTA TUTTO", False, size=30)
        figs(cv, t)
    elif sc == 4:                                  # passo 3: anticipo -> chiude il ciclo
        step_head(cv, 3, "ANTICIPO", "un quinto lo metti tu", tl, " · QUELLO SALTATO")
        house(cv, 290, 590, 1.0, tl - 0.3, 0.62)
        if tl > 1.0:
            a = pop(tl - 1.0, 0.3)
            rrect(cv, 200, 705, 26 * a, 26 * a, 13 * a, GOLD); text(cv, "banca", 222, 705, 28 * a, CREMA, "Inter-SemiBold.otf", "l")
            rrect(cv, 330, 705, 26 * a, 26 * a, 13 * a, SAGE); text(cv, "tu", 352, 705, 28 * a, CREMA, "Inter-SemiBold.otf", "l")
        if tl > B1[sc]:
            for i, s in enumerate(["Anticipo", "Notaio", "Perizia"]):
                chip(cv, 750, 500 + 66 * i, s, SAGE, NAVY, k=pop(tl - B1[sc] - 0.15 * i, 0.3), size=30)
        if tl >= B2[sc]:
            chip(cv, 750, 694, "Confronta il TAEG", GOLD, NAVY, k=pop(tl - B2[sc], 0.3), size=30,
                 ring=pop(tl - B2[sc] - 0.3, 0.3) if tl > B2[sc] + 0.3 else 0.0)
        figs(cv, t)
    elif sc == 5:                                  # riepilogo
        spaced(cv, "IL METODO IN 3 PASSI", W / 2, 215, 30, SAGE, 0.3)
        rows = [("1", "Rata", "un terzo dello stipendio"), ("2", "Anni", "più anni, più interessi"), ("3", "Anticipo", "più notaio e perizia")]
        for i, (n, q, a) in enumerate(rows):
            ti = tl - 0.3 * i
            if ti <= 0: continue
            y = 320 + 120 * i; k = pop(ti, 0.3)
            rrect(cv, 140, y, 78 * k, 78 * k, 39 * k, GOLD); text(cv, n, 140, y, 46 * k, NAVY)
            text(cv, q, 205, y, 54 * k, CREMA, "InterDisplay-Bold.otf", "l")
            f = font("Inter-SemiBold.otf", 34 * k); w = f.measureText(a)
            text(cv, a, 970 - w, y, 34 * k, GOLD, "Inter-SemiBold.otf", "l")
        figs(cv, t)
    elif sc == 6:                                  # risultato con emozione
        a = pop(tl)
        text(cv, "In banca con", W / 2, 300, 80 * a, CREMA)
        text(cv, "i tuoi numeri.", W / 2, 400, 80 * a, GOLD)
        if tl > 0.9: sparks_over(cv, marco, MX, t)
        figs(cv, t)
    else:                                          # CTA personale
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 240, 84 * a, GOLD)
        text(cv, "con il tuo stipendio netto", W / 2, 335, 48 * a, CREMA, "Inter-SemiBold.otf")
        rrect(cv, W / 2, 460, 860, 110, 55, GOLD, stroke=5)
        text(cv, "Ti rispondo con la tua rata indicativa", W / 2, 460, 38, CREMA, "Inter-SemiBold.otf")
        text(cv, "+ PDF: la tabella stipendio → mutuo", W / 2, 575, 36, SAGE, "Inter-SemiBold.otf")
        text(cv, "Segui la serie: Quanto ti presta la banca?", W / 2, 645, 30, GREY, "Inter-SemiBold.otf")
        figs(cv, t)
    subtitle(cv, t)
    text(cv, "Esempio didattico. Non è consulenza finanziaria.", W / 2, 1700, 25, GREY, "Inter-Regular.otf")
    cv.drawRect(skia.Rect.MakeXYWH(0, 0, W * t / DUR, 8), _paint(GOLD))
    for c in SC[1:-1]:
        if 0 <= t - c < 0.12:
            p = skia.Paint(Color=skia.Color(*GOLD, int(255 * 0.22 * (1 - (t - c) / 0.12))))
            cv.drawRect(skia.Rect.MakeWH(W, H), p)


def check_layout():
    """mani dentro lo schermo e fuori dalla fascia icone; teste sotto i cartelli"""
    top = []
    for k in range(int(DUR * FPS)):
        t = k / FPS; sc = max(i for i in range(8) if t >= SC[i])
        for ch, x in ((marco, MX), (sara, SX)):
            j = ch.joints(t, x, GY, SCALE)
            for key in ("tipL", "tipR"):
                px, py = j[key]
                if py > 1000: assert px < 960, (t, key, px, py)
                assert 20 < px < 1060, (t, key, px, py)
                top.append((py, t, key, sc))
            top.append((j["head_top"][1] - 14 * SCALE, t, "head", sc))
    for y, t, key, sc in top:
        assert y > (470 if sc == 6 else 720), ("tocca i cartelli", y, t, key, sc)
    return min(top)


if __name__ == "__main__":
    if sys.argv[1] == "--snap":
        out = sys.argv[2]; ts = [float(x) for x in sys.argv[3].split(",")]
        os.makedirs(out, exist_ok=True)
        bg = dotted_background(W, H); surf = skia.Surface(W, H); cv = surf.getCanvas()
        for i, t in enumerate(ts):
            frame(cv, t, bg); surf.makeImageSnapshot().save(f"{out}/f_{t:05.2f}.png")
        sys.exit()
    print("controllo regia: punto piu' alto", check_layout())
    out = sys.argv[1]
    bg = dotted_background(W, H); surf = skia.Surface(W, H); cv = surf.getCanvas()
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "libx264", "-vf", "setsar=1",
                           "-c:a", "aac", "-b:a", "128k", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    t0 = time.time()
    for k in range(int(round(DUR * FPS))):
        frame(cv, k / FPS, bg); pr.stdin.write(surf.makeImageSnapshot().tobytes())
    pr.stdin.close(); pr.wait()
    print(f"render: {time.time() - t0:.1f} s")
