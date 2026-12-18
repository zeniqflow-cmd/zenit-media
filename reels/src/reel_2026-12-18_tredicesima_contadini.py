# Reel "Metodo Zen #8 · La tredicesima: Decidi, Sposta, Goditi" (18/12/2026, esce il 20/12) - rig v3.2 (omino_rig.py).
# DA LEZIONE (formazione/IDEE_REEL.md, "Risparmia quando arrivano i soldi (il trucco del raccolto)"), calendario dello Stratega 17/12.
# Lezione: MIT 14.13 Lecture 6 "Time Preferences (Applications) II", Frank Schilbach: Duflo, Kremer e Robinson (2011), Kenya:
# uno sconto piccolo e a tempo al raccolto, quando i contadini hanno i soldi, funziona molto piu' di uno sconto grande alla
# semina, quando i soldi sono finiti (trascrizione letta il 18/12/2026 via Apify). Detta come analogia, nessun dato.
# Marco lascia la tredicesima sul conto e gli sparisce; Sara decide la quota prima, la sposta il giorno stesso, spende sereno il resto.
# Numeri a schermo: nessuno oltre a "#8". Nessun titolo, fondo, banca o societa'.
# Uso: python3 reel_2026-12-18_tredicesima_contadini.py OUT.mp4
#      python3 reel_2026-12-18_tredicesima_contadini.py --snap CARTELLA 0.5,5.0,...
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
MX, SX = 290, 760
omino_rig.JUMP_HEIGHT = 70

