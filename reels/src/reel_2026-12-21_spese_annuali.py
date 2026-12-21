# Reel "Metodo Zen #11 · Le spese annuali: Elenca, Dividi, Sposta" (21/12/2026, esce il 23/12) - rig v3.2 (omino_rig.py).
# Calendario dello Stratega 20/12, direttiva 1: #11 "Il fondo spese annuali" come intervista doppia Marco ("pago quando
# arriva") contro Sara ("un po' al mese"), 3 domande uguali come passi (Osservatore 19/12, approvata).
# Osservatore 21/12: scritta del primo fotogramma "Imprevisti? No: arrivano ogni anno." (CREAM, "ogni anno" in GOLD)
# e regalo PDF da compilare (tabella delle spese annuali).
# Nessun dato o norma da verificare: il metodo e' un calcolo personale (totale diviso 12). Unico numero a schermo: 12.
# Esempi di spese annuali senza importi: assicurazione, bollo auto, regali, abbonamenti.
# Uso: python3 reel_2026-12-21_spese_annuali.py OUT.mp4
#      python3 reel_2026-12-21_spese_annuali.py --snap CARTELLA 0.5,5.0,...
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
MX, SX = 290, 745
omino_rig.JUMP_HEIGHT = 70

# Intervista doppia: la stessa domanda a Marco (paga quando arriva) e a Sara (un po' al mese).
# Marco e' gia' dentro il problema dal fotogramma 0: le spese dell'anno gli piovono addosso.
marco = Character(MARCO, facing=1, timeline=[
    (0, "sad", 0), (B1[0], "think"),
    (SC[1], "think", 0), (SC[1] + B1[1], "surprised"),
    (SC[2], "explain", 0), (SC[2] + B1[2], "think"),
    (SC[3], "idle", 0), (SC[3] + 0.3, "surprised"), (SC[3] + B1[3], "sad"),
    (SC[4], "explain", 0), (SC[4] + B1[4], "surprised"),
    (SC[5], "sad", 0),
    (SC[6], "pleased", 0),
    (SC[7], "pleased", 0)])
sara = Character(SARA, facing=-1, timeline=[
    (0, "idle", 0), (B1[0], "explain"),
    (SC[1], "idle", 0), (SC[1] + B1[1], "point"),
    (SC[2], "idle", 0), (SC[2] + B1[2], "count_coins"),
    (SC[3], "explain", 0), (SC[3] + B1[3], "point_up"),
    (SC[4], "idle", 0), (SC[4] + B1[4], "press_button"),
    (SC[5], "idle", 0), (SC[5] + 0.3, "happy_jump"), (SC[5] + 0.3 + 1.2, "happy"),
    (SC[6], "point_up", 0),
    (SC[7], "explain", 0)])

SUBS = [(SC[0], SC[0] + BEAT, "Imprevisti? No, arrivano ogni anno."),
        (SC[0] + BEAT, SC[1], "Le spese annuali si dividono per 12."),
        (SC[1], SC[1] + BEAT, "Uno: quali spese arrivano ogni anno?"),
        (SC[1] + BEAT, SC[2], "Sara ha la lista. La tre è decisiva."),
        (SC[2], SC[2] + BEAT, "Due: quanto metti via al mese?"),
        (SC[2] + BEAT, SC[3], "Sara divide il totale per 12."),
        (SC[3], SC[4], "Ma attenzione: se resta sul conto, la spendi."),
        (SC[4], SC[4] + BEAT, "Tre: dove la tieni?"),
        (SC[4] + BEAT, SC[5], "Su un conto a parte, in automatico."),
        (SC[5], SC[6], "Arriva la spesa e Sara è serena."),
        (SC[6], SC[7], "Segui: un metodo nuovo ogni giorno."),
        (SC[7], SC[8], "Commenta ZEN con le spese annuali: ti calcolo la quota.")]
