# Reel "Metodo Zen #23 · Soldi in coppia: Elencate, Scegliete, Tenete" (1/1/2027, esce il 4/1/2027) - rig v3.2 (omino_rig.py).
# Calendario dello Stratega 31/12, direttiva 1. Apertura v2, tipo "domanda a te": lo scontrino rimbalza tra Marco e Sara.
# Il colpevole e' la regola che manca: mai uno contro l'altra. Nessun numero a schermo, nessun dato esterno.
# La domanda A/B (meta' o proporzione) resta aperta a voce fino al risultato (direttiva 4).
# Uso: python3 reel_2027-01-01_soldi_coppia.py OUT.mp4
#      python3 reel_2027-01-01_soldi_coppia.py --snap CARTELLA 0.5,5.0,...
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

# il gesto di indicare con la faccia di chi discute (nessuno dei due e' "il cattivo")
omino_rig.STATIC["discute"] = {**omino_rig.STATIC["point"], "aR": 104, "lookv": -0.1, "smile": -0.35, "mopen": 0.45, "brow_y": 1, "brow_tilt": -0.9, "blush": 0.3}
omino_rig.ENTER["discute"] = 0.45

marco = Character(MARCO, facing=1, timeline=[
    (0, "discute", 0), (B1[0], "surprised"),
    (SC[1], "think", 0),
    (SC[2], "explain", 0),
    (SC[3], "think", 0), (SC[3] + 1.5, "pleased"),
    (SC[4], "surprised", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "pleased", 0),
    (SC[6], "explain", 0), (SC[6] + B1[6], "happy"),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "discute", 0), (B1[0], "think"),
    (SC[1], "explain", 0),
    (SC[2], "point", 0),
    (SC[3], "explain", 0),
    (SC[4], "think", 0), (SC[4] + B1[4], "point"),
    (SC[5], "explain", 0),
    (SC[6], "pleased", 0), (SC[6] + B1[6], "happy"),
    (SC[7], "point_up", 0), (SC[7] + B1[7], "explain")])

CTA = "Commenta ZEN con la spesa che vi divide: ti do una regola."
SUBS = [(SC[0], SC[0] + BEAT, "Litigate per i soldi? Non è colpa vostra."),
        (SC[0] + BEAT, SC[1], "Vi manca una regola: decidetela prima."),
        (SC[1], SC[2], "Dividete a metà, o in proporzione?"),
        (SC[2], SC[3], "Uno: elencate le spese comuni."),
        (SC[3], SC[4], "Due: scegliete le quote, prima che inizi il mese."),
        (SC[4], SC[4] + BEAT, "Ma attenzione: a voce la regola si dimentica."),
        (SC[4] + BEAT, SC[5], "Scrivetela e firmatela in due."),
        (SC[5], SC[6], "Tre: tenete una cifra libera a testa."),
        (SC[6], SC[6] + BEAT, "Metà o proporzione? Basta scegliere insieme."),
        (SC[6] + BEAT, SC[7], "Ora Marco e Sara litigano solo per il film."),
        (SC[7], SC[7] + BEAT, "Segui: ogni giorno un metodo."),
        (SC[7] + BEAT, SC[8], CTA)]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {CTA: CTA.replace("ZEN", "zen")}


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    ks = list(range(len(words) - 1, 0, -1))
    ks = ([k for k in ks if words[k - 1][-1] in ":,?." and 3 <= k <= len(words) - 2] or [k for k in ks if words[k] in ("su", "il", "la")]) + ks   # prima la punteggiatura, mai dopo un articolo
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


def sparks_over(cv, ch, x, t, k=0.95):
    j = ch.joints(t, x, GY, SCALE); sparkles(cv, j["H"][0], j["H"][1] + 30, t, k)


# ---------------------------------------------------------------- oggetti di scena
BLU = (62, 84, 134)
CARTA = (222, 214, 196)
ROSA = (222, 140, 122)


def chip(cv, x, y, s, col, fg, size=32):
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    rrect(cv, x, y, w, size + 28, (size + 28) / 2, col); text(cv, s, x, y, size, fg, "Inter-SemiBold.otf")


def metti(cv, x, y, s, f, *a, rot=0, **k):
    """disegna f(cv, 0, 0, ...) in (x, y) con scala e rotazione"""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s); f(cv, 0, 0, *a, **k); cv.restore()


