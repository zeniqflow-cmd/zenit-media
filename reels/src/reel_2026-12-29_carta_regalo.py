# Reel "Metodo Zen #20 · Carta regalo nel cassetto?: Fotografa, Segna, Usala" (29/12/2026, esce l'1/1/2027) - rig v3.2 (omino_rig.py).
# Carte regalo di Natale. Direttive dello Stratega 26 e 28/12: gancio dell'Osservatore, il gesto sbagliato fermato da una X nel
# primo fotogramma, mai una durata "per legge", nessun marchio. Fonte: AGCM (scadenze nascoste e limitazioni d'uso). Nessun importo.
# Uso: python3 reel_2026-12-29_carta_regalo.py OUT.mp4
#      python3 reel_2026-12-29_carta_regalo.py --snap CARTELLA 0.5,5.0,...
import os, sys, math, subprocess, time
from contextlib import contextmanager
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
MIN_SCENE = {}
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


@contextmanager
def fade(cv, a, dy=0):
    """entrata in dissolvenza a misura piena (direttiva dello Stratega 26/12: niente zoom da zero)"""
    a = _smooth(_clamp(a)); cv.saveLayerAlpha(None, int(round(255 * a))); cv.translate(0, dy * (1 - a))
    yield
    cv.restore()


def stroke_paint(col, w):
    return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*col),
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def check(cv, x, y, s, col=GOLD):
    p = skia.Path(); p.moveTo(x - 0.5 * s, y); p.lineTo(x - 0.12 * s, y + 0.38 * s); p.lineTo(x + 0.55 * s, y - 0.42 * s)
    cv.drawPath(p, stroke_paint(col, max(2, s * 0.22)))


def step_head(cv, n, verb, sub, tl):
    """cartello grande del passo: PASSO n, verbo-nome in grande, sottotitolo oro"""
    spaced(cv, f"PASSO {n}", W / 2, 215, 30, SAGE, 0.3)
    with fade(cv, tl / 0.25, 14): text(cv, verb, W / 2, 315, 120, CREMA)
    with fade(cv, (tl - 0.3) / 0.25, 10): text(cv, sub, W / 2, 420, 50, GOLD, "Inter-SemiBold.otf")


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
SCALE = 1.25
MX, SX = 290, 745
omino_rig.JUMP_HEIGHT = 70

# Marco e' gia' dentro il problema dal fotogramma 0: sta mettendo la carta regalo in un cassetto gia' pieno di carte.
marco = Character(MARCO, facing=1, timeline=[
    (0, "explain", 0), (0.8, "surprised"), (B1[0], "think"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "think", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "surprised", 0), (SC[3] + 1.6, "think"),
    (SC[4], "think", 0), (SC[4] + 1.6, "pleased"),
    (SC[5], "surprised", 0), (SC[5] + 0.8, "sad"),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0), (SC[1] + B1[1], "point"),
    (SC[2], "explain", 0),
    (SC[3], "explain", 0),
    (SC[4], "explain", 0),
    (SC[5], "idle", 0), (SC[5] + B1[5], "happy_jump"), (SC[5] + B1[5] + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

CTA = "Commenta ZEN con la scadenza: ti dico quanti sabati hai per usarla."
SUBS = [(SC[0], SC[0] + BEAT, "Carta regalo nel cassetto? Rischi di perderla."),
        (SC[0] + BEAT, SC[1], "Segna oggi la scadenza."),
        (SC[1], SC[1] + BEAT, "Uno: fotografa ogni carta, davanti e dietro."),
        (SC[1] + BEAT, SC[2], "Il passo tre evita l'acquisto inutile."),
        (SC[2], SC[2] + BEAT, "Due: metti un promemoria un mese prima."),
        (SC[2] + BEAT, SC[3], "Così la usi con calma."),
        (SC[3], SC[4], "Ma attenzione: la data non c'è? Cercala nelle condizioni."),
        (SC[4], SC[5], "Tre: usala per ciò che avresti comprato comunque."),
        (SC[5], SC[5] + BEAT, "A giugno Marco trova la sua carta scaduta."),
        (SC[5] + BEAT, SC[6], "Sara ha già le scarpe nuove."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo."),
        (SC[7], SC[8], CTA)]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {CTA: CTA.replace("ZEN", "zen")}


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    ks = list(range(len(words) - 1, 0, -1))
    ks = [k for k in ks if (words[k - 1][-1] in ":,?." or words[k] == "su") and k >= 3] + ks      # meglio andare a capo dopo la punteggiatura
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
BLU = (62, 84, 134)
CARTA = (222, 214, 196)
LEGNO, LEGNO_D = (150, 108, 80), (112, 78, 58)


def chip(cv, x, y, s, col, fg, size=32):
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    rrect(cv, x, y, w, size + 28, (size + 28) / 2, col); text(cv, s, x, y, size, fg, "Inter-SemiBold.otf")


def croce(cv, x, y, r, col, w=20):
    cv.drawLine(x - r, y - r, x + r, y + r, stroke_paint(col, w)); cv.drawLine(x + r, y - r, x - r, y + r, stroke_paint(col, w))


def carta(cv, x, y, s=1.0, rot=0.0, col=GOLD, scad=None, titolo="carta regalo"):
    """carta regalo generica (nessun marchio): fiocco a sinistra; scad = scritta della scadenza"""
    fg = CREMA if col in (BLU, RED, GREY) else NAVY; nastro = RED if col != RED else CREMA
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    rrect(cv, 5, 8, 320, 200, 24, INK); rrect(cv, 0, 0, 320, 200, 24, col)
    cv.drawRect(skia.Rect.MakeXYWH(-126, -100, 24, 200), _paint(nastro))
    for d in (-1, 1):
        p = skia.Path(); p.moveTo(-114, -36); p.cubicTo(-114 + 20 * d, -86, -114 + 66 * d, -72, -114 + 44 * d, -36); p.cubicTo(-114 + 36 * d, -22, -114 + 14 * d, -26, -114, -36); p.close()
        cv.save(); cv.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-160, -100, 320, 200), 24, 24), True); cv.drawPath(p, _paint(nastro)); cv.restore()
    cv.drawCircle(-114, -36, 13, _paint(shade_(nastro)))
    text(cv, titolo, 34, -52, 33, fg)
    if scad:
        text(cv, "scade a", 34, 2, 28, fg, "Inter-SemiBold.otf"); text(cv, scad, 34, 50, 46, fg)
    else:
        rrect(cv, 34, 50, 190, 16, 8, shade_(col)); rrect(cv, 4, 14, 130, 16, 8, shade_(col))
    cv.restore()


