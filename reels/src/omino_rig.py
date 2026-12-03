# Rig 2D dei personaggi Marco e Sara (v1, 3/12/2026) - disegnato con skia-python.
#
# Idea di base
#  - Ogni capo (maglione, pantaloni, scarpe, mani, testa, capelli, sciarpa) e' UNA sagoma
#    opaca ottenuta unendo i pezzi con PathOps. L'ombra si ottiene dentro un layer:
#    prima si riempie la sagoma col colore d'ombra, poi ogni pezzo spostato verso la luce
#    (in alto a sinistra) col colore pieno in modalita' SrcATop. Cosi' l'ombra resta solo sul
#    bordo in basso a destra della sagoma e non nascono mai linee o cuciture interne.
#  - Arti come tubi affusolati con raccordo ad arco al gomito/ginocchio (niente cerchi).
#  - Pose = dizionari di canali numerici; il passaggio tra pose usa una molla smorzata
#    (rallentamento in entrata, piccolo rimbalzo in uscita) con ritardi per gruppo
#    (viso -> corpo -> testa -> braccia -> mani: azione sovrapposta).
#  - Sciarpa (catena Verlet) e chignon/ciuffo (molla) seguono il corpo con ritardo.
#
# Uso rapido (vedi reels/STILE_OMINO.md):
#   from omino_rig import Character, SARA, MARCO
#   sara = Character(SARA, facing=-1)
#   sara.timeline = [(0, "idle"), (2.0, "sad"), (4.0, "happy_jump"), (6.0, "press_button")]
#   sara.draw(canvas, x=780, ground_y=1300, scale=1.03, t=t)      # canvas = skia.Canvas
import math
import skia

# ------------------------------------------------------------------ palette
NAVY = (31, 42, 68); NAVY_D = (22, 30, 50); CREMA = (245, 241, 232); CREMA_D = (214, 206, 190)
GOLD = (201, 164, 76); GOLD_D = (160, 128, 56); SAGE = (143, 169, 152); SAGE_D = (110, 136, 120)
SLATE = (70, 84, 110); INK = (24, 30, 46)


def mixc(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def shade(c, k=0.22):
    return mixc(c, INK, k)


def _col(c):
    return skia.Color(c[0], c[1], c[2], 255)


def _paint(c, mode=None, stroke=None, cap=True):
    p = skia.Paint(AntiAlias=True, Color=_col(c))
    if mode is not None:
        p.setBlendMode(mode)
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


SKIN = (243, 220, 199)


def make_palette(sweater, scarf, pants, shoe, hair, hairstyle, sole=CREMA_D, seed=1, build=1.0):
    return dict(sweater=sweater, sweater_d=shade(sweater, 0.24), sweater_dd=shade(sweater, 0.46),
                scarf=scarf, scarf_d=shade(scarf, 0.2), scarf_dd=shade(scarf, 0.34),
                pants=pants, pants_d=shade(pants, 0.25), shoe=shoe, shoe_d=shade(shoe, 0.25), sole=sole,
                skin=SKIN, skin_d=mixc(SKIN, (196, 150, 128), 0.45), blush=mixc(SKIN, (226, 128, 118), 0.55),
                hair=hair, hair_d=shade(hair, 0.35), hair_hi=mixc(hair, CREMA, 0.22), hairstyle=hairstyle, seed=seed, build=build)


# Preset dei due personaggi
SARA = make_palette(sweater=SAGE, scarf=GOLD, pants=(118, 106, 100), shoe=GOLD, hair=(66, 46, 40),
                    hairstyle="bun", sole=CREMA, seed=7, build=0.93)
MARCO = make_palette(sweater=(112, 128, 160), scarf=CREMA, pants=(196, 180, 150), shoe=(122, 84, 62),
                     hair=INK, hairstyle="short", sole=CREMA_D, seed=3, build=1.04)

# ------------------------------------------------------------------ misure (unita' = px a scale 1)
PELVIS_H = 209          # altezza bacino da terra
THIGH, SHIN = 98, 92
ANKLE_H = 20
UPPER, FORE = 84, 76
SH_X, SH_Y = 40, -122   # spalla rispetto al bacino
NECK_Y = -140
HEAD_UP = 63            # dal collo al centro testa
HEAD_K = 1.1            # ingrandimento della testa (v2: viso piu' leggibile al telefono)
RIM = (-4.0, -5.0)      # luce da alto-sinistra: spostamento della tinta piena


# ------------------------------------------------------------------ geometria
def _rot(v, deg):
    r = math.radians(deg); c, s = math.cos(r), math.sin(r)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def _add(a, b): return (a[0] + b[0], a[1] + b[1])
def _sub(a, b): return (a[0] - b[0], a[1] - b[1])
def _mul(a, k): return (a[0] * k, a[1] * k)
def _len(a): return math.hypot(a[0], a[1])


def _norm(a):
    l = _len(a) or 1e-6
    return (a[0] / l, a[1] / l)


def _lerp(a, b, t): return a + (b - a) * t
def _clamp(x, a=0.0, b=1.0): return max(a, min(b, x))


def _smooth(x):
    x = _clamp(x); return x * x * (3 - 2 * x)


def _ease_out(x):
    x = _clamp(x); return 1 - (1 - x) ** 3


def _ease_in(x):
    x = _clamp(x); return x ** 3


def union(paths):
    b = skia.OpBuilder()
    for p in paths:
        b.add(p, skia.PathOp.kUnion_PathOp)
    return b.resolve()


def inter(a, b): return skia.Op(a, b, skia.PathOp.kIntersect_PathOp)
def diff(a, b): return skia.Op(a, b, skia.PathOp.kDifference_PathOp)


def moved(p, dx, dy):
    q = skia.Path(p); q.offset(dx, dy); return q


def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def tube(pts, widths, cap_start=True, cap_end=True):
    """tubo affusolato lungo una polilinea, contorno unico (estremita' arrotondate o piatte)"""
    n = len(pts); L = []; R = []; nrm = []
    for i in range(n):
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]
        d = _norm(_sub(b, a)); nr = (-d[1], d[0]); nrm.append((d, nr))
        h = widths[i] / 2
        L.append(_add(pts[i], _mul(nr, h))); R.append(_sub(pts[i], _mul(nr, h)))
    out = list(L)
    if cap_end:
        d, nr = nrm[-1]; h = widths[-1] / 2
        for k in range(1, 8):
            a = math.pi * k / 8
            out.append(_add(pts[-1], _add(_mul(nr, h * math.cos(a)), _mul(d, h * math.sin(a)))))
    out += R[::-1]
    if cap_start:
        d, nr = nrm[0]; h = widths[0] / 2
        for k in range(1, 8):
            a = math.pi * k / 8
            out.append(_add(pts[0], _sub(_mul(nr, -h * math.cos(a)), _mul(d, h * math.sin(a)))))
    return poly(out)


def limb(A, J, B, wA, wJ, wB, extra_end=None):
    """due segmenti con raccordo ad arco nel giunto; restituisce (punti, larghezze)"""
    u1 = _norm(_sub(J, A)); u2 = _norm(_sub(B, J))
    L1 = _len(_sub(J, A)); L2 = _len(_sub(B, J))
    cosang = _clamp(u1[0] * u2[0] + u1[1] * u2[1], -1, 1)
    th = math.acos(cosang)
    pts = []; ws = []
    def seg(P, Q, wP, wQ, k, incl_last):
        for i in range(k + (1 if incl_last else 0)):
            f = i / k; pts.append((_lerp(P[0], Q[0], f), _lerp(P[1], Q[1], f))); ws.append(_lerp(wP, wQ, f))
    if th < 0.05:
        seg(A, J, wA, wJ, 6, False); seg(J, B, wJ, wB, 6, True)
        return pts, ws
    r = wJ * 0.55
    t = r * math.tan(th / 2)
    tmax = 0.42 * min(L1, L2)
    if t > tmax:
        t = tmax; r = t / math.tan(th / 2)
    P1 = _sub(J, _mul(u1, t)); P2 = _add(J, _mul(u2, t))
    cross = u1[0] * u2[1] - u1[1] * u2[0]; sg = 1 if cross > 0 else -1
    n1 = (-u1[1] * sg, u1[0] * sg)
    C = _add(P1, _mul(n1, r))
    v0 = _sub(P1, C); v1 = _sub(P2, C)
    dang = math.atan2(v0[0] * v1[1] - v0[1] * v1[0], v0[0] * v1[0] + v0[1] * v1[1])
    wP1 = _lerp(wA, wJ, (L1 - t) / L1); wP2 = _lerp(wJ, wB, t / L2)
    seg(A, P1, wA, wP1, 5, False)
    m = 8
    for i in range(m + 1):
        f = i / m; v = _rot(v0, math.degrees(dang * f)); pts.append(_add(C, v))
        ws.append(_lerp(wP1, wJ, f * 2) if f < 0.5 else _lerp(wJ, wP2, f * 2 - 1))
    seg(P2, B, wP2, wB, 5, True)
    return pts, ws


