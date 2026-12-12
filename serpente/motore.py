"""Esegue il codice del giocatore in un processo separato e lo valuta."""

from __future__ import annotations

import asyncio
import io
import json
import re
import sys
import tempfile
import tokenize
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

TIMEOUT = 4.0
MARCATORE = "\x00SERPENTE\x00"

# Script eseguito nel processo figlio: esegue il codice, poi i casi di test.
HARNESS = r'''
import ast, contextlib, io, json, sys, traceback
MARCATORE = "\x00SERPENTE\x00"
src = open(sys.argv[1], encoding="utf-8").read()
casi = ast.literal_eval(open(sys.argv[2], encoding="utf-8").read())
out = io.StringIO()
risultato = {"stdout": "", "errore": None, "test": []}

def info_errore(e):
    riga = getattr(e, "lineno", None) if isinstance(e, SyntaxError) else None
    if riga is None:
        for fr in traceback.extract_tb(e.__traceback__):
            if fr.filename == "tuo_codice.py":
                riga = fr.lineno
    return {"tipo": type(e).__name__, "msg": str(e) if not isinstance(e, SyntaxError) else (e.msg or ""), "riga": riga}

ns = {"__name__": "__main__"}
try:
    codice = compile(src, "tuo_codice.py", "exec")
    with contextlib.redirect_stdout(out):
        exec(codice, ns)
except BaseException as e:
    risultato["errore"] = info_errore(e)
risultato["stdout"] = out.getvalue()[:20000]

if risultato["errore"] is None:
    for espr, atteso in casi:
        solleva = isinstance(atteso, tuple) and len(atteso) == 2 and atteso[0] == "__solleva__"
        voce = {"espr": espr, "atteso": f"solleva {atteso[1]}" if solleva else repr(atteso),
                "ok": False, "ottenuto": None, "errore": None}
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                v = eval(espr, ns)
            voce["ottenuto"] = repr(v)
            voce["ok"] = not solleva and (v == atteso and type(v) is type(atteso))
        except BaseException as e:
            if solleva:
                voce["ottenuto"] = f"solleva {type(e).__name__}"
                voce["ok"] = any(c.__name__ == atteso[1] for c in type(e).__mro__)
            else:
                voce["errore"] = info_errore(e)
        risultato["test"].append(voce)

sys.__stdout__.write(MARCATORE + json.dumps(risultato))
'''

SPIEGAZIONI = {
    "SyntaxError": "Errore di scrittura: Python non capisce la frase. Controlla parentesi, virgolette e i due punti ':'.",
    "IndentationError": "Indentation sbagliata: il codice dentro if/for/def va indentato di 4 spazi (Tab).",
    "TabError": "Hai mischiato Tab e spazi nell'indentation: usa sempre lo stesso.",
    "NameError": "Stai usando un nome che Python non conosce: errore di battitura o variabile non ancora creata?",
    "TypeError": "Tipi incompatibili: es. sommare testo e numero (\"3\" + 1) o chiamare una funzione con argomenti sbagliati.",
    "ZeroDivisionError": "Hai diviso per zero: nemmeno Python ci riesce!",
    "IndexError": "Indice fuori dalla lista: ricorda che si conta da 0 e l'ultimo è len(lista) - 1.",
    "KeyError": "Questa chiave non esiste nel dizionario. Usa .get() o controlla con 'in'.",
    "ValueError": "Valore non valido: es. int(\"ciao\") non si può convertire in numero.",
    "AttributeError": "Questo oggetto non ha quell'attributo o metodo: controlla il nome (e self.).",
    "UnboundLocalError": "Usi una variabile prima di averle dato un valore dentro la funzione.",
    "RecursionError": "La funzione chiama se stessa all'infinito.",
    "EOFError": "In questo gioco input() non serve: i valori arrivano già nelle variabili o nei parametri.",
    "Timeout": "Il programma ci mette troppo: probabilmente un ciclo infinito! Controlla che la condizione del while diventi falsa.",
}