def scontrino(cv, x, y):
    """scontrino generico senza cifre, bordo a zig zag. (x, y) = centro, 190x270"""
    def sagoma(dx, dy, col):
        p = skia.Path(); p.moveTo(x - 95 + dx, y - 135 + dy); p.lineTo(x + 95 + dx, y - 135 + dy); p.lineTo(x + 95 + dx, y + 120 + dy)
        for i in range(10): p.lineTo(x + 95 - 19 * (i + 1) + dx, y + (138 if i % 2 == 0 else 120) + dy)
        p.close(); cv.drawPath(p, _paint(col))
    sagoma(5, 8, INK); sagoma(0, 0, CREMA); text(cv, "conto", x, y - 92, 44, NAVY)
    for i, w in enumerate((140, 110, 130)): rrect(cv, x - 70 + w / 2, y - 40 + 34 * i, w, 13, 6, CARTA)
    text(cv, "€ ?", x, y + 78, 54, RED)


def foglio(cv, x, y, righe=(), firme=0.0, h=330):
    """il foglio delle regole: righe = [(testo, k)], firme 0-2 (Marco, poi Sara)"""
    w = 620
    rrect(cv, x + 6, y + 9, w, h, 26, INK); rrect(cv, x, y, w, h, 26, CREMA)
    text(cv, "Le nostre regole", x, y - h / 2 + 48, 50, NAVY); rrect(cv, x, y - h / 2 + 88, w - 90, 5, 2, GOLD)
    for i, (s, k) in enumerate(righe):
        yy = y - h / 2 + 132 + 62 * i
        if k > 0:
            with fade(cv, k): check(cv, x - 210, yy, 36, GOLD_D); text(cv, s, x - 160, yy, 46, NAVY, "Inter-SemiBold.otf", align="l")
        else: rrect(cv, x, yy, w - 130, 12, 6, CARTA)
    if firme > 0:
        for d, n, col, q in ((-1, "Marco", BLU, _clamp(firme)), (1, "Sara", SAGE_D, _clamp(firme - 1))):
            cx = x + d * 145; yy = y + h / 2 - 62
            rrect(cv, cx, yy + 22, 230, 4, 2, SLATE)
            if q > 0:                              # la firma si scrive da sola
                cv.save(); cv.clipRect(skia.Rect.MakeLTRB(cx - 120, yy - 60, cx - 120 + 240 * q, yy + 30))
                cv.save(); cv.translate(cx, yy - 8); cv.skew(-0.25, 0); text(cv, n, 0, 0, 56, col, "Inter-Italic.otf"); cv.restore(); cv.restore()


def quote(cv, x, y, t, w=820):
    """la barra delle spese comuni divisa in due: il confine si muove, decide chi guarda"""
    d = 0.11 * w * math.sin(2.6 * t); h = 130
    rrect(cv, x + 5, y + 8, w, h, 30, INK)
    cv.save(); cv.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 30, 30), True)
    cv.drawRect(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + d, y + h / 2), _paint(SAGE)); cv.drawRect(skia.Rect.MakeLTRB(x + d, y - h / 2, x + w / 2, y + h / 2), _paint(GOLD)); cv.restore()
    text(cv, "Marco", (x - w / 2 + x + d) / 2, y, 50, NAVY); text(cv, "Sara", (x + d + x + w / 2) / 2, y, 50, NAVY)
    cv.drawLine(x + d, y - 88, x + d, y + 88, stroke_paint(CREMA, 12)); cv.drawCircle(x + d, y, 24, _paint(CREMA))
    for k in (-1, 1): cv.drawLine(x + d + 5 * k, y - 9, x + d + 13 * k, y, stroke_paint(NAVY, 5)); cv.drawLine(x + d + 13 * k, y, x + d + 5 * k, y + 9, stroke_paint(NAVY, 5))


def busta(cv, x, y, nome, col):
    """la cifra libera di ognuno: due buste uguali, senza importo"""
    for i, r in enumerate((-9, 5)):
        cv.save(); cv.translate(x - 40 + 80 * i, y - 72); cv.rotate(r); rrect(cv, 0, 0, 130, 90, 9, SAGE_D); rrect(cv, 0, 0, 116, 76, 6, SAGE); text(cv, "€", 0, -10, 40, CREMA); cv.restore()
    rrect(cv, x + 5, y + 8, 330, 170, 22, INK); rrect(cv, x, y, 330, 170, 22, col)
    text(cv, "libera", x, y - 26, 58, NAVY); text(cv, "di " + nome, x, y + 40, 40, NAVY, "Inter-SemiBold.otf")


