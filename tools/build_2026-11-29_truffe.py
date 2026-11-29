import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

def src(im, t, dark=False):
    d = ImageDraw.Draw(im)
    d.text((80, H - 150), t, font=f("Inter-Regular.otf", 26), fill=(150, 160, 180) if dark else (140, 140, 140))
    return im

def it(x, dec=0):
    s = f"{x:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

# Esempio matematico: 3% al mese composto
ann = (1.03 ** 12 - 1) * 100
v = {n: 1000 * 1.03 ** n for n in (12, 60, 120, 360)}
btp10 = 1000 * 1.043 ** 10
assert round(ann, 1) == 42.6 and round(v[120]) == 34711 and round(btp10) == 1524
print(ann, v, btp10)

N = 8
s = []
s.append(src(slide_hook("Truffe online · 5 segnali",
    "Ti promettono il 3% al mese? È il 42,6% l'anno.",
    "Sembra poco, è impossibile. Ecco i 5 segnali che è una truffa: il quarto usa l'IA.", 0, N),
    "Esempio didattico. Non è consulenza finanziaria.", True))
s.append(src(slide("Il conto",
    "Il 3% al mese non è \"modesto\"",
    "Con l'interesse composto, il 3% al mese diventa il 42,6% l'anno. Guarda cosa farebbe a 1.000 €:",
    1, N, box=f"Dopo 1 anno: {it(v[12])} €\nDopo 5 anni: {it(v[60])} €\nDopo 10 anni: {it(v[120])} €\nDopo 30 anni: {it(v[360] / 1e6, 1)} milioni di €"),
    "Esempio matematico, non un rendimento reale. Calcolo: 1.000 × 1,03^mesi."))
s.append(src(slide("Segnale 1 · L'ancora",
    "Prima ti mostrano un numero enorme",
    "\"+300% in un anno\", screenshot di vincite. Dopo, il 3% al mese sembra prudente. È l'ancoraggio: giudichi il numero rispetto all'ultimo che hai visto, non alla realtà.",
    2, N, box=f"Confronto: BTP a 10 anni circa\n4,3% l'anno (27/11).\n1.000 € in 10 anni: {it(btp10)} €,\nnon {it(v[120])} €."),
    "Fonte: Milano Finanza 27/11/2026 (4,32% lordo). Esempio ipotetico."))
s.append(src(slide("Segnale 2 · La garanzia",
    "\"Rendimento garantito, zero rischi\"",
    "Rendimento alto e rischio zero insieme non esistono. Le tutele pubbliche coprono casi precisi, come i depositi in banca fino a 100.000 € se la banca fallisce. Nessuna copre le perdite di un investimento.",
    3, N, box="Più ti garantiscono,\npiù devi controllare."),
    "Tutela depositi: Fondo Interbancario di Tutela dei Depositi (FITD)."))
s.append(src(slide("Segnale 3 · La fretta",
    "\"Ultimi posti, decidi entro stasera\"",
    "Gruppi WhatsApp o Telegram, un \"mentor\" gentile, guadagni passivi. E qualche mese fortunato mostrato come bravura: è il pensiero magico. La fortuna di pochi non è un metodo.",
    4, N, box="Regola delle 24 ore: chi ti mette\nfretta non vuole che tu controlli."),
    "Esempio didattico."))
s.append(src(slide("Segnale 4 · Il vip finto",
    "Il volto noto che non ha mai parlato",
    "Video e interviste falsi creati con l'IA (deepfake): giornalisti, imprenditori o politici che \"consigliano\" una piattaforma in un annuncio sui social. Il volto è vero, le parole no.",
    5, N, box="Nessun vip ti vende un investimento\nin una pubblicità. Cerca la notizia\nsu fonti ufficiali."),
    "Fonte: EBA, Online financial frauds and scams in an AI world (2026)."))
s.append(src(slide("Segnale 5 · L'autorizzazione",
    "Chi ti chiede i soldi è autorizzato?",
    "La Consob chiede di verificare \"che l'operatore tramite cui si investe sia autorizzato\" e che ci sia il prospetto o il white paper. Dal luglio 2019 ha oscurato oltre 1.850 siti abusivi.",
    6, N, box="Cerca il nome su consob.it,\nsezione \"Occhio alle truffe!\".\nNon c'è? Non investire."),
    "Fonte: consob.it, comunicato del 23/10/2026 (1.853 siti dal 2019)."))
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Prima di dare soldi a qualcuno, 5 minuti di controlli.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"Checklist anti-truffa in 5 controlli\" (PDF).", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", "2026-11-29_truffe", "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save("2026-11-29_truffe", s, cap)
