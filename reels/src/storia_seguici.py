# Storia IG "Seguici su YouTube" (15/12/2026) - rig v3.2 (reels/src/omino_rig.py).
# Formato "gancio interrotto": Sara attacca un gancio del Metodo Zen, Marco entra di corsa e la ferma
# ("ASPETTA!"), Sara rimanda al canale YouTube dove c'e' il metodo completo.
# Solo voce di Sara (Leda): Marco parla con il fumetto, senza voce.
# Zona sicura storie IG: niente testo sopra y 250 (barra e profilo) e sotto y 1660 (campo risposta).
# Uso:
#   python3 storia_seguici.py voce OUT_DIR           -> OUT_DIR/voce.wav + OUT_DIR/timeline.json (1 richiesta Gemini TTS)
#   python3 storia_seguici.py video OUT_DIR OUT.mp4  -> video con la voce
#   python3 storia_seguici.py snap OUT_DIR CARTELLA 1.0,3.0,...
# Variante: STORIA=<nome> sceglie un copione da COPIONI (default "youtube_stipendio").
import os, sys, json, math, subprocess, time
import numpy as np, soundfile as sf
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, INK,
                       dotted_background, sparkles, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS, SR = 1080, 1920, 30, 24000
GREY = (150, 160, 180)
PANEL = (24, 33, 54)

# Ogni copione: gancio di un Metodo Zen gia' uscito (max 8 parole), frase interrotta, fumetto di Marco,
# poi 3 frasi di Sara. TikTok non si cita finche' non pubblica (profilo vuoto).
COPIONI = {
    "youtube_stipendio": dict(
        serie="METODO ZEN #3",
        gancio=("Lo stipendio", "sparisce?"),
        frasi=["Lo stipendio sparisce? Ecco dove va.",
               "Passo uno: scarica l'estratto conto dell'ultimo mese.",
               "Ah, giusto! Il metodo completo è su YouTube.",
               "Cerca Zenith Digital e iscriviti.",
               "E presto arrivano anche i video lunghi."],
        taglio=1.15,                       # la frase 2 si interrompe dopo questi secondi
        fumetto=("ASPETTA!", "Il resto è su YouTube!"),
        canale="Zenith Digital"),
}
C = COPIONI[os.environ.get("STORIA", "youtube_stipendio")]
SUBS_TXT = ["Lo stipendio sparisce? Ecco dove va.", "Passo 1: sca…",
            "Ah, giusto! Il metodo completo è su YouTube.", "Cerca Zenith Digital e iscriviti.",
            "E presto arrivano anche i video lunghi."] if os.environ.get("STORIA", "youtube_stipendio") == "youtube_stipendio" else C["frasi"]

FONT = "/usr/share/fonts/opentype/inter/"
_tf = {}


def font(name, size):
    if name not in _tf: _tf[name] = skia.Typeface.MakeFromFile(FONT + name)
    f = skia.Font(_tf[name], size); f.setEdging(skia.Font.Edging.kAntiAlias); return f


def text(cv, s, x, y, size, col, name="InterDisplay-Bold.otf", align="c"):
    f = font(name, max(1, size)); w = f.measureText(s)
    cv.drawString(s, x - w / 2 if align == "c" else x, y + size * 0.36, f, _paint(col)); return w


def spaced(cv, s, x, y, size, col, sp=0.2, name="Inter-Medium.otf"):
    f = font(name, size); ws = [f.measureText(c) for c in s]; tw = sum(ws) + sp * size * (len(s) - 1)
    x0 = x - tw / 2
    for c, w in zip(s, ws):
        cv.drawString(c, x0, y + size * 0.36, f, _paint(col)); x0 += w + sp * size


def rrect(cv, x, y, w, h, r, col, stroke=None):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), r, r)
    cv.drawRRect(rr, _paint(col, stroke=stroke, cap=False) if stroke else _paint(col))


def pop(tl, d=0.35): return max(0.0, min(1.05, _ease_out(tl / d))) if tl > 0 else 0.0


def stroke_paint(col, w):
    return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*col),
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


