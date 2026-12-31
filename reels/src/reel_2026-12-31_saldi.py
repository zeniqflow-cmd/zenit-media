# Reel "Metodo Zen #22 · Saldi: Fotografa, Scrivi, Confronta" (31/12/2026, esce il 3/1/2027) - rig v3.2 (omino_rig.py).
# DA LEZIONE: MIT 14.13, Lecture 20 (Schilbach), il primo numero che vedi sposta quanto sei disposto a pagare (formazione/IDEE_REEL.md).
# Apertura v2, tipo "oggetto in movimento + frase choc": il cartellino dei saldi cade e "barrato" viene barrato davvero.
# Unico numero a schermo: 30 giorni (FAQ MIMIT sull'art. 17-bis del Codice del consumo, rilette il 31/12). Mai la data d'inizio dei saldi.
# Uso: python3 reel_2026-12-31_saldi.py OUT.mp4
#      python3 reel_2026-12-31_saldi.py --snap CARTELLA 0.5,5.0,...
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

marco = Character(MARCO, facing=1, timeline=[
    (0, "surprised", 0), (B1[0], "think"),
    (SC[1], "think", 0),
    (SC[2], "pleased", 0),
    (SC[3], "think", 0), (SC[3] + 1.5, "pleased"),
    (SC[4], "surprised", 0), (SC[4] + B1[4], "think"),
    (SC[5], "think", 0), (SC[5] + 1.6, "pleased"),
    (SC[6], "surprised", 0), (SC[6] + 0.8, "sad"),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0),
    (SC[2], "point", 0),
    (SC[3], "explain", 0),
    (SC[4], "point", 0), (SC[4] + B1[4], "explain"),
    (SC[5], "point", 0),
    (SC[6], "pleased", 0), (SC[6] + B1[6] + 0.1, "happy"),
    (SC[7], "point_up", 0), (SC[7] + B1[7], "explain")])

CTA = "Commenta ZEN con i due prezzi: ti dico quanto risparmi."
SUBS = [(SC[0], SC[0] + BEAT, "Il prezzo barrato decide per te."),
        (SC[0] + BEAT, SC[1], "Prima dei saldi, scrivi il tuo massimo."),
        (SC[1], SC[2], "Vai con la lista, o vai a vedere?"),
        (SC[2], SC[3], "Uno: fotografa oggi il prezzo pieno."),
        (SC[3], SC[4], "Due: scrivi quanto vale per te, al massimo."),
        (SC[4], SC[4] + BEAT, "Ma attenzione: di regola il barrato è il prezzo più basso degli ultimi trenta giorni."),
        (SC[4] + BEAT, SC[5], "Nella foto è più basso? Chiedi perché."),
        (SC[5], SC[6], "Tre: confronta con il tuo numero, non con lo sconto."),
        (SC[6], SC[6] + BEAT, "Marco torna con tre cose in più."),
        (SC[6] + BEAT, SC[7], "Sara prende solo quella che voleva."),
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


def metti(cv, x, y, s, f, *a, rot=0, **k):
    """disegna f(cv, 0, 0, ...) in (x, y) con scala e rotazione"""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s); f(cv, 0, 0, *a, **k); cv.restore()


def cartellino(cv, x, y, sconto=True, k=1.0):
    """cartellino generico appeso al filo, senza cifre: 'prezzo' (barrato se sconto) e la fascia SALDI. (x, y) = foro"""
    cv.drawLine(x, y, x - 34, y - 70, stroke_paint(GOLD_D, 7)); cv.drawLine(x, y, x + 26, y - 74, stroke_paint(GOLD_D, 7))
    def sagoma(dx, dy, col):
        p = skia.Path(); p.moveTo(x - 70 + dx, y - 34 + dy); p.lineTo(x + 70 + dx, y - 34 + dy); p.lineTo(x + 150 + dx, y + 40 + dy)
        p.lineTo(x + 150 + dx, y + 280 + dy); p.lineTo(x - 150 + dx, y + 280 + dy); p.lineTo(x - 150 + dx, y + 40 + dy); p.close()
        cv.drawPath(p, _paint(col))
    sagoma(6, 9, INK); sagoma(0, 0, CREMA); cv.drawCircle(x, y, 15, _paint(NAVY))
    text(cv, "prezzo", x, y + 95, 78, SLATE if sconto else NAVY)
    if sconto:
        cv.drawLine(x - 135, y + 118, x - 135 + 270 * k, y + 118 - 46 * k, stroke_paint(RED, 13))
        rrect(cv, x, y + 216, 260, 84, 16, RED); text(cv, "SALDI", x, y + 216, 62, CREMA)
    else:
        text(cv, "pieno", x, y + 205, 78, NAVY)


