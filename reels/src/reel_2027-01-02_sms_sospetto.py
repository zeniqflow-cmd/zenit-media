# Reel "Metodo Zen #24 · SMS sospetto: Fermati, Chiedi, Chiama" (2/1/2027, esce il 5/1/2027) - rig v3.2 (omino_rig.py).
# Pilastro AI, parte 1 di 2 (calendario dello Stratega 1/1). Apertura v2, tipo "oggetto in movimento": il telefono vibra, Marco sta per toccare.
# SMS inventato, nessuna banca nominata. Regola dalla Polizia Postale (24/10/2025): la banca non chiede dati per SMS, e-mail o telefono.
# La domanda fatta all'AI e' stata provata davvero (2/1/2027). Nessun importo a schermo.
# Uso: python3 reel_2027-01-02_sms_sospetto.py OUT.mp4
#      python3 reel_2027-01-02_sms_sospetto.py --snap CARTELLA 0.5,5.0,...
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
    (0, "press_button", 0), (B1[0], "surprised"),
    (SC[1], "think", 0),
    (SC[2], "surprised", 0), (SC[2] + 1.2, "pleased"),
    (SC[3], "think", 0), (SC[3] + B1[3], "explain"),
    (SC[4], "surprised", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "explain", 0),
    (SC[6], "happy", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "surprised", 0), (B1[0], "explain"),
    (SC[1], "explain", 0),
    (SC[2], "point", 0),
    (SC[3], "explain", 0),
    (SC[4], "think", 0), (SC[4] + B1[4], "point"),
    (SC[5], "explain", 0),
    (SC[6], "happy", 0),
    (SC[7], "point_up", 0), (SC[7] + B1[7], "explain")])

GANCIO = "SMS sospetto? Fallo leggere all'AI prima di cliccare."
CHIEDI = "Due: chiedi all'AI quali segnali di truffa vede."
SBAGLIA = "Ma attenzione: l'AI può sbagliare."
CTA = "Commenta ZEN con la parola che ti mette fretta."
SUBS = [(SC[0], SC[0] + BEAT, GANCIO),
        (SC[0] + BEAT, SC[1], "I dati della banca non si danno mai."),
        (SC[1], SC[2], "Tu cancelli, o chiami la banca?"),
        (SC[2], SC[3], "Uno: fermati, e non rispondere."),
        (SC[3], SC[3] + BEAT, CHIEDI),
        (SC[3] + BEAT, SC[4], "Copia solo il testo, mai nomi o codici."),
        (SC[4], SC[4] + BEAT, SBAGLIA),
        (SC[4] + BEAT, SC[5], "L'ultima parola è della banca."),
        (SC[5], SC[6], "Tre: chiama il numero sulla carta o nell'app."),
        (SC[6], SC[7], "Era falso: i soldi di Marco sono salvi."),
        (SC[7], SC[7] + BEAT, "Segui: la parte due è per chi ci è cascato."),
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
ROSA = (222, 140, 122)


def chip(cv, x, y, s, col, fg, size=32):
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    rrect(cv, x, y, w, size + 28, (size + 28) / 2, col); text(cv, s, x, y, size, fg, "Inter-SemiBold.otf")


def metti(cv, x, y, s, f, *a, rot=0, **k):
    """disegna f(cv, 0, 0, ...) in (x, y) con scala e rotazione"""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s); f(cv, 0, 0, *a, **k); cv.restore()


def timbro(cv, x, y, s, k, col=GOLD, rot=-9, size=92):
    """timbro pieno che cade sul messaggio"""
    if k <= 0: return
    a = _clamp(k); z = 1 + 0.35 * (1 - _ease_out(a)); f = font("InterDisplay-Bold.otf", size); w = f.measureText(s) + 70
    cv.saveLayerAlpha(None, int(255 * a)); cv.translate(x, y); cv.rotate(rot); cv.scale(z, z)
    rrect(cv, 4, 7, w, size * 1.45, 20, INK); rrect(cv, 0, 0, w, size * 1.45, 20, col); rrect(cv, 0, 0, w - 18, size * 1.45 - 18, 14, NAVY, stroke=4)
    text(cv, s, 0, 0, size, NAVY); cv.restore()


