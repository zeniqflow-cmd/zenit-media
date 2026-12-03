import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-12-04_etf_italia_banche"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im)
    fs = 24
    while d.textlength(t, font=f("Inter-Regular.otf", fs)) > 920: fs -= 1
    d.text((80, H - 150), t, font=f("Inter-Regular.otf", fs), fill=(150, 160, 180) if dark else (140, 140, 140))
    return im

def it(x, dec=0):
    s = f"{x:,.{dec}f}".replace("-", "−")
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

# --- Numeri (ricalcolati qui)
# Pesi nel FTSE MIB al 02/12/2026 (Tradingsuite, composizione del 2/12/2026)
BANCHE = [("UniCredit", 10.88), ("Intesa Sanpaolo", 10.16), ("Monte dei Paschi", 2.89), ("BPER", 2.65),
          ("Banco BPM", 1.98), ("Mediobanca", 1.67), ("Banca Mediolanum", 1.42), ("FinecoBank", 1.31),
          ("Banca Generali", 0.66)]   # Banca Generali nel FTSE MIB dal 13/11/2026 (Teleborsa 11/11)
TOT = sum(p for _, p in BANCHE)
assert round(TOT, 2) == 33.62 and len(BANCHE) == 9
TOP2 = BANCHE[0][1] + BANCHE[1][1]
assert round(TOP2, 2) == 21.04
CAP = 1000
in_banca = TOT / 100 * CAP
assert round(in_banca) == 336
# Milano Finanza 24/04/2026: banche 36,74% a fine marzo 2026, 40,78% a fine 2025
MARZO, FINE25 = 36.74, 40.78
EQ = 100 / 40   # peso se i 40 titoli fossero in parti uguali
assert EQ == 2.5
# Scenari ipotetici: banche giù del X%, resto dell'indice fermo
SCEN = {x: TOT / 100 * x / 100 * CAP for x in (10, 20, 30)}
assert round(SCEN[10]) == 34 and round(SCEN[20]) == 67 and round(SCEN[30]) == 101
# 3/12/2026 (Teleborsa 18:01): FTSE MIB -0,66% a 50.094; UniCredit -2,48%, Banca Generali -2,98%; spread 100 (+2)
MIB, VAR = 50094, -0.66
assert abs(MIB / (1 + VAR / 100) - 50428.15) < 5   # coerente con la chiusura del 2/12 (50.428,15)
print(round(TOT, 2), round(in_banca, 1), round(TOP2, 2), {k: round(v, 1) for k, v in SCEN.items()})

N = 8
s = []
# 1 — gancio
s.append(src(slide_hook("ETF FTSE MIB · cosa compri davvero",
    "Hai comprato l'Italia con un ETF? Circa 1 euro su 3 è in banca.",
    f"Su {it(CAP)} €, circa {it(in_banca)} € in 9 banche.\nSecondo te è diversificato?\nA) sì   B) no", 0, N),
    "Fonte: pesi FTSE MIB al 02/12/2026 (Tradingsuite), somma nostra.", True))
d0 = ImageDraw.Draw(s[0]); d0.rectangle([600, H - 205, W - 60, H - 155], fill=NAVY)
d0.text((W - 80, H - 235), "Scorri  →", font=BB, fill=GOLD, anchor="ra")

# 2 — pesato per capitalizzazione
s.append(src(slide("Come è fatto l'indice",
    "40 titoli, ma non in parti uguali",
    f"Il FTSE MIB pesa ogni società per quanto vale in borsa (capitalizzazione). In parti uguali ognuna peserebbe il {it(EQ,1)}%. Invece le prime due, UniCredit e Intesa Sanpaolo, pesano insieme circa il {it(TOP2,0)}%.",
    1, N, box=f"Su {it(CAP)} € nel tuo ETF:\n2 banche → circa {it(TOP2/100*CAP)} €\nin parti uguali → {it(2*EQ/100*CAP)} €"),
    "Fonte: pesi al 02/12/2026 (Tradingsuite). Esempio didattico."))

