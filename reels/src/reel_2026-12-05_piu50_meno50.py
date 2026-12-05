# Reel "+50% e poi −50%" (5/12/2026) - rig v3.2 (reels/src/omino_rig.py, scheda reels/STILE_OMINO.md).
# Esempio ipotetico: Marco e Sara investono 100 € a testa. Una sola differenza: quanto oscilla
# il loro investimento (Marco ±50% l'anno, Sara ±10%). Media aritmetica 0% per tutti e due,
# ma Marco finisce a 75 € e Sara a 99 €. Concetto: perdite e guadagni non sono simmetrici
# (volatility drag): dopo −50% serve +100% per tornare dov'eri.
# Uso: python3 reel_2026-12-05_piu50_meno50.py OUT.mp4
#      python3 reel_2026-12-05_piu50_meno50.py --snap CARTELLA 1.0,5.0,...
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SLATE, INK,
                       dotted_background, rain_cloud, sparkles, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS = 1080, 1920, 30
BEAT = 1.7                                         # griglia di "C'est La Vie" non ancora misurata: 1,7 s
NB = [2, 2, 2, 2, 2, 3, 2, 2]                      # battute per scena
SC = [0.0]
for n in NB: SC.append(SC[-1] + n * BEAT)
DUR = SC[-1]                                       # 17 battute = 28,9 s
RED, RED_D = (184, 104, 90), (140, 76, 66)
GREY = (150, 160, 180)


def lerp(a, b, t): return a + (b - a) * t


# ---------------------------------------------------------------- numeri (esempio ipotetico, ricalcolati qui)
START = 100.0
SWING = {"M": 0.50, "S": 0.10}                     # l'unica differenza
def after(who, years):
    """valore dopo n anni alternando +x% e −x% (anno dispari su, anno pari giu')"""
    v = START
    for k in range(years): v *= (1 + SWING[who]) if k % 2 == 0 else (1 - SWING[who])
    return v


M1, M2, S1, S2 = after("M", 1), after("M", 2), after("S", 1), after("S", 2)
M10, S10 = after("M", 10), after("S", 10)          # 5 giri (+x, −x) = 10 anni
def recover(loss): return (1 / (1 - loss) - 1) * 100

assert round(M1) == 150 and round(M2) == 75 and round(S1) == 110 and round(S2) == 99
assert (SWING["M"] - SWING["M"]) / 2 == 0 and (SWING["S"] - SWING["S"]) / 2 == 0     # media aritmetica 0%
assert round(M10) == 24 and round(S10) == 95                                      # 100·0,75^5 = 23,7; 100·0,99^5 = 95,1
assert round(recover(0.10)) == 11 and round(recover(0.25)) == 33 and round(recover(0.50)) == 100
assert round((1 - M2 / START) * 100) == 25 and round((1 - S2 / START) * 100) == 1


def eur(v): return f"{int(round(v)):,}".replace(",", ".") + " €"


# ---------------------------------------------------------------- testo e grafica (dal Reel omino_pac)
FONT = "/usr/share/fonts/opentype/inter/"
_tf = {}


def font(name, size):
    if name not in _tf: _tf[name] = skia.Typeface.MakeFromFile(FONT + name)
    f = skia.Font(_tf[name], size); f.setEdging(skia.Font.Edging.kAntiAlias); return f


def text(cv, s, x, y, size, col, name="InterDisplay-Bold.otf"):
    f = font(name, size); w = f.measureText(s)
    cv.drawString(s, x - w / 2, y + size * 0.36, f, _paint(col)); return w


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


def monitor(cv, x, y, title, value, sub, col=CREMA, tcol=SAGE, sub_col=GREY):
    w, h = 430, 230
    rrect(cv, x, y, w, h, 22, (24, 33, 54)); rrect(cv, x, y, w, h, 22, CREMA, stroke=6)
    spaced(cv, title, x, y - h / 2 + 40, 24, tcol, 0.18)
    text(cv, value, x, y + 4, 72, col)
    text(cv, sub, x, y + h / 2 - 36, 28, sub_col, "Inter-SemiBold.otf")


