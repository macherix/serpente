# SERPENTE

Gioco nel terminale per imparare Python, in italiano: un percorso in stile
Duolingo che parte da zero e arriva al livello delle certificazioni del
Python Institute (PCEP e PCAP).

## Il percorso

| Sezione | Unità | Contenuto | Traguardo |
|---|---|---|---|
| 1 · Principiante | 1-4 | print, variabili, tipi, if, cicli | Checkpoint (12 domande, 15 min) |
| 2 · Intermedio | 5-11 | numeri e basi (bin/oct/hex), operatori bit a bit e priorità, break/continue/else, liste e slicing, tuple, dizionari, stringhe, funzioni, scope, ricorsione, eccezioni | Esame simulato **PCEP-30-02** (33 domande, 40 min) |
| 3 · Esperto | 12-18 | moduli e pacchetti, Unicode e stringhe, classi, ereditarietà e MRO, eccezioni personalizzate, lambda/map/filter/closure/generatori, file | Esame simulato **PCAP-31-03** (43 domande, 65 min) |

124 livelli in tutto: livelli di codice (scrivi codice vero nell'editor),
quiz, boss di fine unità ed esami a tempo con soglia del 70%.

- **Salta qui**: gli esami si possono tentare sempre; superarne uno sblocca tutta la sezione.
- **Ripasso** (tasto `r`): 10 domande, prima quelle che hai sbagliato, poi a caso tra quelle già viste. +5 XP per risposta giusta.
- **Glossario** (tasto `g`, F6 nei livelli di codice): i termini tecnici in inglese con spiegazione in italiano, con ricerca.
- **Termini in inglese**: slicing, scope, closure, generator, subclass, override... restano in inglese come all'esame; le spiegazioni sono in italiano.
- **Esami PCEP e PCAP con le domande in inglese**, con le formule dell'esame vero ("What is the expected output of the following code?"); le spiegazioni restano in italiano.
- Se l'output è sbagliato il gioco dice cosa cambia: righe in più, maiuscole, spazi, punteggiatura, accenti.
- **Obiettivo del giorno**: 50 XP; la serie di giorni cresce solo se guadagni XP.
- Ranghi da Uovo a Drago del Codice, stelle per livello (3 senza aiuti e con pochi errori; negli esami 3 dal 95%).

## Installazione

**Linux e macOS** (serve Python 3.9 o più recente): incolla nel terminale

    curl -fsSL https://raw.githubusercontent.com/macherix/serpente/main/install.sh | sh

Il gioco si installa e parte subito. Le volte dopo basta scrivere:

    serpente

**Windows** (PowerShell, con Python installato da python.org):

    py -m pip install --user "serpente @ git+https://github.com/macherix/serpente"
    py -m serpente

I progressi restano sul dispositivo (`~/.local/share/serpente/progressi.json`):
su un dispositivo nuovo si parte da zero.

Per aggiornare il gioco basta rilanciare il comando di installazione: i progressi restano.

## Tasti

| Tasto | Azione |
|---|---|
| Su / Giù, Invio | Muoversi sul percorso, aprire un livello |
| Spazio | Torna al prossimo livello da fare |
| r | Ripasso |
| g / F6 | Glossario |
| F5 / Ctrl+R | Esegui il codice |
| F2 | Aiuto (-1 stella) |
| F3 | Soluzione (max 1 stella, premi due volte) |
| F4 | Riporta il codice all'inizio |
| 1-4 | Risposta nei quiz e negli esami (Invio per la domanda dopo) |
| Esc | Torna indietro (negli esami chiede conferma) |

## File

- `serpente/livelli/` — il percorso: `basi.py` (sezione 1), `pcep.py` (sezione 2), `pcap.py` (sezione 3), `esami.py` (le tre simulazioni), `glossario.py`. Gli id di unità e livelli sono assegnati in automatico da `__init__.py`.
- `serpente/motore.py` — esegue il codice in un processo separato (timeout 4 s), traduce gli errori, controlla anche gli errori sollevati (`("__solleva__", "ValueError")` come valore atteso)
- `serpente/app.py` + `serpente.tcss` — interfaccia (Textual)
- progressi salvati in `~/.local/share/serpente/progressi.json`

Controllo dei livelli (ogni soluzione deve passare, ogni codice iniziale deve fallire, e ogni quiz con `"stampa": True` deve stampare esattamente la risposta giusta):

    .venv/bin/python -c "from serpente.motore import valida_livelli; print(valida_livelli())"
