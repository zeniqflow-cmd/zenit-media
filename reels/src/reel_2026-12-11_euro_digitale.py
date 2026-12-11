# Reel "Metodo Zen #1: Euro digitale in 3 domande" (11/12/2026) - rig v3.2 (reels/src/omino_rig.py).
# Notizia: accordo politico Parlamento UE - Consiglio del 10/12/2026 sull'euro digitale.
# Metodo: 3 domande (cos'e', cosa resta, chi te lo chiede oggi). Sara spiega, Marco reagisce.
# Un solo numero nel video: "almeno 24 mesi" (fase preparatoria dopo la decisione della BCE).
# Uso: python3 reel_2026-12-11_euro_digitale.py OUT.mp4
#      python3 reel_2026-12-11_euro_digitale.py --snap CARTELLA 1.0,5.0,...
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SLATE, INK,
                       dotted_background, rain_cloud, sparkles, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS = 1080, 1920, 30
BEAT = 1.7
NB = [2, 2, 2, 2, 3, 2, 2, 2]                      # battute per scena
SC = [0.0]
for n in NB: SC.append(SC[-1] + n * BEAT)
DUR = SC[-1]                                       # 17 battute = 28,9 s
RED, RED_D = (184, 104, 90), (140, 76, 66)
GREY = (150, 160, 180)
PANEL = (24, 33, 54)
assert abs(DUR - 28.9) < 1e-9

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


def step_head(cv, n, q, tl):
    """intestazione del passo: pallino numerato + domanda"""
    k = pop(tl, 0.3)
    spaced(cv, "DOMANDA " + str(n), W / 2, 215, 30, SAGE, 0.3)
    text(cv, q, W / 2, 300, 72 * k, CREMA)


# ---------------------------------------------------------------- personaggi e regia
GY = 1380
SCALE = 1.25
MX, SX = 290, 760
omino_rig.JUMP_HEIGHT = 70

marco = Character(MARCO, facing=1, timeline=[
    (0, "idle"), (0.4, "surprised"), (BEAT, "think"),
    (SC[1], "think", 0), (SC[1] + BEAT, "pleased"),
    (SC[2], "pleased", 0), (SC[2] + BEAT, "happy"),
    (SC[3], "happy", 0), (SC[3] + 0.5, "surprised"), (SC[3] + BEAT, "think"),
    (SC[4], "idle", 0), (SC[4] + 0.4, "press_button"), (SC[4] + BEAT, "surprised"), (SC[4] + 2 * BEAT, "sad"),
    (SC[5], "pleased", 0),
    (SC[6], "idle", 0), (SC[6] + 0.3, "happy_jump"), (SC[6] + 0.3 + 1.2, "happy"),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle"), (BEAT, "explain"),
    (SC[1], "point_up", 0), (SC[1] + BEAT, "explain"),
    (SC[2], "explain", 0), (SC[2] + BEAT, "point_up"),
    (SC[3], "explain", 0), (SC[3] + BEAT, "think"),
    (SC[4], "idle", 0), (SC[4] + BEAT, "point"), (SC[4] + 2 * BEAT, "explain"),
    (SC[5], "point_up", 0),
    (SC[6], "happy", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "È arrivato l'euro digitale. Cosa cambia per te?"),
        (SC[0] + BEAT, SC[1], "3 domande. La terza ti salva da una truffa."),
        (SC[1], SC[1] + BEAT, "È moneta della banca centrale, come le banconote."),
        (SC[1] + BEAT, SC[2], "Non è una cripto e non è un investimento."),
        (SC[2], SC[2] + BEAT, "Le banconote restano: i negozi non potranno rifiutarle."),
        (SC[2] + BEAT, SC[3], "Uso base gratis. Funziona anche offline."),
        (SC[3], SC[3] + BEAT, "Ma attenzione: c'è un tetto a quanto puoi tenerci."),
        (SC[3] + BEAT, SC[4], "La cifra non è decisa. Serve a pagare, non a far crescere i soldi."),
        (SC[4], SC[4] + BEAT, "Ti arriva un SMS: «Attiva il tuo euro digitale»."),
        (SC[4] + BEAT, SC[4] + 2 * BEAT, "È una truffa: oggi nessuno può attivarlo."),
        (SC[4] + 2 * BEAT, SC[5], "Manca il voto finale, poi almeno 24 mesi di preparazione."),
        (SC[5], SC[6], "Cos'è, cosa resta, chi te lo chiede. Salvalo."),
        (SC[6], SC[7], "Ora lo spieghi a casa. E non ci caschi."),
        (SC[7], SC[8], "Lo useresti? Scrivi A, B o C.")]
for a, b, s in SUBS: assert b - a >= 1.5, s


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
def coin_e(cv, x, y, r, a=1.0):
    """moneta-euro digitale: cerchio oro con il simbolo € e un'onda wifi"""
    rrect(cv, x, y, 2 * r, 2 * r, r, GOLD_D); rrect(cv, x - 4, y - 4, 2 * r - 8, 2 * r - 8, r - 4, GOLD)
    text(cv, "€", x - 4, y - 4, r * 1.15, NAVY)
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, Color=skia.Color(*CREMA),
                   StrokeCap=skia.Paint.kRound_Cap)
    for i, rr in enumerate((22, 40)):
        cv.drawArc(skia.Rect.MakeXYWH(x + r * 0.75 - rr, y - r * 0.75 - rr, 2 * rr, 2 * rr), -80, 70, False, p)


