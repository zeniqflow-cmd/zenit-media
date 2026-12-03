# Campionario stili omino (3/12/2026): 4 stili sullo stesso scheletro animato.
# Uso: python3 omino_stili.py video out.mp4  |  python3 omino_stili.py foglio out.png
import sys, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = "/usr/share/fonts/opentype/inter/"
_fc = {}
def P(name, s):
    k = (name, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FONT + name, s)
    return _fc[k]

NAVY = (31, 42, 68); NAVY_D = (22, 30, 50); CREMA = (245, 241, 232); CREMA_D = (214, 206, 190)
GOLD = (201, 164, 76); GOLD_D = (160, 128, 56); SAGE = (143, 169, 152); SAGE_D = (110, 136, 120)
SLATE = (70, 84, 110); INK = (24, 30, 46)

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t

# ---------------- pose ----------------
# angoli in gradi misurati dalla verticale verso il basso; positivo = verso destra dello schermo
MOODS = {
    "idle":  dict(lean=0,  tilt=0,   la=(14, 6),    ra=(-14, -6),  ll=(6, 0),   rl=(-6, 0),  bob=0,  face="idle"),
    "sad":   dict(lean=10, tilt=18,  la=(6, 2),     ra=(-4, -2),   ll=(4, 0),   rl=(-4, 0),  bob=10, face="sad"),
    "happy": dict(lean=0,  tilt=-6,  la=(150, 170), ra=(-150, -170), ll=(20, -25), rl=(-20, 25), bob=0, face="happy"),
    "point": dict(lean=-4, tilt=-8,  la=(14, 6),    ra=(-100, -125), ll=(8, 0),  rl=(-8, 0),  bob=0, face="happy"),
}
def mix(a, b, t):
    out = {}
    for k in a:
        if k == "face": out[k] = b[k] if t > 0.5 else a[k]
        elif isinstance(a[k], tuple): out[k] = tuple(lerp(x, y, t) for x, y in zip(a[k], b[k]))
        else: out[k] = lerp(a[k], b[k], t)
    return out

# timeline dell'anteprima (8 s, in loop)
TL = [(0.0, "idle"), (2.0, "sad"), (4.0, "happy"), (6.0, "point")]
DUR = 8.0
def pose_at(t):
    cur = TL[0][1]; prev = TL[-1][1]; start = 0
    for ts, m in TL:
        if t >= ts: prev, cur, start = cur, m, ts
    p = mix(MOODS[prev], MOODS[cur], ease((t - start) / 0.35)) if start > 0 or t > 0.35 else dict(MOODS[cur])
    if t < 0.35: p = dict(MOODS["idle"])
    p = dict(p); p["phase"] = cur; p["tl"] = t - start
    # respiro / salti
    if cur == "idle": p["bob"] += -6 * math.sin(t * 3.2)
    if cur == "sad": p["bob"] += -3 * math.sin(t * 1.6)
    p["squash"] = 1.0
    if cur == "happy":
        tt = (t - start) % 1.0
        h = max(0.0, math.sin(tt * math.pi))
        p["bob"] = -110 * h
        if tt < 0.12 or tt > 0.9: p["squash"] = 0.9  # atterraggio: schiacciato
        elif h > 0.5: p["squash"] = 1.06               # in aria: allungato
        p["ll"] = (lerp(4, 30, h), lerp(0, -40, h)); p["rl"] = (lerp(-4, -30, h), lerp(0, 40, h))
    if cur == "point":
        w = math.sin((t - start) * 6) * 4
        p["ra"] = (p["ra"][0] + w, p["ra"][1] + w)
    # battito di ciglia
    p["blink"] = (t % 2.7) < 0.12
    return p

def vec(a): r = math.radians(a); return math.sin(r), math.cos(r)