# ---------------------------------------------------------------- voce e tempi
def voce(out):
    """1 sola richiesta Gemini TTS (voce Leda), poi taglio per frase; la frase 2 si interrompe a C['taglio'] s."""
    import voce_gemini
    os.makedirs(os.path.join(out, "frasi"), exist_ok=True)
    clips = voce_gemini.synth_all(C["frasi"], "Leda", "gemini-3.1-flash-tts-preview", os.path.join(out, "frasi"))
    cut = int(C["taglio"] * SR); c2 = clips[1][:cut].copy()
    c2[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))          # taglio netto ma senza click
    clips[1] = c2
    t = 0.25; starts = []; pieces = []
    for i, au in enumerate(clips):
        if i == 2: t += 1.25                                             # spazio per il fumetto di Marco
        starts.append(round(t, 3)); pieces.append((t, au))
        t += len(au) / SR + (0.02 if i == 0 else 0.12)
    dur = round(max(t + 1.6, starts[-1] + 3.0), 3)                       # coda: cartello finale da leggere
    track = np.zeros(int(dur * SR) + SR, np.float32)
    for t0, au in pieces:
        i0 = int(t0 * SR); track[i0:i0 + len(au)] += au
    track = track / max(1e-6, np.abs(track).max()) * 0.89
    sf.write(os.path.join(out, "voce.wav"), np.stack([track, track], 1), SR)
    ends = [round(s + len(a) / SR, 3) for s, (_, a) in zip(starts, pieces)]
    json.dump({"starts": starts, "ends": ends, "dur": dur}, open(os.path.join(out, "timeline.json"), "w"), indent=1)
    for s, e, x in zip(starts, ends, C["frasi"]): print(f"{s:5.2f}-{e:5.2f}  {x}")
    print("durata", dur)


TL = None
def load_tl(out):
    global TL, ST, EN, DUR, T_CUT, T_RES
    TL = json.load(open(os.path.join(out, "timeline.json")))
    ST, EN, DUR = TL["starts"], TL["ends"], TL["dur"]
    T_CUT = EN[1]                    # Marco interrompe qui
    T_RES = ST[2]                    # Sara riprende


# ---------------------------------------------------------------- regia
GY, SCALE = 1380, 1.25
MX, SX = 290, 770


def build_chars():
    global marco, sara
    marco = Character(MARCO, facing=1, timeline=[
        (0, "idle"), (T_CUT - 0.75, "walk"), (T_CUT - 0.05, "point"),
        (T_RES, "explain"), (ST[3], "pleased"), (ST[4], "happy")])
    sara = Character(SARA, facing=-1, timeline=[
        (0, "explain"), (ST[1], "point_up"), (T_CUT, "surprised", 0),
        (T_RES, "pleased"), (T_RES + 0.5, "explain"), (ST[3], "point"),
        (ST[4], "happy")])


def marco_x(t):
    """Marco entra di corsa da sinistra e si ferma al suo posto nell'istante dell'interruzione."""
    a = _clamp((t - (T_CUT - 0.75)) / 0.7)
    return -260 + (MX + 260) * _ease_out(a)


def bubble(cv, x, y, tl, l1, l2):
    k = pop(tl, 0.22) * (1 + impact(tl - 0.22, 0.08, rise=0.04, decay=8, freq=13))
    if k <= 0.01: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    f1 = font("InterDisplay-Black.otf", 96); f2 = font("Inter-SemiBold.otf", 40)
    bw = max(f1.measureText(l1), f2.measureText(l2)) + 90; bh = 210
    p = skia.Path(); p.moveTo(-bw * 0.28, bh / 2 - 10); p.lineTo(-bw * 0.40, bh / 2 + 70); p.lineTo(-bw * 0.10, bh / 2 - 10); p.close()
    cv.drawPath(p, _paint(CREMA))
    rrect(cv, 0, 0, bw, bh, 48, CREMA)
    text(cv, l1, 0, -36, 96, NAVY, "InterDisplay-Black.otf")
    text(cv, l2, 0, 56, 40, NAVY, "Inter-SemiBold.otf")
    cv.restore()


def play_badge(cv, x, y, s, col=GOLD):
    rrect(cv, x, y, 1.42 * s, s, 0.3 * s, col)
    p = skia.Path(); p.moveTo(x - 0.18 * s, y - 0.24 * s); p.lineTo(x + 0.28 * s, y); p.lineTo(x - 0.18 * s, y + 0.24 * s); p.close()
    cv.drawPath(p, _paint(NAVY))


def search_bar(cv, x, y, tl, name):
    """barra di ricerca con il nome del canale che si scrive da solo"""
    k = pop(tl, 0.3)
    if k <= 0.01: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 860, 120, 60, CREMA)
    cv.drawCircle(-370, -8, 22, stroke_paint(NAVY, 7)); cv.drawLine(-354, 8, -336, 26, stroke_paint(NAVY, 7))
    n = int(_clamp((tl - 0.25) / 0.7) * len(name)); typed = name[:n]
    w = text(cv, typed, -300, 0, 54, NAVY, "InterDisplay-Bold.otf", "l")
    if n < len(name) or int(tl * 2.5) % 2 == 0: cv.drawRect(skia.Rect.MakeXYWH(-296 + w, -30, 5, 60), _paint(GOLD_D))
    cv.restore()


def subscribe_btn(cv, x, y, tl):
    k = pop(tl, 0.3) * (1 + impact(tl - 0.3, 0.05, rise=0.05, decay=7, freq=12))
    if k <= 0.01: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, 420, 100, 50, GOLD); text(cv, "ISCRIVITI", 0, 0, 46, NAVY, "InterDisplay-Black.otf")
    cv.restore()


