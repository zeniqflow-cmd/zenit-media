# Reel "Metodo Zen #17 · Bilancio 2026 con l'AI: Segna, Chiedi, Controlla" (26/12/2026, esce il 29/12) - rig v3.2 (omino_rig.py).
# Pilastro AI. Direttive dello Stratega 24-25/12 (12 caselle, CTA con l'importo) e Osservatore 24/12 (l'anno in 12 caselle che si accendono).
# Numeri a schermo: 2026 e 12 caselle, nessun importo. La domanda all'AI e' stata provata davvero (saldi inventati, conti ricontrollati in Python).
# Uso: python3 reel_2026-12-26_bilancio_ai.py OUT.mp4
#      python3 reel_2026-12-26_bilancio_ai.py --snap CARTELLA 0.5,5.0,...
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
MX, SX = 290, 745
omino_rig.JUMP_HEIGHT = 70

# Marco e' gia' dentro il problema dal fotogramma 0: l'anno e' finito e le 12 caselle sono vuote.
marco = Character(MARCO, facing=1, timeline=[
    (0, "sad", 0), (B1[0], "surprised"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "idle", 0), (SC[2] + 1.2, "pleased"),
    (SC[3], "surprised", 0), (SC[3] + 1.6, "think"),
    (SC[4], "think", 0),
    (SC[5], "pleased", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0), (SC[1] + B1[1], "point"),
    (SC[2], "press_button", 0),
    (SC[3], "point_up", 0),
    (SC[4], "explain", 0),
    (SC[5], "idle", 0), (SC[5] + 0.05, "happy_jump"), (SC[5] + 0.05 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

CTA = "Commenta ZEN con quanto hai messo da parte: ti dico quanto fa al mese."
SUBS = [(SC[0], SC[0] + BEAT, "Nel 2026 hai risparmiato qualcosa?"),
        (SC[0] + BEAT, SC[1], "Conta i mesi in cui il saldo è salito."),
        (SC[1], SC[1] + BEAT, "Uno: segna il saldo di fine mese, senza nome né IBAN."),
        (SC[1] + BEAT, SC[2], "Il passo tre è il più importante."),
        (SC[2], SC[3], "Due: chiedi all'AI in quali mesi è salito."),
        (SC[3], SC[4], "Ma attenzione: l'AI può sbagliare i conti. Ricontrollali."),
        (SC[4], SC[5], "Tre: controlla il mese andato peggio e cerca il perché."),
        (SC[5], SC[6], "Ora sai da dove ripartire nel 2027."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo."),
        (SC[7], SC[8], CTA)]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {CTA: CTA.replace("ZEN", "zen"),
          "Nel 2026 hai risparmiato qualcosa?": "Nel duemilaventisei hai risparmiato qualcosa?",
          "Uno: segna il saldo di fine mese, senza nome né IBAN.": "Uno: segna il saldo di fine mese, senza nome né iban.",
          "Ora sai da dove ripartire nel 2027.": "Ora sai da dove ripartire nel duemilaventisette."}


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    ks = list(range(len(words) - 1, 0, -1))
    ks = [k for k in ks if words[k - 1][-1] in ":,?." and k >= 3] + ks      # meglio andare a capo dopo la punteggiatura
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
def chip(cv, x, y, s, col, fg, k=1.0, size=30, ring=0.0):
    if k <= 0.02: return
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    if ring > 0: rrect(cv, 0, 0, (w + 26) * ring, 78 * ring, 39 * ring, GOLD, stroke=6)
    rrect(cv, 0, 0, w, 56, 28, col); text(cv, s, 0, 0, size, fg, "Inter-SemiBold.otf")
    cv.restore()


MESI = ["GEN", "FEB", "MAR", "APR", "MAG", "GIU", "LUG", "AGO", "SET", "OTT", "NOV", "DIC"]
SU = [1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1]          # anno d'esempio: gli stessi mesi della prova fatta con l'AI (8 su 12)
PEGGIORE, SBAGLIATO = 7, 10                        # agosto e' il mese peggiore; a novembre l'AI sbaglia e si corregge


def freccia(cv, x, y, s, su, col):
    d = -1 if su else 1; p = skia.Path()
    p.moveTo(x, y + d * s); p.lineTo(x - 0.8 * s, y - d * 0.1 * s); p.lineTo(x - 0.3 * s, y - d * 0.1 * s); p.lineTo(x - 0.3 * s, y - d * s)
    p.lineTo(x + 0.3 * s, y - d * s); p.lineTo(x + 0.3 * s, y - d * 0.1 * s); p.lineTo(x + 0.8 * s, y - d * 0.1 * s); p.close()
    cv.drawPath(p, _paint(col))


def anno(cv, x, y, k=1.0, col=6, stato=None, saldo=None, ring=None):
    """l'anno in 12 caselle. stato[i]: None vuota, 1 saldo salito (GOLD), 0 sceso (RED); saldo[i] 0-1: riga del saldo segnata; ring: casella cerchiata"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    tw, th, g = 140, 112, 14; rows = 12 // col
    for i, m in enumerate(MESI):
        cx = (i % col - (col - 1) / 2) * (tw + g); cy = (i // col - (rows - 1) / 2) * (th + g)
        st = stato[i] if stato else None
        if st is None:
            rrect(cv, cx, cy, tw, th, 18, PANEL); rrect(cv, cx, cy, tw, th, 18, GREY, stroke=3)
            text(cv, m, cx, cy - 26, 32, CREMA)
            e = saldo[i] if saldo else 0
            if e > 0:
                p = skia.Path(); p.moveTo(cx - 44, cy + 22)
                for q in range(1, 9): p.lineTo(cx - 44 + 88 * e * q / 8, cy + 22 + (7 if q % 2 else -7))
                cv.drawPath(p, stroke_paint(GOLD, 5))
            else: text(cv, "?", cx, cy + 22, 44, GREY)
        else:
            rrect(cv, cx, cy, tw, th, 18, GOLD if st else RED)
            text(cv, m, cx, cy - 28, 32, NAVY if st else CREMA); freccia(cv, cx, cy + 22, 22, st, NAVY if st else CREMA)
        if ring == i: rrect(cv, cx, cy, tw + 16, th + 16, 24, CREMA, stroke=7)
    cv.restore()


def accese(n, solo_su=False):
    """le prime n caselle prendono il loro colore, una alla volta"""
    return [(SU[i] if (SU[i] or not solo_su) else None) if i < n else None for i in range(12)]


def telefono(cv, x, y, k, msg, sub):
    """chat con un assistente AI (nessun marchio)"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 860, 116, 30, PANEL); rrect(cv, 0, 0, 860, 116, 30, SAGE, stroke=4)
    rrect(cv, -350, 0, 96, 72, 18, SAGE); text(cv, "AI", -350, 0, 36, NAVY)
    text(cv, msg, -280, -22, 36, CREMA, "Inter-SemiBold.otf", align="l"); text(cv, sub, -280, 26, 30, GOLD, "Inter-SemiBold.otf", align="l")
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #17 · RISPARMIARE CON L'AI", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:                                    # l'anno e' finito, le caselle sono vuote
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        if tl < B1[sc]:
            text(cv, "Nel 2026 hai", W / 2, 245, max(1, 112 * a), CREMA)
            text(cv, "risparmiato qualcosa?", W / 2, 368, max(1, 92 * a), GOLD)
            anno(cv, W / 2, 585)
        else:                                      # risposta subito, netta
            b = pop(tl - B1[sc], 0.3)
            text(cv, "Conta i mesi", W / 2, 245, max(1, 112 * b), CREMA)
            text(cv, "in cui il saldo è salito.", W / 2, 368, max(1, 84 * b), GOLD)
            anno(cv, W / 2, 585, stato=accese(int((tl - B1[sc] - 0.2) / 0.13), solo_su=True))
        figs(cv, t)
        if tl < B1[sc]: cloud_over(cv, marco, MX, t, 0)
    elif sc == 1:                                  # passo 1, SEGNA
        step_head(cv, 1, "SEGNA", "il saldo di fine mese", tl)
        anno(cv, W / 2, 572, 0.76, saldo=[_clamp((tl - 0.4 - 0.16 * i) / 0.3) for i in range(12)])
        if tl > 1.6: chip(cv, W / 2, 712, "senza nome né IBAN", SAGE, NAVY, k=pop(tl - 1.6, 0.25), size=32)
        figs(cv, t)
    elif sc == 2:                                  # passo 2, CHIEDI
        step_head(cv, 2, "CHIEDI", "all'AI in quali mesi è salito", tl)
        telefono(cv, W / 2, 515, 0.95 * pop(tl - 0.15, 0.25) if tl > 0.15 else 0, "In quali mesi il saldo è salito?", "E in quale è sceso di più?")
        st = accese(int((tl - 0.9) / 0.11))
        if st[SBAGLIATO] is not None: st[SBAGLIATO] = 1        # qui l'AI sbaglia: si corregge nella scena dopo
        anno(cv, W / 2, 670, 0.68, stato=st, saldo=[1] * 12)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: l'AI puo' sbagliare, un mese si corregge
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.3)
        text(cv, "L'AI può sbagliare.", W / 2, 295, 100 * k, CREMA)
        ok = tl > 2.0
        if tl > 1.2: text(cv, "Ricontrolla i conti.", W / 2, 400, 84 * pop(tl - 1.2, 0.3), GOLD)
        st = list(SU); st[SBAGLIATO] = 0 if ok else 1
        anno(cv, W / 2, 585, stato=st, ring=SBAGLIATO if tl > 0.5 else None)
        figs(cv, t)
    elif sc == 4:                                  # passo 3, CONTROLLA (chiude il ciclo aperto)
        step_head(cv, 3, "CONTROLLA", "il mese andato peggio", tl)
        k = pop(tl - 0.15, 0.3) if tl > 0.15 else 0
        if k:
            cv.save(); cv.translate(250, 590); cv.scale(k, k)
            rrect(cv, 6, 9, 300, 230, 34, INK); rrect(cv, 0, 0, 300, 230, 34, RED); text(cv, "AGO", 0, -55, 72, CREMA); freccia(cv, 0, 45, 46, 0, CREMA)
            cv.restore()
        if tl > 1.3: text(cv, "Perché?", 710, 515, 84 * pop(tl - 1.3, 0.25), GOLD)
        for i, (x, s) in enumerate([(570, "vacanze"), (745, "auto"), (905, "regali")]):
            if tl > 1.7 + 0.2 * i: chip(cv, x, 620, s, CREMA, NAVY, size=36)
        if tl > 2.3: text(cv, "(anno d'esempio)", 710, 695, 28, GREY, "Inter-Regular.otf")
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "Sai da dove", W / 2, 250, 100 * a, CREMA)
        text(cv, "ripartire nel 2027.", W / 2, 365, 100 * a, GOLD)
        anno(cv, 285, 585, 0.62, col=4, stato=SU)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        chip(cv, W / 2, 560, "stipendio · spese · casa · AI", SAGE, NAVY, size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 940, 140, 50, GOLD, stroke=5)
        text(cv, "con quanto hai messo da parte nel 2026:", W / 2, 357, 40, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti dico quanto fa al mese.", W / 2, 413, 40, CREMA, "Inter-SemiBold.otf")
        chip(cv, W / 2, 545, "+ il PDF con le 12 caselle da compilare", SAGE, NAVY, size=32)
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
