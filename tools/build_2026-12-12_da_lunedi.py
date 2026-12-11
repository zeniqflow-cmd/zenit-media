import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
SLUG = "2026-12-12_da_lunedi"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im); y = H - 190
    for l in wrap(d, t, f("Inter-Regular.otf", 24), 920):
        d.text((80, y), l, font=f("Inter-Regular.otf", 24), fill=(150, 160, 180) if dark else (125, 125, 125)); y += 31
    return im

# --- Numeri (verificati sulle fonti, vedi fonti.txt)
CENSIS = 45            # % lavoratori 18-50 anni: "altre priorità", alla pensione ci penseranno più avanti (Censis 2026, p. 11)
assert 40 < CENSIS < 50                         # "quasi 1 su 2"
SMART0, SMART1, MESI = 3.5, 13.6, 40            # Thaler e Benartzi, JPE 2004
assert round(SMART1 / SMART0, 1) == 3.9         # quasi 4 volte
assert MESI // 12 == 3                          # poco più di 3 anni (4 aumenti di stipendio)

N = 8; s = []
im, d, fg = frame(0, N, True)
d.text((80, 250), "METODO IN 3 PASSI · RISPARMIO", font=KICK, fill=GOLD)
y = block(d, 80, 310, "“Da lunedì inizio a risparmiare.”", f("InterDisplay-Bold.otf", 108), CREAM, 920, 1.1) + 45
y = block(d, 80, y, "Perché quel lunedì non arriva mai. E come farlo arrivare da solo.", B, (200, 208, 220), 920)
d.text((W - 80, H - 200), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(im)

s.append(src(slide("Non sei l'unico", "Quasi 1 lavoratore su 2 rimanda",
    "Alla fine di questo carosello sai impostare un risparmio che parte da solo. Il passo 3 è quello che quasi tutti saltano.", 1, N,
    box="45% dei lavoratori 18-50 anni:\n\"ho altre priorità, alla pensione\nci penserò più avanti\""),
    "Fonte: 7° Rapporto Assogestioni-Censis, 23/6/2026, p. 11 (indagine Censis 2026), anche in AziendaBanca 23/6/2026."))

s.append(src(slide("Il concetto", "Paziente domani, impaziente oggi",
    "Decidere per il futuro costa poco: la fatica è lontana. Quando il futuro diventa oggi, la fatica pesa di più e rimandi. Di nuovo.", 2, N,
    box="Gli economisti lo chiamano\n\"bias del presente\"."),
    "Fonte: F. Schilbach, MIT 14.13 Psychology and Economics, lezione 4 (2020), modello beta-delta."))

s.append(src(slide("La via d'uscita", "Decidi una volta sola, prima",
    "Risparmiare è come la palestra: costo subito, beneficio dopo. La forza di volontà ogni mese perde. Una scelta presa una volta, e che poi va da sola, no.", 3, N,
    box="Non serve più volontà.\nServe meno bisogno di volontà."),
    "Impegno preso in anticipo: il \"tu\" paziente decide per il \"tu\" impaziente."))

s.append(src(slide("Passo 1", "Scegli una cifra piccola, adesso",
    "Non quella ideale: quella che non ti fa male. Scrivila adesso, non \"quando avrò capito quanto\".", 4, N,
    box="Meglio 50 € che partono\nche 300 € che rimandi."),
    "Esempio didattico. La cifra giusta dipende dalle tue spese: prima viene il fondo emergenze."))

s.append(src(slide("Passo 2", "Il bonifico parte da solo",
    "In home banking imposta un bonifico periodico mensile verso un conto separato (o il tuo PAC). Data: il giorno dopo l'accredito dello stipendio.", 5, N,
    box="Prima paghi te stesso.\nPoi spendi quello che resta."),
    "Lo imposti una volta. Puoi modificarlo o fermarlo quando vuoi dall'app della banca."))

s.append(src(slide("Passo 3 · quello che salti", "Decidi oggi l'aumento di domani",
    "Scrivi adesso: \"a ogni aumento di stipendio, alzo il bonifico\". Non togli nulla a quello che hai già.", 6, N,
    box="Save More Tomorrow (Usa):\nrisparmio medio dal 3,5%\nal 13,6% dello stipendio\nin 40 mesi"),
    "Fonte: Thaler e Benartzi, Journal of Political Economy, 2004. Studio su dipendenti Usa, non una promessa."))

im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Il lunedì giusto è quello che non dipende da te.", T, CREAM, 920, 1.15) + 50
y = block(d, 80, y, "Regalo: \"Il risparmio che parte da solo: impostalo in 10 minuti\" (PDF).", B, (200, 208, 220), 920) + 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts")
cap = open(os.path.join(P, SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(P); save(SLUG, s, cap)
print("ok")