def pop(tl, d=0.4): return max(0.05, min(1.05, _ease_out(tl / d)))


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
LAY = {0: (290, 765, 1.45), 1: (300, 780, 1.25), 2: (300, 780, 1.25), 3: (300, 780, 1.25),
       4: (300, 780, 1.25), 5: (290, 790, 1.25), 6: (300, 780, 1.25), 7: (290, 790, 1.3)}
MON_Y = 528
omino_rig.JUMP_HEIGHT = 62        # salto basso: i monitor sono sopra le teste (vedi check_layout)

marco = Character(MARCO, facing=1, timeline=[
    (0, "idle"), (BEAT, "surprised"),
    (SC[1], "idle", 0), (SC[1] + BEAT, "point"),
    (SC[2], "idle", 0), (SC[2] + 0.5, "happy_jump"), (SC[2] + 0.5 + 1.2, "happy"),
    (SC[3], "happy", 0), (SC[3] + 0.6, "surprised"), (SC[3] + 1.4, "sad"),
    (SC[4], "sad", 0), (SC[4] + BEAT, "surprised"),
    (SC[5], "think", 0), (SC[5] + 2 * BEAT, "sad"),
    (SC[6], "sad", 0),
    (SC[7], "idle", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (BEAT + 0.15, "surprised"),
    (SC[1], "idle", 0), (SC[1] + BEAT + 0.1, "pleased"),
    (SC[2], "idle", 0), (SC[2] + 0.6, "happy"),
    (SC[3], "pleased", 0), (SC[3] + 1.2, "idle"),
    (SC[4], "pleased", 0), (SC[4] + BEAT, "explain"),
    (SC[5], "point_up", 0), (SC[5] + 1.5 * BEAT, "explain"),
    (SC[6], "pleased", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[1], "+50% e poi −50%: sei in pari?"),
        (SC[1], SC[2], "100 € a testa. Unica differenza: quanto oscilla."),
        (SC[2], SC[3], "Anno 1: Marco +50%, Sara +10%."),
        (SC[3], SC[4], "Anno 2: Marco −50%, Sara −10%."),
        (SC[4], SC[4] + BEAT, "In media 0% per tutti e due."),
        (SC[4] + BEAT, SC[5], "Ma Marco ha 75 €. Sara 99 €."),
        (SC[5], SC[5] + 1.5 * BEAT, "Le perdite pesano più dei guadagni."),
        (SC[5] + 1.5 * BEAT, SC[6], "Dopo −50% serve +100% per tornare in pari."),
        (SC[6], SC[7], "5 giri così: Marco 24 €, Sara 95 €.")]


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    for k in range(len(words) - 1, 0, -1):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        if f.measureText(a) <= maxw and f.measureText(b) <= maxw and len(words) - k >= 2:
            return [a, b]
    return [s]


def subtitle(cv, t):
    for a, b, s in SUBS:
        if a <= t < b:
            f = font("InterDisplay-Bold.otf", 46); y = 1480
            for line in wrap(s, f):
                tw = f.measureText(line)
                cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(W / 2 - tw / 2 - 24, y - 38, W / 2 + tw / 2 + 24, y + 38), 18, 18), _paint(CREMA))
                text(cv, line, W / 2, y, 46, NAVY); y += 84


def figs(cv, t, sc):
    mx, sx, s = LAY[sc]
    marco.draw(cv, mx, GY, s, t); sara.draw(cv, sx, GY, s, t)
    for x, n in [(mx, "MARCO"), (sx, "SARA")]:
        spaced(cv, n, x, GY + 38, 30, CREMA, 0.2, "InterDisplay-Bold.otf")
    return mx, sx, s


def cloud_over(cv, ch, x, s, t, t0):
    j = ch.joints(t, x, GY, s); a = _ease_out(_clamp((t - t0) / 0.3))
    if a > 0: rain_cloud(cv, j["head_top"][0], j["head_top"][1] - 80 - 30 * (1 - a), t, 0.7 * a + 0.01)


