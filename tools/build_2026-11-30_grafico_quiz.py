import sys, os, csv, math
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-11-30_grafico_quiz"
DATA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "risorse", "sp500_shiller_mensile.csv")  # github.com/datasets/s-and-p-500 (dati Shiller), scaricato il 30/11/2026

def src(im, t, dark=False):
    d = ImageDraw.Draw(im)
    fs = 24
    while d.textlength(t, font=f("Inter-Regular.otf", fs)) > 920: fs -= 1
    d.text((80, H - 150), t, font=f("Inter-Regular.otf", fs), fill=(150, 160, 180) if dark else (140, 140, 140))
    return im

def it(x, dec=0):
    s = f"{x:,.{dec}f}".replace("-", "−")
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

# --- Indice reale: S&P 500, media mensile dei prezzi (Shiller), gen 2000 - dic 2019
d = {r["Date"][:7]: float(r["SP500"]) for r in csv.DictReader(open(DATA))}
ks = sorted(k for k in d if "2000-01" <= k <= "2019-12")
p = np.array([d[k] for k in ks]); assert len(p) == 240
real = 100 * p / p[0]
lr = np.diff(np.log(p)); mu, sd = lr.mean(), lr.std(ddof=1)
dd1 = d["2003-02"] / d["2000-08"] - 1; dd2 = d["2009-03"] / d["2007-10"] - 1
pac = sum(100 / v for v in p) * p[-1]
print(f"fine {real[-1]:.1f}  mu {mu*100:.3f}%  sd {sd*100:.2f}%  dd {dd1*100:.1f}% {dd2*100:.1f}%  PAC {pac:.0f}")
assert round(real[-1]) == 223 and round(dd1 * 100) == -44 and round(dd2 * 100) == -51 and 54000 < pac < 54500

# --- 3 passeggiate casuali con seme fisso, stessa media e oscillazione mensile della borsa vera
def walk(seed):
    g = np.random.default_rng(seed)
    return 100 * np.exp(np.concatenate([[0], np.cumsum(g.normal(0.00335, 0.037, 239))]))
series = {"A": walk(5), "B": walk(13), "C": real, "D": walk(7)}
for k, v in series.items(): print(k, round(v[-1]), round(v.min()), round(v.max()))

def chart(d, box, y, letter, color=NAVY, marks=None, small=False):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=24, fill=WHITE)
    px0, py0, px1, py1 = x0 + 30, y0 + (62 if small else 90), x1 - 30, y1 - (75 if marks else 30)
    for k in range(1, 4):
        yy = py0 + (py1 - py0) * k / 4; d.line([px0, yy, px1, yy], fill=(232, 228, 218), width=2)
    lo, hi = y.min(), y.max(); pad = (hi - lo) * 0.08; lo -= pad; hi += pad
    pts = [(px0 + (px1 - px0) * i / (len(y) - 1), py1 - (py1 - py0) * (v - lo) / (hi - lo)) for i, v in enumerate(y)]
    d.line(pts, fill=color, width=3 if small else 5, joint="curve")
    fl = f("InterDisplay-Bold.otf", 44 if small else 64)
    d.text((px0, y0 + 12), letter, font=fl, fill=GOLD)
    if marks:
        for i, lab in marks:
            x, yy = pts[i]; d.ellipse([x - 9, yy - 9, x + 9, yy + 9], fill=RED)
            d.text((x, yy + 22), lab, font=f("Inter-SemiBold.otf", 30), fill=RED, anchor="ma")
    return pts

