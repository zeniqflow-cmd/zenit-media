# Reel "Metodo Zen #10 · La bolletta con l'AI: Copri, Chiedi, Confronta" (20/12/2026, esce il 22/12) - rig v3.2 (omino_rig.py).
# Calendario dello Stratega 19/12, direttiva 1: #10 pilastro AI "La bolletta letta con l'AI, senza dati personali".
# Osservatore 20/12: bolletta DI FANTASIA (nessun marchio, nome o numero) attraversata dall'evidenziatore GOLD di Sara.
# Fonti lette il 20/12/2026 (via Apify: arera.it e support.google.com non si aprono dalla rete della sessione):
#  - ARERA, "Guida alla lettura delle voci di spesa" (arera.it/bolletta/guida-alla-lettura-delle-voci-di-spesa):
#    spesa per la materia energia, spesa per il trasporto e la gestione del contatore, spesa per oneri di sistema, imposte.
#  - Google, Centro per la privacy delle app Gemini (agg. 14/12/2026): si puo' includere un'immagine nel prompt e fare
#    domande; "Non inserire informazioni riservate che non vorresti che un revisore vedesse"; gli LLM "possono avere
#    allucinazioni e presentare informazioni inesatte come oggettive".
# Marco non capisce la bolletta (dentro il problema dal fotogramma 0); Sara usa il metodo ed esulta.
# Numeri a schermo: nessuno (oltre a "#10"). Nessuna societa' di luce o gas nominata; nessun assistente AI nominato nel video.
# Uso: python3 reel_2026-12-20_bolletta_ai.py OUT.mp4
#      python3 reel_2026-12-20_bolletta_ai.py --snap CARTELLA 0.5,5.0,...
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

