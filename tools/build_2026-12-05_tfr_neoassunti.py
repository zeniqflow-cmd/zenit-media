import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-12-05_tfr_neoassunti"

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
RAL = 28000                       # stipendio lordo annuo di esempio
Q = RAL / 13.5                    # art. 2120 c.c.: retribuzione annua divisa per 13,5
assert round(Q) == 2074
ANNI = 35
R_TFR, R_AZ = 0.025, 0.05         # COVIP, medie annue fine 2015 - fine 2025 (Teleborsa / Il Sole 24 Ore, 10/6/2026)
def fv(r, n):                     # quota versata a fine anno, rivalutata dagli anni successivi
    return sum(Q * (1 + r) ** (n - k) for k in range(1, n + 1))
V25, V50 = fv(R_TFR, ANNI), fv(R_AZ, ANNI)
VERS = Q * ANNI
assert round(V25, -3) == 114000 and round(V50, -3) == 187000 and round(V50 - V25, -3) == 73000
assert round(VERS, -2) == 72600
# 4/12/2026: FTSE MIB 49.893,28 (-0,40%) da 50.093,85 (Borsa Italiana via Capitalist, ore 17:40; ANSA 17:40)
MIB, PREV = 49893.28, 50093.85
VAR = (MIB / PREV - 1) * 100
assert round(VAR, 2) == -0.40
TECH = [("Technoprobe", -3.95), ("Prysmian", -3.91), ("STMicroelectronics", -3.64)]
print(round(Q, 2), round(V25), round(V50), round(V50 - V25), round(VERS), round(VAR, 3))

N = 8
s = []
# 1 — gancio
s.append(src(slide_hook("Busta paga · TFR",
    "Neoassunto? Se non scegli entro 60 giorni, il tuo TFR va al fondo pensione.",
    f"Stipendio di {it(RAL)} € lordi l'anno:\ncirca {it(Q)} € di TFR.\nSai dove vanno i tuoi?\nA) sì   B) no", 0, N),
    "Fonte: Ministero del Lavoro, 30/06/2026; art. 2120 c.c. Esempio didattico.", True))
d0 = ImageDraw.Draw(s[0]); d0.rectangle([600, H - 205, W - 60, H - 155], fill=NAVY)
d0.text((W - 80, H - 235), "Scorri  →", font=BB, fill=GOLD, anchor="ra")

# 2 — cos'è il TFR
s.append(src(slide("Prima: cos'è il TFR",
    "Ogni anno matura circa una mensilità",
    "Il TFR è una quota del tuo stipendio che matura ogni anno: la retribuzione annua divisa per 13,5. Se resta in azienda si rivaluta ogni anno dell'1,5% più il 75% dell'inflazione.",
    1, N, box=f"Stipendio lordo  {it(RAL)} €/anno\n÷ 13,5\nTFR  circa {it(Q)} €/anno"),
    "Fonte: art. 2120 codice civile. Esempio didattico, cifre lorde."))

# 3 — la regola dei 60 giorni
s.append(src(slide("Cosa cambia dal 1° luglio 2026",
    "La regola dei 60 giorni",
    "Prima assunzione nel settore privato: hai 60 giorni per scegliere. Se non fai niente, il TFR che matura va in automatico al fondo pensione previsto dal tuo contratto collettivo (o a una forma residuale).",
    2, N, box="Vuoi tenerlo in azienda?\nServe la forma scritta.\nSe avevi già un fondo,\nil TFR non può restare in azienda."),
    "Fonte: Ministero del Lavoro, portale previdenza complementare, 30/06/2026."))

# 4 — i rendimenti del passato
s.append(src(slide("I numeri degli ultimi 10 anni",
    "TFR 2,5% l'anno, fondi più azionari circa 5%",
    "Da fine 2015 a fine 2025 il TFR in azienda si è rivalutato in media del 2,5% l'anno. Le linee dei fondi pensione con più azioni hanno reso in media circa il 5% l'anno.",
    3, N, box="Solo il 2025 (netto costi e tasse):\ncomparti azionari  +7,5% / +10%\ncomparti bilanciati  +3,5% / +5,5%"),
    "Fonte: relazione annuale COVIP via Teleborsa e Il Sole 24 Ore, 10/06/2026."))

# 5 — concetto: interesse composto sull'orizzonte lungo
box = (f"{it(Q)} € l'anno per {ANNI} anni\n(versati circa {it(round(VERS, -2))} €)\n"
       f"al 2,5% l'anno → circa {it(round(V25, -3))} €\n"
       f"al 5% l'anno → circa {it(round(V50, -3))} €")
s.append(src(slide("Il concetto: interesse composto",
    "Il doppio del rendimento non dà il doppio dei soldi. Dà di più.",
    "Su 35 anni la differenza si accumula: gli interessi di ogni anno producono altri interessi.",
    4, N, box=box),
    "Nostro calcolo. Esempio ipotetico: stipendio fisso, rendimenti costanti, prima delle tasse."))

# 6 — aggancio di mercato
s.append(src(slide("E quando la borsa scende?",
    "Il 4/12 Piazza Affari ha chiuso a −0,40%",
    "FTSE MIB a 49.893 punti. Giù il tech, per una nuova tempesta su Nvidia (Radiocor). In un comparto azionario vedrai giorni così per 35 anni: il rendimento più alto è il compenso per sopportarli.",
    5, N, box="\n".join(f"{n}  {it(v, 2)}%" for n, v in TECH)),
    "Fonti: Borsa Italiana via Capitalist e ANSA, 04/12/2026 ore 17:40."))

# 7 — checklist
s.append(src(slide("Nei tuoi 60 giorni",
    "5 domande da fare",
    "1. Qual è il fondo del mio contratto collettivo?\n2. Il datore aggiunge un suo contributo? A che condizioni?\n3. Che comparti ha e quanto costano?\n4. Fra quanti anni mi servono questi soldi?\n5. Tasse: alla fine il fondo dal 15% al 9%, il TFR in azienda almeno il 23%.",
    6, N),
    "Fonti: Ministero del Lavoro; First Cisl, marzo 2026. Non è consulenza finanziaria."))

# 8 — CTA
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Il default non è una scelta sbagliata. È una scelta che fa qualcun altro al posto tuo.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"TFR: la scelta dei 60 giorni\" (PDF), con regole, numeri e domande.", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