def sparks_over(cv, ch, x, s, t, k=0.95):
    j = ch.joints(t, x, GY, s); sparkles(cv, j["H"][0], j["H"][1] + 30, t, k)


# ---------------------------------------------------------------- valori nel tempo e pile di monete (1 moneta = 5 €)
COIN_EUR, COIN_H = 5, 7.0
def ramp(t, t0, d=0.9): return _smooth((t - t0) / d)


def value(who, t):
    a1, a2 = (M1, M2) if who == "M" else (S1, S2)
    if t < SC[2] + 0.3: return START
    if t < SC[3]: return lerp(START, a1, ramp(t, SC[2] + 0.3))
    if t < SC[3] + 0.3: return a1
    if t < SC[6]: return lerp(a1, a2, ramp(t, SC[3] + 0.3))
    if t < SC[7]:                                  # 5 giri in 2,4 s: un giro ogni 0,48 s
        u = _clamp((t - SC[6] - 0.3) / 2.4) * 5
        k = int(u); f = u - k
        a = after(who, 2 * k); b = after(who, 2 * min(5, k + 1))
        return lerp(a, b, _smooth(f))
    return after(who, 10)


def ncoins(v): return int(round(v / COIN_EUR))


EVENTS = {"M": {}, "S": {}}                        # (moneta k) -> lista di (tempo, +1 arriva / -1 vola via)
for who in "MS":
    prev = ncoins(START); k = 0
    while k <= int(DUR * 120):
        t = k / 120; n = ncoins(value(who, t))
        if n > prev:
            for i in range(prev, n): EVENTS[who].setdefault(i, []).append((t, 1))
        elif n < prev:
            for i in range(n, prev): EVENTS[who].setdefault(i, []).append((t, -1))
        prev = n; k += 1
assert ncoins(M1) == 30 and ncoins(M2) == 15 and ncoins(S1) == 22 and ncoins(S2) == 20


def coin(cv, x, y, alpha=255):
    p1 = skia.Paint(AntiAlias=True, Color=skia.Color(*GOLD_D, alpha))
    p2 = skia.Paint(AntiAlias=True, Color=skia.Color(*GOLD, alpha))
    cv.drawOval(skia.Rect.MakeXYWH(x - 38, y - 10, 76, 20), p1)
    cv.drawOval(skia.Rect.MakeXYWH(x - 38, y - 10 - COIN_H + 1, 76, 20), p2)


