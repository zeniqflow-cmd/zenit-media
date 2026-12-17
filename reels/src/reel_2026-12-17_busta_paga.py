# Reel "Metodo Zen #7 · Busta paga: Sopra, In mezzo, In fondo" (17/12/2026, esce il 19/12) - rig v3.2 (omino_rig.py).
# Idea di Gianni (MARKETING.md, 14/12, idea 3) e calendario dello Stratega (16/12: #7 busta paga con riquadro "In tasca").
# Marco guarda solo il netto; Sara legge la busta paga dall'alto: cosa hai guadagnato, cosa ti trattengono, ferie e
# permessi, e solo alla fine il netto. Busta paga INVENTATA e generica (righe grigie, nessun dato vero).
# Base normativa: Legge 5/1/1953 n. 4, art. 1 (Normattiva, testo vigente letto il 17/12/2026): il prospetto di paga indica
# tutti gli elementi che compongono la retribuzione e, distintamente, le singole trattenute.
# Numeri a schermo: solo "1.250 €" (esempio inventato nel riquadro "In tasca"). Nessun titolo, fondo o societa'.
# Uso: python3 reel_2026-12-17_busta_paga.py OUT.mp4
#      python3 reel_2026-12-17_busta_paga.py --snap CARTELLA 0.5,5.0,...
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
    (0, "pleased"), (B1[0], "surprised"),
    (SC[1], "think", 0), (SC[1] + B1[1], "pleased"),
    (SC[2], "think", 0), (SC[2] + B1[2], "surprised"),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + 1.0, "sad"),
    (SC[4], "think", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "idle", 0), (SC[5] + 0.3, "happy_jump"), (SC[5] + 0.3 + 1.2, "happy"),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (B1[0], "explain"),
    (SC[1], "point_up", 0), (SC[1] + B1[1], "explain"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "point"),
    (SC[3], "point_up", 0),
    (SC[4], "point_up", 0), (SC[4] + B1[4], "explain"),
    (SC[5], "pleased", 0),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Guardi solo il netto della busta paga?"),
        (SC[0] + BEAT, SC[1], "Leggila dall'alto: il netto per ultimo."),
        (SC[1], SC[1] + BEAT, "Uno: in alto, quello che hai guadagnato."),
        (SC[1] + BEAT, SC[2], "Paga base, straordinari, festivi."),
        (SC[2], SC[2] + BEAT, "Due: in mezzo, quello che ti trattengono."),
        (SC[2] + BEAT, SC[3], "Contributi e tasse, una per una."),
        (SC[3], SC[4], "Ma attenzione: l'errore non sta nel netto."),
        (SC[4], SC[4] + BEAT, "Tre: in fondo, ferie e permessi."),
        (SC[4] + BEAT, SC[5], "Poi il netto in tasca."),
        (SC[5], SC[6], "Così l'errore lo scopri subito."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo nuovo."),
        (SC[7], SC[8], "Commenta ZEN con la voce che non capisci.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Commenta ZEN con la voce che non capisci.": "Commenta zen con la voce che non capisci."}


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


def busta(cv, x, y, tl, s=1.0, hi=-1, netto_glow=0.0):
    """busta paga inventata e generica: 3 fasce di righe grigie (sopra, in mezzo, in fondo) e il riquadro NETTO"""
    k = pop(tl, 0.35) * s
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 6, 8, 400, 540, 22, INK)
    rrect(cv, 0, 0, 400, 540, 22, CREMA)
    text(cv, "BUSTA PAGA", 0, -232, 30, NAVY)
    bands = [(-150, "SOPRA"), (-30, "IN MEZZO"), (90, "IN FONDO")]
    for i, (by, lab) in enumerate(bands):
        if i == hi:
            rrect(cv, 0, by, 372, 112, 16, (238, 226, 196))
            rrect(cv, 0, by, 384, 124, 20, GOLD, stroke=6)
        text(cv, lab, -170, by - 36, 20, SLATE, "Inter-SemiBold.otf", "l")
        for r in range(2):
            yy = by - 2 + 34 * r
            rrect(cv, -60, yy, 210 - 40 * r, 14, 7, (190, 184, 172))
            rrect(cv, 130, yy, 70, 14, 7, (190, 184, 172))
    if netto_glow > 0: rrect(cv, 0, 205, 340 + 20 * netto_glow, 74 + 16 * netto_glow, 30, GOLD, stroke=5)
    rrect(cv, 0, 205, 320, 62, 26, NAVY)
    text(cv, "NETTO", 0, 205, 30, GOLD)
    cv.restore()


def label_fly(cv, s, x0, y0, x1, y1, tl, col=SAGE):
    """etichetta che vola sulla busta (tecnica 'etichette' dell'Osservatore, 17/12)"""
    if tl <= 0: return
    a = _ease_out(_clamp(tl / 0.4))
    chip(cv, x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, s, col, NAVY, k=0.4 + 0.6 * a, size=32)


