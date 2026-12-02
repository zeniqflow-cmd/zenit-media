import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-12-02_rendimento_investitore"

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
# Morningstar, Mind the Gap 2026 (PDF, agosto 2026), 10 anni al 31/12/2025, Usa
FONDO, INV = 9.9, 8.7
gap = round(FONDO - INV, 1); quota = gap / FONDO
assert gap == 1.2 and round(quota * 100) == 12
v_f = 10000 * (1 + FONDO / 100) ** 10; v_i = 10000 * (1 + INV / 100) ** 10
assert round(v_f, -2) == 25700 and round(v_i, -2) == 23000 and round(v_f - v_i, -2) == 2700
CAT = {"Azionari Usa": -0.4, "Bilanciati": -0.7, "Fondi comuni": -1.2, "Settoriali": -1.2, "ETF": -1.6}
# Esempio ipotetico: anno 1 +30%, anno 2 −20%
fondo_2a = 1.30 * 0.80; twr = fondo_2a ** 0.5 - 1
assert round(fondo_2a, 2) == 1.04 and round(twr * 100, 1) == 2.0
fine1 = 1000 * 1.30; dentro = fine1 + 9000; fine = dentro * 0.80
assert fine1 == 1300 and dentro == 10300 and round(fine) == 8240
versati = 10000; perdita = versati - fine
assert round(perdita) == 1760
lo, hi = -0.9, 1.0
npv = lambda r: -1000 - 9000 / (1 + r) + fine / (1 + r) ** 2
for _ in range(200):
    m = (lo + hi) / 2
    if npv(lo) * npv(m) <= 0: hi = m
    else: lo = m
irr = (lo + hi) / 2
assert round(irr * 100, 1) == -16.2
# Swensen, Yale ECON 252 (2008) lezione 9: 10 migliori fondi Internet 1997-2002
VERS, PERSI = 13.7, 9.9
assert round(PERSI / VERS * 100) == 72
print(gap, round(quota*100,1), round(v_f), round(v_i), round(v_f-v_i), round(twr*100,2), round(fine), round(irr*100,2), round(PERSI/VERS*100,1))

N = 8
s = []
s.append(src(slide_hook("Quiz · rendimento vero",
    f"Il fondo ha reso il {it(FONDO,1)}% l'anno. Chi ci ha investito, l'{it(INV,1)}%.",
    "Dove sono finiti i soldi? Rispondi prima di scorrere:\nA) i costi\nB) entrate e uscite al momento sbagliato", 0, N),
    "Fonte: Morningstar, Mind the Gap 2026 (23.000 fondi ed ETF Usa, 2016-2025).", True))

s.append(slide("Due numeri, stesso fondo",
    "Il rendimento del fondo non è il tuo",
    "Rendimento del fondo: quanto è cresciuto 1 € rimasto dentro dal primo all'ultimo giorno.\nRendimento dell'investitore: conta anche quanti soldi c'erano dentro quando il fondo saliva e quando scendeva.",
    1, N, box="Stessi costi, stesso fondo.\nCambia solo QUANDO entrano\ned escono i soldi."))

s.append(src(slide("Esempio con 10.000 €",
    "Il fondo guadagna, tu perdi",
    "Anno 1 il fondo fa +30%. Tu ci hai messo 1.000 €: diventano 1.300 €. Entusiasta, aggiungi 9.000 €. Anno 2 il fondo fa −20%.",
    2, N, box=f"Fondo: +{it((fondo_2a-1)*100)}% in 2 anni ({it(twr*100,1)}% l'anno)\nTu: versati {it(versati)} €, hai {it(fine)} €\n= −{it(perdita)} € ({it(irr*100,1)}% l'anno)"),
    "Esempio ipotetico, senza costi né tasse. Rendimento di chi investe = TIR."))

s.append(src(slide("Soluzione del quiz: B",
    f"{it(gap,1)} punti l'anno persi entrando e uscendo",
    f"I costi pesano sul fondo e su chi lo tiene allo stesso modo: il divario nasce dal comprare dopo le salite e vendere dopo le discese. È circa il {it(quota*100)}% del rendimento dei fondi.",
    3, N, box=f"10.000 € per 10 anni:\nal {it(FONDO,1)}% → circa {it(round(v_f,-2))} €\nall'{it(INV,1)}% → circa {it(round(v_i,-2))} €\ndifferenza: circa {it(round(v_f-v_i,-2))} €"),
    "Fonte: Morningstar, Mind the Gap 2026. Calcolo su 10.000 €: esempio ipotetico."))

s.append(src(slide("Dove il divario è più grande",
    "Più è facile cliccare, più si perde",
    "Divario in punti l'anno, 10 anni al 31/12/2025:",
    4, N, box="\n".join(f"{k}: {it(v,1)}" for k, v in CAT.items() if k!="Fondi comuni") + f"\n(fondi comuni: {it(CAT['Fondi comuni'],1)})"),
    "Fonte: Morningstar, Mind the Gap 2026 (dati Usa)."))

s.append(src(slide("Il caso estremo",
    "Il fondo +1,5% l'anno, gli investitori −72%",
    f"I 10 migliori fondi Internet, 1997-2002. Chi ci ha investito è entrato tardi e uscito tardi: ha versato {it(VERS,1)} miliardi di dollari e ne ha persi {it(PERSI,1)} (David Swensen, Yale).",
    5, N, box="Nasdaq a novembre: −3,8%.\nFTSE MIB il 1/12: +1,30%.\nChi esce nei giorni rossi\nspesso perde i rimbalzi."),
    "Fonti: Yale ECON 252 (2008), lez. 9; CNBC (Nasdaq, 1/12); Teleborsa 1/12 ore 17:46."))

s.append(src(slide("Come restringere il divario",
    "4 abitudini di chi tiene il suo rendimento",
    "1. PAC automatico: stessa cifra, stesso giorno, senza decidere ogni volta.\n2. Prodotti semplici: un bilanciato o pochi ETF ampi.\n3. Regole scritte prima: quando ribilanci, quando non tocchi niente.\n4. Fondo emergenze pieno: non vendi per pagare un imprevisto.",
    6, N),
    "Morningstar consiglia versamenti regolari e automatici. Nessuna garanzia di guadagno."))

im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Il rendimento che conta è quello che resta a te, non quello scritto sul fondo.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"Il tuo rendimento vero: calcolalo in 5 minuti\" (PDF), con la formula di Excel.", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
