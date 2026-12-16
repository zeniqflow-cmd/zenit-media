# Reel "Metodo Zen #6 · Compra ora, paghi dopo: Lista, Tetto, Attesa" (16/12/2026, esce il 17/12) - rig v3.2 (omino_rig.py).
# Nato da una lezione (REGOLE_ZENITH "Formazione nei Reel"): idea "Compra ora, paghi dopo: il tetto in 3 passi" di
# formazione/IDEE_REEL.md, Lecture 6 Time Preferences (Applications) II, Frank Schilbach, MIT 14.13 (2020).
# Marco paga a rate anche i regali di Natale; Sara gli mostra il metodo: lista delle rate, un tetto mensile, 24 ore di attesa.
# Numeri a schermo: "3 famiglie su 10" (Banca d'Italia, Note di stabilita' finanziaria n. 50, 24/3/2026: BNPL dal 4% dei
# nuclei familiari nel 2022 al 30% nel 2025, verificato il 16/12/2026) e "24 ore". Nessun titolo, fondo o societa' nominati.
# Uso: python3 reel_2026-12-16_compra_ora_paghi_dopo.py OUT.mp4
#      python3 reel_2026-12-16_compra_ora_paghi_dopo.py --snap CARTELLA 1.0,5.0,...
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


def step_head(cv, n, verb, sub, tl, extra="", label="PASSO "):
    """cartello grande del passo: PASSO n, verbo-nome in grande, sottotitolo oro"""
    k = pop(tl, 0.3) * (1 + impact(tl - 0.3, 0.05, rise=0.05, decay=7, freq=12))
    spaced(cv, label + str(n) + extra, W / 2, 215, 30, SAGE, 0.3)
    text(cv, verb, W / 2, 315, max(1, 120 * k), CREMA)
    if tl > 0.35: text(cv, sub, W / 2, 420, 50 * pop(tl - 0.35, 0.3), GOLD, "Inter-SemiBold.otf")


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
SCALE = 1.25
MX, SX = 290, 760
omino_rig.JUMP_HEIGHT = 70

