# Reel "Metodo Zen #21 · Aumento di stipendio: Decidi, Alza, Goditi" (30/12/2026, esce il 2/1/2027) - rig v3.2 (omino_rig.py).
# DA LEZIONE: MIT 14.13, Lecture 23 (Schilbach), programma "Save More Tomorrow" (idea in formazione/IDEE_REEL.md).
# Apertura v2 dello Stratega (30/12): gancio su un terzo dello schermo, movimento da subito, si parla a chi guarda;
# domanda A/B a voce entro i primi 10 s, "Mandalo a chi..." scritto a 4-8 s e alla fine. Nessun importo ne' percentuale a schermo.
# Uso: python3 reel_2026-12-30_aumento_stipendio.py OUT.mp4
#      python3 reel_2026-12-30_aumento_stipendio.py --snap CARTELLA 0.5,5.0,...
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

# Marco vede l'aumento volare via dalla busta paga gia' dal fotogramma 0.
marco = Character(MARCO, facing=1, timeline=[
    (0, "surprised", 0), (B1[0], "think"),
    (SC[1], "point", 0), (SC[1] + 1.6, "pleased"),
    (SC[2], "think", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "think", 0), (SC[3] + 1.6, "pleased"),
    (SC[4], "surprised", 0), (SC[4] + 1.8, "pleased"),
    (SC[5], "pleased", 0), (SC[5] + 1.0, "happy"),
    (SC[6], "surprised", 0), (SC[6] + 0.8, "sad"),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "point", 0), (SC[1] + 1.6, "explain"),
    (SC[2], "explain", 0),
    (SC[3], "point", 0),
    (SC[4], "explain", 0),
    (SC[5], "happy", 0),
    (SC[6], "pleased", 0), (SC[6] + B1[6] + 0.1, "happy"), (SC[6] + B1[6] + 1.3, "happy"),
    (SC[7], "point_up", 0), (SC[7] + B1[7], "explain")])

CTA = "Commenta ZEN con il tuo aumento: ti dico come dividerlo."
SUBS = [(SC[0], SC[0] + BEAT, "Ti arriva l'aumento? Rischia di sparire."),
        (SC[0] + BEAT, SC[1], "Decidi adesso quanto metterne da parte."),
        (SC[1], SC[2], "Lo risparmi o te lo godi? Tutti e due."),
        (SC[2], SC[2] + BEAT, "Uno: scegli la quota prima che arrivi."),
        (SC[2] + BEAT, SC[3], "Per esempio, metà."),
        (SC[3], SC[4], "Due: appena lo vedi in busta paga, alza il bonifico automatico."),
        (SC[4], SC[5], "Ma attenzione: è già arrivato? Alza il bonifico oggi."),
        (SC[5], SC[6], "Tre: goditi il resto, senza sensi di colpa."),
        (SC[6], SC[6] + BEAT, "A dicembre Marco non sa dov'è finito."),
        (SC[6] + BEAT, SC[7], "Sara risparmia ed esce a cena."),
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


def cloud_over(cv, ch, x, t, t0):
    j = ch.joints(t, x, GY, SCALE); a = 1.0 if t0 <= 0 else _ease_out(_clamp((t - t0) / 0.3))
    if a > 0: rain_cloud(cv, j["head_top"][0], j["head_top"][1] - 80 - 30 * (1 - a), t, 0.7 * a + 0.01)


def sparks_over(cv, ch, x, t, k=0.95):
    j = ch.joints(t, x, GY, SCALE); sparkles(cv, j["H"][0], j["H"][1] + 30, t, k)


# ---------------------------------------------------------------- oggetti di scena
BLU = (62, 84, 134)
CARTA = (222, 214, 196)
ROSA = (222, 140, 122)


def chip(cv, x, y, s, col, fg, size=32):
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    rrect(cv, x, y, w, size + 28, (size + 28) / 2, col); text(cv, s, x, y, size, fg, "Inter-SemiBold.otf")


def banconota(cv, x, y, s=1.0, rot=0.0):
    """banconota generica, senza cifra"""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    rrect(cv, 0, 0, 120, 66, 9, SAGE_D); rrect(cv, 0, 0, 108, 54, 6, SAGE); cv.drawCircle(0, 0, 21, _paint(CREMA)); text(cv, "€", 0, 0, 30, NAVY)
    cv.restore()


def metti(cv, x, y, s, f, *a, rot=0, **k):
    """disegna f(cv, 0, 0, ...) in (x, y) con scala e rotazione"""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s); f(cv, 0, 0, *a, **k); cv.restore()


def busta_paga(cv, x, y, strappo=False):
    """busta paga generica: righe grigie, netto e, in basso, il posto dell'aumento"""
    rrect(cv, x + 6, y + 8, 300, 290, 20, INK); rrect(cv, x, y, 300, 290, 20, CREMA)
    rrect(cv, x, y - 112, 300, 66, 20, NAVY if not strappo else BLU); text(cv, "busta paga", x, y - 112, 36, CREMA)
    for i, w in enumerate((230, 190, 214)): rrect(cv, x - 125 + w / 2, y - 48 + 32 * i, w, 14, 7, CARTA)
    if strappo:                                    # il posto vuoto dell'aumento
        p = stroke_paint(ROSA, 5); p.setPathEffect(skia.DashPathEffect.Make([16, 14], 0))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 125, y + 58, 250, 66), 14, 14), p)


