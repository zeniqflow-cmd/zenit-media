# Prova del rig omino (foglio pose + video a scene da 1,7 s, come in un Reel vero).
# Uso: python3 omino_rig_prova.py CARTELLA_USCITA VERSIONE            (es. ... scratchpad/animatore v3)
#      python3 omino_rig_prova.py CARTELLA v2 --solo-foglio
#      python3 omino_rig_prova.py CARTELLA v2 --frames 1.0,2.4,4.6     (PNG a piena risoluzione)
#      python3 omino_rig_prova.py CARTELLA v2 --mini 0.5,2.4,4.0      (striscia a 360 px di larghezza, misura telefono)
import os, sys, math, subprocess, time
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from omino_rig import (Character, SARA, MARCO, NAVY, CREMA, GOLD, GOLD_D, SAGE, SLATE, INK,
                       dotted_background, rain_cloud, sparkles, PRESS_CONTACT, _paint, _ease_out, _clamp, impact)

W, H, FPS = 1080, 1920, 30
BEAT = 1.7
SCN = [0, BEAT, 2 * BEAT, 3 * BEAT, 4 * BEAT, 5 * BEAT]
DUR = SCN[-1]                               # 8,5 s
GY = 1380
# scala per scena (v3): 1.55 nelle scene senza monitor, 1.45 con il monitor alzato verso la barra di Instagram
LAYOUT = {0: (275, 745, 1.55), 1: (275, 745, 1.55), 2: (275, 745, 1.55), 3: (250, 800, 1.45), 4: (250, 800, 1.45)}
MX, SX, SC = LAYOUT[3]
FONT = "/usr/share/fonts/opentype/inter/"
TF = {k: skia.Typeface.MakeFromFile(FONT + k) for k in ["InterDisplay-Bold.otf", "Inter-Medium.otf", "Inter-SemiBold.otf"]}
BTN_RED, BTN_RED_D = (184, 104, 90), (140, 76, 66)     # rosso desaturato


def text(cv, s, x, y, size, col, face="InterDisplay-Bold.otf"):
    f = skia.Font(TF[face], size); f.setEdging(skia.Font.Edging.kAntiAlias)
    cv.drawString(s, x - f.measureText(s) / 2, y + size * 0.36, f, _paint(col))
    return f.measureText(s)


# ---------------------------------------------------------------- copione di prova: una sola differenza per scena
marco = Character(MARCO, facing=1, timeline=[(0, "idle"), (SCN[1], "sad"), (SCN[3], "surprised"), (SCN[4], "think", 0)])
sara = Character(SARA, facing=-1, timeline=[(0, "idle"), (SCN[1], "explain"), (SCN[2], "happy_jump"),
                                            (SCN[3], "press_button", 0), (SCN[4], "point_up")])
T_PRESS = SCN[3] + PRESS_CONTACT
BTN = sara.joints(T_PRESS, SX, GY, SC)["tipL"]       # il pulsante sta dove arriva il dito (API joints)
# monitor: il suo bordo inferiore sta 18 px sopra il punto piu' alto raggiunto dal dito di Sara in scena 5
_tips = [sara.joints(SCN[4] + k / 30, SX, GY, SC)["tipL"] for k in range(int(BEAT * 30))]
MON_H = 230
MON_X = min(825, max(255, _tips[-1][0] + 40))
MON_Y = min(p[1] for p in _tips) - 18 - MON_H / 2


def eur(v): return f"{int(round(v)):,}".replace(",", ".") + " €"
SUBS = ["Fermi: respirano e spostano il peso.", "Marco è triste. Sara spiega.", "Sara salta di gioia.",
        "Sara preme. Marco è sorpreso.", "Sara indica il suo numero."]


def monitor(cv, x, y, title, value, col=CREMA, w=430, h=230, k=1.0):
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 24, 24)
    k = max(k, 0.01)
    cv.drawRRect(r, _paint((24, 33, 54))); cv.drawRRect(r, _paint(CREMA, stroke=6, cap=False))
    text(cv, title, x, y - 70, 26, SAGE, "Inter-Medium.otf")
    text(cv, value, x, y + 12, max(1, 76 * k), col)


