# Reel omino_pac (3/12/2026) - primo Reel con il rig v3 (reels/src/omino_rig.py, scheda reels/STILE_OMINO.md).
# Storia di fantasia: Marco e Sara, stesso PAC da 100 € ogni 30 giorni. Una sola differenza:
# al giorno 600 (borsa -20%) Marco vende, Sara continua.
# Uso: python3 reel_2026-12-03_omino_pac.py OUT.mp4
#      python3 reel_2026-12-03_omino_pac.py --snap CARTELLA 1.0,5.0,...   (PNG piena risoluzione + striscia a 360 px)
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SLATE, INK,
                       dotted_background, rain_cloud, sparkles, PRESS_CONTACT, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS = 1080, 1920, 30
BEAT = 1.7
DUR = 16 * BEAT                                   # 27,2 s
SC = [0, 2 * BEAT, 4 * BEAT, 6 * BEAT, 8 * BEAT, 12 * BEAT, 14 * BEAT, 16 * BEAT]
RED, RED_D = (184, 104, 90), (140, 76, 66)       # rosso desaturato
GREY = (150, 160, 180)


def lerp(a, b, t): return a + (b - a) * t


# ---------------------------------------------------------------- numeri (storia di fantasia, ricalcolati qui)
def path(Pk, Q):
    pr = []
    for m in range(41):
        if m <= 10: pr.append(1 + (Pk - 1) * m / 10)
        elif m <= 20: pr.append(Pk + (0.8 * Pk - Pk) * (m - 10) / 10)
        else: pr.append(0.8 * Pk + (Q - 0.8 * Pk) * (m - 20) / 20)
    return pr


def _val(pr, m): return sum(100 / p for p in pr[:m + 1]) * pr[m]


def _solve(f, lo, hi, target):
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) < target: lo = mid
        else: hi = mid
    return mid


PK = _solve(lambda x: _val(path(x, 1), 20), 1.0, 2.0, 1830)
QQ = _solve(lambda x: _val(path(PK, x), 40), 0.5, 5.0, 4822)
PR = path(PK, QQ)


