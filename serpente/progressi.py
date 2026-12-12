"""Salvataggio dei progressi in ~/.local/share/serpente/progressi.json."""

from __future__ import annotations

import json
import os
from datetime import date, timedelta
from pathlib import Path

from .livelli import esami, indice, tutti_i_livelli

CARTELLA = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share")) / "serpente"
FILE = CARTELLA / "progressi.json"

OBIETTIVO_GIORNALIERO = 50   # XP al giorno, come l'obiettivo di Duolingo


class Progressi:
    def __init__(self) -> None:
        self._vuoto()
        self.carica()

    def _vuoto(self) -> None:
        self.xp = 0
        self.stelle: dict[str, int] = {}
        self.bozze: dict[str, str] = {}
        self.serie = 0
        self.ultimo_giorno: str | None = None
        self.esecuzioni = 0
        self.punteggi: dict[str, float] = {}      # esame -> miglior percentuale (0..1)
        self.da_ripassare: list[str] = []         # chiavi di banca_domande() sbagliate
        self.xp_giorni: dict[str, int] = {}       # "2026-12-12" -> XP guadagnati quel giorno

    # --- file ---------------------------------------------------------
    def carica(self) -> None:
        try:
            d = json.loads(FILE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return
        validi = {l["id"] for _, l in tutti_i_livelli()}
        self.xp = int(d.get("xp", 0))
        self.stelle = {k: v for k, v in dict(d.get("stelle", {})).items() if k in validi}
        self.bozze = {k: v for k, v in dict(d.get("bozze", {})).items() if k in validi}
        self.serie = int(d.get("serie", 0))
        self.ultimo_giorno = d.get("ultimo_giorno")
        self.esecuzioni = int(d.get("esecuzioni", 0))
        self.punteggi = dict(d.get("punteggi", {}))
        self.da_ripassare = list(d.get("da_ripassare", []))
        self.xp_giorni = dict(d.get("xp_giorni", {}))

    def salva(self) -> None:
        CARTELLA.mkdir(parents=True, exist_ok=True)
        tmp = FILE.with_suffix(".tmp")
        oggi = date.today()
        recenti = {k: v for k, v in self.xp_giorni.items() if k >= (oggi - timedelta(days=60)).isoformat()}
        tmp.write_text(json.dumps({
            "xp": self.xp, "stelle": self.stelle, "bozze": self.bozze, "serie": self.serie,
            "ultimo_giorno": self.ultimo_giorno, "esecuzioni": self.esecuzioni,
            "punteggi": self.punteggi, "da_ripassare": self.da_ripassare, "xp_giorni": recenti,
        }, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(FILE)

    def azzera(self) -> None:
        self._vuoto()
        self.salva()

    # --- sblocco ------------------------------------------------------
    def fatto(self, livello_id: str) -> bool:
        return livello_id in self.stelle

    def sbloccato(self, livello_id: str) -> bool:
        """Come su Duolingo: si va in ordine, ma gli esami si possono tentare
        sempre ("salta qui") e superarne uno apre tutto quello che c'è prima."""
        tutti = tutti_i_livelli()
        i = indice(livello_id)
        if i == 0 or tutti[i][1]["tipo"] == "esame":
            return True
        if tutti[i - 1][1]["id"] in self.stelle:
            return True
        return any(j > i and l["id"] in self.stelle for j, l in esami())

    def prossimo(self) -> str | None:
        """Primo livello sbloccato e non completato (o None se hai finito tutto)."""
        for _, l in tutti_i_livelli():
            if l["id"] not in self.stelle and self.sbloccato(l["id"]):
                return l["id"]
        return None

    def stelle_totali(self) -> int:
        return sum(self.stelle.values())

    # --- giorni e XP --------------------------------------------------
    def segna_giorno(self) -> None:
        oggi = date.today()
        if self.ultimo_giorno == oggi.isoformat():
            return
        if self.ultimo_giorno == (oggi - timedelta(days=1)).isoformat():
            self.serie += 1
        else:
            self.serie = 1
        self.ultimo_giorno = oggi.isoformat()

    def serie_attiva(self) -> int:
        """La serie conta solo se hai giocato oggi o ieri."""
        if self.ultimo_giorno in (date.today().isoformat(), (date.today() - timedelta(days=1)).isoformat()):
            return self.serie
        return 0

    def xp_oggi(self) -> int:
        return self.xp_giorni.get(date.today().isoformat(), 0)

    def aggiungi_xp(self, n: int) -> None:
        if n <= 0:
            return
        self.xp += n
        oggi = date.today().isoformat()
        self.xp_giorni[oggi] = self.xp_giorni.get(oggi, 0) + n
        self.segna_giorno()

    def completa(self, livello: dict, stelle: int) -> tuple[int, bool]:
        """Registra il risultato. Restituisce (xp guadagnati, nuovo record?)."""
        prima = self.stelle.get(livello["id"], 0)
        guadagno = 0
        if stelle > prima:
            guadagno = round(livello["xp"] * stelle / 3) - round(livello["xp"] * prima / 3)
            self.stelle[livello["id"]] = stelle
            self.aggiungi_xp(guadagno)
        self.segna_giorno()
        self.salva()
        return guadagno, stelle > prima

    # --- ripasso ------------------------------------------------------
    def sbagliata(self, chiave: str) -> None:
        if chiave not in self.da_ripassare:
            self.da_ripassare.append(chiave)

    def imparata(self, chiave: str) -> None:
        if chiave in self.da_ripassare:
            self.da_ripassare.remove(chiave)
