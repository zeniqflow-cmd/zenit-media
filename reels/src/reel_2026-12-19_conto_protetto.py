# Reel "Metodo Zen #9 · Il conto protetto: Chiedi, Somma, Dividi" (19/12/2026, esce il 21/12) - rig v3.2 (omino_rig.py).
# Calendario dello Stratega 18/12, direttiva 1: #9 "Il tuo conto è davvero protetto?" (tetto verificato il giorno stesso).
# Fonte letta il 19/12/2026 (via Apify, fitd.it bloccato dalla rete della sessione): FITD, opuscolo "Cosa facciamo":
# depositi garantiti fino a 100.000 EUR per depositante; tutte le banche italiane aderiscono al FITD tranne le BCC, che
# aderiscono al Fondo di Garanzia dei Depositanti del Credito Cooperativo. FITD, brochure: piu' conti nella stessa banca si
# sommano fino al limite; azioni, obbligazioni e pronti contro termine emessi dalla banca non sono protetti.
# Marco non sa se il conto e' protetto (dentro il problema dal fotogramma 0); Sara usa il metodo ed esulta.
# Numeri a schermo: solo "100.000 €" (oltre a "#9"). Nessun titolo, fondo, banca o societa'.
# Uso: python3 reel_2026-12-19_conto_protetto.py OUT.mp4
#      python3 reel_2026-12-19_conto_protetto.py --snap CARTELLA 0.5,5.0,...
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

