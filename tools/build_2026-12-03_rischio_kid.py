import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-12-03_rischio_kid"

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
# Reg. delegato (UE) 2017/653, Allegato II, parte 1, punto 2: classi di rischio di mercato (VEV)
CLASSI = [(1, "meno dello 0,5%"), (2, "0,5% – 5%"), (3, "5% – 12%"), (4, "12% – 20%"),
          (5, "20% – 30%"), (6, "30% – 80%"), (7, "oltre l'80%")]
SOGLIE = [0.005, 0.05, 0.12, 0.20, 0.30, 0.80]
# VaR 97,5% nello spazio dei rendimenti (log), orizzonte 1 anno, rendimenti normali (asimmetria e curtosi 0),
# come nella formula UE: VaR = -1,96*s - 0,5*s^2 ; VEV = sqrt(3,842 - 2*VaR) - 1,96
var = lambda s: -1.96 * s - 0.5 * s * s
vev = lambda v: math.sqrt(3.842 - 2 * v) - 1.96
for s_ in SOGLIE: assert abs(vev(var(s_)) - s_) < 0.0002   # la formula UE restituisce la volatilità
perdita = {s_: math.exp(var(s_)) - 1 for s_ in SOGLIE}
assert round(perdita[0.05] * 100, 1) == -9.4 or round(perdita[0.05] * 100, 1) == -9.5
assert round(perdita[0.12] * 100, 1) == -21.5 and round(perdita[0.20] * 100, 1) == -33.8 and round(perdita[0.30] * 100, 1) == -46.9
CAP = 10000
eur = {s_: round(-perdita[s_] * CAP, -1) for s_ in SOGLIE}
assert eur[0.05] == 940 and eur[0.12] == 2150 and eur[0.20] == 3380 and eur[0.30] == 4690
# 12/03/2020: FTSE MIB -16,92% (Teleborsa 12/03/2020 17:51; Il Sole 24 Ore)
CRASH = 16.92
giorno = 0.20 / math.sqrt(252)      # fondo ipotetico con volatilità 20% l'anno, 252 sedute
volte = CRASH / 100 / giorno
assert round(giorno * 100, 2) == 1.26 and 13 < volte < 14
# 2/12/2026: FTSE MIB 50.428,15 da 49.936,41 (Borsa Italiana via Capitalist, 17:40); spread sotto 100 (Teleborsa 17:57: 99; ANSA 98 non confermato dal Revisore)
MIB, MIB_PREV = 50428.15, 49936.41
var_mib = (MIB / MIB_PREV - 1) * 100
assert round(var_mib, 2) == 0.98
print([round(perdita[s_]*100, 2) for s_ in SOGLIE], eur, round(giorno*100, 3), round(volte, 2), round(var_mib, 3))

N = 8
s = []
# 1 — gancio
s.append(src(slide_hook("KID · rischio da 1 a 7",
    "Rischio 4 su 7 sembra «medio». Per la UE vuol dire oscillare del 12-20% l'anno.",
    "Sai che classe ha il tuo fondo?\nA) sì   B) no", 0, N),
    "Fonte: Regolamento delegato (UE) 2017/653, Allegato II.", True))
# Spazio extra tra "Scorri" e la fonte (direttiva 5): Scorri è a H-200, la fonte a H-150 → spostiamo Scorri più in alto
d0 = ImageDraw.Draw(s[0]); d0.rectangle([600, H - 205, W - 60, H - 155], fill=NAVY)
d0.text((W - 80, H - 235), "Scorri  →", font=BB, fill=GOLD, anchor="ra")

# 2 — dove lo trovi + scala
im = slide("Dove lo trovi",
    "Un numero nel KID del tuo fondo",
    "Nella sezione sui rischi c'è la frase «Abbiamo classificato questo prodotto al livello … su 7». Unisce due rischi: di mercato (quanto oscilla il prezzo) e di credito (che chi deve pagarti non paghi).",
    1, N)
d = ImageDraw.Draw(im)
y0 = 900; bw = 112; gap = (W - 160 - 7 * bw) / 6
for k in range(7):
    x = 80 + k * (bw + gap)
    col = GOLD if k == 3 else (SAGE if k < 3 else NAVY)
    d.rounded_rectangle([x, y0, x + bw, y0 + bw], radius=18, fill=col)
    d.text((x + bw / 2, y0 + bw / 2), str(k + 1), font=f("InterDisplay-Bold.otf", 56), fill=CREAM, anchor="mm")
