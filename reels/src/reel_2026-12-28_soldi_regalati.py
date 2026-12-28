# Reel "Metodo Zen #19 · I soldi della nonna?: Versa, Dividi, Sposta" (28/12/2026, esce il 31/12) - rig v3.2 (omino_rig.py).
# Soldi regalati a Natale. Direttive dello Stratega 25 e 27/12: gancio dell'Osservatore, busta in mano nel primo fotogramma,
# risposta entro 3 s, nessuna percentuale imposta, entrate in dissolvenza. Nessun importo a schermo.
# Uso: python3 reel_2026-12-28_soldi_regalati.py OUT.mp4
#      python3 reel_2026-12-28_soldi_regalati.py --snap CARTELLA 0.5,5.0,...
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

# Marco e' gia' dentro il problema dal fotogramma 0: busta della nonna in mano, gia' vuota, i soldi volano via.
marco = Character(MARCO, facing=1, timeline=[
    (0, "surprised", 0), (B1[0], "think"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "think", 0), (SC[2] + B1[2], "pleased"),
    (SC[3], "surprised", 0), (SC[3] + 1.5, "pleased"),
    (SC[4], "think", 0), (SC[4] + 1.8, "pleased"),
    (SC[5], "surprised", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0), (SC[1] + B1[1], "point"),
    (SC[2], "explain", 0),
    (SC[3], "explain", 0),
    (SC[4], "explain", 0),
    (SC[5], "idle", 0), (SC[5] + 0.05, "happy_jump"), (SC[5] + 0.05 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

CTA = "Commenta ZEN con quanto hai ricevuto: ti divido la cifra in tre."
SUBS = [(SC[0], SC[0] + BEAT, "I soldi della nonna? Spariscono sempre."),
        (SC[0] + BEAT, SC[1], "Dividili in tre prima di spenderli."),
        (SC[1], SC[1] + BEAT, "Uno: versa i contanti sul conto, non nel portafoglio."),
        (SC[1] + BEAT, SC[2], "Il passo tre mette i soldi al sicuro."),
        (SC[2], SC[2] + BEAT, "Due: dividi la cifra in tre parti."),
        (SC[2] + BEAT, SC[3], "Una da spendere, una per un obiettivo, una per gli imprevisti."),
        (SC[3], SC[4], "Ma attenzione: la prima va spesa, senza sensi di colpa."),
        (SC[4], SC[5], "Tre: sposta subito le altre due su un conto a parte."),
        (SC[5], SC[6], "A febbraio Sara ha ancora i suoi soldi."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo."),
        (SC[7], SC[8], CTA)]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {CTA: CTA.replace("ZEN", "zen")}


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    ks = list(range(len(words) - 1, 0, -1))
    ks = [k for k in ks if (words[k - 1][-1] in ":,?." or words[k] == "su") and k >= 3] + ks      # meglio andare a capo dopo la punteggiatura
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
BLU = (62, 84, 134)
CARTA = (222, 214, 196)
PARTI = [("da spendere", GOLD, NAVY), ("obiettivo", SAGE, NAVY), ("imprevisti", CREMA, NAVY)]


def chip(cv, x, y, s, col, fg, size=32):
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    rrect(cv, x, y, w, size + 28, (size + 28) / 2, col); text(cv, s, x, y, size, fg, "Inter-SemiBold.otf")


def banconota(cv, x, y, s=1.0, rot=0.0):
    """banconota generica, senza cifra"""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    rrect(cv, 0, 0, 120, 66, 9, SAGE_D); rrect(cv, 0, 0, 108, 54, 6, SAGE); cv.drawCircle(0, 0, 21, _paint(CREMA)); text(cv, "€", 0, 0, 30, NAVY)
    cv.restore()


def busta(cv, x, y, s, col, fg, scritta, piena=True, rot=0.0, size=34):
    """busta con le banconote che spuntano (piena) oppure aperta e vuota"""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    dietro = tuple(int(c * 0.8) for c in col)
    rrect(cv, 6, 8, 280, 176, 16, INK)
    if not piena:                                  # linguetta aperta verso l'alto
        p = skia.Path(); p.moveTo(-138, -80); p.lineTo(0, -168); p.lineTo(138, -80); p.close(); cv.drawPath(p, _paint(dietro))
    rrect(cv, 0, 0, 280, 176, 16, dietro)
    if piena:
        for dx, r in ((-62, -6), (4, 3), (66, 8)):
            cv.save(); cv.translate(dx, -84); cv.rotate(r); rrect(cv, 0, 0, 74, 96, 8, SAGE_D); rrect(cv, 0, 0, 62, 84, 6, (170, 192, 176)); text(cv, "€", 0, -16, 34, NAVY); cv.restore()
    p = skia.Path(); p.moveTo(-140, -56); p.lineTo(0, 6); p.lineTo(140, -56); p.lineTo(140, 72)
    p.quadTo(140, 88, 124, 88); p.lineTo(-124, 88); p.quadTo(-140, 88, -140, 72); p.close(); cv.drawPath(p, _paint(col))
    for d in (-1, 1): cv.drawLine(136 * d, -54, 0, 6, stroke_paint(dietro, 4))
    text(cv, scritta, 0, 46, size, fg)
    cv.restore()


def tre_buste(cv, y, s, tempi, xs=(200, 540, 880)):
    """le tre parti; tempi: opacita' di ognuna"""
    for (nome, col, fg), x, a in zip(PARTI, xs, tempi):
        if a > 0:
            with fade(cv, a, 16): busta(cv, x, y, s, col, fg, nome, size=38)


def portafoglio(cv, x, y, s, col=(122, 84, 62)):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    rrect(cv, 6, 8, 270, 176, 26, INK); rrect(cv, 0, 0, 270, 176, 26, col); rrect(cv, 0, 0, 246, 152, 18, (156, 112, 86), stroke=4)
    rrect(cv, 92, 6, 106, 62, 20, (98, 66, 48)); cv.drawCircle(66, 6, 11, _paint(GOLD))
    cv.restore()


def telefono(cv, x, y, titolo, k):
    """il conto visto dall'app: la barra sale quando si versa la busta. k 0-1"""
    rrect(cv, x + 6, y + 8, 300, 230, 30, INK); rrect(cv, x, y, 300, 230, 30, CREMA); rrect(cv, x, y - 78, 300 - 24, 50, 16, BLU)
    text(cv, titolo, x, y - 78, 32, CREMA, "Inter-SemiBold.otf")
    text(cv, "saldo", x - 118, y - 14, 30, SLATE, "Inter-SemiBold.otf", align="l")
    rrect(cv, x, y + 44, 240, 46, 23, CARTA); w = 60 + 150 * k; rrect(cv, x - 115 + w / 2, y + 44, w, 36, 18, SAGE_D)


def freccia(cv, x0, x1, y, col=GOLD):
    cv.drawLine(x0, y, x1, y, stroke_paint(col, 12)); p = skia.Path(); p.moveTo(x1 - 26, y - 26); p.lineTo(x1, y); p.lineTo(x1 - 26, y + 26)
    cv.drawPath(p, stroke_paint(col, 12))


def riquadro(cv, x, y, w, h, titolo, col, fg):
    rrect(cv, x, y, w, h, 28, PANEL); rrect(cv, x, y - h / 2 + 34, w, 68, 28, col); rrect(cv, x, y, w, h, 28, col, stroke=4)
    text(cv, titolo, x, y - h / 2 + 34, 34, fg)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #19 · SOLDI REGALATI", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:                                    # la busta della nonna in mano a Marco e' vuota, i soldi volano via
        u = tl - B1[0]
        if u < 0:
            text(cv, "I soldi della nonna?", W / 2, 245, 104, CREMA)
            text(cv, "Spariscono sempre.", W / 2, 368, 104, GOLD)
            for i in range(5):                     # banconote in volo, gia' presenti al primo fotogramma
                q = (0.22 * i + 0.42 * tl + 0.1) % 1.0
                with fade(cv, min(1, (1 - q) * 4, q * 8)):
                    banconota(cv, 440 + 560 * q, 800 - 330 * q + 34 * math.sin(6 * q + i), 1.0, -18 + 40 * math.sin(4 * q + 2 * i))
        else:                                      # risposta subito, netta
            with fade(cv, u / 0.2): text(cv, "Dividili in tre", W / 2, 245, 116, CREMA)
            with fade(cv, (u - 0.1) / 0.2): text(cv, "prima di spenderli.", W / 2, 368, 100, GOLD)
            tre_buste(cv, 610, 0.98, [(u - 0.25 - 0.18 * i) / 0.22 for i in range(3)])
        figs(cv, t)
        if u < 0:
            j = marco.joints(t, MX, GY, SCALE); px, py = max(j["tipL"], j["tipR"], key=lambda q: q[0])
            busta(cv, px + 25, py - 18, 0.72, CREMA, NAVY, "da nonna", piena=False, rot=6 + 2 * math.sin(3 * t), size=46)
    elif sc == 1:                                  # passo 1, VERSA
        step_head(cv, 1, "VERSA", "sul conto, non nel portafoglio", tl)
        k = _smooth(_clamp((tl - 0.6) / 0.9))
        telefono(cv, W / 2, 605, "il tuo conto", k)
        with fade(cv, 1 - max(0, k - 0.75) * 4): busta(cv, 190 + 150 * k, 620, 0.88 - 0.3 * k, CREMA, NAVY, "da nonna", size=42)
        portafoglio(cv, 890, 615, 0.9)
        with fade(cv, (tl - 1.7) / 0.25):
            cv.drawLine(790, 525, 990, 705, stroke_paint(RED, 18)); cv.drawLine(990, 525, 790, 705, stroke_paint(RED, 18))
        figs(cv, t)
    elif sc == 2:                                  # passo 2, DIVIDI: le buste arrivano quando la voce le nomina
        step_head(cv, 2, "DIVIDI", "la cifra in tre parti", tl)
        d = SC[3] - SC[2] - B1[2]
        tre_buste(cv, 620, 1.06, [(tl - B1[2] - q * d) / 0.22 for q in (0.0, 0.25, 0.55)])
        with fade(cv, 1 - (tl - B1[2] + 0.2) / 0.2): busta(cv, W / 2, 620, 1.06, CREMA, NAVY, "da nonna", size=42)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: una parte e' fatta per essere spesa
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, (222, 140, 122), 0.25, "InterDisplay-Bold.otf")
        with fade(cv, tl / 0.25): text(cv, "La prima va spesa.", W / 2, 295, 104, CREMA)
        with fade(cv, (tl - 1.6) / 0.25): text(cv, "Senza sensi di colpa.", W / 2, 405, 88, GOLD)
        busta(cv, 270, 640, 1.05, GOLD, NAVY, "da spendere", size=38)
        for i, (s, y) in enumerate((("una cena", 545), ("un concerto", 625), ("un paio di scarpe", 705))):
            with fade(cv, (tl - 0.5 - 0.4 * i) / 0.25): chip(cv, 745, y, s, PANEL, CREMA, 36)
        figs(cv, t)
    elif sc == 4:                                  # passo 3, SPOSTA (chiude il ciclo aperto)
        step_head(cv, 3, "SPOSTA", "le altre due, subito", tl)
        riquadro(cv, 255, 610, 400, 270, "conto di ogni giorno", BLU, CREMA); riquadro(cv, 775, 610, 520, 270, "conto a parte", GOLD, NAVY)
        busta(cv, 145, 665, 0.58, GOLD, NAVY, "da spendere", size=42)
        for i, (x0, x1) in enumerate(((270, 655), (365, 895))):
            q = _smooth(_clamp((tl - 0.9 - 0.45 * i) / 0.7)); nome, col, fg = PARTI[i + 1]
            busta(cv, x0 + (x1 - x0) * q, 665 - 26 * math.sin(math.pi * q), 0.58 + 0.17 * q, col, fg, nome, size=42)
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        with fade(cv, tl / 0.2): text(cv, "A febbraio", W / 2, 250, 104, CREMA)
        with fade(cv, (tl - 0.15) / 0.2): text(cv, "Sara ha ancora i soldi.", W / 2, 370, 92, GOLD)
        for i, x in enumerate((150, 400)):
            nome, col, fg = PARTI[i + 1]; busta(cv, x, 610, 0.82, col, fg, nome, size=40)
            with fade(cv, (tl - 0.4 - 0.2 * i) / 0.2): cv.drawCircle(x + 98, 552, 32, _paint(NAVY)); check(cv, x + 98, 552, 40, GOLD)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        with fade(cv, tl / 0.2): text(cv, "Ogni giorno", W / 2, 320, 90, CREMA)
        with fade(cv, (tl - 0.15) / 0.2): text(cv, "un metodo nuovo.", W / 2, 425, 86, GOLD)
        with fade(cv, (tl - 0.3) / 0.2): chip(cv, W / 2, 570, "stipendio · spese · casa · AI", SAGE, NAVY, 34)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        with fade(cv, tl / 0.2): text(cv, "Commenta ZEN", W / 2, 215, 100, GOLD)
        text(cv, "con quanto hai ricevuto:", W / 2, 312, 46, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti divido la cifra in tre.", W / 2, 372, 46, CREMA, "Inter-SemiBold.otf")
        tre_buste(cv, 540, 0.8, [9, 9, 9], (250, 540, 830))
        with fade(cv, (tl - 0.6) / 0.25): chip(cv, W / 2, 675, "+ il PDF: le tre buste da compilare", SAGE, NAVY, 34)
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