# Marco (non usa il metodo) e' gia' dentro il problema dal fotogramma 0: testa bassa e nuvola.
marco = Character(MARCO, facing=1, timeline=[
    (0, "sad", 0), (B1[0], "think"),
    (SC[1], "think", 0), (SC[1] + B1[1], "pleased"),
    (SC[2], "count_coins", 0),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + B1[3], "sad"),
    (SC[4], "think", 0),
    (SC[5], "pleased", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "point", 0), (SC[1] + B1[1], "explain"),
    (SC[2], "count_coins", 0),
    (SC[3], "explain", 0), (SC[3] + B1[3], "point"),
    (SC[4], "press_button", 0),
    (SC[5], "idle", 0), (SC[5] + 0.3, "happy_jump"), (SC[5] + 0.3 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Il tuo conto è davvero protetto?"),
        (SC[0] + BEAT, SC[1], "Sì, fino a centomila euro per banca."),
        (SC[1], SC[1] + BEAT, "Uno: chiedi alla banca a quale fondo aderisce."),
        (SC[1] + BEAT, SC[2], "Tutte le banche ne hanno uno."),
        (SC[2], SC[3], "Due: somma i conti nella stessa banca."),
        (SC[3], SC[3] + BEAT, "Ma attenzione: non tutto è un deposito."),
        (SC[3] + BEAT, SC[4], "Azioni e obbligazioni non sono coperte."),
        (SC[4], SC[5], "Tre: dividi la lista. Depositi sì, titoli no."),
        (SC[5], SC[6], "Ora sai cosa è al sicuro."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo nuovo."),
        (SC[7], SC[8], "Commenta ZEN con cosa hai in banca: ti dico cosa è coperto.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Commenta ZEN con cosa hai in banca: ti dico cosa è coperto.": "Commenta zen con cosa hai in banca: ti dico cosa è coperto."}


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
    j = ch.joints(t, x, GY, SCALE); a = 1.0 if t0 <= 0 else _ease_out(_clamp((t - t0) / 0.3))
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


def conto(cv, x, y, k, label, col, fg, hi=0.0, w=280):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    if hi > 0: rrect(cv, 0, 0, w + 20 + 20 * hi, 170 + 20 * hi, 30, GOLD, stroke=6)
    rrect(cv, 0, 0, w, 150, 26, col)
    spaced(cv, "CONTO", 0, -30, 22, fg, 0.25, "Inter-SemiBold.otf")
    text(cv, label, 0, 22, 40, fg)
    cv.restore()


def scudo(cv, x, y, s, col=GOLD, mark="check", mcol=NAVY):
    """scudo della tutela dei depositi: spunta (protetto) o punto di domanda"""
    if s <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(0, -110); p.cubicTo(50, -80, 80, -82, 95, -85); p.lineTo(95, -10)
    p.cubicTo(95, 60, 40, 100, 0, 120); p.cubicTo(-40, 100, -95, 60, -95, -10); p.lineTo(-95, -85)
    p.cubicTo(-80, -82, -50, -80, 0, -110); p.close()
    cv.save(); cv.translate(6, 8); cv.drawPath(p, _paint(INK)); cv.restore()
    cv.drawPath(p, _paint(col))
    if mark == "check": check(cv, 0, 0, 90, mcol)
    else: text(cv, "?", 0, 4, 120, mcol)
    cv.restore()


def banca(cv, x, y, s, col=CREMA, fg=NAVY):
    """edificio della banca stilizzato (frontone e colonne), nessun nome"""
    if s <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(-150, -60); p.lineTo(0, -140); p.lineTo(150, -60); p.close()
    cv.drawPath(p, _paint(col))
    rrect(cv, 0, -45, 320, 26, 6, col)
    for i in range(4): rrect(cv, -105 + 70 * i, 30, 34, 120, 6, col)
    rrect(cv, 0, 105, 340, 30, 6, col)
    text(cv, "BANCA", 0, -82, 30, fg)
    cv.restore()


def cross(cv, x, y, s, col=RED):
    cv.drawLine(x - s / 2, y - s / 2, x + s / 2, y + s / 2, stroke_paint(col, s * 0.22))
    cv.drawLine(x + s / 2, y - s / 2, x - s / 2, y + s / 2, stroke_paint(col, s * 0.22))


def riga(cv, x, y, s, ok, k):
    """voce della lista: pillola con spunta verde o croce rossa"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 420, 72, 36, CREMA if ok else PANEL, stroke=None)
    if not ok: rrect(cv, 0, 0, 420, 72, 36, RED, stroke=4)
    text(cv, s, 25, 0, 34, NAVY if ok else CREMA, "Inter-SemiBold.otf")
    if ok: check(cv, -165, 0, 34, SAGE_D)
    else: cross(cv, -165, 0, 30)
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #9 · IL CONTO PROTETTO", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: Marco guarda il suo conto e non sa
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        if tl < B1[sc]:
            text(cv, "Il tuo conto è", W / 2, 290, max(1, 92 * a), CREMA)
            text(cv, "davvero protetto?", W / 2, 400, max(1, 92 * a), GOLD)
            conto(cv, 400, 640, 0.85, "RISPARMI", CREMA, NAVY)
            scudo(cv, 700, 640, 0.9 * pop(tl - 0.2, 0.3) + 0.05, PANEL, "?", GOLD)
        else:                                      # risposta subito, netta (Gianni 16/12)
            b = pop(tl - B1[sc], 0.3)
            text(cv, "Il tuo conto è davvero protetto?", W / 2, 205, 34, SAGE, "Inter-SemiBold.otf")
            text(cv, "Sì, fino a 100.000 €", W / 2, 310, max(1, 92 * b), CREMA)
            text(cv, "a persona, per banca.", W / 2, 410, max(1, 80 * b), GOLD)
            conto(cv, 400, 640, 0.85, "RISPARMI", CREMA, NAVY)
            scudo(cv, 700, 640, 0.9 * b, GOLD, "check", NAVY)
        figs(cv, t)
        if tl < B1[sc] + 0.6: cloud_over(cv, marco, MX, t, 0)
    elif sc == 1:                                  # passo 1: chiedi a quale fondo aderisce
        step_head(cv, 1, "CHIEDI", "a quale fondo aderisce la banca", tl)
        k = pop(tl - 0.2, 0.35)
        banca(cv, 420, 650, 0.85 * k)
        scudo(cv, 720, 630, 0.8 * pop(tl - 0.7, 0.3), GOLD, "check", NAVY)
        if tl > B1[sc]: chip(cv, W / 2, 490, "ogni banca ne ha uno", SAGE, NAVY, k=pop(tl - B1[sc], 0.3), size=30)
        figs(cv, t)
    elif sc == 2:                                  # passo 2: somma i conti della stessa banca, un solo tetto
        step_head(cv, 2, "SOMMA", "i conti nella stessa banca", tl)
        m = _smooth(_clamp((tl - 0.9) / 0.7))
        if m < 1:
            for i, (lab, x0) in enumerate([("A", 220), ("B", 540), ("C", 860)]):
                k = pop(tl - 0.2 - 0.12 * i, 0.3)
                x = x0 + (540 - x0) * m
                conto(cv, x, 640, k * (1 - 0.15 * m), lab, CREMA, NAVY, w=240)
        else: conto(cv, W / 2, 640, 0.95, "A + B + C", CREMA, NAVY, hi=1.0, w=300)
        if tl > 1.5: chip(cv, W / 2, 490, "un solo tetto per tutti", GOLD, NAVY, k=pop(tl - 1.5, 0.3), size=32, ring=1.0)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: non tutto e' un deposito
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Non tutto è un deposito.", W / 2, 300, 80 * k, CREMA)
        riga(cv, 300, 520, "Conto", True, pop(tl - 0.3, 0.3))
        riga(cv, 780, 520, "Conto deposito", True, pop(tl - 0.5, 0.3))
        if tl > B1[sc] - 0.1:
            riga(cv, 300, 620, "Azioni", False, pop(tl - B1[sc] + 0.1, 0.3))
            riga(cv, 780, 620, "Obbligazioni", False, pop(tl - B1[sc] + 0.25, 0.3))
        figs(cv, t)
        if tl > B1[sc]: cloud_over(cv, marco, MX, t, SC[3] + B1[sc])
    elif sc == 4:                                  # passo 3: dividi la lista
        step_head(cv, 3, "DIVIDI", "depositi sì, titoli no", tl)
        k = pop(tl - 0.2, 0.35)
        if k > 0.5:
            rrect(cv, 300, 600, 420, 240, 30, SAGE); rrect(cv, 780, 600, 420, 240, 30, PANEL)
            rrect(cv, 780, 600, 420, 240, 30, RED, stroke=4)
            text(cv, "COPERTI", 300, 515, 34, NAVY); text(cv, "NON COPERTI", 780, 515, 34, RED)
            for i, s in enumerate(["Conto", "Conto deposito"]):
                if tl > 0.6 + 0.2 * i:
                    text(cv, s, 300, 585 + 65 * i, 36 * pop(tl - 0.6 - 0.2 * i, 0.25), NAVY, "Inter-SemiBold.otf")
            for i, s in enumerate(["Azioni", "Obbligazioni"]):
                if tl > 1.0 + 0.2 * i:
                    text(cv, s, 780, 585 + 65 * i, 36 * pop(tl - 1.0 - 0.2 * i, 0.25), CREMA, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "Ora sai cosa è", W / 2, 300, 80 * a, CREMA)
        text(cv, "al sicuro.", W / 2, 400, 96 * a, GOLD)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "conto · stipendio · rate · casa", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 920, 140, 50, GOLD, stroke=5)
        text(cv, "con cosa hai in banca:", W / 2, 357, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti dico cosa è coperto. E il PDF!", W / 2, 413, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salvalo per quando apri un conto", W / 2, 540, 32, GREY, "Inter-SemiBold.otf")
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