def skeleton(x, y, s, p):
    """restituisce i punti chiave (coordinate schermo)"""
    sq = p.get("squash", 1.0)
    LEG1, LEG2, TOR, UA, LA = 78 * s, 74 * s, 150 * s * sq, 72 * s, 66 * s
    hip = (x, y - (LEG1 + LEG2) * (0.98 if p["phase"] != "happy" else 1) + p["bob"] * s)
    if p["phase"] == "sad": hip = (hip[0], hip[1] + 6 * s)
    lx, ly = vec(180 + p["lean"])
    neck = (hip[0] + lx * TOR, hip[1] + ly * TOR)
    sh_y = neck[1] + 22 * s * (1.4 if p["phase"] == "sad" else 1)
    shL = (neck[0] - 46 * s, sh_y); shR = (neck[0] + 46 * s, sh_y)
    def limb(o, a1, a2, l1, l2):
        v1 = vec(a1); j = (o[0] + v1[0] * l1, o[1] + v1[1] * l1)
        v2 = vec(a2); e = (j[0] + v2[0] * l2, j[1] + v2[1] * l2)
        return j, e
    # braccio sinistro dello schermo: angoli positivi verso destra, quindi lo specchiamo
    elL, haL = limb(shL, -p["la"][0], -p["la"][1], UA, LA)
    elR, haR = limb(shR, -p["ra"][0], -p["ra"][1], UA, LA)
    hpL = (hip[0] - 22 * s, hip[1]); hpR = (hip[0] + 22 * s, hip[1])
    knL, ftL = limb(hpL, -p["ll"][0], -p["ll"][1], LEG1, LEG2)
    knR, ftR = limb(hpR, -p["rl"][0], -p["rl"][1], LEG1, LEG2)
    hv = vec(180 + p["lean"] + p["tilt"])
    head = (neck[0] + hv[0] * 62 * s + (8 * s if p["phase"] == "sad" else 0), neck[1] + hv[1] * 62 * s + (14 * s if p["phase"] == "sad" else 0))
    return dict(hip=hip, neck=neck, shL=shL, shR=shR, elL=elL, haL=haL, elR=elR, haR=haR,
                hpL=hpL, hpR=hpR, knL=knL, ftL=ftL, knR=knR, ftR=ftR, head=head, ground=y)

def seg(d, pts, col, w):
    d.line(pts, fill=col, width=int(w), joint="curve")
    r = w / 2
    for (px, py) in pts: d.ellipse([px - r, py - r, px + r, py + r], fill=col)

def face(d, c, r, p, col, s, style="dots"):
    x, y = c; f = p["face"]
    ex = 0.36 * r; ey = -0.05 * r
    if p["phase"] == "point": x += 0.12 * r
    if p["phase"] == "sad": y += 0.12 * r
    for sx in (-1, 1):
        cx, cy = x + sx * ex, y + ey
        if f == "happy":
            d.arc([cx - 0.16 * r, cy - 0.1 * r, cx + 0.16 * r, cy + 0.22 * r], 200, 340, fill=col, width=max(2, int(0.07 * r)))
        elif p["blink"]:
            d.line([cx - 0.12 * r, cy, cx + 0.12 * r, cy], fill=col, width=max(2, int(0.06 * r)))
        else:
            rr = 0.09 * r if style == "dots" else 0.12 * r
            d.ellipse([cx - rr, cy - rr * 1.25, cx + rr, cy + rr * 1.25], fill=col)
            if style == "shine": d.ellipse([cx - rr * 0.1, cy - rr * 0.9, cx + rr * 0.5, cy - rr * 0.3], fill=CREMA)
        if f == "sad":  # sopracciglia a tetto
            d.line([cx - sx * 0.16 * r, cy - 0.44 * r, cx + sx * 0.16 * r, cy - 0.28 * r], fill=col, width=max(2, int(0.06 * r)))
    my = y + 0.38 * r
    if f == "happy":
        d.chord([x - 0.22 * r, my - 0.16 * r, x + 0.22 * r, my + 0.22 * r], 0, 180, fill=col)
    elif f == "sad":
        d.arc([x - 0.18 * r, my - 0.02 * r, x + 0.18 * r, my + 0.24 * r], 200, 340, fill=col, width=max(2, int(0.06 * r)))
    else:
        d.line([x - 0.1 * r, my, x + 0.1 * r, my], fill=col, width=max(2, int(0.06 * r)))