def egg(cx, cy, rx, ry_top, ry_bot, chin=0.62):
    """ovale del viso: piu' largo alle guance, mento morbido"""
    p = skia.Path()
    p.moveTo(cx, cy - ry_top)
    p.cubicTo(cx + rx * 0.58, cy - ry_top, cx + rx, cy - ry_top * 0.62, cx + rx, cy - ry_top * 0.08)
    p.cubicTo(cx + rx, cy + ry_bot * 0.45, cx + rx * chin, cy + ry_bot, cx, cy + ry_bot)
    p.cubicTo(cx - rx * chin, cy + ry_bot, cx - rx, cy + ry_bot * 0.45, cx - rx, cy - ry_top * 0.08)
    p.cubicTo(cx - rx, cy - ry_top * 0.62, cx - rx * 0.58, cy - ry_top, cx, cy - ry_top)
    p.close()
    return p


def shaded(canvas, sil, ops, rim=RIM):
    """sagoma opaca unica: layer -> riempie l'ombra -> pezzi in tinta piena in SrcATop.
    ops = lista di (path, colore, sposta_verso_luce)"""
    b = sil.computeTightBounds().makeOutset(4, 4)
    canvas.saveLayer(b, None)
    canvas.drawPath(sil, _paint(ops[0][1] if ops and ops[0][1] == "sil" else ops[0][1]))
    for path, col, lit in ops[1:]:
        q = moved(path, rim[0], rim[1]) if lit else path
        canvas.drawPath(q, _paint(col, skia.BlendMode.kSrcATop))
    canvas.restore()


# ------------------------------------------------------------------ curve di movimento
def spring(x, z=0.7, w=9.5):
    """risposta a gradino di una molla smorzata: parte lenta, piccolo rimbalzo, si assesta"""
    if x <= 0:
        return 0.0
    if x > 3:
        return 1.0
    a = z * w; b = w * math.sqrt(1 - z * z)
    return 1 - math.exp(-a * x) * (math.cos(b * x) + a / b * math.sin(b * x))


def impact(t, A, rise=0.06, decay=6.0, freq=11.0):
    """colpo (atterraggio, pressione): sale in fretta e si assesta oscillando"""
    if t <= 0:
        return 0.0
    if t < rise:
        return A * math.sin(t / rise * math.pi / 2)
    u = t - rise
    return A * math.exp(-decay * u) * math.cos(freq * u)


def bump(x):
    """0 -> 1 -> 0 morbido su [0,1]"""
    if x <= 0 or x >= 1:
        return 0.0
    return math.sin(math.pi * x) ** 2


# ------------------------------------------------------------------ pose
NUM = ["dx", "dy", "air", "crouch", "lean", "shoulder", "breath", "sx", "sy",
       "tilt", "hdx", "hdy", "look", "lookv", "turn",
       "aL", "eL", "wL", "aR", "eR", "wR", "uL", "uR", "coin",
       "fxL", "fxR", "liftL", "liftR",
       "brow_y", "brow_tilt", "smile", "mopen", "mround", "eye_open", "eye_happy", "blush"]
CAT = ["handL", "handR"]
GROUP = {}
for _k in ["dx", "dy", "air", "crouch", "lean", "shoulder", "breath", "sx", "sy"]: GROUP[_k] = "body"
for _k in ["tilt", "hdx", "hdy", "look", "lookv", "turn"]: GROUP[_k] = "head"
for _k in ["aL", "eL", "aR", "eR", "uL", "uR"]: GROUP[_k] = "arms"
for _k in ["wL", "wR", "handL", "handR", "coin"]: GROUP[_k] = "hands"
for _k in ["fxL", "fxR", "liftL", "liftR"]: GROUP[_k] = "legs"
for _k in ["brow_y", "brow_tilt", "smile", "mopen", "mround", "eye_open", "eye_happy", "blush"]: GROUP[_k] = "face"
# ritardo (s), smorzamento, anticipazione per gruppo: il viso parte per primo, le mani per ultime
G_DELAY = dict(face=0.0, body=0.0, legs=0.0, head=0.05, arms=0.08, hands=0.12)
G_ZETA = dict(face=0.9, body=0.74, legs=0.85, head=0.62, arms=0.58, hands=0.7)
G_ANT = dict(face=0.0, body=0.0, legs=0.0, head=0.04, arms=0.07, hands=0.0)

BASE = dict(dx=0, dy=0, air=0, crouch=0, lean=0, shoulder=0, breath=1, sx=1, sy=1,
            tilt=0, hdx=0, hdy=0, look=0.3, lookv=0, turn=0.25,
            aL=9, eL=10, wL=0, aR=9, eR=10, wR=0, uL=1, uR=1, coin=0, handL="open", handR="open",
            fxL=0, fxR=0, liftL=0, liftR=0,
            brow_y=0, brow_tilt=0, smile=0.3, mopen=0, mround=0, eye_open=1, eye_happy=0, blush=0.35)


def _P(**kw):
    d = dict(BASE); d.update(kw); return d


# pose statiche: lato "R" = braccio verso cui il personaggio guarda (facing)
STATIC = {
    "idle": _P(),
    "sad": _P(crouch=5, lean=-2, shoulder=-8, tilt=-9, hdy=10, hdx=-2, look=-0.25, lookv=0.9,
              aL=3, eL=5, aR=3, eR=7, fxL=-3, fxR=-3,
              # v3.2: deluso/abbacchiato ma sereno (feedback di Gianni): la tristezza la dicono
              # postura e nuvoletta, il viso resta morbido (palpebre basse, bocca appena all'ingiu')
              brow_y=-3, brow_tilt=0.5, smile=-0.25, eye_open=0.92, blush=0.4, turn=-0.1),
    "happy": _P(aL=150, eL=-10, aR=150, eR=-10, handL="fist", handR="fist", fxL=6, fxR=6,
                tilt=0, hdy=-2, lookv=-0.2, look=0.0, turn=0.0,
                brow_y=-4, smile=1.0, mopen=0.7, eye_happy=1, blush=1),
    "point": _P(lean=3, aR=128, eR=-6, handR="point", aL=40, eL=118, handL="fist", fxL=4, fxR=2,
                tilt=7, look=0.9, lookv=-0.7, brow_y=-3, smile=0.75, mopen=0.25, blush=0.6, turn=0.7),
    "point_up": _P(lean=-2, aR=154, eR=-4, handR="point", aL=40, eL=118, handL="fist", fxL=4, fxR=2,
                   tilt=-5, hdy=-3, look=0.4, lookv=-1.0, brow_y=-3, smile=0.8, mopen=0.3, blush=0.6, turn=0.4),
    # v3: gesto asimmetrico e compatto: il braccio vicino si apre verso il centro della scena,
    # la mano lontana resta davanti al petto (non finisce nella fascia delle icone di Instagram)
    "explain": _P(aR=62, eR=-30, uR=0.9, aL=16, eL=92, wL=-10, handL="open", handR="spread", fxL=4, fxR=4,
                  tilt=3, look=0.5, brow_y=-3, smile=0.6, mopen=0.3, blush=0.5, turn=0.35),
    "think": _P(aR=35, uR=0.75, eR=174, wR=0, handR="fist", aL=14, eL=84, handL="open",
                tilt=9, hdy=-2, look=0.9, lookv=-1.25, brow_y=-3, brow_tilt=-0.5, smile=-0.2, blush=0.2, turn=0.5),
    "count_coins": _P(aL=12, eL=80, handL="open", aR=10, eR=74, handR="open", wR=6, coin=1,
                      tilt=-4, hdy=4, look=-0.4, lookv=0.95, smile=0.55, brow_y=-1, blush=0.5, turn=0.45),
    "press_button": _P(lean=5, dx=4, aR=80, eR=34, handR="point", aL=12, eL=14, fxR=6,
                       tilt=4, look=1.0, lookv=0.45, brow_y=-1, brow_tilt=-0.2, smile=0.4, blush=0.4),
    "surprised": _P(shoulder=7, aL=34, eL=-128, aR=34, eR=-128, handL="spread", handR="spread",
                    fxL=4, fxR=4, look=0.0, lookv=-0.15, hdy=-3,
                    brow_y=-9, smile=0.0, mopen=0.75, mround=1, eye_open=1.38, blush=0.1, turn=0.0),
    "walk": _P(lean=2, look=0.8, turn=0.9),
    "pleased": _P(look=1.0, lookv=0.7, turn=0.6, tilt=5, smile=0.8, mopen=0.15, eye_happy=0.0,
                  brow_y=-2, blush=0.7, aL=10, eL=14, aR=12, eR=20),
}
ENTER = dict(idle=0.5, sad=0.7, happy=0.2, happy_jump=0.22, point=0.45, point_up=0.45, press_button=0.35,
             surprised=0.3, walk=0.45, pleased=0.45, explain=0.45, think=0.5, count_coins=0.45)