def cellulare(cv, x, y):
    """telefono con l'SMS inventato (nessuna banca). (x, y) = centro, 330x480"""
    rrect(cv, x + 6, y + 9, 330, 480, 44, INK); rrect(cv, x, y, 330, 480, 44, SLATE); rrect(cv, x, y, 302, 448, 32, PANEL)
    rrect(cv, x, y - 205, 84, 14, 7, SLATE); text(cv, "Messaggi", x, y - 162, 30, GREY, "Inter-SemiBold.otf")
    rrect(cv, x, y - 32, 278, 200, 26, CREMA)
    text(cv, "Conto", x, y - 92, 46, NAVY); text(cv, "bloccato.", x, y - 42, 46, NAVY); text(cv, "Clicca subito!", x, y + 22, 38, RED)
    rrect(cv, x, y + 145, 240, 76, 38, ROSA); text(cv, "apri il link", x, y + 145, 36, NAVY, "Inter-SemiBold.otf")


def sms(cv, x, y, segni=(0, 0, 0), a=1.0):
    """il messaggio in grande; segni = sottolineature rosse che si accendono"""
    w, h = 760, 190
    rrect(cv, x + 6, y + 9, w, h, 34, INK); rrect(cv, x, y, w, h, 34, CREMA)
    p = skia.Path()
    if not any(segni): p.moveTo(x - 300, y + h / 2 - 4); p.lineTo(x - 230, y + h / 2 - 4); p.lineTo(x - 320, y + h / 2 + 42); p.close(); cv.drawPath(p, _paint(CREMA))
    text(cv, "Conto bloccato. Clicca", x, y - 38, 54, NAVY); text(cv, "subito e inserisci i dati.", x, y + 38, 54, NAVY)
    f = font("InterDisplay-Bold.otf", 54); r1, r2 = "Conto bloccato. Clicca", "subito e inserisci i dati."
    for k, riga, pre, par, yy in zip(segni, (r1, r2, r2), ("Conto ", "", "subito e "), ("bloccato", "subito", "inserisci i dati"), (y - 8, y + 68, y + 68)):
        if k > 0:
            x0 = x - f.measureText(riga) / 2 + f.measureText(pre); ww = f.measureText(par)
            cv.drawLine(x0, yy, x0 + ww * _clamp(k), yy, stroke_paint(RED, 8))


def croce(cv, x, y, s, col):
    for d in (-1, 1): cv.drawLine(x - s, y - d * s, x + s, y + d * s, stroke_paint(col, 9))


def banca(cv, x, y, s=1.0):
    """edificio generico"""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(-190, -50); p.lineTo(0, -140); p.lineTo(190, -50); p.close(); cv.drawPath(p, _paint(GOLD))
    for i in range(4): rrect(cv, -129 + 86 * i, 22, 40, 120, 6, CREMA)
    rrect(cv, 0, 98, 360, 30, 6, GOLD); text(cv, "€", 0, -84, 46, NAVY); cv.restore()


def cornetta(cv, x, y, s, col):
    cv.save(); cv.translate(x, y); cv.rotate(-45); cv.scale(s, s)
    cv.drawArc(skia.Rect.MakeLTRB(-50, -42, 50, 58), 200, 140, False, stroke_paint(col, 24))
    for d in (-1, 1): rrect(cv, 48 * d, 4, 40, 34, 10, col)
    cv.restore()


def carta(cv, x, y):
    """retro di una carta generica: il numero da chiamare, senza cifre"""
    rrect(cv, x + 5, y + 8, 400, 240, 26, INK); rrect(cv, x, y, 400, 240, 26, BLU); cv.drawRect(skia.Rect.MakeXYWH(x - 200, y - 88, 400, 46), _paint(INK))
    cornetta(cv, x - 130, y + 42, 0.62, GOLD); text(cv, "assistenza", x + 46, y + 20, 42, CREMA, "Inter-SemiBold.otf"); rrect(cv, x + 46, y + 68, 210, 14, 7, GOLD)


def app(cv, x, y):
    rrect(cv, x + 5, y + 8, 250, 270, 36, INK); rrect(cv, x, y, 250, 270, 36, SLATE); rrect(cv, x, y, 226, 246, 26, PANEL)
    text(cv, "app ufficiale", x, y - 82, 32, CREMA, "Inter-SemiBold.otf"); cv.drawCircle(x, y + 24, 62, _paint(SAGE)); cornetta(cv, x, y + 24, 0.62, NAVY)