def shadow(d, x, y, s, bob, col):
    k = max(0.5, 1 + bob / 400)
    d.ellipse([x - 95 * s * k, y + 6 * s, x + 95 * s * k, y + 26 * s], fill=col)

# ---------------- STILE A: Zenone pulito (evoluzione dell'attuale) ----------------
def style_A(d, x, y, s, p):
    k = skeleton(x, y, s, p)
    shadow(d, x, y, s, p["bob"], NAVY_D)
    for a, b, c in [("hpL", "knL", "ftL"), ("hpR", "knR", "ftR")]: seg(d, [k[a], k[b], k[c]], CREMA, 30 * s)
    seg(d, [k["hip"], k["neck"]], CREMA, 118 * s)
    for a, b, c in [("shL", "elL", "haL"), ("shR", "elR", "haR")]: seg(d, [k[a], k[b], k[c]], CREMA, 28 * s)
    hx, hy = k["head"]; r = 52 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=CREMA)
    face(d, (hx, hy), r, p, NAVY, s)

# ---------------- STILE B: illustrazione flat con vestiti ----------------
def style_B(d, x, y, s, p):
    k = skeleton(x, y, s, p)
    shadow(d, x, y, s, p["bob"], NAVY_D)
    for a, b, c, f in [("hpL", "knL", "ftL", -1), ("hpR", "knR", "ftR", 1)]:
        seg(d, [k[a], k[b], k[c]], SLATE, 34 * s)
        fx, fy = k[c]; d.rounded_rectangle([fx - 22 * s + f * 8 * s, fy - 8 * s, fx + 22 * s + f * 8 * s, fy + 14 * s], radius=int(10 * s), fill=GOLD)
    # braccio dietro (sinistro) prima del busto
    seg(d, [k["shL"], k["elL"]], SAGE_D, 30 * s); seg(d, [k["elL"], k["haL"]], SAGE_D, 28 * s)
    hx_, hy_ = k["haL"]; d.ellipse([hx_ - 15 * s, hy_ - 15 * s, hx_ + 15 * s, hy_ + 15 * s], fill=CREMA_D)
    # busto a due toni: ombra + luce
    seg(d, [k["hip"], k["neck"]], SAGE_D, 120 * s)
    seg(d, [(k["hip"][0] - 8 * s, k["hip"][1] - 4 * s), (k["neck"][0] - 8 * s, k["neck"][1])], SAGE, 102 * s)
    # sciarpa oro
    nx, ny = k["neck"]
    d.rounded_rectangle([nx - 50 * s, ny - 6 * s, nx + 50 * s, ny + 22 * s], radius=int(14 * s), fill=GOLD)
    d.polygon([(nx + 18 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 46 * s, ny + 80 * s), (nx + 26 * s, ny + 76 * s)], fill=GOLD_D)
    seg(d, [k["shR"], k["elR"]], SAGE, 30 * s); seg(d, [k["elR"], k["haR"]], SAGE, 28 * s)
    hx_, hy_ = k["haR"]; d.ellipse([hx_ - 15 * s, hy_ - 15 * s, hx_ + 15 * s, hy_ + 15 * s], fill=CREMA)
    hx, hy = k["head"]; r = 52 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=CREMA_D)
    d.ellipse([hx - r, hy - r, hx + r - 8 * s, hy + r - 6 * s], fill=CREMA)
    # capelli
    d.chord([hx - r, hy - r - 6 * s, hx + r, hy + r * 0.5], 180, 360, fill=INK)
    d.ellipse([hx + r * 0.45, hy - r * 0.8, hx + r * 1.0, hy - r * 0.25], fill=INK)
    face(d, (hx, hy + 6 * s), r, p, INK, s, style="shine")
    # guance
    for sx in (-1, 1): d.ellipse([hx + sx * 0.55 * r - 9 * s, hy + 0.3 * r - 5 * s, hx + sx * 0.55 * r + 9 * s, hy + 0.3 * r + 5 * s], fill=(232, 190, 170))

