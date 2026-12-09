import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
SLUG = "2026-12-10_fondo_garantito"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im); y = H - 190
    for l in wrap(d, t, f("Inter-Regular.otf", 24), 920):
        d.text((80, y), l, font=f("Inter-Regular.otf", 24), fill=(150, 160, 180) if dark else (125, 125, 125)); y += 31
    return im

# --- Numeri
def fv(m, r, y):  # versamento a fine mese, tasso annuo costante convertito in mensile composto
    i = (1 + r) ** (1 / 12) - 1
    return m * ((1 + i) ** (12 * y) - 1) / i
A, Bv = fv(150, .025, 35), fv(150, .05, 35)
assert round(A, -3) == 100000 and round(Bv, -3) == 166000 and 150 * 12 * 35 == 63000
assert round(33.7 + 12.1 + 40.3 + 13.9, 1) == 100.0                       # COVIP 2025 via First Cisl
assert [round(x) for x in (33.7, 40.3, 12.1, 13.9)] == [34, 40, 12, 14] and 34 + 40 + 12 + 14 == 100
assert round(33.7 / 100 * 3, 2) == 1.01                                   # "1 su 3"
assert round(Bv - A, -3) == 66000

N = 8; s = []
im, d, fg = frame(0, N, True)
d.text((80, 170), "QUIZ · FONDO PENSIONE", font=KICK, fill=GOLD)
y = block(d, 80, 225, "1 iscritto su 3 è nel garantito. L'hai scelto tu?", f("InterDisplay-Bold.otf", 98), CREAM, 920, 1.1) + 30
y = block(d, 80, y, "La tua linea è:", B, (200, 208, 220), 920) + 25
for lab in ["A)  Garantita", "B)  Bilanciata o azionaria", "C)  Non lo so"]:
    d.rounded_rectangle([80, y, W - 80, y + 95], radius=28, outline=GOLD, width=4)
    d.text((120, y + 47), lab, font=f("Inter-SemiBold.otf", 46), fill=CREAM, anchor="lm"); y += 113
d.text((W - 80, H - 265), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(src(im, "Fonte: COVIP, Relazione per il 2025 (giugno 2026), via First Cisl «Futuro Attuale» n. 46: 33,7% degli iscritti nei comparti garantiti.", True))

s.append(src(slide("I dati", "Dove sono i soldi degli iscritti",
    "Ogni 100 iscritti ai fondi pensione in Italia:", 1, N,
    box="Garantito: 34\nObbligazionario: 12\nBilanciato: 40\nAzionario: 14"),
    "Fonti: COVIP 2025 via First Cisl (33,7%, 12,1%, 40,3%, 13,9%); il 13,9% azionario anche su Teleborsa, 10/6/2026. Arrotondati."))

s.append(src(slide("Perché", "Spesso non è una scelta",
    "Chi aderiva con il silenzio-assenso, senza indicare la linea, finiva nel garantito. Dal 1° luglio 2026 (Legge di bilancio 2026) ci sono percorsi legati all'età.", 2, N,
    box="Nuovi iscritti nel garantito: 45% nel 2018, 19,3% nel 2025."),
    "Fonti: First Cisl, «Futuro Attuale» n. 46, luglio 2026; COVIP via Milano Finanza, 28/11/2026."))

s.append(src(slide("Il concetto", "Il rischio di non rischiare",
    "Il ribasso di un anno è il rischio che vedi. Arrivare alla pensione con meno soldi è quello che non vedi, perché si accumula piano.", 3, N,
    box="Tra 1 anno conta quanto scende.\nTra 30 anni conta quanto cresce."),
    "Concetto didattico: rischio di breve periodo (oscillazioni) contro rischio di lungo periodo (capitale finale più basso)."))

s.append(src(slide("10 anni di numeri", "Più azioni, più rendimento (finora)",
    "Da fine 2015 a fine 2025, in media all'anno:", 4, N,
    box="Linee con più azioni: circa 5%\nTFR: 2,5%"),
    "Fonte: COVIP, Relazione per il 2025, via Teleborsa (10/6/2026, 13:05). I rendimenti passati non sono garantiti."))

s.append(src(slide("Esempio in euro", "150 € al mese per 35 anni",
    "Versi in tutto 63.000 €. Con un rendimento costante ogni anno:", 5, N,
    box="al 2,5%: circa 100.000 €\nal 5%: circa 166.000 €"),
    "Ipotetico: versamenti a fine mese, rendimento costante, prima di tasse e costi. 2,5% e 5% = medie 2015-2025 (TFR, linee azionarie)."))

s.append(src(slide("Da fare", "3 domande in 5 minuti",
    "1. Area riservata del fondo: in che linea sei?\n2. Quanti anni ti mancano alla pensione?\n3. Se il saldo scendesse del 20% in un anno, resteresti fermo?", 6, N,
    box="Pochi anni o niente nervi: il garantito può avere senso. Molti anni: chiediti se lo hai scelto tu."),
    "Le condizioni della garanzia e le regole per cambiare linea sono nella Nota informativa del tuo fondo."))

im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "La linea del fondo pensione è una scelta. Falla tu.", T, CREAM, 920, 1.15) + 50
y = block(d, 80, y, "Regalo: \"Fondo pensione: la tua linea è giusta? Il controllo in 10 minuti\" (PDF).", B, (200, 208, 220), 920) + 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts")
cap = open(os.path.join(P, SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(P); save(SLUG, s, cap)