def foto(cv, x, y, flash=0.0, sconto=False):
    """telefono con la foto del cartellino. (x, y) = centro, 230x330"""
    rrect(cv, x + 5, y + 8, 230, 330, 32, INK); rrect(cv, x, y, 230, 330, 32, SLATE); rrect(cv, x, y - 8, 204, 284, 18, BLU)
    metti(cv, x, y - 86, 0.6, cartellino, sconto)
    cv.drawCircle(x, y + 148, 9, _paint(CREMA))
    if flash > 0: rrect(cv, x, y - 8, 204, 284, 18, (255, 255, 255, int(235 * flash)))


def nota(cv, x, y, k=1.0, w=560, h=200):
    """biglietto 'il mio massimo': la riga d'oro si scrive da sola (k 0-1), nessuna cifra"""
    rrect(cv, x + 5, y + 8, w, h, 26, INK); rrect(cv, x, y, w, h, 26, CREMA)
    text(cv, "il mio massimo", x, y - h * 0.24, w * 0.105, NAVY)
    x0 = x - w * 0.27; text(cv, "€", x0 - w * 0.09, y + h * 0.17, w * 0.15, NAVY)
    cv.drawLine(x0, y + h * 0.34, x0 + w * 0.62, y + h * 0.34, stroke_paint(CARTA, 6))
    if k > 0:
        p = skia.Path(); n = max(2, int(60 * k)); L = w * 0.6
        for i in range(n):
            q = i / 59; px, py = x0 + 8 + q * L * 0.95, y + h * 0.17 + 0.11 * h * math.sin(q * 23)
            p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
        cv.drawPath(p, stroke_paint(GOLD, 12))
        if k < 1:                                  # matita
            cv.drawLine(px, py, px + 38, py - 50, stroke_paint(SAGE_D, 18)); cv.drawCircle(px, py, 6, _paint(NAVY))


def lista(cv, x, y):
    rrect(cv, x + 5, y + 8, 300, 220, 24, INK); rrect(cv, x, y, 300, 220, 24, CREMA)
    text(cv, "la lista", x, y - 72, 48, NAVY)
    for i in range(2):
        check(cv, x - 100, y - 8 + 62 * i, 34, GOLD_D); rrect(cv, x + 30, y - 6 + 62 * i, 180, 18, 9, CARTA)


def borsa(cv, x, y, s, col):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(-34, -56); p.cubicTo(-34, -120, 34, -120, 34, -56); cv.drawPath(p, stroke_paint(CREMA, 9))
    rrect(cv, 5, 7, 150, 130, 16, INK); rrect(cv, 0, 0, 150, 130, 16, col); cv.restore()