def aumento(cv, x, y, w=560, h=130, k=0.0, scritte=False, a=1.0):
    """la fetta d'oro dell'aumento; k = quanto si separano le due meta'"""
    if k <= 0:
        rrect(cv, x + 5, y + 8, w, h, 24, INK); rrect(cv, x, y, w, h, 24, GOLD); text(cv, "il tuo aumento", x, y, 0.105 * w, NAVY); return
    for d, col, s in ((-1, SAGE, "risparmi"), (1, GOLD, "per te")):
        cx = x + d * (w / 4 + 34 * k)
        rrect(cv, cx + 5, y + 8, w / 2, h, 24, INK); rrect(cv, cx, y, w / 2, h, 24, col)
        if scritte: text(cv, s, cx, y, 0.095 * w, NAVY)


def bonifico(cv, x, y, k, oggi=False):
    """app della banca generica: la barra del bonifico automatico sale. k 0-1"""
    rrect(cv, x + 6, y + 8, 860, 250, 34, INK); rrect(cv, x, y, 860, 250, 34, CREMA)
    text(cv, "bonifico automatico verso i risparmi", x, y - 78, 40, NAVY)
    rrect(cv, x, y, 760, 58, 29, CARTA)
    w0 = 250; w = w0 + 260 * k
    rrect(cv, x - 374 + w / 2, y, w, 46, 23, GOLD if k > 0 else SAGE_D); rrect(cv, x - 374 + w0 / 2, y, w0, 46, 23, SAGE_D)
    text(cv, "prima", x - 374 + w0 / 2, y, 30, CREMA, "Inter-SemiBold.otf")
    if k >= 1: text(cv, "+ metà aumento", x - 374 + w0 + 130, y, 30, NAVY, "Inter-SemiBold.otf")
    text(cv, "parte da oggi" if oggi else "parte dal giorno di paga", x, y + 78, 36, SLATE, "Inter-SemiBold.otf")


def aumento_te(cv, x, y):
    """la meta' dell'aumento da godersi"""
    rrect(cv, x + 5, y + 8, 400, 150, 24, INK); rrect(cv, x, y, 400, 150, 24, GOLD); text(cv, "la tua metà", x, y, 58, NAVY)


def salvadanaio(cv, x, y, s=1.0):
    """barattolo dei risparmi pieno di banconote"""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for i, (dx, dy, r) in enumerate(((-24, 42, -8), (22, 40, 10), (-14, 6, 6), (24, 2, -12), (0, -30, 4))): banconota(cv, dx, dy, 0.8, r)
    rrect(cv, 0, 4, 176, 176, 34, CREMA, stroke=9); rrect(cv, 0, -96, 150, 30, 12, GOLD); cv.restore()


def piatto(cv, x, y, s=1.0):
    """la cena fuori: piatto con forchetta e coltello"""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawCircle(0, 0, 84, _paint(CREMA)); cv.drawCircle(0, 0, 56, _paint(CARTA)); cv.drawCircle(0, 0, 38, _paint(RED)); cv.drawCircle(10, -8, 13, _paint(SAGE))
    cv.drawLine(-120, -70, -120, 80, stroke_paint(CREMA, 11))
    for d in (-16, 0, 16): cv.drawLine(-120 + d, -78, -120 + d, -36, stroke_paint(CREMA, 7))
    cv.drawLine(-136, -36, -104, -36, stroke_paint(CREMA, 8))
    cv.drawLine(120, -10, 120, 80, stroke_paint(CREMA, 11)); cv.drawLine(120, -74, 120, -14, stroke_paint(CREMA, 20)); cv.restore()


