# Reel "Metodo Zen #3: Scarica, Dividi, Scegli" (13/12/2026) - rig v3.2 (reels/src/omino_rig.py).
# Metodo: scoprire dove vanno i soldi del mese in 3 passi. Sara usa il metodo e lo spiega,
# Marco non sa dove finiscono i soldi e lo impara insieme a chi guarda.
# Copione: Claude Doc "Metodo Zen #1 - Scarica, Dividi, Scegli" (12/12/2026).
# Nessun dato numerico: solo "#3" della serie e i numeri dei passi.
# Uso: python3 reel_2026-12-13_scarica_dividi_scegli.py OUT.mp4
#      python3 reel_2026-12-13_scarica_dividi_scegli.py --snap CARTELLA 1.0,5.0,...
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, SLATE, INK,
                       dotted_background, rain_cloud, sparkles, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS = 1080, 1920, 30
BEAT = 1.7                                         # griglia regolare (versione muta)
NB = [2, 2, 2, 2, 3, 2, 2, 2]                      # battute per scena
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
assert VOCE or abs(DUR - 28.9) < 1e-9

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


def step_head(cv, n, verb, sub, tl, extra=""):
    """cartello grande del passo: PASSO n, verbo-nome in grande, sottotitolo oro"""
    k = pop(tl, 0.3) * (1 + impact(tl - 0.3, 0.05, rise=0.05, decay=7, freq=12))
    spaced(cv, "PASSO " + str(n) + extra, W / 2, 215, 30, SAGE, 0.3)
    text(cv, verb, W / 2, 315, max(1, 120 * k), CREMA)
    if tl > 0.35: text(cv, sub, W / 2, 420, 50 * pop(tl - 0.35, 0.3), GOLD, "Inter-SemiBold.otf")


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
SCALE = 1.25
MX, SX = 290, 760
omino_rig.JUMP_HEIGHT = 70

marco = Character(MARCO, facing=1, timeline=[
    (0, "idle"), (0.3, "sad"),
    (SC[1], "think", 0), (SC[1] + B1[1], "pleased"),
    (SC[2], "think", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + B1[3], "think"),
    (SC[4], "think", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "pleased", 0),
    (SC[6], "pleased", 0),
    (SC[7], "think", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "pleased"), (B1[0], "explain"),
    (SC[1], "idle", 0), (SC[1] + 0.2, "press_button"), (SC[1] + B1[1], "explain"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "point"),
    (SC[3], "explain", 0), (SC[3] + B1[3], "point"),
    (SC[4], "point_up", 0), (SC[4] + B1[4], "explain"), (SC[4] + B2[4], "pleased"),
    (SC[5], "point_up", 0),
    (SC[6], "idle", 0), (SC[6] + 0.3, "happy_jump"), (SC[6] + 0.3 + 1.2, "happy"),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Lo stipendio sparisce? Ecco dove va."),
        (SC[0] + BEAT, SC[1], "Ti spiego il metodo in 3 passi."),
        (SC[1], SC[1] + BEAT, "Passo 1: scarica l'estratto conto."),
        (SC[1] + BEAT, SC[2], "Quello dell'ultimo mese, dall'app."),
        (SC[2], SC[2] + BEAT, "Passo 2: dividi tra necessità e desideri."),
        (SC[2] + BEAT, SC[3], "Bollette di qua, aperitivi di là."),
        (SC[3], SC[3] + BEAT, "E adesso tagli tutto?"),
        (SC[3] + BEAT, SC[4], "Ma attenzione: è l'errore di quasi tutti."),
        (SC[4], SC[4] + BEAT, "Passo 3: scegli un solo desiderio."),
        (SC[4] + BEAT, SC[4] + 2 * BEAT, "Riducine solo uno, il mese prossimo."),
        (SC[4] + 2 * BEAT, SC[5], "Tagliare tutto insieme dura poco."),
        (SC[5], SC[6], "Scarica, dividi, scegli."),
        (SC[6], SC[7], "Sai dove vanno i tuoi soldi, e decidi tu."),
        (SC[7], SC[8], "Commenta ZEN e ti mando il PDF.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
# testo letto dalla voce (reels/src/voce_reel.py), quando diverso dal sottotitolo
SPOKEN = {"Ti spiego il metodo in 3 passi.": "Ti spiego il metodo in tre passi.",
          "Passo 1: scarica l'estratto conto.": "Passo uno: scarica l'estratto conto.",
          "Passo 2: dividi tra necessità e desideri.": "Passo due: dividi tra necessità e desideri.",
          "Passo 3: scegli un solo desiderio.": "Passo tre: scegli un solo desiderio.",
          "Commenta ZEN e ti mando il PDF.": "Commenta zen, e ti mando il pdf."}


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
def coin(cv, x, y, r):
    rrect(cv, x, y, 2 * r, 2 * r, r, GOLD_D); rrect(cv, x - 3, y - 3, 2 * r - 6, 2 * r - 6, r - 3, GOLD)
    text(cv, "€", x - 3, y - 3, r * 1.15, NAVY)


# ---------------------------------------------------------------- oggetti di scena
def chip(cv, x, y, s, col, fg, k=1.0, size=30, strike=0.0, ring=0.0):
    """etichetta di spesa a pillola; strike = barra rossa (0-1), ring = cerchio oro (0-1)"""
    if k <= 0.02: return
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    if ring > 0: rrect(cv, 0, 0, (w + 26) * ring, 78 * ring, 39 * ring, GOLD, stroke=6)
    rrect(cv, 0, 0, w, 56, 28, col); text(cv, s, 0, 0, size, fg, "Inter-SemiBold.otf")
    if strike > 0:
        cv.drawLine(-w / 2 - 8, 0, -w / 2 - 8 + (w + 16) * strike, 0, stroke_paint(RED, 9))
    cv.restore()
    return w


def statement(cv, x, y, tl):
    """app della banca: l'estratto conto che si scarica (righe che compaiono, freccia giu')"""
    pw, ph = 600, 236
    k = pop(tl, 0.35)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, pw, ph, 36, (14, 20, 36)); rrect(cv, 0, 0, pw - 22, ph - 22, 28, (238, 234, 226))
    spaced(cv, "ESTRATTO CONTO · ULTIMO MESE", -40, -ph / 2 + 42, 20, GREY, 0.15, "Inter-SemiBold.otf")
    for i, wl in enumerate([300, 240, 330, 200]):  # righe delle spese (senza importi)
        ti = tl - 0.45 - 0.18 * i
        if ti <= 0: continue
        a = _smooth(_clamp(ti / 0.25)); yy = -48 + 40 * i
        rrect(cv, -230, yy, 22, 22, 11, SAGE if i % 2 == 0 else GOLD)
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-205, yy - 8, wl * a, 16), 8, 8), _paint((200, 196, 188)))
    # pulsante download
    bx, by = 215, 25
    rrect(cv, bx, by, 96, 96, 48, GOLD)
    dy = 6 * math.sin(tl * 7) if tl < 1.2 else 0
    cv.drawLine(bx, by - 24 + dy, bx, by + 14 + dy, stroke_paint(NAVY, 9))
    p = skia.Path(); p.moveTo(bx - 18, by + 2 + dy); p.lineTo(bx, by + 22 + dy); p.lineTo(bx + 18, by + 2 + dy)
    cv.drawPath(p, stroke_paint(NAVY, 9))
    if tl > 1.3: check(cv, bx + 50, by - 50, 30 * pop(tl - 1.3, 0.25), SAGE_D)
    cv.restore()