def shade_(c): return tuple(int(v * 0.8) for v in c)


def retro(cv, x, y, s=1.0, scritta="scade a giugno", col=GOLD):
    """retro della carta: banda scura e riga della scadenza"""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    rrect(cv, 5, 8, 320, 200, 24, INK); rrect(cv, 0, 0, 320, 200, 24, col); cv.drawRect(skia.Rect.MakeXYWH(-160, -70, 320, 44), _paint(NAVY))
    rrect(cv, 0, 38, 272, 62, 12, CREMA); text(cv, scritta, 0, 38, 32, NAVY)
    cv.restore()


def mirino(cv, x, y, w, h, col=CREMA):
    """angoli del mirino del telefono"""
    q = 44
    for dx in (-1, 1):
        for dy in (-1, 1):
            p = skia.Path(); px, py = x + dx * w / 2, y + dy * h / 2
            p.moveTo(px - dx * q, py); p.lineTo(px, py); p.lineTo(px, py - dy * q); cv.drawPath(p, stroke_paint(col, 9))


def comodino(cv, x, y, tc):
    """cassettiera con il cassetto aperto, gia' pieno di carte. y = pavimento; tc = tempo"""
    top = y - 300
    rrect(cv, x, y - 150, 270, 300, 14, LEGNO_D); rrect(cv, x, top - 6, 296, 26, 10, LEGNO)
    for d in (-1, 1): rrect(cv, x + 112 * d, y - 2, 22, 26, 6, LEGNO_D)
    rrect(cv, x, y - 66, 236, 104, 10, LEGNO); cv.drawCircle(x, y - 66, 11, _paint(GOLD))
    rrect(cv, x, top + 70, 246, 100, 8, INK)                             # vano aperto
    for dx, r, c in ((-66, -16, SAGE), (54, 14, BLU), (-4, -3, CREMA)): carta(cv, x + dx, top + 74, 0.42, r, c)
    # il fronte del cassetto copre la parte bassa delle carte
    rrect(cv, x + 4, top + 146, 288, 96, 12, INK); rrect(cv, x, top + 140, 288, 96, 12, LEGNO); rrect(cv, x, top + 140, 264, 74, 8, LEGNO_D, stroke=4)
    cv.drawCircle(x, top + 140, 12, _paint(GOLD))


def foglio(cv, x, y, w, h, titolo, col, fg):
    rrect(cv, x + 6, y + 8, w, h, 22, INK); rrect(cv, x, y, w, h, 22, CREMA); rrect(cv, x, y - h / 2 + 36, w, 72, 22, col)
    text(cv, titolo, x, y - h / 2 + 36, 36, fg)