TRADUZIONI = [
    (r"'(.)' was never closed", r"la parentesi '\1' non è mai stata chiusa"),
    (r"unterminated string literal.*", "stringa non chiusa: manca una virgoletta"),
    (r"unterminated triple-quoted string literal.*", "stringa con tripla virgoletta non chiusa"),
    (r"expected ':'", "mancano i due punti ':' alla fine della riga"),
    (r"invalid syntax\. Perhaps you forgot a comma\?", "sintassi non valida: forse manca una virgola?"),
    (r"invalid syntax\. Maybe you meant '==' or ':=' instead of '='\?", "sintassi non valida: per confrontare si usa '==', non '='"),
    (r"invalid syntax", "sintassi non valida"),
    (r"expected an indented block after '(\w+)' statement on line (\d+)",
     r"dopo '\1' alla riga \2 il codice va indentato (4 spazi)"),
    (r"expected an indented block after function definition on line (\d+)",
     r"il corpo della funzione (riga \1) va indentato di 4 spazi"),
    (r"unexpected indent", "indentation inaspettata: questa riga ha spazi in più all'inizio"),
    (r"unindent does not match any outer indentation level", "l'indentation non corrisponde a nessun livello: controlla gli spazi"),
    (r"name '(\w+)' is not defined. Did you mean: '(\w+)'\?", r"il nome '\1' non esiste. Forse intendevi '\2'?"),
    (r"name '(\w+)' is not defined", r"il nome '\1' non esiste (variabile non creata o scritta male?)"),
    (r'can only concatenate str \(not "(\w+)"\) to str', r"puoi unire una stringa solo con un'altra stringa, non con un '\1'. Usa str() o una f-string"),
    (r"unsupported operand type\(s\) for (.+): '(\w+)' and '(\w+)'", r"non puoi usare \1 tra un '\2' e un '\3'"),
    (r"'(\w+)' object is not callable", r"un '\1' non si può chiamare con le parentesi ()"),
    (r"([\w.]+)\(\) missing (\d+) required positional argument.*", r"a \1() manca \2 argomento obbligatorio"),
    (r"([\w.]+)\(\) takes (\d+) positional arguments? but (\d+) (?:was|were) given", r"\1() vuole \2 argomenti ma ne ha ricevuti \3 (hai dimenticato self?)"),
    (r"list index out of range", "indice fuori dalla lista"),
    (r"string index out of range", "indice fuori dalla stringa"),
    (r"division by zero", "divisione per zero"),
    (r"invalid literal for int\(\) with base 10: (.+)", r"\1 non si può convertire in numero intero"),
    (r"'(\w+)' object has no attribute '(\w+)'", r"un '\1' non ha l'attributo '\2'"),
    (r"cannot access local variable '(\w+)'.*", r"usi la variabile '\1' prima di assegnarle un valore"),
    (r"EOF when reading a line", "input() non è disponibile qui"),
    (r"Missing parentheses in call to 'print'.*", "a print servono le parentesi: print(...)"),
    (r"'return' outside function", "return si può usare solo dentro una funzione (def)"),
]


def traduci(msg: str) -> str:
    for regex, it in TRADUZIONI:
        m = re.fullmatch(regex, msg.strip())
        if m:
            return m.expand(it)
    return msg


@dataclass
class Esito:
    ok: bool
    stdout: str = ""
    errore: dict | None = None
    test: list = field(default_factory=list)
    regole: list = field(default_factory=list)   # messaggi delle regole non rispettate
    atteso: str | None = None                    # per i livelli a output


def senza_commenti(codice: str) -> str:
    """Toglie i commenti (per controllare richiede/vietato)."""
    try:
        toks = [t for t in tokenize.generate_tokens(io.StringIO(codice).readline) if t.type != tokenize.COMMENT]
        return tokenize.untokenize(toks)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return "\n".join(l.split("#", 1)[0] for l in codice.splitlines())


def normalizza(testo: str) -> str:
    return "\n".join(r.rstrip() for r in testo.strip("\n").splitlines()).strip("\n")


