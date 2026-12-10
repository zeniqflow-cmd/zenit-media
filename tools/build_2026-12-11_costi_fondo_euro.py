import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
SLUG = "2026-12-11_costi_fondo_euro"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im); y = H - 190
    for l in wrap(d, t, f("Inter-Regular.otf", 24), 920):
        d.text((80, y), l, font=f("Inter-Regular.otf", 24), fill=(150, 160, 180) if dark else (125, 125, 125)); y += 31
    return im

# --- Numeri (Morningstar European Fund Fee Study 2026)
ATT_IT, PAS_EQ_EU, RETRO = 0.0138, 0.0018, 0.0049
assert round(10000 * ATT_IT) == 138 and round(10000 * PAS_EQ_EU) == 18 and round(10000 * RETRO) == 49
assert round(RETRO / ATT_IT * 100, 1) == 35.5            # We Wealth: 35,5% del costo
def fv(k, r=.05, y=20, v=10000.0):                       # rendimento lordo 5%, costo tolto ogni anno
    paid = 0.0
    for _ in range(y):
        v *= 1 + r; paid += v * k; v *= 1 - k
    return v, paid
A, pa = fv(ATT_IT); P, pp = fv(PAS_EQ_EU)
assert round(A, -2) == 20100 and round(P, -2) == 25600 and round(P - A, -2) == 5500
assert round(pa, -2) == 4100 and round(pp, -2) == 600
assert round(50452.52 * (1 - .0132)) == 49787              # FTSE MIB 10/12 da 50.452,52 a 49.787,82
assert round(-8.8, 1) == round(-2.2 / 25 * 100, 1)        # cartellini: -2,2 pezzi su 25

N = 8; s = []
im, d, fg = frame(0, N, True)
d.text((80, 170), "QUIZ · COSTI DEI FONDI", font=KICK, fill=GOLD)
y = block(d, 80, 225, "138 € l'anno che non noti", f("InterDisplay-Bold.otf", 104), CREAM, 920, 1.1) + 25
y = block(d, 80, y, "È il costo medio di un fondo attivo italiano ogni 10.000 € investiti. Il tuo fondo costa:", B, (200, 208, 220), 920) + 25
for lab in ["A)  Più di 100 € l'anno", "B)  Meno di 100 €", "C)  Non lo so"]:
    d.rounded_rectangle([80, y, W - 80, y + 92], radius=28, outline=GOLD, width=4)
    d.text((120, y + 46), lab, font=f("Inter-SemiBold.otf", 46), fill=CREAM, anchor="lm"); y += 108
d.text((W - 80, H - 265), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(src(im, "Fonte: Morningstar, European Fund Fee Study 2026 (dati giugno 2026), via Milano Finanza 21/11/2026 e We Wealth 17/11/2026. Ogni 10.000 € investiti.", True))

s.append(src(slide("I dati 2026", "In Italia i fondi attivi costano di più",
    "Costo corrente medio all'anno dei fondi attivi:", 1, N,
    box="Italia: 1,38%\nRegno Unito: 0,84%\nPaesi Bassi: 0,70%"),
    "Fonte: Morningstar, Fund Fee Study 2026, via Milano Finanza (21/11/2026). Esclusi performance, ingresso e uscita."))

s.append(src(slide("Il concetto", "Il costo che non vedi pesa di più",
    "Esperimento in California: sul cartellino hanno scritto anche il prezzo con le tasse. Stessi prodotti, stesso prezzo finale.", 2, N,
    box="Vendite: −8,8%\nSolo perché il costo si vedeva."),
    "Fonte: Chetty, Looney e Kroft, American Economic Review, 2009 (studio sulla spesa, non sui fondi)."))

s.append(src(slide("Come lo paghi", "Nessuna bolletta, mai",
    "Il costo del fondo non arriva come addebito sul conto: è tolto ogni giorno dal valore della quota. Vedi solo il rendimento già netto.", 3, N,
    box="1,38% di 10.000 € = 138 € l'anno\n0,18% di 10.000 € = 18 € l'anno"),
    "0,18% = media degli azionari passivi in Europa (fondi indicizzati ed ETF), Morningstar 2026. Il costo cresce con il capitale."))

s.append(src(slide("Dove vanno", "Un terzo va a chi te l'ha venduto",
    "Del costo dei fondi attivi italiani, circa lo 0,49% sono retrocessioni: la parte che il gestore gira alla banca o al collocatore.", 4, N,
    box="49 € su 138 € (35,5%)\nogni 10.000 € investiti"),
    "Fonte: Morningstar, European Fund Fee Study 2026 (stima), via We Wealth (17/11/2026) e Milano Finanza (21/11/2026)."))

s.append(src(slide("Esempio in euro", "10.000 € per 20 anni",
    "Stesso rendimento lordo del 5% l'anno, cambia solo il costo:", 5, N,
    box="costo 1,38%: circa 20.100 €\ncosto 0,18%: circa 25.600 €\ndifferenza: circa 5.500 €"),
    "Ipotetico: rendimento lordo costante 5%, costo tolto ogni anno, senza tasse e bollo. In 20 anni paghi circa 4.100 € di costi contro 600 €."))

s.append(src(slide("Da fare", "Il controllo in 5 minuti",
    "1. Nel KID del fondo cerca la tabella dei costi: i costi annuali in %.\n2. Moltiplica: % × quanto hai investito = euro all'anno.\n3. Nel rendiconto annuale dei costi trovi il totale in euro.", 6, N,
    box="Un costo più alto va bene solo se ti dà qualcosa in più. Chiedi cosa."),
    "Il rendiconto ex post dei costi è previsto dalla MiFID II: lo invia la banca o lo trovi nell'area documenti."))

im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Non chiederti solo quanto rende. Chiediti quanto costa, in euro.", T, CREAM, 920, 1.15) + 50
y = block(d, 80, y, "Regalo: \"Quanto ti costa il tuo fondo in euro: il calcolo in 5 minuti\" (PDF).", B, (200, 208, 220), 920) + 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts")
cap = open(os.path.join(P, SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(P); save(SLUG, s, cap)
print(round(A), round(pa), round(pp))