def campana(cv, x, y, s, col, rot=0):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    p = skia.Path(); p.moveTo(-40, 30); p.cubicTo(-28, 14, -30, -44, 0, -46); p.cubicTo(30, -44, 28, 14, 40, 30); p.close()
    cv.drawPath(p, _paint(col)); cv.drawPath(p, stroke_paint(col, 8)); cv.drawCircle(0, 44, 11, _paint(col)); cv.drawCircle(0, -52, 7, _paint(col))
    cv.restore()


def scarpa(cv, x, y, s, col=RED):
    """scarpa da ginnastica stilizzata"""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(-90, -50); p.cubicTo(-70, -36, -46, -36, -26, -56); p.lineTo(20, -18); p.cubicTo(50, -6, 92, -4, 96, 30); p.lineTo(-92, 30); p.close()
    cv.drawPath(p, _paint(col)); cv.drawPath(p, stroke_paint(col, 6)); rrect(cv, 2, 40, 204, 24, 12, CREMA)
    for i in range(3): cv.drawLine(-14 + 18 * i, -32 + 14 * i, -30 + 18 * i, -14 + 13 * i, stroke_paint(CREMA, 7))
    cv.restore()


def freccia(cv, x0, x1, y, col=GOLD):
    cv.drawLine(x0, y, x1, y, stroke_paint(col, 12)); p = skia.Path(); p.moveTo(x1 - 26, y - 26); p.lineTo(x1, y); p.lineTo(x1 - 26, y + 26)
    cv.drawPath(p, stroke_paint(col, 12))


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #20 · CARTE REGALO", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:
        u = tl - B1[0]
        if u < 0:                                  # Marco infila la carta nel cassetto pieno, la X lo ferma
            text(cv, "Carta regalo", W / 2, 270, 136, CREMA); text(cv, "nel cassetto?", W / 2, 412, 136, CREMA)
            text(cv, "Rischi di perderla.", W / 2, 562, 108, GOLD)
            comodino(cv, 530, GY, t); figs(cv, t)
            k = _smooth(_clamp(tl / 0.6)); carta(cv, 505 + 20 * k, 925 + 70 * k, 0.62, -14 + 8 * k)
            with fade(cv, (tl - 0.3) / 0.12): croce(cv, 526, 1010, 78, INK, 40); croce(cv, 526, 1010, 78, GOLD, 26)
        else:                                      # risposta subito, netta
            with fade(cv, u / 0.2): text(cv, "Segna oggi", W / 2, 245, 124, CREMA)
            with fade(cv, (u - 0.1) / 0.2): text(cv, "la scadenza.", W / 2, 375, 116, GOLD)
            with fade(cv, (u - 0.2) / 0.22, 16): carta(cv, W / 2, 610, 1.18, 0, SAGE, "giugno")
            a = _clamp((u - 0.7) / 0.4)
            if a > 0: cv.drawArc(skia.Rect.MakeXYWH(W / 2 + 40 - 130, 588, 260, 124), -100, 360 * a, False, stroke_paint(RED, 9))
            figs(cv, t)
    elif sc == 1:                                  # passo 1, FOTOGRAFA
        step_head(cv, 1, "FOTOGRAFA", "ogni carta, davanti e dietro", tl)
        for i, x in enumerate((290, 790)):
            with fade(cv, (tl - 0.2 - 0.5 * i) / 0.25):
                (carta(cv, x, 610, 1.08, 0, GOLD) if i == 0 else retro(cv, x, 610, 1.08)); mirino(cv, x, 610, 410, 280)
            f = tl - 1.1 - 0.7 * i
            with fade(cv, f / 0.2): cv.drawCircle(x + 190, 500, 34, _paint(SAGE)); check(cv, x + 190, 500, 40, NAVY)
        figs(cv, t)
    elif sc == 2:                                  # passo 2, SEGNA
        step_head(cv, 2, "SEGNA", "un promemoria un mese prima", tl)
        with fade(cv, (tl - 0.2) / 0.25): foglio(cv, 810, 615, 320, 250, "giugno", RED, CREMA); text(cv, "scade", 810, 650, 58, NAVY)
        with fade(cv, (tl - 0.9) / 0.25):
            foglio(cv, 270, 615, 320, 250, "maggio", GOLD, NAVY); campana(cv, 270, 652, 1.15, GOLD_D, 12 * math.sin(14 * tl) * math.exp(-1.2 * max(0, tl - 1.0)))
        with fade(cv, (tl - 1.5) / 0.25): freccia(cv, 475, 605, 615, CREMA)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: la data non e' sulla carta
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, (222, 140, 122), 0.25, "InterDisplay-Bold.otf")
        with fade(cv, tl / 0.25): text(cv, "La data non c'è?", W / 2, 295, 112, CREMA)
        with fade(cv, (tl - 1.6) / 0.25): text(cv, "Cercala nelle condizioni.", W / 2, 408, 80, GOLD)
        retro(cv, 280, 610, 1.1, "scade a … ?")
        with fade(cv, (tl - 1.6) / 0.25): freccia(cv, 490, 590, 610, CREMA)
        with fade(cv, (tl - 1.8) / 0.25):
            foglio(cv, 800, 612, 360, 270, "condizioni d'uso", BLU, CREMA)
            for y, w in ((575, 270), (605, 300), (705, 240)): rrect(cv, 800 - (300 - w) / 2, y, w, 13, 6, CARTA)
            rrect(cv, 800, 655, 316, 56, 12, GOLD); text(cv, "scade a giugno", 800, 655, 36, NAVY)
        figs(cv, t)
    elif sc == 4:                                  # passo 3, USALA (chiude il ciclo aperto)
        step_head(cv, 3, "USALA", "per ciò che ti serve già", tl)
        foglio(cv, 290, 612, 400, 280, "la tua lista", SAGE, NAVY); foglio(cv, 790, 612, 400, 280, "la vetrina", BLU, CREMA)
        for i, (v, y) in enumerate((("scarpe", 590), ("zaino", 647), ("ombrello", 704))):
            rrect(cv, 138, y, 30, 30, 7, NAVY, stroke=4); text(cv, v, 172, y, 40, NAVY, "Inter-SemiBold.otf", align="l")
        scarpa(cv, 720, 665, 0.6, GREY); rrect(cv, 860, 668, 90, 78, 12, GREY); cv.drawArc(skia.Rect.MakeXYWH(835, 605, 50, 50), 180, 180, False, stroke_paint(GREY, 8))
        with fade(cv, (tl - 0.7) / 0.2): check(cv, 140, 586, 44, RED)
        with fade(cv, (tl - 1.0) / 0.25, 20): carta(cv, 405, 612, 0.48, -8)
        with fade(cv, (tl - 1.6) / 0.2): croce(cv, 790, 655, 62, RED, 20)
        figs(cv, t)
    elif sc == 5:                                  # risultato: Marco la trova scaduta, Sara ha gia' le scarpe
        v = tl - B1[5]
        with fade(cv, tl / 0.2): text(cv, "A giugno", W / 2, 240, 100, CREMA)
        with fade(cv, (tl - 0.4) / 0.2):
            text(cv, "Marco: scaduta.", 285, 370, 62, (222, 140, 122)); carta(cv, 285, 530, 0.95, -5, GREY)
            cv.save(); cv.translate(285, 540); cv.rotate(-12); rrect(cv, 0, 0, 290, 80, 12, CREMA); rrect(cv, 0, 0, 290, 80, 12, RED, stroke=7); text(cv, "SCADUTA", 0, 0, 54, RED); cv.restore()
        if v > 0:
            with fade(cv, v / 0.2): text(cv, "Sara: usata.", 800, 370, 62, GOLD)
            with fade(cv, (v - 0.1) / 0.2): scarpa(cv, 800, 530, 1.1)
        cloud_over(cv, marco, MX, t, SC[5] + 0.8)
        if v > 0.7: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        with fade(cv, tl / 0.2): text(cv, "Ogni giorno", W / 2, 320, 90, CREMA)
        with fade(cv, (tl - 0.15) / 0.2): text(cv, "un metodo nuovo.", W / 2, 425, 86, GOLD)
        with fade(cv, (tl - 0.3) / 0.2): chip(cv, W / 2, 570, "stipendio · spese · casa · AI", SAGE, NAVY, 34)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        with fade(cv, tl / 0.2): text(cv, "Commenta ZEN", W / 2, 215, 100, GOLD)
        text(cv, "con la scadenza della tua carta:", W / 2, 312, 46, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti dico quanti sabati hai per usarla.", W / 2, 372, 46, CREMA, "Inter-SemiBold.otf")
        for i in range(5):
            with fade(cv, (tl - 0.5 - 0.15 * i) / 0.2):
                x = 200 + 170 * i; rrect(cv, x + 4, 536, 140, 150, 18, INK); rrect(cv, x, 530, 140, 150, 18, CREMA); rrect(cv, x, 482, 140, 54, 18, GOLD)
                text(cv, "SAB", x, 482, 32, NAVY); text(cv, "?", x, 556, 62, NAVY)
        with fade(cv, (tl - 0.6) / 0.25): chip(cv, W / 2, 675, "+ il PDF: la tabella delle carte regalo", SAGE, NAVY, 34)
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