# ritardi in piu' per canale in alcune pose: in "sorpreso" i gomiti si piegano prima che le
# braccia si alzino, cosi' le mani salgono vicino al corpo invece di spazzare di lato
EXTRA_DELAY = {"surprised": {"aL": 0.08, "aR": 0.08}}
PRESS_CONTACT = 0.45      # secondi dall'inizio di "press_button" al contatto col pulsante
JUMP_TAKEOFF = 0.32       # secondi dall'inizio di "happy_jump" allo stacco da terra
JUMP_LAND = 0.80          # ... all'atterraggio
JUMP_HEIGHT = 125         # px a scale 1
POSES = ["idle", "sad", "happy_jump", "happy", "point", "point_up", "press_button", "surprised",
         "explain", "think", "count_coins", "pleased", "walk"]


def _breathing(P, t, period=3.6, amp=1.0):
    b = math.sin(2 * math.pi * t / period)
    P["breath"] *= 1 + 0.014 * amp * b
    P["shoulder"] += 1.6 * amp * b
    P["aL"] += 1.2 * amp * b; P["aR"] += 1.2 * amp * b
    P["hdy"] -= 1.0 * amp * b
    return P


def target(name, tau, t, _from_jump=False):
    """posa 'obiettivo' (con la parte procedurale) a tau secondi dall'inizio della posa"""
    if name == "happy_jump":
        return _happy_jump(tau, t)
    P = dict(STATIC[name])
    if name == "idle":
        sw = math.sin(2 * math.pi * t / 4.2)
        P["dx"] += 6.5 * sw; P["lean"] -= 2.2 * sw; P["tilt"] += 3.0 * math.sin(2 * math.pi * t / 5.1 + 1.0)
        P["turn"] += 0.12 * math.sin(2 * math.pi * t / 6.7)
        _breathing(P, t, period=3.0, amp=1.8)
    elif name == "sad":
        _breathing(P, t, period=3.8, amp=1.6)
        s = bump((tau - 0.3) / 1.1)          # sospiro: spalle su, poi giu' piu' di prima
        drop = _smooth((tau - 0.85) / 0.4)
        P["shoulder"] += 10 * s - 3 * drop; P["hdy"] += -5 * s + 3 * drop; P["breath"] *= 1 + 0.03 * s
        P["eye_open"] -= 0.25 * s                 # durante il sospiro chiude un attimo gli occhi
        P["tilt"] -= 2 * drop
        P["dx"] += 1.5 * math.sin(2 * math.pi * t / 6.0)
    elif name == "happy":
        _breathing(P, t, period=2.2)
        # entrata (0,5 s): le braccia salgono "in avanti" (in scorcio, mani davanti al petto)
        # invece di spazzare di lato fuori dallo schermo
        if tau < 0.5 and not _from_jump:
            k = _smooth(tau / 0.5); m = math.sin(math.pi * math.sqrt(k))     # il gomito si piega subito
            for sd in "LR":
                P["a" + sd] = _lerp(9, 150, k ** 1.3)
                P["e" + sd] = _lerp(10, -10, k) - 150 * m
                P["u" + sd] = 1 - 0.5 * m
        k = _smooth(tau / 0.4)
        P["crouch"] += k * 3.0 * (1 - math.cos(2 * math.pi * 2.1 * tau))
        P["aL"] += k * 5 * math.sin(2 * math.pi * 2.1 * tau + 0.6); P["aR"] += k * 5 * math.sin(2 * math.pi * 2.1 * tau + 0.6)
    elif name == "point":
        _breathing(P, t)
        j = sum(bump((tau - s0) / 0.35) for s0 in (1.3, 2.7, 4.1, 5.5))   # piccoli colpi di enfasi
        P["aR"] += 4 * j; P["lean"] += 1.0 * j; P["brow_y"] -= 1.5 * j
        P["dx"] += 1.5 * math.sin(2 * math.pi * t / 5.0)
    elif name == "press_button":
        _breathing(P, t)
        c = PRESS_CONTACT
        if tau < c - 0.14:          # carica: gomito indietro
            pass
        elif tau < c:               # spinta veloce
            k = _ease_in((tau - (c - 0.14)) / 0.14)
            P["eR"] = _lerp(34, 0, k); P["aR"] = _lerp(80, 78, k); P["lean"] += 3 * k; P["dx"] += 4 * k
        else:                       # contatto, rimbalzo, rilascio
            u = tau - c
            back = _smooth((u - 0.35) / 0.4)
            P["eR"] = _lerp(0, 52, back) + impact(u, 7, rise=0.04, decay=9, freq=16)
            P["aR"] = 78 - 30 * back
            P["lean"] += 3 * (1 - back); P["dx"] += 4 * (1 - back)
            P["crouch"] += impact(u, 3, rise=0.05, decay=8, freq=12)
            if back > 0.3:
                P["handR"] = "open"          # a riposo la mano torna aperta e rilassata
            k = _smooth((u - 0.15) / 0.35)
            P["smile"] = _lerp(0.4, 0.95, k); P["mopen"] = 0.3 * k; P["eye_happy"] = 0.85 * k
            P["brow_y"] = -1 - 3 * k; P["blush"] = 0.4 + 0.5 * k; P["lookv"] = _lerp(0.45, -0.1, k)
    elif name == "pleased":
        _breathing(P, t)
        sw = math.sin(2 * math.pi * t / 3.4)
        P["dx"] += 4 * sw; P["tilt"] += 2.5 * sw
    elif name == "point_up":
        _breathing(P, t)
        j = sum(bump((tau - s0) / 0.35) for s0 in (0.9, 2.3, 3.7))
        P["aR"] -= 4 * j; P["brow_y"] -= 1.5 * j; P["crouch"] += 3 * j
    elif name == "explain":
        _breathing(P, t)
        b = math.sin(2 * math.pi * 1.5 * tau)
        P["aL"] += 6 * b; P["aR"] += 6 * math.sin(2 * math.pi * 1.5 * tau + 0.8)
        P["eL"] -= 6 * b; P["brow_y"] -= 1.5 * max(0, b); P["tilt"] += 2 * b
        P["mopen"] = 0.12 + 0.3 * abs(math.sin(2 * math.pi * 2.6 * tau))   # parla
    elif name == "think":
        _breathing(P, t, period=4.0)
        P["tilt"] += 2 * math.sin(2 * math.pi * tau / 2.4)
        P["wR"] += 6 * bump((tau % 1.2) / 0.5)                             # si picchietta il mento
        P["look"] += 0.2 * math.sin(2 * math.pi * tau / 3.0)
    elif name == "count_coins":
        _breathing(P, t)
        beat = (tau % 0.5) / 0.5
        P["eR"] += 10 * bump(beat / 0.45)                                  # sposta una moneta
        P["hdy"] += 2.5 * bump(beat / 0.45)
        P["coin"] = min(5.0, 1.0 + int(tau / 0.5))
        P["mopen"] = 0.18 * bump(beat / 0.4)
    elif name == "surprised":
        _breathing(P, t, period=2.0, amp=0.8)
        P["crouch"] += 7 * bump(tau / 0.16)
        pop = impact(tau - 0.1, 1.0, rise=0.07, decay=6, freq=10)
        P["dy"] -= 12 * pop; P["sy"] *= 1 + 0.05 * pop; P["sx"] *= 1 - 0.03 * pop
        P["shoulder"] += 4 * pop
    elif name == "walk":
        ph = 2 * math.pi * tau / 0.9
        s = math.sin(ph)
        P["liftL"] = 16 * max(0.0, s) ** 1.5; P["liftR"] = 16 * max(0.0, -s) ** 1.5
        P["fxL"] = 3 * s; P["fxR"] = -3 * s
        P["crouch"] += 2 + 3 * math.cos(2 * ph)
        P["dx"] -= 3 * s; P["lean"] += 1.5 * s
        P["aL"] = 10 + 9 * s; P["aR"] = 10 - 9 * s; P["eL"] = 18 + 8 * s; P["eR"] = 18 - 8 * s
        P["tilt"] += 1.5 * s; P["hdy"] += 1.5 * math.cos(2 * ph)
        _breathing(P, t, period=1.8, amp=0.5)
    return P


