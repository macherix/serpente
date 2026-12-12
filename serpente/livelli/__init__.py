"""Il percorso di gioco: sezioni -> unità (mondi) -> livelli.

Come su Duolingo, il percorso va dalle basi fino al livello delle
certificazioni del Python Institute:

  Sezione 1  Principiante   basi assolute + checkpoint
  Sezione 2  Intermedio     programma PCEP-30-02 + esame simulato
  Sezione 3  Esperto        programma PCAP-31-03 + esame simulato

Tipi di livello:
  - "codice": scrivi codice. Controllo con `stdout` (output esatto)
    oppure `casi` (lista di (espressione, valore atteso)); come valore atteso
    ("__solleva__", "NomeErrore") vuol dire che l'espressione deve sollevare
    quell'errore. `richiede` / `vietato`: lista di (regex, messaggio) sul
    codice senza commenti.
  - "quiz": domanda a scelta multipla su un pezzo di codice.
    Con "stampa": True l'output dello snippet deve essere la risposta giusta.
  - "esame": tante domande come i quiz, a tempo, soglia 70% (vedi esami.py).

Id di unità e livelli vengono assegnati qui in automatico ("5-3" = unità 5,
livello 3; gli esami si chiamano E1, E2, E3).
"""

from . import basi, esami, pcap, pcep

SEZIONI = [
    {
        "n": 1, "nome": "Principiante", "colore": "#50fa7b",
        "sottotitolo": "Le basi assolute: print, variabili, decisioni e cicli",
        "mondi": basi.MONDI + [esami.CHECKPOINT],
    },
    {
        "n": 2, "nome": "Intermedio", "colore": "#8be9fd", "cert": "PCEP",
        "sottotitolo": "Tutto il programma della certificazione PCEP-30-02",
        "mondi": pcep.MONDI + [esami.PCEP],
    },
    {
        "n": 3, "nome": "Esperto", "colore": "#bd93f9", "cert": "PCAP",
        "sottotitolo": "Il programma della certificazione PCAP-31-03",
        "mondi": pcap.MONDI + [esami.PCAP],
    },
]

MONDI = []
_n = 0
for _s in SEZIONI:
    for _m in _s["mondi"]:
        _m["sezione"] = _s["n"]
        if not _m.get("esame"):
            _n += 1
            _m["id"] = _n
            for _i, _l in enumerate(_m["livelli"], 1):
                _l["id"] = f"{_n}-{_i}"
        MONDI.append(_m)

_TUTTI = [(m, l) for m in MONDI for l in m["livelli"]]
_INDICE = {l["id"]: i for i, (_, l) in enumerate(_TUTTI)}


def tutti_i_livelli():
    """Lista piatta (mondo, livello) nell'ordine di gioco."""
    return _TUTTI


def indice(livello_id: str) -> int:
    return _INDICE[livello_id]


def sezione_di(mondo: dict) -> dict:
    return SEZIONI[mondo["sezione"] - 1]


_ESAMI = [(i, l) for i, (_, l) in enumerate(_TUTTI) if l["tipo"] == "esame"]


def esami():
    """Lista (indice, livello) degli esami, nell'ordine."""
    return _ESAMI


# ------------------------------------------------------------------ domande
def domanda_di_quiz(livello: dict) -> dict:
    return {k: livello[k] for k in ("domanda", "snippet", "opzioni", "giusta", "spiegazione")}


def banca_domande() -> dict:
    """Tutte le domande a scelta multipla, per chiave: "5-1" (quiz) o "E2#7" (esame)."""
    banca = {}
    for m, l in _TUTTI:
        if l["tipo"] == "quiz":
            banca[l["id"]] = dict(domanda_di_quiz(l), fonte=l["titolo"], livello=l["id"])
        elif l["tipo"] == "esame":
            for i, d in enumerate(l["domande"]):
                banca[f"{l['id']}#{i}"] = dict(d, fonte=l["titolo"], livello=l["id"])
    return banca


# ------------------------------------------------------------------ ranghi
XP_TOTALE = sum(l["xp"] for _, l in _TUTTI)

_NOMI_RANGHI = [
    (0.00, "Uovo"),
    (0.02, "Serpentello"),
    (0.06, "Biscia"),
    (0.12, "Vipera"),
    (0.20, "Cobra"),
    (0.32, "Pitone"),
    (0.46, "Anaconda"),
    (0.62, "Basilisco"),
    (0.80, "Drago del Codice"),
]
RANGHI = [(round(f * XP_TOTALE, -1), n) for f, n in _NOMI_RANGHI]


def rango(xp: int):
    """Restituisce (nome, xp_inizio, xp_prossimo or None)."""
    nome, inizio, prossimo = RANGHI[0][1], 0, None
    for i, (soglia, n) in enumerate(RANGHI):
        if xp >= soglia:
            nome, inizio = n, int(soglia)
            prossimo = int(RANGHI[i + 1][0]) if i + 1 < len(RANGHI) else None
    return nome, inizio, prossimo