NEED = ["Affitto", "Bollette", "Spesa"]
WANT = ["Aperitivi", "Abbonamenti", "Shopping"]


def columns(cv, tl):
    """due colonne: NECESSITA' e DESIDERI, le spese ci cadono dentro una alla volta"""
    for side, (lab, col, items, fg) in enumerate([("NECESSITÀ", SAGE, NEED, NAVY), ("DESIDERI", GOLD, WANT, NAVY)]):
        cx = 290 + 500 * side; k = pop(tl - 0.15 * side, 0.3)
        if tl - 0.15 * side <= 0: continue
        cv.save(); cv.translate(cx, 600); cv.scale(k, k)
        rrect(cv, 0, 0, 420, 236, 26, PANEL); rrect(cv, 0, 0, 420, 236, 26, col, stroke=5)
        spaced(cv, lab, 0, -84, 28, col, 0.2, "InterDisplay-Bold.otf")
        cv.restore()
        for i, s in enumerate(items):
            ti = tl - 0.5 - 0.22 * (2 * i + side)
            if ti <= 0: continue
            a = _ease_out(_clamp(ti / 0.3)); yy = 568 + 52 * i
            chip(cv, cx, yy - 40 * (1 - a), s, col, fg, k=a, size=28)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #3", W / 2, 130, 24, GOLD, 0.3, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio + promessa + ciclo aperto
        spaced(cv, "SARA LO SA. MARCO NO.", W / 2, 215, 26, SAGE, 0.18)
        a = _ease_out(_clamp(tl / 0.4)) * (1 + impact(tl - 0.4, 0.06, rise=0.06, decay=7, freq=12))
        text(cv, "Lo stipendio", W / 2, 320, max(1, 96 * a), CREMA)
        text(cv, "sparisce?", W / 2, 425, max(1, 96 * a), CREMA)
        if tl > 0.6: text(cv, "Ecco dove va.", W / 2, 540, max(1, 96 * pop(tl - 0.6, 0.3)), GOLD)
        if tl > B1[sc]: tag(cv, W / 2, 660, "OCCHIO AL TERZO PASSO", True, GOLD, 34 * pop(tl - B1[sc], 0.3))
        figs(cv, t)
        if tl < B1[sc] + 0.6: cloud_over(cv, marco, MX, t, 0.6)
    elif sc == 1:                                  # passo 1: scarica
        step_head(cv, 1, "SCARICA", "l'estratto conto", tl)
        if tl > 0.4: statement(cv, W / 2, 600, tl - 0.4)
        figs(cv, t)
    elif sc == 2:                                  # passo 2: dividi
        step_head(cv, 2, "DIVIDI", "necessità e desideri", tl)
        columns(cv, tl - 0.3)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: ma attenzione
        spaced(cv, "MA ATTENZIONE…", W / 2, 215, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "E adesso", W / 2, 310, 92 * k, CREMA)
        if tl > 0.35: text(cv, "tagli tutto?", W / 2, 410, 92 * pop(tl - 0.35, 0.3), RED)
        for i, s in enumerate(WANT):
            ti = tl - 0.4 - 0.1 * i
            if ti <= 0: continue
            st = _smooth(_clamp((tl - 1.0 - 0.2 * i) / 0.25))
            chip(cv, W / 2 + (i - 1) * 310, 560, s, GOLD, NAVY, k=pop(ti, 0.3), size=32, strike=st)
        if tl > B1[sc]: tag(cv, W / 2, 670, "L'ERRORE DI QUASI TUTTI", False, size=30)
        figs(cv, t)
    elif sc == 4:                                  # passo 3: scegli -> chiude il ciclo
        step_head(cv, 3, "SCEGLI", "un solo desiderio", tl, " · OCCHIO QUI")
        for i, s in enumerate(WANT):
            ti = tl - 0.4 - 0.1 * i
            if ti <= 0: continue
            ring = pop(tl - B1[sc], 0.3) if (i == 0 and tl > B1[sc]) else 0.0
            dim = (i != 0 and tl > B1[sc])
            chip(cv, W / 2 + (i - 1) * 310, 545, s, (110, 104, 92) if dim else GOLD, CREMA if dim else NAVY,
                 k=pop(ti, 0.3), size=32, ring=ring)
        if tl > B1[sc] + 0.3: tag(cv, W / 2 - 310, 640, "SOLO QUESTO", True, GOLD, int(26 * pop(tl - B1[sc] - 0.3, 0.3)) + 1)
        if tl >= B2[sc]: tag(cv, W / 2 + 150, 640, "IL RESTO RESTA", False, size=int(26 * pop(tl - B2[sc], 0.3)) + 1)
        figs(cv, t)
    elif sc == 5:                                  # riepilogo del metodo
        spaced(cv, "IL METODO IN 3 PASSI", W / 2, 215, 30, SAGE, 0.3)
        rows = [("1", "Scarica", "l'estratto conto"), ("2", "Dividi", "necessità e desideri"), ("3", "Scegli", "un solo desiderio")]
        for i, (n, q, a) in enumerate(rows):
            ti = tl - 0.3 * i
            if ti <= 0: continue
            y = 320 + 120 * i; k = pop(ti, 0.3)
            rrect(cv, 140, y, 78 * k, 78 * k, 39 * k, GOLD); text(cv, n, 140, y, 46 * k, NAVY)
            text(cv, q, 205, y, 54 * k, CREMA, "InterDisplay-Bold.otf", "l")
            f = font("Inter-SemiBold.otf", 36 * k); w = f.measureText(a)
            text(cv, a, 970 - w, y, 36 * k, GOLD, "Inter-SemiBold.otf", "l")
        figs(cv, t)
    elif sc == 6:                                  # risultato con emozione
        a = pop(tl)
        text(cv, "Fine mese", W / 2, 300, 80 * a, CREMA)
        text(cv, "senza sorprese.", W / 2, 400, 80 * a, GOLD)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    else:                                          # CTA
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 250, 84 * a, GOLD)
        text(cv, "e ti mando il PDF", W / 2, 345, 50 * a, CREMA, "Inter-SemiBold.otf")
        rrect(cv, W / 2, 470, 820, 110, 55, GOLD, stroke=5)
        text(cv, "PDF: Il primo budget mensile in 3 passi", W / 2, 470, 36, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salva e segui @zeni_thdigital", W / 2, 585, 40, SAGE, "Inter-SemiBold.otf")
        text(cv, "Prossimo Metodo Zen: ETF o mutuo?", W / 2, 650, 32, GREY, "Inter-SemiBold.otf")
        figs(cv, t)
    subtitle(cv, t)
    text(cv, "Esempio didattico. Non è consulenza finanziaria.", W / 2, 1700, 25, GREY, "Inter-Regular.otf")
    cv.drawRect(skia.Rect.MakeXYWH(0, 0, W * t / DUR, 8), _paint(GOLD))
    for c in SC[1:-1]:
        if 0 <= t - c < 0.12:
            p = skia.Paint(Color=skia.Color(*GOLD, int(255 * 0.22 * (1 - (t - c) / 0.12))))
            cv.drawRect(skia.Rect.MakeWH(W, H), p)


def check_layout():
    """mani fuori dalla fascia icone a destra e dentro lo schermo; teste sotto i cartelli (y > 720)"""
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
    for y, t, key, sc in top:                      # sotto il cartello piu' basso della scena (salto: testo fino a y 440)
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