def _happy_jump(tau, t):
    T0 = JUMP_TAKEOFF; T1 = JUMP_LAND
    TA = 0.24
    if tau >= T1:
        u = tau - T1
        P = target("happy", u, t, _from_jump=True)
        # atterraggio: schiacciamento e ginocchia che assorbono, poi assestamento
        c = impact(u, 1.0, rise=0.06, decay=6.5, freq=10)
        P["crouch"] += 26 * c; P["sy"] *= 1 - 0.085 * c; P["sx"] *= 1 + 0.05 * c
        P["aL"] -= 13 * impact(u - 0.03, 1.0, rise=0.08, decay=5, freq=9)
        P["aR"] -= 13 * impact(u - 0.03, 1.0, rise=0.08, decay=5, freq=9)
        P["hdy"] += 6 * impact(u - 0.02, 1.0, rise=0.07, decay=6, freq=10)
        return P
    P = dict(STATIC["idle"])
    P["look"] = 0.0; P["turn"] = 0.0
    if tau < TA:                       # anticipazione: si carica verso il basso
        k = _smooth(tau / TA)
        P["crouch"] = 30 * k; P["sy"] = 1 - 0.07 * k; P["sx"] = 1 + 0.045 * k
        P["aL"] = P["aR"] = _lerp(9, 22, k); P["eL"] = P["eR"] = _lerp(10, 2, k)
        P["hdy"] = 5 * k; P["lookv"] = -0.3 * k
        P["smile"] = _lerp(0.3, 0.7, k); P["brow_y"] = -2 * k; P["eye_open"] = 1 - 0.15 * k
        P["blush"] = 0.35 + 0.4 * k
        return P
    if tau < T0:                       # spinta: si allunga, braccia slanciate verso l'alto
        k = _ease_out((tau - TA) / (T0 - TA))
        P["crouch"] = 30 * (1 - k); P["sy"] = _lerp(0.93, 1.08, k); P["sx"] = _lerp(1.045, 0.955, k)
        P["aL"] = P["aR"] = _lerp(22, 150, k)
        # slancio "in avanti" (vista frontale): braccio in scorcio e mani che salgono davanti al
        # viso, cosi' l'arco resta vicino al corpo invece di spazzare di lato
        m = math.sin(math.pi * k)
        P["eL"] = P["eR"] = _lerp(2, -12, k) - 120 * m
        P["uL"] = P["uR"] = 1 - 0.45 * m
        P["handL"] = P["handR"] = "fist"
        P["hdy"] = 5 * (1 - k) - 3 * k; P["lookv"] = -0.3
        P["smile"] = 1.0; P["mopen"] = 0.7 * k; P["eye_happy"] = k; P["brow_y"] = -4; P["blush"] = 1
        return P
    u = (tau - T0) / (T1 - T0)         # in aria (parabola)
    P.update(STATIC["happy"])
    P["air"] = JUMP_HEIGHT * 4 * u * (1 - u)
    P["sy"] = _lerp(1.08, 1.0, _smooth(u * 2.5)) + 0.03 * _smooth((u - 0.7) / 0.3)
    P["sx"] = 2 - P["sy"]
    tuck = math.sin(math.pi * u)
    P["liftL"] = P["liftR"] = 36 * tuck; P["fxL"] = P["fxR"] = 6 + 6 * tuck
    P["aL"] = P["aR"] = 150 - 8 * u; P["eL"] = P["eR"] = -12 - 2 * u
    P["hdy"] = -3 + 4 * u
    return P


def _mirror(P):
    Q = dict(P)
    for a, b in [("aL", "aR"), ("eL", "eR"), ("wL", "wR"), ("uL", "uR"), ("handL", "handR"), ("fxL", "fxR"), ("liftL", "liftR")]:
        Q[a], Q[b] = P[b], P[a]
    for k in ["dx", "lean", "tilt", "hdx", "look", "turn"]:
        Q[k] = -P[k]
    return Q


