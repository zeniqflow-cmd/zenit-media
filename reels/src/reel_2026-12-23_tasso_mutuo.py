# Reel "Metodo Zen #13 · Tasso fisso, variabile o con tetto: Blocca, Segui, Limita" (23/12/2026) - rig v3.2 (omino_rig.py).
# Chiesto da Jonny il 23/12: "video di domani, approfondimento anche su YouTube, su tasso fisso, variabile e variabile
# con blocco" (= variabile con tetto, "cap"). Approfondimento gemello: yt_2026-12-23_tasso_mutuo.py.
# Fonti (lette il 23/12/2026): Banca d'Italia, guida "Comprare una casa" (febbraio 2026) e L'economia per tutti,
# "Mutui: non solo tasso fisso o variabile" (il cap di solito ha un costo iniziale piu' alto del variabile senza cap).
# Nessun numero a schermo: le curve sono schemi (grafici_tassi.py).
# Uso: python3 reel_2026-12-23_tasso_mutuo.py OUT.mp4
#      python3 reel_2026-12-23_tasso_mutuo.py --snap CARTELLA 0.5,5.0,...
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from grafici_tassi import pannello, casa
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

# Marco e' gia' dentro il problema dal fotogramma 0: la casa c'e', la rata sale.
marco = Character(MARCO, facing=1, timeline=[
    (0, "think", 0), (B1[0], "surprised"),
    (SC[1], "idle", 0), (SC[1] + B1[1], "think"),
    (SC[2], "pleased", 0), (SC[2] + B1[2], "surprised"),
    (SC[3], "sad", 0),
    (SC[4], "think", 0), (SC[4] + B1[4], "surprised"),
    (SC[5], "pleased", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "point", 0), (SC[1] + B1[1], "explain"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "point"),
    (SC[3], "explain", 0),
    (SC[4], "press_button", 0), (SC[4] + B1[4], "explain"),
    (SC[5], "happy_jump", 0), (SC[5] + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

RIGHE = [["Mutuo: tasso fisso o variabile?", "Se la rata non può salire, meglio il fisso."],
         ["Uno, blocca: col fisso la rata non cambia.", "Di solito parte più alta."],
         ["Due, segui: il variabile va con il mercato.", "Parte più basso, ma può salire."],
         ["Ma attenzione: quanto può salire?"],
         ["Tre, limita: il variabile con tetto ha un massimo.", "Ti protegge, ma all'inizio costa di più."],
         ["Così Sara sa già la rata massima."],
         ["Segui: un metodo nuovo ogni giorno."],
         ["Commenta ZEN con importo e anni: ti calcolo la rata."]]
SUBS = []
for _i, _r in enumerate(RIGHE):
    for _j, _s in enumerate(_r):
        SUBS.append((SC[_i] + _j * BEAT, SC[_i] + BEAT if _j + 1 < len(_r) else SC[_i + 1], _s))
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Commenta ZEN con importo e anni: ti calcolo la rata.": "Commenta zen con importo e anni: ti calcolo la rata."}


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
def chip(cv, x, y, s, col, fg, k=1.0, size=30):
    if k <= 0.02: return
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, w, 56, 28, col); text(cv, s, 0, 0, size, fg, "Inter-SemiBold.otf")
    cv.restore()


PY, PW, PH = 595, 860, 250                          # riquadro delle curve


def curva(cv, k, linee, u, tetto=False):
    pannello(cv, text, W / 2, PY, PW, PH, k, linee, u, tetto)


def avanza(tl, dur, da=0.0): return _smooth(_clamp((tl - da) / max(0.6, dur)))


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]; d = SC[sc + 1] - SC[sc]
    spaced(cv, "METODO ZEN #13 · TASSO FISSO O VARIABILE", W / 2, 130, 22, GOLD, 0.2, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: la casa e la rata
        a = max(0.6, _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12)))
        if tl < B1[sc]:
            text(cv, "MUTUO", W / 2, 235, 84 * a, GOLD)
            text(cv, "fisso o variabile?", W / 2, 350, 104 * a, CREMA)
            casa(cv, W / 2, 660, 1.35)
            chip(cv, 235, 560, "FISSO", SAGE, NAVY, size=42); chip(cv, 845, 560, "VARIABILE", RED, CREMA, size=42)
        else:                                      # risposta subito, netta (Gianni 16/12)
            b = pop(tl - B1[sc], 0.3)
            text(cv, "La rata non può salire?", W / 2, 245, max(1, 78 * b), CREMA)
            text(cv, "Meglio il fisso.", W / 2, 360, max(1, 104 * b), GOLD)
            curva(cv, b, ["fisso"], avanza(tl, 1.4, B1[sc] + 0.2))
    elif sc == 1:                                  # passo 1, BLOCCA
        step_head(cv, 1, "BLOCCA", "il tasso fisso", tl)
        curva(cv, pop(tl - 0.3, 0.3), ["fisso"], avanza(tl, 1.6, 0.4))
        if tl > B1[sc]: chip(cv, W / 2, 698, "di solito parte più alta", SAGE, NAVY, k=pop(tl - B1[sc], 0.3))
    elif sc == 2:                                  # passo 2, SEGUI
        step_head(cv, 2, "SEGUI", "il tasso variabile", tl)
        curva(cv, pop(tl - 0.3, 0.3), ["fisso", "variabile"] if tl > B1[sc] else ["variabile"], avanza(tl, d - 1.2, 0.4))
    elif sc == 3:                                  # rilancio
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Quanto può salire", W / 2, 295, 96 * k, CREMA)
        text(cv, "la tua rata?", W / 2, 400, 96 * k, GOLD)
        curva(cv, 1, ["variabile"], 0.35 + 0.31 * avanza(tl, 1.2, 0.2))
    elif sc == 4:                                  # passo 3, LIMITA: la curva si ferma al tetto
        step_head(cv, 3, "LIMITA", "il variabile con tetto (cap)", tl)
        curva(cv, pop(tl - 0.3, 0.3), ["variabile", "tetto"] if tl > B1[sc] else ["tetto"], avanza(tl, B1[sc] - 0.3, 0.5), True)
        if tl > 0.8: chip(cv, 300, 527, "tetto", CREMA, NAVY, k=pop(tl - 0.8, 0.3), size=26)
        if tl > B1[sc]: chip(cv, W / 2, 698, "costa più di un variabile senza tetto", GOLD, NAVY, k=pop(tl - B1[sc], 0.3), size=28)
    elif sc == 5:                                  # risultato con emozione
        a = pop(tl)
        text(cv, "Rata massima?", W / 2, 285, 92 * a, CREMA)
        text(cv, "Sara la sa già.", W / 2, 392, 96 * a, GOLD)
        casa(cv, 180, GY - 640, 0.95, pop(tl - 0.2, 0.3))
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "casa · stipendio · risparmio · AI", SAGE, NAVY, k=pop(tl - 0.4, 0.3))
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 920, 140, 50, GOLD, stroke=5)
        text(cv, "con importo e anni del mutuo: ti calcolo", W / 2, 357, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "la rata se i tassi salgono. E il PDF!", W / 2, 413, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "Il video completo è su YouTube: Zenith", W / 2, 540, 32, GREY, "Inter-SemiBold.otf")
    if sc == 5 and tl > 0.9: sparks_over(cv, sara, SX, t)
    figs(cv, t)
    if sc == 3: cloud_over(cv, marco, MX, t, SC[3] + 0.3)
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