def versati(day): return 100 * (int(day // 30) + 1)


def prezzo(day):
    f = day / 30; a = min(40, int(f)); b = min(40, a + 1)
    return lerp(PR[a], PR[b], f - a)


def valore(day):
    m = min(40, int(day // 30))
    return sum(100 / p for p in PR[:m + 1]) * prezzo(day)


assert round(_val(PR, 20)) == 1830 and versati(600) == 2100
assert round(_val(PR, 40)) == 4822 and versati(1200) == 4100
assert round(_val(PR, 10)) == 1159 and versati(300) == 1100
assert round((PK - 1) * 100) == 11 and round((QQ / (0.8 * PK) - 1) * 100) == 37
assert round(valore(300)) == 1159 and round(valore(600)) == 1830 and round(valore(1200)) == 4822


def eur(v): return f"{int(round(v)):,}".replace(",", ".") + " €"
def num(v): return f"{int(round(v)):,}".replace(",", ".")


# ---------------------------------------------------------------- testo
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


def tag(cv, x, y, s, strong=False, col=GOLD):
    f = font("InterDisplay-Bold.otf", 34); w = f.measureText(s) + 60
    if strong: rrect(cv, x, y, w, 68, 34, col)
    else: rrect(cv, x, y, w, 68, 34, CREMA, stroke=4)
    text(cv, s, x, y, 34, NAVY if strong else CREMA)


def monitor(cv, x, y, title, value, sub, col=CREMA, tcol=SAGE):
    w, h = 430, 230
    rrect(cv, x, y, w, h, 22, (24, 33, 54)); rrect(cv, x, y, w, h, 22, CREMA, stroke=6)
    spaced(cv, title, x, y - h / 2 + 40, 24, tcol, 0.18)
    text(cv, value, x, y + 4, 72, col)
    text(cv, sub, x, y + h / 2 - 36, 26, GREY, "Inter-Medium.otf")


def counter(cv, day):
    spaced(cv, "GIORNO", W / 2, 250, 32, SAGE, 0.3)
    text(cv, num(day), W / 2, 335, 110, CREMA)


def chart(cv, x0, y0, w, h, upto, mark):
    lo, hi = min(PR) * 0.97, max(PR) * 1.03
    def P(day): return (x0 + w * day / 1200, y0 + h - h * (prezzo(day) - lo) / (hi - lo))
    cv.drawLine(x0, y0 + h, x0 + w, y0 + h, _paint(SLATE, stroke=6))
    n = max(1, int(upto / 10))
    p = skia.Path(); p.moveTo(*P(0))
    for i in range(1, n + 1): p.lineTo(*P(upto * i / n))
    cv.drawPath(p, _paint(GOLD, stroke=14))
    ex, ey = P(upto); cv.drawCircle(ex, ey, 22, _paint(GOLD))
    if mark:
        sx, sy = P(600)
        cv.drawCircle(sx, sy, 26, _paint(RED))
        text(cv, "Marco vende", sx, sy + 70, 44, RED, "Inter-SemiBold.otf")


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
# scala per scena (STILE_OMINO.md): 1.45 senza monitor, 1.25 con i monitor/grafico in alto
LAY = {0: (290, 765, 1.45), 1: (300, 780, 1.25), 2: (300, 780, 1.25), 3: (270, 845, 1.45),
       4: (300, 780, 1.25), 5: (290, 790, 1.25), 6: (280, 790, 1.3)}
MON_Y = 528
omino_rig.JUMP_HEIGHT = 62        # salto basso: i due monitor sono sopra le teste (vedi controllo in fondo)

marco = Character(MARCO, facing=1, timeline=[
    (0, "idle"), (BEAT, "surprised"),
    (SC[1], "idle", 0), (SC[1] + BEAT, "happy"),
    (SC[2], "idle", 0), (SC[2] + 1.3, "sad"),
    (SC[3], "sad", 0), (SC[3] + 0.3, "press_button"), (SC[3] + BEAT, "sad"),
    (SC[4], "think", 0), (SC[4] + 2 * BEAT, "sad"),
    (SC[5], "idle", 0),
    (SC[6], "idle", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (BEAT + 0.15, "surprised"),
    (SC[1], "idle", 0), (SC[1] + BEAT + 0.1, "happy"),
    (SC[2], "idle", 0), (SC[2] + 1.4, "sad"),
    (SC[3], "sad", 0), (SC[3] + BEAT, "point_up"),
    (SC[4], "pleased", 0), (SC[4] + 3 * BEAT, "happy_jump"),
    (SC[5], "point", 0),
    (SC[6], "explain", 0)])
T_PRESS = SC[3] + 0.3 + PRESS_CONTACT
BTN = marco.joints(T_PRESS, LAY[3][0], GY, LAY[3][2])["tipR"]

SUBS = [(SC[0], SC[1], "Marco e Sara: stesso PAC da 100 € al mese."),
        (SC[1], SC[2], "I primi 300 giorni va tutto bene."),
        (SC[2], SC[3], "Poi la borsa scende del 20%: PAC in rosso."),
        (SC[3], SC[4], "Giorno 600: Marco vende. Sara no."),
        (SC[4], SC[4] + 2 * BEAT, "Sara continua e compra quote a sconto."),
        (SC[4] + 2 * BEAT, SC[5], "Marco ha 1.830 € (ne aveva versati 2.100)."),
        (SC[5], SC[6], "Giorno 1.200: Sara ha 4.822 €.")]


def wrap(s, f, maxw=980):
    words = s.split(" ")
    if f.measureText(s) <= maxw: return [s]
    # due righe al massimo, la prima la piu' lunga possibile senza lasciare parole orfane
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


# ---------------------------------------------------------------- pile di monete (scena 5)
COIN_EUR, COIN_H = 100, 7.0        # una moneta = 100 €, spessa 7 px


def day5(t): return lerp(600, 1200, _smooth((t - SC[4]) / 6.0))


# istante in cui arriva ogni moneta della pila di Sara (altezza proporzionale al contatore)
ARRIVE = {}
_k = 0
while _k <= int(6.8 * 120):
    _t = SC[4] + _k / 120; _n = int(valore(day5(_t)) // COIN_EUR)
    for _i in range(_n):
        ARRIVE.setdefault(_i, _t if _k else -1.0)
    _k += 1
assert int(valore(day5(SC[5] - 1e-6)) // COIN_EUR) == 48 and int(1830 // COIN_EUR) == 18


def pile(cv, x, n, t, arrivals=None):
    cv.drawOval(skia.Rect.MakeXYWH(x - 52, GY - 9, 104, 20), _paint((22, 30, 50)))
    for k in range(n):
        yb = GY - 4 - k * COIN_H
        jx = ((k * 37) % 7 - 3) * 0.9
        ta = arrivals.get(k, -1.0) if arrivals else -1.0
        if ta > 0 and t < ta + 0.5:
            u = (t - ta) / 0.16
            if u < 1: yb -= 150 * (1 - u) ** 2                       # cade
            else: yb -= abs(9 * math.exp(-14 * (t - ta - 0.16)) * math.sin(24 * (t - ta - 0.16)))   # piccolo rimbalzo
        cv.drawOval(skia.Rect.MakeXYWH(x + jx - 38, yb - 10, 76, 20), _paint(GOLD_D))
        cv.drawOval(skia.Rect.MakeXYWH(x + jx - 38, yb - 10 - COIN_H + 1, 76, 20), _paint(GOLD))
        if k == n - 1:
            cv.drawOval(skia.Rect.MakeXYWH(x + jx - 24, yb - 6 - COIN_H, 48, 12), _paint(GOLD_D, stroke=2.4))


def sparks_over(cv, ch, x, s, t):
    j = ch.joints(t, x, GY, s); sparkles(cv, j["H"][0], j["H"][1] + 30, t, 0.95)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(7) if t >= SC[i]); tl = t - SC[sc]
    mx, sx, s = LAY[sc]
    if sc == 0:                                   # gancio
        spaced(cv, "GIORNO 600 · BORSA −20%", W / 2, 250, 32, RED, 0.25)
        a = _ease_out(_clamp(tl / 0.4)) * (1 + impact(tl - 0.4, 0.06, rise=0.06, decay=7, freq=12))
        text(cv, "Tu cosa fai?", W / 2, 345, max(1, 100 * a), CREMA)
        tag(cv, W / 2, 500, "A VENDI  ·  B CONTINUI IL PAC", tl > BEAT)
        figs(cv, t, sc)
    elif sc == 1:                                 # giorni 0-300
        day = lerp(0, 300, _smooth(tl / 2.6))
        counter(cv, day)
        for x, nm in [(mx, "PAC MARCO"), (sx, "PAC SARA")]:
            monitor(cv, x, MON_Y, nm, eur(valore(day)), "versati " + eur(versati(day)))
        if tl > BEAT:
            sparks_over(cv, marco, mx, s, t); sparks_over(cv, sara, sx, s, t)
        figs(cv, t, sc)
    elif sc == 2:                                 # giorni 300-600: -20%
        day = lerp(300, 600, _smooth(tl / 2.6))
        counter(cv, day)
        down = tl > 1.3
        for x, nm in [(mx, "PAC MARCO"), (sx, "PAC SARA")]:
            monitor(cv, x, MON_Y, "BORSA −20%" if down else nm, eur(valore(day)), "versati " + eur(versati(day)),
                    RED if down else CREMA, RED if down else SAGE)
        figs(cv, t, sc)
        if down:
            cloud_over(cv, marco, mx, s, t, SC[2] + 1.3); cloud_over(cv, sara, sx, s, t, SC[2] + 1.4)
    elif sc == 3:                                 # giorno 600: Marco vende
        spaced(cv, "GIORNO 600", W / 2, 250, 32, SAGE, 0.3)
        text(cv, "Tutti vendono.", W / 2, 340, 88, CREMA)
        if tl > BEAT:
            tag(cv, mx + 20, 520, "VENDUTO: 1.830 €", True, RED)
            tag(cv, sx - 20, 520, "SARA CONTINUA", True)
        bx, by = BTN
        press = max(0.0, impact(t - T_PRESS, 1.0, rise=0.03, decay=9, freq=14)) if t >= T_PRESS else 0.0
        on = int(t * 4) % 2 == 0 and t < T_PRESS
        top = by + 14 + 10 * press
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx - 26, by + 32, bx + 26, GY + 10), 6, 6), _paint(SLATE))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx - 56, by + 24, bx + 56, by + 44), 9, 9), _paint((86, 102, 132)))
        cv.drawOval(skia.Rect.MakeLTRB(bx - 38, top - 13, bx + 38, top + 16), _paint(RED_D))
        cv.drawOval(skia.Rect.MakeLTRB(bx - 38, top - 20, bx + 38, top + 9), _paint(RED))
        rrect(cv, bx, by + 120, 140, 60, 30, RED if on else RED_D)
        text(cv, "VENDI", bx, by + 120, 34, CREMA)
        figs(cv, t, sc)
    elif sc == 4:                                 # giorni 600-1200
        day = lerp(600, 1200, _smooth(tl / 6.0))
        counter(cv, day)
        v = valore(day)
        monitor(cv, mx, MON_Y, "MARCO · CONTANTI", eur(1830), "versati 2.100 €", RED, RED)
        monitor(cv, sx, MON_Y, "PAC SARA", eur(v), "versati " + eur(versati(day)), GOLD if v > versati(day) else CREMA)
        if t > SC[4] + 3 * BEAT + 0.3:
            sparks_over(cv, sara, sx, s, t)
        pile(cv, mx + 170, int(1830 // COIN_EUR), t)                      # Marco: contanti, la pila resta ferma
        nS = int(v // COIN_EUR)
        pile(cv, sx - 170, nS, t, ARRIVE)                                 # Sara: la pila cresce col PAC
        figs(cv, t, sc)
        if t > SC[4] + 2 * BEAT:
            cloud_over(cv, marco, mx, s, t, SC[4] + 2 * BEAT)
    elif sc == 5:                                 # grafico
        spaced(cv, "PREZZO INVENTATO · 1.200 GIORNI", W / 2, 230, 30, SAGE, 0.2)
        chart(cv, 110, 290, 860, 250, lerp(0, 1200, _smooth(tl / 1.2)), tl > 1.2)
        tag(cv, W / 2, 680, "SARA 4.822 €  ·  MARCO 1.830 €", True)
        figs(cv, t, sc)
    else:                                         # chiusura
        a = min(1.05, max(0.05, _ease_out(tl / 0.4)))
        text(cv, "Nei cali il PAC", W / 2, 280, 84 * a, CREMA)
        text(cv, "compra a sconto.", W / 2, 380, 84 * a, GOLD)
        rrect(cv, W / 2, 520, 780, 110, 55, GOLD, stroke=5)
        text(cv, "Commenta ZEN per il regalo", W / 2, 520, 44, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salva e segui @zeni_thdigital", W / 2, 640, 40, SAGE, "Inter-SemiBold.otf")
        figs(cv, t, sc)
    subtitle(cv, t)
    text(cv, "Storia di fantasia: 100 € al mese, prezzo inventato (+11%, −20%, poi +37%).", W / 2, 1680, 25, GREY, "Inter-Regular.otf")
    text(cv, "Senza costi né tasse. Esempio didattico. Non è consulenza finanziaria.", W / 2, 1715, 25, GREY, "Inter-Regular.otf")
    cv.drawRect(skia.Rect.MakeXYWH(0, 0, W * t / DUR, 8), _paint(GOLD))
    for c in SC[1:-1]:
        if 0 <= t - c < 0.12:
            p = skia.Paint(Color=skia.Color(*GOLD, int(255 * 0.22 * (1 - (t - c) / 0.12))))
            cv.drawRect(skia.Rect.MakeWH(W, H), p)


def check_layout():
    """controlli di regia: mani fuori dalla fascia icone a destra, niente sovrapposizioni coi monitor"""
    worst = []
    for k in range(int(DUR * FPS)):
        t = k / FPS; sc = max(i for i in range(7) if t >= SC[i]); mx, sx, s = LAY[sc]
        for ch, x in ((marco, mx), (sara, sx)):
            j = ch.joints(t, x, GY, s)
            for key in ("tipL", "tipR"):
                px, py = j[key]
                if py > 1000: assert px < 960, (t, key, px, py)
                assert 0 < px < 1060, (t, key, px, py)
                if sc in (1, 2, 4): worst.append((py, t))
            if sc in (1, 2, 4): worst.append((j["head_top"][1] - 14 * s, t))
    m = min(worst)
    assert m[0] > MON_Y + 115 + 8, ("tocca il monitor", m)
    return m


if __name__ == "__main__":
    if sys.argv[1] == "--snap":
        out = sys.argv[2]; ts = [float(x) for x in sys.argv[3].split(",")]
        os.makedirs(out, exist_ok=True)
        bg = dotted_background(W, H); surf = skia.Surface(W, H); cv = surf.getCanvas()
        strip = skia.Surface(360 * len(ts), 640); sc_ = strip.getCanvas()
        for i, t in enumerate(ts):
            frame(cv, t, bg); img = surf.makeImageSnapshot(); img.save(f"{out}/pac_{t:05.2f}.png")
            sc_.drawImageRect(img, skia.Rect.MakeXYWH(360 * i, 0, 360, 640), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        strip.makeImageSnapshot().save(f"{out}/pac_mini.png")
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