if VOCE: SUBS = [tuple(x) for x in _v["subs"]]
for a, b, s in SUBS: assert b - a >= 1.5, s
SPOKEN = {"Le spese annuali si dividono per 12.": "Le spese annuali si dividono per dodici.",
          "Sara divide il totale per 12.": "Sara divide il totale per dodici.",
          "Commenta ZEN con le spese annuali: ti calcolo la quota.": "Commenta zen con le spese annuali: ti calcolo la quota."}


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
def chip(cv, x, y, s, col, fg, k=1.0, size=30, ring=0.0):
    if k <= 0.02: return
    f = font("Inter-SemiBold.otf", size); w = f.measureText(s) + 44
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    if ring > 0: rrect(cv, 0, 0, (w + 26) * ring, 78 * ring, 39 * ring, GOLD, stroke=6)
    rrect(cv, 0, 0, w, 56, 28, col); text(cv, s, 0, 0, size, fg, "Inter-SemiBold.otf")
    cv.restore()


SPESE = ["Assicurazione", "Bollo auto", "Regali", "Abbonamenti"]   # esempi di spese che tornano ogni anno (nessun importo)
MESI = "GFMAMGLASOND"


def gancio_bis(cv, y, size, a, b, ca, cb):
    """una riga con due colori: a in ca, b in cb (es. 'arrivano ' CREAM + 'ogni anno.' GOLD)"""
    f = font("InterDisplay-Bold.otf", size); wa = f.measureText(a); wb = f.measureText(b)
    x0 = W / 2 - (wa + wb) / 2
    cv.drawString(a, x0, y + size * 0.36, f, _paint(ca)); cv.drawString(b, x0 + wa, y + size * 0.36, f, _paint(cb))


def pioggia_spese(cv, tl):
    """le spese dell'anno cadono addosso a Marco (leggibili gia' a 0,5 s)"""
    pos = [(240, 540), (560, 510), (850, 560), (420, 640)]
    for i, (s, (x, y)) in enumerate(zip(SPESE, pos)):
        k = max(0.7, pop(tl - 0.12 * i, 0.3)) if tl < 3 else 1.0
        dy = -60 * (1 - _ease_out(_clamp((tl - 0.12 * i) / 0.35)))
        chip(cv, x, y + dy, s, CREMA, NAVY, k=k, size=36)
        text(cv, "!", x + font("Inter-SemiBold.otf", 36).measureText(s) / 2 + 44 * k, y + dy - 18, 40 * k, RED)


def mesi(cv, cx, cy, fill, cell=62, gap=10, cols=12, label=True, vuota=PANEL, piena=GOLD):
    """12 caselle dei mesi; fill = quante sono gia' riempite d'oro (0-12, anche frazionario)"""
    rows = 12 // cols; tw = cols * cell + (cols - 1) * gap
    for i in range(12):
        r, c = divmod(i, cols)
        x = cx - tw / 2 + c * (cell + gap) + cell / 2; y = cy + (r - (rows - 1) / 2) * (cell + gap)
        f = _clamp(fill - i)
        rrect(cv, x, y, cell, cell, 12, vuota); rrect(cv, x, y, cell, cell, 12, SAGE, stroke=3)
        if f > 0: rrect(cv, x, y + cell / 2 * (1 - f), cell - 10, (cell - 10) * f, 9, piena)
        if label: text(cv, MESI[i], x, y, cell * 0.42, NAVY if f > 0.5 else CREMA, "Inter-SemiBold.otf")


def nuvoletta(cv, x, y, righe, k, col=PANEL, fg=CREMA, w=430, size=32):
    """risposta dell'intervista sopra il personaggio, con la punta verso il basso"""
    if k <= 0.02: return
    h = 40 + 46 * len(righe)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    p = skia.Path(); p.moveTo(-22, h / 2 - 2); p.lineTo(0, h / 2 + 30); p.lineTo(22, h / 2 - 2); p.close()
    cv.drawPath(p, _paint(col)); rrect(cv, 0, 0, w, h, 30, col)
    for i, r in enumerate(righe):
        text(cv, r, 0, -h / 2 + 43 + 46 * i, size, fg, "Inter-SemiBold.otf")
    cv.restore()