# 3 — tabella banche
im = slide("Le 9 banche dell'indice",
    f"Insieme: circa il {it(TOT,1)}%",
    "Pesi nel FTSE MIB al 2/12/2026:", 2, N)
d = ImageDraw.Draw(im)
y = 520; rowh = 48
d.rounded_rectangle([80, y, W - 80, y + len(BANCHE) * rowh + 50 + rowh], radius=28, fill=NAVY)
yy = y + 25
for nome, p in BANCHE:
    d.text((130, yy), nome, font=f("Inter-Medium.otf", 34), fill=CREAM)
    d.text((W - 130, yy), f"{it(p,2)}%", font=f("Inter-Medium.otf", 34), fill=CREAM, anchor="ra")
    yy += rowh
d.text((130, yy), "Totale", font=f("Inter-SemiBold.otf", 38), fill=GOLD)
d.text((W - 130, yy), f"{it(TOT,2)}%", font=f("Inter-SemiBold.otf", 38), fill=GOLD, anchor="ra")
yy += rowh + 60
block(d, 80, yy, f"Era il {it(MARZO,2)}% a fine marzo 2026, il {it(FINE25,2)}% a fine 2025.", S, NAVY, 920)
s.append(src(im, "Fonti: Tradingsuite (2/12/2026, somma nostra); Milano Finanza 24/04/2026."))

# 4 — concetto
s.append(src(slide("Il concetto: rischio di concentrazione",
    "40 titoli non sono 40 rischi diversi",
    "Le banche guadagnano e perdono per le stesse ragioni: tassi d'interesse, spread sui BTP, salute dell'economia italiana. Per questo tendono a muoversi insieme. La diversificazione conta per quanti rischi diversi hai, non per quanti nomi.",
    3, N),
    "Esempio didattico."))

# 5 — 3/12
s.append(src(slide("Un esempio vero: il 3/12",
    f"FTSE MIB −0,66%, Milano ultima in Europa",
    "Secondo Teleborsa a pesare sono stati il tonfo di Stellantis e il calo delle banche.",
    4, N, box=f"FTSE MIB  {it(MIB)} punti  (−0,66%)\nUniCredit  −2,48%\nBanca Generali  −2,98%\nSpread BTP-Bund  100 punti (+2)"),
    "Fonte: Teleborsa, 03/12/2026 ore 18:01."))

# 6 — scenari in euro
box = (f"Su {it(CAP)} € nel tuo ETF:\n"
       f"banche −10% → circa −{it(SCEN[10])} €\n"
       f"banche −20% → circa −{it(SCEN[20])} €\n"
       f"banche −30% → circa −{it(SCEN[30])} €")
s.append(src(slide("Tradotto in euro",
    "Se le banche scendono, quanto perdi?",
    f"Esempio ipotetico: le banche scendono e il resto dell'indice resta fermo. Con un peso del {it(TOT,1)}%, ogni 10% di calo delle banche toglie circa il {it(TOT/10,1)}% al tuo ETF.",
    5, N, box=box),
    "Nostro calcolo sui pesi al 2/12/2026. Esempio ipotetico, non una previsione."))

# 7 — domande
s.append(src(slide("Prima di aggiungere altro",
    "5 domande da farti",
    "1. Nella scheda del tuo ETF, quanto pesano le banche?\n2. Hai anche BTP? Banche e titoli di Stato italiani spesso soffrono insieme.\n3. Stipendio, casa e mutuo sono in Italia?\n4. Quanta parte dei tuoi risparmi dipende dall'Italia?\n5. È una scelta voluta o è capitato?",
    6, N),
    "Esempio didattico. Non è consulenza finanziaria."))

# 8 — CTA
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Un ETF non è diversificato perché ha 40 titoli: lo è se ha rischi diversi.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"La radiografia del tuo ETF in 5 minuti\" (PDF), con i pesi e gli scenari in euro.", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
