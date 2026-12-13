# Versione 2 del carosello "Da lunedì" (13/12/2026, richiesta di Jonny):
# stessi fatti e stessa grafica della v1, testi riscritti con frasi complete
# e collegate da una slide all'altra (vedi "Scrittura dei caroselli" in backlog/REGOLE_ZENITH.md).
import sys, os, shutil
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
SLUG = "2026-12-12_da_lunedi_v2"
V1 = "2026-12-12_da_lunedi"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im); y = H - 190
    for l in wrap(d, t, f("Inter-Regular.otf", 24), 920):
        d.text((80, y), l, font=f("Inter-Regular.otf", 24), fill=(150, 160, 180) if dark else (125, 125, 125)); y += 31
    return im

# --- Numeri (verificati sulle fonti, vedi fonti.txt: invariati rispetto alla v1)
CENSIS = 45            # % lavoratori 18-50 anni: "altre priorità", alla pensione ci penseranno più avanti
SMART0, SMART1, MESI = 3.5, 13.6, 40            # Thaler e Benartzi, JPE 2004
assert round(SMART1 / SMART0, 1) == 3.9

N = 8; s = []
im, d, fg = frame(0, N, True)
d.text((80, 250), "METODO IN 3 PASSI · RISPARMIO", font=KICK, fill=GOLD)
y = block(d, 80, 310, "“Da lunedì inizio a risparmiare.”", f("InterDisplay-Bold.otf", 108), CREAM, 920, 1.1) + 45
y = block(d, 80, y, "Quel lunedì non arriva mai: vediamo perché e come far partire il risparmio da solo.", B, (200, 208, 220), 920)
d.text((W - 80, H - 200), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(im)

s.append(src(slide("I dati", "Non sei l'unico a rimandare",
    "Quasi un lavoratore su due rinvia le scelte sulla pensione. Alla fine saprai impostare un risparmio che parte da solo, e il passo 3 è quello che quasi tutti saltano.", 1, N,
    box=f"Il {CENSIS}% dei lavoratori tra 18 e 50 anni dice: \"Ho altre priorità, alla pensione ci penserò più avanti.\""),
    "Fonte: 7° Rapporto Assogestioni-Censis, 23/6/2026, p. 11 (indagine Censis 2026), anche in AziendaBanca 23/6/2026."))

s.append(src(slide("Il motivo", "Per il futuro decidiamo bene, per l'oggi no",
    "Decidere per il futuro costa poco, perché la fatica è lontana. Quando quel giorno arriva, la fatica pesa di più e rimandi di nuovo.", 2, N,
    box="Gli economisti lo chiamano \"bias del presente\"."),
    "Fonte: F. Schilbach, MIT 14.13 Psychology and Economics, lezione 4 (2020), modello beta-delta."))

s.append(src(slide("La via d'uscita", "Allora decidi una volta sola, in anticipo",
    "Risparmiare è come la palestra: la fatica arriva subito, il beneficio dopo. Se scegli ogni mese, prima o poi la volontà cede. Una scelta fatta una volta sola, che poi va avanti da sé, invece regge.", 3, N,
    box="Non ti serve più volontà: ti serve averne bisogno meno spesso."),
    "Si chiama impegno preso in anticipo: la parte paziente di te decide per quella impaziente."))

s.append(src(slide("Passo 1", "Scegli adesso una cifra piccola",
    "Non serve la cifra ideale: basta una cifra che non ti pesi. Scrivila oggi, senza aspettare di \"aver capito quanto\".", 4, N,
    box="Meglio 50 € che partono che 300 € che rimandi."),
    "Esempio didattico. La cifra giusta dipende dalle tue spese, e prima viene il fondo emergenze."))

s.append(src(slide("Passo 2", "Poi fai partire il bonifico da solo",
    "Nell'home banking imposta un bonifico periodico mensile verso un conto separato o verso il tuo PAC. Come data scegli il giorno dopo l'accredito dello stipendio.", 5, N,
    box="Prima paghi te stesso, poi spendi quello che resta."),
    "Lo imposti una volta sola e puoi modificarlo o fermarlo quando vuoi dall'app della banca."))

s.append(src(slide("Passo 3 · quello che quasi tutti saltano", "Decidi oggi quanto alzarlo domani",
    "Scrivi adesso questa regola: \"A ogni aumento di stipendio alzo il bonifico.\" Così risparmi di più senza togliere nulla a quello che hai già.", 6, N,
    box=f"Con Save More Tomorrow (Usa) il risparmio medio è salito dal {SMART0:.1f}% al {SMART1:.1f}% dello stipendio in {MESI} mesi.".replace(".5%", ",5%").replace(".6%", ",6%")),
    "Fonte: Thaler e Benartzi, Journal of Political Economy, 2004. È uno studio su dipendenti Usa, non una promessa."))

im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Il lunedì giusto è quello che non dipende da te.", T, CREAM, 920, 1.15) + 50
y = block(d, 80, y, "In regalo il PDF \"Il risparmio che parte da solo: impostalo in 10 minuti\".", B, (200, 208, 220), 920) + 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
src(im, "Esempio didattico. Non è consulenza finanziaria.", dark=True)
s.append(im)

ALT = """Slide 1 su sfondo blu notte: "Metodo in 3 passi, risparmio". Titolo: "Da lunedì inizio a risparmiare." Sottotitolo: quel lunedì non arriva mai: vediamo perché e come far partire il risparmio da solo.
Slide 2: non sei l'unico a rimandare. Il 45% dei lavoratori tra 18 e 50 anni dice di avere altre priorità e che alla pensione penserà più avanti (Assogestioni-Censis 2026). Il passo 3 è quello che quasi tutti saltano.
Slide 3: per il futuro decidiamo bene, per l'oggi no. Decidere per il futuro costa poco; quando quel giorno arriva, rimandi di nuovo. Si chiama bias del presente.
Slide 4: allora decidi una volta sola, in anticipo. Risparmiare è come la palestra: la fatica arriva subito, il beneficio dopo. Non ti serve più volontà: ti serve averne bisogno meno spesso.
Slide 5: passo 1, scegli adesso una cifra piccola. Meglio 50 euro che partono che 300 euro che rimandi.
Slide 6: passo 2, fai partire il bonifico da solo: bonifico periodico mensile il giorno dopo l'accredito dello stipendio, verso un conto separato o il PAC. Prima paghi te stesso, poi spendi quello che resta.
Slide 7: passo 3, decidi oggi quanto alzarlo domani: a ogni aumento di stipendio alzi il bonifico. Con Save More Tomorrow il risparmio medio è salito dal 3,5% al 13,6% dello stipendio in 40 mesi (Thaler e Benartzi, 2004).
Slide 8 su sfondo blu notte: "Il lunedì giusto è quello che non dipende da te." Regalo PDF. Pulsanti: Commenta ZEN per il regalo; Salva e segui @zeni_thdigital. Esempio didattico, non è consulenza finanziaria.
"""

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts")
os.chdir(P)
os.makedirs(SLUG, exist_ok=True)
for fn in ["fonti.txt", "ganci.txt"]:
    shutil.copy(os.path.join(V1, fn), os.path.join(SLUG, fn))
open(os.path.join(SLUG, "alt.txt"), "w", encoding="utf-8").write(ALT)
open(os.path.join(SLUG, "stato.txt"), "w", encoding="utf-8").write(
    "bozza: versione 2 con testi scorrevoli, NON pubblicare in automatico (la v1 è già uscita il 12/12)\n")
cap = open(os.path.join(V1, "didascalia.txt"), encoding="utf-8").read()
save(SLUG, s, cap)
print("ok")