def fumetto(cv, x, y, a):
    """la regola detta a voce: il fumetto resta, le parole svaniscono"""
    rrect(cv, x, y, 560, 190, 60, CREMA)
    p = skia.Path(); p.moveTo(x - 130, y + 80); p.lineTo(x - 60, y + 80); p.lineTo(x - 150, y + 140); p.close(); cv.drawPath(p, _paint(CREMA))
    with fade(cv, a): text(cv, "“Facciamo così…”", x, y, 58, NAVY)


def ciak(cv, x, y, s, titolo, col):
    """locandina generica: il genere del film, nessun titolo vero"""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    rrect(cv, 5, 8, 330, 220, 20, INK); rrect(cv, 0, 0, 330, 220, 20, col)
    cv.save(); cv.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-165, -110, 330, 60), 20, 20), True)
    cv.drawRect(skia.Rect.MakeXYWH(-165, -110, 330, 60), _paint(CREMA))
    for i in range(6): 
        p = skia.Path(); x0 = -190 + 70 * i; p.moveTo(x0, -50); p.lineTo(x0 + 35, -50); p.lineTo(x0 + 65, -110); p.lineTo(x0 + 30, -110); p.close(); cv.drawPath(p, _paint(NAVY))
    cv.restore(); text(cv, titolo, 0, 30, 58, CREMA if col != GOLD else NAVY); cv.restore()