# ------------------------------------------------------------------ personaggio
class Character:
    def __init__(self, palette, facing=1, timeline=None):
        self.c = palette
        self.facing = 1 if facing >= 0 else -1
        self.timeline = timeline or [(0.0, "idle")]
        self._from = {}
        self._tl_key = None
        self._sim_t = None
        self._x = None
        # parametri del battito di ciglia (deterministici)
        s = palette.get("seed", 1)
        self._blinks = []
        tt = 0.45 + (s % 5) * 0.07
        k = s
        while tt < 600:
            self._blinks.append(tt)
            k = (k * 1103515245 + 12345) % 2147483648
            r = k / 2147483648
            if r < 0.15:
                self._blinks.append(tt + 0.26)   # doppio battito, ogni tanto
            tt += 2.3 + 2.2 * r

    # -------- timeline
    def at(self, t, pose, dur=None):
        """aggiunge un cambio di posa al tempo t (dur = durata della transizione, opzionale;
        dur=0 = stacco netto, utile al cambio scena quando le braccia farebbero un arco troppo ampio)"""
        self.timeline = sorted(list(self.timeline) + [(t, pose) if dur is None else (t, pose, dur)], key=lambda e: e[0])
        return self

    def _segments(self):
        tl = sorted(self.timeline, key=lambda e: e[0])
        key = tuple(tuple(e) for e in tl)
        if key != self._tl_key:
            self._tl_key = key; self._from = {}
        return tl

    def pose_at(self, t, _depth=0):
        """parametri della posa al tempo t (gia' specchiati secondo facing)"""
        P = self._raw(t)
        P = dict(P)
        # battito di ciglia
        bl = 0.0
        for b in self._blinks:
            if b > t + 0.2:
                break
            if b <= t < b + 0.16:
                bl = max(bl, bump((t - b) / 0.16) ** 0.6)
        # anche un battito ad ogni cambio di posa (lo sguardo si "risistema")
        tl = self._segments()
        for e in tl[1:]:
            if e[0] + 0.03 <= t < e[0] + 0.19 and e[1] not in ("surprised",):
                bl = max(bl, bump((t - e[0] - 0.03) / 0.16) ** 0.6)
        P["blink"] = bl
        return _mirror(P) if self.facing < 0 else P

    def _raw(self, t, seg=None):
        tl = self._segments()
        i = 0
        for j, e in enumerate(tl):
            if t >= e[0]:
                i = j
        if seg is not None:
            i = seg
        e = tl[i]; t0 = e[0]; name = e[1]
        tau = max(0.0, t - t0)
        tgt = target(name, tau, t)
        if i == 0:
            return tgt
        if i not in self._from:
            self._from[i] = self._raw(t0, i - 1)
        frm = self._from[i]
        D = e[2] if len(e) > 2 else ENTER.get(name, 0.5)
        if D <= 0:                 # dur=0: stacco netto (cambio scena), la posa nuova parte subito
            return tgt
        out = {}
        extra = EXTRA_DELAY.get(name, {})
        for k in NUM:
            g = GROUP[k]
            x = (tau - G_DELAY[g] - extra.get(k, 0.0)) / D
            f = spring(x, G_ZETA[g])
            a = G_ANT[g]
            if a and x > 0 and x < 0.3:
                f -= a * bump(x / 0.3)
            out[k] = frm[k] + (tgt[k] - frm[k]) * f
        for k in CAT:
            x = (tau - G_DELAY["hands"]) / D
            out[k] = tgt[k] if x > 0.45 else frm[k]
        return out

    # -------- scheletro
    def skeleton(self, P):
        """punti chiave in coordinate locali (px a scale 1, y verso il basso, suolo = 0)"""
        J = {}
        air = P["air"]
        pel = (P["dx"], -PELVIS_H + P["crouch"] + P["dy"] - air)
        lean = P["lean"]; br = P["breath"]; sh = P["shoulder"]
        J["pel"] = pel; J["lean"] = lean; J["br"] = br; J["sh"] = sh

        def T(v):
            v = (v[0], v[1] * br); r = _rot(v, lean); return _add(pel, r)
        J["T"] = T
        for side, key in ((-1, "L"), (1, "R")):
            bw = self.c.get("build", 1.0); tn = P["turn"]
            S = T((side * SH_X * bw * (1 - 0.08 * abs(tn)) + 4 * tn, SH_Y - sh * 0.9))
            a = P["a" + key]; e = P["e" + key]; w = P["w" + key]
            d1 = _rot((side * math.sin(math.radians(a)), math.cos(math.radians(a))), lean)
            E = _add(S, _mul(d1, UPPER * P["u" + key]))
            a2 = a - e
            d2 = _rot((side * math.sin(math.radians(a2)), math.cos(math.radians(a2))), lean)
            W = _add(E, _mul(d2, FORE))
            a3 = a2 - w
            d3 = _rot((side * math.sin(math.radians(a3)), math.cos(math.radians(a3))), lean)
            J["S" + key] = S; J["E" + key] = E; J["W" + key] = W; J["d" + key] = d3; J["df" + key] = d2
            # gambe (IK con ginocchio in scorcio: in vista frontale il ginocchio viene avanti)
            Hh = _add(pel, _rot((side * 20, 6), lean * 0.35))
            A = (side * (22 + P["fx" + key]), -ANKLE_H - P["lift" + key] - air)
            dv = _sub(A, Hh); dl = _len(dv)
            reach = THIGH + SHIN
            bend = math.sqrt(max(0.0, (reach / 2) ** 2 - (min(dl, reach) / 2) ** 2))
            u = _norm(dv); perp = (-u[1], u[0])
            if perp[0] * side < 0:
                perp = (-perp[0], -perp[1])
            K = _add(_add(Hh, _mul(dv, 0.5)), _mul(perp, min(14.0, 0.33 * bend)))
            J["H" + key] = Hh; J["K" + key] = K; J["A" + key] = A
            J["lift" + key] = P["lift" + key]
        Nb = T((0, NECK_Y))
        hang = lean + P["tilt"]
        Hc = _add(_add(Nb, _rot((0, -HEAD_UP), hang)), (P["hdx"], P["hdy"]))
        J["N"] = Nb; J["H"] = Hc; J["hang"] = hang; J["turn"] = P["turn"]
        # pivot dello schiacciamento: i piedi se a terra, il bacino in aria
        k = _clamp(air / 25.0)
        J["pivot"] = (pel[0], _lerp(-air, pel[1], k))
        return J

    def _squash_pt(self, P, J, p):
        pv = J["pivot"]
        return (pv[0] + (p[0] - pv[0]) * P["sx"], pv[1] + (p[1] - pv[1]) * P["sy"])

    def joints(self, t, x, ground_y, scale):
        """posizioni a schermo di alcuni punti utili al Regista (mani, testa, piedi)"""
        P = self.pose_at(t); J = self.skeleton(P)
        out = {}
        for nm in ["WL", "WR", "H", "N", "AL", "AR", "pel"]:
            q = self._squash_pt(P, J, J[nm]); out[nm] = (x + q[0] * scale, ground_y + q[1] * scale)
        for key in "LR":
            tip = _add(J["W" + key], _mul(J["d" + key], 34))
            q = self._squash_pt(P, J, tip); out["tip" + key] = (x + q[0] * scale, ground_y + q[1] * scale)
        out["head_top"] = (out["H"][0], out["H"][1] - 56 * HEAD_K * scale)
        return out

    # -------- moto secondario (sciarpa, chignon, ciuffo)
    def _anchors(self, t):
        P = self.pose_at(t); J = self.skeleton(P)
        knot = J["T"]((self.facing * 13 + 5 * J["turn"] * self.facing, -133))
        bun = _add(J["H"], _rot((0, -58 * HEAD_K), J["hang"]))
        q = lambda p: self._squash_pt(P, J, p)
        return q(knot), q(bun)

    def _sim_reset(self, t):
        knot, bun = self._anchors(t)
        self._nodes = [knot] + [(knot[0] + self.facing * 2 * i, knot[1] + 23 * i) for i in range(1, 4)]
        self._prev = list(self._nodes)
        self._bun_o = (0.0, 0.0); self._bun_v = (0.0, 0.0)
        self._bun_a = [bun, bun]
        self._sim_t = t

    def _sim_to(self, t, x):
        if self._sim_t is None or t < self._sim_t - 1e-6 or t - self._sim_t > 0.25 or (self._x is not None and abs(x - self._x) > 120):
            self._sim_reset(max(0.0, t - 1.5))
            self._x = x
        dt = 1 / 120
        n = int((t - self._sim_t) / dt + 1e-6)
        ox = (x - self._x) / max(1, n) / max(1e-3, self._scale_hint) if n else 0.0
        for _ in range(n):
            self._sim_t += dt
            self._step(self._sim_t, dt, ox)
        self._x = x

    def _step(self, t, dt, ox):
        # ox = spostamento del personaggio sullo schermo in questo passo (unita' locali):
        # la sciarpa resta indietro quando il Regista lo fa camminare
        knot, bun = self._anchors(t)
        # sciarpa: Verlet
        g = 1400.0
        n = self._nodes; pv = self._prev
        new = [knot]; newprev = [knot]
        for i in range(1, len(n)):
            vx = (n[i][0] - pv[i][0] + ox) * 0.95 - ox; vy = (n[i][1] - pv[i][1]) * 0.95
            newprev.append(n[i])
            new.append((n[i][0] + vx + self.facing * 30 * dt * dt, n[i][1] + vy + g * dt * dt))
        seg = 23.0
        for _ in range(4):
            for i in range(1, len(new)):
                a = new[i - 1]; b = new[i]; d = _sub(b, a); l = _len(d) or 1e-6
                b2 = _add(a, _mul(d, seg / l)) if i > 0 else b
                new[i] = b2
            # la coda resta davanti al petto: ogni tratto puo' oscillare al massimo di 55 gradi
            # dalla verticale (non si accartoccia mai sopra il nodo)
            for i in range(1, len(new)):
                a = new[i - 1]; d = _sub(new[i], a)
                ang = math.atan2(d[0], d[1])
                lim = math.radians(55)
                if abs(ang) > lim:
                    ang = max(-lim, min(lim, ang))
                    new[i] = _add(a, (seg * math.sin(ang), seg * math.cos(ang)))
        self._nodes = new; self._prev = newprev
        # chignon / ciuffo: molla smorzata guidata dall'accelerazione della testa
        a0, a1 = self._bun_a
        acc = ((bun[0] - 2 * a1[0] + a0[0]) / dt / dt, (bun[1] - 2 * a1[1] + a0[1]) / dt / dt)
        self._bun_a = [a1, bun]
        k, c = 260.0, 11.0
        o = self._bun_o; v = self._bun_v
        ax = -k * o[0] - c * v[0] - acc[0]; ay = -k * o[1] - c * v[1] - acc[1]
        v = (v[0] + ax * dt, v[1] + ay * dt); o = (o[0] + v[0] * dt, o[1] + v[1] * dt)
        l = _len(o)
        if l > 11:
            o = _mul(o, 11 / l)
        self._bun_o = o; self._bun_v = v

    # -------- disegno
    def draw(self, canvas, x, ground_y, scale, t):
        self._scale_hint = scale
        self._sim_to(t, x)
        P = self.pose_at(t); J = self.skeleton(P); c = self.c
        canvas.save()
        canvas.translate(x, ground_y); canvas.scale(scale, scale)
        # ombra a terra (si stringe in aria)
        air = P["air"]; k = max(0.45, 1 - air / 220)
        canvas.drawOval(skia.Rect.MakeXYWH(J["pel"][0] * 0.6 - 74 * k, -9 * k + 4, 148 * k, 18 * k), _paint(NAVY_D))
        pv = J["pivot"]
        canvas.translate(pv[0], pv[1]); canvas.scale(P["sx"], P["sy"]); canvas.translate(-pv[0], -pv[1])
        # le ancore della simulazione sono gia' "schiacciate": le riportiamo nello spazio del layer
        inv = lambda p: (pv[0] + (p[0] - pv[0]) / P["sx"], pv[1] + (p[1] - pv[1]) / P["sy"])

        self._draw_bun(canvas, P, J, inv, back=True)
        self._draw_legs(canvas, P, J)
        sleeves = self._draw_sweater(canvas, P, J)
        self._draw_neck(canvas, P, J)
        self._draw_scarf(canvas, P, J, inv)
        self._draw_head(canvas, P, J, inv)
        self._draw_hands(canvas, P, J, sleeves)
        canvas.restore()

    # pantaloni + scarpe
    def _draw_legs(self, canvas, P, J):
        c = self.c
        pel = J["pel"]; lean = J["lean"]
        hip = skia.Path()
        pts = [(-43, -22), (43, -22), (45, 2), (36, 16), (0, 22), (-36, 16), (-45, 2)]
        pts = [_add(pel, _rot(p, lean * 0.35)) for p in pts]
        hip = poly(pts)
        legs = []
        for key in "LR":
            pts_, ws = limb(J["H" + key], J["K" + key], J["A" + key], 44, 34, 31)
            # orlo dei pantaloni leggermente svasato
            legs.append(tube(pts_, ws, cap_end=False))
        sil = union([hip] + legs)
        ops = [(sil, c["pants_d"], False), (hip, c["pants"], True)] + [(l, c["pants"], True) for l in legs]
        shaded(canvas, sil, ops, rim=(-4, -3))
        # scarpe
        for side, key in ((-1, "L"), (1, "R")):
            A = J["A" + key]; lift = J["lift" + key]
            ang = -side * 18 * _clamp(lift / 30)
            def S(p):
                q = _rot((p[0] * side, p[1]), ang); return _add(A, q)
            sh = skia.Path()
            pp = [(-13, -4), (-17, 6), (-16, 16), (-13, 21), (30, 21), (39, 19), (41, 12), (36, 5), (26, -2), (12, -6), (-2, -7)]
            shoe = skia.Path(); shoe.moveTo(*S(pp[0]))
            shoe.cubicTo(*S((-17, 0)), *S((-17, 12)), *S((-13, 21)))
            shoe.lineTo(*S((31, 21)))
            shoe.cubicTo(*S((41, 21)), *S((43, 11)), *S((35, 5)))
            shoe.cubicTo(*S((26, -3)), *S((10, -7)), *S((-2, -7)))
            shoe.cubicTo(*S((-8, -7)), *S((-12, -6)), *S(pp[0]))
            shoe.close()
            sole = poly([S((-30, 15)), S((50, 15)), S((50, 30)), S((-30, 30))])
            sole = inter(sole, shoe)
            ops = [(shoe, c["shoe_d"], False), (shoe, c["shoe"], True), (sole, c["sole"], False)]
            shaded(canvas, shoe, ops, rim=(-3 * side if side < 0 else -3, -3))

    def _torso_path(self, J):
        sh = J["sh"]
        T = J["T"]
        s = sh * 0.9
        tn = J["turn"]; bw = self.c.get("build", 1.0) * (1 - 0.08 * abs(tn))
        p = skia.Path()
        def pt(x, y):
            # le spalle seguono il canale "shoulder"
            w = _clamp((-y - 90) / 50)
            return T((x * bw + 4 * tn, y - s * w))
        p.moveTo(*pt(-17, -141))
        p.cubicTo(*pt(-31, -141), *pt(-49, -136), *pt(-55, -118))
        p.cubicTo(*pt(-59, -102), *pt(-51, -82), *pt(-49, -62))
        p.cubicTo(*pt(-47, -40), *pt(-44, -20), *pt(-46, 4))
        p.cubicTo(*pt(-47, 12), *pt(-46, 17), *pt(-39, 18))
        p.lineTo(*pt(39, 18))
        p.cubicTo(*pt(46, 17), *pt(47, 12), *pt(46, 4))
        p.cubicTo(*pt(44, -20), *pt(47, -40), *pt(49, -62))
        p.cubicTo(*pt(51, -82), *pt(59, -102), *pt(55, -118))
        p.cubicTo(*pt(49, -136), *pt(31, -141), *pt(17, -141))
        p.cubicTo(*pt(8, -136), *pt(-8, -136), *pt(-17, -141))
        p.close()
        return p

    def _draw_sweater(self, canvas, P, J):
        c = self.c
        torso = self._torso_path(J)
        T = J["T"]
        arms = {}; fores = {}; cuffs = {}
        for key in "LR":
            S, E, W = J["S" + key], J["E" + key], J["W" + key]
            pts, ws = limb(S, E, W, 37, 30, 26)
            arms[key] = tube(pts, ws)
            # avambraccio (per l'ombra portata sul busto) e polsino a coste
            d2 = J["df" + key]
            fpts = [_add(E, _mul(d2, 10)), W]
            fores[key] = tube(fpts, [28, 26])
            band = tube([_sub(W, _mul(d2, 9)), _add(W, _mul(d2, 20))], [40, 40], cap_start=False, cap_end=False)
            cuffs[key] = inter(band, arms[key])
        sil = union([torso, arms["L"], arms["R"]])
        hem = inter(poly([T((-80, 6)), T((80, 6)), T((80, 40)), T((-80, 40))]), torso)
        ops = [(sil, c["sweater_d"], False), (torso, c["sweater"], True), (hem, c["sweater_d"], False)]
        for key in "LR":
            # ombra portata solo se l'avambraccio passa davvero davanti al busto
            mid = _add(_mul(J["E" + key], 0.4), _mul(J["W" + key], 0.6))
            if torso.contains(mid[0], mid[1]):
                cast = inter(moved(fores[key], 8, 10), torso)
                ops.append((cast, c["sweater_dd"], False))
        for key in "LR":
            ops.append((arms[key], c["sweater"], True))
            ops.append((cuffs[key], c["sweater_d"], False))
        shaded(canvas, sil, ops, rim=(-5, -5))
        return arms

    def _draw_neck(self, canvas, P, J):
        c = self.c
        N = J["N"]; H = J["H"]
        neck = tube([_add(N, (0, 6)), _add(H, _rot((0, 30), J["hang"]))], [25, 23])
        canvas.drawPath(neck, _paint(c["skin_d"]))

    def _draw_scarf(self, canvas, P, J, inv):
        c = self.c; T = J["T"]; f = self.facing
        nodes = [inv(p) for p in self._nodes]
        knot = T((f * 13 + 5 * J["turn"] * f, -133))
        nodes[0] = knot
        # coda: curva morbida (Catmull-Rom) attraverso i nodi
        pts = []
        for i in range(len(nodes) - 1):
            p0 = nodes[max(0, i - 1)]; p1 = nodes[i]; p2 = nodes[i + 1]; p3 = nodes[min(len(nodes) - 1, i + 2)]
            for k in range(6):
                s = k / 6
                s2, s3 = s * s, s * s * s
                pts.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * s + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * s2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * s3) for j in range(2)))
        pts.append(nodes[-1])
        n = len(pts)
        ws = [_lerp(21, 24, i / (n - 1)) for i in range(n)]
        tail = tube(pts, ws, cap_start=True, cap_end=False)
        # seconda coda, piu' corta e dietro
        pts2 = [_add(p, _mul((f * 7, -3), i / n)) for i, p in enumerate(pts[: int(n * 0.72)])]
        tail2 = tube(pts2, [_lerp(18, 21, i / max(1, len(pts2) - 1)) for i in range(len(pts2))], cap_end=False)
        # righe vicino al fondo
        d = _norm(_sub(pts[-1], pts[-3]))
        nr = (-d[1], d[0])
        def band(dist, w):
            a = _sub(pts[-1], _mul(d, dist)); b = _sub(pts[-1], _mul(d, dist - w))
            return poly([_add(a, _mul(nr, 20)), _add(b, _mul(nr, 20)), _sub(b, _mul(nr, 20)), _sub(a, _mul(nr, 20))])
        stripes = union([band(16, 4), band(9, 4)])
        stripes = inter(stripes, tail)
        # frange
        fr = []
        for o in (-8, -2.7, 2.7, 8):
            base = _add(pts[-1], _mul(nr, o))
            fr.append(tube([base, _add(base, _mul(d, 8))], [3.4, 3.0]))
        canvas.drawPath(union(fr), _paint(c["scarf_d"]))
        collar = skia.Path()
        cp = [(-35, -150), (-20, -158), (0, -159), (20, -158), (35, -150), (40, -140), (33, -128), (15, -124), (0, -124), (-15, -124), (-33, -128), (-40, -140)]
        collar = skia.Path(); q = [T(p) for p in cp]
        collar.moveTo(*q[0])
        collar.cubicTo(*q[1], *q[3], *q[4])
        collar.cubicTo(*T((44, -146)), *T((41, -131)), *q[6])
        collar.cubicTo(*q[7], *q[9], *q[10])
        collar.cubicTo(*T((-41, -131)), *T((-44, -146)), *q[0])
        collar.close()
        kn = skia.Path.Circle(knot[0], knot[1] + 2, 12)
        sil2 = tail2
        shaded(canvas, sil2, [(sil2, c["scarf_dd"], False), (tail2, c["scarf_d"], True)], rim=(-3, -3))
        sil = union([collar, kn, tail])
        ridge = inter(tube([T((-38, -137)), T((38, -137))], [3.5, 3.5]), collar)
        ops = [(sil, c["scarf_d"], False), (collar, c["scarf"], True), (ridge, c["scarf_d"], False),
               (tail, c["scarf"], True), (stripes, c["scarf_d"], False), (kn, c["scarf"], True)]
        shaded(canvas, sil, ops, rim=(-3, -4))

    def _head_frame(self, canvas, J, P):
        canvas.save()
        canvas.translate(*J["H"]); canvas.rotate(J["hang"])

    def _draw_bun(self, canvas, P, J, inv, back=True):
        c = self.c
        if c["hairstyle"] != "bun":
            return
        o = self._bun_o
        canvas.save(); canvas.translate(*J["H"]); canvas.rotate(J["hang"]); canvas.scale(HEAD_K, HEAD_K)
        oo = _rot(o, -J["hang"])
        bx, by = 3 - 8 * J['turn'] + oo[0] * 0.9, -61 + oo[1] * 0.9
        bun = skia.Path.Circle(bx, by, 20)
        sil = bun
        swirl = inter(tube([(bx - 12, by + 2), (bx - 2, by - 8), (bx + 12, by - 4)], [4, 4, 4]), bun)
        shaded(canvas, sil, [(sil, c["hair_d"], False), (bun, c["hair"], True), (swirl, c["hair_d"], False)], rim=(-4, -4))
        canvas.restore()

    def _draw_head(self, canvas, P, J, inv):
        c = self.c
        canvas.save(); canvas.translate(*J["H"]); canvas.rotate(J["hang"]); canvas.scale(HEAD_K, HEAD_K)
        look = P["look"] + 0.9 * P["turn"]; lv = P["lookv"]
        face = egg(0, 0, 49, 54, 52)
        ears = [skia.Path.Oval(skia.Rect.MakeXYWH(s * 46 - 8 - look * 5, -6, 16, 22)) for s in (-1, 1)]
        head = union([face] + ears)
        ops = [(head, c["skin_d"], False), (ears[0], c["skin"], True), (ears[1], c["skin"], True), (face, c["skin"], True)]
        shaded(canvas, head, ops, rim=(-4, -4))
        # capelli
        self._draw_hair(canvas, P, look)
        # viso
        self._draw_face(canvas, P, look, lv)
        canvas.restore()

    def _draw_hair(self, canvas, P, look):
        c = self.c
        vol = egg(0, -1, 52.5, 58.5, 54)
        lx = look * 5
        if c["hairstyle"] == "bun":
            reg = skia.Path()
            reg.moveTo(54, 6)
            reg.cubicTo(46, 2, 44 + lx, -18, 32 + lx, -27)
            reg.cubicTo(22 + lx, -34, 10 + lx, -33, 4 + lx, -27)
            reg.cubicTo(-6 + lx, -36, -28 + lx, -33, -40 + lx, -20)
            reg.cubicTo(-46, -12, -48, -2, -54, 6)
            reg.lineTo(-70, 6); reg.lineTo(-70, -90); reg.lineTo(70, -90); reg.lineTo(70, 6); reg.close()
            hair = inter(vol, reg)
            hi = inter(tube([(-34, -30), (-22, -44), (-6, -50)], [5, 5, 4]), hair)
            shaded(canvas, hair, [(hair, c["hair_d"], False), (hair, c["hair"], True), (hi, c["hair_hi"], False)], rim=(-3, -3))
            # elastico oro alla base dello chignon
            tie = skia.Path.Oval(skia.Rect.MakeXYWH(-9 + self._bun_o[0] * 0.3, -60, 22, 7))
            canvas.drawPath(tie, _paint(GOLD_D))
        else:
            vol = egg(0, -4, 53, 60, 52)
            reg = skia.Path()
            reg.moveTo(54, -4)
            reg.cubicTo(47, -12, 44 + lx, -24, 34 + lx, -30)
            reg.cubicTo(18 + lx, -34, 0 + lx, -26, -14 + lx, -22)
            reg.cubicTo(-26 + lx, -19, -36, -22, -44, -16)
            reg.cubicTo(-48, -12, -50, -6, -54, -4)
            reg.lineTo(-70, -4); reg.lineTo(-70, -90); reg.lineTo(70, -90); reg.lineTo(70, -4); reg.close()
            hair = inter(vol, reg)
            o = self._bun_o
            tuft = skia.Path()
            tx, ty = o[0] * 0.5, o[1] * 0.4
            tuft.moveTo(-30, -48); tuft.cubicTo(-22, -64 + ty, 4 + tx, -68 + ty, 22 + tx, -60 + ty)
            tuft.cubicTo(14 + tx, -58 + ty, 6, -54, -4, -50); tuft.close()
            hair = union([hair, tuft])
            hi = inter(tube([(-36, -26), (-24, -42), (-8, -50)], [5, 5, 4]), hair)
            shaded(canvas, hair, [(hair, c["hair_d"], False), (hair, c["hair"], True), (hi, c["hair_hi"], False)], rim=(-3, -3))

    def _draw_face(self, canvas, P, look, lv):
        c = self.c
        ink = INK
        browc = c["hair"] if c["hairstyle"] == "bun" else INK
        fx = look * 7; fy = lv * 4
        eo = P["eye_open"] * (1 - 0.94 * P.get("blink", 0))
        eh = P["eye_happy"]
        # guance
        for s in (-1, 1):
            if P["blush"] > 0.02:
                bc = mixc(c["skin"], c["blush"], _clamp(P["blush"]))
                canvas.drawOval(skia.Rect.MakeXYWH(s * 27 + fx * 0.6 - 9, 14, 18, 10), _paint(bc))
        # occhi
        for s in (-1, 1):
            ex, ey = s * 19 + fx * (1.0 + 0.25 * s * look), 1 + fy
            if eh > 0.5:
                k = (eh - 0.5) * 2
                p = skia.Path(); p.moveTo(ex - 9.5, ey + 4); p.quadTo(ex, ey - 8 - 4 * k, ex + 9.5, ey + 4)
                canvas.drawPath(p, _paint(ink, stroke=5.6))
            elif eo < 0.25:
                p = skia.Path(); p.moveTo(ex - 9, ey + 1); p.quadTo(ex, ey + 4.5, ex + 9, ey + 1)
                canvas.drawPath(p, _paint(ink, stroke=5.2))
            else:
                lid = _clamp((0.85 - eo) / 0.6) if eh < 0.05 else 0.0
                if lid > 0:              # palpebre basse (deluso, assonnato): occhio pieno tagliato in alto
                    ry = 11.8 * 0.92; rx = 8.6
                    ly = ey - ry + lid * ry * 1.05
                    ov = skia.Path.Oval(skia.Rect.MakeXYWH(ex - rx, ey - ry, 2 * rx, 2 * ry))
                    sl = 3.0 * lid * s          # palpebra inclinata: angolo esterno piu' basso (aria mite)
                    cut = inter(ov, poly([(ex - 20, ly - sl * 20 / 10), (ex + 20, ly + sl * 20 / 10), (ex + 20, ey + 20), (ex - 20, ey + 20)]))
                    canvas.drawPath(cut, _paint(ink))
                    hw = rx * math.sqrt(max(0.0, 1 - ((ly - ey) / ry) ** 2)) + 2.5
                    canvas.drawLine(ex - hw, ly - sl * hw / 10, ex + hw, ly + sl * hw / 10, _paint(ink, stroke=4.4))
                    ry = 0
                else:
                    ry = 11.8 * eo * (1 - 1.5 * eh); rx = 8.6 * (1 + 0.12 * max(0, eo - 1))
                    canvas.drawOval(skia.Rect.MakeXYWH(ex - rx, ey - ry, 2 * rx, 2 * ry), _paint(ink))
                if ry > 6:
                    canvas.drawCircle(ex + 2.8 + look * 1.0, ey - ry * 0.38, 2.9, _paint(CREMA))
        # sopracciglia
        by = -20 + P["brow_y"] * 1.2 + fy * 0.6
        tl = P["brow_tilt"]
        for s in (-1, 1):
            x_in, x_out = s * 8 + fx, s * 29 + fx
            y_in = by - tl * 8.5 + (1.5 if eh > 0.5 else 0); y_out = by + tl * 4
            p = skia.Path(); p.moveTo(x_in, y_in); p.quadTo((x_in + x_out) / 2, min(y_in, y_out) - 3.5 + tl * 1.5, x_out, y_out)
            canvas.drawPath(p, _paint(browc, stroke=6.2))
        # naso
        p = skia.Path(); p.moveTo(fx * 1.15 - 3, 9); p.quadTo(fx * 1.15, 14, fx * 1.15 + 3, 9)
        canvas.drawPath(p, _paint(c["skin_d"], stroke=3.2))
        # bocca
        sm = P["smile"]; mo = P["mopen"]; mr = P["mround"]
        mx, my = fx * 0.85, 27 + fy * 0.4
        mouth_c = (104, 44, 52)
        if mr > 0.5 and mo > 0.08:
            rx = 8.5 + 2.5 * mo; ry = 6.5 + 10 * mo
            m = skia.Path.Oval(skia.Rect.MakeXYWH(mx - rx, my - ry * 0.6, 2 * rx, 2 * ry))
            canvas.drawPath(m, _paint(mouth_c))
            tg = inter(skia.Path.Oval(skia.Rect.MakeXYWH(mx - rx * 0.8, my + ry * 0.7, rx * 1.6, ry)), m)
            canvas.drawPath(tg, _paint((214, 120, 118)))
        elif mo > 0.08:
            w = 15 + 5 * sm
            cy = my - sm * 3
            m = skia.Path(); m.moveTo(mx - w, cy)
            m.quadTo(mx, cy + 4 * sm, mx + w, cy)
            m.quadTo(mx, cy + 4 * sm + 38 * mo, mx - w, cy); m.close()
            canvas.drawPath(m, _paint(mouth_c))
            tg = inter(skia.Path.Oval(skia.Rect.MakeXYWH(mx - w * 0.55, cy + 4 + 12 * mo, w * 1.1, 14 * mo + 4)), m)
            canvas.drawPath(tg, _paint((214, 120, 118)))
            if mo > 0.45:
              teeth = inter(poly([(mx - w, cy - 4), (mx + w, cy - 4), (mx + w, cy + 2 + 4 * sm), (mx - w, cy + 2 + 4 * sm)]), m)
              canvas.drawPath(teeth, _paint(CREMA))
        else:
            w = 12 + 4 * abs(sm)
            p = skia.Path(); p.moveTo(mx - w, my - sm * 3.5); p.quadTo(mx, my + sm * 13, mx + w, my - sm * 3.5)
            canvas.drawPath(p, _paint(ink, stroke=5.2))

    # mani
    def _hand_path(self, P, J, key, side):
        W = J["W" + key]; d = J["d" + key]
        lat = _mul((d[1], -d[0]), -side)        # verso il pollice
        def H(u, v):                               # u = lungo la mano, v = verso il pollice
            u *= 1.25; v *= 1.25
            return _add(W, _add(_mul(d, u), _mul(lat, v)))
        kind = P["hand" + key]
        parts = []
        if kind in ("open", "spread"):
            palm = skia.Path()
            pts = [H(-4, -9), H(10, -11.5), H(22, -10.5), H(30, -5), H(31, 2), H(26, 8), H(14, 10), H(-4, 9)]
            palm.moveTo(*pts[0])
            palm.cubicTo(*H(2, -11), *H(6, -12), *pts[1])
            palm.cubicTo(*H(16, -12), *H(20, -11.5), *pts[2])
            palm.cubicTo(*H(27, -9), *H(31, -7), *pts[4])
            palm.cubicTo(*H(31, 6), *H(29, 8), *pts[5])
            palm.cubicTo(*H(22, 10), *H(18, 10), *pts[6])
            palm.cubicTo(*H(6, 10.5), *H(0, 10), *pts[7])
            palm.close()
            parts.append(palm)
            if kind == "spread":
                for v, ln in ((-7, 36), (-2, 39), (3, 37)):
                    parts.append(tube([H(18, v), H(ln, v * 1.4)], [6.4, 5.6]))
            parts.append(tube([H(6, 8), H(15, 15), H(21, 16)], [9, 7.6, 6.8]))   # pollice
        elif kind == "fist":
            parts.append(skia.Path.Oval(skia.Rect.MakeXYWH(0, 0, 1, 1)))
            parts[-1] = egg(*H(14, 0), 12.5, 12, 12)
            parts.append(tube([H(6, 9), H(14, 12)], [8.5, 8]))
        elif kind == "point":
            parts.append(egg(*H(13, 0), 12, 11.5, 11.5))
            parts.append(tube([H(18, -4), H(28, -5.5), H(38, -6)], [8.6, 7.8, 7.2]))   # indice
            parts.append(tube([H(6, 8), H(14, 11)], [8.5, 8]))
        hand = union(parts)
        return hand

    def _draw_hands(self, canvas, P, J, sleeves):
        c = self.c
        for side, key in ((-1, "L"), (1, "R")):
            hand = self._hand_path(P, J, key, side)
            hand = diff(hand, sleeves[key])
            shaded(canvas, hand, [(hand, c["skin_d"], False), (hand, c["skin"], True)], rim=(-3, -3))
        n = int(round(P["coin"]))
        if n > 0:                      # monete sulla mano lontana (conta le monete)
            key = "L" if self.facing > 0 else "R"; W = J["W" + key]; d = J["d" + key]
            cx, cy = _add(W, _mul(d, 20))
            cy -= 12
            for i in range(n):
                y = cy - 4 - i * 10
                canvas.drawOval(skia.Rect.MakeXYWH(cx - 22, y - 3, 44, 16), _paint(GOLD_D))
                canvas.drawOval(skia.Rect.MakeXYWH(cx - 22, y - 9, 44, 16), _paint(GOLD))
                if i == n - 1:
                    canvas.drawOval(skia.Rect.MakeXYWH(cx - 12, y - 5, 24, 8), _paint(GOLD_D, stroke=2.2))


