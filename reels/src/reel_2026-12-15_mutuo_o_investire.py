# Reel "Metodo Zen #4 · Mutuo o investire? Fondo, Costo, Tempo" (15/12/2026, esce il 16/12) - rig v3.2 (omino_rig.py).
# Promesso dal finale del #3 ("Prossimo Metodo Zen: ETF o mutuo?") e dal calendario dello Stratega (14/12, direttiva 1).
# Marco ha 10.000 EUR da parte e un mutuo e non sa se anticiparlo o investire; Sara lo aiuta con 3 domande.
# Nessun vincitore: il metodo e' fatto di domande, non dice cosa scegliere. Nessun titolo o fondo nominato.
# Numeri a schermo: 10.000 EUR (esempio inventato) e 1.000 EUR (unita' del calcolo nella CTA). Nessun dato di mercato
# o norma: la regola sulle penali di estinzione non e' stata confermata su fonte primaria oggi, quindi e' fuori.
# Uso: python3 reel_2026-12-15_mutuo_o_investire.py OUT.mp4
#      python3 reel_2026-12-15_mutuo_o_investire.py --snap CARTELLA 1.0,5.0,...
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

SUBS = [(SC[0], SC[0] + BEAT, "10.000 € da parte e un mutuo: che fai?"),
        (SC[0] + BEAT, SC[1], "Tre domande, prima di scegliere."),
        (SC[1], SC[1] + BEAT, "Uno: hai un fondo per le emergenze?"),
        (SC[1] + BEAT, SC[2], "Quei soldi non tornano indietro."),
        (SC[2], SC[2] + BEAT, "Due: quanto ti costa il mutuo?"),
        (SC[2] + BEAT, SC[3], "Anticipare dà un risparmio certo, investire no."),
        (SC[3], SC[4], "Ma attenzione: la terza la saltano tutti."),
        (SC[4], SC[4] + BEAT, "Tre: quanti anni puoi aspettare?"),
        (SC[4] + BEAT, SC[5], "Se scende, resisti senza vendere?"),
        (SC[5], SC[6], "Fondo, costo, tempo: poi scegli tu."),
        (SC[6], SC[7], "Così scegli a mente fredda."),
        (SC[7], SC[8], "Commenta ZEN col tasso del mutuo: ti calcolo il risparmio.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"10.000 € da parte e un mutuo: che fai?": "Diecimila euro da parte e un mutuo: che fai?",
          "Commenta ZEN col tasso del mutuo: ti calcolo il risparmio.": "Commenta zen col tasso del mutuo: ti calcolo il risparmio."}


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


def house(cv, x, y, tl, s=1.0, label="MUTUO"):
    """casetta stilizzata con l'etichetta del mutuo"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    p = skia.Path(); p.moveTo(-150, -40); p.lineTo(0, -150); p.lineTo(150, -40); p.close()
    cv.drawPath(p, _paint(CREMA))
    cv.drawRect(skia.Rect.MakeXYWH(-125, -40, 250, 180), _paint((214, 206, 190)))
    rrect(cv, 0, 100, 60, 80, 8, NAVY)
    text(cv, label, 0, 20, 46, NAVY)
    cv.restore()


def chart(cv, x, y, tl, s=1.0, dip=False):
    """riquadro con una linea che sale e scende (investimento: incerto)"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 300, 220, 24, PANEL)
    pts = [(-120, 60), (-80, 20), (-50, 40), (-10, -20), (20, 10), (60, -50), (90, -10 if not dip else 70), (120, -70 if not dip else 40)]
    a = _smooth(_clamp(tl / 0.9)); n = max(2, int(2 + a * (len(pts) - 2)))
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:n]: p.lineTo(*q)
    cv.drawPath(p, stroke_paint(GOLD if not dip else RED, 10))
    cv.restore()


def notes(cv, x, y, tl, s=1.0, label="10.000 €"):
    """mazzetta di banconote con la cifra"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    for i in range(3):
        rrect(cv, -8 * i, -8 * i, 260, 130, 14, SAGE_D if i < 2 else SAGE)
    rrect(cv, -16, -16, 60, 60, 30, CREMA); text(cv, "€", -16, -16, 40, NAVY)
    cv.restore()


def jar(cv, x, y, tl, fill, s=1.0):
    """salvadanaio a barattolo: il fondo emergenze"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, -105, 150, 26, 10, SAGE)
    f = _smooth(_clamp(fill))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-100, -90 + 190 * (1 - f), 200, 190 * f), 26, 26), _paint(GOLD))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-100, -90, 200, 190), 26, 26), stroke_paint(CREMA, 8))
    cv.restore()


