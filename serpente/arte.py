"""Arte ASCII: logo, mascotte e frasi."""

import random

from rich.text import Text

_LETTERE = {
    "S": ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
    "E": ["███████╗", "██╔════╝", "█████╗  ", "██╔══╝  ", "███████╗", "╚══════╝"],
    "R": ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"],
    "P": ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔═══╝ ", "██║     ", "╚═╝     "],
    "N": ["███╗   ██╗", "████╗  ██║", "██╔██╗ ██║", "██║╚██╗██║", "██║ ╚████║", "╚═╝  ╚═══╝"],
    "T": ["████████╗", "╚══██╔══╝", "   ██║   ", "   ██║   ", "   ██║   ", "   ╚═╝   "],
}

# Sfumatura che scorre in diagonale sul logo (verde -> azzurro -> viola -> ritorno)
_SFUMATURA = ["#50fa7b", "#4ef08f", "#4ce6a6", "#4adcbd", "#48d2d4", "#6fdcf0", "#8be9fd",
              "#9fc7fb", "#b0a8fa", "#bd93f9", "#b0a8fa", "#9fc7fb", "#8be9fd", "#6fdcf0",
              "#48d2d4", "#4adcbd", "#4ce6a6", "#4ef08f"]


def logo(parola: str = "SERPENTE", fase: int = 0) -> Text:
    righe = ["".join(_LETTERE[c][i] for c in parola) for i in range(6)]
    n = len(_SFUMATURA)
    t = Text(justify="center", no_wrap=True)
    for y, r in enumerate(righe):
        for x, ch in enumerate(r):
            if ch == "█":
                t.append(ch, style=f"bold {_SFUMATURA[(x // 3 + y - fase) % n]}")
            else:
                t.append(ch, style="#44475a")  # le ombre restano tenui
        t.append("\n")
    t.rstrip()
    return t


# Pitonino, la mascotte. EEEEE = occhi (5 caratteri), MM = bocca (2)
_PITONINO = r"""
         .-~~~~~~~~-.
        /   EEEEE    \
       |      MM      |~~<
        \.__________./
           \   \
   .________)   )________.
  /  ____________________)
 (  (___________________
  \______________________)
"""

_FACCE = {
    "normale": ("o   o", "‿ "),
    "felice": ("^   ^", "◡ "),
    "festa": ("★   ★", "▽ "),
    "triste": ("•   •", "︵"),
    "pensa": ("o   O", "~ "),
    "ko": ("x   x", "﹏"),
}


def pitonino(umore: str = "normale", colore: str = "#50fa7b") -> Text:
    occhi, bocca = _FACCE.get(umore, _FACCE["normale"])
    disegno = _PITONINO.replace("EEEEE", occhi).replace("MM", bocca).strip("\n")
    t = Text()
    for riga in disegno.splitlines():
        for ch in riga:
            if ch in "^★•xoO◡▽︵﹏‿":
                t.append(ch, style="bold #f8f8f2")
            elif ch == "<":
                t.append(ch, style="bold #ff5555")
            else:
                t.append(ch, style=colore)
        t.append("\n")
    return t


FRASI = {
    "vittoria": [
        "Ssssssuper! Codice perfetto!",
        "Sei un fulmine! Avanti cosi'!",
        "Pythonico! Mi fai venire la pelle d'oca... e ho le squame.",
        "Sssssplendido! Il prossimo livello ti aspetta.",
        "Boom! Anche Guido van Rossum applaudirebbe.",
    ],
    "errore": [
        "Ssss... quasi! Leggi l'errore, ti dice dove guardare.",
        "Gli errori sono indizi, non sconfitte.",
        "Anche i programmatori esperti vedono errori ogni giorno!",
        "Respira, rileggi la riga indicata, riprova.",
    ],
    "sbagliato": [
        "Il codice gira, ma il risultato non e' quello giusto. Confronta!",
        "Ci sei vicino: guarda la differenza tra atteso e ottenuto.",
        "Hmm, non ancora. Prova a seguire il codice riga per riga.",
    ],
    "quiz_no": [
        "Nope! Prova a eseguire il codice nella tua testa, riga per riga.",
        "Sbagliato, ma ora ne resta una in meno!",
        "Ssss... trappola! Rileggi con calma.",
    ],
}


def frase(tipo: str) -> str:
    return random.choice(FRASI[tipo]).replace("cosi'", "così").replace("e' ", "è ")


TROFEO = r"""
     ___________
    '._==_==_=_.'
    .-\:      /-.
   | (|:.     |) |
    '-|:.     |-'
      \::.    /
       '::. .'
         ) (
       _.' '._
      `-------´
"""