# ------------------------------------------------------------------ oggetti di scena (regole dei Reel)
def rain_cloud(canvas, x, y, t, s=1.0):
    """nuvoletta con pioggia sopra un personaggio triste (x, y = centro della nuvola)"""
    canvas.save(); canvas.translate(x, y + 3 * math.sin(t * 2.2) * s); canvas.scale(s, s)
    drop = _paint(SAGE, stroke=6)
    for i in range(5):
        ph = (t * 1.4 + i * 0.37) % 1
        xx = -56 + i * 28; yy = 30 + ph * 110
        canvas.drawLine(xx, yy, xx - 4, yy + 20, drop)
    parts = [skia.Path.Circle(-46, 6, 32), skia.Path.Circle(0, -8, 44), skia.Path.Circle(46, 6, 34),
             tube([(-50, 22), (50, 22)], [36, 36])]
    sil = union(parts)
    shaded(canvas, sil, [(sil, (58, 70, 94), False), (sil, SLATE, True)], rim=(-5, -6))
    canvas.restore()


def sparkles(canvas, x, y, t, s=1.0, n=6, r=150):
    """stelline oro attorno a un personaggio felice"""
    p = _paint(GOLD)
    for i in range(n):
        a = t * 1.6 + i * 2 * math.pi / n
        rr = (r + 16 * math.sin(t * 5 + i)) * s
        px, py = x + rr * math.cos(a), y + 0.6 * rr * math.sin(a)
        L = 15 * s * (0.6 + 0.4 * math.sin(t * 8 + i)); w = L * 0.3
        st = poly([(px, py - L), (px + w, py - w), (px + L, py), (px + w, py + w), (px, py + L), (px - w, py + w), (px - L, py), (px - w, py - w)])
        canvas.drawPath(st, p)


# ------------------------------------------------------------------ utilita' per il Regista
def dotted_background(w, h, step=54, off=20):
    s = skia.Surface(w, h); cv = s.getCanvas(); cv.clear(_col(NAVY))
    pd = _paint((44, 56, 84))
    for yy in range(off, h, step):
        for xx in range(off, w, step):
            cv.drawCircle(xx, yy, 2, pd)
    return s.makeImageSnapshot()


def skia_to_pil(surface):
    """converte una skia.Surface in PIL.Image RGBA (per comporre con i Reel fatti in PIL)"""
    from PIL import Image
    arr = surface.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return Image.fromarray(arr, "RGBA")


def characters_layer(w, h, draws):
    """disegna una lista di (character, x, ground_y, scale, t) su un layer trasparente e lo
    restituisce come PIL RGBA, pronto per Image.alpha_composite sul fotogramma PIL"""
    s = skia.Surface(w, h); cv = s.getCanvas(); cv.clear(skia.ColorTRANSPARENT)
    for ch, x, gy, sc, t in draws:
        ch.draw(cv, x, gy, sc, t)
    return skia_to_pil(s)