marco = Character(MARCO, facing=1, timeline=[
    (0, "think"), (B1[0], "sad"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "think", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + 1.0, "sad"),
    (SC[4], "think", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "pleased", 0),
    (SC[6], "idle", 0), (SC[6] + 0.3, "happy_jump"), (SC[6] + 0.3 + 1.2, "happy"),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (B1[0], "explain"),
    (SC[1], "point_up", 0), (SC[1] + B1[1], "explain"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "point"),
    (SC[3], "point_up", 0),
    (SC[4], "point_up", 0), (SC[4] + B1[4], "explain"),
    (SC[5], "point_up", 0),
    (SC[6], "pleased", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Paghi a rate anche i regali?"),
        (SC[0] + BEAT, SC[1], "Mettici un tetto, in tre passi."),
        (SC[1], SC[1] + BEAT, "Uno: scrivi tutte le rate attive."),
        (SC[1] + BEAT, SC[2], "Il paga dopo lo usano 3 famiglie su 10."),
        (SC[2], SC[2] + BEAT, "Due: un tetto al mese per tutte."),
        (SC[2] + BEAT, SC[3], "Deciso a mente fredda, non alla cassa."),
        (SC[3], SC[4], "Ma attenzione: una rata tira l'altra."),
        (SC[4], SC[4] + BEAT, "Tre: nuova rata solo se ci sta nel tetto."),
        (SC[4] + BEAT, SC[5], "Se non ci sta, aspetti 24 ore."),
        (SC[5], SC[6], "Lista, tetto, attesa: le rate le decidi tu."),
        (SC[6], SC[7], "E a gennaio lo stipendio resta tuo."),
        (SC[7], SC[8], "Commenta ZEN e ti mando la lista.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Il paga dopo lo usano 3 famiglie su 10.": "Il paga dopo lo usano tre famiglie su dieci.",
          "Se non ci sta, aspetti 24 ore.": "Se non ci sta, aspetti ventiquattro ore.",
          "Commenta ZEN e ti mando la lista.": "Commenta zen e ti mando la lista."}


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


def phone(cv, x, y, tl, s=1.0, label="PAGA DOPO", glow=0.0):
    """telefono con il pulsante del compra ora, paghi dopo"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 230, 400, 36, INK)
    rrect(cv, 0, 0, 200, 360, 24, PANEL)
    rrect(cv, 0, -80, 140, 110, 16, (214, 206, 190))
    p = skia.Path(); p.moveTo(-40, -60); p.lineTo(0, -110); p.lineTo(40, -60); p.close()
    cv.drawPath(p, _paint(SAGE_D))
    rrect(cv, -30, 40, 110, 14, 7, SLATE); rrect(cv, -50, 70, 70, 14, 7, SLATE)
    if glow > 0: rrect(cv, 0, 140, 190 + 20 * glow, 80 + 20 * glow, 40, GOLD, stroke=5)
    rrect(cv, 0, 140, 170, 62, 31, GOLD); text(cv, label, 0, 140, 26, NAVY)
    cv.restore()


def gift(cv, x, y, k, col=GOLD, rib=CREMA, w=120):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, w, w * 0.8, 10, col)
    cv.drawRect(skia.Rect.MakeXYWH(-9, -w * 0.4, 18, w * 0.8), _paint(rib))
    rrect(cv, 0, -w * 0.4 - 6, w + 16, 22, 8, shade_c(col))
    cv.drawCircle(-16, -w * 0.4 - 22, 14, stroke_paint(rib, 8)); cv.drawCircle(16, -w * 0.4 - 22, 14, stroke_paint(rib, 8))
    cv.restore()


def shade_c(c, k=0.82): return tuple(int(v * k) for v in c)


def note_list(cv, x, y, tl, items, s=1.0):
    """nota del telefono con l'elenco delle rate attive"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 380, 90 + 70 * len(items), 26, CREMA)
    text(cv, "RATE ATTIVE", 0, -35 * len(items) - 5, 30, NAVY)
    for i, s_ in enumerate(items):
        ti = tl - 0.4 - 0.3 * i
        if ti <= 0: continue
        yy = -35 * len(items) + 60 + 70 * i
        text(cv, s_, -150, yy, 34 * pop(ti, 0.25), NAVY, "Inter-SemiBold.otf", "l")
        check(cv, 140, yy, 34 * pop(ti - 0.15, 0.25), SAGE_D)
    cv.restore()


def cap_bar(cv, x, y, tl, segs, cap=0.75, s=1.0, extra=None, extra_k=0.0):
    """barra orizzontale delle rate del mese con la linea oro del tetto"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    L = 620
    rrect(cv, 0, 0, L + 20, 110, 24, PANEL)
    x0 = -L / 2; cols = [SAGE, SAGE_D, SAGE]
    for i, w in enumerate(segs):
        a = _smooth(_clamp((tl - 0.3 - 0.25 * i) / 0.35))
        if a <= 0: break
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, -35, L * w * a, 70), 12, 12), _paint(cols[i % 3]))
        x0 += L * w * a
    if extra is not None and extra_k > 0:
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 + 4, -35, L * extra * extra_k, 70), 12, 12),
                     _paint(RED if x0 + L * extra > -L / 2 + L * cap else GOLD))
    cx = -L / 2 + L * cap
    cv.drawLine(cx, -70, cx, 70, stroke_paint(GOLD, 9))
    text(cv, "TETTO", cx, -92, 30, GOLD)
    cv.restore()


def clock(cv, x, y, k, tl=0.0):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    cv.drawCircle(0, 0, 80, _paint(CREMA)); cv.drawCircle(0, 0, 80, stroke_paint(GOLD, 10))
    a = tl * 3.0
    cv.drawLine(0, 0, 0, -50, stroke_paint(NAVY, 9))
    cv.drawLine(0, 0, 45 * math.sin(a), -45 * math.cos(a), stroke_paint(NAVY, 7))
    cv.drawCircle(0, 0, 9, _paint(NAVY))
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #6 · COMPRA ORA, PAGHI DOPO", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: Marco tra regali e pulsante "paga dopo"
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        text(cv, "Paghi a rate", W / 2, 300, max(1, 96 * a), GOLD)
        text(cv, "anche i regali?", W / 2, 405, max(1, 96 * a), CREMA)
        if tl > B1[sc]:
            tag(cv, W / 2, 205, "3 PASSI · IL TERZO LO SALTANO TUTTI", True, GOLD, int(26 * pop(tl - B1[sc], 0.3)) + 1)
        for i, (gx, gc) in enumerate([(210, GOLD), (330, SAGE), (270, (184, 104, 90))]):
            gift(cv, gx, 650 - (60 if i == 2 else 0), pop(tl + 0.4 - 0.1 * i, 0.3) * 0.8, gc)
        phone(cv, 790, 610, tl + 0.35, 0.55, glow=0.5 + 0.5 * math.sin(t * 6))
        figs(cv, t)
    elif sc == 1:                                  # passo 1: la lista
        step_head(cv, 1, "LISTA", "tutte le rate in una nota", tl)
        note_list(cv, 330, 640, tl - 0.2, ["Scarpe", "Telefono", "Regali"], 0.62)
        if tl > B1[sc]:
            a = pop(tl - B1[sc], 0.3)
            text(cv, "3 famiglie", 790, 590, 52 * a, GOLD)
            text(cv, "su 10", 790, 655, 52 * a, GOLD)
            text(cv, "usano il paga dopo", 790, 720, 30 * a, CREMA, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 2:                                  # passo 2: il tetto
        step_head(cv, 2, "TETTO", "uno solo, per tutte le rate", tl)
        cap_bar(cv, W / 2, 620, tl - 0.2, [0.25, 0.2, 0.2], 0.75, 0.95)
        if tl > B1[sc]:
            chip(cv, W / 2, 735, "deciso a mente fredda", SAGE, NAVY, k=pop(tl - B1[sc], 0.3), size=30)
        figs(cv, t)
    elif sc == 3:                                  # rilancio
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "\"Solo questa volta\"", W / 2, 300, 80 * k, CREMA)
        if tl > 0.35: text(cv, "non è mai una volta.", W / 2, 395, 70 * pop(tl - 0.35, 0.3), GOLD)
        for i in range(4):
            ti = tl - 0.5 - 0.25 * i
            if ti > 0: phone(cv, 240 + 200 * i, 610, ti, 0.38)
        figs(cv, t)
        if tl > 1.0: cloud_over(cv, marco, MX, t, SC[3] + 1.0)
    elif sc == 4:                                  # passo 3: attesa -> chiude il ciclo
        step_head(cv, 3, "ATTESA", "nuova rata solo se ci sta", tl, " · QUELLO SALTATO")
        ek = _smooth(_clamp((tl - 0.6) / 0.5))
        cap_bar(cv, 430, 610, 2.0, [0.25, 0.2, 0.2], 0.75, 0.62, extra=0.22, extra_k=ek)
        if tl > B1[sc]:
            a = pop(tl - B1[sc], 0.3)
            clock(cv, 860, 600, a * 0.75, tl)
            text(cv, "24 ore", 860, 700, 40 * a, GOLD)
        figs(cv, t)
    elif sc == 5:                                  # riepilogo
        spaced(cv, "IL METODO IN 3 PASSI", W / 2, 215, 30, SAGE, 0.3)
        rows = [("1", "Lista", "tutte le rate attive"), ("2", "Tetto", "uno al mese per tutte"), ("3", "Attesa", "fuori tetto? aspetti")]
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
        text(cv, "A gennaio lo stipendio", W / 2, 300, 72 * a, CREMA)
        text(cv, "resta tuo.", W / 2, 395, 84 * a, GOLD)
        if tl > 0.9: sparks_over(cv, marco, MX, t)
        figs(cv, t)
    else:                                          # CTA
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 240, 90 * a, GOLD)
        rrect(cv, W / 2, 400, 900, 130, 50, GOLD, stroke=5)
        text(cv, "PDF gratis: la lista delle rate", W / 2, 375, 38, CREMA, "Inter-SemiBold.otf")
        text(cv, "e il tuo tetto in 3 passi", W / 2, 430, 38, CREMA, "Inter-SemiBold.otf")
        text(cv, "Segui per il prossimo metodo", W / 2, 560, 32, GREY, "Inter-SemiBold.otf")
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