def in_tasca(cv, x, y, k):
    """riquadro 'In tasca' (Osservatore 16/12): una sola cifra GOLD su NAVY, esempio inventato"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 330, 190, 26, PANEL); rrect(cv, 0, 0, 330, 190, 26, GOLD, stroke=5)
    spaced(cv, "IN TASCA", 0, -52, 24, SAGE, 0.25, "InterDisplay-Bold.otf")
    text(cv, "1.250 €", 0, 8, 68, GOLD)
    text(cv, "esempio", 0, 62, 22, GREY, "Inter-Medium.otf")
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #7 · LA BUSTA PAGA", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: Marco guarda solo il netto
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        if tl < B1[sc]:
            text(cv, "Guardi solo il netto", W / 2, 300, max(1, 88 * a), CREMA)
            text(cv, "della busta paga?", W / 2, 405, max(1, 96 * a), GOLD)
            busta(cv, W / 2, 640, tl + 0.4, 0.5, netto_glow=0.5 + 0.5 * math.sin(t * 6))
        else:                                      # risposta subito, netta (Gianni 16/12)
            b = pop(tl - B1[sc], 0.3)
            text(cv, "Guardi solo il netto della busta paga?", W / 2, 205, 34, SAGE, "Inter-SemiBold.otf")
            text(cv, "Leggila dall'alto.", W / 2, 310, max(1, 92 * b), CREMA)
            text(cv, "Il netto per ultimo.", W / 2, 410, max(1, 92 * b), GOLD)
            busta(cv, W / 2, 640, 2.0, 0.5, hi=0)
        figs(cv, t)
    elif sc == 1:                                  # passo 1: sopra
        step_head(cv, 1, "SOPRA", "quello che hai guadagnato", tl)
        busta(cv, 300, 610, tl - 0.1, 0.45, hi=0)
        if tl > B1[sc]:
            for i, s in enumerate(["Paga base", "Straordinari", "Festivi"]):
                chip(cv, 780, 530 + 85 * i, s, SAGE, NAVY, k=pop(tl - B1[sc] - 0.15 * i, 0.3), size=32)
        figs(cv, t)
    elif sc == 2:                                  # passo 2: in mezzo, le etichette volano sulla busta
        step_head(cv, 2, "IN MEZZO", "quello che ti trattengono", tl)
        busta(cv, 300, 610, 2.0, 0.45, hi=1)
        if tl > B1[sc]:
            ti = tl - B1[sc]
            label_fly(cv, "Contributi", 900, 480, 780, 560, ti)
            label_fly(cv, "Tasse", 900, 760, 780, 645, ti - 0.2)
            if ti > 0.6: text(cv, "una per una", 780, 720, 30 * pop(ti - 0.6, 0.3), CREMA, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 3:                                  # rilancio: apre il ciclo che il passo 3 chiude
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "L'errore", W / 2, 300, 88 * k, CREMA)
        if tl > 0.35: text(cv, "non sta nel netto.", W / 2, 400, 76 * pop(tl - 0.35, 0.3), GOLD)
        if tl > 0.5:
            busta(cv, W / 2, 620, 2.0, 0.45, hi=2)
            for i, (qx, qy) in enumerate([(720, 540), (360, 600), (730, 700)]):
                if tl > 0.6 + 0.2 * i: text(cv, "?", qx, qy, 70 * pop(tl - 0.6 - 0.2 * i, 0.25), RED)
        figs(cv, t)
        if tl > 1.0: cloud_over(cv, marco, MX, t, SC[3] + 1.0)
    elif sc == 4:                                  # passo 3: in fondo, poi il netto "in tasca"
        step_head(cv, 3, "IN FONDO", "ferie e permessi, poi il netto", tl)
        busta(cv, 300, 610, 2.0, 0.45, hi=2, netto_glow=(0.5 + 0.5 * math.sin(t * 6)) if tl > B1[sc] else 0.0)
        if tl < B1[sc]:
            for i, s in enumerate(["Ferie", "Permessi"]):
                chip(cv, 780, 560 + 90 * i, s, SAGE, NAVY, k=pop(tl - 0.4 - 0.15 * i, 0.3), size=32)
        else:
            in_tasca(cv, 760, 610, pop(tl - B1[sc], 0.35))
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione
        a = pop(tl)
        text(cv, "L'errore", W / 2, 300, 84 * a, CREMA)
        text(cv, "lo scopri subito.", W / 2, 400, 84 * a, GOLD)
        if tl > 0.9: sparks_over(cv, marco, MX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 76 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "stipendio · busta paga · rate · casa", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 920, 140, 50, GOLD, stroke=5)
        text(cv, "con la voce della busta paga che non capisci:", W / 2, 357, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti spiego cosa vuol dire. E il PDF!", W / 2, 413, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salvalo per la busta paga di gennaio", W / 2, 540, 32, GREY, "Inter-SemiBold.otf")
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