def pile(cv, who, x, t, label=True):
    cv.drawOval(skia.Rect.MakeXYWH(x - 52, GY - 9, 104, 20), _paint((22, 30, 50)))
    n = ncoins(value(who, t)); ev = EVENTS[who]
    for k in range(max(n, max(ev.keys(), default=0) + 1)):
        yb = GY - 4 - k * COIN_H; jx = ((k * 37) % 7 - 3) * 0.9
        last = [e for e in ev.get(k, []) if e[0] <= t]
        if k < n:
            if last and last[-1][1] == 1 and t < last[-1][0] + 0.5:
                ta = last[-1][0]; u = (t - ta) / 0.16
                if u < 1: yb -= 150 * (1 - u) ** 2
                else: yb -= abs(9 * math.exp(-14 * (t - ta - 0.16)) * math.sin(24 * (t - ta - 0.16)))
            coin(cv, x + jx, yb)
        elif last and last[-1][1] == -1 and t < last[-1][0] + 0.45:   # moneta che vola via
            u = (t - last[-1][0]) / 0.45
            coin(cv, x + jx + 60 * u * (1 if who == "M" else -1), yb - 160 * _ease_out(u), int(255 * (1 - u)))
    if label:
        top = GY - 4 - n * COIN_H - 44
        text(cv, eur(value(who, t)), x, top, 36, CREMA)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    mx, sx, s = LAY[sc]
    if sc == 0:                                   # gancio
        spaced(cv, "INVESTI 100 €", W / 2, 250, 32, SAGE, 0.3)
        a = _ease_out(_clamp(tl / 0.4)) * (1 + impact(tl - 0.4, 0.06, rise=0.06, decay=7, freq=12))
        text(cv, "+50% e poi −50%", W / 2, 345, max(1, 100 * a), CREMA)
        if tl > 0.8: text(cv, "Sei in pari?", W / 2, 455, 64 * pop(tl - 0.8), GOLD)
        tag(cv, W / 2, 590, "A SÌ, 100 €  ·  B NO", tl > BEAT)
        figs(cv, t, sc)
    elif sc == 1:                                 # presentazione: l'unica differenza
        spaced(cv, "STESSI 100 €", W / 2, 250, 32, SAGE, 0.3)
        monitor(cv, mx, MON_Y, "MARCO", eur(START), "oscilla ±50%" if tl > 0.5 else " ", CREMA, SAGE, RED)
        monitor(cv, sx, MON_Y, "SARA", eur(START), "oscilla ±10%" if tl > 0.9 else " ", CREMA, SAGE, SAGE)
        figs(cv, t, sc)
        if tl > 0.3:
            pile(cv, "M", mx + 170, t, False); pile(cv, "S", sx - 170, t, False)
    elif sc in (2, 3):                            # anno 1 su, anno 2 giu'
        up = sc == 2
        spaced(cv, "ANNO 1" if up else "ANNO 2", W / 2, 250, 36, SAGE, 0.3)
        vm, vs = value("M", t), value("S", t)
        cm = GOLD if up else RED
        monitor(cv, mx, MON_Y, "MARCO", eur(vm), "+50%" if up else "−50%", cm if tl > 0.3 else CREMA, SAGE, cm)
        monitor(cv, sx, MON_Y, "SARA", eur(vs), "+10%" if up else "−10%", CREMA, SAGE, GOLD if up else RED)
        if up and tl > 0.9:
            sparks_over(cv, marco, mx, s, t); sparks_over(cv, sara, sx, s, t, 0.7)
        pile(cv, "M", mx + 170, t, False); pile(cv, "S", sx - 170, t, False)
        figs(cv, t, sc)
        if not up: cloud_over(cv, marco, mx, s, t, SC[3] + 1.4)
    elif sc == 4:                                 # il verdetto
        spaced(cv, "MEDIA DEI DUE ANNI", W / 2, 250, 32, SAGE, 0.3)
        text(cv, "0% per tutti e due", W / 2, 340, 76 * pop(tl), CREMA)
        if tl > BEAT:
            k = pop(tl - BEAT)
            tag(cv, mx + 10, 520, "MARCO " + eur(M2), True, RED, int(40 * k) + 1)
            tag(cv, sx - 10, 520, "SARA " + eur(S2), True, GOLD, int(40 * k) + 1)
        pile(cv, "M", mx + 170, t, False); pile(cv, "S", sx - 170, t, False)
        figs(cv, t, sc)
        cloud_over(cv, marco, mx, s, t, SC[4])
        if tl > BEAT: sparks_over(cv, sara, sx, s, t, 0.6)
    elif sc == 5:                                 # la regola da salvare
        spaced(cv, "PER TORNARE IN PARI", W / 2, 240, 32, SAGE, 0.3)
        rows = [("−10%", "+11%"), ("−25%", "+33%"), ("−50%", "+100%")]
        for i, (a, b) in enumerate(rows):
            ti = tl - 0.35 * i
            if ti <= 0: continue
            y = 345 + 105 * i; k = pop(ti, 0.3)
            last = i == 2
            text(cv, "se perdi " + a, W / 2 - 200, y, 50 * k, CREMA, "Inter-SemiBold.otf")
            text(cv, "→", W / 2 + 40, y, 50 * k, GREY, "Inter-SemiBold.otf")
            text(cv, "serve " + b, W / 2 + 250, y, 54 * k, GOLD if last else CREMA)
        if tl > 1.2:
            spaced(cv, "MARCO È A −25%: GLI SERVE +33%", W / 2, 640, 26, RED, 0.12, "Inter-SemiBold.otf")
        figs(cv, t, sc)
    elif sc == 6:                                 # 5 giri
        u = _clamp((tl - 0.3) / 2.4) * 5
        spaced(cv, "GIRO", W / 2, 240, 32, SAGE, 0.3)
        text(cv, f"{min(5, int(u) + 1) if tl > 0.3 else 1} di 5", W / 2, 325, 96, CREMA)
        monitor(cv, mx, MON_Y + 20, "MARCO ±50%", eur(value("M", t)), "versati 100 €", RED, RED)
        monitor(cv, sx, MON_Y + 20, "SARA ±10%", eur(value("S", t)), "versati 100 €", GOLD, SAGE)
        pile(cv, "M", mx + 170, t, False); pile(cv, "S", sx - 170, t, False)
        figs(cv, t, sc)
        cloud_over(cv, marco, mx, s, t, SC[6])
    else:                                         # chiusura
        a = pop(tl)
        text(cv, "Conta quanto oscilla,", W / 2, 270, 76 * a, CREMA)
        text(cv, "non solo la media.", W / 2, 365, 76 * a, GOLD)
        rrect(cv, W / 2, 510, 800, 110, 55, GOLD, stroke=5)
        text(cv, "Commenta ZEN per il regalo", W / 2, 510, 44, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salva e segui @zeni_thdigital", W / 2, 630, 40, SAGE, "Inter-SemiBold.otf")
        figs(cv, t, sc)
    subtitle(cv, t)
    text(cv, "Esempio ipotetico: rendimenti inventati, senza costi né tasse.", W / 2, 1680, 25, GREY, "Inter-Regular.otf")
    text(cv, "Esempio didattico. Non è consulenza finanziaria.", W / 2, 1715, 25, GREY, "Inter-Regular.otf")
    cv.drawRect(skia.Rect.MakeXYWH(0, 0, W * t / DUR, 8), _paint(GOLD))
    for c in SC[1:-1]:
        if 0 <= t - c < 0.12:
            p = skia.Paint(Color=skia.Color(*GOLD, int(255 * 0.22 * (1 - (t - c) / 0.12))))
            cv.drawRect(skia.Rect.MakeWH(W, H), p)


def check_layout():
    """controlli di regia: mani fuori dalla fascia icone a destra, teste sotto i monitor, pile libere"""
    worst = []
    for k in range(int(DUR * FPS)):
        t = k / FPS; sc = max(i for i in range(8) if t >= SC[i]); mx, sx, s = LAY[sc]
        for ch, x in ((marco, mx), (sara, sx)):
            j = ch.joints(t, x, GY, s)
            for key in ("tipL", "tipR"):
                px, py = j[key]
                if py > 1000: assert px < 960, (t, key, px, py)
                assert 0 < px < 1060, (t, key, px, py)
                if sc in (1, 2, 3, 4, 6): worst.append((py, t))
            if sc in (1, 2, 3, 4, 6): worst.append((j["head_top"][1] - 14 * s, t))
            if sc == 5: worst.append((j["head_top"][1] - 14 * s + 0.0, t))
    m = min(worst)
    assert m[0] > MON_Y + 115 + 8, ("tocca il monitor", m)
    # la pila piu' alta (Marco, 30 monete) deve restare sotto le teste e lontana dai monitor
    assert GY - 4 - 30 * COIN_H > MON_Y + 115 + 60
    return m


if __name__ == "__main__":
    if sys.argv[1] == "--snap":
        out = sys.argv[2]; ts = [float(x) for x in sys.argv[3].split(",")]
        os.makedirs(out, exist_ok=True)
        bg = dotted_background(W, H); surf = skia.Surface(W, H); cv = surf.getCanvas()
        strip = skia.Surface(360 * len(ts), 640); sc_ = strip.getCanvas()
        for i, t in enumerate(ts):
            frame(cv, t, bg); img = surf.makeImageSnapshot(); img.save(f"{out}/f_{t:05.2f}.png")
            sc_.drawImageRect(img, skia.Rect.MakeXYWH(360 * i, 0, 360, 640), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        strip.makeImageSnapshot().save(f"{out}/mini.png")
        sys.exit()
    print("controllo regia: punto piu' alto vicino ai monitor", check_layout())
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