# Marco (non usa il metodo) e' gia' dentro il problema dal fotogramma 0: testa bassa e nuvola sulla bolletta.
marco = Character(MARCO, facing=1, timeline=[
    (0, "sad", 0), (B1[0], "think"),
    (SC[1], "think", 0), (SC[1] + B1[1], "pleased"),
    (SC[2], "pleased", 0),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + B1[3], "think"),
    (SC[4], "pleased", 0),
    (SC[5], "pleased", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "point", 0), (SC[1] + B1[1], "explain"),
    (SC[2], "press_button", 0),
    (SC[3], "explain", 0), (SC[3] + B1[3], "point_up"),
    (SC[4], "point", 0),
    (SC[5], "idle", 0), (SC[5] + 0.3, "happy_jump"), (SC[5] + 0.3 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "La bolletta non torna? Leggila così."),
        (SC[0] + BEAT, SC[1], "Copri i tuoi dati, poi chiedi all'AI."),
        (SC[1], SC[1] + BEAT, "Uno: copri nome, indirizzo e codici."),
        (SC[1] + BEAT, SC[2], "Poi la foto. Il passo tre è il più importante."),
        (SC[2], SC[3], "Due: chiedi all'AI di spiegarti ogni voce."),
        (SC[3], SC[3] + BEAT, "Ma attenzione: l'AI a volte sbaglia."),
        (SC[3] + BEAT, SC[4], "Per questo c'è il passo tre."),
        (SC[4], SC[5], "Tre: confronta con la guida ufficiale ARERA."),
        (SC[5], SC[6], "Ora sai cosa paghi, voce per voce."),
        (SC[6], SC[7], "Segui: ogni giorno un metodo nuovo."),
        (SC[7], SC[8], "Commenta ZEN con la voce che non capisci: te la spiego.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Commenta ZEN con la voce che non capisci: te la spiego.": "Commenta zen con la voce che non capisci: te la spiego.",
          "Tre: confronta con la guida ufficiale ARERA.": "Tre: confronta con la guida ufficiale di Arera."}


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


VOCI = ["Materia energia", "Trasporto e contatore", "Oneri di sistema", "Imposte"]
BW, BH = 840, 250                                  # bolletta di fantasia (nessun marchio, nome o numero)


def scribble(cv, x, y, w, col=GREY):
    """dato finto illeggibile: linea ondulata al posto del testo"""
    p = skia.Path(); p.moveTo(x, y)
    for i in range(1, 13): p.lineTo(x + w * i / 12, y + (7 if i % 2 else -7))
    cv.drawPath(p, stroke_paint(col, 4))


def bolletta(cv, x, y, k, cover=0.0, hl=None, ok=None, ques=False):
    """bolletta di fantasia: riga dei dati personali (coperti con cover 0-1) e le 4 voci di spesa ARERA.
    hl = [0..1 per voce] evidenziatore GOLD; ok = [0..1 per voce] spunta del confronto."""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    cv.save(); cv.translate(8, 10); rrect(cv, 0, 0, BW, BH, 22, INK); cv.restore()
    rrect(cv, 0, 0, BW, BH, 22, CREMA)
    spaced(cv, "BOLLETTA LUCE · ESEMPIO", -BW / 2 + 190, -BH / 2 + 34, 22, NAVY, 0.15, "InterDisplay-Bold.otf")
    for i, lab in enumerate(["Nome", "Indirizzo", "Codici"]):   # dati personali
        x0 = -BW / 2 + 40 + 270 * i
        text(cv, lab, x0, -BH / 2 + 82, 24, SLATE, "Inter-SemiBold.otf", align="l")
        lw = font("Inter-SemiBold.otf", 24).measureText(lab)
        scribble(cv, x0 + lw + 14, -BH / 2 + 82, 120)
        if cover > 0:
            c = _clamp(cover * 3 - i)
            if c > 0: rrect(cv, x0 + lw + 14 + 60 * c, -BH / 2 + 82, 128 * c, 34, 8, NAVY)
    cv.drawLine(-BW / 2 + 30, -BH / 2 + 110, BW / 2 - 30, -BH / 2 + 110, stroke_paint(GREY, 2))
    for i, v in enumerate(VOCI):                   # voci di spesa (guida ARERA)
        cx = -BW / 4 + (BW / 2) * (i % 2); cy = -BH / 2 + 150 + 62 * (i // 2)
        f = font("Inter-SemiBold.otf", 32); tw = f.measureText(v)
        h = hl[i] if hl else 0.0
        if h > 0:
            pa = skia.Paint(AntiAlias=True, Color=skia.Color(*GOLD, 200))
            cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - tw / 2 - 14, cy - 22, cx - tw / 2 - 14 + (tw + 28) * h, cy + 22), 8, 8), pa)
        text(cv, v, cx, cy, 32, NAVY, "Inter-SemiBold.otf")
        if ok and ok[i] > 0: check(cv, cx + tw / 2 + 28, cy, 26 * ok[i], SAGE_D)
    if ques: text(cv, "?", BW / 2 - 50, -BH / 2 + 36, 54, RED)
    cv.restore()


