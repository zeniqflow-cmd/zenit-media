import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-12-01_fondo_emergenze"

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
SPESE = 1500
liv = {m: SPESE * m for m in (3, 6, 12)}
assert liv == {3: 4500, 6: 9000, 12: 18000}
INFL = 0.055                      # Istat, NIC ottobre 2026 (+5,5% annuo), via Teleborsa 17/11/2026 10:36
pot = liv[6] / (1 + INFL); perdita = liv[6] - pot
assert round(pot) == 8531 and round(perdita) == 469
BOT = 0.03207                     # asta BOT 12 mesi 11/11/2026, Teleborsa 13:05
netto = BOT * (1 - 0.125); int_bot = liv[6] * netto; bollo = liv[6] * 0.002
assert round(netto * 100, 1) == 2.8 and round(int_bot) == 253 and bollo == 18
mesi = liv[6] / 300
assert mesi == 30
print(liv, round(pot), round(perdita), round(netto*100, 2), round(int_bot), bollo, mesi)

N = 8
s = []
s.append(src(slide_hook("Fondo emergenze · 3 livelli",
    f"Spendi {it(SPESE)} € al mese? Ti servono da {it(liv[3])} a {it(liv[12])} € da parte.",
    "Quanti mesi di spese tenere fermi, dove metterli e perché con l'inflazione al 5,5% non devono essere troppi.", 0, N),
    "Esempio ipotetico con spese di 1.500 € al mese.", True))

s.append(slide("Ricordi Sara?",
    "Ha 400 € da parte. Quanto le serve?",
    f"Con la tredicesima Sara ha iniziato il fondo emergenze. Le sue spese fisse (affitto, bollette, spesa, trasporti) sono {it(SPESE)} € al mese.",
    1, N, box=f"3 mesi  =  {it(liv[3])} €\n6 mesi  =  {it(liv[6])} €\n12 mesi = {it(liv[12])} €"))

s.append(src(slide("Quale livello è il tuo",
    "Più il reddito è incerto, più mesi",
    "3 mesi: contratto stabile, nessuno a carico.\n6 mesi: famiglia, mutuo o un solo stipendio in casa.\n12 mesi: partita IVA, lavoro a termine, entrate che cambiano ogni mese.",
    2, N),
    "Regola pratica, non una legge: contano le spese vere, non lo stipendio."))

s.append(src(slide("Perché non in borsa",
    "L'imprevisto non sceglie il mese giusto",
    "Il 30/11 il Nasdaq ha chiuso a +1,32% (dato preliminare), ma a novembre ha perso quasi il 4%. A Milano, il 30/11, FTSE MIB piatto (+0,04%) e Stellantis −4,14% in un solo giorno.",
    3, N, box="Se la caldaia si rompe nel mese\nsbagliato, rischi di vendere\nin perdita."),
    "Fonti: Reuters via GV Wire (30/11, 22:04); Money.it (30/11, 18:21)."))

s.append(src(slide("Il costo nascosto",
    "Fermi sul conto, i soldi si restringono",
    "A ottobre l'inflazione in Italia è salita al 5,5% annuo, spinta dall'energia. Se i prezzi salissero così per 12 mesi:",
    4, N, box=f"{it(liv[6])} € fermi a 0%\ndopo un anno comprano come\ncirca {it(pot)} € di oggi:\n−{it(perdita)} € di potere d'acquisto"),
    "Fonte: Istat, prezzi al consumo ottobre 2026 (via Teleborsa, 17/11). Esempio ipotetico."))

s.append(src(slide("Dove tenerlo",
    "Pronto subito, ma non immobile",
    "Il primo mese sul conto corrente. Il resto dove lo ritiri in pochi giorni lontano dalla borsa: conto deposito svincolabile o BOT brevi.",
    5, N, box=f"BOT 12 mesi, asta dell'11/11:\n3,207% lordo → circa {it(netto*100, 1)}% netto\nSu {it(liv[6])} €: circa {it(int_bot)} € in un anno\n(meno {it(bollo)} € di bollo)"),
    "Fonte: Teleborsa su Borsa Italiana, 11/11. Tassa 12,5%; venduto prima della scadenza, il prezzo può variare."))

s.append(slide("Il piano in 4 passi",
    "Oltre il fondo, i soldi lavorano",
    f"1. Somma le spese vere degli ultimi 3 mesi.\n2. Scegli il livello: 3, 6 o 12 mesi.\n3. Riempilo a rate: con 300 € al mese, {it(liv[6])} € in {it(mesi)} mesi.\n4. Quello che supera il fondo va nel PAC.",
    6, N, box="Troppo poco: debiti al primo imprevisto.\nTroppo: l'inflazione lo erode."))

im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Il fondo emergenze non serve a rendere. Ti evita di vendere nel momento peggiore.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"Il tuo fondo emergenze in 3 livelli\" (PDF), con la scheda per calcolarlo.", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
