import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
SLUG = "2026-12-08_15_oggi_20_domani"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im); fs = 24
    while d.textlength(t, font=f("Inter-Regular.otf", fs)) > 920: fs -= 1
    d.text((80, H - 150), t, font=f("Inter-Regular.otf", fs), fill=(150, 160, 180) if dark else (140, 140, 140))
    return im

# --- Numeri
assert round((20 / 15 - 1) * 100) == 33
assert [round(math.log(x / 15) / y * 100) for x, y in ((20, 1 / 12), (50, 1), (100, 10))] == [345, 120, 19]
def carta(tot, rata, taeg=.165):
    m = (1 + taeg) ** (1 / 12) - 1; b, n, p = tot, 0, 0
    while b > .005:
        b *= 1 + m; q = min(rata, b); b -= q; p += q; n += 1
    return n, round(p - tot)
assert [carta(1000, r) for r in (30, 50, 100)] == [(44, 312), (24, 163), (11, 77)]
assert min(16.5 * 1.25 + 4, 16.5 + 8) == 24.5

N = 8; s = []
im, d, fg = frame(0, N, True)
d.text((80, 200), "QUIZ · RISPARMIARE", font=KICK, fill=GOLD)
y = block(d, 80, 260, "15 € oggi o 20 € tra un mese?", f("InterDisplay-Bold.otf", 120), CREAM, 920, 1.1) + 60
for lab in ["A)  15 € subito", "B)  20 € tra un mese"]:
    d.rounded_rectangle([80, y, W - 80, y + 120], radius=28, outline=GOLD, width=4)
    d.text((120, y + 60), lab, font=f("Inter-SemiBold.otf", 52), fill=CREAM, anchor="lm"); y += 150
block(d, 80, y + 15, "Scegli prima di scorrere: dice quanto ti costa l'impazienza.", B, (200, 208, 220), 920)
d.text((W - 80, H - 200), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(im)
s.append(src(slide("Il conto", "Hai scelto A? Hai rinunciato a 5 €",
    "Su 15 € è un terzo in più, per aspettare un solo mese.", 1, N,
    box="15 € → 20 €\n+33% in un mese"), "Conto su un esempio: non è un rendimento che trovi in banca o in borsa."))
s.append(src(slide("La controprova", "Ora sposta tutto di un anno",
    "C) 15 € tra 12 mesi\nD) 20 € tra 13 mesi\n\nAttesa in più: sempre un mese. Premio: sempre 5 €.", 2, N,
    box="Prima A e adesso D? Le cifre sono le stesse: a farti cambiare idea è stata la parola «oggi»."),
    "Esempio didattico, a parità di bisogno di soldi e di fiducia in chi paga."))
s.append(src(slide("Lo studio", "Si chiama sconto iperbolico",
    "Richard Thaler, poi Nobel, chiese: quanto vuoi per rinunciare a 15 $ subito? Risposte mediane e tasso annuo:", 3, N,
    box="Tra 1 mese: 20 $ → 345%\nTra 1 anno: 50 $ → 120%\nTra 10 anni: 100 $ → 19%\nPiù è vicino, più pesa aspettare."),
    "Fonte: Thaler (1981), riportato da J. Noor, Boston University."))
s.append(src(slide("Nella vita vera", "«Subito» ha un prezzo: 163 €",
    "Spendi 1.000 € con una carta revolving al tasso medio italiano, 16,50% l'anno, e restituisci 50 € al mese.", 4, N,
    box="24 rate\ncirca 163 € di interessi"),
    "Fonte: tassi medi antiusura MEF, 1/10-31/12/2026 (tabella BPPB). Nostro calcolo, senza altre spese."))
s.append(src(slide("Il trucco", "Decidi oggi per domani",
    "Negli Usa un'azienda propose di mettere via una parte degli aumenti futuri. Nessuna rinuncia adesso. Chi aderì passò, in 40 mesi:", 5, N,
    box="dal 3,5% al 13,6%\ndello stipendio risparmiato"),
    "Fonte: Thaler e Benartzi, Journal of Political Economy, 2004. Dato di chi aderì al piano."))
s.append(src(slide("Da fare", "3 mosse contro l'impazienza",
    "1. Carta revolving? Prima chiudi quel debito.\n2. Versamento automatico il giorno dello stipendio: anche 50 €, sono 600 € l'anno.\n3. Al prossimo aumento, metà va ai risparmi.", 6, N,
    box="Se i soldi ti servono adesso, A è una scelta sensata."),
    "Esempio didattico. Non è consulenza finanziaria."))
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Decidi oggi, così domani non devi resistere.", T, CREAM, 920, 1.15) + 50
y = block(d, 80, y, "Regalo: \"Il test dell'impazienza e il tuo piano automatico\" (PDF).", B, (200, 208, 220), 920) + 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts")
cap = open(os.path.join(P, SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(P); save(SLUG, s, cap)