async def esegui(codice: str, livello: dict) -> Esito:
    casi = livello.get("casi", [])
    with tempfile.TemporaryDirectory(prefix="serpente-") as d:
        d = Path(d)
        (d / "tuo_codice.py").write_text(codice, encoding="utf-8")
        (d / "casi.txt").write_text(repr(casi), encoding="utf-8")
        (d / "harness.py").write_text(HARNESS, encoding="utf-8")
        proc = await asyncio.create_subprocess_exec(
            sys.executable, "-I", "-X", "utf8", str(d / "harness.py"), str(d / "tuo_codice.py"), str(d / "casi.txt"),
            stdin=asyncio.subprocess.DEVNULL, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE, cwd=d,
        )
        try:
            out, err = await asyncio.wait_for(proc.communicate(), TIMEOUT)
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()
            return Esito(False, errore={"tipo": "Timeout", "msg": f"fermato dopo {TIMEOUT:.0f} secondi", "riga": None})

    testo = out.decode("utf-8", "replace")
    if MARCATORE not in testo:
        return Esito(False, stdout=testo, errore={"tipo": "Crash", "msg": err.decode("utf-8", "replace")[-500:], "riga": None})
    dati = json.loads(testo.split(MARCATORE, 1)[1])
    esito = Esito(False, stdout=dati["stdout"], errore=dati["errore"], test=dati["test"])

    pulito = senza_commenti(codice)
    for regex, msg in livello.get("richiede", []):
        if not re.search(regex, pulito):
            esito.regole.append(msg)
    for regex, msg in livello.get("vietato", []):
        if re.search(regex, pulito):
            esito.regole.append(msg)

    if esito.errore:
        return esito
    if "stdout" in livello:
        esito.atteso = livello["stdout"]
        giusto = normalizza(esito.stdout) == normalizza(livello["stdout"])
    else:
        giusto = bool(esito.test) and all(t["ok"] for t in esito.test)
    esito.ok = giusto and not esito.regole
    return esito


def _differenza(o: str, a: str) -> str | None:
    """Spiega in italiano perché la riga o non è uguale alla riga a (None se sono troppo diverse)."""
    lettere = lambda s: "".join(c for c in s if c.isalnum())
    if lettere(o).lower() != lettere(a).lower():
        senza = lambda s: unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()
        if senza(o) == senza(a) and len(o.split()) == len(a.split()):
            wo, wa = next((x, y) for x, y in zip(o.split(), a.split()) if x != y)
            return f"accento: hai scritto '{wo}', serve '{wa}' (usa il tasto con l'accento)"
        return None
    problemi = []
    if lettere(o) != lettere(a):
        diverse = [(wo, wa) for wo, wa in zip(o.split(), a.split()) if lettere(wo) != lettere(wa)]
        if diverse:
            wo, wa = diverse[0]
            problemi.append(f"maiuscole: hai scritto '{lettere(wo)}', serve '{lettere(wa)}'")
        else:
            problemi.append("maiuscole e minuscole")
    segni = lambda s: [c for c in s if not c.isalnum() and c != " "]
    mancano = [c for c in dict.fromkeys(segni(a)) if segni(a).count(c) > segni(o).count(c)]
    troppi = [c for c in dict.fromkeys(segni(o)) if segni(o).count(c) > segni(a).count(c)]
    if mancano:
        problemi.append(f"manca {' '.join(mancano)}")
    if troppi:
        problemi.append(f"c'è in più {' '.join(troppi)}")
    if o.count(" ") < a.count(" "):
        problemi.append("manca uno spazio (controlla dopo le virgole)")
    elif o.count(" ") > a.count(" "):
        problemi.append("c'è uno spazio di troppo")
    return "; ".join(problemi) or "controlla lettera per lettera"


