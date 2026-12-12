"""Sezione 2 - Intermedio: tutto il programma della certificazione PCEP-30-02.

Gli id di mondi e livelli sono assegnati in automatico (vedi __init__.py).
Nei quiz, "stampa": True significa che l'output dello snippet deve essere
esattamente la risposta giusta (lo controlla valida_livelli()).
"""

MONDI = [
    {
        "nome": "L'Officina dei Numeri",
        "colore": "#8be9fd",
        "arte": r"""
     ___________________________
    |  0b101   0o17   0xFF  1e3 |
    |  [7][8][9]  [+]  [<<] [&] |
    |  [4][5][6]  [-]  [>>] [|] |
    |  [1][2][3]  [*]  [**] [^] |
    |__[0]_[.]_[=]__[/]__[%]_[~]|""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Literal",
                "xp": 50,
                "lezione": """
# Literal: i valori scritti nel codice

Un **literal** è un valore scritto direttamente nel codice.

| Scrivi | Tipo | Valore |
|---|---|---|
| `42`, `-7`, `1_000_000` | `int` | il `_` serve solo a leggere meglio |
| `3.14`, `.5`, `2.` | `float` | `.5` vale `0.5` |
| `1e3`, `2.5E-2` | `float` | notazione scientifica: `1e3` = `1000.0` |
| `True`, `False` | `bool` | in realtà valgono `1` e `0` |
| `None` | `NoneType` | "nessun valore" |

> Basta **un** float in un calcolo e il risultato diventa float: `1 + 2.0` = `3.0`.
""",
                "domanda": "Cosa stampa?",
                "snippet": "print(1_000 + 1e2)",
                "opzioni": ["1100", "1100.0", "1_0100", "Errore"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "1_000 è l'intero 1000, 1e2 è il float 100.0: la somma è un float, 1100.0.",
            },
            {
                "tipo": "quiz",
                "titolo": "Binario, ottale, esadecimale",
                "xp": 60,
                "lezione": """
# Altre basi numeriche

Lo stesso numero si può scrivere in basi diverse con un **prefisso**:

| Base | Prefisso | Esempio | Valore |
|---|---|---|---|
| 2 (binario) | `0b` | `0b1010` | 10 |
| 8 (ottale) | `0o` | `0o17` | 15 |
| 16 (esadecimale) | `0x` | `0xFF` | 255 |

E al contrario: `bin(10)` -> `'0b1010'`, `oct(15)` -> `'0o17'`, `hex(255)` -> `'0xff'`.

`int("ff", 16)` legge un testo in base 16 -> `255`.

> All'esame PCEP queste domande ci sono sempre: impara a convertire a mente
> i numeri piccoli. In binario ogni cifra vale il doppio della precedente:
> `1, 2, 4, 8, 16...` quindi `0b101` = 4 + 1 = 5.
""",
                "domanda": "Cosa stampa?",
                "snippet": "print(0b101 + 0o10 + 0x1F)",
                "opzioni": ["44", "1018", "50", "Errore"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "0b101 = 5, 0o10 = 8, 0x1F = 16 + 15 = 31. Totale 44.",
            },
            {
                "tipo": "codice",
                "titolo": "Il convertitore binario",
                "xp": 120,
                "lezione": """
# Da decimale a binario, a mano

Il trucco: dividi per 2 e prendi il **resto**, finché il numero arriva a 0.
I resti, letti **dal basso**, sono le cifre binarie.

```
13 // 2 = 6  resto 1
 6 // 2 = 3  resto 0
 3 // 2 = 1  resto 1
 1 // 2 = 0  resto 1     ->  1101
```

In Python: `n % 2` è il resto, `n //= 2` divide e riassegna.
Per mettere una cifra **davanti** a una stringa: `cifre = str(r) + cifre`.
""",
                "missione": 'in_binario(n) restituisce la stringa binaria di n, senza "0b". Es: in_binario(13) -> "1101". Vietato bin()!',
                "codice": "def in_binario(n):\n    if n == 0:\n        return \"0\"\n    cifre = \"\"\n    # dividi per 2 finché n diventa 0\n    return cifre\n",
                "casi": [("in_binario(13)", "1101"), ("in_binario(0)", "0"), ("in_binario(1)", "1"),
                         ("in_binario(10)", "1010"), ("in_binario(255)", "11111111")],
                "vietato": [(r"\bbin\s*\(|\bformat\s*\(|:b\}", "Niente bin() o format: fai tu le divisioni!")],
                "aiuto": "while n > 0:\n    cifre = str(n % 2) + cifre\n    n //= 2",
                "soluzione": 'def in_binario(n):\n    if n == 0:\n        return "0"\n    cifre = ""\n    while n > 0:\n        cifre = str(n % 2) + cifre\n        n //= 2\n    return cifre',
            },
            {
                "tipo": "quiz",
                "titolo": "Chi viene prima?",
                "xp": 60,
                "lezione": """
# Operator precedence

Dalla più **alta** alla più bassa:

| Precedenza | Operatori |
|---|---|
| 1 | `**` (potenza) |
| 2 | `+x`, `-x`, `~x` (operatori **unary**) |
| 3 | `*`, `/`, `//`, `%` |
| 4 | `+`, `-` |
| 5 | `<<`, `>>` |
| 6 | `&`, poi `^`, poi `\\|` |
| 7 | `==`, `!=`, `<`, `>`, `<=`, `>=` |
| 8 | `not`, poi `and`, poi `or` |

Due trappole classiche:

- `**` si legge **da destra**: `2 ** 3 ** 2` = `2 ** 9` = `512`
- `**` batte il meno unario: `-2 ** 2` = `-(2 ** 2)` = `-4`

A parità di precedenza gli altri operatori vanno da **sinistra a destra**
(si dice che sono **left-associative**; `**` invece è **right-associative**).
""",
                "domanda": "Cosa stampa?",
                "snippet": "print(2 ** 3 ** 2, -2 ** 2)",
                "opzioni": ["64 4", "512 -4", "64 -4", "512 4"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "3 ** 2 si calcola per primo (destra verso sinistra): 2 ** 9 = 512. E -2 ** 2 è -(2 ** 2) = -4.",
            },
            {
                "tipo": "quiz",
                "titolo": "Operatori bitwise",
                "xp": 70,
                "lezione": """
# Operatori bitwise

Lavorano sulle cifre binarie, una colonna alla volta:

```
6 = 110
3 = 011
6 & 3 = 010 = 2    AND: 1 solo se entrambi 1
6 | 3 = 111 = 7    OR:  1 se almeno uno è 1
6 ^ 3 = 101 = 5    XOR: 1 se sono diversi
```

- `~x` = `-x - 1` (inverte tutti i bit): `~6` = `-7`
- `x << n` sposta a sinistra = moltiplica per 2^n: `1 << 3` = `8`
- `x >> n` sposta a destra = divide (intero) per 2^n: `20 >> 2` = `5`
""",
                "domanda": "Cosa stampa?",
                "snippet": "print(6 & 3, 6 | 3, 6 ^ 3, ~6, 1 << 3)",
                "opzioni": ["2 7 5 -7 8", "2 7 5 -6 8", "3 6 5 -7 8", "2 7 4 -7 6"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "110 & 011 = 010 (2), | = 111 (7), ^ = 101 (5). ~6 = -6 - 1 = -7. 1 << 3 = 8.",
            },
            {
                "tipo": "codice",
                "titolo": "L'orologio digitale",
                "xp": 120,
                "lezione": """
# `//` e `%` lavorano in coppia

`//` dice **quante volte** ci sta, `%` dice **quanto avanza**:

```python
minuti = 135
ore = minuti // 60      # 2
resto = minuti % 60     # 15
```

Per scrivere un numero sempre con 2 cifre si usa il **formato** nella f-string:

```python
print(f"{7:02d}")   # 07   (0 = riempi con zeri, 2 = larghezza, d = intero)
```
""",
                "missione": 'orario(secondi) restituisce il testo "HH:MM:SS". Es: orario(3661) -> "01:01:01".',
                "codice": "def orario(secondi):\n    ore = 0\n    minuti = 0\n    sec = 0\n    # calcola ore, minuti e secondi con // e %\n    return f\"{ore:02d}:{minuti:02d}:{sec:02d}\"\n",
                "casi": [("orario(0)", "00:00:00"), ("orario(3661)", "01:01:01"), ("orario(45296)", "12:34:56"),
                         ("orario(86399)", "23:59:59"), ("orario(59)", "00:00:59")],
                "aiuto": "ore = secondi // 3600\nminuti = secondi % 3600 // 60\nsec = secondi % 60",
                "soluzione": 'def orario(secondi):\n    ore = secondi // 3600\n    minuti = secondi % 3600 // 60\n    sec = secondi % 60\n    return f"{ore:02d}:{minuti:02d}:{sec:02d}"',
            },
            {
                "tipo": "quiz",
                "titolo": "Float traditori",
                "xp": 70,
                "lezione": """
# I numeri con la virgola non sono esatti

Il computer salva i float in binario, e `0.1` in binario è un numero infinito
(come 1/3 in decimale). Quindi:

```python
0.1 + 0.2          # 0.30000000000000004
0.1 + 0.2 == 0.3   # False!
```

Altre cose da sapere:

- `int(3.9)` -> `3` e `int(-3.9)` -> `-3`: **tronca** verso lo zero
- `//` invece arrotonda **verso il basso**: `-7 // 2` -> `-4`
- `round(2.5)` -> `2` e `round(3.5)` -> `4`: a metà va al numero **pari**
- `round(x, 2)` arrotonda a 2 decimali, ma soffre degli stessi errori binari
- `abs(-5)` -> `5`
""",
                "domanda": "Cosa stampa?",
                "snippet": "print(0.1 + 0.2 == 0.3, int(-3.9), -7 // 2)",
                "opzioni": ["True -4 -3", "False -3 -4", "False -4 -4", "True -3 -3"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "0.1 + 0.2 non è esattamente 0.3. int() tronca verso zero (-3), // arrotonda verso il basso (-4).",
            },
        ],
    },
    {
        "nome": "Il Labirinto dei Cicli",
        "colore": "#ffb86c",
        "arte": r"""
    _______________________________
   | |_____ ____ |  ____|   _____ |
   |  ___ | |  |_| |  ___| |  |  ||
   | |  |___|  |___| |   | |__|  ||
   | |_____ ______ __|_| |____ __||
   |_______|______|____________|__|""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "break",
                "xp": 50,
                "lezione": """
# Uscire da un ciclo: `break`

`break` interrompe il ciclo **subito**, anche se mancavano giri:

```python
for n in range(100):
    if n * n > 50:
        break
print(n)   # 8
```

## `print` con `end` e `sep`

```python
print("a", "b", sep="-")    # a-b      (sep: cosa mettere tra i valori)
print("ciao", end=" ")      # non va a capo, mette uno spazio
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'for i in range(10):\n    if i == 3:\n        break\n    print(i, end=" ")',
                "opzioni": ["0 1 2", "0 1 2 3", "3", "0 1 2 4 5 6 7 8 9"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "Quando i vale 3 il break esce dal ciclo prima del print: escono solo 0, 1 e 2.",
            },
            {
                "tipo": "quiz",
                "titolo": "continue",
                "xp": 50,
                "lezione": """
# Saltare un giro: `continue`

`continue` salta **il resto di questo giro** e passa al successivo:

```python
for n in range(5):
    if n == 2:
        continue
    print(n)      # 0 1 3 4
```

## `pass`

`pass` non fa niente. Serve quando Python vuole un blocco ma tu non hai
ancora niente da scrivere:

```python
if x > 0:
    pass   # TODO
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'for i in range(6):\n    if i % 2:\n        continue\n    print(i, end="")',
                "opzioni": ["135", "024", "012345", "0"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "i % 2 vale 1 (vero) per i dispari: continue li salta. Restano 0, 2, 4.",
            },
            {
                "tipo": "codice",
                "titolo": "Numeri primi",
                "xp": 130,
                "lezione": """
# Cercare un divisore

Un numero è **primo** se è maggiore di 1 e si divide solo per 1 e per se stesso.

Idea: prova tutti i divisori da 2 a n-1. Se uno divide esattamente
(`n % d == 0`), il numero **non** è primo e puoi fermarti subito.

```python
for d in range(2, n):
    if n % d == 0:
        return False      # return esce anche dal ciclo
```

Se il ciclo finisce senza trovare divisori, è primo.
""",
                "missione": "primo(n) restituisce True se n è un numero primo, altrimenti False.",
                "codice": "def primo(n):\n    if n < 2:\n        return False\n    # cerca un divisore\n",
                "casi": [("primo(2)", True), ("primo(1)", False), ("primo(0)", False), ("primo(9)", False),
                         ("primo(13)", True), ("primo(97)", True), ("primo(100)", False)],
                "aiuto": "for d in range(2, n):\n    if n % d == 0:\n        return False\nreturn True",
                "soluzione": "def primo(n):\n    if n < 2:\n        return False\n    for d in range(2, n):\n        if n % d == 0:\n            return False\n    return True",
            },
            {
                "tipo": "quiz",
                "titolo": "Il ramo else dei cicli",
                "xp": 60,
                "lezione": """
# `else` dopo un ciclo

Strano ma vero: anche `for` e `while` possono avere un `else`.
Il blocco `else` viene eseguito **quando il ciclo finisce da solo**,
cioè **senza** passare da un `break`.

```python
for d in range(2, n):
    if n % d == 0:
        print("diviso per", d)
        break
else:
    print("nessun divisore: è primo")
```

Se il ciclo non fa nemmeno un giro, l'`else` viene eseguito comunque.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'n = 0\nwhile n < 3:\n    n += 1\nelse:\n    print("fine", n)',
                "opzioni": ["Niente", "fine 2", "fine 3", "Errore: else senza if"],
                "giusta": 2,
                "stampa": True,
                "spiegazione": "Il while finisce da solo (niente break) quando n diventa 3, quindi parte l'else.",
            },
            {
                "tipo": "quiz",
                "titolo": "else contro break",
                "xp": 60,
                "lezione": """
# Ripasso: `break` salta l'`else`

| Come finisce il ciclo | `else` eseguito? |
|---|---|
| finisce normalmente | sì |
| zero giri | sì |
| esce con `break` | **no** |

E ricorda: dopo un `for`, la variabile del ciclo **esiste ancora**
e tiene l'ultimo valore che ha avuto.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'for i in range(5):\n    if i == 2:\n        break\nelse:\n    print("A")\nprint(i)',
                "opzioni": ["A", "4", "A 2", "2"],
                "giusta": 3,
                "stampa": True,
                "spiegazione": "Il break scatta con i = 2: l'else viene saltato e i resta 2.",
            },
            {
                "tipo": "codice",
                "titolo": "La tavola pitagorica",
                "xp": 130,
                "lezione": """
# Nested loop

Un **nested loop** è un loop dentro un altro: per **ogni** giro di quello esterno,
quello interno fa **tutti** i suoi giri.

```python
for riga in range(1, 3):
    for col in range(1, 4):
        print(riga * col, end=" ")
    print()          # print vuoto = vai a capo
```

```
1 2 3
2 4 6
```
""",
                "missione": "Stampa la tavola pitagorica 5x5: 5 righe, in ogni riga i prodotti separati da uno spazio (prima riga: 1 2 3 4 5).",
                "codice": "# due for, uno dentro l'altro\n",
                "stdout": "1 2 3 4 5\n2 4 6 8 10\n3 6 9 12 15\n4 8 12 16 20\n5 10 15 20 25",
                "richiede": [(r"for[\s\S]*\n\s+for", "Usa due for annidati (nested loop)")],
                "aiuto": 'for r in range(1, 6):\n    for c in range(1, 6):\n        print(r * c, end=" ")\n    print()',
                "soluzione": 'for r in range(1, 6):\n    for c in range(1, 6):\n        print(r * c, end=" ")\n    print()',
            },
            {
                "tipo": "codice",
                "titolo": "BOSS: Indovina il numero",
                "xp": 220,
                "lezione": """
# Boss del labirinto: la ricerca binaria

Devi indovinare un numero segreto tra 1 e 100. La strategia migliore:
prova sempre **a metà** dell'intervallo rimasto.

1. `basso = 1`, `alto = 100`, `tentativi = 0`
2. ripeti: `tentativi += 1`, `meta = (basso + alto) // 2`
3. se `meta == segreto` hai vinto: restituisci `tentativi`
4. se `meta < segreto` il numero è più su: `basso = meta + 1`
5. altrimenti è più giù: `alto = meta - 1`

Con questa strategia bastano **al massimo 7 tentativi** per 100 numeri.
""",
                "missione": "tentativi(segreto) simula la ricerca binaria descritta e restituisce quanti tentativi servono.",
                "codice": "def tentativi(segreto):\n    basso = 1\n    alto = 100\n    conta = 0\n    \n",
                "casi": [("tentativi(50)", 1), ("tentativi(25)", 2), ("tentativi(75)", 2), ("tentativi(1)", 6), ("tentativi(100)", 7)],
                "richiede": [(r"\bwhile\b", "Usa un ciclo while")],
                "aiuto": "while True:\n    conta += 1\n    meta = (basso + alto) // 2\n    if meta == segreto:\n        return conta\n    ...",
                "soluzione": "def tentativi(segreto):\n    basso = 1\n    alto = 100\n    conta = 0\n    while True:\n        conta += 1\n        meta = (basso + alto) // 2\n        if meta == segreto:\n            return conta\n        if meta < segreto:\n            basso = meta + 1\n        else:\n            alto = meta - 1",
            },
        ],
    },
    {
        "nome": "Il Mercato delle Liste",
        "colore": "#ff79c6",
        "arte": r"""
    _______    _______    _______
   /=======\  /=======\  /=======\
   | o o o |  | # # # |  | * * * |
   |_______|  |_______|  |_______|
  [_________][_________][_________]""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Indici",
                "xp": 40,
                "lezione": """
# Le liste

Una lista contiene più valori in ordine, tra `[ ]`:

```python
zaino = ["spada", "pozione", "mappa"]
print(zaino[0])     # spada  (si conta da 0!)
print(zaino[-1])    # mappa  (-1 = l'ultimo)
print(len(zaino))   # 3
zaino.append("chiave")
```
""",
                "domanda": "Cosa stampa?",
                "snippet": "l = [10, 20, 30, 40]\nprint(l[1] + l[-1])",
                "opzioni": ["50", "60", "30", "70"],
                "giusta": 1,
                "spiegazione": "l[1] è 20 (il secondo!), l[-1] è 40: totale 60.",
            },
            {
                "tipo": "quiz",
                "titolo": "Slicing",
                "xp": 60,
                "lezione": """
# Lo slicing: `lista[inizio:fine:passo]`

Prende un **pezzo** della lista. L'`inizio` è incluso, la `fine` **no**.

```python
l = [0, 1, 2, 3, 4, 5]
l[1:4]     # [1, 2, 3]
l[:2]      # [0, 1]        (dall'inizio)
l[3:]      # [3, 4, 5]     (fino alla fine)
l[-2:]     # [4, 5]        (gli ultimi due)
l[::2]     # [0, 2, 4]     (uno sì e uno no)
l[::-1]    # [5, 4, 3, 2, 1, 0]
l[:]       # una COPIA di tutta la lista
```

Uno slice fuori dai limiti **non** dà errore: `l[10:20]` -> `[]`.
""",
                "domanda": "Cosa stampa?",
                "snippet": "l = [0, 1, 2, 3, 4, 5]\nprint(l[1:4], l[::2], l[-2:])",
                "opzioni": ["[1, 2, 3] [0, 2, 4] [4, 5]", "[1, 2, 3, 4] [0, 2, 4] [4, 5]", "[1, 2, 3] [1, 3, 5] [5]", "[0, 1, 2, 3] [0, 2, 4] [4]"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "1:4 prende gli indici 1, 2, 3. ::2 prende 0, 2, 4. -2: prende gli ultimi due.",
            },
            {
                "tipo": "codice",
                "titolo": "Il più grande",
                "xp": 120,
                "lezione": """
# Scorrere una lista

`for` funziona direttamente sugli elementi:

```python
for oggetto in zaino:
    print("Hai:", oggetto)
```

Per trovare il massimo: tieni il "campione" attuale e confrontalo con ognuno.
""",
                "missione": "massimo(lista) restituisce il numero più grande. Vietato usare max()!",
                "codice": "def massimo(lista):\n    campione = lista[0]\n    # confronta con tutti gli altri\n    return campione\n",
                "casi": [("massimo([3, 9, 2])", 9), ("massimo([7])", 7), ("massimo([-5, -2, -9])", -2), ("massimo([1, 2, 3, 100, 4])", 100)],
                "vietato": [(r"\bmax\s*\(", "Niente max(): scrivi tu il ciclo!"), (r"\bsorted\s*\(|\.sort\s*\(", "Niente ordinamenti: usa un ciclo")],
                "aiuto": "for x in lista:\n    if x > campione:\n        campione = x",
                "soluzione": "def massimo(lista):\n    campione = lista[0]\n    for x in lista:\n        if x > campione:\n            campione = x\n    return campione",
            },
            {
                "tipo": "quiz",
                "titolo": "I metodi delle liste",
                "xp": 60,
                "lezione": """
# Modificare una lista

| Metodo | Cosa fa |
|---|---|
| `l.append(x)` | aggiunge x **in fondo** |
| `l.insert(i, x)` | inserisce x **alla posizione** i |
| `l.remove(x)` | toglie il **primo** x che trova (errore se non c'è) |
| `l.pop()` | toglie e **restituisce** l'ultimo |
| `l.pop(i)` | toglie e restituisce quello in posizione i |
| `l.index(x)` | posizione del primo x |
| `l.count(x)` | quante volte c'è x |
| `l.sort()` / `l.reverse()` | ordina / capovolge **la lista stessa** |
| `del l[i]` | cancella l'elemento i (anche uno slice: `del l[1:3]`) |
| `x in l` | `True` se x è nella lista |

Attenzione: `append`, `insert`, `sort`... restituiscono `None`!
""",
                "domanda": "Cosa stampa?",
                "snippet": "l = [3, 1, 2]\nl.append(4)\nl.insert(0, 9)\nl.remove(1)\nx = l.pop()\nprint(l, x)",
                "opzioni": ["[9, 3, 2] 4", "[3, 2, 4] 9", "[9, 3, 2, 4] 4", "[9, 1, 3, 2] 4"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "[3,1,2] -> append -> [3,1,2,4] -> insert -> [9,3,1,2,4] -> remove(1) -> [9,3,2,4] -> pop() toglie 4.",
            },
            {
                "tipo": "codice",
                "titolo": "Solo i pari",
                "xp": 120,
                "lezione": """
# Costruire una nuova lista

Parti da una lista vuota `[]` e aggiungi con `.append()`:

```python
grandi = []
for x in numeri:
    if x > 10:
        grandi.append(x)
```

Un numero è pari se `x % 2 == 0` (resto zero dividendo per 2).

**Bonus da pro:** lo stesso in una riga -> `[x for x in numeri if x > 10]`
""",
                "missione": "solo_pari(lista) restituisce una nuova lista con solo i numeri pari, nello stesso ordine.",
                "codice": "def solo_pari(lista):\n    \n",
                "casi": [("solo_pari([1, 2, 3, 4])", [2, 4]), ("solo_pari([7, 9])", []), ("solo_pari([10, 15, 20, 0])", [10, 20, 0]), ("solo_pari([])", [])],
                "aiuto": "risultato = []\nfor x in lista:\n    if x % 2 == 0:\n        risultato.append(x)\nreturn risultato",
                "soluzione": "def solo_pari(lista):\n    return [x for x in lista if x % 2 == 0]",
            },
            {
                "tipo": "quiz",
                "titolo": "Aliasing: attenti!",
                "xp": 70,
                "lezione": """
# Due nomi, una lista sola

Questa è **la** trappola più famosa di Python:

```python
a = [1, 2, 3]
b = a          # b NON è una copia: è un altro nome per la STESSA lista
b.append(4)
print(a)       # [1, 2, 3, 4]   sorpresa!
```

Per avere una **copia** vera:

```python
c = a[:]          # slice completo
c = list(a)       # oppure
c = a.copy()      # oppure
```

Con i numeri e le stringhe non succede, perché non si possono modificare:
ogni operazione crea un valore nuovo.
""",
                "domanda": "Cosa stampa?",
                "snippet": "a = [1, 2, 3]\nb = a\nb.append(4)\nc = a[:]\nc.append(5)\nprint(len(a), len(c))",
                "opzioni": ["3 4", "4 5", "5 5", "3 5"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "b è la stessa lista di a, quindi a arriva a 4 elementi. c è una copia: solo lei ne ha 5.",
            },
            {
                "tipo": "codice",
                "titolo": "Bubble sort",
                "xp": 160,
                "lezione": """
# Ordinare a mano

Il **bubble sort** è nel programma PCEP. L'idea:
scorri la lista confrontando le coppie vicine; se sono nell'ordine sbagliato,
**scambiale**. Ripeti finché in un giro intero non fai nessuno scambio.

Scambiare due valori in Python è facilissimo:

```python
l[i], l[i + 1] = l[i + 1], l[i]
```

Lavora su una **copia** della lista, così non modifichi quella originale.
""",
                "missione": "bubble_sort(lista) restituisce una nuova lista ordinata dal più piccolo. Vietati sorted() e .sort()!",
                "codice": "def bubble_sort(lista):\n    l = lista[:]\n    scambiato = True\n    while scambiato:\n        scambiato = False\n        # un giro di confronti tra vicini\n    return l\n",
                "casi": [("bubble_sort([3, 1, 2])", [1, 2, 3]), ("bubble_sort([])", []), ("bubble_sort([5])", [5]),
                         ("bubble_sort([9, 7, 5, 3, 1])", [1, 3, 5, 7, 9]), ("bubble_sort([2, 3, 2, 1])", [1, 2, 2, 3]),
                         ("(lambda x: (bubble_sort(x), x)[1])([2, 1])", [2, 1])],
                "vietato": [(r"\bsorted\s*\(|\.sort\s*\(", "Niente sorted() o .sort(): ordina tu!")],
                "aiuto": "for i in range(len(l) - 1):\n    if l[i] > l[i + 1]:\n        l[i], l[i + 1] = l[i + 1], l[i]\n        scambiato = True",
                "soluzione": "def bubble_sort(lista):\n    l = lista[:]\n    scambiato = True\n    while scambiato:\n        scambiato = False\n        for i in range(len(l) - 1):\n            if l[i] > l[i + 1]:\n                l[i], l[i + 1] = l[i + 1], l[i]\n                scambiato = True\n    return l",
            },
            {
                "tipo": "quiz",
                "titolo": "Nested list",
                "xp": 60,
                "lezione": """
# Nested list e matrici

Una lista può contenere altre liste (**nested list**): è il modo semplice di fare una **tabella**.

```python
m = [[1, 2, 3],
     [4, 5, 6]]
m[0]       # [1, 2, 3]   (la prima riga)
m[1][2]    # 6           (riga 1, colonna 2)
len(m)     # 2           (le righe)
len(m[0])  # 3           (le colonne)
```

Per crearne una vuota 3x3: `[[0] * 3 for _ in range(3)]`.
""",
                "domanda": "Cosa stampa?",
                "snippet": "m = [[1, 2, 3], [4, 5, 6]]\nprint(m[1][0] + m[0][2], len(m))",
                "opzioni": ["7 2", "5 6", "7 3", "6 2"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "m[1][0] = 4, m[0][2] = 3: totale 7. La lista esterna ha 2 elementi (le righe).",
            },
            {
                "tipo": "codice",
                "titolo": "List comprehension",
                "xp": 130,
                "lezione": """
# Liste in una riga

La **list comprehension** costruisce una lista con un `for` dentro le `[]`:

```python
quadrati = [x * x for x in range(5)]          # [0, 1, 4, 9, 16]
pari = [x for x in range(10) if x % 2 == 0]   # [0, 2, 4, 6, 8]
```

Si legge così: "x per x, preso da range(10), se x è pari".
È equivalente al ciclo con `append`, ma più corta.
""",
                "missione": "quadrati_dispari(n) restituisce i quadrati dei numeri dispari da 1 a n (incluso), con una list comprehension.",
                "codice": "def quadrati_dispari(n):\n    return []\n",
                "casi": [("quadrati_dispari(5)", [1, 9, 25]), ("quadrati_dispari(1)", [1]), ("quadrati_dispari(0)", []), ("quadrati_dispari(8)", [1, 9, 25, 49])],
                "richiede": [(r"\[[^\]]*\bfor\b[^\]]*\bin\b[^\]]*\]", "Usa una list comprehension: [... for ... in ...]")],
                "aiuto": "return [x * x for x in range(1, n + 1) if x % 2 == 1]",
                "soluzione": "def quadrati_dispari(n):\n    return [x * x for x in range(1, n + 1) if x % 2 == 1]",
            },
        ],
    },
    {
        "nome": "Il Porto di Tuple e Dizionari",
        "colore": "#f1fa8c",
        "arte": r"""
              |    |    |
             )_)  )_)  )_)
            )___))___))___)\
           )____)____)_____)\\
         _____|____|____|____\\\__
  ~~~~~~~\  (1, 2)  {"k": v}  /~~~~~~""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Le tuple",
                "xp": 50,
                "lezione": """
# Tuple: liste che non cambiano

Una **tupla** è come una lista, ma tra `( )` e **immutable**:
dopo averla creata non puoi cambiarla.

```python
punto = (3, 4)
punto[0]          # 3
len(punto)        # 2
punto + (5,)      # (3, 4, 5)   crea una tupla NUOVA
```

Trappola: la tupla con **un solo** elemento vuole la virgola!

```python
(5)     # questo è solo il numero 5 tra parentesi
(5,)    # questa è una tupla
()      # tupla vuota
```
""",
                "domanda": "Cosa stampa?",
                "snippet": "t = (1, 2, 3)\nt2 = t + (4,)\nprint(len(t2), t2[-1], type((5)).__name__)",
                "opzioni": ["4 4 tuple", "4 4 int", "3 3 int", "Errore"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "t2 ha 4 elementi e l'ultimo è 4. (5) senza virgola è solo un int tra parentesi.",
            },
            {
                "tipo": "quiz",
                "titolo": "Mutable e immutable",
                "xp": 50,
                "lezione": """
# Cosa si può cambiare e cosa no

| Tipo | Modificabile? |
|---|---|
| `list`, `dict`, `set` | sì: sono **mutable** |
| `tuple`, `str`, `int`, `float`, `bool` | **no**: sono **immutable** |

Provare ad assegnare un elemento di una tupla o di una stringa fa esplodere
il programma con un `TypeError`.
""",
                "domanda": "Cosa succede?",
                "snippet": "t = (1, 2)\nt[0] = 5\nprint(t)",
                "opzioni": ["(5, 2)", "(1, 2)", "TypeError", "IndexError"],
                "giusta": 2,
                "stampa": True,
                "spiegazione": "Le tuple sono immutable: t[0] = 5 solleva TypeError.",
            },
            {
                "tipo": "codice",
                "titolo": "Packing e unpacking",
                "xp": 120,
                "lezione": """
# Packing e unpacking

Una funzione può restituire **più valori**: in realtà restituisce una tupla.

```python
def dividi(a, b):
    return a // b, a % b      # tupla (quoziente, resto)

q, r = dividi(17, 5)         # unpacking: q = 3, r = 2
```

Lo stesso trucco scambia due variabili senza appoggio:

```python
a, b = b, a
```
""",
                "missione": "min_max(lista) restituisce la tupla (minimo, massimo). Puoi usare min() e max().",
                "codice": "def min_max(lista):\n    \n",
                "casi": [("min_max([3, 1, 2])", (1, 3)), ("min_max([7])", (7, 7)), ("min_max([-1, -5, 10])", (-5, 10))],
                "aiuto": "return min(lista), max(lista)",
                "soluzione": "def min_max(lista):\n    return min(lista), max(lista)",
            },
            {
                "tipo": "quiz",
                "titolo": "Dizionari",
                "xp": 40,
                "lezione": """
# I dizionari

Coppie **chiave -> valore**, tra `{ }`. Come una rubrica:

```python
prezzi = {"mela": 1, "pane": 2}
print(prezzi["pane"])     # 2
prezzi["latte"] = 3       # aggiunge una coppia
for cibo, p in prezzi.items():
    print(cibo, p)
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'd = {"mela": 3}\nd["pera"] = 5\nd["mela"] = 1\nprint(len(d), d["mela"])',
                "opzioni": ["3 1", "2 1", "2 3", "3 3"],
                "giusta": 1,
                "spiegazione": "Le chiavi sono 2 (mela, pera). Riassegnare \"mela\" sostituisce il valore: 1.",
            },
            {
                "tipo": "quiz",
                "titolo": "I metodi dei dizionari",
                "xp": 60,
                "lezione": """
# Lavorare con i dizionari

| Codice | Cosa fa |
|---|---|
| `d[k]` | valore di k (**KeyError** se non c'è) |
| `d.get(k)` / `d.get(k, x)` | valore di k, oppure `None` / x se non c'è |
| `d.keys()`, `d.values()`, `d.items()` | chiavi, valori, coppie |
| `d.pop(k)` | toglie k e restituisce il suo valore |
| `del d[k]` | toglie k |
| `k in d` | cerca tra le **chiavi**, non tra i valori |
| `d.update(altro)` | aggiunge/sovrascrive le coppie di altro |
| `d.clear()` | svuota |

I dizionari ricordano **l'ordine di inserimento**. Le chiavi devono essere
**immutable** (numeri, stringhe, tuple), i valori possono essere qualsiasi cosa.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'd = {"a": 1, "b": 2}\nprint(d.get("c", 0), list(d.keys()), d.pop("a"), d)',
                "opzioni": ["0 ['a', 'b'] 1 {'b': 2}", "None ['a', 'b'] 1 {'b': 2}", "0 ['b'] 1 {'b': 2}", "KeyError"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "get con default dà 0. Gli argomenti si calcolano da sinistra: le chiavi vengono lette prima del pop.",
            },
            {
                "tipo": "codice",
                "titolo": "Conta le lettere",
                "xp": 150,
                "lezione": """
# Contare con un dizionario

```python
conteggio = {}
for frutto in ["mela", "pera", "mela"]:
    if frutto in conteggio:
        conteggio[frutto] += 1
    else:
        conteggio[frutto] = 1
# {"mela": 2, "pera": 1}
```

Scorciatoia: `conteggio[k] = conteggio.get(k, 0) + 1`
""",
                "missione": 'conta_lettere(parola) restituisce un dizionario lettera -> quante volte appare. Es: "aba" -> {"a": 2, "b": 1}',
                "codice": "def conta_lettere(parola):\n    conteggio = {}\n    \n    return conteggio\n",
                "casi": [('conta_lettere("aba")', {"a": 2, "b": 1}), ('conta_lettere("python")', {"p": 1, "y": 1, "t": 1, "h": 1, "o": 1, "n": 1}),
                         ('conta_lettere("")', {}), ('conta_lettere("zzz")', {"z": 3})],
                "aiuto": "for lettera in parola:\n    conteggio[lettera] = conteggio.get(lettera, 0) + 1",
                "soluzione": "def conta_lettere(parola):\n    conteggio = {}\n    for lettera in parola:\n        conteggio[lettera] = conteggio.get(lettera, 0) + 1\n    return conteggio",
            },
            {
                "tipo": "quiz",
                "titolo": "Cercare nei dizionari",
                "xp": 50,
                "lezione": """
# `in` guarda le chiavi

```python
eta = {"Ada": 36, "Leo": 12}
"Ada" in eta             # True
36 in eta                # False: 36 è un valore, non una chiave
36 in eta.values()       # True
for nome in eta:         # il for scorre le CHIAVI
    print(nome, eta[nome])
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'd = {"x": 1, "y": 2}\nprint("x" in d, 1 in d, len(d))',
                "opzioni": ["True True 2", "True False 2", "False False 2", "True False 4"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "\"x\" è una chiave (True), 1 è solo un valore (False). Ci sono 2 coppie.",
            },
            {
                "tipo": "codice",
                "titolo": "Il più costoso",
                "xp": 140,
                "lezione": """
# Scorrere le coppie

`d.items()` dà le coppie `(chiave, valore)`, su cui puoi fare **unpacking** direttamente nel `for`:

```python
voti = {"Ada": 9, "Leo": 7}
for nome, voto in voti.items():
    print(nome, "ha preso", voto)
```

Per trovare il "campione" usa lo stesso trucco del massimo:
tieni da parte la chiave migliore vista finora.
""",
                "missione": "piu_costoso(prezzi) riceve un dizionario prodotto -> prezzo e restituisce il nome del prodotto più caro.",
                "codice": "def piu_costoso(prezzi):\n    migliore = None\n    \n    return migliore\n",
                "casi": [('piu_costoso({"pane": 2, "vino": 9, "latte": 1})', "vino"), ('piu_costoso({"a": 5})', "a"),
                         ('piu_costoso({"x": 1, "y": 3, "z": 2})', "y")],
                "aiuto": "for nome, prezzo in prezzi.items():\n    if migliore is None or prezzo > prezzi[migliore]:\n        migliore = nome",
                "soluzione": "def piu_costoso(prezzi):\n    migliore = None\n    for nome, prezzo in prezzi.items():\n        if migliore is None or prezzo > prezzi[migliore]:\n            migliore = nome\n    return migliore",
            },
        ],
    },
    {
        "nome": "Il Tempio delle Stringhe",
        "colore": "#50fa7b",
        "arte": r"""
            _____________________
           /  " a b c d e f g "  \
          /_______________________\
           |  |  |  |  |  |  |  |
           |  |  |  |  |  |  |  |
         __|__|__|__|__|__|__|__|__""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Lettera per lettera",
                "xp": 50,
                "lezione": """
# Le stringhe sono sequenze

Funzionano come le liste: **indexing**, **slicing**, `len`, `in`, `for`.

```python
s = "Python"
s[0]       # 'P'
s[-1]      # 'n'
s[1:4]     # 'yth'
s[::-1]    # 'nohtyP'
len(s)     # 6
"th" in s  # True
for c in s:
    print(c)
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 's = "Python"\nprint(s[0], s[-1], s[1:4], s[::-1])',
                "opzioni": ["P n yth nohtyP", "P n ytho nohtyP", "y n yth nohtyP", "P o yth Python"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "s[1:4] prende gli indici 1, 2, 3: y, t, h. [::-1] la rovescia.",
            },
            {
                "tipo": "quiz",
                "titolo": "Stringhe immutable",
                "xp": 50,
                "lezione": """
# I metodi restituiscono una stringa NUOVA

Le stringhe sono **immutable**. Metodi come `upper()` o `replace()`
**non** modificano la stringa: ne creano una nuova, da salvare.

```python
s = "ciao"
s.upper()        # crea "CIAO" e lo butta via
s = s.upper()    # così invece lo salvi
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 's = "ciao"\ns.upper()\nprint(s)',
                "opzioni": ["CIAO", "ciao", "Ciao", "None"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "s.upper() crea una nuova stringa ma nessuno la salva: s resta \"ciao\".",
            },
            {
                "tipo": "quiz",
                "titolo": "Escape sequence",
                "xp": 60,
                "lezione": """
# Escape sequence

Il backslash `\\` dà un significato speciale al carattere che segue:

| Scrivi | Significa |
|---|---|
| `\\n` | **newline**, va a capo (UN solo carattere) |
| `\\t` | **tab** |
| `\\\\` | un backslash vero |
| `\\"` e `\\'` | le virgolette dentro la stringa |

Una stringa **raw** `r"..."` ignora gli escape: `r"a\\nb"` sono 4 caratteri.

Le stringhe su più righe si scrivono con tre virgolette: `\"\"\"...\"\"\"`.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'print(len("a\\nb"), len("a\\\\nb"), len(r"a\\nb"))',
                "opzioni": ["4 4 4", "3 4 4", "3 3 4", "3 4 3"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "\\n è un solo carattere (3 in tutto). \\\\ è un backslash vero: a, \\, n, b = 4. La raw string tiene \\ e n separati: 4.",
            },
            {
                "tipo": "codice",
                "titolo": "split e join",
                "xp": 120,
                "lezione": """
# Spezzare e ricucire

```python
"uno due tre".split()          # ['uno', 'due', 'tre']   (spezza sugli spazi)
"a,b,c".split(",")             # ['a', 'b', 'c']
"-".join(["a", "b", "c"])      # 'a-b-c'
" ".join(parole)               # rimette insieme con gli spazi
```

`join` è un metodo della stringa **separatore**, e vuole una lista di stringhe.
""",
                "missione": 'inverti_parole(frase) restituisce le parole in ordine inverso. Es: "uno due tre" -> "tre due uno".',
                "codice": "def inverti_parole(frase):\n    \n",
                "casi": [('inverti_parole("uno due tre")', "tre due uno"), ('inverti_parole("ciao")', "ciao"),
                         ('inverti_parole("Python è bello")', "bello è Python")],
                "richiede": [(r"\.split\s*\(", "Usa .split()"), (r"\.join\s*\(", "Usa .join()")],
                "aiuto": 'parole = frase.split()\nreturn " ".join(parole[::-1])',
                "soluzione": 'def inverti_parole(frase):\n    parole = frase.split()\n    return " ".join(parole[::-1])',
            },
            {
                "tipo": "quiz",
                "titolo": "Method chaining",
                "xp": 60,
                "lezione": """
# I metodi più usati

| Metodo | Esempio | Risultato |
|---|---|---|
| `strip()` | `"  ciao  ".strip()` | `'ciao'` |
| `lower()` / `upper()` | `"Ciao".lower()` | `'ciao'` |
| `capitalize()` / `title()` | `"ciao mondo".title()` | `'Ciao Mondo'` |
| `replace(a, b)` | `"aXa".replace("a", "o")` | `'oXo'` |
| `count(x)` | `"banana".count("a")` | `3` |
| `startswith(x)` / `endswith(x)` | `"foto.png".endswith(".png")` | `True` |

Siccome ogni metodo restituisce una stringa, puoi chiamarli uno dopo l'altro (**method chaining**):
`s.strip().lower().replace(...)`, letti da sinistra a destra.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'print("  Ciao Mondo ".strip().lower().replace("o", "0").count("0"))',
                "opzioni": ["2", "3", "4", "0"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "\"ciao mondo\" -> \"cia0 m0nd0\": gli zeri sono 3.",
            },
            {
                "tipo": "codice",
                "titolo": "Conta le vocali",
                "xp": 120,
                "lezione": """
# Cercare caratteri

`in` funziona anche per cercare un carattere in una stringa:

```python
"e" in "aeiou"     # True
```

Per non distinguere maiuscole e minuscole, porta tutto in minuscolo con `lower()`.
""",
                "missione": "conta_vocali(s) restituisce quante vocali (a e i o u, maiuscole o minuscole) ci sono in s.",
                "codice": "def conta_vocali(s):\n    conta = 0\n    \n    return conta\n",
                "casi": [('conta_vocali("ciao")', 3), ('conta_vocali("PYTHON")', 1), ('conta_vocali("")', 0), ('conta_vocali("Aiuola")', 5), ('conta_vocali("xyz")', 0)],
                "aiuto": 'for c in s.lower():\n    if c in "aeiou":\n        conta += 1',
                "soluzione": 'def conta_vocali(s):\n    conta = 0\n    for c in s.lower():\n        if c in "aeiou":\n            conta += 1\n    return conta',
            },
            {
                "tipo": "quiz",
                "titolo": "find e index",
                "xp": 60,
                "lezione": """
# Dove si trova?

```python
"banana".find("na")    # 2    (prima posizione)
"banana".rfind("a")    # 5    (cerca da destra)
"banana".find("x")     # -1   (non trovato: niente errore)
"banana".index("x")    # ValueError! (index invece esplode)
```

All'esame la differenza tra `find` (-1) e `index` (errore) è un classico.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'print("banana".find("na"), "banana".find("x"), "banana".rfind("a"))',
                "opzioni": ["2 -1 5", "2 0 5", "3 -1 6", "2 ValueError"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "\"na\" inizia all'indice 2; \"x\" non c'è (-1); l'ultima \"a\" è all'indice 5.",
            },
            {
                "tipo": "codice",
                "titolo": "Acronimi",
                "xp": 130,
                "lezione": """
# Mettere insieme tutto

Spezza la frase in parole, prendi la prima lettera di ognuna,
rendila maiuscola e incollale.

```python
parola[0]          # prima lettera
"x".upper()        # 'X'
```
""",
                "missione": 'acronimo(frase) restituisce le iniziali maiuscole. Es: "portable network graphics" -> "PNG".',
                "codice": "def acronimo(frase):\n    \n",
                "casi": [('acronimo("portable network graphics")', "PNG"), ('acronimo("as soon as possible")', "ASAP"),
                         ('acronimo("python")', "P"), ('acronimo("  molti   spazi  ")', "MS")],
                "aiuto": 'return "".join(p[0] for p in frase.split()).upper()',
                "soluzione": 'def acronimo(frase):\n    return "".join(p[0] for p in frase.split()).upper()',
            },
        ],
    },
    {
        "nome": "La Torre delle Funzioni",
        "colore": "#bd93f9",
        "arte": r"""
              |>>>
              |
          _  _|_  _
         |;|_|;|_|;|
         \\.    .  /
          \\:  .  /
           ||:   |
           ||:.  |
           ||:  .|""",
        "livelli": [
            {
                "tipo": "codice",
                "titolo": "La tua funzione",
                "xp": 100,
                "lezione": """
# Creare funzioni con `def`

Una funzione è un pezzo di codice **con un nome**, riutilizzabile:

```python
def doppio(x):        # x è il parametro
    return x * 2      # return manda indietro il risultato

print(doppio(4))      # 8
print(doppio(10))     # 20
```

`print` mostra, `return` **restituisce**: sono cose diverse!
""",
                "missione": 'Scrivi da zero la funzione saluta(nome) che restituisce "Ciao, NOME!". Es: saluta("Ada") -> "Ciao, Ada!"',
                "codice": "# scrivi tu tutta la funzione, def compreso\n",
                "casi": [('saluta("Ada")', "Ciao, Ada!"), ('saluta("Leo")', "Ciao, Leo!"), ('saluta("")', "Ciao, !")],
                "aiuto": 'def saluta(nome):\n    return f"Ciao, {nome}!"',
                "soluzione": 'def saluta(nome):\n    return f"Ciao, {nome}!"',
            },
            {
                "tipo": "quiz",
                "titolo": "Valori di default",
                "xp": 50,
                "lezione": """
# Parametri con valore di default

```python
def attacco(danno, moltiplicatore=1):
    return danno * moltiplicatore

attacco(10)       # 10  (usa il default 1)
attacco(10, 3)    # 30
```
""",
                "domanda": "Cosa stampa?",
                "snippet": "def f(a, b=2):\n    return a ** b\n\nprint(f(3) + f(2, 3))",
                "opzioni": ["13", "17", "15", "Errore"],
                "giusta": 1,
                "spiegazione": "f(3) = 3**2 = 9, f(2, 3) = 2**3 = 8. Totale 17.",
            },
            {
                "tipo": "quiz",
                "titolo": "Keyword argument",
                "xp": 60,
                "lezione": """
# Positional e keyword argument

```python
def ordina(cibo, quantita=1, tavolo=0):
    ...

ordina("pizza", 2, 5)              # positional: contano l'ordine
ordina("pizza", tavolo=5)          # keyword: salti quelli in mezzo
ordina(tavolo=5, cibo="pizza")     # keyword: l'ordine non conta
```

Regole (domande sicure all'esame):

- i **positional argument** vanno **prima** dei **keyword argument**: `ordina(tavolo=5, "pizza")` è **SyntaxError**
- nella `def`, i parametri con default vanno **dopo** quelli senza
- passare due volte lo stesso parametro è **TypeError**
""",
                "domanda": "Cosa stampa?",
                "snippet": "def f(a, b=2, c=3):\n    return a + b * c\n\nprint(f(1, c=10))",
                "opzioni": ["21", "7", "31", "Errore"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "a = 1, b resta 2 (default), c = 10: 1 + 2 * 10 = 21.",
            },
            {
                "tipo": "quiz",
                "titolo": "Funzioni senza return",
                "xp": 50,
                "lezione": """
# `None`: il valore del niente

Una funzione senza `return` (o con un `return` vuoto) restituisce `None`.

```python
def saluta():
    print("ciao")

x = saluta()   # stampa "ciao"
print(x)       # None
```

`None` è l'unico valore del tipo `NoneType`. Si controlla con `x is None`.
""",
                "domanda": "Cosa stampa?",
                "snippet": "def f():\n    pass\n\nprint(f())",
                "opzioni": ["None", "0", "pass", "Errore"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "f non ha return: restituisce None, e print lo mostra.",
            },
            {
                "tipo": "codice",
                "titolo": "FizzBuzz",
                "xp": 150,
                "lezione": """
# Il classico dei colloqui

FizzBuzz è l'esercizio che si chiede in **tantissimi colloqui** da programmatore.
Si risolve con `%` e `if`. Occhio all'ordine dei controlli!

Ricorda: `str(7)` trasforma il numero 7 nel testo `"7"`.
""",
                "missione": 'fizzbuzz(n): "FizzBuzz" se n è divisibile per 3 e per 5, "Fizz" se per 3, "Buzz" se per 5, altrimenti il numero come stringa.',
                "codice": "def fizzbuzz(n):\n    \n",
                "casi": [("fizzbuzz(1)", "1"), ("fizzbuzz(3)", "Fizz"), ("fizzbuzz(5)", "Buzz"), ("fizzbuzz(15)", "FizzBuzz"),
                         ("fizzbuzz(30)", "FizzBuzz"), ("fizzbuzz(9)", "Fizz"), ("fizzbuzz(7)", "7")],
                "aiuto": "Controlla PRIMA n % 15 == 0 (o n % 3 == 0 and n % 5 == 0), poi gli altri.",
                "soluzione": 'def fizzbuzz(n):\n    if n % 15 == 0:\n        return "FizzBuzz"\n    if n % 3 == 0:\n        return "Fizz"\n    if n % 5 == 0:\n        return "Buzz"\n    return str(n)',
            },
            {
                "tipo": "quiz",
                "titolo": "Scope",
                "xp": 60,
                "lezione": """
# Scope: dove vive una variabile

Una variabile creata **dentro** una funzione è **local** (locale): esiste solo lì dentro
e sparisce quando la funzione finisce. Se ha lo stesso nome di una variabile
esterna, la **nasconde** senza modificarla (**shadowing**).

```python
x = 10
def f():
    x = 5        # una x NUOVA, locale
    return x
f()      # 5
x        # 10, quella fuori non è cambiata
```

Leggere una variabile esterna invece si può: se non c'è una locale,
Python la cerca fuori.
""",
                "domanda": "Cosa stampa?",
                "snippet": "x = 10\n\ndef f():\n    x = 5\n    return x\n\nprint(f(), x)",
                "opzioni": ["5 5", "5 10", "10 10", "Errore"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "La x dentro f è locale: la x globale resta 10.",
            },
            {
                "tipo": "quiz",
                "titolo": "global",
                "xp": 60,
                "lezione": """
# Modificare una variabile esterna

Per **assegnare** una variabile globale da dentro una funzione serve `global`:

```python
punti = 0
def segna():
    global punti
    punti += 1
```

Senza `global`, `punti += 1` dentro la funzione darebbe
**UnboundLocalError**: Python la considera locale, ma non ha ancora un valore.

Attenzione: le liste si possono **modificare** (append...) anche senza global,
perché non stai riassegnando il nome.
""",
                "domanda": "Cosa stampa?",
                "snippet": "x = 1\n\ndef f():\n    global x\n    x += 1\n\nf()\nf()\nprint(x)",
                "opzioni": ["1", "2", "3", "UnboundLocalError"],
                "giusta": 2,
                "stampa": True,
                "spiegazione": "Grazie a global, ogni chiamata aumenta la x esterna: 1 -> 2 -> 3.",
            },
            {
                "tipo": "codice",
                "titolo": "Palindromi",
                "xp": 150,
                "lezione": """
# Trucchi con le stringhe

```python
s = "Ciao Mondo"
s.lower()            # "ciao mondo"
s.replace(" ", "")   # "CiaoMondo"
s[::-1]              # "odnoM oaiC"  (al contrario!)
```

Un **palindromo** si legge uguale nei due sensi: "anna", "I topi non avevano nipoti".
""",
                "missione": "palindromo(frase) restituisce True se è un palindromo, ignorando maiuscole e spazi.",
                "codice": "def palindromo(frase):\n    \n",
                "casi": [('palindromo("anna")', True), ('palindromo("Anna")', True), ('palindromo("ciao")', False),
                         ('palindromo("I topi non avevano nipoti")', True), ('palindromo("")', True)],
                "aiuto": 'pulita = frase.lower().replace(" ", "")\nreturn pulita == pulita[::-1]',
                "soluzione": 'def palindromo(frase):\n    pulita = frase.lower().replace(" ", "")\n    return pulita == pulita[::-1]',
            },
            {
                "tipo": "codice",
                "titolo": "Ricorsione",
                "xp": 160,
                "lezione": """
# Una funzione che chiama se stessa

La **ricorsione** risolve un problema usando una versione più piccola
dello stesso problema. Servono due ingredienti:

1. il **base case**, che si risolve subito (altrimenti va avanti all'infinito)
2. il **recursive case**, che si avvicina al base case

```python
def conto_alla_rovescia(n):
    if n == 0:                       # base case
        print("Via!")
    else:
        print(n)
        conto_alla_rovescia(n - 1)   # recursive case
```

Il fattoriale: `5! = 5 * 4 * 3 * 2 * 1`, e quindi `n! = n * (n - 1)!`, con `0! = 1`.
""",
                "missione": "fattoriale(n) calcola n! con la ricorsione. Niente cicli!",
                "codice": "def fattoriale(n):\n    \n",
                "casi": [("fattoriale(0)", 1), ("fattoriale(1)", 1), ("fattoriale(5)", 120), ("fattoriale(10)", 3628800)],
                "richiede": [(r"def\s+fattoriale\s*\([^)]*\)\s*:[\s\S]*\bfattoriale\s*\(", "La funzione deve chiamare se stessa")],
                "vietato": [(r"\bfor\b|\bwhile\b", "Niente cicli: usa la ricorsione"), (r"\bmath\b", "Niente math.factorial!")],
                "aiuto": "if n == 0:\n    return 1\nreturn n * fattoriale(n - 1)",
                "soluzione": "def fattoriale(n):\n    if n == 0:\n        return 1\n    return n * fattoriale(n - 1)",
            },
            {
                "tipo": "codice",
                "titolo": "BOSS: Il Cifrario di Cesare",
                "xp": 250,
                "lezione": """
# Boss della torre!

Giulio Cesare cifrava i messaggi **spostando ogni lettera** di k posizioni:
con k = 3, `a -> d`, `b -> e`, ..., `z -> c` (si ricomincia da capo).

Strumenti utili:

```python
alfabeto = "abcdefghijklmnopqrstuvwxyz"
alfabeto.index("c")          # 2
alfabeto[(2 + 3) % 26]       # "f"  (% fa ripartire da capo)
"!" in alfabeto              # False
```
""",
                "missione": "cesare(testo, k) sposta le lettere minuscole di k posizioni. Tutto il resto (spazi, punteggiatura) resta uguale.",
                "codice": 'def cesare(testo, k):\n    alfabeto = "abcdefghijklmnopqrstuvwxyz"\n    risultato = ""\n    \n    return risultato\n',
                "casi": [('cesare("abc", 1)', "bcd"), ('cesare("xyz", 3)', "abc"), ('cesare("ciao mondo!", 3)', "fldr prqgr!"),
                         ('cesare("python", 0)', "python"), ('cesare("ciao", 26)', "ciao")],
                "aiuto": "for c in testo:\n    if c in alfabeto:\n        risultato += alfabeto[(alfabeto.index(c) + k) % 26]\n    else:\n        risultato += c",
                "soluzione": 'def cesare(testo, k):\n    alfabeto = "abcdefghijklmnopqrstuvwxyz"\n    risultato = ""\n    for c in testo:\n        if c in alfabeto:\n            risultato += alfabeto[(alfabeto.index(c) + k) % 26]\n        else:\n            risultato += c\n    return risultato',
            },
        ],
    },
    {
        "nome": "La Fortezza delle Eccezioni",
        "colore": "#ff5555",
        "arte": r"""
     _   _   _          _   _   _
    | |_| |_| |   /\   | |_| |_| |
    |  try:   |  /!!\  | except: |
    |    _    | /____\ |    _    |
    |   | |   |  |  |  |   | |   |
    |___|_|___|__|__|__|___|_|___|""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "try ed except",
                "xp": 60,
                "lezione": """
# Gestire gli errori

Quando qualcosa va storto Python **solleva un'eccezione** (*raise an exception*).
Puoi catturarla (*catch*) con `try` / `except`:

```python
try:
    numero = int(testo)          # può fallire
except ValueError:
    print("Non è un numero!")    # solo se c'è stato quell'errore
else:
    print("Tutto ok")            # solo se NON c'è stato nessun errore
finally:
    print("Fine")                # SEMPRE, in ogni caso
```

Appena una riga nel `try` fallisce, le righe dopo **non** vengono eseguite:
si salta subito all'`except` giusto.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'try:\n    x = int("abc")\n    print("A", end="")\nexcept ValueError:\n    print("B", end="")\nelse:\n    print("C", end="")\nfinally:\n    print("D", end="")',
                "opzioni": ["BD", "ABCD", "BCD", "AD"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "int(\"abc\") fallisce: \"A\" viene saltato, parte except (B), else no (c'è stato un errore), finally sempre (D).",
            },
            {
                "tipo": "codice",
                "titolo": "Conversione sicura",
                "xp": 120,
                "lezione": """
# Prevedere l'errore

Invece di controllare tutto prima, in Python si *prova* e si gestisce il fallimento:

```python
try:
    return int(s)
except ValueError:
    return None
```

Si chiama stile **EAFP**: *"è più facile chiedere scusa che permesso"*.
""",
                "missione": "converti(s) restituisce int(s); se s non è un numero valido restituisce None. Usa try/except.",
                "codice": "def converti(s):\n    \n",
                "casi": [('converti("42")', 42), ('converti("-7")', -7), ('converti("ciao")', None), ('converti("4.5")', None), ('converti("")', None)],
                "richiede": [(r"\btry\s*:", "Usa try / except"), (r"\bexcept\b", "Usa try / except")],
                "aiuto": "try:\n    return int(s)\nexcept ValueError:\n    return None",
                "soluzione": "def converti(s):\n    try:\n        return int(s)\n    except ValueError:\n        return None",
            },
            {
                "tipo": "quiz",
                "titolo": "La famiglia degli errori",
                "xp": 70,
                "lezione": """
# La exception hierarchy

```
BaseException
 ├── KeyboardInterrupt    (Ctrl+C)
 ├── SystemExit           (exit())
 └── Exception            (quasi tutti gli errori normali)
      ├── ArithmeticError
      │    └── ZeroDivisionError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── TypeError
      ├── ValueError
      └── NameError ...
```

Un `except` cattura quella classe **e tutte le sue subclass**.
Python prova gli `except` **in ordine** e usa il **primo** che va bene.
Quindi metti sempre le eccezioni più specifiche **prima** di quelle generiche.

Un `except:` senza nome cattura tutto (deve essere l'ultimo).
""",
                "domanda": "Cosa stampa?",
                "snippet": 'try:\n    l = [1]\n    print(l[5])\nexcept LookupError:\n    print("L")\nexcept IndexError:\n    print("I")',
                "opzioni": ["I", "L", "L e I", "Errore"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "IndexError è una subclass di LookupError: il primo except la cattura già, il secondo non viene mai provato.",
            },
            {
                "tipo": "quiz",
                "titolo": "raise e assert",
                "xp": 60,
                "lezione": """
# Sollevare errori apposta

```python
if eta < 0:
    raise ValueError("l'età non può essere negativa")
```

`assert` è un controllo veloce: se la condizione è falsa solleva
`AssertionError` (con il messaggio dopo la virgola):

```python
assert x > 0, "x deve essere positivo"
```

Con `except Tipo as e` ottieni l'oggetto errore: `print(e)` mostra il messaggio.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'def f(x):\n    assert x > 0, "negativo"\n    return x\n\ntry:\n    f(-1)\nexcept AssertionError as e:\n    print("A", e)',
                "opzioni": ["A negativo", "-1", "A", "AssertionError: negativo"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "-1 > 0 è falso: assert solleva AssertionError(\"negativo\"), che viene catturata e stampata.",
            },
            {
                "tipo": "codice",
                "titolo": "Divisione protetta",
                "xp": 120,
                "lezione": """
# Catturare un errore preciso

```python
try:
    risultato = a / b
except ZeroDivisionError:
    risultato = "impossibile"
```

Cattura **solo** l'errore che ti aspetti: un `except:` generico nasconderebbe
anche i bug veri.
""",
                "missione": 'dividi(a, b) restituisce a / b, oppure "impossibile" se b è zero. Usa try/except, niente if!',
                "codice": "def dividi(a, b):\n    \n",
                "casi": [("dividi(10, 2)", 5.0), ("dividi(1, 0)", "impossibile"), ("dividi(0, 5)", 0.0), ("dividi(7, 0)", "impossibile")],
                "richiede": [(r"except\s+ZeroDivisionError", "Cattura proprio ZeroDivisionError")],
                "vietato": [(r"\bif\b", "Niente if: usa try/except")],
                "aiuto": 'try:\n    return a / b\nexcept ZeroDivisionError:\n    return "impossibile"',
                "soluzione": 'def dividi(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return "impossibile"',
            },
            {
                "tipo": "codice",
                "titolo": "BOSS: Il guardiano del PIN",
                "xp": 250,
                "lezione": """
# Boss della fortezza!

Il guardiano accetta solo PIN corretti. Le regole:

- se `pin` **non è una stringa** -> `raise TypeError(...)`
- se non è lungo **4** caratteri o non sono tutte **cifre** -> `raise ValueError(...)`
- altrimenti restituisci `True`

Strumenti:

```python
isinstance(pin, str)    # True se pin è una stringa
"1234".isdigit()        # True se sono tutte cifre
```

Il gioco controlla anche che tu sollevi l'errore **giusto**.
""",
                "missione": "controlla_pin(pin) applica le regole: TypeError, ValueError oppure True.",
                "codice": "def controlla_pin(pin):\n    \n",
                "casi": [('controlla_pin("1234")', True), ('controlla_pin("0000")', True), ("controlla_pin(1234)", ("__solleva__", "TypeError")),
                         ('controlla_pin("123")', ("__solleva__", "ValueError")), ('controlla_pin("12a4")', ("__solleva__", "ValueError")),
                         ('controlla_pin("12345")', ("__solleva__", "ValueError"))],
                "richiede": [(r"\braise\b", "Usa raise per sollevare gli errori")],
                "aiuto": 'if not isinstance(pin, str):\n    raise TypeError("il PIN deve essere testo")\nif len(pin) != 4 or not pin.isdigit():\n    raise ValueError("PIN non valido")\nreturn True',
                "soluzione": 'def controlla_pin(pin):\n    if not isinstance(pin, str):\n        raise TypeError("il PIN deve essere testo")\n    if len(pin) != 4 or not pin.isdigit():\n        raise ValueError("PIN non valido")\n    return True',
            },
        ],
    },
]
