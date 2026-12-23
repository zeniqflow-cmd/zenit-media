"""Motore dei video YouTube "Approfondimento Zen" (orizzontali 1920x1080, 3-4 minuti), dal 15/12/2026.
Stessi Marco e Sara (omino_rig.py v3.2), stessa palette e font Inter dei Reel, voce Leda di Gemini TTS.

Un video = un modulo "contenuto" (es. yt_2026-12-15_scarica_dividi_scegli.py) che definisce:
  TITOLO_SERIE  es. "APPROFONDIMENTO · METODO ZEN #3"
  SCENE         lista di dict: capitolo (titolo breve, va anche nei capitoli YouTube), righe (frasi lette e
                sottotitolate, una per riga), marco/sara ({indice_riga: posa}), disegna(cv, tl, L) dove tl e' il
                tempo dentro la scena e L la lista degli istanti di inizio di ogni riga (relativi alla scena)
  TAGLI         facoltativo: {indice_riga: secondi} per spostare un taglio sbagliato tra due frasi
  PARLATO       facoltativo: {riga: testo letto} quando la pronuncia deve essere diversa dal sottotitolo

Uso:
  python3 yt_approfondimento.py voce   <contenuto.py> <cartella>    -> cartella/voce.wav, cartella/timeline.json
                                                                       (1 richiesta Gemini TTS ogni BLOCCO righe)
  python3 yt_approfondimento.py foto   <contenuto.py> <cartella> [t1,t2,...]   -> fotogrammi PNG di controllo
  python3 yt_approfondimento.py video  <contenuto.py> <cartella> <out.mp4>     -> video con la voce + capitoli.txt
Senza timeline.json i tempi si stimano dalla lunghezza del testo (anteprima muta)."""
import os, sys, json, math, time, subprocess, importlib.util
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omino_rig
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SAGE_D, INK,
                       rain_cloud, sparkles, _paint, _ease_out, _smooth, _clamp, impact)

W, H, FPS = 1920, 1080, 30
RED, RED_D = (184, 104, 90), (140, 76, 66)
GREY = (150, 160, 180)
PANEL = (24, 33, 54)
DOT = (44, 56, 84)
FONT = "/usr/share/fonts/opentype/inter/"
GY, SCALE = 905, 0.98                      # suolo e scala dei personaggi (figure di circa 480 px, 44 %)
MX, SX = 230, 1690                          # Marco a sinistra guarda a destra, Sara a destra guarda a sinistra
CX = W / 2                                  # centro del pannello dei contenuti (x 430-1490)
PAUSA, CODA, BLOCCO = 0.22, 0.55, 17        # respiro tra frasi, coda di scena, righe per richiesta TTS
MODELLO, VOCE = "gemini-3.1-flash-tts-preview", "Leda"
MODELLO_ASCOLTO = "gemini-3.5-flash-lite"       # trova dove inizia ogni frase (quota separata da quella del Regista)
STILE = ("## NOTE DI REGIA (non leggere)\nVoce femminile italiana, calda e sorridente, naturale e chiara, come "
         "un'amica competente che spiega con calma una cosa utile in un video YouTube. Ritmo scorrevole, "
         "pause brevi tra le frasi, nessuna enfasi teatrale.\n\n## TRASCRIZIONE (leggi solo questo)\n")
DISCLAIMER = "Esempio didattico. Non è consulenza finanziaria."

_tf = {}


def font(name, size):
    if name not in _tf: _tf[name] = skia.Typeface.MakeFromFile(FONT + name)
    f = skia.Font(_tf[name], max(1, size)); f.setEdging(skia.Font.Edging.kAntiAlias); return f


def text(cv, s, x, y, size, col, name="InterDisplay-Bold.otf", align="c", alpha=255):
    f = font(name, size); w = f.measureText(s)
    x0 = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    p = _paint(col); p.setAlpha(int(alpha))
    cv.drawString(s, x0, y + size * 0.36, f, p); return w