def banknote(cv, x, y, w=230, h=118):
    rrect(cv, x, y, w, h, 14, SAGE); rrect(cv, x, y, w - 20, h - 20, 10, CREMA, stroke=3)
    text(cv, "€", x, y, 64, CREMA)


def phone(cv, x, y, tl):
    pw, ph = 420, 330
    rrect(cv, x, y, pw, ph, 40, (14, 20, 36)); rrect(cv, x, y, pw - 24, ph - 24, 30, (238, 234, 226))
    spaced(cv, "MESSAGGI", x, y - ph / 2 + 44, 20, GREY, 0.2, "Inter-SemiBold.otf")
    k = pop(tl - 0.2, 0.3)
    if tl > 0.2:
        bw, bh = 370 * k, 190 * k
        rrect(cv, x, y + 30, bw, bh, 26, (210, 214, 222))
        if k > 0.9:
            for i, l in enumerate(["Attiva subito il tuo", "euro digitale:", "tocca il link qui sotto"]):
                text(cv, l, x, y - 15 + 44 * i, 30, NAVY, "Inter-SemiBold.otf")
    if tl > BEAT:                                  # timbro TRUFFA
        a = pop(tl - BEAT, 0.25) * (1 + impact(tl - BEAT - 0.25, 0.08, rise=0.05, decay=8, freq=12))
        cv.save(); cv.translate(x, y + 20); cv.rotate(-12); cv.scale(a, a)
        rrect(cv, 0, 0, 330, 96, 16, RED, stroke=9)
        text(cv, "TRUFFA", 0, 0, 66, RED)
        cv.restore()


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #1", W / 2, 130, 24, GOLD, 0.3, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio + promessa + ciclo aperto
        spaced(cv, "ACCORDO UE DEL 10 DICEMBRE", W / 2, 215, 28, SAGE, 0.25)
        a = _ease_out(_clamp(tl / 0.4)) * (1 + impact(tl - 0.4, 0.06, rise=0.06, decay=7, freq=12))
        text(cv, "Euro digitale:", W / 2, 320, max(1, 96 * a), CREMA)
        text(cv, "cosa cambia per te?", W / 2, 425, max(1, 84 * a), GOLD)
        if tl > BEAT: tag(cv, W / 2, 570, "3 DOMANDE IN 30 SECONDI", True, GOLD, 34 * pop(tl - BEAT, 0.3))
        figs(cv, t)
    elif sc == 1:                                  # domanda 1: cos'e'
        step_head(cv, 1, "Cos'è?", tl)
        if tl > 0.3: coin_e(cv, W / 2 - 150, 470, 70 * pop(tl - 0.3)); banknote(cv, W / 2 + 120, 470) if tl > 0.6 else None
        if tl > 0.6: text(cv, "=", W / 2 - 30, 470, 60, CREMA)
        if tl > BEAT:
            tag(cv, W / 2 - 170, 610, "NON È CRIPTO", False, size=30)
            tag(cv, W / 2 + 190, 610, "NON RENDE", False, size=30)
        figs(cv, t)
    elif sc == 2:                                  # domanda 2: cosa resta
        step_head(cv, 2, "Cosa resta?", tl)
        if tl > 0.3: banknote(cv, W / 2, 440); text(cv, "Il contante resta", W / 2, 555, 52 * pop(tl - 0.3), CREMA)
        if tl > BEAT: tag(cv, W / 2, 635, "USO BASE GRATIS · ANCHE OFFLINE", True, GOLD, int(32 * pop(tl - BEAT, 0.3)) + 1)
        figs(cv, t)
    elif sc == 3:                                  # rilancio: ma attenzione
        spaced(cv, "MA ATTENZIONE…", W / 2, 215, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "C'è un tetto", W / 2, 310, 88 * k, CREMA)
        # portafoglio con una barra che si riempie fino al tetto
        bx, by, bw, bh = W / 2, 470, 560, 70
        rrect(cv, bx, by, bw, bh, 35, PANEL); rrect(cv, bx, by, bw, bh, 35, CREMA, stroke=5)
        fill = _smooth(_clamp((tl - 0.3) / 1.0))
        if fill > 0.02:
            fw = (bw - 20) * fill
            cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - bw / 2 + 10, by - bh / 2 + 10, fw, bh - 20), 25, 25), _paint(GOLD))
        text(cv, "tetto: cifra non ancora decisa", bx, by + 80, 32, GREY, "Inter-SemiBold.otf")
        if tl > BEAT: text(cv, "Serve a pagare, non a far crescere i soldi", W / 2, 625, 36 * pop(tl - BEAT, 0.3) + 1, GOLD, "Inter-SemiBold.otf")
        figs(cv, t)
    elif sc == 4:                                  # domanda 3: chi te lo chiede oggi -> chiude il ciclo
        spaced(cv, "DOMANDA 3", W / 2, 215, 30, SAGE, 0.3)
        text(cv, "Chi te lo chiede oggi?", W / 2, 290, 64 * pop(tl, 0.3), CREMA)
        phone(cv, W / 2, 520, tl)
        figs(cv, t)
        if tl > 2 * BEAT: cloud_over(cv, marco, MX, t, SC[4] + 2 * BEAT) if tl < 2 * BEAT + 1.0 else None
    elif sc == 5:                                  # riepilogo del metodo
        spaced(cv, "IL METODO IN 3 DOMANDE", W / 2, 215, 30, SAGE, 0.3)
        rows = [("1", "Cos'è?", "contante digitale"), ("2", "Cosa resta?", "il contante"), ("3", "Chi lo chiede oggi?", "nessuno")]
        for i, (n, q, a) in enumerate(rows):
            ti = tl - 0.3 * i
            if ti <= 0: continue
            y = 310 + 115 * i; k = pop(ti, 0.3)
            rrect(cv, 150, y, 74 * k, 74 * k, 37 * k, GOLD); text(cv, n, 150, y, 44 * k, NAVY)
            text(cv, q, 215, y, 46 * k, CREMA, "InterDisplay-Bold.otf", "l")
            f = font("Inter-SemiBold.otf", 38 * k); w = f.measureText(a)
            text(cv, a, 960 - w, y, 38 * k, RED if i == 2 else GOLD, "Inter-SemiBold.otf", "l")
        figs(cv, t)
    elif sc == 6:                                  # risultato con emozione
        a = pop(tl)
        text(cv, "Ora lo sai spiegare.", W / 2, 300, 80 * a, CREMA)
        text(cv, "E non ci caschi.", W / 2, 400, 80 * a, GOLD)
        if tl > 0.9: sparks_over(cv, marco, MX, t); sparks_over(cv, sara, SX, t, 0.7)
        figs(cv, t)
    else:                                          # CTA
        a = pop(tl)
        text(cv, "Lo useresti?", W / 2, 240, 76 * a, CREMA)
        text(cv, "A sì  ·  B no  ·  C dipende", W / 2, 335, 48 * a, GOLD, "Inter-SemiBold.otf")
        rrect(cv, W / 2, 470, 800, 110, 55, GOLD, stroke=5)
        text(cv, "Commenta ZEN per il regalo", W / 2, 470, 44, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salva e segui @zeni_thdigital", W / 2, 585, 40, SAGE, "Inter-SemiBold.otf")
        text(cv, "Segui per il prossimo metodo", W / 2, 650, 32, GREY, "Inter-SemiBold.otf")
        figs(cv, t)
    subtitle(cv, t)
    text(cv, "Accordo politico UE del 10/12/2026: manca ancora il voto finale.", W / 2, 1680, 25, GREY, "Inter-Regular.otf")
    text(cv, "Esempio didattico. Non è consulenza finanziaria.", W / 2, 1715, 25, GREY, "Inter-Regular.otf")
    cv.drawRect(skia.Rect.MakeXYWH(0, 0, W * t / DUR, 8), _paint(GOLD))
    for c in SC[1:-1]:
        if 0 <= t - c < 0.12:
            p = skia.Paint(Color=skia.Color(*GOLD, int(255 * 0.22 * (1 - (t - c) / 0.12))))
            cv.drawRect(skia.Rect.MakeWH(W, H), p)


def check_layout():
    """mani fuori dalla fascia icone a destra e dentro lo schermo; teste sotto i cartelli (y > 690)"""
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
        assert y > (470 if sc == 6 else 700), ("tocca i cartelli", y, t, key, sc)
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
