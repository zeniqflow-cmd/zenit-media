"""Risposta personale del Metodo Zen #20 (carte regalo): quanti sabati restano prima della scadenza.
Uso: python3 tools/risposta_sabati.py GG/MM/AAAA [--oggi GG/MM/AAAA]     (solo mese: usa l'ultimo giorno del mese, MM/AAAA)
Conta i sabati da domani fino al giorno di scadenza compreso. Il promemoria e' un mese prima."""
import sys, calendar
from datetime import date, timedelta, datetime
from zoneinfo import ZoneInfo


def leggi(s):
    p = [int(x) for x in s.split("/")]
    return date(p[1], p[0], calendar.monthrange(p[1], p[0])[1]) if len(p) == 2 else date(p[2], p[1], p[0])


def sabati(oggi, fine): return sum((oggi + timedelta(d)).weekday() == 5 for d in range(1, (fine - oggi).days + 1))


def mese_prima(d):
    a, m = (d.year, d.month - 1) if d.month > 1 else (d.year - 1, 12)
    return date(a, m, min(d.day, calendar.monthrange(a, m)[1]))


if __name__ == "__main__":
    fine = leggi(sys.argv[1])
    oggi = leggi(sys.argv[3]) if len(sys.argv) > 3 else datetime.now(ZoneInfo("Europe/Rome")).date()
    f = lambda d: d.strftime("%d/%m/%Y"); n = sabati(oggi, fine); p = mese_prima(fine)
    if fine < oggi: print("Quella data è già passata: prova comunque a chiedere al negozio e a leggere le condizioni della carta.")
    else:
        quanti = "nessun sabato" if n == 0 else "1 sabato" if n == 1 else f"{n} sabati"
        prom = f"Metti il promemoria il {f(p)}" if p > oggi else "Manca meno di un mese: scegli già questa settimana cosa comprare"
        print(f"Hai {quanti} per usarla, fino al {f(fine)}. {prom}, e parti da ciò che avresti comprato comunque. "
              "Conteggio indicativo. Esempio didattico. Non è consulenza finanziaria.")