def spaced(cv, s, x, y, size, col, sp=0.2, name="Inter-SemiBold.otf", align="c"):
    f = font(name, size); ws = [f.measureText(c) for c in s]; tw = sum(ws) + sp * size * (len(s) - 1)
    x0 = x - tw / 2 if align == "c" else x
    for c, w in zip(s, ws):
        cv.drawString(c, x0, y + size * 0.36, f, _paint(col)); x0 += w + sp * size
    return tw


def rrect(cv, x, y, w, h, r, col, stroke=None, alpha=255):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), r, r)
    p = _paint(col, stroke=stroke, cap=False) if stroke else _paint(col); p.setAlpha(int(alpha))
    cv.drawRRect(rr, p)


def stroke_paint(col, w):
    return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*col),
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def pop(tl, d=0.4): return max(0.0, min(1.05, _ease_out(tl / d))) if tl > 0 else 0.0


def check(cv, x, y, s, col=GOLD):
    p = skia.Path(); p.moveTo(x - 0.5 * s, y); p.lineTo(x - 0.12 * s, y + 0.38 * s); p.lineTo(x + 0.55 * s, y - 0.42 * s)
    cv.drawPath(p, stroke_paint(col, max(2, s * 0.22)))


def chip(cv, x, y, s, col, fg, k=1.0, size=34, strike=0.0, ring=0.0, alpha=255):
    """etichetta a pillola; strike = barra rossa (0-1), ring = cerchio oro (0-1)"""
    if k <= 0.02: return 0
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 50; h = size * 1.75
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    if ring > 0: rrect(cv, 0, 0, (w + 28) * ring, (h + 24) * ring, (h + 24) / 2 * ring, GOLD, stroke=6)
    rrect(cv, 0, 0, w, h, h / 2, col, alpha=alpha); text(cv, s, 0, 0, size, fg, "Inter-SemiBold.otf", alpha=alpha)
    if strike > 0: cv.drawLine(-w / 2 - 8, 0, -w / 2 - 8 + (w + 16) * strike, 0, stroke_paint(RED, 10))
    cv.restore(); return w


def tag(cv, x, y, s, strong=False, col=GOLD, size=34):
    if size < 2: return
    f = font("InterDisplay-Bold.otf", size); w = f.measureText(s) + 64; h = size * 2
    if strong: rrect(cv, x, y, w, h, h / 2, col)
    else: rrect(cv, x, y, w, h, h / 2, CREMA, stroke=4)
    text(cv, s, x, y, size, NAVY if strong else CREMA)


def capitolo(cv, n, titolo, tl, y=200):
    """cartello del capitolo: numero in un cerchio oro + titolo"""
    k = pop(tl, 0.35)
    if k <= 0: return
    f = font("InterDisplay-Bold.otf", 62); w = f.measureText(titolo)
    x0 = CX - (w + 110) / 2
    rrect(cv, x0 + 40, y, 80 * k, 80 * k, 40 * k, GOLD); text(cv, str(n), x0 + 40, y, 46 * k, NAVY)
    text(cv, titolo, x0 + 110, y, 62 * k, CREMA, align="l")


def passo(cv, n, verbo, sotto, tl, y=215):
    """cartello grande del passo del metodo (come nei Reel)"""
    k = pop(tl, 0.3) * (1 + impact(tl - 0.3, 0.05, rise=0.05, decay=7, freq=12))
    spaced(cv, "PASSO " + str(n), CX, y - 85, 30, SAGE, 0.3)
    text(cv, verbo, CX, y, max(1, 120 * k), CREMA)
    if tl > 0.35: text(cv, sotto, CX, y + 100, 50 * pop(tl - 0.35, 0.3), GOLD, "Inter-SemiBold.otf")


def fonte(cv, righe, tl, y=760):
    """cartellino della fonte (lezione o studio), in basso al centro del pannello"""
    k = pop(tl, 0.35)
    if k <= 0: return
    f = font("Inter-SemiBold.otf", 26); w = max(f.measureText(r) for r in righe) + 90
    h = 34 * len(righe) + 40
    cv.save(); cv.translate(CX, y); cv.scale(k, k)
    rrect(cv, 0, 0, w, h, 22, PANEL); rrect(cv, 0, 0, w, h, 22, SAGE, stroke=3)
    spaced(cv, "FONTE", -w / 2 + 10, -h / 2 - 20, 20, SAGE, 0.25, "InterDisplay-Bold.otf", align="l")
    for i, r in enumerate(righe):
        text(cv, r, 0, -h / 2 + 38 + 34 * i, 26, CREMA if i == 0 else GREY, "Inter-SemiBold.otf")
    cv.restore()