marco = Character(MARCO, facing=1, timeline=[
    (0, "surprised"), (0.9, "sad"), (B1[0], "sad"),
    (SC[1], "think", 0), (SC[1] + B1[1], "pleased"),
    (SC[2], "pleased", 0),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + B1[3], "sad"),
    (SC[4], "think", 0),
    (SC[5], "pleased", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (B1[0], "explain"),
    (SC[1], "pleased", 0), (SC[1] + B1[1], "count_coins"),
    (SC[2], "press_button", 0),
    (SC[3], "explain", 0), (SC[3] + B1[3], "point"),
    (SC[4], "pleased", 0),
    (SC[5], "idle", 0), (SC[5] + 0.3, "happy_jump"), (SC[5] + 0.3 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "La tredicesima sparisce? Fai come i contadini."),
        (SC[0] + BEAT, SC[1], "La regola: decidi prima, sposti subito."),
        (SC[1], SC[1] + BEAT, "Uno: decidi la quota prima che arrivi."),
        (SC[1] + BEAT, SC[2], "Scrivila oggi, a mente fredda."),
        (SC[2], SC[3], "Due: spostala il giorno stesso, su un conto a parte."),
        (SC[3], SC[3] + BEAT, "Ma attenzione: i contadini del Kenya lo sanno."),
        (SC[3] + BEAT, SC[4], "Al raccolto hanno i soldi, alla semina non più."),
        (SC[4], SC[5], "Tre: il resto lo spendi sereno."),
        (SC[5], SC[6], "Così a gennaio ce l'hai ancora."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo in tre passi."),
        (SC[7], SC[8], "Commenta ZEN con la tua tredicesima: ti mando il piano.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Commenta ZEN con la tua tredicesima: ti mando il piano.": "Commenta zen con la tua tredicesima: ti mando il piano."}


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


def busta13(cv, x, y, k, label="TREDICESIMA", col=GOLD, fg=NAVY):
    """busta della tredicesima: rettangolo oro con l'etichetta, nessuna cifra"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 6, 8, 360, 200, 22, INK)
    rrect(cv, 0, 0, 360, 200, 22, col)
    p = skia.Path(); p.moveTo(-180, -100); p.lineTo(0, 10); p.lineTo(180, -100)
    cv.drawPath(p, stroke_paint(fg, 5))
    text(cv, label, 0, 55, 34, fg)
    cv.restore()


def conto(cv, x, y, k, label, col, fg, hi=0.0):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    if hi > 0: rrect(cv, 0, 0, 300 + 20 * hi, 170 + 20 * hi, 30, GOLD, stroke=6)
    rrect(cv, 0, 0, 280, 150, 26, col)
    spaced(cv, "CONTO", 0, -30, 22, fg, 0.25, "Inter-SemiBold.otf")
    text(cv, label, 0, 22, 40, fg)
    cv.restore()


def coin(cv, x, y, r=34):
    cv.drawCircle(x, y, r, _paint(GOLD)); cv.drawCircle(x, y, r * 0.72, _paint(GOLD_D, stroke=4))
    text(cv, "€", x, y, r * 1.0, NAVY)


def nota(cv, x, y, k, tl):
    """foglietto: 'Da parte: ____' scritto prima che arrivi"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k); cv.rotate(-4)
    rrect(cv, 6, 8, 330, 230, 18, INK); rrect(cv, 0, 0, 330, 230, 18, CREMA)
    text(cv, "PRIMA CHE ARRIVI", 0, -72, 24, SLATE, "Inter-SemiBold.otf")
    text(cv, "Da parte:", -40, -10, 40, NAVY)
    w = 150 * _ease_out(_clamp((tl - 0.3) / 0.6))
    if w > 2: cv.drawLine(-120, 50, -120 + 2 * w, 50, stroke_paint(GOLD_D, 6))
    if tl > 1.0: check(cv, 110, -10, 40 * pop(tl - 1.0, 0.25), SAGE_D)
    cv.restore()


def spiga(cv, x, y, s, col):
    """spiga stilizzata (raccolto)"""
    cv.drawLine(x, y + 90 * s, x, y - 60 * s, stroke_paint(col, 6 * s))
    for i in range(4):
        yy = y - 40 * s + 28 * s * i
        for d in (-1, 1):
            cv.save(); cv.translate(x + d * 16 * s, yy); cv.rotate(d * 30)
            cv.drawOval(skia.Rect.MakeXYWH(-10 * s, -20 * s, 20 * s, 40 * s), _paint(col)); cv.restore()
    cv.drawOval(skia.Rect.MakeXYWH(x - 10 * s, y - 92 * s, 20 * s, 40 * s), _paint(col))


def germoglio(cv, x, y, s, col):
    """terra e germoglio (semina)"""
    rrect(cv, x, y + 70 * s, 170 * s, 36 * s, 18 * s, (120, 96, 72))
    cv.drawLine(x, y + 55 * s, x, y - 5 * s, stroke_paint(col, 6 * s))
    for d in (-1, 1):
        cv.save(); cv.translate(x + d * 22 * s, y + 5 * s); cv.rotate(d * 50)
        cv.drawOval(skia.Rect.MakeXYWH(-12 * s, -26 * s, 24 * s, 52 * s), _paint(col)); cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #8 · LA TREDICESIMA", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: la tredicesima di Marco vola via
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        if tl < B1[sc]:
            text(cv, "La tredicesima sparisce?", W / 2, 300, max(1, 84 * a), CREMA)
            text(cv, "Fai come i contadini.", W / 2, 405, max(1, 88 * a), GOLD)
            busta13(cv, W / 2, 640, 0.75)
            for i, s in enumerate(["Regali", "Cene", "Saldi"]):
                ti = tl - 0.3 - 0.25 * i
                if ti > 0:
                    m = _ease_out(_clamp(ti / 0.9)); dx = (-1, 0, 1)[i] * 330 * m
                    chip(cv, W / 2 + dx, 640 - 40 * i + 60 - 120 * m, s, SAGE, NAVY, k=max(0.03, 1 - 0.35 * m), size=30)
        else:                                      # risposta subito, netta (Gianni 16/12)
            b = pop(tl - B1[sc], 0.3)
            text(cv, "La tredicesima sparisce?", W / 2, 205, 34, SAGE, "Inter-SemiBold.otf")
            text(cv, "Decidi prima.", W / 2, 310, max(1, 96 * b), CREMA)
            text(cv, "Sposti subito.", W / 2, 410, max(1, 96 * b), GOLD)
            busta13(cv, W / 2, 640, 0.7 * b)
        figs(cv, t)
        if tl > 0.9: cloud_over(cv, marco, MX, t, SC[0] + 0.9)
    elif sc == 1:                                  # passo 1: decidi la quota prima
        step_head(cv, 1, "DECIDI", "la quota, prima che arrivi", tl)
        nota(cv, W / 2, 620, pop(tl - 0.2, 0.35), tl - 0.2)
        figs(cv, t)
    elif sc == 2:                                  # passo 2: sposta il giorno stesso
        step_head(cv, 2, "SPOSTA", "il giorno stesso, su un conto a parte", tl)
        k = pop(tl - 0.2, 0.35)
        conto(cv, 250, 620, k, "STIPENDIO", CREMA, NAVY)
        conto(cv, 830, 620, k, "A PARTE", NAVY, GOLD, hi=_clamp((tl - 1.4) / 0.3))
        if tl > 0.5:
            m = _smooth(_clamp((tl - 0.6) / 0.8))
            for i in range(3):
                mm = _clamp(m * 1.3 - 0.15 * i)
                if mm > 0: coin(cv, 400 + 280 * mm, 620 - 90 * math.sin(math.pi * mm), 30)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: la lezione (analogia), apre il "perche' subito"
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Al raccolto hanno i soldi.", W / 2, 300, 76 * k, CREMA)
        if tl > B1[sc] - 0.2: text(cv, "Alla semina, finiti.", W / 2, 400, 80 * pop(tl - B1[sc] + 0.2, 0.3), GOLD)
        spiga(cv, 330, 640, 1.1 * pop(tl - 0.3, 0.3), GOLD)
        coin(cv, 430, 600, 28 * pop(tl - 0.5, 0.3) + 0.1)
        if tl > B1[sc]:
            kk = pop(tl - B1[sc], 0.3)
            germoglio(cv, 750, 610, 1.1 * kk, SAGE)
            text(cv, "?", 850, 560, 70 * kk, RED)
        if tl > 0.6: text(cv, "da una lezione del MIT (analogia)", W / 2, 475, 26, GREY, "Inter-Medium.otf")
        figs(cv, t)
        if tl > B1[sc]: cloud_over(cv, marco, MX, t, SC[3] + B1[sc])
    elif sc == 4:                                  # passo 3: il resto lo spendi sereno
        step_head(cv, 3, "GODITI", "il resto, senza contare", tl)
        conto(cv, 300, 620, pop(tl - 0.1, 0.3), "A PARTE", NAVY, GOLD, hi=1.0)
        for i, s in enumerate(["Regali", "Cene", "Saldi"]):
            chip(cv, 780, 540 + 85 * i, s, SAGE, NAVY, k=pop(tl - 0.4 - 0.15 * i, 0.3), size=32)
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "A gennaio la tredicesima", W / 2, 300, 72 * a, CREMA)
        text(cv, "c'è ancora.", W / 2, 400, 92 * a, GOLD)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo in tre passi.", W / 2, 420, 72 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "stipendio · tredicesima · rate · casa", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 920, 140, 50, GOLD, stroke=5)
        text(cv, "con la tua tredicesima e la quota da parte:", W / 2, 357, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti mando il tuo piano. E il PDF!", W / 2, 413, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salvalo per il giorno della tredicesima", W / 2, 540, 32, GREY, "Inter-SemiBold.otf")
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