def lock(cv, x, y, k):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-30, -70, 60, 70), 180, 180)
    cv.drawPath(p, stroke_paint(CREMA, 12)); cv.drawLine(-30, -35, -30, -10, stroke_paint(CREMA, 12)); cv.drawLine(30, -35, 30, -10, stroke_paint(CREMA, 12))
    rrect(cv, 0, 20, 100, 76, 14, GOLD)
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #4 · MUTUO O INVESTIRE?", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: Marco con i risparmi e il mutuo
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        text(cv, "10.000 € da parte", W / 2, 290, max(1, 84 * a), GOLD)
        text(cv, "e un mutuo:", W / 2, 385, max(1, 84 * a), CREMA)
        text(cv, "che fai?", W / 2, 480, max(1, 84 * a), CREMA)
        if tl > B1[sc]:
            tag(cv, W / 2, 205, "3 DOMANDE · LA TERZA LA SALTANO TUTTI", True, GOLD, int(26 * pop(tl - B1[sc], 0.3)) + 1)
        house(cv, 300, 640, tl + 0.35, 0.5)
        chart(cv, 780, 630, tl + 0.35, 0.6)
        text(cv, "anticipare il mutuo", 300, 735, 28, SAGE, "Inter-SemiBold.otf")
        text(cv, "o investire?", 780, 735, 28, SAGE, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 1:                                  # domanda 1: fondo emergenze
        step_head(cv, 1, "FONDO", "hai un fondo per le emergenze?", tl, "", "DOMANDA ")
        jar(cv, 330, 610, tl - 0.3, (tl - 0.5) / 0.8, 0.7)
        if tl > B1[sc]:
            house(cv, 760, 600, tl - B1[sc], 0.42)
            lock(cv, 860, 660, pop(tl - B1[sc] - 0.3, 0.3) * 0.6)
            chip(cv, 760, 735, "non tornano indietro", RED, CREMA, k=pop(tl - B1[sc] - 0.4, 0.3), size=28)
        figs(cv, t)
    elif sc == 2:                                  # domanda 2: costo del mutuo
        step_head(cv, 2, "COSTO", "quanto ti costa il mutuo?", tl, "", "DOMANDA ")
        if tl > 0.4:
            chip(cv, 300, 560, "Anticipi", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=32)
            chip(cv, 780, 560, "Investi", SAGE, NAVY, k=pop(tl - 0.55, 0.3), size=32)
        if tl > B1[sc]:
            a = pop(tl - B1[sc], 0.3)
            text(cv, "risparmio sicuro", 300, 650, 40 * a, GOLD, "InterDisplay-Bold.otf")
            check(cv, 300, 720, 44 * a)
            b = pop(tl - B1[sc] - 0.4, 0.3)
            text(cv, "risultato incerto", 780, 650, 40 * b, CREMA, "InterDisplay-Bold.otf")
            text(cv, "?", 780, 720, 56 * b, GOLD)
        figs(cv, t)
    elif sc == 3:                                  # rilancio
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "La terza domanda", W / 2, 300, 80 * k, CREMA)
        if tl > 0.35: text(cv, "la saltano tutti.", W / 2, 395, 80 * pop(tl - 0.35, 0.3), GOLD)
        chart(cv, W / 2, 590, tl - 0.4, 0.6, dip=True)
        figs(cv, t)
        if tl > 1.0: cloud_over(cv, marco, MX, t, SC[3] + 1.0)
    elif sc == 4:                                  # domanda 3: tempo -> chiude il ciclo
        step_head(cv, 3, "TEMPO", "quanti anni puoi aspettare?", tl, " · QUELLA SALTATA", "DOMANDA ")
        chart(cv, 300, 610, tl - 0.3, 0.62, dip=True)
        if tl > B1[sc]:
            for i, s in enumerate(["Anni davanti", "Nervi saldi se scende"]):
                chip(cv, 760, 560 + 80 * i, s, SAGE, NAVY, k=pop(tl - B1[sc] - 0.2 * i, 0.3), size=30,
                     ring=pop(tl - B1[sc] - 0.6, 0.3) if (i == 1 and tl > B1[sc] + 0.6) else 0.0)
        figs(cv, t)
    elif sc == 5:                                  # riepilogo
        spaced(cv, "IL METODO IN 3 DOMANDE", W / 2, 215, 30, SAGE, 0.3)
        rows = [("1", "Fondo", "emergenze coperte?"), ("2", "Costo", "quanto paghi di mutuo?"), ("3", "Tempo", "anni e nervi saldi?")]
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
        text(cv, "Scegli a", W / 2, 300, 84 * a, CREMA)
        text(cv, "mente fredda.", W / 2, 400, 84 * a, GOLD)
        if tl > 0.9: sparks_over(cv, marco, MX, t)
        figs(cv, t)
    else:                                          # CTA personale
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 230, 84 * a, GOLD)
        text(cv, "con il tasso del tuo mutuo", W / 2, 320, 48 * a, CREMA, "Inter-SemiBold.otf")
        rrect(cv, W / 2, 455, 900, 150, 50, GOLD, stroke=5)
        text(cv, "Ti calcolo gli interessi risparmiati", W / 2, 425, 36, CREMA, "Inter-SemiBold.otf")
        text(cv, "ogni 1.000 € anticipati (indicativo)", W / 2, 485, 36, CREMA, "Inter-SemiBold.otf")
        text(cv, "+ PDF: le 3 domande prima di scegliere", W / 2, 590, 34, SAGE, "Inter-SemiBold.otf")
        text(cv, "Segui per il prossimo metodo", W / 2, 655, 30, GREY, "Inter-SemiBold.otf")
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