MANDALO = "Mandalo a chi clicca sempre su tutto"
FX, FS = (215, 830), 1.02                            # scena 0: telefono al centro, Marco e Sara ai lati


def scena0(cv, t, tl):
    for ch, x, n in ((marco, FX[0], "MARCO"), (sara, FX[1], "SARA")):
        ch.draw(cv, x, GY, FS, t); spaced(cv, n, x, GY + 38, 30, CREMA, 0.2, "InterDisplay-Bold.otf")


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #24 · SMS SOSPETTO · PARTE 1 DI 2", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:
        u = tl - B1[0]; scena0(cv, t, tl)
        if u < 0:                                  # il telefono vibra, il dito di Marco sta per toccare
            z = 1 + 0.05 * (1 - _ease_out(_clamp(tl / 0.35)))
            cv.save(); cv.translate(W / 2, 480); cv.scale(z, z); cv.translate(-W / 2, -480)
            for s, y, c in (("SMS sospetto?", 235, CREMA), ("Fallo leggere", 375, GOLD), ("all'AI prima", 515, GOLD), ("di cliccare.", 655, CREMA)): text(cv, s.replace("'", "’"), W / 2, y, 140, c)
            cv.restore()
            metti(cv, 525 + 7 * math.sin(48 * tl), 1090 + 5 * math.sin(7 * tl), 0.98, cellulare, rot=3 * math.sin(41 * tl))
        else:                                      # risposta subito, netta
            with fade(cv, u / 0.2): text(cv, "I dati della banca", W / 2, 270, 112, CREMA)
            with fade(cv, (u - 0.5) / 0.2): text(cv, "non si danno mai.", W / 2, 400, 112, GOLD)
            with fade(cv, (u - 0.7) / 0.2): text(cv, "Né per SMS, né per e-mail, né al telefono.", W / 2, 520, 44, CREMA, "Inter-SemiBold.otf"); text(cv, "Fonte: Polizia Postale", W / 2, 590, 30, GREY, "Inter-Medium.otf")
            metti(cv, 525, 1090, 0.98, cellulare); timbro(cv, 525, 1080, "FERMO", u / 0.2, size=84)
    elif sc == 1:                                  # domanda A/B a voce, resta aperta
        for x, s, l, c, q in ((290, "Cancelli", "A", SAGE, 0), (790, "o chiami?", "B", GOLD, 0.35)):
            with fade(cv, (tl - q) / 0.2):
                text(cv, s, x, 250, 100, c); rrect(cv, x + 5, 448, 360, 250, 34, INK); rrect(cv, x, 440, 360, 250, 34, c); text(cv, l, x, 440, 190, NAVY)
        with fade(cv, (tl - 0.6) / 0.25): chip(cv, W / 2, 660, MANDALO, BLU, CREMA, 38)
        figs(cv, t)
    elif sc == 2:                                  # passo 1, FERMATI
        step_head(cv, 1, "FERMATI", "e non rispondere", tl)
        with fade(cv, (tl - 0.1) / 0.2): sms(cv, W / 2, 595)
        timbro(cv, W / 2, 600, "FERMO", (tl - 0.9) / 0.2, size=100)
        figs(cv, t)
    elif sc == 3:                                  # passo 2, CHIEDI: i segnali si accendono, poi cosa non copiare
        v = tl - B1[3]
        if v < 0:
            step_head(cv, 2, "CHIEDI", "“Quali segnali di truffa vedi?”", tl)
            sms(cv, W / 2, 560, [(tl - 0.7 - 0.35 * i) / 0.25 for i in range(3)])
            for i, (s, x) in enumerate((("minaccia", 250), ("fretta", 540), ("chiede dati", 840))):
                with fade(cv, (tl - 0.8 - 0.35 * i) / 0.2): chip(cv, x, 700, s, ROSA, NAVY, 38)
        else:
            spaced(cv, "PASSO 2", W / 2, 215, 30, SAGE, 0.3)
            with fade(cv, v / 0.2): text(cv, "Copia solo", W / 2, 310, 116, CREMA); text(cv, "il testo.", W / 2, 435, 116, GOLD)
            for i, (s, x) in enumerate((("link", 220), ("nomi", 540), ("codici", 860))):
                with fade(cv, (v - 0.4 - 0.25 * i) / 0.2): rrect(cv, x, 625, 290, 150, 28, PANEL); rrect(cv, x, 625, 290, 150, 28, ROSA, stroke=5); croce(cv, x - 92, 625, 24, ROSA); text(cv, s, x + 36, 625, 50, CREMA)
        figs(cv, t)
    elif sc == 4:                                  # rilancio: l'AI non decide
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, ROSA, 0.25, "InterDisplay-Bold.otf"); v = tl - B1[4]
        if v < 0:
            with fade(cv, tl / 0.2): text(cv, "L’AI può", W / 2, 310, 124, CREMA)
            with fade(cv, (tl - 0.4) / 0.2): text(cv, "sbagliare.", W / 2, 440, 124, ROSA)
            with fade(cv, (tl - 0.2) / 0.2): rrect(cv, W / 2, 625, 210, 170, 40, SAGE); text(cv, "AI ?", W / 2, 625, 84, NAVY)
        else:
            with fade(cv, v / 0.2): text(cv, "L’ultima parola", W / 2, 300, 112, CREMA)
            with fade(cv, (v - 0.35) / 0.2): text(cv, "è della banca.", W / 2, 420, 112, GOLD)
            with fade(cv, (v - 0.1) / 0.2, 16): banca(cv, W / 2, 640, 0.92)
        figs(cv, t)
    elif sc == 5:                                  # passo 3, CHIAMA
        step_head(cv, 3, "CHIAMA", "il numero sulla carta o nell’app", tl)
        with fade(cv, (tl - 0.5) / 0.2): metti(cv, 350, 565, 0.82, carta)
        with fade(cv, (tl - 1.0) / 0.2): metti(cv, 770, 568, 0.82, app)
        with fade(cv, (tl - 1.4) / 0.25): chip(cv, W / 2, 705, "mai il numero dell’SMS", ROSA, NAVY, 38)
        figs(cv, t)
    elif sc == 6:                                  # risultato e risposta alla domanda A/B
        with fade(cv, tl / 0.2): text(cv, "Era falso.", W / 2, 235, 120, CREMA)
        with fade(cv, (tl - 0.6) / 0.2): text(cv, "I soldi sono salvi.", W / 2, 360, 108, GOLD)
        with fade(cv, (tl - 0.9) / 0.2): chip(cv, W / 2, 475, "Cancelli o chiami? Chiama, e tieni l’SMS.", SAGE, NAVY, 38)
        if tl > 0.5: sparks_over(cv, sara, SX, t); sparks_over(cv, marco, MX, t)
        figs(cv, t)
    else:                                          # motivo per seguire, poi CTA personale
        u = tl - B1[7]
        if u < 0:
            spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
            with fade(cv, tl / 0.2): text(cv, "Parte 2:", W / 2, 320, 112, CREMA)
            with fade(cv, (tl - 0.15) / 0.2): text(cv, "truffa subita?", W / 2, 445, 112, GOLD)
            with fade(cv, (tl - 0.3) / 0.2): chip(cv, W / 2, 600, "cosa fare nelle prime ore", SAGE, NAVY, 42)
        else:
            with fade(cv, u / 0.2): text(cv, "Commenta ZEN", W / 2, 225, 124, GOLD)
            text(cv, "con la parola che ti mette fretta:", W / 2, 340, 54, CREMA, "Inter-SemiBold.otf")
            text(cv, "ti spiego che segnale è.", W / 2, 410, 54, CREMA, "Inter-SemiBold.otf")
            with fade(cv, (u - 0.4) / 0.25): chip(cv, W / 2, 530, "+ il PDF: la scheda anti-truffa", SAGE, NAVY, 38)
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
        if t < SC[1]: continue                     # scena 0: figure piu' piccole, controllata sui fotogrammi
        for ch, x in ((marco, MX), (sara, SX)):
            j = ch.joints(t, x, GY, SCALE)
            for key in ("tipL", "tipR"):
                px, py = j[key]
                if py > 1000: assert px < 960, (t, key, px, py)
                assert 20 < px < 1060, (t, key, px, py)
                top.append((py, t, key, sc))
            top.append((j["head_top"][1] - 14 * SCALE, t, "head", sc))
    for y, t, key, sc in top:
        assert y > (530 if sc == 6 else 700), ("tocca i cartelli", y, t, key, sc)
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
