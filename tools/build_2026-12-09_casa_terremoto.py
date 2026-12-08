import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
SLUG = "2026-12-09_casa_terremoto"

def src(im, t, dark=False):
    d = ImageDraw.Draw(im); y = H - 190
    for l in wrap(d, t, f("Inter-Regular.otf", 24), 920):
        d.text((80, y), l, font=f("Inter-Regular.otf", 24), fill=(150, 160, 180) if dark else (125, 125, 125)); y += 31
    return im

# --- Numeri
assert round(18.4 / 35.3 * 100, 1) == 52.1 and abs(2.6 / 35.3 * 100 - 7.3) < .1        # ANIA
assert [round(x / 35686 * 100, 1) for x in (1815, 2009)] == [5.1, 5.6]                # IVASS
assert 10 * 12 == 120 and 100000 / 1000 == 100 and 124 - 100 == 24                     # esempi
assert round(150000 * .244) == 36600 and 150000 - 36600 == 113400
assert round(124 * .19) == 24

N = 8; s = []
im, d, fg = frame(0, N, True)
d.text((80, 170), "QUIZ · CASA E RISPARMI", font=KICK, fill=GOLD)
y = block(d, 80, 225, "Terremoto: meno di 1 casa su 10 è assicurata", f("InterDisplay-Bold.otf", 104), CREAM, 920, 1.1) + 30
y = block(d, 80, y, "Chi si copre spende in media 124 € l'anno. E la tua casa?", B, (200, 208, 220), 920) + 35
for lab in ["A)  Sì, è coperta", "B)  No, o non lo so"]:
    d.rounded_rectangle([80, y, W - 80, y + 105], radius=28, outline=GOLD, width=4)
    d.text((120, y + 52), lab, font=f("Inter-SemiBold.otf", 48), fill=CREAM, anchor="lm"); y += 127
d.text((W - 80, H - 265), "Scorri  →", font=BB, fill=GOLD, anchor="ra")
s.append(src(im, "Fonte: ANIA, dati al 31/3/2026 (via BrokerChannel e Facile.it). Terremoto e/o alluvione. Premio medio per abitazione, tasse escluse.", True))
s.append(src(slide("I dati", "Contro il fuoco sì, contro la terra no",
    "Ogni 100 abitazioni in Italia, quante sono assicurate?", 1, N,
    box="Incendio: 52\nTerremoto e/o alluvione: 7"),
    "Fonti: ANIA, 31/3/2026 (52,1% e 7,3%). IVASS, dati 2024, rischi contati separati: terremoto 5,6%, inondazione 5,1%."))
s.append(src(slide("L'equivoco", "«Ho già la polizza del mutuo»",
    "Con il mutuo è obbligatoria solo la copertura incendio e scoppio. Il terremoto di solito è una garanzia in più, da aggiungere.", 2, N,
    box="Solo il 17,5% delle polizze incendio sulla casa ha l'estensione catastrofi."),
    "Fonti: We Wealth, 18/11/2026; ANIA, dati al 31/3/2026 (via BrokerChannel e Facile.it)."))
s.append(src(slide("La regola", "Assicura ciò che ti rovinerebbe",
    "Telefono: 120 € l'anno per coprire un danno da 800 €.\n\nCasa: 124 € l'anno per coprire un danno da 150.000 €.", 3, N,
    box="La spesa è quasi uguale. Ma solo uno dei due danni ti cambia la vita."),
    "Esempio ipotetico; solo i 124 € sono un dato (media ANIA, tasse escluse). Il tuo prezzo dipende da zona e casa."))
s.append(src(slide("Il concetto", "In media ci perdi. Ma può avere senso",
    "Esempio: 1 probabilità su 1.000 l'anno di un danno da 100.000 €. Il costo medio è 100 € l'anno, la polizza ne costa 124.", 4, N,
    box="Paghi 24 € in più della media per non rischiare 100.000 € tutti insieme."),
    "Probabilità e danno ipotetici. Di norma una polizza costa più del danno medio: serve a togliere il rischio, non a guadagnare."))
s.append(src(slide("Attento", "Assicurato non vuol dire rimborsato al 100%",
    "Per il terremoto, in media il 24,4% della somma assicurata resta a carico del cliente privato. Su 150.000 €:", 5, N,
    box="a carico tuo: 36.600 €\ndalla polizza: 113.400 €"),
    "Fonte: IVASS, Rapporto 2026, tav. 6 (clienti retail). Nostro calcolo sulla media: nel tuo contratto può cambiare molto."))
s.append(src(slide("Da fare", "3 controlli in 5 minuti",
    "1. Cerca «terremoto» e «alluvione» tra le garanzie.\n2. Leggi franchigia, scoperto e limite di indennizzo.\n3. Cerca la zona sismica del tuo comune.", 6, N,
    box="Fisco: detrai il 19% del premio catastrofi (su 124 €, circa 24 €) se paghi in modo tracciabile."),
    "Fonte: Agenzia delle Entrate, guida 2025. Polizze dal 2018; oltre 120.000 € di reddito la detrazione cala fino a zero."))
im, d, fg = frame(7, N, True)
y = block(d, 80, 280, "Assicura ciò che ti rovinerebbe, non ciò che ti infastidisce.", T, CREAM, 920, 1.15) + 50
y = block(d, 80, y, "Regalo: \"La tua casa è coperta? Il controllo in 5 minuti\" (PDF).", B, (200, 208, 220), 920) + 60
for lab in ["Commenta ZEN per il regalo", "Salva e segui @zeni_thdigital"]:
    d.rounded_rectangle([80, y, W - 80, y + 100], radius=50, outline=GOLD, width=3)
    d.text((W // 2, y + 50), lab, font=BB, fill=CREAM, anchor="mm"); y += 125
s.append(im)
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts")
cap = open(os.path.join(P, SLUG, "didascalia.txt"), encoding="utf-8").read()
os.chdir(P); save(SLUG, s, cap)
