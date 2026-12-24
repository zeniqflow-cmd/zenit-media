# Reel "Metodo Zen #15 · Budget regali: Fissa, Scala, Fermati" (24/12/2026, esce il 27/12) - rig v3.2 (omino_rig.py).
# Direttiva 2 dello Stratega 23/12: scena 0 "aspettativa contro realta'", risposta netta entro 3 s, CTA per il Natale 2027.
# Un solo numero a schermo: 200 EUR (cifra d'esempio dichiarata sulla busta).
# Uso: python3 reel_2026-12-24_budget_regali.py OUT.mp4
#      python3 reel_2026-12-24_budget_regali.py --snap CARTELLA 0.5,5.0,...
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, SLATE, INK,
                       dotted_background, rain_cloud, sparkles, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS = 1080, 1920, 30
BEAT = 1.7                                         # griglia regolare (versione muta)
NB = [2, 2, 2, 2, 2, 2, 2, 2]                      # battute per scena
SC = [0.0]
for n in NB: SC.append(SC[-1] + n * BEAT)
B1 = [BEAT] * 8; B2 = [2 * BEAT] * 8               # inizio del 2o e 3o sottotitolo dentro la scena
VOCE = os.environ.get("VOCE")                      # timeline.json di voce_reel.py: i tempi li decide la voce
if VOCE:
    import json
    _v = json.load(open(VOCE)); SC = _v["scenes"]; B1 = _v["b1"]; B2 = _v["b2"]
DUR = SC[-1]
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


def step_head(cv, n, verb, sub, tl, extra="", label="PASSO "):
    """cartello grande del passo: PASSO n, verbo-nome in grande, sottotitolo oro"""
    k = pop(tl, 0.3) * (1 + impact(tl - 0.3, 0.05, rise=0.05, decay=7, freq=12))
    spaced(cv, label + str(n) + extra, W / 2, 215, 30, SAGE, 0.3)
    text(cv, verb, W / 2, 315, max(1, 120 * k), CREMA)
    if tl > 0.35: text(cv, sub, W / 2, 420, 50 * pop(tl - 0.35, 0.3), GOLD, "Inter-SemiBold.otf")


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
SCALE = 1.25
MX, SX = 290, 745
omino_rig.JUMP_HEIGHT = 70

