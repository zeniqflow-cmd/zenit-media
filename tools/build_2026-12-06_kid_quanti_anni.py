import sys, os
from math import log, sqrt
from statistics import NormalDist
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

SLUG = "2026-12-06_kid_quanti_anni"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im)
    fs = 24
    while d.textlength(t, font=f("Inter-Regular.otf", fs)) > 920: fs -= 1
    d.text((80, H - 150), t, font=f("Inter-Regular.otf", fs), fill=(150, 160, 180) if dark else (140, 140, 140))
    return im

def it(x, dec=0):
    s = f"{x:,.{dec}f}".replace("-", "−")
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

# --- Numeri (ricalcolati qui, esempi ipotetici)
CAP = 10000
ING, CORR = 0.03, 0.015                      # ipotesi: commissione d'ingresso 3%, costi correnti 1,5% l'anno
def costo_annuo(T):                          # semplificato: senza rendimenti, costi su 10.000 € fissi
    return (CAP * ING + CAP * CORR * T) / T
C1, C3, C5 = costo_annuo(1), costo_annuo(3), costo_annuo(5)
assert (round(C1), round(C3), round(C5)) == (450, 250, 210)

SIG, MU = 0.15, 0.05                         # ipotesi: volatilità 15% (classe 4), rendimento atteso 5% l'anno
m = log(1 + MU) - SIG ** 2 / 2
def p_sotto(T):                              # prob. di valere meno del versato dopo T anni (modello lognormale, senza costi)
    return NormalDist().cdf(-m * sqrt(T) / SIG) * 100
P1, P5, P10 = p_sotto(1), p_sotto(5), p_sotto(10)
assert (round(P1), round(P5), round(P10)) == (40, 29, 21)
print(C1, C3, C5, round(P1, 1), round(P5, 1), round(P10, 1))

N = 8
s = []
# 1 — gancio
s.append(src(slide_hook("KID · Periodo di detenzione",
    "Il KID ti dice quanti anni tenerlo. Se esci prima, paghi di più.",
    f"Esempio: stessi 10.000 €, stessi costi.\nEsci dopo 1 anno: {it(C1/100, 1)}% l'anno.\nEsci dopo 5 anni: {it(C5/100, 1)}% l'anno.\nSai per quanti anni è pensato il tuo?\nA) sì   B) no", 0, N),
    "Fonte: Reg. delegato (UE) 2017/653, art. 6. Esempio ipotetico, nostro calcolo.", True))
d0 = ImageDraw.Draw(s[0]); d0.rectangle([600, H - 205, W - 60, H - 155], fill=NAVY)
d0.text((W - 80, H - 235), "Scorri  →", font=BB, fill=GOLD, anchor="ra")

# 2 — dove lo trovi
s.append(src(slide("Dove lo trovi",
    "Una sezione del KID con una domanda nel titolo",
    "\"Per quanto tempo devo detenerlo? Posso ritirare il capitale prematuramente?\" Per legge qui devono esserci:",
    1, N, box="1. il periodo raccomandato e perché\n2. come si esce e quando\n3. cosa cambia se esci prima\n4. eventuali commissioni e penali"),
    "Fonte: Regolamento delegato (UE) 2017/653, articolo 6."))

# 3 — effetto costi
box = ("Ingresso 3%: 300 € una volta\nCorrenti 1,5%: 150 € l'anno\n"
       f"Esci dopo 1 anno → {it(C1/100, 1)}% l'anno\n"
       f"Esci dopo 3 anni → {it(C3/100, 1)}% l'anno\n"
       f"Esci dopo 5 anni → {it(C5/100, 1)}% l'anno")
s.append(src(slide("Primo effetto: i costi",
    "L'ingresso pesa tutto sul primo anno",
    "Si paga una volta: più anni resti, più si diluisce. Il KID mostra i costi anche \"in caso di uscita dopo 1 anno\".",
    2, N, box=box),
    "Esempio ipotetico su 10.000 €, senza rendimenti. Reg. (UE) 2021/2268, Allegato V."))

# 4 — effetto rischio
box = (f"Dopo 1 anno → circa {it(P1)} casi su 100\n"
       f"Dopo 5 anni → circa {it(P5)} casi su 100\n"
       f"Dopo 10 anni → circa {it(P10)} casi su 100")
s.append(src(slide("Secondo effetto: il rischio",
    "Meno anni, più probabilità di uscire in perdita",
    "Fondo di esempio di classe 4 (volatilità 15%, rendimento atteso 5% l'anno). Probabilità di valere meno di quanto hai messo:",
    3, N, box=box),
    "Modello statistico semplice, senza costi: ipotesi, non una previsione. Nostro calcolo."))

# 5 — l'avviso nel KID
s.append(src(slide("Cosa dice la legge",
    "Il numero 1-7 vale per il periodo raccomandato",
    "Il regolamento prevede un avviso: il rischio può essere significativamente maggiore se non tieni il prodotto fino alla scadenza o per il periodo raccomandato. Accanto all'indicatore c'è il riquadro con gli anni.",
    4, N, box="Se con un periodo diverso il rischio\nè molto più alto, serve un avviso\nsotto l'indicatore."),
    "Fonte: Reg. (UE) 2017/653, art. 3 par. 2 lett. d) e Allegato III, punto 3."))

# 6 — il giorno peggiore
s.append(src(slide("Guarda la riga più brutta",
    "Lo scenario di stress",
    "Nella tabella degli scenari c'è una riga per i mercati estremi: \"quale potrebbe essere l'importo rimborsato in circostanze di mercato estreme\". Leggila nella colonna \"uscita dopo 1 anno\".",
    5, N, box="12/03/2020: FTSE MIB −16,92%\nin una seduta sola.\nI giorni estremi esistono davvero."),
    "Fonti: Reg. (UE) 2021/2268, Allegato V; Teleborsa, 12/03/2020 ore 17:51."))

# 7 — checklist
s.append(src(slide("Prima di firmare",
    "4 cose da leggere nel KID",
    "1. Periodo raccomandato: quando ti servono i soldi?\n2. Costi \"in caso di uscita dopo 1 anno\".\n3. Commissioni e penali di uscita.\n4. Scenario di stress: lo reggeresti senza vendere?\nIl fondo emergenze serve anche a questo: a non dover uscire prima.",
    6, N),
    "Fonti: Reg. (UE) 2017/653 e 2021/2268. Non è consulenza finanziaria."))

# 8 — CTA
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Il rischio 1-7 ti racconta il giorno normale. A te serve il giorno peggiore.", T, CREAM, 920, 1.15); y += 50
y = block(d, 80, y, "Regalo: \"KID: quanti anni tenerlo e quanto costa uscire prima\" (PDF).", B, (200, 208, 220), 920); y += 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)

cap = open(os.path.join(os.path.dirname(__file__), "..", "posts", SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(os.path.join(os.path.dirname(__file__), "..", "posts"))
save(SLUG, s, cap)