N = 8
s = []
# 1 · gancio con i 4 grafici in piccolo
im, dd, fg = frame(0, N, True)
dd.text((80, 150), "QUIZ · BORSA VERA O FINTA?", font=KICK, fill=GOLD)
y = block(dd, 80, 205, "Uno solo di questi grafici è la borsa vera.", f("InterDisplay-Bold.otf", 80), CREAM, 920, 1.1); y += 20
y = block(dd, 80, y, "Gli altri 3 li ha inventati il computer. Indovina prima di scorrere.", B, (200, 208, 220), 920); y += 30
cw, ch, gap = 450, 270, 20
for n, k in enumerate("ABCD"):
    cx = 80 + (n % 2) * (cw + gap); cy = y + (n // 2) * (ch + gap)
    chart(dd, (cx, cy, cx + cw, cy + ch), series[k], k, small=True)
dd.text((W - 80, H - 175), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(src(im, "240 mesi (20 anni) per ogni grafico. Esempio didattico.", True))

def two(i, label, title, ka, kb, foot):
    im, d, fg = frame(i, N)
    d.text((80, 150), label.upper(), font=KICK, fill=SAGE)
    yy = block(d, 80, 200, title, T, NAVY, 920, 1.12) + 30
    for k in (ka, kb):
        chart(d, (80, yy, W - 80, yy + 400), series[k], k); yy += 425
    return src(im, foot)

s.append(two(1, "Guarda bene", "Grafico A e grafico B", "A", "B", "Ogni grafico: 240 mesi, partenza = 100. Nessuna scala, come nel quiz di Shiller."))
s.append(two(2, "Ultimi due", "Grafico C e grafico D", "C", "D", "Hai deciso? Scrivi la lettera nei commenti prima di scorrere."))

s.append(src(slide("Come li ho inventati",
    "Tre grafici fatti solo di caso",
    f"Ogni mese il computer estrae un rendimento a caso: in media +{it(mu*100, 2)}%, con oscillazioni tipiche di ±{it(sd*100, 1)}%. Sono i valori della borsa americana dal 2000 al 2019. Niente notizie, crisi o mode: solo dadi.",
    3, N, box="Rendimento del mese =\nmedia + estrazione a caso.\nRialzi e crolli nascono da soli."),
    "Simulazione in Python con seme fisso (5, 13, 7): chiunque può rifarla."))

im, d, fg = frame(4, N)
d.text((80, 150), "SOLUZIONE", font=KICK, fill=SAGE)
yy = block(d, 80, 200, "Era il C: l'S&P 500 dal 2000 al 2019", T, NAVY, 920, 1.12) + 30
chart(d, (80, yy, W - 80, yy + 470), real, "C",
      marks=[(ks.index("2003-02"), f"{it(dd1*100)}%"), (ks.index("2009-03"), f"{it(dd2*100)}%")])
yy += 500
block(d, 80, yy, f"Due crolli veri, dalla bolla internet e dalla crisi del 2008. Alla fine 100 era diventato {it(real[-1])}.", B, NAVY, 920)
s.append(src(im, "Fonte: dati di R. Shiller (S&P 500, media mensile, senza dividendi), via GitHub datasets."))

s.append(src(slide("Perché è così difficile",
    "Il caso crea finte tendenze",
    "A Yale Shiller fa lo stesso gioco: anche le passeggiate casuali hanno rialzi e crolli. È la forma debole dell'efficienza (Harry Roberts, 1967): i prezzi passati dicono pochissimo su quelli futuri.",
    5, N, box="Se il finto sembra vero, le figure\nnel grafico non bastano a prevedere."),
    "Fonte: R. Shiller, Yale ECON 252 (2008), lezione 6 sui mercati efficienti."))

s.append(src(slide("Allora come si investe?",
    "Senza indovinare: un po' ogni mese",
    "Il PAC non prova a prevedere: compra a rate, anche nei crolli. Esempio storico sullo stesso grafico C, da gennaio 2000 a dicembre 2019:",
    6, N, box=f"100 $ al mese per 240 mesi\nVersati: 24.000 $\nValore finale: circa {it(round(pac, -2))} $\nNonostante il {it(dd1*100)}% e il {it(dd2*100)}%."),
    "Solo prezzo: senza dividendi, cambio, costi e tasse. Il passato non garantisce il futuro."))

im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "La borsa non si indovina. Si attraversa.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"Le 5 trappole dei grafici di borsa\" (PDF), con la soluzione del quiz spiegata.", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