def subtitle(cv, s):
    f = skia.Font(TF["InterDisplay-Bold.otf"], 46); tw = f.measureText(s)
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(W / 2 - tw / 2 - 24, 1480 - 38, W / 2 + tw / 2 + 24, 1480 + 38), 18, 18), _paint(CREMA))
    text(cv, s, W / 2, 1480, 46, NAVY)


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(5) if t >= SCN[i])
    tl = t - SCN[sc]
    text(cv, f"SCENA {sc + 1}", W / 2, 250, 32, SAGE, "Inter-Medium.otf")
    mx_, sx_, scl = LAYOUT[sc]
    if sc in (3, 4):                     # monitor sopra Sara: il numero e' suo e il contatore parte da 0
        if t >= T_PRESS:
            u = _clamp((t - T_PRESS) / 0.8)
            v = 4822 * (1 - (1 - u) ** 3)
            pop = 1 + impact(t - T_PRESS - 0.8, 0.08, rise=0.06, decay=7, freq=12)
            monitor(cv, MON_X, MON_Y, "PAC SARA", eur(v), GOLD if u >= 1 else CREMA, k=pop)
        else:
            monitor(cv, MON_X, MON_Y, "PAC SARA", "0 €", SLATE)
    if sc == 3:                          # pulsante su colonnina
        bx, by = BTN
        press = max(0.0, impact(t - T_PRESS, 1.0, rise=0.03, decay=9, freq=14)) if t >= T_PRESS else 0.0
        top = by + 14 + 10 * press
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx - 24, by + 32, bx + 24, GY + 10), 6, 6), _paint(SLATE))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx - 54, by + 24, bx + 54, by + 44), 9, 9), _paint((86, 102, 132)))
        cv.drawOval(skia.Rect.MakeLTRB(bx - 36, top - 13, bx + 36, top + 16), _paint(BTN_RED_D))
        cv.drawOval(skia.Rect.MakeLTRB(bx - 36, top - 20, bx + 36, top + 9), _paint(BTN_RED))
    if sc == 2:
        j = sara.joints(t, sx_, GY, scl)
        sparkles(cv, j["H"][0], j["H"][1] + 40, t, 1.2)
    marco.draw(cv, mx_, GY, scl, t)
    sara.draw(cv, sx_, GY, scl, t)
    if sc in (1, 2):                     # nuvola sopra Marco triste (entra con la scena)
        j = marco.joints(t, mx_, GY, scl)
        a = _ease_out(_clamp((t - SCN[1]) / 0.3))
        rain_cloud(cv, j["head_top"][0], j["head_top"][1] - 120 - 40 * (1 - a), t, 0.95 * a + 0.01)
    for x, n in [(mx_, "MARCO"), (sx_, "SARA")]:
        text(cv, n, x, GY + 40, 30, CREMA)
    subtitle(cv, SUBS[sc])


def video(path):
    bg = dotted_background(W, H)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", path], stdin=subprocess.PIPE)
    t0 = time.time()
    for i in range(int(round(DUR * FPS))):
        frame(cv, i / FPS, bg)
        pr.stdin.write(surf.makeImageSnapshot().tobytes())
    pr.stdin.close(); pr.wait()
    print(f"video: {time.time() - t0:.1f} s")


def sheet(path):
    bands = [[("idle", 1.3, "fermo"), ("sad", 1.6, "triste"), ("happy_jump", 0.2, "anticipazione"),
              ("happy_jump", 0.56, "salto"), ("point", 1.0, "indica"), ("press_button", PRESS_CONTACT + 0.02, "preme")],
             [("surprised", 0.6, "sorpreso"), ("explain", 0.9, "spiega"), ("think", 1.0, "pensa"),
              ("count_coins", 1.6, "conta monete"), ("point_up", 1.0, "indica su"), ("walk", 1.2, "cammina")]]
    cw, chh, lab = 400, 720, 70
    Wd, Hd = cw * 6, (lab + 2 * chh) * 2
    surf = skia.Surface(Wd, Hd); cv = surf.getCanvas()
    cv.drawImage(dotted_background(Wd, Hd, 40, 14), 0, 0)
    for b, poses in enumerate(bands):
        y0 = b * (lab + 2 * chh)
        for col, (pose, tau, name) in enumerate(poses):
            text(cv, name.upper(), col * cw + cw / 2, y0 + 40, 30, GOLD)
            for row, (pal, fc) in enumerate([(MARCO, 1), (SARA, -1)]):
                ch = Character(pal, facing=fc, timeline=[(0, "idle"), (1.0, pose)])
                gx = col * cw + cw / 2 + (-40 * fc if pose == "press_button" else 0)
                ch.draw(cv, gx, y0 + lab + row * chh + chh - 40, 1.0, 1.0 + tau)
    surf.makeImageSnapshot().save(path)


if __name__ == "__main__":
    out, ver = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    if "--frames" in sys.argv or "--mini" in sys.argv:
        mini = "--mini" in sys.argv
        ts = [float(x) for x in sys.argv[sys.argv.index("--mini" if mini else "--frames") + 1].split(",")]
        bg = dotted_background(W, H); surf = skia.Surface(W, H); cv = surf.getCanvas()
        if mini:
            strip = skia.Surface(360 * len(ts), 640); sc = strip.getCanvas()
        for i, t in enumerate(ts):
            frame(cv, t, bg); img = surf.makeImageSnapshot()
            if mini:
                sc.drawImageRect(img, skia.Rect.MakeXYWH(360 * i, 0, 360, 640), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
            else:
                img.save(f"{out}/f_{ver}_{t:.2f}.png")
        if mini:
            strip.makeImageSnapshot().save(f"{out}/mini_{ver}.png")
        sys.exit()
    t0 = time.time()
    sheet(f"{out}/foglio_{ver}.png"); print(f"foglio: {time.time() - t0:.1f} s")
    if "--solo-foglio" not in sys.argv:
        video(f"{out}/prova_{ver}.mp4")