MANDALO = "Mandalo a chi aspetta i saldi"


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #22 · SALDI", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:
        u = tl - B1[0]
        if u < 0:                                  # il cartellino cade e dondola, la parola si barra da sola
            z = 1 + 0.05 * (1 - _ease_out(_clamp(tl / 0.35)))
            cv.save(); cv.translate(W / 2, 480); cv.scale(z, z); cv.translate(-W / 2, -480)
            for s, y, c in (("Il prezzo", 245, CREMA), ("barrato", 398, CREMA), ("decide", 566, GOLD), ("per te.", 719, GOLD)): text(cv, s, W / 2, y, 176, c)
            q = _smooth(_clamp((tl - 0.05) / 0.3))
            if q > 0: cv.drawLine(215, 432, 215 + 650 * q, 432 - 40 * q, stroke_paint(RED, 13))
            cv.restore()
            g = _clamp((tl + 0.18) / 0.42); y = 885 + 65 * g * g - 26 * abs(math.sin(9 * max(0, tl - 0.24))) * math.exp(-4 * max(0, tl - 0.24))
            metti(cv, 745, y, 1.28, cartellino, True, rot=17 * math.sin(5.2 * tl - 0.9) * math.exp(-0.45 * tl))
            marco.draw(cv, MX, GY, 1.08, t); spaced(cv, "MARCO", MX, GY + 38, 30, CREMA, 0.2, "InterDisplay-Bold.otf")
        else:                                      # risposta subito, netta
            with fade(cv, u / 0.2): text(cv, "Prima dei saldi", W / 2, 245, 124, CREMA)
            with fade(cv, (u - 0.1) / 0.2): text(cv, "scrivi il tuo massimo.", W / 2, 370, 86, GOLD)
            with fade(cv, (u - 0.15) / 0.2, 16): nota(cv, W / 2, 575, _clamp((u - 0.5) / 0.9))
            figs(cv, t)
    elif sc == 1:                                  # domanda A/B a voce
        with fade(cv, tl / 0.2): text(cv, "Vai con la lista", W / 2, 225, 104, SAGE)
        with fade(cv, (tl - 0.35) / 0.2): text(cv, "o vai a vedere?", W / 2, 340, 104, GOLD)
        with fade(cv, (tl - 0.1) / 0.2): lista(cv, 300, 525)
        with fade(cv, (tl - 0.4) / 0.2): metti(cv, 770, 472, 0.64, cartellino, True, rot=5 * math.sin(4 * tl))
        with fade(cv, (tl - 0.7) / 0.25): chip(cv, W / 2, 700, MANDALO, BLU, CREMA, 36)
        figs(cv, t)
    elif sc == 2:                                  # passo 1, FOTOGRAFA
        step_head(cv, 1, "FOTOGRAFA", "oggi, il prezzo pieno", tl)
        metti(cv, 330, 500, 0.72, cartellino, False, rot=4 * math.sin(4 * tl))
        v = tl - 0.9
        with fade(cv, (tl - 0.25) / 0.2): metti(cv, 745, 600, 0.82, foto, flash=_clamp(1 - v / 0.35) if v > 0 else 0)
        figs(cv, t)
    elif sc == 3:                                  # passo 2, SCRIVI
        step_head(cv, 2, "SCRIVI", "quanto vale per te, al massimo", tl)
        with fade(cv, (tl - 0.2) / 0.2): nota(cv, W / 2, 560, _clamp((tl - 0.7) / 1.1))
        with fade(cv, (tl - 1.1) / 0.25): chip(cv, W / 2, 700, "prima di vedere lo sconto", BLU, CREMA, 34)
        figs(cv, t)
    elif sc == 4:                                  # rilancio: la regola dei 30 giorni, poi la foto come prova
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, ROSA, 0.25, "InterDisplay-Bold.otf"); v = tl - B1[4]
        if v < 0:
            with fade(cv, tl / 0.2): text(cv, "Prezzo barrato =", W / 2, 290, 96, CREMA)
            with fade(cv, (tl - 0.9) / 0.2): text(cv, "il più basso degli", W / 2, 400, 86, GOLD)
            with fade(cv, (tl - 1.8) / 0.2): text(cv, "ultimi 30 giorni", W / 2, 535, 128, GOLD)
            with fade(cv, (tl - 0.6) / 0.25): chip(cv, W / 2, 665, "di regola · fonte: Ministero delle Imprese (MIMIT)", BLU, CREMA, 32)
        else:
            with fade(cv, v / 0.2): text(cv, "In foto è più basso?", W / 2, 290, 96, CREMA)
            with fade(cv, (v - 0.8) / 0.2): text(cv, "Chiedi perché.", W / 2, 400, 92, GOLD)
            with fade(cv, (v - 0.1) / 0.2):
                metti(cv, 300, 595, 0.82, foto); text(cv, "?", W / 2, 600, 190, ROSA); metti(cv, 780, 510, 0.76, cartellino, True)
        figs(cv, t)
    elif sc == 5:                                  # passo 3, CONFRONTA
        step_head(cv, 3, "CONFRONTA", "con il tuo numero, non con lo sconto", tl)
        with fade(cv, (tl - 0.3) / 0.2): nota(cv, 330, 580, 1.0, 460, 180)
        with fade(cv, (tl - 0.6) / 0.2): metti(cv, 800, 522, 0.7, cartellino, True)
        if tl > 1.0:
            with fade(cv, (tl - 1.0) / 0.2): check(cv, 530, 510, 74, SAGE)
        if tl > 1.7:
            with fade(cv, (tl - 1.7) / 0.2):
                for d in (-1, 1): cv.drawLine(945 - 30, 530 - 30 * d, 945 + 30, 530 + 30 * d, stroke_paint(ROSA, 15))
        figs(cv, t)
    elif sc == 6:                                  # risultato
        v = tl - B1[6]
        with fade(cv, tl / 0.2): text(cv, "Dopo i saldi", W / 2, 240, 104, CREMA)
        with fade(cv, (tl - 0.3) / 0.2): text(cv, "Marco: cose in più.", 285, 365, 50, ROSA)
        for i, (x, c) in enumerate(((150, RED), (290, BLU), (430, SAGE_D))):
            with fade(cv, (tl - 0.4 - 0.18 * i) / 0.18, -30): borsa(cv, x, 520, 0.82, c)
        if v > 0:
            with fade(cv, v / 0.2): text(cv, "Sara: quella giusta.", 790, 365, 50, GOLD)
            with fade(cv, (v - 0.1) / 0.2, -30): borsa(cv, 790, 530, 1.1, GOLD); check(cv, 790, 530, 70, NAVY)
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
            text(cv, "con prezzo pieno e prezzo scontato:", W / 2, 340, 54, CREMA, "Inter-SemiBold.otf")
            text(cv, "ti dico quanto risparmi.", W / 2, 410, 54, CREMA, "Inter-SemiBold.otf")
            with fade(cv, (u - 0.4) / 0.25): chip(cv, W / 2, 530, "+ il PDF: la lista dei saldi", SAGE, NAVY, 38)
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
