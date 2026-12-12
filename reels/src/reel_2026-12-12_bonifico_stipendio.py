# Reel "Metodo Zen #2: Scegli, Programma, Dimentica" (12/12/2026) - rig v3.2 (reels/src/omino_rig.py).
# Metodo: il bonifico del giorno dello stipendio in 3 passi. Sara usa il metodo e lo spiega,
# Marco risparmia "quello che avanza" (serve solo a rendere visibile il risultato).
# Nessun dato numerico nel video: solo "#2" della serie e i numeri dei passi.
# Uso: python3 reel_2026-12-12_bonifico_stipendio.py OUT.mp4
#      python3 reel_2026-12-12_bonifico_stipendio.py --snap CARTELLA 1.0,5.0,...
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SLATE, INK,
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
    (0, "count_coins"), (B1[0], "sad"),
    (SC[1], "think", 0), (SC[1] + B1[1], "pleased"),
    (SC[2], "think", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + B1[3], "think"),
    (SC[4], "think", 0), (SC[4] + B1[4], "pleased"), (SC[4] + B2[4], "surprised"),
    (SC[5], "pleased", 0),
    (SC[6], "idle", 0), (SC[6] + 0.3, "sad"),
    (SC[7], "think", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (B1[0], "explain"),
    (SC[1], "point_up", 0), (SC[1] + B1[1], "explain"),
    (SC[2], "idle", 0), (SC[2] + 0.2, "press_button"), (SC[2] + B1[2], "explain"),
    (SC[3], "explain", 0), (SC[3] + B1[3], "point"),
    (SC[4], "point_up", 0), (SC[4] + B1[4], "explain"), (SC[4] + B2[4], "pleased"),
    (SC[5], "point_up", 0),
    (SC[6], "idle", 0), (SC[6] + 0.3, "happy_jump"), (SC[6] + 0.3 + 1.2, "happy"),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Risparmi quello che avanza a fine mese?"),
        (SC[0] + BEAT, SC[1], "3 passi. Il terzo quasi tutti lo saltano."),
        (SC[1], SC[1] + BEAT, "Passo 1: scegli una cifra che non ti pesa."),
        (SC[1] + BEAT, SC[2], "Piccola va benissimo. Conta partire."),
        (SC[2], SC[2] + BEAT, "Passo 2: programma un bonifico automatico."),
        (SC[2] + BEAT, SC[3], "Il giorno dopo lo stipendio, su un conto a parte."),
        (SC[3], SC[3] + BEAT, "Ma attenzione: se quei soldi li vedi ogni giorno…"),
        (SC[3] + BEAT, SC[4], "…prima o poi trovi un motivo per spenderli."),
        (SC[4], SC[4] + BEAT, "Passo 3, quello che tutti saltano: dimenticalo."),
        (SC[4] + BEAT, SC[4] + 2 * BEAT, "Niente carta, fuori dalla schermata dell'app."),
        (SC[4] + 2 * BEAT, SC[5], "Lo riapri solo per alzare la cifra."),
        (SC[5], SC[6], "Scegli, programma, dimentica. Salvalo."),
        (SC[6], SC[7], "Lei ha già risparmiato. Lui aspetta che avanzi."),
        (SC[7], SC[8], "Tu come risparmi? Scrivi A o B.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
# testo letto dalla voce (tools: reels/src/voce_reel.py), quando diverso dal sottotitolo
SPOKEN = {"3 passi. Il terzo quasi tutti lo saltano.": "Tre passi. Il terzo, quasi tutti lo saltano.",
          "Passo 1: scegli una cifra che non ti pesa.": "Passo uno: scegli una cifra che non ti pesa.",
          "Passo 2: programma un bonifico automatico.": "Passo due: programma un bonifico automatico.",
          "Passo 3, quello che tutti saltano: dimenticalo.": "Passo tre, quello che tutti saltano: dimenticalo.",
          "Tu come risparmi? Scrivi A o B.": "E tu, come risparmi? Scrivi A, oppure B."}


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


def wallet(cv, x, y, tl):
    """portafoglio aperto e vuoto, con le tasche girate (gancio)"""
    k = pop(tl, 0.35)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 300, 190, 26, (122, 84, 62)); rrect(cv, 0, -20, 260, 110, 16, (96, 64, 46))
    rrect(cv, 0, 55, 300, 80, 20, (140, 98, 72))
    text(cv, "FINE MESE", 0, 55, 34, CREMA)
    cv.restore()


def calendar(cv, x, y, tl):
    """due giorni: STIPENDIO -> BONIFICO (giorno dopo), e la ripetizione OGNI MESE"""
    cw, ch = 300, 220
    for i, (lab, col, fg) in enumerate([("STIPENDIO", PANEL, CREMA), ("BONIFICO", GOLD, NAVY)]):
        ti = tl - 0.3 - 0.45 * i
        if ti <= 0: continue
        k = pop(ti, 0.3); cx = x - 210 + 420 * i
        cv.save(); cv.translate(cx, y); cv.scale(k, k)
        rrect(cv, 0, 0, cw, ch, 26, col); rrect(cv, 0, 0, cw, ch, 26, CREMA, stroke=5)
        rrect(cv, 0, -ch / 2 + 32, cw, 64, 0, RED_D if i == 0 else GOLD_D)
        text(cv, "GIORNO" if i == 0 else "GIORNO DOPO", 0, -ch / 2 + 32, 26, CREMA, "Inter-SemiBold.otf")
        text(cv, lab, 0, 40, 40, fg)
        if i == 1: check(cv, 0, 92, 30, NAVY)
        cv.restore()
    if tl > 0.6:                                   # freccia tra i due giorni
        a = _smooth(_clamp((tl - 0.6) / 0.3)); x0, x1 = x - 50, x - 50 + 100 * a
        cv.drawLine(x0, y, x1, y, stroke_paint(GOLD, 10))
        if a > 0.95:
            p = skia.Path(); p.moveTo(x1 + 14, y); p.lineTo(x1 - 10, y - 18); p.lineTo(x1 - 10, y + 18); p.close()
            cv.drawPath(p, _paint(GOLD))


def balance_phone(cv, x, y, tl):
    """app della banca: il conto risparmi in prima pagina, con l'occhio aperto"""
    pw, ph = 380, 250
    k = 0.8 * pop(tl, 0.35)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, pw, ph, 36, (14, 20, 36)); rrect(cv, 0, 0, pw - 22, ph - 22, 28, (238, 234, 226))
    spaced(cv, "LA TUA APP", 0, -ph / 2 + 44, 20, GREY, 0.2, "Inter-SemiBold.otf")
    text(cv, "Risparmi", -60, -5, 40, NAVY)
    text(cv, "sempre in vista", -60, 50, 28, SLATE, "Inter-SemiBold.otf")
    # occhio
    ex, ey = 120, 15
    p = skia.Path(); p.moveTo(ex - 50, ey); p.quadTo(ex, ey - 42, ex + 50, ey); p.quadTo(ex, ey + 42, ex - 50, ey); p.close()
    cv.drawPath(p, _paint(CREMA)); cv.drawPath(p, stroke_paint(NAVY, 6))
    rrect(cv, ex, ey, 34, 34, 17, NAVY)
    cv.restore()


