# Reel "Metodo Zen #16 · Palestra: Conta, Dividi, Disdici" (25/12/2026, esce il 28/12) - rig v3.2 (omino_rig.py).
# Da lezione MIT 14.13 n. 5 (IDEE_REEL.md). Direttiva 2 dello Stratega 24/12 (prove gratis nel passo 1) e Osservatore 25/12 (pulsanti A/B a meta').
# Numeri a schermo: 40 EUR al mese e 20 EUR a ingresso (cifre d'esempio dichiarate).
# Uso: python3 reel_2026-12-25_palestra.py OUT.mp4
#      python3 reel_2026-12-25_palestra.py --snap CARTELLA 0.5,5.0,...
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
MIN_SCENE = {2: 3.7, 3: 4.0}                            # respiro dopo la domanda: tempo per scegliere A o B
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

# Marco e' gia' dentro il problema dal fotogramma 0: tessera pagata, calendario quasi vuoto, manubrio impolverato.
marco = Character(MARCO, facing=1, timeline=[
    (0, "sad", 0), (B1[0], "surprised"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "idle", 0), (SC[2] + 1.6, "surprised"),
    (SC[3], "think", 0),
    (SC[4], "idle", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "surprised", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0), (SC[1] + B1[1], "point"),
    (SC[2], "explain", 0), (SC[2] + 1.6, "pleased"),
    (SC[3], "explain", 0),
    (SC[4], "explain", 0), (SC[4] + B1[4], "pleased"),
    (SC[5], "idle", 0), (SC[5] + 0.05, "happy_jump"), (SC[5] + 0.05 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

CTA = "Commenta ZEN con quanto paghi e quante volte ci vai: ti dico il costo a ingresso."
SUBS = [(SC[0], SC[0] + BEAT, "Paghi la palestra e non ci vai?"),
        (SC[0] + BEAT, SC[1], "Dividi il prezzo per le volte che ci vai."),
        (SC[1], SC[1] + BEAT, "Uno: conta gli abbonamenti, prove gratis comprese."),
        (SC[1] + BEAT, SC[2], "Il passo tre lo rimandi sempre."),
        (SC[2], SC[3], "Due: dividi il costo per gli ingressi del mese."),
        (SC[3], SC[4], "Ma tu ci vai, o la paghi e basta?"),
        (SC[4], SC[4] + BEAT, "Tre: quello che non usi, disdicilo oggi."),
        (SC[4] + BEAT, SC[5], "Non il mese prossimo."),
        (SC[5], SC[6], "Sara paga solo quello che usa."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo."),
        (SC[7], SC[8], CTA)]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {CTA: CTA.replace("ZEN", "zen")}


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


def tessera(cv, x, y, k=1.0, s=1.0, scritta="PALESTRA", col=GOLD, rot=0.0):
    """tessera dell'abbonamento"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(k * s, k * s)
    rrect(cv, 6, 8, 310, 190, 24, INK); rrect(cv, 0, 0, 310, 190, 24, col)
    text(cv, scritta, 0, -50, 40, NAVY)
    manubrio(cv, 0, 25, 0.42, NAVY, NAVY)
    cv.restore()


def manubrio(cv, x, y, s=1.0, c1=SLATE, c2=GREY):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    rrect(cv, 0, 0, 200, 18, 9, c2)
    for d in (-1, 1):
        rrect(cv, 78 * d, 0, 30, 104, 10, c1); rrect(cv, 110 * d, 0, 24, 74, 10, c1)
    cv.restore()


def ragnatela(cv, x, y, s=1.0):
    """ragnatela sul manubrio: non lo usa nessuno"""
    p = stroke_paint(CREMA, 2.5)
    for a in (0, 30, 60, 90):
        r = math.radians(a); cv.drawLine(x, y, x + 62 * s * math.cos(r), y - 62 * s * math.sin(r), p)
    for q in (24, 42, 58):
        pt = skia.Path()
        for i, a in enumerate((0, 30, 60, 90)):
            r = math.radians(a); X, Y = x + q * s * math.cos(r), y - q * s * math.sin(r)
            pt.moveTo(X, Y) if i == 0 else pt.lineTo(X, Y)
        cv.drawPath(pt, p)


def calendario(cv, x, y, k=1.0, s=1.0, segni=2.0, titolo="INGRESSI"):
    """un mese a caselle; solo due giorni segnati"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k * s, k * s)
    rrect(cv, 6, 8, 330, 230, 20, INK); rrect(cv, 0, 0, 330, 230, 20, CREMA)
    rrect(cv, 0, -89, 330, 52, 20, RED); rrect(cv, 0, -74, 330, 22, 0, RED)
    text(cv, titolo, 0, -88, 28, CREMA)
    for i in range(28):
        xx, yy = -129 + 43 * (i % 7), -38 + 40 * (i // 7)
        rrect(cv, xx, yy, 34, 32, 6, (222, 214, 196))
        n = {4: 0, 16: 1}.get(i)
        if n is not None:
            e = _clamp((segni - n) / 0.6)
            if e > 0: rrect(cv, xx, yy, 34 * e, 32 * e, 6, SAGE); check(cv, xx, yy, 24 * e, NAVY)
    cv.restore()


VOCI = [("Palestra", None), ("Film e serie", None), ("App", None), ("Prova gratis", "poi si paga")]


def elenco(cv, x, y, k, quanti):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 7, 9, 620, 262, 24, INK); rrect(cv, 0, 0, 620, 262, 24, CREMA)
    for i, (s, nota) in enumerate(VOCI):
        yy = -92 + 61 * i; e = _clamp((quanti - i) / 0.4)
        if e <= 0: continue
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-280, yy - 18, 36, 36), 8, 8), stroke_paint(SLATE, 4))
        check(cv, -261, yy - 2, 34 * e, SAGE_D); text(cv, s, -220, yy, 38, NAVY, "Inter-SemiBold.otf", align="l")
        if nota: chip(cv, 165, yy, nota, RED, CREMA, k=e, size=30)
    cv.restore()


def pulsante(cv, x, y, s, col, k, t, fase):
    if k <= 0.02: return
    k *= 1 + 0.025 * math.sin(t * 5 + fase)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 9, 440, 130, 65, INK); rrect(cv, 0, 0, 440, 130, 65, col); text(cv, s, 0, 0, 50, NAVY)
    cv.restore()


