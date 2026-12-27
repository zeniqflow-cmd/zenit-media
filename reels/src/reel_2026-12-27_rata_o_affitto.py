# Reel "Metodo Zen #18 · Rata e affitto uguali?: Aggiungi, Separa, Confronta" (27/12/2026, esce il 30/12) - rig v3.2 (omino_rig.py).
# Serie "Quanto ti presta la banca?". Direttive dello Stratega 24 e 26/12: gancio dell'Osservatore, risposta entro 3 s, entrate in dissolvenza.
# Nessun importo a schermo; unico numero "un terzo" (Banca d'Italia, solo per la rata). Mai dire se conviene comprare o affittare.
# Uso: python3 reel_2026-12-27_rata_o_affitto.py OUT.mp4
#      python3 reel_2026-12-27_rata_o_affitto.py --snap CARTELLA 0.5,5.0,...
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

# Marco e' gia' dentro il problema dal fotogramma 0: due cartellini uguali, rata e affitto, e non sa scegliere.
marco = Character(MARCO, facing=1, timeline=[
    (0, "think", 0), (B1[0], "surprised"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "think", 0), (SC[2] + 1.6, "pleased"),
    (SC[3], "surprised", 0), (SC[3] + 1.8, "think"),
    (SC[4], "think", 0), (SC[4] + 1.6, "pleased"),
    (SC[5], "idle", 0), (SC[5] + 0.05, "happy_jump"), (SC[5] + 0.05 + 1.2, "happy"),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "explain", 0), (SC[1] + B1[1], "point"),
    (SC[2], "explain", 0),
    (SC[3], "point_up", 0),
    (SC[4], "explain", 0),
    (SC[5], "pleased", 0),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

CTA = "Commenta ZEN con il tuo stipendio netto: ti dico la tua rata prudente."
SUBS = [(SC[0], SC[0] + BEAT, "Rata e affitto uguali? Non costano uguale."),
        (SC[0] + BEAT, SC[1], "Con la rata ci sono altre spese."),
        (SC[1], SC[1] + BEAT, "Uno: aggiungi l'assicurazione e i lavori di casa."),
        (SC[1] + BEAT, SC[2], "Il passo tre cambia il confronto."),
        (SC[2], SC[3], "Due: separa notaio e imposte, che paghi all'inizio."),
        (SC[3], SC[4], "Ma attenzione: ascensore e pulizie li paghi anche in affitto."),
        (SC[4], SC[5], "Tre: confronta il costo di un anno, non la rata."),
        (SC[5], SC[6], "Ora sai quanto costa davvero ogni casa."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo."),
        (SC[7], SC[8], CTA)]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {CTA: CTA.replace("ZEN", "zen")}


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
BLU = (62, 84, 134)                                # la rata: blu piu' chiaro del fondo, cosi' il cartellino si stacca


def chip(cv, x, y, s, col, fg, size=32):
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    rrect(cv, x, y, w, size + 28, (size + 28) / 2, col); text(cv, s, x, y, size, fg, "Inter-SemiBold.otf")


def cartellino(cv, x, y, s, col, fg, w=390, h=170, size=74):
    """cartellino del prezzo, senza cifre"""
    rrect(cv, x + 5, y + 8, w, h, 30, INK); rrect(cv, x, y, w, h, 30, col); rrect(cv, x, y, w - 18, h - 18, 23, fg, stroke=3)
    cv.drawCircle(x - w / 2 + 38, y - h / 2 + 38, 11, _paint(NAVY))
    text(cv, s, x, y + 4, size, fg)


def uguale(cv, x, y, rotto):
    """segno uguale GOLD; rotto 0-1: le due barre si staccano e arriva la barra rossa"""
    for d in (-1, 1):
        cv.save(); cv.translate(x, y + d * (24 + 10 * rotto)); cv.rotate(d * 11 * rotto)
        rrect(cv, 0, 0, 92, 22, 11, GOLD); cv.restore()
    if rotto > 0.5:
        e = (rotto - 0.5) * 2
        cv.drawLine(x + 34, y - 66, x + 34 - 68 * e, y - 66 + 132 * e, stroke_paint(RED, 16))


def scudo(cv, x, y, s, col):
    p = skia.Path(); p.moveTo(x, y - s); p.quadTo(x + 0.45 * s, y - 0.7 * s, x + 0.85 * s, y - 0.7 * s)
    p.quadTo(x + 0.95 * s, y + 0.5 * s, x, y + s); p.quadTo(x - 0.95 * s, y + 0.5 * s, x - 0.85 * s, y - 0.7 * s)
    p.quadTo(x - 0.45 * s, y - 0.7 * s, x, y - s); p.close(); cv.drawPath(p, _paint(col)); check(cv, x, y, 0.75 * s, NAVY)


def rullo(cv, x, y, s, col):
    """rullo da imbianchino: i lavori di casa"""
    rrect(cv, x - 0.1 * s, y - 0.6 * s, 1.5 * s, 0.62 * s, 8, col)
    p = skia.Path(); p.moveTo(x + 0.65 * s, y - 0.6 * s); p.lineTo(x + 0.95 * s, y - 0.6 * s); p.lineTo(x + 0.95 * s, y - 0.02 * s)
    p.lineTo(x, y - 0.02 * s); p.lineTo(x, y + 0.3 * s); cv.drawPath(p, stroke_paint(col, 6))
    cv.drawLine(x, y + 0.35 * s, x, y + 0.95 * s, stroke_paint(col, 16))


def voce_spesa(cv, x, y, s, icona, w=440, h=106):
    rrect(cv, x, y, w, h, 26, PANEL); rrect(cv, x, y, w, h, 26, GOLD, stroke=4)
    icona(cv, x - w / 2 + 62, y, 32, GOLD); text(cv, s, x - w / 2 + 112, y, 38, CREMA, "Inter-SemiBold.otf", align="l")


def scheda(cv, x, y, titolo, col, fg, righe, tl, w=440, h=270, passo=0.35):
    """scheda con titolo colorato e voci che entrano in dissolvenza"""
    rrect(cv, x, y, w, h, 28, PANEL); rrect(cv, x, y - h / 2 + 38, w, 76, 28, col); rrect(cv, x, y, w, h, 28, col, stroke=4)
    text(cv, titolo, x, y - h / 2 + 38, 38, fg)
    for i, s in enumerate(righe):
        with fade(cv, (tl - passo * i) / 0.25):
            yy = y - h / 2 + 112 + 56 * i
            cv.drawCircle(x - w / 2 + 42, yy, 8, _paint(GOLD)); text(cv, s, x - w / 2 + 68, yy, 36, CREMA, "Inter-SemiBold.otf", align="l")


def barra_anno(cv, y, nome, pezzi, tl):
    """una riga del confronto: il costo di un anno a pezzi. pezzi: (larghezza, colore, etichetta, colore testo, ritardo)"""
    x = 78
    text(cv, nome, x, y, 34, CREMA, align="l"); x = 226
    for w, col, s, fg, rit in pezzi:
        with fade(cv, (tl - rit) / 0.25):
            rrect(cv, x + w / 2, y, w - 6, 82, 14, col)
            if s: text(cv, s, x + w / 2, y, 26, fg, "Inter-SemiBold.otf")
        x += w


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #18 · QUANTO TI PRESTA LA BANCA?", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:                                    # due cartellini identici; poi l'uguale si spezza
        u = tl - B1[0]
        if u < 0:
            text(cv, "Rata e affitto uguali?", W / 2, 245, 92, CREMA)
            text(cv, "Non costano uguale.", W / 2, 368, 98, GOLD)
        else:                                      # risposta subito, netta
            with fade(cv, u / 0.2): text(cv, "Con la rata", W / 2, 245, 112, CREMA)
            with fade(cv, (u - 0.1) / 0.2): text(cv, "ci sono altre spese.", W / 2, 368, 98, GOLD)
        cartellino(cv, 265, 560, "RATA", BLU, CREMA); cartellino(cv, 815, 560, "AFFITTO", SAGE, NAVY)
        uguale(cv, W / 2, 560, _smooth(_clamp(u / 0.35)))
        if u > 0.3:
            with fade(cv, (u - 0.3) / 0.25): chip(cv, 265, 685, "+ altre spese", GOLD, NAVY, 36)
        figs(cv, t)
        if u < 0: cloud_over(cv, marco, MX, t, 0)
    elif sc == 1:                                  # passo 1, AGGIUNGI
        step_head(cv, 1, "AGGIUNGI", "le spese di chi compra casa", tl)
        cartellino(cv, 250, 595, "RATA", BLU, CREMA, w=330, h=160, size=66)
        text(cv, "+", 470, 595, 90, GOLD)
        with fade(cv, (tl - 0.7) / 0.25): voce_spesa(cv, 770, 535, "assicurazione", scudo)
        with fade(cv, (tl - 1.6) / 0.25): voce_spesa(cv, 770, 655, "lavori di casa", rullo)
        figs(cv, t)
    elif sc == 2:                                  # passo 2, SEPARA
        step_head(cv, 2, "SEPARA", "quello che paghi una volta sola", tl)
        scheda(cv, 285, 605, "OGNI ANNO", BLU, CREMA, ["rata", "assicurazione", "lavori di casa"], 9)
        with fade(cv, (tl - 0.5) / 0.25): scheda(cv, 795, 605, "ALL'INIZIO", GOLD, NAVY, ["notaio", "imposte"], tl - 0.7)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: i servizi del condominio si pagano in tutti e due i casi
        spaced(cv, "MA ATTENZIONE", W / 2, 200, 34, (222, 140, 122), 0.25, "InterDisplay-Bold.otf")
        with fade(cv, tl / 0.25): text(cv, "Ascensore e pulizie?", W / 2, 295, 98, CREMA)
        with fade(cv, (tl - 1.6) / 0.25): text(cv, "Anche in affitto.", W / 2, 405, 92, GOLD)
        for x, s, col, fg, rit in ((285, "RATA", BLU, CREMA, 0.5), (795, "AFFITTO", SAGE, NAVY, 1.6)):
            scheda(cv, x, 580, s, col, fg, ["ascensore", "pulizie"], tl - rit, h=210, passo=0.3)
            for i in range(2):
                if tl > rit + 0.3 * i + 0.2: check(cv, x + 160, 587 + 56 * i, 36, GOLD)
        figs(cv, t)
    elif sc == 4:                                  # passo 3, CONFRONTA (chiude il ciclo aperto)
        step_head(cv, 3, "CONFRONTA", "il costo di un anno", tl)
        barra_anno(cv, 530, "Rata", [(300, BLU, "12 rate", CREMA, 0.3), (165, GOLD, "servizi", NAVY, 0.7), (175, CREMA, "polizza", NAVY, 1.1), (160, SLATE, "lavori", CREMA, 1.5)], tl)
        barra_anno(cv, 632, "Affitto", [(300, SAGE, "12 affitti", NAVY, 0.3), (165, GOLD, "servizi", NAVY, 0.7)], tl)
        with fade(cv, (tl - 1.9) / 0.25): text(cv, "La rata però ripaga anche la casa, che resta tua.", W / 2, 712, 32, CREMA, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Marco, che ora sa confrontare)
        with fade(cv, tl / 0.2): text(cv, "Ora sai quanto", W / 2, 250, 104, CREMA)
        with fade(cv, (tl - 0.15) / 0.2): text(cv, "costa davvero.", W / 2, 370, 104, GOLD)
        for x, s, col, fg in ((SX - 130, "RATA", BLU, CREMA), (SX + 145, "AFFITTO", SAGE, NAVY)):
            cartellino(cv, x, 560, s, col, fg, w=255, h=140, size=46)
            if tl > 0.6: check(cv, x, 672, 50, GOLD)
        if tl > 0.9: sparks_over(cv, marco, MX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        with fade(cv, tl / 0.2): text(cv, "Ogni giorno", W / 2, 320, 90, CREMA)
        with fade(cv, (tl - 0.15) / 0.2): text(cv, "un metodo nuovo.", W / 2, 425, 86, GOLD)
        with fade(cv, (tl - 0.3) / 0.2): chip(cv, W / 2, 570, "stipendio · spese · casa · AI", SAGE, NAVY, 34)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia) con la barra dello stipendio
        with fade(cv, tl / 0.2): text(cv, "Commenta ZEN", W / 2, 215, 100, GOLD)
        text(cv, "con il tuo stipendio netto:", W / 2, 312, 46, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti dico la tua rata prudente.", W / 2, 372, 46, CREMA, "Inter-SemiBold.otf")
        rrect(cv, 238, 490, 290, 92, 20, GOLD); text(cv, "rata: max 1/3", 238, 490, 36, NAVY)
        rrect(cv, 691, 490, 592, 92, 20, PANEL); rrect(cv, 691, 490, 592, 92, 20, GREY, stroke=3)
        for yy in (452, 516): cv.drawLine(691, yy, 691, yy + 12, stroke_paint(GREY, 3))      # tacca: la barra e' divisa in tre
        text(cv, "il resto dello stipendio", 691, 490, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "Fonte: Banca d'Italia, guida al mutuo", W / 2, 568, 26, GREY, "Inter-Regular.otf")
        with fade(cv, (tl - 0.8) / 0.25): chip(cv, W / 2, 650, "+ il PDF: rata o affitto, il conto di un anno", SAGE, NAVY, 34)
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
