"""SERPENTE - impara Python giocando, nel terminale."""

from __future__ import annotations

import random

from rich.align import Align
from rich.console import Group
from rich.syntax import Syntax
from rich.table import Table
from rich.text import Text
from textual import on
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.color import Color
from textual.containers import Center, Horizontal, Vertical, VerticalScroll
from textual.screen import ModalScreen, Screen
from textual.widgets import Button, Footer, Input, Markdown, Static, TextArea

from . import arte, motore
from .livelli import MONDI, SEZIONI, banca_domande, rango, sezione_di, tutti_i_livelli
from .livelli.glossario import GLOSSARIO
from .progressi import OBIETTIVO_GIORNALIERO, Progressi

TOT_STELLE = 3 * len(tutti_i_livelli())
ZIGZAG = [0, 8, 14, 8, 0, -8, -14, -8]   # spostamento orizzontale dei nodi sul percorso

STELLA_GRANDE = [
    "    /\\    ",
    " __/  \\__ ",
    " \\      / ",
    " /_/\\/\\_\\ ",
]


# ----------------------------------------------------------------- utilità
def trova(livello_id: str):
    for m, l in tutti_i_livelli():
        if l["id"] == livello_id:
            return m, l
    raise KeyError(livello_id)


def successivo(livello_id: str) -> str | None:
    ordine = [l["id"] for _, l in tutti_i_livelli()]
    i = ordine.index(livello_id)
    return ordine[i + 1] if i + 1 < len(ordine) else None


def barra(frazione: float, larghezza: int = 20, colore: str = "#50fa7b") -> Text:
    pieni = max(0, min(larghezza, round(frazione * larghezza)))
    t = Text()
    t.append("━" * pieni, style=f"bold {colore}")
    t.append("━" * (larghezza - pieni), style="#44475a")
    return t


def stelle(n: int, tot: int = 3, stile_piena: str = "bold #f1fa8c") -> Text:
    t = Text()
    t.append("★" * n, style=stile_piena)
    t.append("☆" * (tot - n), style="#6272a4")
    return t


def mini_pitonino(umore: str = "normale") -> Text:
    facce = {"normale": "o‿o", "felice": "^◡^", "festa": "★▽★", "triste": "•︵•", "pensa": "o~O", "ko": "x_x"}
    t = Text()
    t.append("  .-~~~-.\n", style="#50fa7b")
    t.append(" ( ", style="#50fa7b")
    t.append(facce.get(umore, "o‿o"), style="bold #f8f8f2")
    t.append(" )", style="#50fa7b")
    t.append("~<\n", style="bold #ff5555")
    t.append("  `~~~~~´", style="#50fa7b")
    return t


def titolo_pulito(titolo: str) -> str:
    return titolo.replace("BOSS FINALE: ", "").replace("BOSS: ", "")


def livelli_della_sezione(n: int) -> list[dict]:
    return [l for m, l in tutti_i_livelli() if m["sezione"] == n]


def crea_ripasso(p: Progressi, quante: int = 10) -> tuple[dict, dict] | None:
    """Prepara una sessione di ripasso: prima le domande sbagliate, poi a caso tra quelle già viste."""
    banca = banca_domande()
    errori = [k for k in p.da_ripassare if k in banca]
    random.shuffle(errori)
    scelte = errori[:quante]
    viste = [k for k, d in banca.items() if d["livello"] in p.stelle and k not in scelte]
    random.shuffle(viste)
    scelte += viste[: quante - len(scelte)]
    if len(scelte) < 3:
        return None
    mondo = {"id": "R", "nome": "Ripasso", "colore": "#f1fa8c", "sezione": 0, "livelli": []}
    n_err = min(len(errori), quante)
    livello = {
        "id": "ripasso", "tipo": "esame", "ripasso": True, "titolo": "Ripasso", "xp": 0, "minuti": 0, "soglia": 0,
        "domande": [banca[k] for k in scelte], "chiavi": scelte,
        "lezione": f"""
# Ripasso

Come l'allenamento di Duolingo: **{len(scelte)} domande** su quello che hai già studiato.

- **{n_err}** vengono dalle risposte che avevi **sbagliato**
- le altre sono pescate a caso dai livelli completati

Ogni risposta giusta vale **+5 XP**, e una domanda sbagliata
che indovini qui esce dalla lista degli errori.

Nessun limite di tempo: ragiona con calma.
""",
    }
    return mondo, livello


# ----------------------------------------------------------------- widget comuni
class Hud(Static):
    """Barra in alto: rango, XP, stelle, serie di giorni, obiettivo del giorno."""

    def on_mount(self) -> None:
        self.aggiorna()

    def aggiorna(self) -> None:
        p: Progressi = self.app.progressi
        nome, inizio, prossimo = rango(p.xp)
        t = Text(no_wrap=True, overflow="ellipsis")
        t.append(" ◆ SERPENTE ", style="bold #282a36 on #50fa7b")
        t.append("   ")
        t.append(nome.upper(), style="bold #f1fa8c")
        t.append("  ")
        if prossimo:
            t.append_text(barra((p.xp - inizio) / (prossimo - inizio), 18))
            t.append(f"  {p.xp}", style="bold #f8f8f2")
            t.append(f" / {prossimo} XP", style="#6272a4")
        else:
            t.append_text(barra(1, 18))
            t.append(f"  {p.xp} XP  MAX", style="bold #f8f8f2")
        t.append("    ★ ", style="bold #f1fa8c")
        t.append(f"{p.stelle_totali()}", style="bold #f8f8f2")
        t.append(f"/{TOT_STELLE}", style="#6272a4")
        serie = p.serie_attiva()
        t.append("    ⚡ ", style="bold #ffb86c")
        t.append(f"{serie}", style="bold #f8f8f2")
        t.append(" giorni" if serie != 1 else " giorno", style="#6272a4")
        oggi = p.xp_oggi()
        t.append("    ◎ oggi ", style="bold #8be9fd")
        if oggi >= OBIETTIVO_GIORNALIERO:
            t.append(f"{oggi} XP ✔", style="bold #50fa7b")
        else:
            t.append(f"{oggi}", style="bold #f8f8f2")
            t.append(f"/{OBIETTIVO_GIORNALIERO} XP", style="#6272a4")
        self.update(t)


class Conferma(ModalScreen[bool]):
    BINDINGS = [Binding("escape", "no", "Annulla")]

    def __init__(self, domanda: str, si: str = "Sì", no: str = "No") -> None:
        super().__init__()
        self.domanda, self.testo_si, self.testo_no = domanda, si, no

    def compose(self) -> ComposeResult:
        with Vertical(id="conferma"):
            yield Static(Text(self.domanda, justify="center"), id="conferma-testo")
            with Horizontal(id="conferma-bottoni"):
                yield Button(self.testo_si, id="si", variant="error")
                yield Button(self.testo_no, id="no", variant="primary")

    def on_mount(self) -> None:
        self.query_one("#no").focus()

    @on(Button.Pressed, "#si")
    def si(self) -> None:
        self.dismiss(True)

    @on(Button.Pressed, "#no")
    def action_no(self) -> None:
        self.dismiss(False)