MANDALO = "Mandalo a chi aspetta un aumento"


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #21 · AUMENTO DI STIPENDIO", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:
        u = tl - B1[0]
        if u < 0:                                  # l'aumento vola via dalla busta paga, Marco lo guarda andare
            z = 1 + 0.05 * (1 - _ease_out(_clamp(tl / 0.35)))
            cv.save(); cv.translate(W / 2, 480); cv.scale(z, z); cv.translate(-W / 2, -480)
            for s, y, c in (("Ti arriva", 245, CREMA), ("l'aumento?", 398, CREMA), ("Rischia di", 566, GOLD), ("sparire.", 719, GOLD)): text(cv, s, W / 2, y, 174, c)
            cv.restore()
            metti(cv, 760, 1205, 1.1, busta_paga, strappo=True)
            for i in range(4):
                q = ((tl + 0.35) * 0.75 + i * 0.25) % 1.0
                with fade(cv, min(1, (1 - q) * 3)): banconota(cv, 760 + 210 * q + 20 * math.sin(6 * q + i), 1300 - 400 * q, 0.95 - 0.35 * q, -20 + 50 * q + 14 * i)
            marco.draw(cv, MX, GY, 1.08, t); spaced(cv, "MARCO", MX, GY + 38, 30, CREMA, 0.2, "InterDisplay-Bold.otf")
        else:                                      # risposta subito, netta
            with fade(cv, u / 0.2): text(cv, "Decidi adesso", W / 2, 245, 128, CREMA)
            with fade(cv, (u - 0.1) / 0.2): text(cv, "quanto metterne da parte.", W / 2, 370, 78, GOLD)
            with fade(cv, (u - 0.2) / 0.22, 16):
                k = _smooth(_clamp((u - 0.8) / 0.4)); aumento(cv, W / 2, 590, 700, 170, k, scritte=k > 0.5)
            figs(cv, t)
    elif sc == 1:                                  # domanda A/B a voce
        with fade(cv, tl / 0.2): text(cv, "Lo risparmi", W / 2, 230, 112, SAGE)
        with fade(cv, (tl - 0.35) / 0.2): text(cv, "o te lo godi?", W / 2, 350, 112, GOLD)
        k = _smooth(_clamp((tl - 1.6) / 0.35))
        if k <= 0:
            dx = 16 * math.sin(9 * tl); aumento(cv, W / 2 + dx, 540, 640, 140)
        else: aumento(cv, W / 2, 540, 640, 140, k, scritte=True)
        with fade(cv, (tl - 0.8) / 0.25): chip(cv, W / 2, 690, MANDALO, BLU, CREMA, 36)
        figs(cv, t)
    elif sc == 2:                                  # passo 1, DECIDI
        step_head(cv, 1, "DECIDI", "la quota, prima che arrivi", tl); v = tl - B1[2]
        k = _smooth(_clamp(v / 0.35)); aumento(cv, W / 2, 565, 700, 150, k, scritte=k > 0.5)
        if k <= 0:
            with fade(cv, (tl - 0.8) / 0.25):
                p = stroke_paint(RED, 9); p.setPathEffect(skia.DashPathEffect.Make([22, 18], 0)); cv.drawLine(W / 2, 470, W / 2, 660, p)
        with fade(cv, (v - 0.2) / 0.25): chip(cv, W / 2, 700, "per esempio metà · la quota la scegli tu", BLU, CREMA, 34)
        figs(cv, t)
    elif sc == 3:                                  # passo 2, ALZA
        step_head(cv, 2, "ALZA", "il bonifico automatico", tl)
        with fade(cv, (tl - 0.2) / 0.25): bonifico(cv, W / 2, 605, _smooth(_clamp((tl - 1.5) / 0.6)))
        figs(cv, t)
    elif sc == 4:                                  # rilancio: e' gia' arrivato
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, ROSA, 0.25, "InterDisplay-Bold.otf")
        with fade(cv, tl / 0.25): text(cv, "È già arrivato?", W / 2, 295, 118, CREMA)
        with fade(cv, (tl - 1.7) / 0.25): text(cv, "Alza il bonifico oggi.", W / 2, 412, 84, GOLD)
        bonifico(cv, W / 2, 605, _smooth(_clamp((tl - 2.0) / 0.5)), oggi=True)
        figs(cv, t)
    elif sc == 5:                                  # passo 3, GODITI
        step_head(cv, 3, "GODITI", "il resto, senza sensi di colpa", tl)
        with fade(cv, (tl - 0.3) / 0.25): piatto(cv, 330, 600, 1.15)
        with fade(cv, (tl - 0.7) / 0.25): aumento_te(cv, 760, 600)
        figs(cv, t)
    elif sc == 6:                                  # risultato
        v = tl - B1[6]
        with fade(cv, tl / 0.2): text(cv, "A dicembre", W / 2, 240, 100, CREMA)
        with fade(cv, (tl - 0.4) / 0.2):
            text(cv, "Marco: sparito.", 285, 370, 60, ROSA)
        with fade(cv, (tl - 0.5) / 0.2): text(cv, "?", 285, 530, 210, ROSA)
        if v > 0:
            with fade(cv, v / 0.2): text(cv, "Sara: tutti e due.", 785, 370, 60, GOLD)
            with fade(cv, (v - 0.1) / 0.2): salvadanaio(cv, 655, 545, 1.0)
            with fade(cv, (v - 0.7) / 0.2): piatto(cv, 905, 550, 0.85)
        cloud_over(cv, marco, MX, t, SC[6] + 0.8)
        if v > 0.7: sparks_over(cv, sara, SX, t)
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
            text(cv, "con il tuo aumento al mese:", W / 2, 340, 54, CREMA, "Inter-SemiBold.otf")
            text(cv, "ti dico come dividerlo.", W / 2, 410, 54, CREMA, "Inter-SemiBold.otf")
            with fade(cv, (u - 0.4) / 0.25): chip(cv, W / 2, 530, "+ il PDF: il foglio dell'aumento", SAGE, NAVY, 38)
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
        assert y > (470 if sc in (5, 6) else 700), ("tocca i cartelli", y, t, key, sc)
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
