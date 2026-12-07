import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-12-07_azioni_azienda"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im)
    fs = 24
    while d.textlength(t, font=f("Inter-Regular.otf", fs)) > 920: fs -= 1
    d.text((80, H - 150), t, font=f("Inter-Regular.otf", fs), fill=(150, 160, 180) if dark else (140, 140, 140))
    return im

def it(x, dec=0):
    s = f"{x:,.{dec}f}".replace("-", "−")
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

# --- Numeri (ipotesi dichiarate)
TOT, CALO, SPESE = 20000, 0.70, 1200
def resta(q): return TOT * q * (1 - CALO) + TOT * (1 - q)
A, B10 = resta(.60), resta(.10)
assert (round(A), round(B10), round(TOT - A)) == (11600, 18600, 8400)
assert abs(A / SPESE - 9.67) < .01 and abs(B10 / SPESE - 15.5) < .01
assert 0.70 / 80 * 100 < 1
N = 8
s = []
s.append(src(slide_hook("Investire · Azioni della tua azienda",
    "La tua azienda va in crisi: perdi lo stipendio e 8.400 €",
    "Esempio: 20.000 € di risparmi, il 60% in azioni dell'azienda dove lavori.\nTe ne danno altre per 2.000 €.\nA) le tieni\nB) ne vendi una parte", 0, N),
    "Esempio ipotetico: azione −70%, resto invariato. Nostro calcolo.", True))
d0 = ImageDraw.Draw(s[0]); d0.rectangle([600, H - 205, W - 60, H - 155], fill=NAVY)
d0.text((W - 80, H - 235), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(src(slide("Il doppio rischio",
    "Un solo nome, due rischi",
    "Lo stipendio arriva dalla tua azienda. Se ci metti anche i risparmi, tutto dipende dallo stesso nome.\nSe va male, i due colpi possono arrivare insieme: proprio quando i risparmi ti servono.",
    1, N, box="Azienda in crisi\n→ lo stipendio è a rischio\n→ l'azione scende"),
    "Concetto: diversificazione. Non è consulenza finanziaria."))
s.append(src(slide("I conti",
    "Stesso crollo, due risultati",
    "20.000 € di risparmi. L'azione dell'azienda perde il 70%, il resto non si muove. Spese: 1.200 € al mese.",
    2, N, box="60% in azienda → restano 11.600 €\ncirca 9 mesi e mezzo di spese\n\n10% in azienda → restano 18.600 €\n15 mesi e mezzo di spese"),
    "Esempio ipotetico, nostro calcolo, senza altri redditi né tasse."))
s.append(src(slide("È già successo",
    "Enron, Stati Uniti",
    "A fine 2000 il 62% dei soldi nel piano pensione dei dipendenti (401k) era in azioni Enron. Il 2 dicembre 2001 l'azienda chiese la protezione dai creditori.",
    3, N, box="Gennaio 2001: oltre 80 $\nGennaio 2002: meno di 0,70 $\nDi 100 $ ne resta meno di 1"),
    "Fonte: Congressional Research Service, RS21115, 11/03/2002."))
s.append(src(slide("Uno studio Usa",
    "Il consulente te lo dice?",
    "Boston, 2008: finti clienti in visita dai consulenti. In 62 visite su 284 il cliente aveva il 30% in azioni del suo datore di lavoro.",
    4, N, box="In media i consulenti non le\nincoraggiavano attivamente, ma\nnon le scoraggiavano nemmeno.\nFai tu la domanda scomoda."),
    "Fonte: Mullainathan, Noeth, Schoar, NBER Working Paper 17929, 2012."))
s.append(src(slide("In Italia",
    "Il vantaggio fiscale c'è, con un vincolo",
    "Le azioni date alla generalità dei dipendenti o a categorie di dipendenti, se il piano rispetta i requisiti:",
    5, N, box="Esenti da Irpef fino a\n2.065,83 € l'anno, se non le\ncedi prima di 3 anni."),
    "Fonte: Agenzia delle Entrate, risposta 194 del 28/10/2026 (via FiscoeTasse, 30/10/2026)."))
s.append(src(slide("Prima di decidere",
    "4 domande da farti",
    "1. Quanto pesano sul totale dei miei risparmi?\n2. Ho un fondo emergenze fuori dall'azienda?\n3. Quando posso venderle, e con quali tasse?\n4. Se lavorassi altrove, le comprerei?\n\nUn piano azionario può essere un vantaggio vero. Conta quanto pesa.",
    6, N), "Esempio didattico. Non è consulenza finanziaria."))
# 8 — CTA
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "La tua azienda ti paga già lo stipendio. Deve custodire anche i risparmi?", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"Stipendio e risparmi nella stessa azienda? Il test in 5 minuti\" (PDF).", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