# ----------------------------------------------------------------- titolo
class Titolo(Screen):
    BINDINGS = [
        Binding("enter", "gioca", "Gioca", show=False),
        Binding("m", "mappa", "Percorso"),
        Binding("r", "app.ripasso", "Ripasso"),
        Binding("g", "app.glossario", "Glossario"),
        Binding("q", "app.quit", "Esci"),
    ]

    def compose(self) -> ComposeResult:
        with Vertical(id="titolo"):
            yield Static(arte.logo(), id="logo")
            yield Static(Text("~ da zero alla certificazione Python, un livello alla volta ~", style="italic #8be9fd", justify="center"), id="slogan")
            with Center():
                with Horizontal(id="titolo-centro"):
                    yield Static(arte.pitonino("felice"), id="mascotte")
                    with Vertical(id="menu"):
                        yield Static(id="riepilogo")
                        yield Button("▶  Gioca", id="gioca", variant="success")
                        yield Button("◈  Percorso", id="mappa")
                        yield Button("↻  Ripasso", id="ripasso")
                        yield Button("↺  Ricomincia da zero", id="azzera")
                        yield Button("✕  Esci", id="esci")
        yield Footer()

    def on_mount(self) -> None:
        self._fase = 0
        self.set_interval(0.12, self._anima_logo)
        self.set_interval(3.5, self._sbatti_occhi)
        self.query_one("#gioca").focus()
        self.on_screen_resume()

    def on_screen_resume(self) -> None:
        p = self.app.progressi
        nome, _, _ = rango(p.xp)
        fatti = len(p.stelle)
        tot = len(tutti_i_livelli())
        t = Text()
        if fatti == 0:
            t.append("Ciao! Io sono ", style="#f8f8f2")
            t.append("Pitonino", style="bold #50fa7b")
            t.append(".\nTi porto dalle basi fino al livello\ndelle certificazioni ", style="#f8f8f2")
            t.append("PCEP", style="bold #8be9fd")
            t.append(" e ", style="#f8f8f2")
            t.append("PCAP", style="bold #bd93f9")
            t.append(".", style="#f8f8f2")
            self.query_one("#gioca", Button).label = "▶  Inizia l'avventura"
        else:
            t.append("Bentornato, ", style="#f8f8f2")
            t.append(nome, style="bold #f1fa8c")
            t.append("!\n", style="#f8f8f2")
            t.append(f"Livelli: {fatti}/{tot}   ", style="#8be9fd")
            t.append(f"★ {p.stelle_totali()}/{TOT_STELLE}   ", style="#f1fa8c")
            t.append(f"{p.xp} XP", style="#50fa7b")
            if p.da_ripassare:
                n = len(p.da_ripassare)
                t.append(f"\n{n} domand{'a' if n == 1 else 'e'} da ripassare", style="#ffb86c")
            self.query_one("#gioca", Button).label = "▶  Continua" if p.prossimo() else "▶  Rigioca"
        self.query_one("#riepilogo", Static).update(t)

    def _anima_logo(self) -> None:
        self._fase += 1
        self.query_one("#logo", Static).update(arte.logo(fase=self._fase))

    def _sbatti_occhi(self) -> None:
        m = self.query_one("#mascotte", Static)
        m.update(arte.pitonino("pensa" if self._fase % 3 == 0 else "normale"))
        self.set_timer(0.25, lambda: m.update(arte.pitonino("felice")))

    def action_gioca(self) -> None:
        self.app.push_screen(Mappa())
        prossimo = self.app.progressi.prossimo() or tutti_i_livelli()[0][1]["id"]
        self.app.apri_livello(prossimo)

    def action_mappa(self) -> None:
        self.app.push_screen(Mappa())

    @on(Button.Pressed, "#gioca")
    def _gioca(self) -> None:
        self.action_gioca()

    @on(Button.Pressed, "#mappa")
    def _mappa(self) -> None:
        self.action_mappa()

    @on(Button.Pressed, "#ripasso")
    def _ripasso(self) -> None:
        self.app.action_ripasso()

    @on(Button.Pressed, "#esci")
    def _esci(self) -> None:
        self.app.exit()

    @on(Button.Pressed, "#azzera")
    def _azzera(self) -> None:
        def fatto(si: bool | None) -> None:
            if si:
                self.app.progressi.azzera()
                self.on_screen_resume()
                self.notify("Progressi azzerati. Si riparte!", title="Nuova partita")

        self.app.push_screen(Conferma("Vuoi davvero cancellare tutti i progressi?\nXP, stelle e codice salvato andranno persi."), fatto)


# ----------------------------------------------------------------- percorso (mappa)
class Nodo(Static, can_focus=True):
    """Una tappa del percorso. Si sposta a destra e sinistra per fare il serpente."""

    BINDINGS = [Binding("enter", "apri", "Apri livello")]

    def __init__(self, mondo: dict, livello: dict, dx: int) -> None:
        esame = livello["tipo"] == "esame"
        super().__init__(classes="nodo esame" if esame else "nodo")
        self.mondo, self.livello, self.dx, self.esame = mondo, livello, dx, esame

    def on_mount(self) -> None:
        self.aggiorna(self.app.progressi.prossimo())

    def stato(self) -> str:
        p: Progressi = self.app.progressi
        lid = self.livello["id"]
        if lid in p.stelle:
            return "fatto"
        if p.sbloccato(lid):
            return "aperto"
        return "bloccato"

    def aggiorna(self, prossimo: str | None) -> None:
        p: Progressi = self.app.progressi
        l, lid = self.livello, self.livello["id"]
        stato = self.stato()
        for s in ("fatto", "aperto", "bloccato"):
            self.set_class(stato == s, s)
        self.set_class(lid == prossimo, "prossimo")
        colore = self.mondo["colore"]
        t = Text(no_wrap=True, overflow="ellipsis", justify="center")
        if self.esame:
            t.append("♛ ", style=f"bold {colore}")
            t.append(self.mondo["nome"].upper(), style=f"bold {colore}")
            t.append("\n")
            if stato == "fatto":
                t.append_text(stelle(p.stelle[lid]))
                t.append(f"  migliore: {p.punteggi.get(lid, 0):.0%}", style="#8be9fd")
            else:
                t.append(f"{len(l['domande'])} domande · {l['minuti']} min · ", style="#6272a4")
                t.append("▶ ora tocca a te!" if lid == prossimo else "salta qui!", style="bold #f1fa8c")
            self.update(t)
            return
        icona = {"codice": "⌨", "quiz": "?"}[l["tipo"]]
        boss = "BOSS" in l["titolo"]
        if stato == "bloccato":
            t.append("⊘ ", style="#6272a4")
            t.append(lid, style="#6272a4")
            t.append("\n")
            t.append(titolo_pulito(l["titolo"]), style="#44475a")
            self.update(t)
            return
        t.append(f"{'☠' if boss else icona} ", style="bold #ff5555" if boss else f"bold {colore}")
        t.append(lid, style=f"bold {colore}")
        t.append("  ")
        if stato == "fatto":
            t.append_text(stelle(p.stelle[lid]))
        else:
            t.append(f"+{l['xp']} XP", style="bold #50fa7b")
        t.append("\n")
        t.append(titolo_pulito(l["titolo"]), style="bold #f8f8f2")
        self.update(t)

    def on_focus(self) -> None:
        if isinstance(self.screen, Mappa):
            self.screen.dettagli(self)

    def action_apri(self) -> None:
        if self.app.progressi.sbloccato(self.livello["id"]):
            self.app.apri_livello(self.livello["id"])
        else:
            self.app.bell()
            self.notify("Completa il livello precedente, oppure supera l'esame in fondo alla sezione per saltare avanti.",
                        title="Bloccato", severity="warning")

    def on_click(self) -> None:
        self.action_apri()


class Ponte(Static):
    """I puntini che uniscono due nodi del percorso."""

    def __init__(self, dx: int, dopo: str) -> None:
        super().__init__("•", classes="ponte")
        self.dx, self.dopo = dx, dopo

    def aggiorna(self) -> None:
        self.set_class(self.dopo in self.app.progressi.stelle, "acceso")