def telefono(cv, x, y, k, msg1, msg2=None, k2=0.0):
    """telefono con la chat dell'assistente AI (nessun marchio)"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 820, 120, 30, PANEL); rrect(cv, 0, 0, 820, 120, 30, SAGE, stroke=4)
    rrect(cv, -330, 0, 96, 72, 18, SAGE); text(cv, "AI", -330, 0, 34, NAVY)
    text(cv, msg1, -260, -22 if msg2 else 0, 30, CREMA, "Inter-SemiBold.otf", align="l")
    if msg2 and k2 > 0.02: text(cv, msg2, -260, 26, 28, GOLD, "Inter-SemiBold.otf", align="l")
    cv.restore()


def guida(cv, x, y, k):
    """guida ufficiale ARERA alle voci di spesa (scudo con spunta)"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 520, 80, 40, GOLD)
    text(cv, "Guida ufficiale ARERA", 20, 0, 32, NAVY)
    check(cv, -210, 0, 30, NAVY)
    cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #10 · LA BOLLETTA CON L'AI", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: Marco non capisce la bolletta
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        if tl < B1[sc]:
            text(cv, "La bolletta non torna?", W / 2, 260, max(1, 84 * a), CREMA)
            text(cv, "Leggila così.", W / 2, 370, max(1, 96 * a), GOLD)
            bolletta(cv, W / 2, 570, 0.85, ques=True)
        else:                                      # risposta subito, netta (Gianni 16/12)
            b = pop(tl - B1[sc], 0.3)
            text(cv, "La bolletta non torna?", W / 2, 205, 34, SAGE, "Inter-SemiBold.otf")
            text(cv, "Copri i tuoi dati,", W / 2, 300, max(1, 84 * b), CREMA)
            text(cv, "poi chiedi all'AI.", W / 2, 400, max(1, 84 * b), GOLD)
            bolletta(cv, W / 2, 570, 0.85, cover=_clamp((tl - B1[sc]) / 0.9))
        figs(cv, t)
        if tl < B1[sc] + 0.6: cloud_over(cv, marco, MX, t, 0)
    elif sc == 1:                                  # passo 1: copri i dati personali, poi la foto
        step_head(cv, 1, "COPRI", "nome, indirizzo e codici", tl)
        bolletta(cv, W / 2, 630, 0.85 * pop(tl - 0.1, 0.3), cover=_clamp((tl - 0.4) / 1.0))
        if tl > B1[sc]:
            k = pop(tl - B1[sc], 0.3)
            fl = _clamp(1 - (tl - B1[sc]) / 0.25)  # flash della foto
            if fl > 0: cv.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=skia.Color(255, 255, 255, int(120 * fl))))
            chip(cv, W / 2, 482, "poi fai la foto", SAGE, NAVY, k=k, size=30)
        figs(cv, t)
    elif sc == 2:                                  # passo 2: chiedi all'AI, l'evidenziatore GOLD passa sulle voci
        step_head(cv, 2, "CHIEDI", "all'AI di spiegarti ogni voce", tl)
        telefono(cv, W / 2, 500, 0.8 * pop(tl - 0.2, 0.3), "Spiegami ogni voce", "in parole semplici.", 1.0)
        hl = [_clamp((tl - 0.8 - 0.35 * i) / 0.35) for i in range(4)]
        bolletta(cv, W / 2, 660, 0.75, cover=1.0, hl=hl)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: l'AI a volte sbaglia
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "L'AI a volte sbaglia.", W / 2, 300, 84 * k, CREMA)
        if tl > 0.4:
            telefono(cv, W / 2, 500, pop(tl - 0.4, 0.3), "Risposta sicura…", "ma è giusta?", 1.0)
        if tl > B1[sc] - 0.1:
            chip(cv, W / 2, 640, "per questo c'è il passo 3", GOLD, NAVY, k=pop(tl - B1[sc] + 0.1, 0.3), size=32, ring=1.0)
        figs(cv, t)
        if tl > 0.3: cloud_over(cv, marco, MX, t, SC[3] + 0.3)
    elif sc == 4:                                  # passo 3: confronta con la guida ufficiale ARERA
        step_head(cv, 3, "CONFRONTA", "con la guida ufficiale", tl)
        guida(cv, W / 2, 490, pop(tl - 0.2, 0.3))
        ok = [_clamp((tl - 0.8 - 0.3 * i) / 0.3) for i in range(4)]
        bolletta(cv, W / 2, 650, 0.75, cover=1.0, hl=[1, 1, 1, 1], ok=ok)
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "Ora sai cosa paghi,", W / 2, 300, 80 * a, CREMA)
        text(cv, "voce per voce.", W / 2, 400, 96 * a, GOLD)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "bollette · stipendio · conto · AI", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 920, 140, 50, GOLD, stroke=5)
        text(cv, "con la voce che non capisci:", W / 2, 357, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "te la spiego. E il PDF!", W / 2, 413, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salvalo per la prossima bolletta", W / 2, 540, 32, GREY, "Inter-SemiBold.otf")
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