# ---------------- STILE C: linea elegante ----------------
def style_C(d, x, y, s, p):
    k = skeleton(x, y, s, p)
    d.line([x - 110 * s, y + 16 * s, x + 110 * s, y + 16 * s], fill=SLATE, width=int(6 * s))
    W_ = 15 * s
    for a, b, c in [("hpL", "knL", "ftL"), ("hpR", "knR", "ftR")]: seg(d, [k[a], k[b], k[c]], CREMA, W_)
    seg(d, [k["hip"], k["neck"]], CREMA, W_)
    seg(d, [k["shL"], k["shR"]], CREMA, W_)
    for a, b, c in [("shL", "elL", "haL"), ("shR", "elR", "haR")]: seg(d, [k[a], k[b], k[c]], CREMA, W_)
    # moneta oro sul petto
    mx, my = lerp(k["hip"][0], k["neck"][0], 0.55), lerp(k["hip"][1], k["neck"][1], 0.55)
    d.ellipse([mx - 20 * s, my - 20 * s, mx + 20 * s, my + 20 * s], fill=GOLD)
    hx, hy = k["head"]; r = 50 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=NAVY, outline=CREMA, width=int(W_))
    face(d, (hx, hy), r * 0.9, p, CREMA, s)

# ---------------- STILE D: carta ritagliata (stop motion) ----------------
def style_D(d, x, y, s, p, img=None):
    k = skeleton(x, y, s, p)
    off = (9 * s, 11 * s)
    def both(fn):
        fn(off, NAVY_D, True); fn((0, 0), None, False)
    def mv(pt, o): return (pt[0] + o[0], pt[1] + o[1])
    d.ellipse([x - 100 * s, y + 4 * s, x + 100 * s, y + 30 * s], fill=NAVY_D)
    def legs(o, c, sh):
        for a, b, cc in [("hpL", "knL", "ftL"), ("hpR", "knR", "ftR")]: seg(d, [mv(k[a], o), mv(k[b], o), mv(k[cc], o)], c or CREMA_D, 30 * s)
    def body(o, c, sh):
        seg(d, [mv(k["hip"], o), mv(k["neck"], o)], c or GOLD, 116 * s)
        if not sh:
            # bordo carta: striscia chiara sul lato sinistro
            seg(d, [mv(k["hip"], (-40 * s, -4 * s)), mv(k["neck"], (-40 * s, 0))], (220, 186, 104), 22 * s)
    def arms(o, c, sh):
        for a, b, cc in [("shL", "elL", "haL"), ("shR", "elR", "haR")]: seg(d, [mv(k[a], o), mv(k[b], o), mv(k[cc], o)], c or CREMA, 28 * s)
    def head(o, c, sh):
        hx, hy = mv(k["head"], o); r = 54 * s
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=c or CREMA)
    for fn in (legs, body, arms, head): both(fn)
    hx, hy = k["head"]; face(d, (hx, hy), 54 * s, p, NAVY, s)

STYLES = [("A", "Zenone pulito", style_A), ("B", "Illustrazione flat", style_B), ("C", "Linea elegante", style_C), ("D", "Carta ritagliata", style_D)]

# ---------------- oggetti di scena comuni ----------------
def cloud(d, x, y, t, s):
    for dx, r in [(-48, 36), (0, 50), (52, 38)]: d.ellipse([x + (dx - r) * s, y - r * s, x + (dx + r) * s, y + r * s], fill=SLATE)
    for i in range(5):
        ph = (t * 1.5 + i / 5) % 1; xx = x + (-60 + i * 30) * s; yy = y + (40 + ph * 110) * s
        d.line([xx, yy, xx - 5 * s, yy + 22 * s], fill=SAGE, width=int(5 * s))
