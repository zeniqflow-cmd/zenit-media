# Reel "Metodo Zen #14 · Fine mese: Segna, Rimanda, Decidi" (23/12/2026, esce il 26/12) - rig v3.2 (omino_rig.py).
# DA LEZIONE: formazione/IDEE_REEL.md "La settimana rossa" (Schilbach, MIT 14.13, Lecture 21). Direttiva dello Stratega 22/12:
# lo studio si dice come prudenza ("puo' annebbiare"), non come certezza. Scena 0: aspettativa contro realta' (Osservatore 23/12).
# Numeri a schermo: 7 giorni e 100 EUR (soglia d'esempio dichiarata).
# Uso: python3 reel_2026-12-23_fine_mese.py OUT.mp4
#      python3 reel_2026-12-23_fine_mese.py --snap CARTELLA 0.5,5.0,...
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
MX, SX = 290, 745
omino_rig.JUMP_HEIGHT = 70

# Marco e' gia' dentro il problema dal fotogramma 0: fine mese, pila di fogli da firmare piu' alta di lui.
marco = Character(MARCO, facing=1, timeline=[
    (0, "sad", 0), (B1[0], "surprised"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "idle", 0), (SC[2] + B1[2], "think"),
    (SC[3], "think", 0), (SC[3] + 1.2, "sad"),
    (SC[4], "idle", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "surprised", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0), (SC[1] + B1[1], "point"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "idle", 0), (SC[3] + 1.2, "explain"),
    (SC[4], "explain", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "idle", 0), (SC[5] + 0.3, "happy_jump"), (SC[5] + 0.3 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Al verde a fine mese? Non firmare niente."),
        (SC[0] + BEAT, SC[1], "Le spese grosse? Dopo lo stipendio."),
        (SC[1], SC[1] + BEAT, "Uno: segna i 7 giorni prima dello stipendio."),
        (SC[1] + BEAT, SC[2], "La settimana rossa. Il tre è decisivo."),
        (SC[2], SC[2] + BEAT, "Due: rimanda le firme nuove."),
        (SC[2] + BEAT, SC[3], "Finiscono in una nota."),
        (SC[3], SC[4], "Ma attenzione: la preoccupazione può annebbiare le scelte."),
        (SC[4], SC[5], "Tre: decidi a stipendio arrivato, a mente fredda."),
        (SC[5], SC[6], "Metà della lista? A Sara non serve più."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo."),
        (SC[7], SC[8], "Commenta ZEN col giorno di paga: ti calcolo la settimana rossa.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Uno: segna i 7 giorni prima dello stipendio.": "Uno: segna i sette giorni prima dello stipendio.",
          "Commenta ZEN col giorno di paga: ti calcolo la settimana rossa.": "Commenta zen col giorno di paga: ti calcolo la settimana rossa."}


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    ks = list(range(len(words) - 1, 0, -1))
    ks = [k for k in ks if words[k - 1][-1] in ":,?."] + ks      # meglio andare a capo dopo la punteggiatura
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


def nuvoletta(cv, x, y, righe, k, col=PANEL, fg=CREMA, w=430, size=32):
    """risposta dell'intervista sopra il personaggio, con la punta verso il basso"""
    if k <= 0.02: return
    h = 40 + 46 * len(righe)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    p = skia.Path(); p.moveTo(-22, h / 2 - 2); p.lineTo(0, h / 2 + 30); p.lineTo(22, h / 2 - 2); p.close()
    cv.drawPath(p, _paint(col)); rrect(cv, 0, 0, w, h, 30, col)
    for i, r in enumerate(righe):
        text(cv, r, 0, -h / 2 + 43 + 46 * i, size, fg, "Inter-SemiBold.otf")
    cv.restore()


LISTA = ["Telefono a rate", "Abbonamento TV", "Divano nuovo", "Weekend fuori"]   # nota "da decidere"
TOLTE = (1, 3)                                      # meta' della lista: a Sara non servono piu'


def foglio(cv, x, y, w=190, h=26, col=CREMA):
    """un foglio della pila, visto di taglio"""
    rrect(cv, x + 3, y + 4, w, h, 5, INK); rrect(cv, x, y, w, h, 5, col)


def pila(cv, x, base, n, t):
    """pila di contratti da firmare: cresce fino a superare Marco in altezza"""
    for i in range(n):
        foglio(cv, x + 9 * math.sin(i * 2.3) + (1.5 * math.sin(t * 5) * i / 24), base - 14 - 27 * i, col=CREMA if i % 3 else (222, 214, 196))


def contratto(cv, x, y, k):
    """foglio con la riga della firma e il divieto sopra"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 6, 8, 170, 220, 14, INK); rrect(cv, 0, 0, 170, 220, 14, CREMA)
    for i, w in enumerate((120, 120, 90)): rrect(cv, -60 + w / 2, -75 + 28 * i, w, 9, 4, GREY)
    text(cv, "firma", -38, 48, 24, SLATE, "Inter-SemiBold.otf")
    cv.drawLine(-60, 74, 60, 74, stroke_paint(NAVY, 4))
    cv.drawCircle(0, 0, 92, stroke_paint(RED, 14)); cv.drawLine(-65, -65, 65, 65, stroke_paint(RED, 14))
    cv.restore()


def nota(cv, x, y, k, tl, esito=-1.0):
    """la nota di Sara: le voci entrano una alla volta; con esito > 0 due restano (segno) e due si cancellano"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 7, 9, 390, 262, 24, INK); rrect(cv, 0, 0, 390, 262, 24, CREMA)
    text(cv, "DA DECIDERE", 0, -97, 32, RED_D)
    f = font("Inter-SemiBold.otf", 30)
    for i, s in enumerate(LISTA):
        if tl < 0.2 + 0.2 * i: continue
        yy = -45 + 46 * i; via = i in TOLTE; e = _clamp((esito - 0.15 * i) / 0.25)
        text(cv, s, -125, yy, 30, GREY if via and e > 0.5 else NAVY, "Inter-SemiBold.otf", align="l")
        if via and e > 0: cv.drawLine(-130, yy, -130 + (f.measureText(s) + 10) * e, yy, stroke_paint(RED, 5))
        elif e > 0: check(cv, -155, yy, 26 * e, SAGE_D)
        if e <= 0 or via: cv.drawCircle(-155, yy, 6, _paint(RED if via and e > 0 else SLATE))
    cv.restore()


def moneta(cv, x, y, r):
    cv.drawCircle(x, y, r, _paint(GOLD)); cv.drawCircle(x, y, r * 0.8, stroke_paint(GOLD_D, 4))
    text(cv, "€", x, y, r * 1.05, NAVY)


def giorni(cv, y, rossi, k=1.0, righe=1, verdi=0.0):
    """i giorni prima dello stipendio (caselle) e la moneta del giorno di paga; rossi = quante caselle rosse (0-7)"""
    cell, gap = 78, 12; x0 = 145
    for r in range(righe):
        for i in range(7):
            x = x0 + i * (cell + gap); yy = y - (righe - 1 - r) * (cell + gap)
            ult = r == righe - 1; f = _clamp(rossi - i) if ult else 0
            rrect(cv, x, yy, cell, cell, 14, PANEL); rrect(cv, x, yy, cell, cell, 14, GREY, stroke=3)
            if f > 0: rrect(cv, x, yy, cell * f, cell * f, 14, RED)
    moneta(cv, 830, y, 52 * k)
    text(cv, "stipendio", 830, y + 82, 30, GOLD, "Inter-SemiBold.otf")


def pensiero(cv, x, y, s, k, t, fase):
    chip(cv, x, y + 7 * math.sin(t * 2.2 + fase), s, PANEL, CREMA, k=k, size=30)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #14 · ARRIVARE A FINE MESE", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: "e' solo una piccola rata" contro la pila
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        pila(cv, 530, GY, int(24 + 3 * _smooth(_clamp(tl / 1.2))), t)
        if tl < B1[sc]:
            text(cv, "Al verde a fine mese?", W / 2, 250, max(1, 88 * a), CREMA)
            text(cv, "Non firmare niente.", W / 2, 362, max(1, 96 * a), GOLD)
            nuvoletta(cv, MX, 555, ["Tanto è solo", "una piccola rata."], 1.0, col=CREMA, fg=NAVY, w=380, size=36)
        else:                                      # risposta subito, netta (Gianni 16/12)
            b = pop(tl - B1[sc], 0.3)
            text(cv, "Le spese grosse?", W / 2, 250, max(1, 88 * b), CREMA)
            text(cv, "Dopo lo stipendio.", W / 2, 362, max(1, 100 * b), GOLD)
            cloud_over(cv, marco, MX, t, SC[0] + B1[0])
            m = pop(tl - B1[sc] - 0.3, 0.3)
            if tl > B1[sc] + 0.3: moneta(cv, 800, 580, 66 * m); chip(cv, 800, 695, "prima lui", SAGE, NAVY, k=m, size=32)
        figs(cv, t)
    elif sc == 1:                                  # passo 1, SEGNA
        step_head(cv, 1, "SEGNA", "i 7 giorni prima dello stipendio", tl)
        giorni(cv, 610, 7 * _clamp((tl - 0.6) / 1.2), righe=2)
        if tl > B1[sc]: chip(cv, 415, 692, "settimana rossa", RED, CREMA, k=pop(tl - B1[sc], 0.3), size=32)
        figs(cv, t)
    elif sc == 2:                                  # passo 2, RIMANDA
        step_head(cv, 2, "RIMANDA", "niente firme nuove", tl)
        contratto(cv, 235, 570, 0.85 * pop(tl - 0.3, 0.3))
        chip(cv, 235, 705, "oltre 100 € (esempio)", PANEL, CREMA, k=pop(tl - 0.9, 0.3) if tl > 0.9 else 0, size=28)
        if tl > B1[sc] - 0.3: nota(cv, SX, 605, pop(tl - B1[sc] + 0.3, 0.3), tl - B1[sc] + 0.3)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: prudenza, non certezza
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "La preoccupazione", W / 2, 295, 92 * k, CREMA)
        text(cv, "può annebbiare le scelte.", W / 2, 400, 74 * k, GOLD)
        if tl > 1.6: chip(cv, SX, 510, "da una lezione del MIT", SAGE, NAVY, k=pop(tl - 1.6, 0.3), size=30)
        for i, (s, x, y) in enumerate([("affitto", 170, 610), ("bolletta", 400, 575), ("quella rata…", 300, 690)]):
            if tl > 0.4 + 0.25 * i: pensiero(cv, x, y, s, pop(tl - 0.4 - 0.25 * i, 0.3), t, i * 2)
        figs(cv, t)
    elif sc == 4:                                  # passo 3, DECIDI (chiude il ciclo aperto)
        step_head(cv, 3, "DECIDI", "a stipendio arrivato", tl)
        m = pop(tl - 0.3, 0.35) if tl > 0.3 else 0
        if m > 0: moneta(cv, 260, 590, 78 * m); chip(cv, 260, 712, "stipendio arrivato", SAGE, NAVY, k=m, size=30)
        nota(cv, SX, 605, pop(tl - 0.2, 0.3) if tl > 0.2 else 0, 9, esito=tl - B1[sc])
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "Metà della lista?", W / 2, 250, 88 * a, CREMA)
        text(cv, "Non le serve più.", W / 2, 358, 98 * a, GOLD)
        nota(cv, 275, 590, 1.0, 9, esito=9)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "stipendio · rate · casa · AI", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 920, 140, 50, GOLD, stroke=5)
        text(cv, "con il tuo giorno di paga:", W / 2, 357, 36, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti calcolo la settimana rossa. E il PDF!", W / 2, 413, 36, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salvalo per la fine del mese", W / 2, 540, 32, GREY, "Inter-SemiBold.otf")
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
