# Calcolo per le risposte personali ai commenti "ZEN + stipendio" (serie "Quanto ti presta la banca?").
# Uso: python3 tools/risposta_rata.py 1300            -> testo pronto per la risposta
#      python3 tools/risposta_rata.py 1300 --rate 150 -> toglie le rate che la persona paga gia'
# I TAEG medi e la data vanno aggiornati qui e in backlog/RISPOSTE_PERSONALI.md ogni mese (fonte: Banca d'Italia).
import sys

TAEG_MUTUO = 4.16      # % nuovi mutui casa, ottobre 2026 (Banca d'Italia, Banche e moneta 10/12/2026, provvisorio)
TAEG_CONSUMO = 10.84   # % nuovo credito al consumo, ottobre 2026 (stessa fonte)
MESE_DATI = "ottobre 2026"


def capitale(rata, taeg, anni):
    i = taeg / 1200; n = anni * 12
    return rata * (1 - (1 + i) ** -n) / i


def euro(x, passo=1):
    return f"{round(x / passo) * passo:,.0f}".replace(",", ".") + " €"


def risposta(netto, rate_gia=0.0):
    rata = netto / 3 - rate_gia
    if rata <= 0:
        return ("Con le rate che paghi già sei oltre un terzo dello stipendio: prima di chiedere altro, "
                "meglio chiudere una rata. Esempio didattico. Non è consulenza finanziaria.")
    return (f"Con {euro(netto)} netti la rata prudente arriva a circa {euro(rata, 10)} al mese (un terzo dello stipendio"
            + (", meno le rate che hai già" if rate_gia else "") + "). "
            f"Con il TAEG medio dei mutui di {MESE_DATI} ({str(TAEG_MUTUO).replace('.', ',')}%, Banca d'Italia) sono circa "
            f"{euro(capitale(rata, TAEG_MUTUO, 25), 1000)} di mutuo in 25 anni ({euro(capitale(rata, TAEG_MUTUO, 30), 1000)} in 30). "
            f"Ricorda l'anticipo: di solito un quinto della casa lo metti tu. La cifra vera la decide la banca. "
            f"Esempio didattico. Non è consulenza finanziaria.")


if __name__ == "__main__":
    netto = float(sys.argv[1].replace(".", "").replace(",", "."))
    gia = float(sys.argv[sys.argv.index("--rate") + 1]) if "--rate" in sys.argv else 0.0
    print(risposta(netto, gia))