def lista(cv, x, y, k, tl):
    """la lista di Sara: le spese dell'anno, ognuna con la sua spunta"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 8, 10, 400, 236, 24, INK); rrect(cv, 0, 0, 400, 236, 24, CREMA)
    spaced(cv, "SPESE DELL'ANNO", 0, -88, 22, SAGE_D, 0.15, "InterDisplay-Bold.otf")
    for i, s in enumerate(SPESE):
        yy = -42 + 44 * i
        text(cv, s, -140, yy, 30, NAVY, "Inter-SemiBold.otf", align="l")
        c = _clamp((tl - 0.3 - 0.25 * i) / 0.25)
        if c > 0: check(cv, -165, yy, 20 * c, SAGE_D)
    cv.restore()


def conto(cv, x, y, s, k, col=PANEL, fg=CREMA, w=420, h=86, ring=None):
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rrect(cv, 0, 0, w, h, 26, col)
    if ring: rrect(cv, 0, 0, w, h, 26, ring, stroke=4)
    text(cv, s, 0, 0, 32, fg)
    cv.restore()


def moneta(cv, x, y, r=26):
    cv.drawCircle(x, y, r, _paint(GOLD)); cv.drawCircle(x, y, r * 0.62, _paint(GOLD_D))


def frame(cv, t, bg):
    cv.drawImage(bg, 0, 0)
    sc = max(i for i in range(8) if t >= SC[i]); tl = t - SC[sc]
    spaced(cv, "METODO ZEN #11 · SPESE ANNUALI", W / 2, 130, 22, GOLD, 0.22, "Inter-SemiBold.otf")
    if sc == 0:                                    # gancio dentro la scena: le spese dell'anno piovono su Marco
        a = _ease_out(_clamp(tl / 0.3)) * (1 + impact(tl - 0.3, 0.06, rise=0.06, decay=7, freq=12))
        a = max(a, 0.6)                            # leggibile gia' al primo fotogramma
        if tl < B1[sc]:
            text(cv, "Imprevisti? No,", W / 2, 260, max(1, 96 * a), CREMA)
            gancio_bis(cv, 370, max(1, 88 * a), "arrivano ", "ogni anno.", CREMA, GOLD)
            pioggia_spese(cv, tl)
        else:                                      # risposta subito, netta (Gianni 16/12)
            b = pop(tl - B1[sc], 0.3)
            text(cv, "Le spese annuali?", W / 2, 205, 34, SAGE, "Inter-SemiBold.otf")
            text(cv, "Dividile per 12.", W / 2, 310, max(1, 100 * b), GOLD)
            text(cv, "Un po' ogni mese.", W / 2, 415, max(1, 66 * b), CREMA)
            mesi(cv, W / 2, 560, 12 * _clamp((tl - B1[sc] - 0.2) / 1.2))
        figs(cv, t)
        if tl < B1[sc] + 0.6: cloud_over(cv, marco, MX, t, 0)
    elif sc == 1:                                  # domanda 1 = passo 1, ELENCA
        step_head(cv, 1, "ELENCA", "quali spese arrivano ogni anno?", tl, label="DOMANDA ")
        nuvoletta(cv, MX, 600, ["Boh… le scopro", "quando arrivano."], pop(tl - 0.3, 0.3), w=420)
        if tl > B1[sc]:
            lista(cv, SX, 590, pop(tl - B1[sc], 0.3), tl - B1[sc])
        figs(cv, t)
    elif sc == 2:                                  # domanda 2 = passo 2, DIVIDI
        step_head(cv, 2, "DIVIDI", "quanto metti via al mese?", tl, label="DOMANDA ")
        nuvoletta(cv, MX, 600, ["Quello che", "avanza…"], pop(tl - 0.3, 0.3), w=380)
        if tl > B1[sc]:
            k = pop(tl - B1[sc], 0.3)
            cv.save(); cv.translate(SX, 590); cv.scale(k, k)
            rrect(cv, 8, 10, 400, 236, 24, INK); rrect(cv, 0, 0, 400, 236, 24, GOLD)
            text(cv, "Totale ÷ 12", 0, -72, 48, NAVY)
            mesi(cv, 0, 40, 12 * _clamp((tl - B1[sc] - 0.3) / 1.0), cell=50, gap=8, cols=6, label=False, vuota=CREMA, piena=NAVY)
            cv.restore()
        figs(cv, t)
    elif sc == 3:                                  # rilancio: se la quota resta sul conto, si spende
        spaced(cv, "MA ATTENZIONE…", W / 2, 200, 34, RED, 0.25, "InterDisplay-Bold.otf")
        k = pop(tl, 0.35)
        text(cv, "Se resta sul conto,", W / 2, 300, 80 * k, CREMA)
        text(cv, "la spendi.", W / 2, 400, 92 * k, GOLD)
        conto(cv, W / 2, 560, "CONTO DI TUTTI I GIORNI", pop(tl - 0.3, 0.3), w=600, ring=SAGE)
        for i, s in enumerate(["cena", "shopping", "app"]):   # la quota se ne va in piccole spese
            c = _clamp((tl - 0.7 - 0.3 * i) / 0.4)
            if c > 0:
                x = W / 2 - 90 + 190 * i
                chip(cv, x, 560 + 110 * _ease_out(c), s, RED, CREMA, k=c, size=28)
        figs(cv, t)
        if tl > 0.3: cloud_over(cv, marco, MX, t, SC[3] + 0.3)
    elif sc == 4:                                  # domanda 3 = passo 3, SPOSTA (chiude il ciclo aperto)
        step_head(cv, 3, "SPOSTA", "dove la tieni?", tl, label="DOMANDA ")
        nuvoletta(cv, MX, 590, ["Sul conto di", "tutti i giorni."], pop(tl - 0.3, 0.3), w=400)
        if tl > B1[sc]:
            u = tl - B1[sc]
            conto(cv, SX, 500, "STIPENDIO", pop(u, 0.3), w=330, h=70, ring=SAGE)
            conto(cv, SX, 690, "CONTO A PARTE", pop(u - 0.2, 0.3), col=GOLD, fg=NAVY, w=360, h=78)
            m = _clamp((u - 0.5) % 1.0 / 0.8)
            if u > 0.5: moneta(cv, SX - 120, 545 + 100 * _smooth(m))
            chip(cv, SX + 40, 595, "in automatico", SAGE, NAVY, k=pop(u - 0.4, 0.3), size=28)
        figs(cv, t)
    elif sc == 5:                                  # risultato con emozione (esulta Sara, che usa il metodo)
        a = pop(tl)
        text(cv, "Arriva la spesa:", W / 2, 300, 80 * a, CREMA)
        text(cv, "Sara è serena.", W / 2, 400, 96 * a, GOLD)
        k = pop(tl - 0.3, 0.3)
        conto(cv, W / 2, 545, "Assicurazione", k, col=CREMA, fg=NAVY, w=420, h=78)
        if tl > 0.7: check(cv, W / 2 + 170, 545, 26 * pop(tl - 0.7, 0.2), SAGE_D)
        if tl > 0.9: sparks_over(cv, sara, SX, t)
        figs(cv, t)
        cloud_over(cv, marco, MX, t, SC[5])
    elif sc == 6:                                  # motivo per seguire
        a = pop(tl)
        spaced(cv, "SEGUI ZENITH", W / 2, 215, 32, SAGE, 0.3)
        text(cv, "Ogni giorno", W / 2, 320, 84 * a, CREMA)
        text(cv, "un metodo nuovo.", W / 2, 420, 80 * a, GOLD)
        if tl > 0.4: chip(cv, W / 2, 560, "spese · stipendio · conto · AI", SAGE, NAVY, k=pop(tl - 0.4, 0.3), size=30)
        figs(cv, t)
    else:                                          # CTA personale (uguale alla riga 2 della didascalia)
        a = pop(tl)
        text(cv, "Commenta ZEN", W / 2, 220, 90 * a, GOLD)
        rrect(cv, W / 2, 385, 920, 140, 50, GOLD, stroke=5)
        text(cv, "con le spese annuali:", W / 2, 357, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "ti calcolo la quota. E la tabella!", W / 2, 413, 34, CREMA, "Inter-SemiBold.otf")
        text(cv, "Salvalo per il prossimo rinnovo", W / 2, 540, 32, GREY, "Inter-SemiBold.otf")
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
