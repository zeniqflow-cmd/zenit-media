"""Disegni condivisi dal Reel e dall'Approfondimento #13 (tasso fisso, variabile, variabile con tetto), 23/12/2026.
Le curve sono schemi senza unita' di misura: stessa strada del mercato per tutti, cambia solo come reagisce la rata.
- fisso: linea piatta, all'inizio di solito piu' in alto del variabile
- variabile: segue il mercato, senza limite
- tetto: segue il mercato poco piu' in alto (la protezione costa) e si ferma al massimo del contratto
Fonte dei tre comportamenti: Banca d'Italia, L'economia per tutti, "Mutui: non solo tasso fisso o variabile"."""
import math, os
import skia
from omino_rig import NAVY, CREMA, GOLD, SAGE, _paint, _clamp

RED = (184, 104, 90); GREY = (150, 160, 180); PANEL = (24, 33, 54)
FISSO, TETTO = 0.50, 0.66
COL = {"fisso": SAGE, "variabile": RED, "tetto": GOLD}


def mercato(u):
    """strada del mercato (0-1): scende un poco, sale forte, poi rientra"""
    return 0.30 - 0.10 * math.exp(-((u - 0.2) / 0.13) ** 2) + 0.62 * math.exp(-((u - 0.66) / 0.16) ** 2)


def valore(tipo, u):
    if tipo == "fisso": return FISSO
    if tipo == "variabile": return mercato(u)
    return min(mercato(u) + 0.07, TETTO)


def _tratto(col, w, dash=None):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*col),
                   StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    if dash: p.setPathEffect(skia.DashPathEffect.Make(dash, 0))
    return p


def pannello(cv, text, x, y, w, h, k, linee, u, tetto=False, size=28, spessore=9):
    """riquadro con le linee della rata nel tempo. linee = tipi da disegnare, u = quanto e' avanzato il tempo (0-1).
    text = funzione di testo di chi chiama (Reel o YouTube), stessa firma."""
    if k <= 0.02: return
    u = _clamp(u)
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 28, 28)
    cv.drawRRect(rr, _paint(PANEL)); cv.drawRRect(rr, _tratto((70, 84, 116), 3))
    x0, x1, yb, yt = -w / 2 + 44, w / 2 - 44, h / 2 - 30 - size, -h / 2 + 30
    cv.drawLine(x0, yb, x1, yb, _tratto(GREY, 3))
    text(cv, "rata", x0, -h / 2 + 12 + size * 0.7, size, GREY, "Inter-SemiBold.otf", align="l")
    text(cv, "anni", x1 - size * 2.1, yb + size * 0.85, size, GREY, "Inter-SemiBold.otf", align="l")
    Y = lambda v: yb - v * (yb - yt)
    if tetto: cv.drawLine(x0, Y(TETTO) - spessore, x1, Y(TETTO) - spessore, _tratto(CREMA, 4, [16, 12]))
    for tipo in linee:
        p = skia.Path(); n = 90
        for i in range(n + 1):
            v = i / n * max(u, 0.02); px = x0 + v * (x1 - x0)
            (p.moveTo if i == 0 else p.lineTo)(px, Y(valore(tipo, v)))
        cv.drawPath(p, _tratto(COL[tipo], spessore))
        cv.drawCircle(x0 + max(u, 0.02) * (x1 - x0), Y(valore(tipo, max(u, 0.02))), spessore * 1.5, _paint(COL[tipo]))
    cv.restore()


def casa(cv, x, y, s, k=1.0):
    """casetta (base in y)"""
    if k <= 0.02: return
    cv.save(); cv.translate(x, y); cv.scale(s * k, s * k)
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-62, -100, 124, 100), 8, 8), _paint(CREMA))
    p = skia.Path(); p.moveTo(-88, -92); p.lineTo(0, -168); p.lineTo(88, -92); p.close(); cv.drawPath(p, _paint(GOLD))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-20, -58, 40, 58), 6, 6), _paint(NAVY))
    cv.restore()


def euribor():
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "risorse", "euribor_3m_mensile_bce.csv")
    r = [x.strip().split(",") for x in open(f).readlines()[1:]]
    return [(int(a[:4]) + (int(a[5:]) - 0.5) / 12, float(b)) for a, b in r]