MANDALO = "Mandalo a chi divide le spese con te"


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #23 · SOLDI IN COPPIA", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:
        u = tl - B1[0]
        if u < 0:                                  # lo scontrino rimbalza tra i due: si indicano a vicenda
            z = 1 + 0.05 * (1 - _ease_out(_clamp(tl / 0.35)))
            cv.save(); cv.translate(W / 2, 480); cv.scale(z, z); cv.translate(-W / 2, -480)
            for s, y, c in (("Litigate", 240, CREMA), ("per i soldi?", 388, CREMA), ("Non è colpa", 546, GOLD), ("vostra.", 694, GOLD)): text(cv, s, W / 2, y, 166, c)
            cv.restore()
            for ch, x, n in ((marco, 235, "MARCO"), (sara, 800, "SARA")):
                ch.draw(cv, x, GY, 1.02, t); spaced(cv, n, x, GY + 38, 30, CREMA, 0.2, "InterDisplay-Bold.otf")
            b = math.sin(7.5 * tl + 0.5); metti(cv, 517 + 62 * b, 1180 - 45 * (1 - b * b), 0.92, scontrino, rot=11 * b)
        else:                                      # risposta subito, netta
            with fade(cv, u / 0.2): text(cv, "Vi manca una regola.", W / 2, 240, 100, CREMA)
            with fade(cv, (u - 0.7) / 0.2): text(cv, "Decidetela prima.", W / 2, 355, 100, GOLD)
            with fade(cv, (u - 0.15) / 0.2, 16): foglio(cv, W / 2, 590, [("", 0)] * 3, h=300)
            figs(cv, t)
    elif sc == 1:                                  # domanda A/B a voce, resta aperta
        with fade(cv, tl / 0.2): text(cv, "Dividete a metà", W / 2, 225, 108, SAGE)
        with fade(cv, (tl - 0.5) / 0.2): text(cv, "o in proporzione?", W / 2, 340, 108, GOLD)
        with fade(cv, (tl - 0.1) / 0.2): quote(cv, W / 2, 515, tl)
        with fade(cv, (tl - 0.6) / 0.25): chip(cv, W / 2, 680, MANDALO, BLU, CREMA, 36)
        figs(cv, t)
    elif sc == 2:                                  # passo 1, ELENCATE
        step_head(cv, 1, "ELENCATE", "le spese comuni", tl)
        foglio(cv, W / 2, 615, [(s, _clamp((tl - 0.5 - 0.4 * i) / 0.2)) for i, s in enumerate(("affitto", "bollette", "spesa"))], h=296)
        figs(cv, t)
    elif sc == 3:                                  # passo 2, SCEGLIETE
        step_head(cv, 2, "SCEGLIETE", "quanto versa ognuno", tl)
        with fade(cv, (tl - 0.2) / 0.2): quote(cv, W / 2, 565, tl)
        with fade(cv, (tl - 1.2) / 0.25): chip(cv, W / 2, 710, "prima che inizi il mese", BLU, CREMA, 36)
        figs(cv, t)
    elif sc == 4:                                  # rilancio: a voce si dimentica, scritta resta
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, ROSA, 0.25, "InterDisplay-Bold.otf"); v = tl - B1[4]
        if v < 0:
            with fade(cv, tl / 0.2): text(cv, "A voce", W / 2, 300, 120, CREMA)
            with fade(cv, (tl - 0.9) / 0.2): text(cv, "si dimentica.", W / 2, 420, 100, ROSA)
            fumetto(cv, W / 2, 595, 1 - (tl - 1.1) / 0.9)
        else:
            with fade(cv, v / 0.2): text(cv, "Scrivetela", W / 2, 290, 104, CREMA)
            with fade(cv, (v - 0.5) / 0.2): text(cv, "e firmatela in due.", W / 2, 395, 88, GOLD)
            foglio(cv, W / 2, 600, firme=2 * _clamp((v - 0.45) / 0.95), h=270)
        figs(cv, t)
    elif sc == 5:                                  # passo 3, TENETE
        step_head(cv, 3, "TENETE", "una cifra libera a testa", tl)
        with fade(cv, (tl - 0.4) / 0.2): busta(cv, 300, 610, "Marco", GOLD)
        with fade(cv, (tl - 0.65) / 0.2): busta(cv, 780, 610, "Sara", GOLD)
        with fade(cv, (tl - 1.2) / 0.25): chip(cv, W / 2, 735, "senza spiegazioni", BLU, CREMA, 36)
        figs(cv, t)
    elif sc == 6:                                  # risposta alla domanda A/B e risultato
        v = tl - B1[6]
        if v < 0:
            with fade(cv, tl / 0.2): text(cv, "Metà o proporzione?", W / 2, 245, 96, CREMA)
            with fade(cv, (tl - 1.1) / 0.2): text(cv, "Basta scegliere insieme.", W / 2, 360, 84, GOLD)
            foglio(cv, W / 2, 565, firme=2, h=270)
        else:
            with fade(cv, v / 0.2): text(cv, "Ora litigano", W / 2, 235, 110, CREMA)
            with fade(cv, (v - 0.5) / 0.2): text(cv, "solo per il film.", W / 2, 350, 104, GOLD)
            for x, s, c, q, r in ((300, "horror", RED_D, 0.5, -4), (780, "commedia", SAGE_D, 0.7, 4)):
                with fade(cv, (v - q) / 0.2, -24):
                    cv.save(); cv.translate(x, 530); cv.rotate(r + 2 * math.sin(6 * tl)); ciak(cv, 0, 0, 0.95, s, c); cv.restore()
            if v > 0.5: sparks_over(cv, sara, SX, t); sparks_over(cv, marco, MX, t)
        figs(cv, t)
    else:                                          # motivo per seguire, poi CTA personale
        u = tl - B1[7]
        if u < 0:
            spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
            with fade(cv, tl / 0.2): text(cv, "Ogni giorno", W / 2, 320, 104, CREMA)
            with fade(cv, (tl - 0.15) / 0.2): text(cv, "un metodo nuovo.", W / 2, 440, 104, GOLD)
            with fade(cv, (tl - 0.3) / 0.2): chip(cv, W / 2, 600, "stipendio · spese · casa · AI", SAGE, NAVY, 38)
        else:
            with fade(cv, u / 0.2): text(cv, "Commenta ZEN", W / 2, 225, 124, GOLD)
            text(cv, "con la spesa che vi divide:", W / 2, 340, 54, CREMA, "Inter-SemiBold.otf")
            text(cv, "ti do una regola da provare.", W / 2, 410, 54, CREMA, "Inter-SemiBold.otf")
            with fade(cv, (u - 0.4) / 0.25): chip(cv, W / 2, 530, "+ il PDF: il foglio delle regole", SAGE, NAVY, 38)
            with fade(cv, (u - 0.8) / 0.25): chip(cv, W / 2, 640, MANDALO, BLU, CREMA, 38)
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
        assert y > (640 if sc == 6 else 700), ("tocca i cartelli", y, t, key, sc)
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