def safe_box(cv, x, y, tl):
    """conto a parte: cassetta che si chiude con il lucchetto"""
    bw, bh = 320, 150
    k = pop(tl - 0.2, 0.35)
    if tl <= 0.2: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 20, bw, bh, 24, SLATE); rrect(cv, 0, 20, bw, bh, 24, CREMA, stroke=5)
    text(cv, "CONTO A PARTE", 0, 30, 32, CREMA)
    # coperchio che si chiude
    close = _smooth(_clamp((tl - 0.6) / 0.4))
    cv.save(); cv.translate(-bw / 2, -bh / 2 + 20); cv.rotate(-55 * (1 - close))
    rrect(cv, bw / 2, -22, bw + 16, 48, 16, GOLD_D); rrect(cv, bw / 2, -22, bw + 16, 48, 16, CREMA, stroke=4)
    cv.restore()
    if close > 0.98:                               # lucchetto
        a = pop(tl - 1.0, 0.25)
        cv.save(); cv.translate(0, -bh / 2 + 30); cv.scale(a, a)
        cv.drawArc(skia.Rect.MakeXYWH(-26, -62, 52, 60), 180, 180, False, stroke_paint(CREMA, 10))
        rrect(cv, 0, -8, 76, 60, 12, GOLD); rrect(cv, 0, -10, 12, 22, 6, NAVY)
        cv.restore()
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #2", W / 2, 130, 24, GOLD, 0.3, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio + promessa + ciclo aperto
        spaced(cv, "IL BONIFICO DEL GIORNO DELLO STIPENDIO", W / 2, 215, 26, SAGE, 0.18)
        a = _ease_out(_clamp(tl / 0.4)) * (1 + impact(tl - 0.4, 0.06, rise=0.06, decay=7, freq=12))
        text(cv, "Risparmi quello", W / 2, 320, max(1, 96 * a), CREMA)
        text(cv, "che avanza?", W / 2, 425, max(1, 96 * a), GOLD)
        if tl > B1[sc]: tag(cv, W / 2, 570, ("IL METODO IN 3 PASSI" if VOCE else "3 PASSI IN 30 SECONDI"), True, GOLD, 34 * pop(tl - B1[sc], 0.3))
        figs(cv, t)
        if tl > B1[sc]: cloud_over(cv, marco, MX, t, B1[sc] + 0.3)
    elif sc == 1:                                  # passo 1: scegli
        step_head(cv, 1, "SCEGLI", "una cifra piccola", tl)
        if tl > 0.5:
            for i, (dx, r) in enumerate([(-200, 70), (0, 54), (180, 38)]):
                if tl > 0.5 + 0.15 * i: coin(cv, W / 2 + dx, 560, r * pop(tl - 0.5 - 0.15 * i, 0.3))
        if tl > B1[sc]:                              # la piccola e' quella giusta
            a = pop(tl - B1[sc], 0.3)
            rrect(cv, W / 2 + 180, 560, 108 * a, 108 * a, 54 * a, CREMA, stroke=6)
            check(cv, W / 2 + 180 + 70, 500, 34 * a, GOLD)
            text(cv, "che non ti pesa", W / 2, 670, 36 * a, CREMA, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 2:                                  # passo 2: programma
        step_head(cv, 2, "PROGRAMMA", "il bonifico automatico", tl)
        calendar(cv, W / 2, 590, tl)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: ma attenzione
        spaced(cv, "MA ATTENZIONE…", W / 2, 215, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Se lo vedi,", W / 2, 310, 92 * k, CREMA)
        if tl > 0.35: text(cv, "lo spendi.", W / 2, 410, 92 * pop(tl - 0.35, 0.3), RED)
        if tl > 0.5: balance_phone(cv, W / 2, 595, tl - 0.5)
        figs(cv, t)
    elif sc == 4:                                  # passo 3: dimentica -> chiude il ciclo
        step_head(cv, 3, "DIMENTICA", "il conto dei risparmi", tl, " · QUELLO CHE TUTTI SALTANO")
        safe_box(cv, W / 2, 560, tl)
        if B1[sc] <= tl < B2[sc]:
            tag(cv, 190, 580, "SENZA CARTA", False, size=30)
            if tl > B1[sc] + 0.3: tag(cv, 885, 580, "FUORI DALL'APP", False, size=30)
        elif tl >= B2[sc]:
            tag(cv, W / 2, 695, "LO RIAPRI SOLO PER ALZARE LA CIFRA", True, GOLD, int(30 * pop(tl - B2[sc], 0.3)) + 1)
        figs(cv, t)
    elif sc == 5:                                  # riepilogo del metodo
        spaced(cv, "IL METODO IN 3 PASSI", W / 2, 215, 30, SAGE, 0.3)
        rows = [("1", "Scegli", "una cifra piccola"), ("2", "Programma", "dopo lo stipendio"), ("3", "Dimentica", "conto a parte")]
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
        text(cv, "Fine mese:", W / 2, 300, 80 * a, CREMA)
        text(cv, "hai già risparmiato.", W / 2, 400, 80 * a, GOLD)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
        cloud_over(cv, marco, MX, t, SC[6] + 0.5)
    else:                                          # CTA
        a = pop(tl)
        text(cv, "Tu come risparmi?", W / 2, 240, 76 * a, CREMA)
        text(cv, "A prima  ·  B quello che avanza", W / 2, 335, 46 * a, GOLD, "Inter-SemiBold.otf")
        rrect(cv, W / 2, 470, 800, 110, 55, GOLD, stroke=5)
        text(cv, "Commenta ZEN per il regalo", W / 2, 470, 44, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salva e segui @zeni_thdigital", W / 2, 585, 40, SAGE, "Inter-SemiBold.otf")
        text(cv, "Prossimo Metodo Zen: ETF o mutuo?", W / 2, 650, 32, GREY, "Inter-SemiBold.otf")
        figs(cv, t)
    subtitle(cv, t)
    text(cv, "Prima del bonifico viene il fondo emergenze.", W / 2, 1680, 25, GREY, "Inter-Regular.otf")
    text(cv, "Esempio didattico. Non è consulenza finanziaria.", W / 2, 1715, 25, GREY, "Inter-Regular.otf")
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