def wrap(s, f, maxw=960):
    if f.measureText(s) <= maxw: return [s]
    ws = s.split(" ")
    for k in range(len(ws) - 1, 0, -1):
        a, b = " ".join(ws[:k]), " ".join(ws[k:])
        if f.measureText(a) <= maxw and f.measureText(b) <= maxw and len(ws) - k >= 2: return [a, b]
    raise ValueError(s)


def subtitle(cv, t):
    for i, s in enumerate(SUBS_TXT):
        a = ST[i]; b = ST[i + 1] if i + 1 < len(ST) else DUR
        if i == 1: b = T_CUT + 0.15
        if a <= t < b:
            f = font("InterDisplay-Bold.otf", 46); y = 1470
            for line in wrap(s, f):
                tw = f.measureText(line)
                cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(W / 2 - tw / 2 - 24, y - 38, W / 2 + tw / 2 + 24, y + 38), 18, 18), _paint(CREMA))
                text(cv, line, W / 2, y, 46, NAVY); y += 84


def figs(cv, t):
    mx = marco_x(t)
    if mx > -200: marco.draw(cv, mx, GY, SCALE, t)
    sara.draw(cv, SX, GY, SCALE, t)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    if t < T_CUT + 0.1:                                       # gancio del Metodo Zen
        spaced(cv, C["serie"], W / 2, 300, 26, GOLD, 0.3, "Inter-SemiBold.otf")
        a = pop(t, 0.4)
        text(cv, C["gancio"][0], W / 2, 410, 100 * a, CREMA)
        text(cv, C["gancio"][1], W / 2, 520, 100 * a, GOLD)
        if t > ST[1]:
            k = pop(t - ST[1], 0.3)
            spaced(cv, "PASSO 1", W / 2, 640, 30 * k, SAGE, 0.3)
    elif t < T_RES + 0.1:                                     # interruzione
        bubble(cv, 480, 520, t - T_CUT, *C["fumetto"])
    else:                                                     # rimando a YouTube
        tl = t - T_RES
        k = pop(tl, 0.35)
        play_badge(cv, W / 2 - 250, 320, 90 * k + 1)
        text(cv, "Su YouTube", W / 2 + 60, 320, 84 * k, CREMA)
        text(cv, "il metodo completo", W / 2, 425, 56 * pop(tl - 0.25, 0.3), GOLD, "Inter-SemiBold.otf")
        if t > ST[3] - 0.1: search_bar(cv, W / 2, 520, t - ST[3] + 0.1, C["canale"])
        if t > ST[4] - 0.1:
            subscribe_btn(cv, W / 2, 640, t - ST[4] + 0.1)
        if t > ST[4] + 1.0: sparkles(cv, *sara.joints(t, SX, GY, SCALE)["H"], t, 0.9)
    figs(cv, t)
    subtitle(cv, t)
    text(cv, "@zeni_thdigital · anche su YouTube: Zenith Digital", W / 2, 1620, 26, GREY, "Inter-Medium.otf")


def check_layout():
    """mani dentro lo schermo; teste sotto i cartelli; nessun testo nelle zone coperte dall'interfaccia delle storie"""
    for k in range(int(DUR * FPS)):
        t = k / FPS
        for ch, x in ((marco, marco_x(t)), (sara, SX)):
            if x < -200: continue
            j = ch.joints(t, x, GY, SCALE)
            if t > T_CUT:
                for key in ("tipL", "tipR"): assert 20 < j[key][0] < 1060, (t, key, j[key])
            lim = 722                                      # cartelli e fumetto finiscono sopra y 720
            assert j["head_top"][1] - 14 * SCALE > lim, ("tocca i cartelli", t, j["head_top"])


def encode(out, mp4):
    bg = dotted_background(W, H); surf = skia.Surface(W, H); cv = surf.getCanvas()
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", os.path.join(out, "voce.wav"), "-t", str(DUR),
                           "-c:v", "libx264", "-vf", "setsar=1", "-c:a", "aac", "-b:a", "128k", "-preset", "veryfast",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    t0 = time.time()
    for k in range(int(round(DUR * FPS))):
        frame(cv, k / FPS, bg); pr.stdin.write(surf.makeImageSnapshot().tobytes())
    pr.stdin.close(); pr.wait(); print(f"render {time.time() - t0:.1f} s")


if __name__ == "__main__":
    cmd, out = sys.argv[1], sys.argv[2]
    if cmd == "voce": voce(out); sys.exit()
    load_tl(out); build_chars(); check_layout()
    if cmd == "snap":
        d = sys.argv[3]; os.makedirs(d, exist_ok=True)
        bg = dotted_background(W, H); surf = skia.Surface(W, H); cv = surf.getCanvas()
        for t in [float(x) for x in sys.argv[4].split(",")]:
            frame(cv, t, bg); surf.makeImageSnapshot().save(f"{d}/f_{t:05.2f}.png")
    else:
        encode(out, sys.argv[3])