def croce(cv, x, y, r, k):
    if k > 0.02:
        for d in (-1, 1): cv.drawLine(x - r * k, y - r * k * d, x + r * k, y + r * k * d, stroke_paint(RED, 18))


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #16 · ABBONAMENTO PALESTRA", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:                                    # Marco paga e non ci va
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        manubrio(cv, 517, GY - 46, 0.85); ragnatela(cv, 517 - 94, GY - 88, 1.0)
        if tl < B1[sc]:
            text(cv, "Paghi la palestra", W / 2, 250, max(1, 108 * a), CREMA)
            text(cv, "e non ci vai?", W / 2, 368, max(1, 108 * a), GOLD)
            tessera(cv, MX, 575, s=0.95, rot=-4 + 2 * math.sin(t * 3)); calendario(cv, 770, 580, s=0.95)
        else:                                      # risposta subito, netta
            b = pop(tl - B1[sc], 0.3)
            text(cv, "Dividi il prezzo", W / 2, 250, max(1, 108 * b), CREMA)
            text(cv, "per le volte che ci vai.", W / 2, 368, max(1, 86 * b), GOLD)
            tessera(cv, MX, 575, s=0.95); text(cv, "÷", 525, 575, 130 * b, CREMA); calendario(cv, 770, 580, s=0.95)
        figs(cv, t)
    elif sc == 1:                                  # passo 1, CONTA
        step_head(cv, 1, "CONTA", "tutti gli abbonamenti che paghi", tl)
        elenco(cv, W / 2, 605, pop(tl - 0.15, 0.3) if tl > 0.15 else 0, (tl - 0.35) / 0.42)
        figs(cv, t)
    elif sc == 2:                                  # passo 2, DIVIDI
        step_head(cv, 2, "DIVIDI", "il costo per gli ingressi", tl)
        k1 = pop(tl - 0.2, 0.3) if tl > 0.2 else 0; k2 = pop(tl - 0.6, 0.3) if tl > 0.6 else 0
        if tl < 1.6:
            if k1: tessera(cv, 280, 580, k1, 0.95); chip(cv, 280, 700, "40 € al mese (esempio)", PANEL, CREMA, k=k1, size=28)
            if k2: text(cv, "÷", 525, 580, 130 * k2, CREMA); calendario(cv, 770, 585, k2, 0.95, segni=(tl - 0.9) / 0.4)
        else:
            q = pop(tl - 1.6, 0.3)
            rrect(cv, W / 2, 595, 640 * q, 210 * q, 40, GOLD)
            text(cv, "20 € a ingresso", W / 2, 572, 72 * q, NAVY)
            text(cv, "esempio: due ingressi in un mese", W / 2, 648, 32 * q, NAVY, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 3:                                  # rilancio: domanda con due pulsanti
        spaced(cv, "E TU?", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Ma tu ci vai,", W / 2, 295, 100 * k, CREMA)
        text(cv, "o la paghi e basta?", W / 2, 410, 96 * k, GOLD)
        if tl > 0.6: pulsante(cv, 290, 580, "A · Ci vado", SAGE, pop(tl - 0.6, 0.3), t, 0)
        if tl > 1.1: pulsante(cv, 770, 580, "B · La pago", GOLD, pop(tl - 1.1, 0.3), t, 2)
        figs(cv, t)
    elif sc == 4:                                  # passo 3, DISDICI (chiude il ciclo aperto)
        step_head(cv, 3, "DISDICI", "quello che non usi", tl)
        k = pop(tl - 0.2, 0.3) if tl > 0.2 else 0
        tessera(cv, 280, 580, k, 0.95, col=GREY); croce(cv, 280, 580, 72, pop(tl - 0.8, 0.25) if tl > 0.8 else 0)
        if tl > B1[sc]:
            q = pop(tl - B1[sc], 0.3); rrect(cv, 770, 570, 400 * q, 150 * q, 40, GOLD); text(cv, "OGGI", 770, 570, 84 * q, NAVY)
            chip(cv, 770, 690, "prima leggi il contratto", PANEL, CREMA, k=q, size=30)
        elif tl > 0.9: calendario(cv, 770, 580, pop(tl - 0.9, 0.3), 0.95, segni=0, titolo="ZERO INGRESSI")
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "Paghi solo", W / 2, 250, 100 * a, CREMA)
        text(cv, "quello che usi.", W / 2, 365, 104 * a, GOLD)
        if tl > 0.2: tessera(cv, 275, 590, pop(tl - 0.2, 0.3), 0.85, col=SAGE); check(cv, 400, 510, 84 * pop(tl - 0.4, 0.3) if tl > 0.4 else 1, GOLD)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "stipendio · spese · casa · AI", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 940, 140, 50, GOLD, stroke=5)
        text(cv, "con quanto paghi e quante volte ci vai:", W / 2, 357, 40, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti dico quanto ti costa ogni ingresso.", W / 2, 413, 40, CREMA, "Inter-SemiBold.otf")
        chip(cv, W / 2, 545, "+ il PDF con la tabella da compilare", SAGE, NAVY, k=pop(tl - 0.4, 0.3) if tl > 0.4 else 0, size=32)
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