class Mappa(Screen):
    BINDINGS = [
        Binding("escape", "app.pop_screen", "Menu"),
        Binding("down,j", "app.focus_next", "Giù", show=False, priority=True),
        Binding("up,k", "app.focus_previous", "Su", show=False, priority=True),
        Binding("space", "centra", "Vai al prossimo"),
        Binding("r", "app.ripasso", "Ripasso"),
        Binding("g", "app.glossario", "Glossario"),
        Binding("q", "app.quit", "Esci"),
    ]

    def compose(self) -> ComposeResult:
        yield Hud(id="hud")
        with Horizontal(id="mappa-corpo"):
            with VerticalScroll(id="percorso"):
                for s in SEZIONI:
                    yield Static(classes="sezione", id=f"sezione-{s['n']}")
                    for m in s["mondi"]:
                        if not m.get("esame"):
                            yield Static(classes="unita", id=f"unita-{m['id']}")
                        for i, l in enumerate(m["livelli"]):
                            dx = 0 if m.get("esame") else ZIGZAG[i % len(ZIGZAG)]
                            if i > 0:
                                yield Ponte((dx + ZIGZAG[(i - 1) % len(ZIGZAG)]) // 2, l["id"])
                            yield Nodo(m, l, dx)
                yield Static(Text("~ fine del percorso ~", style="italic #6272a4", justify="center"), id="fine-percorso")
            with Vertical(id="pannello"):
                yield Static(id="p-arte")
                yield Static(id="p-info")
                yield Static(id="p-cert")
                yield Button("↻  Ripasso  (r)", id="p-ripasso")
        yield Footer()

    def on_mount(self) -> None:
        for m in MONDI:
            if m.get("esame"):
                continue
            u = self.query_one(f"#unita-{m['id']}")
            u.styles.border_left = ("outer", m["colore"])
            u.styles.background = Color.parse(m["colore"]).with_alpha(0.10)
        for s in SEZIONI:
            self.query_one(f"#sezione-{s['n']}").styles.border = ("heavy", s["colore"])
        self.aggiorna()
        self._larghezza = 0
        self.call_after_refresh(self._disponi)
        self.call_after_refresh(self.action_centra)

    def on_resize(self) -> None:
        self.call_after_refresh(self._disponi)

    def _disponi(self) -> None:
        """Centra il percorso e fa serpeggiare i nodi (margine sinistro calcolato sulla larghezza)."""
        larg = self.query_one("#percorso").scrollable_content_region.width
        if larg == self._larghezza or larg <= 0:
            return
        self._larghezza = larg
        centro = larg // 2
        # su terminali stretti il serpente oscilla di meno, così i nodi restano visibili
        scala = max(0.0, min(1.0, (larg - 36) / 2 / max(ZIGZAG)))
        for w in self.query("#percorso > Nodo, #percorso > Ponte, #percorso > .unita"):
            if isinstance(w, (Nodo, Ponte)):
                sx = max(0, centro + round(w.dx * scala) - w.outer_size.width // 2)
            else:
                sx = max(0, (larg - w.outer_size.width) // 2)
            top = 1 if isinstance(w, Nodo) and w.esame or w.has_class("unita") else 0
            w.styles.margin = (top, 0, top if w.has_class("unita") else 0, sx)

    def on_screen_resume(self) -> None:
        self.aggiorna()
        if isinstance(self.focused, Nodo):
            self.dettagli(self.focused)

    def action_centra(self) -> None:
        prossimo = self.app.progressi.prossimo()
        for n in self.query(Nodo):
            if n.livello["id"] == prossimo:
                n.focus()
                n.scroll_visible(animate=False, top=False)
                return
        self.query(Nodo).first().focus()

    @on(Button.Pressed, "#p-ripasso")
    def _ripasso(self) -> None:
        self.app.action_ripasso()

    def aggiorna(self) -> None:
        p: Progressi = self.app.progressi
        self.query_one(Hud).aggiorna()
        prossimo = p.prossimo()
        for n in self.query(Nodo):
            n.aggiorna(prossimo)
        for pt in self.query(Ponte):
            pt.aggiorna()
        for s in SEZIONI:
            livelli = livelli_della_sezione(s["n"])
            fatti = sum(1 for l in livelli if l["id"] in p.stelle)
            aperta = p.sbloccato(livelli[0]["id"])
            t = Text(justify="center")
            t.append(f"SEZIONE {s['n']}", style=f"bold {s['colore']}")
            t.append("  ·  ", style="#6272a4")
            t.append(s["nome"].upper(), style="bold #f8f8f2")
            t.append(f"\n{s['sottotitolo']}\n", style="#8be9fd" if aperta else "#6272a4")
            t.append_text(barra(fatti / len(livelli), 30, s["colore"]))
            t.append(f"  {fatti}/{len(livelli)}", style="#f8f8f2")
            if not aperta:
                esame = livelli_della_sezione(s["n"] - 1)[-1]
                t.append(f"\n⊘ chiusa · per saltare qui supera l'esame {esame['id']} ({esame['titolo']})", style="#ffb86c")
            self.query_one(f"#sezione-{s['n']}", Static).update(t)
            self.query_one(f"#sezione-{s['n']}").set_class(not aperta, "chiusa")
        for m in MONDI:
            if m.get("esame"):
                continue
            ids = [l["id"] for l in m["livelli"]]
            fatti = sum(1 for i in ids if i in p.stelle)
            aperta = p.sbloccato(ids[0])
            t = Text(no_wrap=True, overflow="ellipsis")
            t.append(f"UNITÀ {m['id']}", style=f"bold {m['colore']}" if aperta else "#6272a4")
            t.append("  ")
            t.append(m["nome"], style="bold #f8f8f2" if aperta else "#6272a4")
            t.append("\n")
            t.append_text(barra(fatti / len(ids), 20, m["colore"]))
            t.append(f"  {fatti}/{len(ids)}  ", style="#8be9fd")
            if fatti == len(ids):
                t.append("✔ completata", style="bold #50fa7b")
            self.query_one(f"#unita-{m['id']}", Static).update(t)
            self.query_one(f"#unita-{m['id']}").set_class(not aperta, "chiusa")
        self.query_one("#p-cert", Static).update(self.certificazioni())

    def certificazioni(self) -> Text:
        p: Progressi = self.app.progressi
        t = Text()
        t.append("VERSO LA CERTIFICAZIONE\n", style="bold #f8f8f2")
        for s in SEZIONI:
            livelli = livelli_della_sezione(s["n"])
            esame = livelli[-1]
            fatti = sum(1 for l in livelli[:-1] if l["id"] in p.stelle)
            nome = s.get("cert") or "Basi"
            t.append(f"\n{nome:<5} ", style=f"bold {s['colore']}")
            t.append_text(barra(fatti / (len(livelli) - 1), 16, s["colore"]))
            t.append(f" {fatti / (len(livelli) - 1):>4.0%}", style="#f8f8f2")
            t.append("\n      esame: ", style="#6272a4")
            if esame["id"] in p.stelle:
                t.append(f"superato {p.punteggi.get(esame['id'], 0):.0%} ", style="bold #50fa7b")
                t.append_text(stelle(p.stelle[esame["id"]]))
            elif esame["id"] in p.punteggi:
                t.append(f"non superato ({p.punteggi[esame['id']]:.0%})", style="#ff5555")
            else:
                t.append("da fare", style="#6272a4")
        if "E3" in p.stelle and p.punteggi.get("E3", 0) >= 0.85:
            t.append("\n\n♛ Sei pronto per il PCAP vero!", style="bold #f1fa8c")
        elif "E2" in p.stelle and p.punteggi.get("E2", 0) >= 0.85:
            t.append("\n\n♛ Sei pronto per il PCEP vero!", style="bold #f1fa8c")
        if p.da_ripassare:
            n = len(p.da_ripassare)
            t.append(f"\n\n↻ {n} domand{'a sbagliata' if n == 1 else 'e sbagliate'} da ripassare", style="#ffb86c")
        return t

    def dettagli(self, nodo: Nodo) -> None:
        p: Progressi = self.app.progressi
        m, l = nodo.mondo, nodo.livello
        s = sezione_di(m)
        self.query_one("#p-arte", Static).update(Text(m["arte"].strip("\n"), style=m["colore"], no_wrap=True, overflow="crop"))
        t = Text()
        t.append(f"SEZIONE {s['n']} · {s['nome'].upper()}\n", style=f"bold {s['colore']}")
        if m.get("esame"):
            t.append(m["nome"].upper() + "\n\n", style="bold #f8f8f2")
        else:
            t.append(f"Unità {m['id']} · {m['nome']}\n\n", style="#f8f8f2")
        t.append(l["titolo"] + "\n", style=f"bold {m['colore']}")
        tipo = {"codice": "⌨ scrivi codice", "quiz": "? quiz", "esame": "♛ esame a tempo"}[l["tipo"]]
        t.append(f"{tipo}  ·  {l['xp']} XP", style="#6272a4")
        if l["tipo"] == "esame":
            t.append(f"\n{len(l['domande'])} domande · {l['minuti']} minuti · soglia 70%", style="#6272a4")
        t.append("\n\n")
        stato = nodo.stato()
        if stato == "fatto":
            t.append_text(stelle(p.stelle[l["id"]]))
            t.append("  completato", style="#50fa7b")
            if p.stelle[l["id"]] < 3:
                t.append("\nRigioca per arrivare a 3 stelle!", style="italic #6272a4")
        elif stato == "aperto":
            t.append("▶ Invio per giocare", style="bold #50fa7b")
        else:
            t.append("⊘ bloccato", style="#ff5555")
            t.append("\nFinisci il livello prima, o supera l'esame\nin fondo alla sezione per saltare.", style="#6272a4")
        self.query_one("#p-info", Static).update(t)


# ----------------------------------------------------------------- livelli
class BaseLivello(Screen):
    def __init__(self, livello: str | tuple[dict, dict]) -> None:
        super().__init__()
        self.mondo, self.livello = trova(livello) if isinstance(livello, str) else livello
        self.errori = 0

    def colonna_lezione(self) -> ComposeResult:
        m, l = self.mondo, self.livello
        with VerticalScroll(id="lezione"):
            t = Text()
            if m["id"] == "R":
                t.append(" RIPASSO ", style="bold #282a36 on #f1fa8c")
            elif m.get("esame"):
                t.append(f" ESAME {m['id']} ", style=f"bold #282a36 on {m['colore']}")
                t.append(f"  sezione {m['sezione']}", style="#6272a4")
            else:
                t.append(f" UNITÀ {m['id']} ", style=f"bold #282a36 on {m['colore']}")
                t.append(f"  {m['nome']}  ·  livello {l['id']}", style="#6272a4")
            t.append("\n")
            t.append(l["titolo"], style=f"bold {m['colore']}")
            yield Static(t, id="lezione-titolo")
            yield Markdown(l["lezione"].strip(), id="lezione-testo")
            if l.get("missione"):
                yield Static(Text(l["missione"], style="bold #f8f8f2"), id="missione")
            if "stdout" in l:
                yield Static(Text(l["stdout"], style="bold #50fa7b", no_wrap=True), id="atteso")

    def on_mount(self) -> None:
        if m := self.query("#missione"):
            m.first().border_title = "◎ MISSIONE"
            m.first().border_subtitle = f"+{self.livello['xp']} XP"
        if a := self.query("#atteso"):
            a.first().border_title = "OUTPUT ATTESO"
            a.first().border_subtitle = "identico: maiuscole, spazi e punteggiatura"

    def vittoria(self, n_stelle: int, nota: str = "") -> None:
        p: Progressi = self.app.progressi
        rango_prima = rango(p.xp)[0]
        guadagno, record = p.completa(self.livello, n_stelle)
        rango_dopo = rango(p.xp)[0]
        self.query_one(Hud).aggiorna()
        nuovo_rango = rango_dopo if rango_dopo != rango_prima else None

        def dopo(scelta: str | None) -> None:
            if scelta == "avanti":
                nxt = successivo(self.livello["id"])
                if nxt and self.app.progressi.sbloccato(nxt):
                    self.app.apri_livello(nxt)
                    return
                nxt = self.app.progressi.prossimo()
                if nxt:
                    self.app.apri_livello(nxt)
                    return
            if scelta == "riprova":
                self.app.apri_livello(self.livello["id"])
                return
            self.app.pop_screen()

        self.app.push_screen(Vittoria(self.mondo, self.livello, n_stelle, guadagno, nuovo_rango, nota), dopo)


class LivelloCodice(BaseLivello):
    BINDINGS = [
        Binding("f5,ctrl+r", "esegui", "Esegui", priority=True),
        Binding("f2", "aiuto", "Aiuto", priority=True),
        Binding("f3", "soluzione", "Soluzione", priority=True),
        Binding("f4", "reset", "Reset", priority=True),
        Binding("f6", "app.glossario", "Glossario", priority=True),
        Binding("escape", "esci", "Percorso", priority=True),
    ]

    def __init__(self, livello_id: str) -> None:
        super().__init__(livello_id)
        self.aiuto_usato = False
        self.soluzione_vista = False
        self.avviso_soluzione = False
        self.in_corso = False

    def compose(self) -> ComposeResult:
        yield Hud(id="hud")
        with Horizontal(id="corpo"):
            yield from self.colonna_lezione()
            with Vertical(id="destra"):
                with Horizontal(id="strumenti"):
                    yield Button("▶ Esegui  F5", id="b-esegui", classes="strumento esegui")
                    yield Button("? Aiuto  F2", id="b-aiuto", classes="strumento")
                    yield Button("◉ Soluzione  F3", id="b-soluzione", classes="strumento")
                    yield Button("↺ Reset  F4", id="b-reset", classes="strumento")
                codice = self.app.progressi.bozze.get(self.livello["id"], self.livello["codice"])
                yield TextArea.code_editor(codice, language="python", theme="dracula", id="editor")
                with Horizontal(id="fondo"):
                    yield Static(mini_pitonino(), id="mini")
                    with VerticalScroll(id="output-box"):
                        yield Static(id="output")
        yield Footer()

    def on_mount(self) -> None:
        super().on_mount()
        ed = self.query_one("#editor", TextArea)
        ed.border_title = "tuo_codice.py"
        ed.focus()
        righe = ed.text.splitlines()
        ed.move_cursor((max(0, len(righe) - 1), len(righe[-1]) if righe else 0))
        self.query_one("#output-box").border_title = "Output"
        self.parla("normale", Text.assemble(("Scrivi il codice e premi ", "#f8f8f2"), ("F5", "bold #50fa7b"),
                                             (" (o Ctrl+R) per eseguirlo.", "#f8f8f2")))

    # -- helpers
    def parla(self, umore: str, contenuto) -> None:
        self.query_one("#mini", Static).update(mini_pitonino(umore))
        self.query_one("#output", Static).update(contenuto)
        self.query_one("#output-box").scroll_home(animate=False)

    def salva_bozza(self) -> None:
        self.app.progressi.bozze[self.livello["id"]] = self.query_one("#editor", TextArea).text
        self.app.progressi.salva()

    # -- azioni
    async def action_esegui(self) -> None:
        if self.in_corso:
            return
        self.in_corso = True
        box = self.query_one("#output-box")
        box.border_subtitle = "esecuzione..."
        try:
            codice = self.query_one("#editor", TextArea).text
            self.app.progressi.esecuzioni += 1
            self.salva_bozza()
            esito = await motore.esegui(codice, self.livello)
            self.mostra(esito)
        finally:
            self.in_corso = False
            box.border_subtitle = ""

    def mostra(self, e: motore.Esito) -> None:
        parti = []
        box = self.query_one("#output-box")
        if e.ok:
            box.set_class(True, "ok")
            box.set_class(False, "ko")
            parti.append(Text("✔ TUTTO GIUSTO!  ", style="bold #50fa7b") + Text(arte.frase("vittoria"), style="#f8f8f2"))
        else:
            self.errori += 1
            box.set_class(False, "ok")
            box.set_class(True, "ko")

        if e.errore:
            err = e.errore
            testa = Text(f"✘ {err['tipo']}", style="bold #ff5555")
            if err.get("riga"):
                testa.append(f"  alla riga {err['riga']}", style="bold #ffb86c")
                try:
                    self.query_one("#editor", TextArea).select_line(err["riga"] - 1)
                except Exception:
                    pass
            parti.append(testa)
            if err.get("msg"):
                msg = err["msg"].strip()[-400:]
                it = motore.traduci(msg)
                parti.append(Text(it, style="#f8f8f2"))
                if it != msg:
                    parti.append(Text(f"(Python dice: {msg})", style="#6272a4"))
            parti.append(Text("➜ " + motore.spiega(err), style="#f1fa8c"))
            if not e.ok:
                parti.append(Text(arte.frase("errore"), style="italic #6272a4"))

        if e.stdout and "stdout" not in self.livello:
            parti.append(Text("\n▌ Quello che hai stampato:", style="bold #8be9fd"))
            parti.append(Text(e.stdout.rstrip()[:2000], style="#f8f8f2"))

        if "stdout" in self.livello and not e.errore:
            parti.append(self.confronto(e.stdout, self.livello["stdout"], e.ok))

        if e.test:
            tab = Table(box=None, show_header=True, header_style="bold #6272a4", padding=(0, 1), expand=True)
            tab.add_column("", width=2)
            tab.add_column("prova")
            tab.add_column("risultato")
            tab.add_column("atteso")
            for t in e.test:
                if t["errore"]:
                    ris = Text(f"{t['errore']['tipo']}: {t['errore']['msg']}", style="#ff5555")
                else:
                    ris = Text(t["ottenuto"], style="#50fa7b" if t["ok"] else "#ff5555")
                tab.add_row(Text("✔" if t["ok"] else "✘", style="bold #50fa7b" if t["ok"] else "bold #ff5555"),
                            Text(t["espr"], style="#8be9fd"), ris, Text(t["atteso"], style="#f8f8f2"))
            passati = sum(t["ok"] for t in e.test)
            parti.append(Text(f"\nProve superate: {passati}/{len(e.test)}", style="bold #f8f8f2"))
            parti.append(tab)
            if not e.ok and not e.regole:
                parti.append(Text(arte.frase("sbagliato"), style="italic #6272a4"))

        for r in e.regole:
            parti.append(Text("⚠ " + r, style="bold #ffb86c"))

        umore = "festa" if e.ok else ("ko" if e.errore else "triste")
        self.parla(umore, Group(*parti))

        if e.ok:
            n = 3
            if self.aiuto_usato:
                n -= 1
            if self.errori >= 3:
                n -= 1
            if self.soluzione_vista:
                n = 1
            self.set_timer(0.6, lambda: self.vittoria(max(1, n)))

    def confronto(self, ottenuto: str, atteso: str, ok: bool):
        o = motore.normalizza(ottenuto).splitlines()
        a = motore.normalizza(atteso).splitlines()
        tab = Table(box=None, expand=True, padding=(0, 2), show_header=True, header_style="bold #8be9fd")
        tab.add_column("▌ il tuo output")
        tab.add_column("▌ output atteso")
        for i in range(max(len(o), len(a))):
            ro = o[i] if i < len(o) else ""
            ra = a[i] if i < len(a) else ""
            uguale = ro == ra
            tab.add_row(Text(ro if ro else ("(niente)" if i >= len(o) else ""), style="#50fa7b" if uguale else "bold #ff5555"),
                        Text(ra, style="#f8f8f2"))
        if not o:
            return Group(Text("\nIl programma non ha stampato niente. Hai usato print?", style="#ffb86c"), tab)
        parti = [Text(""), tab]
        if not ok:
            for s in motore.suggerimenti(ottenuto, atteso):
                parti.append(Text("➜ " + s, style="bold #f1fa8c"))
        return Group(*parti)

    def action_aiuto(self) -> None:
        self.aiuto_usato = True
        self.parla("pensa", Group(
            Text("? SUGGERIMENTO", style="bold #f1fa8c"),
            Syntax(self.livello["aiuto"], "python", theme="dracula", background_color="default", word_wrap=True),
            Text("\n(usare l'aiuto toglie una stella: va benissimo, si impara anche così!)", style="italic #6272a4"),
        ))

    def action_soluzione(self) -> None:
        if not self.avviso_soluzione:
            self.avviso_soluzione = True
            self.parla("pensa", Text.assemble(
                ("Sicuro? ", "bold #ffb86c"),
                ("Se guardi la soluzione prenderai al massimo 1 stella.\nPremi di nuovo ", "#f8f8f2"),
                ("F3", "bold #50fa7b"), (" per vederla. Prima prova con l'aiuto (F2)!", "#f8f8f2")))
            return
        self.soluzione_vista = True
        self.parla("normale", Group(
            Text("◉ SOLUZIONE", style="bold #bd93f9"),
            Syntax(self.livello["soluzione"], "python", theme="dracula", background_color="default", line_numbers=True),
            Text("\nNon copiarla e basta: riscrivila a mano e capisci ogni riga.", style="italic #6272a4"),
        ))

    def action_reset(self) -> None:
        self.query_one("#editor", TextArea).text = self.livello["codice"]
        self.salva_bozza()
        self.parla("normale", Text("Codice riportato all'inizio.", style="#f8f8f2"))

    def action_esci(self) -> None:
        self.salva_bozza()
        self.app.pop_screen()

    @on(Button.Pressed, "#b-esegui")
    async def _b1(self) -> None:
        await self.action_esegui()

    @on(Button.Pressed, "#b-aiuto")
    def _b2(self) -> None:
        self.action_aiuto()

    @on(Button.Pressed, "#b-soluzione")
    def _b3(self) -> None:
        self.action_soluzione()

    @on(Button.Pressed, "#b-reset")
    def _b4(self) -> None:
        self.action_reset()


class LivelloQuiz(BaseLivello):
    BINDINGS = [
        Binding("1", "scegli(0)", "Risposta 1"),
        Binding("2", "scegli(1)", "2"),
        Binding("3", "scegli(2)", "3"),
        Binding("4", "scegli(3)", "4"),
        Binding("g", "app.glossario", "Glossario"),
        Binding("escape", "app.pop_screen", "Percorso"),
    ]

    def __init__(self, livello_id: str) -> None:
        super().__init__(livello_id)
        self.finito = False

    def compose(self) -> ComposeResult:
        l = self.livello
        yield Hud(id="hud")
        with Horizontal(id="corpo"):
            yield from self.colonna_lezione()
            with VerticalScroll(id="quiz"):
                yield Static(Text("? " + l["domanda"], style="bold #f1fa8c"), id="domanda")
                yield Static(Syntax(l["snippet"], "python", theme="dracula", line_numbers=True, padding=1), id="snippet")
                with Vertical(id="opzioni"):
                    for i, o in enumerate(l["opzioni"]):
                        yield Button(Text.assemble((f" {i + 1} ", "bold #282a36 on #bd93f9"), "   ", (o, "bold")), id=f"opt-{i}", classes="opzione")
                with Horizontal(id="quiz-fondo"):
                    yield Static(mini_pitonino("pensa"), id="mini")
                    yield Static(Text("Leggi il codice riga per riga e scegli\nla risposta (tasti 1-4 o clic).", style="#f8f8f2"), id="feedback")
        yield Footer()

    def on_mount(self) -> None:
        super().on_mount()
        self.query_one("#snippet").border_title = "codice"
        self.query_one("#opzioni").border_title = "Risposte"
        self.query_one("#opt-0").focus()

    @on(Button.Pressed, ".opzione")
    def _premuto(self, ev: Button.Pressed) -> None:
        self.action_scegli(int(ev.button.id.split("-")[1]))

    def action_scegli(self, i: int) -> None:
        if self.finito or i >= len(self.livello["opzioni"]):
            return
        b = self.query_one(f"#opt-{i}", Button)
        if b.disabled:
            return
        mini = self.query_one("#mini", Static)
        fb = self.query_one("#feedback", Static)
        p: Progressi = self.app.progressi
        if i == self.livello["giusta"]:
            self.finito = True
            if self.errori == 0:
                p.imparata(self.livello["id"])
            b.add_class("giusta")
            for o in self.query(".opzione"):
                if o is not b:
                    o.disabled = True
            mini.update(mini_pitonino("festa"))
            fb.update(Text.assemble(("✔ Esatto! ", "bold #50fa7b"), (self.livello["spiegazione"], "#f8f8f2")))
            self.set_timer(1.6, lambda: self.vittoria(max(1, 3 - self.errori)))
        else:
            self.errori += 1
            p.sbagliata(self.livello["id"])
            p.salva()
            b.add_class("sbagliata")
            b.disabled = True
            mini.update(mini_pitonino("triste"))
            fb.update(Text.assemble(("✘ ", "bold #ff5555"), (arte.frase("quiz_no"), "#f8f8f2")))
            for o in self.query(".opzione"):
                if not o.disabled:
                    o.focus()
                    break


class LivelloEsame(BaseLivello):
    """Esame simulato (o sessione di ripasso): domande mescolate, a tempo, soglia 70%."""

    BINDINGS = [
        Binding("1", "scegli(0)", "Risposta 1"),
        Binding("2", "scegli(1)", "2"),
        Binding("3", "scegli(2)", "3"),
        Binding("4", "scegli(3)", "4"),
        Binding("enter", "avanti", "Avanti", show=False),
        Binding("escape", "abbandona", "Abbandona"),
    ]

    def __init__(self, livello) -> None:
        super().__init__(livello)
        l = self.livello
        self.ripasso = bool(l.get("ripasso"))
        ordine = list(range(len(l["domande"])))
        random.shuffle(ordine)
        self.ordine = ordine                           # indici originali, nell'ordine di gioco
        self.perm: list[list[int]] = []                # per ogni domanda, l'ordine delle opzioni
        for i in ordine:
            pm = list(range(len(l["domande"][i]["opzioni"])))
            random.shuffle(pm)
            self.perm.append(pm)
        self.pos = 0
        self.giuste = 0
        self.sbagliate: list[int] = []                 # indici originali
        self.risposto = False
        self.finito = False
        self.secondi = l.get("minuti", 0) * 60

    def compose(self) -> ComposeResult:
        yield Hud(id="hud")
        with Horizontal(id="corpo"):
            with Vertical(id="esame-lato"):
                yield Static(id="esame-stato")
                yield Static(mini_pitonino("pensa"), id="esame-mini")
                with VerticalScroll(id="esame-intro"):
                    yield Markdown(self.livello["lezione"].strip())
            with VerticalScroll(id="quiz"):
                yield Static(id="domanda")
                yield Static(id="snippet")
                with Vertical(id="opzioni"):
                    for i in range(4):
                        yield Button("", id=f"opt-{i}", classes="opzione")
                with Horizontal(id="quiz-fondo"):
                    yield Static(id="feedback")
                    yield Button("Avanti ▶", id="b-avanti", variant="success")
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#snippet").border_title = "codice"
        self.query_one("#opzioni").border_title = "Risposte"
        self.query_one("#esame-intro").border_title = "regole"
        if self.secondi:
            self.set_interval(1, self._tic)
        self.mostra_domanda()

    # -- stato
    def domanda(self) -> dict:
        return self.livello["domande"][self.ordine[self.pos]]

    def chiave(self, orig: int) -> str:
        if self.ripasso:
            return self.livello["chiavi"][orig]
        return f"{self.livello['id']}#{orig}"

    @staticmethod
    def descrivi(d: dict) -> str:
        """Una riga che fa capire di quale domanda si parla."""
        riga = next((r.strip() for r in d["snippet"].splitlines() if r.strip() and not r.strip().startswith("#")), "")
        generiche = ("Cosa stampa?", "Cosa succede?", "What is the expected output of the following code?",
                    "What happens when you run the following code?")
        testo = d["domanda"] if d["domanda"] not in generiche else riga
        if d.get("fonte") and d.get("livello", "").count("-"):
            testo = f"{d['fonte']}: {testo}"
        return testo if len(testo) <= 62 else testo[:60] + "…"

    def _tic(self) -> None:
        if self.finito:
            return
        self.secondi -= 1
        if self.secondi <= 0:
            self.secondi = 0
            self.notify("Tempo scaduto! Le domande senza risposta contano come sbagliate.", title="⏰", severity="warning")
            self.finisci()
            return
        self.aggiorna_stato()

    def aggiorna_stato(self) -> None:
        l, m = self.livello, self.mondo
        n = len(self.ordine)
        t = Text()
        t.append(l["titolo"] + "\n\n", style=f"bold {m['colore']}")
        t.append(f"Domanda {min(self.pos + 1, n)} di {n}\n", style="bold #f8f8f2")
        t.append_text(barra((self.pos + (1 if self.risposto else 0)) / n, 26, m["colore"]))
        t.append("\n\n")
        t.append(f"✔ {self.giuste}", style="bold #50fa7b")
        t.append("   ")
        t.append(f"✘ {len(self.sbagliate)}", style="bold #ff5555")
        fatte = self.giuste + len(self.sbagliate)
        if fatte:
            t.append(f"   {self.giuste / fatte:.0%}", style="#8be9fd")
        if self.secondi:
            mm, ss = divmod(self.secondi, 60)
            stile = "bold #ff5555" if self.secondi < 120 else "bold #f1fa8c"
            t.append(f"\n\n⏱ {mm:02d}:{ss:02d}", style=stile)
            t.append(" rimasti", style="#6272a4")
        if not self.ripasso:
            serve = -(-int(l["soglia"] * 100) * n // 100)
            t.append(f"\n\nPer superarlo: {serve}/{n} giuste", style="#6272a4")
        self.query_one("#esame-stato", Static).update(t)

    def mostra_domanda(self) -> None:
        d = self.domanda()
        self.risposto = False
        testa = Text(f"{self.pos + 1}. {d['domanda']}", style="bold #f1fa8c")
        if self.ripasso and d.get("fonte"):
            testa.append(f"\n   dal livello {d['livello']} · {d['fonte']}", style="italic #6272a4")
        self.query_one("#domanda", Static).update(testa)
        self.query_one("#snippet", Static).update(Syntax(d["snippet"], "python", theme="dracula", line_numbers=True, padding=1))
        pm = self.perm[self.pos]
        for i in range(4):
            b = self.query_one(f"#opt-{i}", Button)
            b.remove_class("giusta", "sbagliata")
            b.disabled = False
            b.display = i < len(pm)
            if i < len(pm):
                b.label = Text.assemble((f" {i + 1} ", "bold #282a36 on #bd93f9"), "   ", (d["opzioni"][pm[i]], "bold"))
        self.query_one("#b-avanti").display = False
        self.query_one("#feedback", Static).update(Text("Scegli la risposta: tasti 1-4 o clic.", style="#6272a4"))
        self.query_one("#esame-mini", Static).update(mini_pitonino("pensa"))
        self.query_one("#opt-0").focus()
        self.query_one("#quiz").scroll_home(animate=False)
        self.aggiorna_stato()

    # -- azioni
    @on(Button.Pressed, ".opzione")
    def _premuto(self, ev: Button.Pressed) -> None:
        self.action_scegli(int(ev.button.id.split("-")[1]))

    @on(Button.Pressed, "#b-avanti")
    def _b_avanti(self) -> None:
        self.action_avanti()

    def action_scegli(self, i: int) -> None:
        if self.risposto or self.finito:
            return
        d = self.domanda()
        pm = self.perm[self.pos]
        if i >= len(pm):
            return
        self.risposto = True
        orig = self.ordine[self.pos]
        p: Progressi = self.app.progressi
        giusta = pm.index(d["giusta"])
        for j in range(len(pm)):
            b = self.query_one(f"#opt-{j}", Button)
            b.disabled = True
            if j == giusta:
                b.add_class("giusta")
        if i == giusta:
            self.giuste += 1
            p.imparata(self.chiave(orig))
            self.query_one("#esame-mini", Static).update(mini_pitonino("festa"))
            fb = Text.assemble(("✔ Giusto! ", "bold #50fa7b"), (d["spiegazione"], "#f8f8f2"))
        else:
            self.sbagliate.append(orig)
            p.sbagliata(self.chiave(orig))
            self.query_one(f"#opt-{i}", Button).add_class("sbagliata")
            self.query_one("#esame-mini", Static).update(mini_pitonino("triste"))
            fb = Text.assemble(("✘ No. ", "bold #ff5555"), (d["spiegazione"], "#f8f8f2"))
        p.salva()
        self.query_one("#feedback", Static).update(fb)
        av = self.query_one("#b-avanti", Button)
        av.label = "Avanti ▶" if self.pos + 1 < len(self.ordine) else "Risultato ▶"
        av.display = True
        av.focus()
        self.aggiorna_stato()

    def action_avanti(self) -> None:
        if not self.risposto or self.finito:
            return
        if self.pos + 1 < len(self.ordine):
            self.pos += 1
            self.mostra_domanda()
        else:
            self.finisci()

    def action_abbandona(self) -> None:
        if self.finito:
            return

        def fatto(si: bool | None) -> None:
            if si:
                self.finito = True
                self.app.pop_screen()

        cosa = "il ripasso" if self.ripasso else "l'esame"
        self.app.push_screen(Conferma(f"Vuoi abbandonare {cosa}?\nQuesto tentativo non verrà contato.", "Abbandona", "Continua"), fatto)

    def finisci(self) -> None:
        if self.finito:
            return
        self.finito = True
        l = self.livello
        n = len(self.ordine)
        # in caso di tempo scaduto, le domande rimaste sono sbagliate
        rimaste = self.ordine[self.pos + (1 if self.risposto else 0):]
        self.sbagliate += rimaste
        pct = self.giuste / n
        p: Progressi = self.app.progressi
        argomenti = [self.descrivi(self.livello["domande"][i]) for i in self.sbagliate]

        if self.ripasso:
            xp = 5 * self.giuste
            p.aggiungi_xp(xp)
            p.salva()
            self.query_one(Hud).aggiorna()
            self.app.push_screen(Risultato(True, self.giuste, n, f"+{xp} XP", argomenti, ripasso=True), lambda _: self.app.pop_screen())
            return

        p.punteggi[l["id"]] = max(pct, p.punteggi.get(l["id"], 0))
        p.salva()
        nota = f"Punteggio: {self.giuste}/{n}  ({pct:.0%})"
        if pct >= l["soglia"]:
            n_stelle = 3 if pct >= 0.95 else 2 if pct >= 0.85 else 1
            self.vittoria(n_stelle, nota)
            return

        def dopo(scelta: str | None) -> None:
            if scelta == "riprova":
                self.app.apri_livello(l["id"])
            else:
                self.app.pop_screen()

        self.app.push_screen(Risultato(False, self.giuste, n, nota, argomenti), dopo)


class Risultato(ModalScreen[str]):
    """Fine di un ripasso, o esame non superato."""

    BINDINGS = [
        Binding("enter", "scelta('ok')", "OK"),
        Binding("r", "scelta('riprova')", "Riprova"),
        Binding("escape,m", "scelta('mappa')", "Percorso"),
    ]

    def __init__(self, ok: bool, giuste: int, n: int, nota: str, argomenti: list[str], ripasso: bool = False) -> None:
        super().__init__()
        self.ok, self.giuste, self.n, self.nota, self.argomenti, self.ripasso = ok, giuste, n, nota, argomenti, ripasso

    def compose(self) -> ComposeResult:
        with Vertical(id="risultato"):
            yield Static(id="r-testo")
            with Horizontal(id="v-bottoni"):
                if self.ripasso:
                    yield Button("✔ Fatto", id="mappa", variant="success")
                else:
                    yield Button("↺ Riprova", id="riprova", variant="success")
                    yield Button("◈ Percorso", id="mappa")

    def on_mount(self) -> None:
        pct = self.giuste / self.n
        t = Text(justify="center")
        if self.ripasso:
            t.append("R I P A S S O   F I N I T O\n\n", style="bold #f1fa8c")
        else:
            t.append("E S A M E   N O N   S U P E R A T O\n\n", style="bold #ff5555")
        t.append(f"{self.giuste}/{self.n}", style="bold #f8f8f2")
        t.append(f"   {pct:.0%}\n", style="bold #8be9fd")
        colore = "#50fa7b" if pct >= 0.7 else "#ff5555"
        t.append_text(barra(pct, 40, colore))
        t.append("\n")
        if not self.ripasso:
            t.append("Serve almeno il 70%. ", style="#f8f8f2")
            t.append("Non mollare: all'esame vero si arriva così!\n", style="italic #6272a4")
        t.append(f"\n{self.nota}\n", style="bold #50fa7b" if self.ripasso else "#f8f8f2")
        if self.argomenti:
            t.append("\nDa ripassare:\n", style="bold #ffb86c")
            for a in self.argomenti[:8]:
                t.append(f"• {a}\n", style="#f8f8f2")
            if len(self.argomenti) > 8:
                t.append(f"... e altri {len(self.argomenti) - 8}\n", style="#6272a4")
            t.append("\nLe domande sbagliate finiscono nel Ripasso (tasto r sul percorso).", style="italic #6272a4")
        self.query_one("#r-testo", Static).update(t)
        self.query("Button").first().focus()

    def action_scelta(self, s: str) -> None:
        if s == "ok":
            s = "mappa" if self.ripasso else "riprova"
        if s == "riprova" and self.ripasso:
            return
        self.dismiss(s)

    @on(Button.Pressed)
    def _b(self, ev: Button.Pressed) -> None:
        self.dismiss(ev.button.id)


# ----------------------------------------------------------------- vittoria
class Vittoria(ModalScreen[str]):
    BINDINGS = [
        Binding("enter", "scelta('avanti')", "Avanti"),
        Binding("r", "scelta('riprova')", "Riprova"),
        Binding("escape,m", "scelta('mappa')", "Percorso"),
    ]

    def __init__(self, mondo, livello, n_stelle, guadagno, nuovo_rango, nota: str = "") -> None:
        super().__init__()
        self.mondo, self.livello = mondo, livello
        self.n_stelle, self.guadagno, self.nuovo_rango, self.nota = n_stelle, guadagno, nuovo_rango, nota
        self.ultimo_del_mondo = livello["id"] == mondo["livelli"][-1]["id"]
        self.fine_gioco = successivo(livello["id"]) is None

    def compose(self) -> ComposeResult:
        with Vertical(id="vittoria"):
            yield Static(id="v-titolo")
            yield Static(id="v-stelle")
            yield Static(id="v-xp")
            yield Static(id="v-extra")
            with Horizontal(id="v-bottoni"):
                yield Button("▶ Avanti", id="avanti", variant="success")
                if self.n_stelle < 3:
                    yield Button("↺ Riprova per 3★", id="riprova")
                yield Button("◈ Percorso", id="mappa")

    def on_mount(self) -> None:
        c = self.mondo["colore"]

        def blocco(arte_ascii: str, stile: str, grande: str, piccolo: str) -> Group:
            parti = []
            if arte_ascii:
                parti.append(Align.center(Text(arte_ascii.strip("\n"), style=stile, no_wrap=True)))
                parti.append(Text(""))
            parti.append(Align.center(Text(grande, style=f"bold {c}")))
            parti.append(Align.center(Text(piccolo, style="#f8f8f2")))
            return Group(*parti)

        if self.fine_gioco:
            c = "#50fa7b"
            titolo = blocco(arte.TROFEO, "bold #f1fa8c", "HAI COMPLETATO SERPENTE!", "Sei pronto per la certificazione PCAP. Sul serio.")
        elif self.livello["tipo"] == "esame":
            sez = sezione_di(self.mondo)
            sotto = f"Sei pronto per il {sez['cert']}!" if sez.get("cert") and self.n_stelle >= 2 else self.livello["titolo"]
            titolo = blocco(arte.TROFEO, "bold #f1fa8c", "E S A M E   S U P E R A T O", sotto)
        elif self.ultimo_del_mondo:
            titolo = blocco(self.mondo["arte"], c, "U N I T À   C O M P L E T A T A", self.mondo["nome"])
        else:
            titolo = blocco("", c, "L I V E L L O   S U P E R A T O", self.livello["titolo"])
        self.query_one("#v-titolo", Static).update(titolo)
        if self.guadagno:
            xp = Text(f"+{self.guadagno} XP", style="bold #50fa7b", justify="center")
        else:
            xp = Text("nessun XP extra (record non battuto)", style="#6272a4", justify="center")
        self.query_one("#v-xp", Static).update(xp)
        extra = Text(justify="center")
        if self.nota:
            extra.append(self.nota + "\n", style="bold #8be9fd")
        if self.nuovo_rango:
            extra.append("▲ NUOVO RANGO: ", style="bold #ffb86c")
            extra.append(self.nuovo_rango.upper(), style="bold #f1fa8c")
            extra.append("\n")
        p: Progressi = self.app.progressi
        if p.xp_oggi() >= OBIETTIVO_GIORNALIERO and p.xp_oggi() - self.guadagno < OBIETTIVO_GIORNALIERO:
            extra.append("◎ OBIETTIVO DI OGGI RAGGIUNTO!\n", style="bold #50fa7b")
        if self.n_stelle < 3:
            if self.livello["tipo"] == "esame":
                extra.append("3 stelle dal 95% di risposte giuste.", style="italic #6272a4")
            else:
                extra.append("Riprova senza aiuti e con meno errori per 3 stelle!", style="italic #6272a4")
        self.query_one("#v-extra", Static).update(extra)
        self._mostrate = 0
        self._disegna_stelle()
        for k in range(1, 4):
            self.set_timer(0.25 * k, self._stella)
        self.query_one("#avanti").focus()
        if self.fine_gioco:
            self.query_one("#avanti", Button).label = "◈ Fine!"

    def _stella(self) -> None:
        self._mostrate += 1
        self._disegna_stelle()

    def _disegna_stelle(self) -> None:
        t = Text(no_wrap=True)
        for riga in STELLA_GRANDE:
            for i in range(3):
                piena = i < min(self._mostrate, self.n_stelle)
                t.append(riga + "   ", style="bold #f1fa8c" if piena else "#44475a")
            t.append("\n")
        t.rstrip()
        self.query_one("#v-stelle", Static).update(Align.center(t))

    def action_scelta(self, s: str) -> None:
        if s == "riprova" and self.n_stelle >= 3:
            return
        self.dismiss(s)

    @on(Button.Pressed)
    def _b(self, ev: Button.Pressed) -> None:
        self.dismiss(ev.button.id)


# ----------------------------------------------------------------- glossario
class Glossario(ModalScreen):
    """I termini tecnici in inglese, spiegati in italiano. Si filtra scrivendo."""

    BINDINGS = [Binding("escape", "app.pop_screen", "Chiudi")]

    def compose(self) -> ComposeResult:
        with Vertical(id="glossario"):
            yield Static(Text.assemble(("GLOSSARIO", "bold #f1fa8c"),
                                       ("   i termini tecnici restano in inglese, come all'esame", "italic #6272a4")), id="g-titolo")
            yield Input(placeholder="cerca un termine (es. slicing, scope, closure)...", id="g-cerca")
            with VerticalScroll(id="g-lista"):
                yield Static(id="g-testo")

    def on_mount(self) -> None:
        self.mostra("")
        self.query_one("#g-cerca").focus()

    @on(Input.Changed, "#g-cerca")
    def _cerca(self, ev: Input.Changed) -> None:
        self.mostra(ev.value)

    def mostra(self, filtro: str) -> None:
        f = filtro.strip().lower()
        tab = Table(box=None, expand=True, show_header=False, padding=(0, 1))
        tab.add_column(width=26)
        tab.add_column(ratio=2)
        tab.add_column(ratio=1)
        trovati = 0
        for gruppo, voci in GLOSSARIO:
            righe = [v for v in voci if not f or f in v[0].lower() or f in v[1].lower()]
            if not righe:
                continue
            tab.add_row(Text(f"\n{gruppo.upper()}", style="bold #bd93f9"), "", "")
            for termine, spiegazione, esempio in righe:
                trovati += 1
                tab.add_row(Text(termine, style="bold #50fa7b"), Text(spiegazione, style="#f8f8f2"),
                            Text(esempio, style="#8be9fd"))
        if not trovati:
            self.query_one("#g-testo", Static).update(Text(f"Nessun termine trovato per '{filtro}'.", style="#6272a4"))
            return
        self.query_one("#g-testo", Static).update(tab)


# ----------------------------------------------------------------- app
class Serpente(App):
    CSS_PATH = "serpente.tcss"
    TITLE = "Serpente"

    def __init__(self) -> None:
        super().__init__()
        self.progressi = Progressi()

    def on_mount(self) -> None:
        self.theme = "dracula"
        self.push_screen(Titolo())

    def apri_livello(self, livello_id: str) -> None:
        _, l = trova(livello_id)
        tipi = {"codice": LivelloCodice, "quiz": LivelloQuiz, "esame": LivelloEsame}
        schermo = tipi[l["tipo"]](livello_id)
        if isinstance(self.screen, BaseLivello):
            self.switch_screen(schermo)
        else:
            self.push_screen(schermo)

    def action_glossario(self) -> None:
        if not isinstance(self.screen, Glossario):
            self.push_screen(Glossario())

    def action_ripasso(self) -> None:
        r = crea_ripasso(self.progressi)
        if r is None:
            self.notify("Completa qualche quiz prima: il ripasso usa le domande che hai già incontrato.",
                        title="Niente da ripassare", severity="warning")
            return
        self.push_screen(LivelloEsame(r))


def main() -> None:
    Serpente().run()


if __name__ == "__main__":
    main()
