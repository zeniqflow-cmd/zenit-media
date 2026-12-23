# Calcolo per le risposte personali ai commenti "ZEN + importo e anni" (Reel #13, tasso fisso, variabile o con tetto).
# Uso: python3 tools/risposta_tasso.py 150000 25   -> testo pronto per la risposta
# Tassi d'esempio (3% e 5%), non offerte ne' previsioni: servono a vedere di quanto cambia la rata con 2 punti in piu'.
import sys

BASE, SALITO = 3.0, 5.0


def rata(capitale, tasso, anni):
    i = tasso / 1200
    return capitale * i / (1 - (1 + i) ** (-anni * 12))


def euro(x): return f"{round(x):,}".replace(",", ".") + " €"


def risposta(capitale, anni):
    a, b = rata(capitale, BASE, anni), rata(capitale, SALITO, anni)
    return (f"Con {euro(capitale)} in {anni} anni, a un tasso d'esempio del 3% la rata è circa {euro(a)}; "
            f"se il tasso salisse al 5% diventerebbe circa {euro(b)}, cioè {euro(round(b) - round(a))} in più al mese. "
            "La domanda da farti: quella rata più alta la reggi? "
            "Calcolo indicativo. Esempio didattico. Non è consulenza finanziaria.")


if __name__ == "__main__":
    print(risposta(float(sys.argv[1].replace(".", "").replace(",", ".")), int(sys.argv[2])))
