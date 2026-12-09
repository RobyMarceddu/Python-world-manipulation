#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
 varianti_stringhe.py  --  Generatore didattico di varianti di una parola
===============================================================================

SCOPO DIDATTICO
---------------
Questo script serve a IMPARARE i metodi delle stringhe in Python
(upper, lower, capitalize, replace, strip, slicing, ecc.).

L'idea e' ispirata agli strumenti tipo "John the Ripper", che a partire
da una parola base generano tante varianti scritte in modo diverso.
Qui pero' NON craccliamo niente, NON tocchiamo password vere e NON
lavoriamo con hash: ci limitiamo a MANIPOLARE TESTO per capire come
funzionano i metodi delle stringhe.

In pratica: tu dai una parola (es. "python"), lo script ti mostra tante
versioni della stessa parola (PYTHON, Python, pyth0n, python2024, ...) e,
soprattutto, ti SPIEGA quale metodo di stringa ha usato per crearla.

E' pensato per chi e' alle prime armi: tanti commenti, codice semplice.
===============================================================================
"""


# ---------------------------------------------------------------------------
# 1) VARIANTI DI MAIUSCOLE / MINUSCOLE
# ---------------------------------------------------------------------------
def varianti_maiuscole(parola):
    """
    Restituisce una lista di varianti che cambiano solo maiuscole/minuscole.

    Metodi di stringa usati:
      - .lower()       -> tutto minuscolo      "python" -> "python"
      - .upper()       -> tutto maiuscolo      "python" -> "PYTHON"
      - .capitalize()  -> prima lettera grande "python" -> "Python"
      - .title()       -> inizio parola grande "ciao mondo" -> "Ciao Mondo"
      - .swapcase()    -> inverte i casi        "PyThOn" -> "pYtHoN"
    """
    risultati = []

    risultati.append(parola.lower())       # minuscolo
    risultati.append(parola.upper())       # MAIUSCOLO
    risultati.append(parola.capitalize())  # Prima lettera maiuscola
    risultati.append(parola.title())       # Iniziali Maiuscole
    risultati.append(parola.swapcase())    # iNVERTE i CASI

    return risultati


# ---------------------------------------------------------------------------
# 2) AGGIUNTA DI NUMERI E ANNI IN CODA (concatenazione di stringhe)
# ---------------------------------------------------------------------------
def varianti_con_suffisso(parola):
    """
    Aggiunge in coda alla parola alcuni numeri e anni molto comuni.

    Concetto usato: la CONCATENAZIONE con l'operatore +
    Due stringhe si uniscono: "python" + "123" -> "python123"

    Nota: un numero (int) va prima trasformato in stringa con str(),
    altrimenti Python non ti lascia fare stringa + numero.
    """
    # Piccole liste di suffissi "classici" che la gente aggiunge spesso.
    numeri = ["1", "123", "!", "01"]
    anni = ["2023", "2024", "2025"]

    risultati = []

    # Per ogni suffisso, lo attacco in fondo alla parola.
    for suffisso in numeri + anni:
        # parola + suffisso: entrambi sono stringhe, quindi li posso sommare.
        risultati.append(parola + suffisso)

    return risultati


# ---------------------------------------------------------------------------
# 3) SOSTITUZIONI "LEET" (il metodo .replace())
# ---------------------------------------------------------------------------
def variante_leet(parola):
    """
    Trasforma la parola in stile "leet speak", sostituendo alcune lettere
    con numeri o simboli che gli assomigliano:
        a -> @     e -> 3     o -> 0     i -> 1     s -> 5

    Metodo di stringa usato: .replace(vecchio, nuovo)
    Esempio: "casa".replace("a", "@") -> "c@s@"

    Importante: .replace() NON modifica la stringa originale (in Python
    le stringhe sono immutabili). Restituisce una NUOVA stringa, quindi
    ogni volta riassegnamo il risultato alla variabile.
    """
    # Lavoriamo in minuscolo cosi' le sostituzioni funzionano sicuramente.
    testo = parola.lower()

    # Applico una sostituzione dopo l'altra.
    # Ogni .replace() produce una nuova stringa che rimetto in 'testo'.
    testo = testo.replace("a", "@")
    testo = testo.replace("e", "3")
    testo = testo.replace("o", "0")
    testo = testo.replace("i", "1")
    testo = testo.replace("s", "5")

    return testo


# ---------------------------------------------------------------------------
# 4) ESEMPI DI SLICING (fette di stringa) E ALTRI METODI
# ---------------------------------------------------------------------------
def varianti_slicing(parola):
    """
    Mostra lo SLICING, cioe' come prendere "fette" di una stringa.

    Sintassi:  stringa[inizio:fine]
      - parola[:3]   -> dai primi 3 caratteri   "python"[:3]  -> "pyt"
      - parola[-3:]  -> ultimi 3 caratteri       "python"[-3:] -> "hon"
      - parola[::-1] -> la parola al contrario    "python"[::-1]-> "nohtyp"

    In piu' usiamo:
      - len(parola)        -> lunghezza della stringa
      - parola[0]          -> primo carattere (indice 0)
    """
    risultati = []

    # Parola scritta al contrario (passo -1 = scorri all'indietro).
    risultati.append(parola[::-1])

    # Solo i primi 3 caratteri (se la parola e' piu' corta, prende quel che c'e').
    risultati.append(parola[:3])

    # Solo gli ultimi 3 caratteri.
    risultati.append(parola[-3:])

    return risultati


# ---------------------------------------------------------------------------
# 5) FUNZIONE PRINCIPALE: mette tutto insieme
# ---------------------------------------------------------------------------
def genera_varianti(parola):
    """
    Prende la parola base e restituisce una lista di tutte le varianti,
    ognuna con una piccola etichetta che dice quale metodo e' stato usato.

    Usiamo .strip() all'inizio per PULIRE l'input: toglie spazi e
    "a capo" prima e dopo la parola, cosi' "  python  " diventa "python".
    """
    # .strip() rimuove spazi/invisibili all'inizio e alla fine.
    parola = parola.strip()

    # Se dopo la pulizia non e' rimasto niente, avvisiamo e usciamo.
    if parola == "":
        return []

    # Lista di coppie (etichetta, variante). L'etichetta e' solo per spiegare.
    coppie = []

    # --- maiuscole/minuscole ---
    for v in varianti_maiuscole(parola):
        coppie.append(("maiuscole/minuscole", v))

    # --- suffissi numeri/anni ---
    for v in varianti_con_suffisso(parola):
        coppie.append(("suffisso (concatenazione +)", v))

    # --- leet con replace ---
    coppie.append(("leet (.replace)", variante_leet(parola)))

    # --- slicing ---
    for v in varianti_slicing(parola):
        coppie.append(("slicing [inizio:fine]", v))

    # Togliamo i doppioni mantenendo l'ordine di apparizione.
    gia_viste = set()
    uniche = []
    for etichetta, variante in coppie:
        if variante not in gia_viste:
            gia_viste.add(variante)
            uniche.append((etichetta, variante))

    return uniche


# ---------------------------------------------------------------------------
# 6) PROGRAMMA: chiede una parola e stampa le varianti
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print(" Generatore didattico di varianti (stile wordlist)")
    print(" Scopo: imparare i metodi delle stringhe in Python")
    print("=" * 60)

    # input() legge quello che scrive l'utente (sempre come stringa).
    parola = input("\nScrivi una parola di base (es. python): ")

    varianti = genera_varianti(parola)

    if not varianti:
        print("\nNon hai scritto nessuna parola valida. Riprova!")
        return

    print("\nEcco le varianti generate:\n")

    # enumerate(..., start=1) ci da' un contatore che parte da 1.
    for numero, (etichetta, variante) in enumerate(varianti, start=1):
        # Stampo numero, variante e il metodo usato, incolonnati.
        print(f"{numero:>3}. {variante:<20}  <- {etichetta}")

    print(f"\nTotale varianti: {len(varianti)}")
    print("\nOgni riga mostra QUALE metodo di stringa l'ha creata. "
          "Prova a cambiare parola!")


# Questo blocco fa partire main() solo se esegui direttamente il file.
if __name__ == "__main__":
    main()
