"""Sezione 1 - Principiante: print, variabili, if, cicli."""

MONDI = [
    {
        "id": 1,
        "nome": "Il Villaggio di Print",
        "colore": "#50fa7b",
        "arte": r"""
     /\      /\        /\
    /  \    /  \  /\  /  \
   /____\  /____\/  \/____\
   | [] |  | [] |____| [] |
   |____|__|____|____|____|""",
        "livelli": [
            {
                "tipo": "codice",
                "titolo": "Ciao, mondo!",
                "xp": 50,
                "lezione": """
# La prima magia: `print`

Ogni programmatore inizia così. `print` **mostra sullo schermo** quello che
gli dai tra le parentesi.

```python
print("Sono vivo!")
```

Il testo va tra **virgolette** `"..."`: in Python si chiama *stringa*.

> Le parentesi e le virgolette vanno sempre **in coppia**: una apre, una chiude.
""",
                "missione": 'Stampa esattamente: Ciao, mondo!',
                "codice": "# Scrivi qui sotto la tua prima riga di codice\n",
                "stdout": "Ciao, mondo!",
                "aiuto": 'Usa print("...") e metti il testo tra le virgolette.',
                "soluzione": 'print("Ciao, mondo!")',
            },
            {
                "tipo": "codice",
                "titolo": "Più righe",
                "xp": 50,
                "lezione": """
# Una riga, un `print`

Python esegue il codice **dall'alto verso il basso**, una riga alla volta.
Ogni `print` va a capo da solo.

```python
print("Primo")
print("Secondo")
```

Le righe che iniziano con `#` sono **commenti**: Python le ignora.
Servono a te per prendere appunti.
""",
                "missione": "Stampa su tre righe: Python, è, fantastico (una parola per riga, senza virgole).",
                "codice": "# Tre righe, tre print\n",
                "stdout": "Python\nè\nfantastico",
                "aiuto": "Ti servono tre print, uno sotto l'altro.",
                "soluzione": 'print("Python")\nprint("è")\nprint("fantastico")',
            },
            {
                "tipo": "quiz",
                "titolo": "Somma di stringhe?",
                "xp": 30,
                "lezione": """
# Testo + testo

Con `+` puoi **attaccare** due stringhe una all'altra.
Attenzione: `"3"` tra virgolette è testo, non un numero!
""",
                "domanda": "Cosa stampa questo codice?",
                "snippet": 'print("3" + "4")',
                "opzioni": ["7", "34", "3 + 4", "Errore"],
                "giusta": 1,
                "spiegazione": '"3" e "4" sono stringhe: il + le incolla e diventano "34".',
            },
            {
                "tipo": "codice",
                "titolo": "Il moltiplicatore",
                "xp": 60,
                "lezione": """
# Testo * numero

Moltiplicare una stringa per un numero la **ripete**:

```python
print("ha" * 3)   # hahaha
```

Perfetto per disegnare linee e cornici in ASCII!
""",
                "missione": "Stampa una linea di 20 segni = usando l'operatore *.",
                "codice": "# Una linea lunga 20\n",
                "stdout": "=" * 20,
                "richiede": [(r"\*", "Usa l'operatore * invece di scrivere 20 volte ="), ],
                "aiuto": 'print("=" * 20)  ...quasi: prova a scriverlo tu!',
                "soluzione": 'print("=" * 20)',
            },
        ],
    },
    {
        "id": 2,
        "nome": "La Foresta delle Variabili",
        "colore": "#8be9fd",
        "arte": r"""
      ^      ^^       ^      ^^
     /|\    /||\     /|\    /||\
    /_|_\  /_||_\   /_|_\  /_||_\
      |      ||       |      ||
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~""",
        "livelli": [
            {
                "tipo": "codice",
                "titolo": "Scatole con un nome",
                "xp": 60,
                "lezione": """
# Le variabili

Una **variabile** è una scatola con un'etichetta. Con `=` ci metti dentro un valore:

```python
monete = 10
monete = monete + 5   # prende 10, aggiunge 5, rimette nella scatola
print(monete)         # 15
```

`=` non vuol dire "uguale": vuol dire **"metti dentro"**.
""",
                "missione": "Hai 10 monete. Trovi un forziere con 25 monete: aggiorna la variabile e stampala (35).",
                "codice": "monete = 10\n# aggiungi le 25 monete del forziere qui\n\nprint(monete)\n",
                "stdout": "35",
                "richiede": [(r"monete\s*(=\s*monete\s*\+|\+=)", "Aggiorna la variabile monete, non scrivere direttamente 35")],
                "aiuto": "monete = monete + 25   oppure   monete += 25",
                "soluzione": "monete = 10\nmonete += 25\nprint(monete)",
            },
            {
                "tipo": "quiz",
                "titolo": "Divisioni strane",
                "xp": 40,
                "lezione": """
# Le operazioni

| Simbolo | Cosa fa | Esempio |
|---|---|---|
| `+ - *` | somma, sottrazione, prodotto | `2 * 3` -> `6` |
| `/` | divisione (sempre con virgola) | `7 / 2` -> `3.5` |
| `//` | divisione **intera** | `7 // 2` -> `3` |
| `%` | **resto** della divisione | `7 % 2` -> `1` |
| `**` | potenza | `2 ** 3` -> `8` |
""",
                "domanda": "Cosa stampa?",
                "snippet": "print(17 // 5, 17 % 5)",
                "opzioni": ["3.4 0", "3 2", "3 3", "4 2"],
                "giusta": 1,
                "spiegazione": "17 diviso 5 fa 3 con resto 2: // dà 3, % dà 2.",
            },
            {
                "tipo": "codice",
                "titolo": "Le f-string",
                "xp": 70,
                "lezione": """
# Mettere variabili nel testo

Metti una `f` prima delle virgolette e scrivi le variabili tra `{}`:

```python
eroe = "Leo"
vita = 3
print(f"{eroe} ha {vita} vite")   # Leo ha 3 vite
```

È il modo più comodo e moderno per costruire frasi.
""",
                "missione": "Usa una f-string per stampare: Ada è al livello 7",
                "codice": 'nome = "Ada"\nlivello = 7\n\n',
                "stdout": "Ada è al livello 7",
                "richiede": [(r"\bf[\"']", "Usa una f-string: f\"...\""), (r"\{\s*nome\s*\}", "Inserisci {nome} nella f-string")],
                "aiuto": "print(f\"{nome} è al livello {livello}\")",
                "soluzione": "nome = \"Ada\"\nlivello = 7\nprint(f\"{nome} è al livello {livello}\")",
            },
            {
                "tipo": "codice",
                "titolo": "Testo o numero?",
                "xp": 70,
                "lezione": """
# Convertire i tipi

`"20"` e `20` sono diversi: il primo è **testo** (`str`), il secondo un **numero** (`int`).

```python
testo = "20"
numero = int(testo)   # da testo a numero intero
print(numero + 1)     # 21
```

Altre conversioni: `float("2.5")`, `str(42)`.
""",
                "missione": "eta è una stringa. Convertila e stampa l'età dell'anno prossimo (21).",
                "codice": 'eta = "20"\n\nprint(eta + 1)   # questo esplode! sistemalo\n',
                "stdout": "21",
                "richiede": [(r"\bint\s*\(", "Usa int(...) per convertire")],
                "aiuto": "print(int(eta) + 1)",
                "soluzione": 'eta = "20"\nprint(int(eta) + 1)',
            },
            {
                "tipo": "quiz",
                "titolo": "Di che tipo sei?",
                "xp": 40,
                "lezione": """
# I tipi base

- `int` - numeri interi: `3`, `-10`
- `float` - numeri con la virgola (si usa il **punto**): `3.0`, `0.5`
- `str` - testo: `"ciao"`
- `bool` - vero/falso: `True`, `False`

`type(x)` ti dice il tipo di qualsiasi cosa.
""",
                "domanda": "Cosa stampa?",
                "snippet": "x = 10 / 2\nprint(type(x).__name__)",
                "opzioni": ["int", "float", "str", "5"],
                "giusta": 1,
                "spiegazione": "La divisione / restituisce sempre un float: 10 / 2 = 5.0",
            },
        ],
    },
    {
        "id": 3,
        "nome": "Il Ponte delle Decisioni",
        "colore": "#f1fa8c",
        "arte": r"""
            ___________________
     ______/ | | | | | | | | | \______
    ~~~~~~~|=|=|=|=|=|=|=|=|=|=|~~~~~~~
    ~~~~ ~~~~~~ ~~~~~ ~~~~~ ~~~~~ ~~~~""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Bivio",
                "xp": 40,
                "lezione": """
# `if` / `else`

Il programma sceglie una strada in base a una **condizione**:

```python
if vita > 0:
    print("Continua!")
else:
    print("Game over")
```

- Dopo la condizione ci vanno i **due punti** `:`
- Il codice dentro va **indentato** di 4 spazi (premi Tab).
  In Python l'**indentation** non è estetica: fa parte della sintassi

Confronti: `==` uguale, `!=` diverso, `<`, `>`, `<=`, `>=`
""",
                "domanda": "Cosa stampa?",
                "snippet": 'x = 5\nif x >= 5:\n    print("A")\nelse:\n    print("B")',
                "opzioni": ["A", "B", "A e B", "Niente"],
                "giusta": 0,
                "spiegazione": "5 >= 5 è vero (maggiore O uguale), quindi entra nel primo ramo.",
            },
            {
                "tipo": "codice",
                "titolo": "Il segno",
                "xp": 80,
                "lezione": """
# `elif`: più di due strade

```python
if temperatura > 30:
    stato = "caldo"
elif temperatura > 15:
    stato = "mite"
else:
    stato = "freddo"
```

Python controlla dall'alto e **si ferma al primo** ramo vero.

## Le funzioni (anteprima)

Da qui la missione è dentro una **funzione**: una macchinetta che riceve
un valore (`n`) e con `return` restituisce il risultato. Il gioco la prova
con tanti numeri diversi. Le studierai bene nella Torre!
""",
                "missione": 'Completa segno(n): restituisci "positivo", "negativo" oppure "zero".',
                "codice": 'def segno(n):\n    # scrivi qui il tuo if / elif / else\n    return "?"\n',
                "casi": [("segno(5)", "positivo"), ("segno(-3)", "negativo"), ("segno(0)", "zero"), ("segno(1000)", "positivo")],
                "aiuto": 'if n > 0:\n    return "positivo"\nelif ... ',
                "soluzione": 'def segno(n):\n    if n > 0:\n        return "positivo"\n    elif n < 0:\n        return "negativo"\n    else:\n        return "zero"',
            },
            {
                "tipo": "quiz",
                "titolo": "E / O / NON",
                "xp": 40,
                "lezione": """
# Combinare condizioni

- `and` - vero solo se **entrambe** sono vere
- `or` - vero se **almeno una** è vera
- `not` - inverte: `not True` è `False`

```python
if ha_chiave and porta_vicina:
    print("Apri la porta")
```
""",
                "domanda": "Cosa stampa?",
                "snippet": "a = True\nb = False\nprint(not a or b)",
                "opzioni": ["True", "False", "None", "Errore"],
                "giusta": 1,
                "spiegazione": "not a = False; False or False = False.",
            },
            {
                "tipo": "codice",
                "titolo": "La biglietteria",
                "xp": 100,
                "lezione": """
# Ordine delle condizioni

Quando hai tante fasce, **l'ordine conta**: metti prima i casi più specifici.

```python
if punti >= 90:
    voto = "A"
elif punti >= 70:
    voto = "B"
else:
    voto = "C"
```
""",
                "missione": 'biglietto(eta): sotto 6 anni "gratis", sotto 18 "ridotto", da 65 in su "senior", altrimenti "intero".',
                "codice": "def biglietto(eta):\n    \n",
                "casi": [("biglietto(3)", "gratis"), ("biglietto(6)", "ridotto"), ("biglietto(17)", "ridotto"),
                         ("biglietto(18)", "intero"), ("biglietto(64)", "intero"), ("biglietto(65)", "senior"), ("biglietto(90)", "senior")],
                "aiuto": "Parti con if eta < 6: ... poi elif eta < 18: ... poi elif eta >= 65: ...",
                "soluzione": 'def biglietto(eta):\n    if eta < 6:\n        return "gratis"\n    elif eta < 18:\n        return "ridotto"\n    elif eta >= 65:\n        return "senior"\n    else:\n        return "intero"',
            },
        ],
    },
    {
        "id": 4,
        "nome": "Le Grotte dei Cicli",
        "colore": "#ffb86c",
        "arte": r"""
    ___________________________________
   /  ___      ___       ___      ___  \
  /  /   \    /   \     /   \    /   \  \
 /__/_____\__/_____\___/_____\__/_____\__\
   <@>  <@>   o o o   <@>   o o   <@>   """,
        "livelli": [
            {
                "tipo": "codice",
                "titolo": "Conta fino a 5",
                "xp": 80,
                "lezione": """
# Il ciclo `for`

Ripete il codice per ogni elemento. `range` genera i numeri:

```python
for i in range(3):
    print("Giro", i)     # Giro 0, Giro 1, Giro 2
```

- `range(5)` -> 0, 1, 2, 3, 4 (si ferma **prima** del 5!)
- `range(1, 5)` -> 1, 2, 3, 4
""",
                "missione": "Con un for stampa i numeri da 1 a 5, uno per riga.",
                "codice": "# niente 5 print: usa un ciclo!\n",
                "stdout": "1\n2\n3\n4\n5",
                "richiede": [(r"\bfor\b", "Usa un ciclo for")],
                "aiuto": "for i in range(1, 6):\n    print(i)",
                "soluzione": "for i in range(1, 6):\n    print(i)",
            },
            {
                "tipo": "quiz",
                "titolo": "Il passo",
                "xp": 40,
                "lezione": """
# `range` con il passo

`range(inizio, fine, passo)`: il terzo numero dice **di quanto saltare**.

```python
list(range(0, 10, 2))   # [0, 2, 4, 6, 8]
list(range(5, 0, -1))   # [5, 4, 3, 2, 1]
```
""",
                "domanda": "Cosa stampa?",
                "snippet": "print(list(range(2, 10, 3)))",
                "opzioni": ["[2, 5, 8]", "[2, 5, 8, 11]", "[3, 6, 9]", "[2, 3, 4]"],
                "giusta": 0,
                "spiegazione": "Parte da 2, salta di 3: 2, 5, 8. L'11 supera il 10, quindi stop.",
            },
            {
                "tipo": "codice",
                "titolo": "L'accumulatore",
                "xp": 100,
                "lezione": """
# Accumulare nel ciclo

Trucco classico: una variabile che parte da 0 e **cresce a ogni giro**.

```python
totale = 0
for x in range(1, 4):
    totale += x      # 1, poi 3, poi 6
print(totale)        # 6
```
""",
                "missione": "somma_fino(n) restituisce 1 + 2 + ... + n usando un ciclo.",
                "codice": "def somma_fino(n):\n    totale = 0\n    # il tuo ciclo qui\n    return totale\n",
                "casi": [("somma_fino(1)", 1), ("somma_fino(3)", 6), ("somma_fino(10)", 55), ("somma_fino(100)", 5050), ("somma_fino(0)", 0)],
                "richiede": [(r"\b(for|while)\b", "Usa un ciclo")],
                "aiuto": "for i in range(1, n + 1):\n    totale += i",
                "soluzione": "def somma_fino(n):\n    totale = 0\n    for i in range(1, n + 1):\n        totale += i\n    return totale",
            },
            {
                "tipo": "codice",
                "titolo": "Conto alla rovescia",
                "xp": 100,
                "lezione": """
# Il ciclo `while`

Ripete **finché** la condizione è vera:

```python
energia = 3
while energia > 0:
    print("Corro!")
    energia -= 1
```

Ricorda di cambiare la variabile dentro il ciclo, o non finirà mai!
(Tranquillo: il gioco ferma i cicli infiniti dopo pochi secondi.)
""",
                "missione": "Con while stampa 5, 4, 3, 2, 1 (uno per riga) e poi: Decollo!",
                "codice": "n = 5\n",
                "stdout": "5\n4\n3\n2\n1\nDecollo!",
                "richiede": [(r"\bwhile\b", "Usa un ciclo while")],
                "aiuto": "while n > 0:\n    print(n)\n    n -= 1\nprint(\"Decollo!\")",
                "soluzione": 'n = 5\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("Decollo!")',
            },
            {
                "tipo": "codice",
                "titolo": "La piramide ASCII",
                "xp": 120,
                "lezione": """
# Disegnare con i cicli

Unisci cicli e moltiplicazione di stringhe e disegni qualsiasi cosa:

```python
for i in range(1, 4):
    print("#" * i)
# #
# ##
# ###
```
""",
                "missione": "Disegna una piramide di 5 righe centrata: la riga i ha (5-i) spazi e (2*i-1) asterischi.",
                "codice": "altezza = 5\n",
                "stdout": "    *\n   ***\n  *****\n *******\n*********",
                "richiede": [(r"\bfor\b|\bwhile\b", "Usa un ciclo")],
                "aiuto": 'for i in range(1, altezza + 1):\n    print(" " * (altezza - i) + "*" * (2 * i - 1))',
                "soluzione": 'altezza = 5\nfor i in range(1, altezza + 1):\n    print(" " * (altezza - i) + "*" * (2 * i - 1))',
            },
        ],
    },
]