d.text((80, y0 + bw + 30), "rischio più basso", font=S, fill=NAVY)
d.text((W - 80, y0 + bw + 30), "rischio più alto", font=S, fill=NAVY, anchor="ra")
s.append(src(im, "Fonte: Reg. delegato (UE) 2017/653, Allegati II e III (testo del KID)."))

# 3 — il concetto: VaR e volatilità
im = slide("Il concetto: VaR al 97,5%",
    "Il numero è una volatilità",
    "Si guardano i prezzi degli ultimi anni (5 se ci sono), si stima la perdita superata solo 1 volta su 40 e la si traduce in volatilità annua: quanto il prezzo oscilla in un anno.",
    2, N)
d = ImageDraw.Draw(im)
y = 760; rowh = 52
d.rounded_rectangle([80, y, W - 80, y + 7 * rowh + 50], radius=28, fill=NAVY)
yy = y + 25
for c, t in CLASSI:
    col = GOLD if c == 4 else CREAM
    d.text((130, yy), f"Classe {c}", font=f("Inter-SemiBold.otf", 38), fill=col)
    d.text((W - 130, yy), t, font=f("Inter-Medium.otf", 38), fill=col, anchor="ra")
    yy += rowh
s.append(src(im, "Classi di rischio di mercato: Reg. delegato (UE) 2017/653, Allegato II, punto 2."))

# 4 — in euro
box = (f"Perdita stimata su {it(CAP)} €:\n"
       f"classe 3 → da −{it(eur[0.05])} a −{it(eur[0.12])} €\n"
       f"classe 4 → da −{it(eur[0.12])} a −{it(eur[0.20])} €\n"
       f"classe 5 → da −{it(eur[0.20])} a −{it(eur[0.30])} €")
s.append(src(slide("Tradotto in euro",
    "Cosa vuol dire «12-20%» sui tuoi soldi",
    f"Rifacendo al contrario la formula UE: con una volatilità del 20% l'anno, in 1 anno su 40 il modello stima una perdita oltre il {it(-perdita[0.20]*100,1)}%. Con il 12%, oltre il {it(-perdita[0.12]*100,1)}%.",
    3, N, box=box),
    "Nostro calcolo con la formula UE: 1 anno, rendimenti normali, esempio ipotetico."))

# 5 — cosa non dice
s.append(src(slide("Cosa il numero non ti dice",
    "4 limiti da conoscere",
    "1. Non è la perdita massima: il KID scrive che «potreste perdere il vostro intero investimento o parte di esso».\n2. Guarda il passato: dopo anni calmi esce più basso.\n3. È calcolato sul periodo di detenzione raccomandato, scritto lì sotto.\n4. Il cambio: se ricevi pagamenti in un'altra valuta, il KID deve avvisarti.",
    4, N),
    "Fonte: Reg. delegato (UE) 2017/653, Allegati II e III."))

# 6 — 12/03/2020
s.append(src(slide("Quando il modello non basta",
    f"12/03/2020: FTSE MIB −{it(CRASH,2)}% in un giorno",
    f"La peggior seduta di sempre a Piazza Affari (Covid). Un fondo con volatilità del 20% l'anno ha un'oscillazione tipica dell'{it(giorno*100,2)}% al giorno: quel calo vale oltre {int(volte)} volte tanto.",
    5, N, box=f"2/12/2026: FTSE MIB +{it(var_mib,2)}%,\nspread BTP-Bund sotto i 100 punti.\nNei giorni calmi non si vede."),
    "Fonti: Teleborsa 12/03/2020 ore 17:51; Il Sole 24 Ore; Borsa Italiana 2/12 ore 17:40; Teleborsa 2/12 ore 17:57."))

# 7 — checklist
s.append(src(slide("Il KID in 5 minuti",
    "4 cose da controllare prima di firmare",
    "1. Il numero da 1 a 7 e il periodo di detenzione raccomandato.\n2. Traduci la classe in euro sui tuoi soldi (slide 4): li reggi?\n3. Se ti servono prima di quel periodo, il rischio per te è diverso.\n4. Due prodotti con lo stesso numero? Confronta la sezione dei costi.",
    6, N),
    "Esempio didattico. Il numero non garantisce nulla: è una stima sul passato."))

# 8 — CTA
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Il numero da 1 a 7 non ti dice quanto guadagni: ti dice quanto potresti dover sopportare.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"Leggi il KID in 5 minuti\" (PDF), con le 7 classi tradotte in euro.", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