def sparkle(d, x, y, t, s):
    for i in range(6):
        a = t * 2 + i * 1.047; r = (130 + 18 * math.sin(t * 5 + i)) * s
        px, py = x + r * math.cos(a), y + 0.55 * r * math.sin(a)
        L = 13 * s * (0.6 + 0.4 * math.sin(t * 9 + i))
        d.line([px - L, py, px + L, py], fill=GOLD, width=int(4 * s)); d.line([px, py - L, px, py + L], fill=GOLD, width=int(4 * s))

SS = 2  # supersampling
PW, PH = 540, 960
BG = None
def panel_bg(w, h):
    im = Image.new("RGB", (w, h), NAVY); dd = ImageDraw.Draw(im)
    for yy in range(14, h, 40):
        for xx in range(14, w, 40): dd.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=(44, 56, 84))
    return im

def panel(style, t, label):
    w, h = PW * SS, PH * SS; s = 1.05 * SS
    im = panel_bg(w, h); d = ImageDraw.Draw(im)
    p = pose_at(t)
    cx, gy = w * 0.42, h * 0.80
    if p["phase"] == "sad": cloud(d, cx + 20 * s, gy - 520 * s, t, s)
    if p["phase"] == "happy": sparkle(d, cx, gy - 380 * s + p["bob"] * s, t, s)
    if p["phase"] == "point":
        a = ease(p["tl"] / 0.4)
        d.rounded_rectangle([w * 0.52, gy - 640 * s, w * 0.96, gy - 520 * s], radius=int(24 * s), outline=GOLD, width=int(5 * s))
        d.text((w * 0.74, gy - 580 * s), "4.822 €", font=P("InterDisplay-Bold.otf", int(52 * s * max(0.2, a))), fill=CREMA, anchor="mm")
    style[2](d, cx, gy, s, p)
    small = im.resize((PW, PH), Image.LANCZOS); dd = ImageDraw.Draw(small)
    dd.text((26, 30), style[0], font=P("InterDisplay-Bold.otf", 64), fill=GOLD, anchor="lt")
    dd.text((26, 106), style[1].upper(), font=P("Inter-SemiBold.otf", 24), fill=CREMA, anchor="lt")
    dd.text((PW / 2, PH - 50), label, font=P("Inter-Medium.otf", 24), fill=(150, 160, 180), anchor="mm")
    return small

LABELS = {"idle": "fermo", "sad": "triste", "happy": "salto di gioia", "point": "indica il numero"}
def grid(t):
    out = Image.new("RGB", (1080, 1920), NAVY)
    lab = LABELS[pose_at(t)["phase"]]
    for i, st in enumerate(STYLES):
        out.paste(panel(st, t, lab), ((i % 2) * PW, (i // 2) * PH))
    d = ImageDraw.Draw(out)
    d.line([PW, 0, PW, 1920], fill=GOLD, width=3); d.line([0, PH, 1080, PH], fill=GOLD, width=3)
    return out

if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "foglio":
        # 4 righe (stili) x 4 colonne (stati), miniature
        sheet = Image.new("RGB", (4 * 270, 4 * 480), NAVY)
        times = [1.0, 3.2, 4.5, 7.0]
        for r, st in enumerate(STYLES):
            for c, ts in enumerate(times):
                sheet.paste(panel(st, ts, LABELS[pose_at(ts)["phase"]]).resize((270, 480), Image.LANCZOS), (c * 270, r * 480))
        sheet.save(out); sys.exit()
    FPS = 30
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(2 * DUR * FPS)):  # due giri
        t = (i / FPS) % DUR
        # stile D: animato a passo 12 fps (effetto stop motion)
        pr.stdin.write(grid(t).tobytes())
    pr.stdin.close(); pr.wait()