def suggerimenti(ottenuto: str, atteso: str) -> list[str]:
    """Consigli concreti quando l'output non coincide con quello atteso."""
    o = normalizza(ottenuto).splitlines()
    a = normalizza(atteso).splitlines()
    if not o:
        return []
    consigli = []
    if len(o) != len(a):
        if len(o) > len(a):
            consigli.append(f"Hai stampato {len(o)} righe, ne serv{'e' if len(a) == 1 else 'ono'} {len(a)}: "
                            "togli i print in più (anche quelli di prova!).")
        else:
            consigli.append(f"Hai stampato {len(o)} rig{'a' if len(o) == 1 else 'he'}, ne servono {len(a)}.")
        if all(r in o for r in a):
            consigli.append("Le righe giuste ci sono già: devi solo togliere le altre.")
            return consigli
    for i, ra in enumerate(a):
        candidati = [o[i]] if len(o) == len(a) else o
        if ra in candidati:
            continue
        diffs = [d for d in (_differenza(ro, ra) for ro in candidati) if d]
        if diffs:
            consigli.append(f"Riga {i + 1}: {min(diffs, key=lambda d: d.count(';'))}.")
    if not consigli:
        consigli.append("Confronta lettera per lettera: l'output deve essere identico, maiuscole, spazi e punteggiatura compresi.")
    return consigli


def spiega(errore: dict) -> str:
    return SPIEGAZIONI.get(errore["tipo"], "Qualcosa è andato storto: leggi il messaggio e la riga indicata.")


def _controlla_domanda(dove: str, d: dict, male: list) -> None:
    """Controlli statici di una domanda a scelta multipla."""
    for k in ("domanda", "snippet", "opzioni", "giusta", "spiegazione"):
        if k not in d:
            male.append((dove, f"manca il campo {k}"))
            return
    if not 0 <= d["giusta"] < len(d["opzioni"]):
        male.append((dove, "indice della risposta giusta fuori dalle opzioni"))
    if len(set(d["opzioni"])) != len(d["opzioni"]):
        male.append((dove, "opzioni ripetute"))
    if any("\n" in o for o in d["opzioni"]):
        male.append((dove, "un'opzione va a capo"))


async def _verifica_stampa(dove: str, d: dict, male: list) -> None:
    """Esegue lo snippet: deve stampare la risposta giusta (o sollevare l'errore indicato)."""
    giusta = d["opzioni"][d["giusta"]]
    e = await esegui(d["snippet"], {"stdout": giusta})
    if e.errore:
        if not (giusta == e.errore["tipo"] or giusta.startswith("Error") or giusta.startswith(e.errore["tipo"])):
            male.append((dove, f"lo snippet solleva {e.errore['tipo']}: {e.errore['msg']}"))
        return
    if not e.ok:
        male.append((dove, f"lo snippet stampa {e.stdout!r}, la risposta giusta dice {giusta!r}"))
        return
    for i, o in enumerate(d["opzioni"]):
        if i != d["giusta"] and normalizza(o) == normalizza(e.stdout):
            male.append((dove, f"anche l'opzione {i} coincide con l'output"))


def valida_livelli():
    """Controllo di sviluppo su tutto il percorso.

    - ogni soluzione deve superare il proprio livello e ogni codice iniziale deve fallire
    - le domande con stampa=True devono stampare esattamente la risposta giusta
    """
    from .livelli import tutti_i_livelli

    async def go():
        male = []
        for _, l in tutti_i_livelli():
            if l["tipo"] == "codice":
                e = await esegui(l["soluzione"], l)
                if not e.ok:
                    male.append((l["id"], e))
                e0 = await esegui(l["codice"], l)
                if e0.ok:
                    male.append((l["id"], "il codice iniziale passa già!"))
            elif l["tipo"] == "quiz":
                _controlla_domanda(l["id"], l, male)
                if l.get("stampa"):
                    await _verifica_stampa(l["id"], l, male)
            elif l["tipo"] == "esame":
                for i, d in enumerate(l["domande"]):
                    _controlla_domanda(f"{l['id']}#{i}", d, male)
                    if d.get("stampa"):
                        await _verifica_stampa(f"{l['id']}#{i}", d, male)
        return male

    return asyncio.run(go())