# Marco e' gia' dentro il problema dal fotogramma 0: pila di pacchi piu' alta di lui, conto quasi vuoto.
marco = Character(MARCO, facing=1, timeline=[
    (0, "sad", 0), (B1[0], "surprised"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "idle", 0), (SC[2] + B1[2], "think"),
    (SC[3], "think", 0), (SC[3] + 1.2, "sad"),
    (SC[4], "idle", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "surprised", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0), (SC[1] + B1[1], "point"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "idle", 0), (SC[3] + 1.2, "explain"),
    (SC[4], "explain", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "idle", 0), (SC[5] + 0.3, "happy_jump"), (SC[5] + 0.3 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Hai sforato con i regali di Natale?"),
        (SC[0] + BEAT, SC[1], "La regola: busta vuota, regali finiti."),
        (SC[1], SC[1] + BEAT, "Uno: fissa una cifra e mettila in busta."),
        (SC[1] + BEAT, SC[2], "Il passo tre salva il conto."),
        (SC[2], SC[2] + BEAT, "Due: scala ogni regalo appena lo paghi."),
        (SC[2] + BEAT, SC[3], "Così vedi quanto resta."),
        (SC[3], SC[4], "Ma attenzione: contano anche i pensierini."),
        (SC[4], SC[4] + BEAT, "Tre: la busta è vuota? Fermati."),
        (SC[4] + BEAT, SC[5], "Il prossimo regalo lo fai a mano."),
        (SC[5], SC[6], "A gennaio Sara guarda il conto e sorride."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo."),
        (SC[7], SC[8], "Commenta ZEN con quanto hai speso: ti dico quanto mettere da parte al mese.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Commenta ZEN con quanto hai speso: ti dico quanto mettere da parte al mese.":
          "Commenta zen con quanto hai speso: ti dico quanto mettere da parte al mese."}


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    ks = list(range(len(words) - 1, 0, -1))
    ks = [k for k in ks if words[k - 1][-1] in ":,?."] + ks      # meglio andare a capo dopo la punteggiatura
    for k in ks:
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
    j = ch.joints(t, x, GY, SCALE); a = 1.0 if t0 <= 0 else _ease_out(_clamp((t - t0) / 0.3))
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


def nuvoletta(cv, x, y, righe, k, col=PANEL, fg=CREMA, w=430, size=32):
    """risposta dell'intervista sopra il personaggio, con la punta verso il basso"""
    if k <= 0.02: return
    h = 40 + 46 * len(righe)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    p = skia.Path(); p.moveTo(-22, h / 2 - 2); p.lineTo(0, h / 2 + 30); p.lineTo(22, h / 2 - 2); p.close()
    cv.drawPath(p, _paint(col)); rrect(cv, 0, 0, w, h, 30, col)
    for i, r in enumerate(righe):
        text(cv, r, 0, -h / 2 + 43 + 46 * i, size, fg, "Inter-SemiBold.otf")
    cv.restore()


COL_PACCHI = [(GOLD, CREMA), (SAGE, CREMA), (RED, CREMA), (CREMA, GOLD_D), (SLATE, GOLD)]


def pacco(cv, x, y, w, h, i=0, k=1.0, fiocco=True):
    """pacco regalo con nastro (x, y = centro)"""
    if k <= 0.02: return
    c, n = COL_PACCHI[i % len(COL_PACCHI)]
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 4, 5, w, h, 10, INK); rrect(cv, 0, 0, w, h, 10, c); rrect(cv, 0, 0, 18, h, 0, n)
    if fiocco:
        for sx in (-1, 1): cv.drawOval(skia.Rect.MakeXYWH(-19 + 17 * sx, -h / 2 - 25, 38, 25), stroke_paint(n, 7))
    cv.restore()


def pila(cv, x, base, k, t):
    """pila di pacchi che supera Marco in altezza (la realta')"""
    y = base; dim = [(200, 128), (176, 104), (190, 118), (160, 96), (172, 104), (130, 84)]
    for i, (w, h) in enumerate(dim):
        dx = 10 * math.sin(i * 2.3) + 2.0 * math.sin(t * 4) * i / 5
        pacco(cv, x + dx, y - h / 2, w, h, i, 1.0 if i < 5 else k, fiocco=i == 5); y -= h


def busta(cv, x, y, liv, k=1.0, s=1.0, cifra=True, scritta="REGALI"):
    """busta dei regali: le banconote SAGE spuntano in base a liv (0 = vuota, 1 = piena)"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k * s, k * s)
    rrect(cv, 6, 8, 300, 180, 16, INK); rrect(cv, 0, 0, 300, 180, 16, (222, 214, 196))
    for i in range(4):
        f = _clamp(liv * 4 - i)
        if f > 0:
            xx = -84 + 56 * i; yy = -52 - 46 * f
            rrect(cv, xx, yy + 50, 74, 150, 8, SAGE_D); rrect(cv, xx, yy + 50, 62, 138, 6, SAGE); text(cv, "€", xx, yy + 5, 36, NAVY)
    p = skia.Path(); p.moveTo(-150, -48); p.lineTo(0, 14); p.lineTo(150, -48); p.lineTo(150, 74)
    p.quadTo(150, 90, 134, 90); p.lineTo(-134, 90); p.quadTo(-150, 90, -150, 74); p.close(); cv.drawPath(p, _paint(CREMA))
    cv.drawLine(-146, -46, 0, 14, stroke_paint(GREY, 4)); cv.drawLine(146, -46, 0, 14, stroke_paint(GREY, 4))
    text(cv, scritta, 0, 52, 34, NAVY)
    cv.restore()
    if cifra: chip(cv, x, y + 122 * s, "200 € (esempio)", PANEL, CREMA, k=k, size=28)


VOCI = ["Mamma", "Luca", "Giulia", "Colleghi"]      # elenco dei regali, scalati uno alla volta


def elenco(cv, x, y, k, fatti):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 7, 9, 340, 250, 24, INK); rrect(cv, 0, 0, 340, 250, 24, CREMA)
    text(cv, "ELENCO", 0, -92, 32, GOLD_D)
    for i, s in enumerate(VOCI):
        yy = -42 + 45 * i; e = _clamp((fatti - i) / 0.3)
        text(cv, s, -85, yy, 32, NAVY, "Inter-SemiBold.otf", align="l")
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-138, yy - 15, 30, 30), 6, 6), stroke_paint(SLATE, 4))
        if e > 0: check(cv, -122, yy - 2, 30 * e, SAGE_D)
    cv.restore()


def barra_conto(cv, x, y, liv, col, titolo, k=1.0, w=360):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    text(cv, titolo, 0, -46, 30, CREMA, "Inter-SemiBold.otf")
    rrect(cv, 0, 0, w, 44, 22, PANEL)
    ww = max(44, (w - 10) * liv); rrect(cv, -w / 2 + 5 + ww / 2, 0, ww, 34, 17, col)
    cv.restore()


def moneta(cv, x, y, r):
    cv.drawCircle(x, y, r, _paint(GOLD)); cv.drawCircle(x, y, r * 0.8, stroke_paint(GOLD_D, 4))
    text(cv, "€", x, y, r * 1.05, NAVY)


def pensiero(cv, x, y, s, k, t, fase):
    chip(cv, x, y + 7 * math.sin(t * 2.2 + fase), s, PANEL, CREMA, k=k, size=30)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #15 · BUDGET REGALI", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:                                    # aspettativa ("quest'anno spendo poco") contro realta' (la pila)
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        pila(cv, 525, GY, pop(tl, 0.35), t)
        if tl < B1[sc]:
            text(cv, "Hai sforato", W / 2, 250, max(1, 112 * a), CREMA)
            text(cv, "con i regali di Natale?", W / 2, 368, max(1, 84 * a), GOLD)
            nuvoletta(cv, MX, 560, ["Quest'anno", "spendo poco."], 1.0, col=CREMA, fg=NAVY, w=350, size=38)
            barra_conto(cv, 790, 590, 0.75 - 0.65 * _smooth(_clamp(tl / 1.4)), RED, "il suo conto", w=330)
        else:                                      # risposta subito, netta
            b = pop(tl - B1[sc], 0.3)
            text(cv, "Busta vuota,", W / 2, 250, max(1, 108 * b), CREMA)
            text(cv, "regali finiti.", W / 2, 368, max(1, 108 * b), GOLD)
            cloud_over(cv, marco, MX, t, SC[0] + B1[0])
            busta(cv, 800, 580, 0, k=b, s=0.85, cifra=False)
        figs(cv, t)
    elif sc == 1:                                  # passo 1, FISSA
        step_head(cv, 1, "FISSA", "una cifra, prima di comprare", tl)
        busta(cv, W / 2, 618, _smooth(_clamp((tl - 0.6) / 1.0)), k=pop(tl - 0.2, 0.3) if tl > 0.2 else 0)
        figs(cv, t)
    elif sc == 2:                                  # passo 2, SCALA
        step_head(cv, 2, "SCALA", "ogni regalo, appena lo paghi", tl)
        f = _clamp((tl - 0.6) / (SC[3] - SC[2] - 1.2)) * 3.0        # tre regali su quattro
        elenco(cv, 270, 605, pop(tl - 0.15, 0.3) if tl > 0.15 else 0, f)
        busta(cv, 765, 610, 1 - 0.25 * f, k=pop(tl - 0.3, 0.3) if tl > 0.3 else 0, cifra=False)
        if tl > B1[sc]: chip(cv, 765, 728, "vedi quanto resta", SAGE, NAVY, k=pop(tl - B1[sc], 0.3), size=30)
        figs(cv, t)
    elif sc == 3:                                  # rilancio
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Contano anche", W / 2, 295, 92 * k, CREMA)
        text(cv, "i pensierini.", W / 2, 405, 96 * k, GOLD)
        for i, (s, x) in enumerate([("candela", 170), ("calzini", 420), ("cioccolatini", 700)]):
            if tl > 0.5 + 0.35 * i:
                kk = pop(tl - 0.5 - 0.35 * i, 0.3); y = 575 + 6 * math.sin(t * 2.2 + 2 * i)
                pacco(cv, x, y, 96, 74, i, kk); chip(cv, x, y + 85, s, PANEL, CREMA, k=kk, size=30)
        if tl > 1.7: busta(cv, 915, 600, 0.25 * (1 - _smooth(_clamp((tl - 2.1) / 0.8))), k=pop(tl - 1.7, 0.3), s=0.62, cifra=False)
        figs(cv, t)
    elif sc == 4:                                  # passo 3, FERMATI (chiude il ciclo aperto)
        step_head(cv, 3, "FERMATI", "quando la busta è vuota", tl)
        busta(cv, 290, 605, 0, k=pop(tl - 0.2, 0.3) if tl > 0.2 else 0, cifra=False)
        if tl > B1[sc]:
            m = pop(tl - B1[sc], 0.3); pacco(cv, 765, 600, 150, 112, 1, m); chip(cv, 765, 712, "fatto a mano", GOLD, NAVY, k=m, size=32)
        elif tl > 0.7:
            m = pop(tl - 0.7, 0.3); cv.save(); cv.translate(765, 595); cv.scale(m, m)
            pacco(cv, 0, 0, 150, 112, 2); cv.drawCircle(0, 0, 104, stroke_paint(RED, 14)); cv.drawLine(-73, -73, 73, 73, stroke_paint(RED, 14)); cv.restore()
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "Gennaio.", W / 2, 250, 92 * a, CREMA)
        text(cv, "Conto tranquillo.", W / 2, 360, 98 * a, GOLD)
        barra_conto(cv, 275, 600, 0.75, SAGE, "il conto di Sara", k=pop(tl - 0.2, 0.3) if tl > 0.2 else 0)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "stipendio · spese · casa · AI", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 940, 140, 50, GOLD, stroke=5)
        text(cv, "con quanto hai speso in regali: ti dico quanto", W / 2, 357, 36, CREMA, "Inter-SemiBold.otf")
        text(cv, "mettere da parte al mese per il Natale 2027.", W / 2, 413, 36, CREMA, "Inter-SemiBold.otf")
        chip(cv, W / 2, 545, "+ il PDF con la busta da compilare", SAGE, NAVY, k=pop(tl - 0.4, 0.3) if tl > 0.4 else 0, size=32)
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
        assert y > (470 if sc == 5 else 720), ("tocca i cartelli", y, t, key, sc)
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