def sfondo():
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.Color(*NAVY))
    p = _paint(DOT)
    for y in range(18, H, 36):
        for x in range(18 + (18 if (y // 36) % 2 else 0), W, 36): c.drawCircle(x, y, 2.2, p)
    return s.makeImageSnapshot()


# ---------------------------------------------------------------- contenuto e tempi
def carica(path):
    spec = importlib.util.spec_from_file_location("contenuto", path); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m


def righe_di(m):
    return [r for s in m.SCENE for r in s["righe"]]


def tempi(m, cartella):
    """istanti di inizio scena e di inizio riga; dalla voce se c'e' timeline.json, altrimenti stimati"""
    tj = os.path.join(cartella, "timeline.json") if cartella else ""
    if tj and os.path.exists(tj):
        d = json.load(open(tj)); assert d["righe"] == righe_di(m), "il testo e' cambiato: rifai la voce"
        return d["scene"], d["inizi"]
    t = 0.0; scene = [0.0]; inizi = []
    for s in m.SCENE:
        for r in s["righe"]:
            inizi.append(t); t += max(1.6, len(r) / 14.5) + PAUSA
        t += CODA; scene.append(round(t, 3))
    return scene, inizi


class Regia:
    def __init__(self, m, cartella=None):
        self.m = m; self.scene, self.inizi = tempi(m, cartella); self.dur = self.scene[-1]
        self.righe = righe_di(m)
        self.fine_riga = [self.inizi[i + 1] if i + 1 < len(self.inizi) else self.dur for i in range(len(self.inizi))]
        tm, ts = [(0, "idle")], [(0, "idle")]
        k = 0
        for si, s in enumerate(m.SCENE):
            for i in range(len(s["righe"])):
                t0 = self.inizi[k + i]
                if i in s.get("marco", {}): tm.append((t0, s["marco"][i]))
                if i in s.get("sara", {}): ts.append((t0, s["sara"][i]))
            k += len(s["righe"])
        tm.sort(key=lambda x: x[0]); ts.sort(key=lambda x: x[0])
        self.marco = Character(MARCO, facing=1, timeline=tm)
        self.sara = Character(SARA, facing=-1, timeline=ts)
        self.prima = [sum(len(s["righe"]) for s in m.SCENE[:i]) for i in range(len(m.SCENE))]

    def scena(self, t):
        return max(i for i in range(len(self.m.SCENE)) if t >= self.scene[i])

    def sottotitolo(self, cv, t):
        for i, r in enumerate(self.righe):
            if self.inizi[i] <= t < self.fine_riga[i]:
                f = font("InterDisplay-Bold.otf", 40); y = 1000
                linee = [r] if f.measureText(r) <= 1300 else None
                if linee is None:                  # due righe bilanciate
                    ws = r.split(" "); best = None
                    for k in range(1, len(ws)):
                        a, b = " ".join(ws[:k]), " ".join(ws[k:])
                        m = max(f.measureText(a), f.measureText(b))
                        if best is None or m < best[0]: best = (m, [a, b])
                    assert best[0] <= 1300, "sottotitolo troppo lungo: " + r
                    linee = best[1]; y = 968
                for ln in linee:
                    tw = f.measureText(ln)
                    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(CX - tw / 2 - 22, y - 31, CX + tw / 2 + 22, y + 31), 16, 16), _paint(CREMA))
                    text(cv, ln, CX, y, 40, NAVY); y += 66

    def figure(self, cv, t):
        self.marco.draw(cv, MX, GY, SCALE, t); self.sara.draw(cv, SX, GY, SCALE, t)
        for x, n in [(MX, "MARCO"), (SX, "SARA")]:
            spaced(cv, n, x, GY + 30, 24, CREMA, 0.2, "InterDisplay-Bold.otf")

    def nuvola(self, cv, t, t0, t1):
        if not (t0 <= t < t1): return
        j = self.marco.joints(t, MX, GY, SCALE); a = _ease_out(_clamp((t - t0) / 0.3))
        rain_cloud(cv, j["head_top"][0], j["head_top"][1] - 70 - 30 * (1 - a), t, 0.55 * a + 0.01)

    def stelline(self, cv, t, chi="sara"):
        ch, x = (self.sara, SX) if chi == "sara" else (self.marco, MX)
        j = ch.joints(t, x, GY, SCALE); sparkles(cv, j["H"][0], j["H"][1] + 30, t, 0.8)

    def frame(self, cv, t, bg):
        cv.drawImage(bg, 0, 0)
        sc = self.scena(t); tl = t - self.scene[sc]
        L = [self.inizi[self.prima[sc] + i] - self.scene[sc] for i in range(len(self.m.SCENE[sc]["righe"]))]
        spaced(cv, self.m.TITOLO_SERIE, 60, 52, 22, GOLD, 0.25, align="l")
        text(cv, DISCLAIMER, W - 60, 52, 20, GREY, "Inter-Regular.otf", align="r")
        self.m.SCENE[sc]["disegna"](cv, tl, L, self, t)
        self.figure(cv, t)
        if "dopo" in self.m.SCENE[sc]: self.m.SCENE[sc]["dopo"](cv, tl, L, self, t)
        self.sottotitolo(cv, t)
        cv.drawRect(skia.Rect.MakeXYWH(0, H - 6, W * t / self.dur, 6), _paint(GOLD))
        for c in self.scene[1:-1]:
            if 0 <= t - c < 0.12:
                p = skia.Paint(Color=skia.Color(*GOLD, int(255 * 0.18 * (1 - (t - c) / 0.12))))
                cv.drawRect(skia.Rect.MakeWH(W, H), p)

    def controllo(self):
        """mani dentro lo schermo e fuori dal pannello centrale; teste sotto la barra in alto"""
        for k in range(0, int(self.dur * FPS), 3):
            t = k / FPS
            for ch, x, lato in ((self.marco, MX, -1), (self.sara, SX, 1)):
                j = ch.joints(t, x, GY, SCALE)
                for key in ("tipL", "tipR"):
                    px, py = j[key]
                    assert 10 < px < W - 10 and py > 90, (t, key, px, py)
                    assert (px < 520) if lato < 0 else (px > 1400), ("mano nel pannello", t, key, px, py)
                assert j["head_top"][1] > 250, ("testa troppo alta", t)
        return True

    def capitoli(self):
        out = []
        for i, s in enumerate(self.m.SCENE):
            if s.get("capitolo"):
                sec = int(round(self.scene[i])) if i else 0
                out.append(f"{sec // 60}:{sec % 60:02d} {s['capitolo']}")
        return out


# ---------------------------------------------------------------- voce
def voce(m, cartella):
    import numpy as np, soundfile as sf, voce_gemini as vg
    vg.STYLE = STILE
    cache = os.path.join(cartella, "frasi"); os.makedirs(cache, exist_ok=True)
    ancore = vg.anchors

    def ancore_salvate(au, texts):
        """ancore di Gemini salvate su disco (cosi' i tagli non cambiano a ogni giro) e ritentate su 429/503"""
        import hashlib
        f = os.path.join(cache, "ancore_" + hashlib.sha1("|".join(texts).encode()).hexdigest()[:12] + ".json")
        if os.path.exists(f): return json.load(open(f))
        for prova in range(4):
            try: out = ancore(au, texts, model=MODELLO_ASCOLTO); break
            except Exception as e:
                if prova == 3: raise
                print("ancore: riprovo tra 40 s", e); time.sleep(40)
        json.dump(out, open(f, "w")); return out
    vg.anchors = ancore_salvate
    righe = righe_di(m); parlato = getattr(m, "PARLATO", {})
    testi = [parlato.get(r, r).replace("…", "") for r in righe]
    # blocchi che finiscono a fine scena, di al massimo BLOCCO righe (una richiesta TTS per blocco)
    blocchi, cur, k = [], [], 0
    for s in m.SCENE:
        n = len(s["righe"])
        if cur and len(cur) + n > BLOCCO: blocchi.append(cur); cur = []
        cur += list(range(k, k + n)); k += n
    if cur: blocchi.append(cur)
    assert [i for b in blocchi for i in b] == list(range(len(righe))), blocchi
    clips = []
    for b in blocchi:
        print(f"voce: righe {b[0] + 1}-{b[-1] + 1} (1 richiesta)"); sys.stdout.flush()
        clips += vg.synth_all([testi[i] for i in b], VOCE, MODELLO, cache)
    SR = vg.SR
    # TAGLI = {indice_riga: secondi}: la clip di quella riga si ferma li' e il resto passa alla riga dopo
    # (serve quando la voce lega due frasi senza pausa; controllare sempre con la trascrizione)
    for i, s in sorted(getattr(m, "TAGLI", {}).items()):
        k0 = int(s * SR); coda = clips[i][k0:-1200]; clips[i] = clips[i][:k0]
        clips[i + 1] = np.concatenate([coda, clips[i + 1]])
    # RIPRENDI = {indice_riga: secondi}: il contrario, i primi secondi della clip successiva tornano a quella riga
    for i, s in sorted(getattr(m, "RIPRENDI", {}).items()):
        k0 = int(s * SR); clips[i] = np.concatenate([clips[i][:-1200], clips[i + 1][:k0]]); clips[i + 1] = clips[i + 1][k0:]
    t = 0.0; scene = [0.0]; inizi = []; pezzi = []; k = 0
    for s in m.SCENE:
        for r in s["righe"]:
            au = clips[k]; n = len(au) / SR; inizi.append(round(t, 3)); pezzi.append((t + 0.06, au))
            t += max(1.6, n + PAUSA); k += 1
        t += CODA; scene.append(round(t, 3))
    track = np.zeros(int((t + 0.5) * SR), dtype=np.float32)
    for t0, au in pezzi:
        i0 = int(t0 * SR); track[i0:i0 + len(au)] += au[: len(track) - i0]
    track = track / max(1e-6, np.abs(track).max()) * 0.89
    sf.write(os.path.join(cartella, "voce.wav"), np.stack([track, track], axis=1), SR)
    json.dump({"voce": VOCE, "modello": MODELLO, "scene": scene, "inizi": inizi, "righe": righe,
               "durate": [round(len(c) / SR, 2) for c in clips]},
              open(os.path.join(cartella, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    print("durata", round(t, 1), "s")


def video(m, cartella, out):
    r = Regia(m, cartella); r.controllo()
    bg = sfondo(); surf = skia.Surface(W, H); cv = surf.getCanvas()
    wav = os.path.join(cartella, "voce.wav")
    audio = ["-i", wav] if os.path.exists(wav) else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", *audio, "-map", "0:v", "-map", "1:a", "-shortest",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-vf", "setsar=1",
                           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    t0 = time.time()
    for k in range(int(round(r.dur * FPS))):
        r.frame(cv, k / FPS, bg); pr.stdin.write(surf.makeImageSnapshot().tobytes())
    pr.stdin.close(); pr.wait()
    open(os.path.splitext(out)[0] + "_capitoli.txt", "w").write("\n".join(r.capitoli()) + "\n")
    print(f"render {time.time() - t0:.0f} s, durata {r.dur:.1f} s"); print("\n".join(r.capitoli()))


if __name__ == "__main__":
    cmd, path, cartella = sys.argv[1], sys.argv[2], sys.argv[3]
    m = carica(path); os.makedirs(cartella, exist_ok=True)
    if cmd == "voce": voce(m, cartella)
    elif cmd == "video": video(m, cartella, sys.argv[4])
    elif cmd == "foto":
        r = Regia(m, cartella); bg = sfondo(); surf = skia.Surface(W, H); cv = surf.getCanvas()
        ts = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else \
             [r.scene[i] + 0.6 * (r.scene[i + 1] - r.scene[i]) for i in range(len(m.SCENE))]
        for t in ts:
            r.frame(cv, t, bg); surf.makeImageSnapshot().save(os.path.join(cartella, f"f_{t:06.2f}.png"))
        print("durata", round(r.dur, 1), "s;", len(ts), "fotogrammi")
