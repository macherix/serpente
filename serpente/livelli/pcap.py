"""Sezione 3 - Esperto: il programma della certificazione PCAP-31-03.

Gli id di mondi e livelli sono assegnati in automatico (vedi __init__.py).
"""

MONDI = [
    {
        "nome": "La Biblioteca dei Moduli",
        "colore": "#8be9fd",
        "arte": r"""
     ______________________________
    ||math ||random||sys ||os  |  ||
    ||     ||      ||    ||    |  ||
    ||_____||______||____||____|__||
    ||time ||json  ||re  ||platf. ||
    ||_____||______||____||_______||""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "import",
                "xp": 60,
                "lezione": """
# Usare i moduli

Un **modulo** è un file `.py` pieno di funzioni pronte. Si importa così:

```python
import math
math.sqrt(16)       # 4.0   (sempre col prefisso math.)
math.pi             # 3.141592653589793
math.floor(2.7)     # 2     (arrotonda verso il basso)
math.ceil(2.1)      # 3     (verso l'alto)
math.trunc(-2.7)    # -2    (taglia i decimali)
math.factorial(5)   # 120
math.hypot(3, 4)    # 5.0
```

`dir(math)` elenca tutto quello che il modulo contiene.

Altri moduli utili (anche all'esame):

```python
import platform
platform.system()           # 'Linux', 'Windows', 'Darwin'
platform.machine()          # 'x86_64'
platform.python_version()   # '3.14.0'
```
""",
                "domanda": "Cosa stampa?",
                "snippet": "import math\nprint(math.floor(-2.5), math.ceil(-2.5))",
                "opzioni": ["-2 -3", "-3 -2", "-2 -2", "-3 -3"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "floor va verso il basso (-3 è più in basso di -2.5), ceil verso l'alto (-2).",
            },
            {
                "tipo": "quiz",
                "titolo": "from ... import ... as",
                "xp": 60,
                "lezione": """
# I modi di importare

```python
import math                    # usi math.sqrt
import math as m               # alias: m.sqrt
from math import sqrt, pi      # usi sqrt direttamente, senza prefisso
from math import sqrt as rq    # rq(16)
from math import *             # importa TUTTO senza prefisso (sconsigliato)
```

Con `from ... import`, il nome del modulo (`math`) **non** viene definito:
usare `math.sqrt` darebbe `NameError`.

Se importi due volte lo stesso modulo, Python lo carica **una volta sola**.
""",
                "domanda": "Cosa stampa?",
                "snippet": "from math import sqrt as rq\nprint(rq(16))",
                "opzioni": ["4", "4.0", "16", "NameError"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "rq è un altro nome per sqrt, che restituisce sempre un float: 4.0.",
            },
            {
                "tipo": "codice",
                "titolo": "L'ipotenusa",
                "xp": 120,
                "lezione": """
# Pitagora con `math`

L'ipotenusa di un triangolo rettangolo è `√(a² + b²)`.

```python
import math
math.sqrt(25)        # 5.0
```

Ricordati l'`import` in cima al file.
""",
                "missione": "ipotenusa(a, b) restituisce la lunghezza dell'ipotenusa (un float). Usa il modulo math.",
                "codice": "def ipotenusa(a, b):\n    \n",
                "casi": [("ipotenusa(3, 4)", 5.0), ("ipotenusa(6, 8)", 10.0), ("ipotenusa(5, 12)", 13.0)],
                "richiede": [(r"\bimport\s+math\b|\bfrom\s+math\s+import\b", "Importa il modulo math")],
                "aiuto": "import math\n\ndef ipotenusa(a, b):\n    return math.sqrt(a ** 2 + b ** 2)",
                "soluzione": "import math\n\n\ndef ipotenusa(a, b):\n    return math.sqrt(a ** 2 + b ** 2)",
            },
            {
                "tipo": "quiz",
                "titolo": "random e il seed",
                "xp": 60,
                "lezione": """
# Numeri (pseudo)casuali

```python
import random
random.random()           # float tra 0.0 (incluso) e 1.0 (escluso)
random.randint(1, 6)      # intero da 1 a 6, ENTRAMBI inclusi
random.randrange(0, 10)   # da 0 a 9 (come range: la fine è esclusa)
random.choice(lista)      # un elemento a caso
random.sample(lista, 3)   # 3 elementi diversi a caso
random.shuffle(lista)     # mescola la lista stessa
random.seed(42)           # fissa il seed
```

I numeri non sono davvero casuali: vengono da una formula che parte da un
**seed** (il "seme"). Stesso seed = stessa sequenza. Utilissimo per i test.
""",
                "domanda": "Cosa stampa?",
                "snippet": "import random\nrandom.seed(7)\na = random.randint(1, 100)\nrandom.seed(7)\nb = random.randint(1, 100)\nprint(a == b)",
                "opzioni": ["True", "False", "Dipende dal caso", "Errore"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "Con lo stesso seed la sequenza riparte uguale: a e b sono sempre identici.",
            },
            {
                "tipo": "quiz",
                "titolo": "__name__",
                "xp": 70,
                "lezione": """
# Eseguito o importato?

Ogni modulo ha la variabile `__name__`:

- se esegui il file direttamente (`python gioco.py`) vale `"__main__"`
- se il file viene **importato** da un altro, vale il **nome del modulo** (`"gioco"`)

Per questo si scrive spesso:

```python
if __name__ == "__main__":
    main()      # parte solo se lanci questo file, non se lo importi
```

Quando un modulo viene importato, il suo codice viene eseguito **una volta**,
e Python salva la versione compilata nella cartella `__pycache__` (file `.pyc`).
""",
                "domanda": "Un altro file esegue import utilita. Cosa stampa?",
                "snippet": '# file: utilita.py\nif __name__ == "__main__":\n    print("diretto")\nelse:\n    print(__name__)',
                "opzioni": ["diretto", "__main__", "utilita", "Niente"],
                "giusta": 2,
                "spiegazione": "Quando il file viene importato, __name__ è il nome del modulo: \"utilita\".",
            },
            {
                "tipo": "quiz",
                "titolo": "Package e pip",
                "xp": 60,
                "lezione": """
# Dal module al package

- **module** (modulo): un file `.py`
- **package**: una **cartella** di moduli, di solito con un file
  `__init__.py` (eseguito quando importi il package)

```python
import giochi.carte.mazzo           # cartella giochi / carte / file mazzo.py
from giochi.carte import mazzo
```

Python cerca i moduli nelle cartelle elencate in **`sys.path`**
(la prima è quella dello script). Puoi aggiungerne: `sys.path.append(...)`.

**pip** installa package scaricati da **PyPI** (Python Package Index):

```
pip install requests
pip list
pip show requests
pip uninstall requests
```
""",
                "domanda": "Dove cerca Python i moduli quando fai import?",
                "snippet": "import sys\nprint(sys.path)",
                "opzioni": ["Solo nella cartella corrente", "Nelle cartelle elencate in sys.path", "Solo su PyPI, scaricandoli", "In __pycache__"],
                "giusta": 1,
                "spiegazione": "sys.path è la lista delle cartelle in cui import cerca i moduli, in ordine.",
            },
            {
                "tipo": "codice",
                "titolo": "Il dado truccato",
                "xp": 140,
                "lezione": """
# Casuale ma ripetibile

Con `random.seed(s)` all'inizio, la sequenza di numeri è sempre la stessa:
così il gioco può controllare il tuo risultato!

```python
import random
random.seed(1)
[random.randint(1, 6) for _ in range(3)]   # sempre la stessa lista
```

`_` è il nome che si usa per una variabile che non ti serve.
""",
                "missione": "lancia(seed, n) fissa il seed con random.seed(seed) e restituisce una lista di n lanci di dado (randint da 1 a 6).",
                "codice": "import random\n\n\ndef lancia(seed, n):\n    \n",
                "casi": [("lancia(1, 5) == (lambda r: (r.seed(1), [r.randint(1, 6) for _ in range(5)])[1])(__import__('random'))", True),
                         ("lancia(42, 3) == (lambda r: (r.seed(42), [r.randint(1, 6) for _ in range(3)])[1])(__import__('random'))", True),
                         ("lancia(5, 0)", []), ("all(1 <= x <= 6 for x in lancia(9, 50))", True)],
                "richiede": [(r"\bseed\s*\(", "Usa random.seed(seed)")],
                "aiuto": "random.seed(seed)\nreturn [random.randint(1, 6) for _ in range(n)]",
                "soluzione": "import random\n\n\ndef lancia(seed, n):\n    random.seed(seed)\n    return [random.randint(1, 6) for _ in range(n)]",
            },
        ],
    },
    {
        "nome": "La Torre di Babele",
        "colore": "#50fa7b",
        "arte": r"""
                 _|_
                |A|a|
               |65|97|
              |é |ü |ß |
             |€ |ñ |漢 |ω |
            |ASCII|UNICODE |
           |___|___|___|___|""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "ord e chr",
                "xp": 60,
                "lezione": """
# Ogni carattere è un numero

Il computer salva i caratteri come numeri (**code point**).
- **ASCII**: i primi 128 (lettere inglesi, cifre, simboli)
- **Unicode**: tutti i caratteri del mondo (oltre un milione di posti)
- **UTF-8**: il modo più usato di salvare Unicode in byte

```python
ord("A")     # 65
ord("a")     # 97     (le minuscole vengono DOPO le maiuscole)
ord("0")     # 48
chr(66)      # 'B'
chr(ord("a") + 1)   # 'b'
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'print(ord("A"), chr(98), ord("a") - ord("A"))',
                "opzioni": ["65 b 32", "65 B 32", "97 b 32", "65 b 26"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "ord(\"A\") = 65, chr(98) = \"b\", e tra \"a\" (97) e \"A\" (65) ci sono 32 posizioni.",
            },
            {
                "tipo": "quiz",
                "titolo": "Confrontare stringhe",
                "xp": 70,
                "lezione": """
# Ordine alfabetico... dei codici

Le stringhe si confrontano **carattere per carattere** usando i code point:

```python
"apple" < "banana"   # True
"Zebra" < "apple"    # True!  "Z" (90) viene prima di "a" (97)
"10" < "9"           # True!  confronta "1" con "9", non i numeri
"abc" < "abcd"       # True   più corta = prima, se è l'inizio dell'altra
```

Confrontare stringa e numero (`"1" < 2`) dà **TypeError**.
Invece `"1" == 1` è semplicemente `False`.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'print("Zebra" < "apple", "10" < "9", "abc" < "abcd")',
                "opzioni": ["False False True", "True True True", "False True True", "True False True"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "\"Z\" (90) < \"a\" (97); \"1\" < \"9\" carattere per carattere; \"abc\" è l'inizio di \"abcd\".",
            },
            {
                "tipo": "quiz",
                "titolo": "sorted e sort",
                "xp": 60,
                "lezione": """
# Due modi di ordinare

```python
l = [3, 1, 2]
nuova = sorted(l)     # restituisce una NUOVA lista; l non cambia
l.sort()              # ordina l stessa e restituisce None
sorted(l, reverse=True)
sorted(parole, key=len)            # ordina per lunghezza
sorted(parole, key=str.lower)      # ignora maiuscole
```

`sorted()` funziona su qualsiasi sequenza (anche stringhe e tuple) e
restituisce sempre una **lista**.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'l = ["b", "C", "a"]\ns = sorted(l)\nl.sort(reverse=True)\nprint(s, l)',
                "opzioni": ["['a', 'b', 'C'] ['C', 'b', 'a']", "['C', 'a', 'b'] ['b', 'a', 'C']", "['C', 'a', 'b'] None", "['a', 'b', 'C'] ['b', 'a', 'C']"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "\"C\" maiuscola viene prima delle minuscole. Al contrario: b, a, C.",
            },
            {
                "tipo": "codice",
                "titolo": "ROT13",
                "xp": 160,
                "lezione": """
# Cifrare con ord e chr

ROT13 sposta ogni lettera di **13** posizioni (e rifarlo la riporta indietro).

Per una minuscola `c`:

```python
pos = ord(c) - ord("a")         # 0..25
nuova = chr((pos + 13) % 26 + ord("a"))
```

Per le maiuscole uguale, ma partendo da `ord("A")`.
`c.islower()` e `c.isupper()` ti dicono che tipo di lettera è.
Il resto (spazi, punteggiatura, cifre) non cambia.
""",
                "missione": 'rot13(s) applica ROT13 a maiuscole e minuscole. Es: "Ciao!" -> "Pvnb!"',
                "codice": "def rot13(s):\n    risultato = \"\"\n    \n    return risultato\n",
                "casi": [('rot13("Ciao!")', "Pvnb!"), ('rot13("abc XYZ")', "nop KLM"), ('rot13(rot13("Python 3"))', "Python 3"), ('rot13("")', "")],
                "richiede": [(r"\bord\s*\(", "Usa ord()"), (r"\bchr\s*\(", "Usa chr()")],
                "aiuto": 'for c in s:\n    if c.islower():\n        risultato += chr((ord(c) - ord("a") + 13) % 26 + ord("a"))\n    elif c.isupper():\n        ...\n    else:\n        risultato += c',
                "soluzione": 'def rot13(s):\n    risultato = ""\n    for c in s:\n        if c.islower():\n            risultato += chr((ord(c) - ord("a") + 13) % 26 + ord("a"))\n        elif c.isupper():\n            risultato += chr((ord(c) - ord("A") + 13) % 26 + ord("A"))\n        else:\n            risultato += c\n    return risultato',
            },
            {
                "tipo": "quiz",
                "titolo": "I metodi is...",
                "xp": 60,
                "lezione": """
# Fare domande a una stringa

| Metodo | `True` se... |
|---|---|
| `isdigit()` | tutte cifre |
| `isalpha()` | tutte lettere |
| `isalnum()` | lettere o cifre |
| `isspace()` | tutti spazi bianchi |
| `islower()` / `isupper()` | tutte minuscole / maiuscole |
| `istitle()` | ogni parola inizia con la maiuscola |

Su una stringa **vuota** restituiscono tutti `False`.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'print("123".isdigit(), "abc1".isalpha(), " ".isspace(), "Ciao".istitle())',
                "opzioni": ["True True True True", "True False True True", "True False False True", "False False True True"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "\"abc1\" contiene una cifra, quindi non è solo lettere. Gli altri sono veri.",
            },
            {
                "tipo": "codice",
                "titolo": "Password forte",
                "xp": 150,
                "lezione": """
# any() e all()

```python
any(c.isdigit() for c in s)    # True se ALMENO UN carattere è una cifra
all(c.isalpha() for c in s)    # True se TUTTI i caratteri sono lettere
```

Dentro le parentesi c'è una **generator expression**: come una list
comprehension, ma senza le `[]`.
""",
                "missione": "forte(p) restituisce True se p ha almeno 8 caratteri, almeno una maiuscola, una minuscola e una cifra.",
                "codice": "def forte(p):\n    \n",
                "casi": [('forte("Abcdefg1")', True), ('forte("abcdefg1")', False), ('forte("ABCDEFG1")', False),
                         ('forte("Abcdefgh")', False), ('forte("Ab1")', False), ('forte("Password123")', True)],
                "aiuto": "return (len(p) >= 8 and any(c.isupper() for c in p)\n        and any(c.islower() for c in p) and any(c.isdigit() for c in p))",
                "soluzione": "def forte(p):\n    return (len(p) >= 8 and any(c.isupper() for c in p)\n            and any(c.islower() for c in p) and any(c.isdigit() for c in p))",
            },
            {
                "tipo": "quiz",
                "titolo": "split senza sorprese",
                "xp": 60,
                "lezione": """
# split() con e senza separatore

```python
"a  b".split()        # ['a', 'b']       senza argomenti: spazi multipli = uno
"a  b".split(" ")     # ['a', '', 'b']   con " ": ogni spazio conta
"a,b,,c".split(",")   # ['a', 'b', '', 'c']
"x".split(",")        # ['x']
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'print("a,b,,c".split(","), "  a  b ".split())',
                "opzioni": ["['a', 'b', 'c'] ['a', 'b']", "['a', 'b', '', 'c'] ['a', 'b']", "['a', 'b', '', 'c'] ['', 'a', '', 'b', '']", "['a', 'b', ',', 'c'] ['a', 'b']"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "Con un separatore esplicito, due virgole di fila creano una stringa vuota. split() senza argomenti ignora gli spazi in più.",
            },
        ],
    },
    {
        "nome": "Il Castello degli Oggetti",
        "colore": "#ff5555",
        "arte": r"""
   |>>>                        |>>>
   |      _   _   _   _   _    |
  _|_    | |_| |_| |_| |_| |  _|_
 |;;;|___|                 |_|;;;|
 |;;;|   |   ___     ___   | |;;;|
 |;;;|   |  |[ ]|   |[ ]|  | |;;;|
 |;;;|___|______[ ]________|_|;;;|""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Stampi e biscotti",
                "xp": 50,
                "lezione": """
# Classi e oggetti

Una **classe** è uno stampo; gli **oggetti** sono i biscotti fatti con lo stampo.

```python
class Eroe:
    def __init__(self, nome):   # si esegue quando crei l'oggetto
        self.nome = nome        # self = "questo oggetto"
        self.vita = 100

    def ferito(self, danno):    # un metodo
        self.vita -= danno

leo = Eroe("Leo")
leo.ferito(30)
print(leo.vita)   # 70
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'class Contatore:\n    def __init__(self):\n        self.n = 0\n    def click(self):\n        self.n += 1\n\na = Contatore()\nb = Contatore()\na.click(); a.click(); b.click()\nprint(a.n, b.n)',
                "opzioni": ["3 3", "2 1", "1 1", "2 2"],
                "giusta": 1,
                "spiegazione": "Ogni oggetto ha i SUOI dati: a ha cliccato 2 volte, b una volta.",
            },
            {
                "tipo": "codice",
                "titolo": "Il cane parlante",
                "xp": 150,
                "lezione": """
# La tua prima classe

Ricorda: ogni metodo riceve `self` come **primo parametro**,
e i dati dell'oggetto si salvano su `self.qualcosa`.
""",
                "missione": 'Crea la classe Cane: Cane("Rex") salva il nome; il metodo abbaia() restituisce "Rex fa Bau!".',
                "codice": "class Cane:\n    def __init__(self, nome):\n        \n\n    def abbaia(self):\n        \n",
                "casi": [('Cane("Rex").abbaia()', "Rex fa Bau!"), ('Cane("Fido").abbaia()', "Fido fa Bau!"), ('Cane("Ugo").nome', "Ugo")],
                "aiuto": 'self.nome = nome\n...\nreturn f"{self.nome} fa Bau!"',
                "soluzione": 'class Cane:\n    def __init__(self, nome):\n        self.nome = nome\n\n    def abbaia(self):\n        return f"{self.nome} fa Bau!"',
            },
            {
                "tipo": "quiz",
                "titolo": "Variabili di classe",
                "xp": 70,
                "lezione": """
# Class variable e instance variable

```python
class Gatto:
    zampe = 4                  # CLASS variable: condivisa da tutti

    def __init__(self, nome):
        self.nome = nome       # INSTANCE variable: ogni gatto ha la sua
```

- `Gatto.zampe` e `micio.zampe` leggono la stessa class variable
- per **modificarla** per tutti, usa il nome della classe: `Gatto.zampe = 3`
""",
                "domanda": "Cosa stampa?",
                "snippet": "class C:\n    n = 0\n\n    def __init__(self):\n        C.n += 1\n\na = C()\nb = C()\nprint(C.n, a.n)",
                "opzioni": ["2 2", "2 1", "1 1", "2 0"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "Ogni creazione aumenta la class variable C.n, condivisa: dopo due oggetti vale 2 per tutti.",
            },
            {
                "tipo": "codice",
                "titolo": "Il contatore di robot",
                "xp": 150,
                "lezione": """
# Contare gli oggetti creati

Una **class variable** è perfetta per contare quante **istanze** (instance) esistono:

```python
class Moneta:
    totale = 0

    def __init__(self):
        Moneta.totale += 1
```

Ogni robot ha anche un **numero di serie** suo: il valore del contatore
al momento in cui è stato creato.
""",
                "missione": "Classe Robot: class variable quanti (parte da 0) che cresce a ogni Robot(); ogni robot salva self.serie = il suo numero (1, 2, 3...).",
                "codice": "class Robot:\n    quanti = 0\n\n    def __init__(self):\n        \n",
                "casi": [("Robot.quanti", 0), ("Robot().serie", 1), ("(Robot(), Robot.quanti)[-1]", 2),
                         ("Robot().serie", 3), ("Robot.quanti", 3)],
                "aiuto": "Robot.quanti += 1\nself.serie = Robot.quanti",
                "soluzione": "class Robot:\n    quanti = 0\n\n    def __init__(self):\n        Robot.quanti += 1\n        self.serie = Robot.quanti",
            },
            {
                "tipo": "quiz",
                "titolo": "Chi nasconde chi",
                "xp": 70,
                "lezione": """
# L'istanza vince sulla classe

Se assegni `oggetto.x = ...`, crei una **instance variable** che nasconde
la class variable, ma **solo per quell'oggetto**:

```python
class C:
    x = 1

a = C()
a.x = 99      # ora a ha una SUA x
C.x           # ancora 1
```

Python cerca un attributo prima nell'**istanza**, poi nella **classe**,
poi nelle classi genitrici.
""",
                "domanda": "Cosa stampa?",
                "snippet": "class C:\n    x = 1\n\na = C()\nb = C()\na.x = 5\nprint(a.x, b.x, C.x)",
                "opzioni": ["5 5 5", "5 1 1", "5 1 5", "1 1 1"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "a.x = 5 crea una x solo dentro a. b e C vedono ancora la x di classe, 1.",
            },
            {
                "tipo": "quiz",
                "titolo": "__dict__ e hasattr",
                "xp": 70,
                "lezione": """
# Introspection: guardare dentro un oggetto

```python
p.__dict__           # dizionario delle instance variable
C.__dict__           # quello della classe (metodi, class variable...)
hasattr(p, "nome")   # True se l'attributo esiste
getattr(p, "nome")   # come p.nome
setattr(p, "nome", "Ada")
type(p).__name__     # nome della classe, es. 'Persona'
C.__name__, C.__module__, C.__bases__
```
""",
                "domanda": "Cosa stampa?",
                "snippet": "class P:\n    specie = \"umano\"\n\n    def __init__(self):\n        self.a = 1\n        self.b = 2\n\np = P()\nprint(p.__dict__, hasattr(p, \"specie\"))",
                "opzioni": ["{'a': 1, 'b': 2} True", "{'a': 1, 'b': 2, 'specie': 'umano'} True", "{'a': 1, 'b': 2} False", "{} True"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "__dict__ dell'istanza contiene solo a e b. Ma hasattr trova specie nella classe: True.",
            },
            {
                "tipo": "quiz",
                "titolo": "Nomi privati",
                "xp": 70,
                "lezione": """
# Il doppio underscore

Un attributo che **inizia** con due underscore (e non finisce con due)
viene "nascosto" da Python con il *name mangling*:

```python
class Conto:
    def __init__(self):
        self.__pin = 1234     # diventa _Conto__pin

c = Conto()
c.__pin          # AttributeError
c._Conto__pin    # 1234   (non è davvero segreto!)
```

Con **un** underscore (`_pin`) è solo una convenzione: "non toccare".
""",
                "domanda": "Cosa stampa?",
                "snippet": "class C:\n    def __init__(self):\n        self.__s = 7\n\nc = C()\nprint(hasattr(c, \"__s\"), c._C__s)",
                "opzioni": ["True 7", "False 7", "False AttributeError", "True None"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "__s viene rinominato in _C__s: hasattr(c, \"__s\") è False, ma c._C__s funziona.",
            },
            {
                "tipo": "codice",
                "titolo": "Dunder method",
                "xp": 170,
                "lezione": """
# Dunder method (magic method)

Si chiamano **dunder** (*double underscore*) perché il nome ha due
underscore prima e dopo.

Alcuni metodi hanno nomi speciali e Python li chiama da solo:

| Metodo | Quando viene chiamato |
|---|---|
| `__init__(self, ...)` | alla creazione |
| `__str__(self)` | `str(obj)` e `print(obj)` |
| `__repr__(self)` | `repr(obj)`, e nelle liste stampate |
| `__eq__(self, altro)` | `obj == altro` |
| `__lt__(self, altro)` | `obj < altro` |
| `__len__(self)` | `len(obj)` |
| `__add__(self, altro)` | `obj + altro` |

Senza `__eq__`, due oggetti sono uguali solo se sono **lo stesso** oggetto.
""",
                "missione": 'Classe Punto(x, y): str(Punto(1, 2)) -> "(1, 2)"; Punto(1, 2) == Punto(1, 2) -> True; Punto(1, 2) + Punto(3, 4) -> un Punto(4, 6).',
                "codice": "class Punto:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n",
                "casi": [("str(Punto(1, 2))", "(1, 2)"), ("Punto(1, 2) == Punto(1, 2)", True), ("Punto(1, 2) == Punto(2, 1)", False),
                         ("str(Punto(1, 2) + Punto(3, 4))", "(4, 6)"), ("type(Punto(0, 0) + Punto(0, 0)).__name__", "Punto")],
                "aiuto": 'def __str__(self):\n    return f"({self.x}, {self.y})"\n\ndef __eq__(self, altro):\n    return self.x == altro.x and self.y == altro.y\n\ndef __add__(self, altro):\n    return Punto(self.x + altro.x, self.y + altro.y)',
                "soluzione": 'class Punto:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def __str__(self):\n        return f"({self.x}, {self.y})"\n\n    def __eq__(self, altro):\n        return self.x == altro.x and self.y == altro.y\n\n    def __add__(self, altro):\n        return Punto(self.x + altro.x, self.y + altro.y)',
            },
            {
                "tipo": "codice",
                "titolo": "BOSS: La Banca del Drago",
                "xp": 300,
                "lezione": """
# Boss del castello!

Il drago custodisce l'oro e vuole un conto bancario a prova di imbroglio.
Metti insieme tutto: classi, metodi, `if`, variabili.

- `deposita(x)` aggiunge x al saldo
- `preleva(x)` toglie x **solo se** c'è abbastanza oro, e restituisce `True`;
  altrimenti non toglie nulla e restituisce `False`
- il saldo parte da 0 ed è in `self.saldo`
""",
                "missione": "Crea la classe Conto con saldo, deposita(x) e preleva(x) come descritto.",
                "codice": "class Conto:\n    def __init__(self):\n        self.saldo = 0\n\n",
                "casi": [("Conto().saldo", 0),
                         ("(c := Conto(), c.deposita(50), c.saldo)[-1]", 50),
                         ("(c := Conto(), c.deposita(50), c.preleva(20), c.saldo)[-1]", 30),
                         ("(c := Conto(), c.deposita(50), c.preleva(80))[-1]", False),
                         ("(c := Conto(), c.deposita(50), c.preleva(80), c.saldo)[-1]", 50),
                         ("(c := Conto(), c.deposita(10), c.preleva(10))[-1]", True)],
                "aiuto": "def preleva(self, x):\n    if x <= self.saldo:\n        self.saldo -= x\n        return True\n    return False",
                "soluzione": "class Conto:\n    def __init__(self):\n        self.saldo = 0\n\n    def deposita(self, x):\n        self.saldo += x\n\n    def preleva(self, x):\n        if x <= self.saldo:\n            self.saldo -= x\n            return True\n        return False",
            },
        ],
    },
    {
        "nome": "La Dinastia dell'Ereditarietà",
        "colore": "#ff79c6",
        "arte": r"""
                [ object ]
                    |
               [ Animale ]
              /     |     \
         [Cane]  [Gatto]  [Pesce]
           |
      [Bassotto]""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Ereditare",
                "xp": 60,
                "lezione": """
# Inheritance: subclass e superclass

Con l'**inheritance** (ereditarietà) una classe, la **subclass**, riceve tutti i metodi e
gli attributi di un'altra, la **superclass**, e può aggiungerne o cambiarne alcuni.

```python
class Animale:
    def respira(self):
        return "respiro"

class Cane(Animale):      # Cane è una subclass di Animale
    def abbaia(self):
        return "Bau"

Cane().respira()          # 'respiro'  (ereditato dalla superclass)
```

- `isinstance(obj, Classe)`: obj è di quella classe **o di una sua subclass**?
- `issubclass(Sub, Super)`: Sub discende da Super? (una classe è
  subclass anche di se stessa)
- Tutte le classi discendono da `object`.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'class A:\n    def ciao(self):\n        return "A"\n\nclass B(A):\n    pass\n\nprint(B().ciao(), issubclass(B, A), isinstance(A(), B))',
                "opzioni": ["A True True", "A True False", "B True False", "AttributeError"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "B eredita ciao da A. B è subclass di A, ma un oggetto A non è un B.",
            },
            {
                "tipo": "codice",
                "titolo": "Lo zoo",
                "xp": 160,
                "lezione": """
# Override di un metodo

La subclass può ridefinire un metodo della superclass (**override**). Il metodo della superclass
che lo usa chiamerà automaticamente la versione giusta:

```python
class Animale:
    def verso(self):
        return "..."
    def parla(self):
        return "Fa " + self.verso()

class Mucca(Animale):
    def verso(self):
        return "Muu"

Mucca().parla()    # 'Fa Muu'
```

Questo è il **polimorfismo**: stesso metodo, comportamento diverso.
""",
                "missione": 'Crea Cane e Gatto, subclass di Animale, che fanno override di verso(): "Bau" e "Miao". Cane("Rex").parla() -> "Rex dice Bau".',
                "codice": 'class Animale:\n    def __init__(self, nome):\n        self.nome = nome\n\n    def verso(self):\n        return "..."\n\n    def parla(self):\n        return f"{self.nome} dice {self.verso()}"\n\n\n# crea qui Cane e Gatto\n',
                "casi": [('Cane("Rex").parla()', "Rex dice Bau"), ('Gatto("Tom").parla()', "Tom dice Miao"),
                         ('Animale("X").parla()', "X dice ..."), ("issubclass(Cane, Animale) and issubclass(Gatto, Animale)", True)],
                "aiuto": 'class Cane(Animale):\n    def verso(self):\n        return "Bau"',
                "soluzione": 'class Animale:\n    def __init__(self, nome):\n        self.nome = nome\n\n    def verso(self):\n        return "..."\n\n    def parla(self):\n        return f"{self.nome} dice {self.verso()}"\n\n\nclass Cane(Animale):\n    def verso(self):\n        return "Bau"\n\n\nclass Gatto(Animale):\n    def verso(self):\n        return "Miao"',
            },
            {
                "tipo": "quiz",
                "titolo": "super()",
                "xp": 70,
                "lezione": """
# Chiamare il metodo della superclass

Se la subclass ha il suo `__init__`, quello della superclass **non** parte da solo.
Lo chiami con `super()`:

```python
class Veicolo:
    def __init__(self, ruote):
        self.ruote = ruote

class Moto(Veicolo):
    def __init__(self, marca):
        super().__init__(2)      # esegue Veicolo.__init__
        self.marca = marca
```

Funziona con qualsiasi metodo: `super().parla()`.
""",
                "domanda": "Cosa stampa?",
                "snippet": "class A:\n    def __init__(self):\n        self.x = 1\n\nclass B(A):\n    def __init__(self):\n        super().__init__()\n        self.y = 2\n\nb = B()\nprint(b.x + b.y)",
                "opzioni": ["2", "3", "AttributeError", "1"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "super().__init__() crea x = 1, poi B aggiunge y = 2: totale 3.",
            },
            {
                "tipo": "quiz",
                "titolo": "Multiple inheritance e MRO",
                "xp": 80,
                "lezione": """
# Multiple inheritance

Una classe può avere più superclass: `class D(B, C)`. Quando cerchi un metodo,
Python segue la **MRO** (*Method Resolution Order*):
prima la classe stessa, poi le superclass **da sinistra a destra**,
e una classe comune (come `A`) solo **dopo** tutte le sue subclass.

```
      A
     / \\
    B   C
     \\ /
      D        D.__mro__ -> D, B, C, A, object
```

Se l'ordine è impossibile da costruire, Python dà **TypeError** già quando
definisci la classe.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'class A:\n    def f(self):\n        return "A"\n\nclass B(A):\n    def f(self):\n        return "B"\n\nclass C(A):\n    def f(self):\n        return "C"\n\nclass D(C, B):\n    pass\n\nprint(D().f())',
                "opzioni": ["A", "B", "C", "TypeError"],
                "giusta": 2,
                "stampa": True,
                "spiegazione": "D(C, B): la MRO è D, C, B, A. Il primo con f è C.",
            },
            {
                "tipo": "quiz",
                "titolo": "is contro ==",
                "xp": 60,
                "lezione": """
# Uguali o lo stesso?

- `a == b`: hanno lo stesso **valore**?
- `a is b`: sono **lo stesso oggetto** in memoria?

```python
a = [1, 2]
b = [1, 2]
a == b      # True
a is b      # False: due liste diverse con lo stesso contenuto
c = a
a is c      # True: due nomi, un oggetto
```

`is` si usa quasi solo per `None`: `if x is None:`.
`id(x)` restituisce l'identità (l'"indirizzo") di un oggetto.
""",
                "domanda": "Cosa stampa?",
                "snippet": "a = [1, 2]\nb = [1, 2]\nc = a\nprint(a == b, a is b, a is c)",
                "opzioni": ["True True True", "True False True", "False False True", "True False False"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "a e b hanno lo stesso contenuto ma sono oggetti diversi; c è proprio a.",
            },
            {
                "tipo": "codice",
                "titolo": "BOSS: Le forme geometriche",
                "xp": 260,
                "lezione": """
# Boss della dinastia!

Una **abstract class** definisce un metodo che le subclass *devono* ridefinire.
Se qualcuno chiama quello della superclass, solleva un errore:

```python
class Forma:
    def area(self):
        raise NotImplementedError("le subclass devono definire area()")
```

Crea:
- `Rettangolo(base, altezza)` con `area()` = base * altezza
- `Cerchio(raggio)` con `area()` = `math.pi * raggio ** 2`
- tutte e due subclass di `Forma`
- `Forma.descrivi()` (già fatto) deve funzionare per tutte
""",
                "missione": "Crea Rettangolo e Cerchio, subclass di Forma, ognuna con la sua area(). Forma().area() deve sollevare NotImplementedError.",
                "codice": 'import math\n\n\nclass Forma:\n    def area(self):\n        raise NotImplementedError("area() mancante")\n\n    def descrivi(self):\n        return f"{type(self).__name__} di area {self.area():.2f}"\n\n',
                "casi": [("Rettangolo(2, 3).area()", 6), ("round(Cerchio(1).area(), 5)", 3.14159),
                         ("Rettangolo(2, 3).descrivi()", "Rettangolo di area 6.00"), ("Cerchio(2).descrivi()", "Cerchio di area 12.57"),
                         ("isinstance(Cerchio(1), Forma)", True), ("Forma().area()", ("__solleva__", "NotImplementedError"))],
                "aiuto": "class Rettangolo(Forma):\n    def __init__(self, base, altezza):\n        self.base = base\n        self.altezza = altezza\n\n    def area(self):\n        return self.base * self.altezza",
                "soluzione": 'import math\n\n\nclass Forma:\n    def area(self):\n        raise NotImplementedError("area() mancante")\n\n    def descrivi(self):\n        return f"{type(self).__name__} di area {self.area():.2f}"\n\n\nclass Rettangolo(Forma):\n    def __init__(self, base, altezza):\n        self.base = base\n        self.altezza = altezza\n\n    def area(self):\n        return self.base * self.altezza\n\n\nclass Cerchio(Forma):\n    def __init__(self, raggio):\n        self.raggio = raggio\n\n    def area(self):\n        return math.pi * self.raggio ** 2',
            },
        ],
    },
    {
        "nome": "Le Segrete delle Eccezioni",
        "colore": "#ffb86c",
        "arte": r"""
    _______________________________
   |  ||  ||  ||  ||  ||  ||  ||  |
   |  ||  ||  ||  ||  ||  ||  ||  |
   |__||__||__||__||__||__||__||__|
   | raise MioErrore("aiuto!")    |
   |______________________________|""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Le tue eccezioni",
                "xp": 70,
                "lezione": """
# Custom exception

Un'eccezione è una classe: per crearne una tua (**custom exception**) fai una subclass di `Exception`.

```python
class SaldoInsufficiente(Exception):
    pass

raise SaldoInsufficiente("mancano 20 euro")
```

Gli argomenti passati finiscono nella tupla `e.args`:

```python
try:
    raise ValueError("ops", 42)
except ValueError as e:
    e.args      # ('ops', 42)
    str(e)      # "('ops', 42)"  (con un solo argomento: solo il messaggio)
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'class MioErrore(Exception):\n    pass\n\ntry:\n    raise MioErrore("boom", 42)\nexcept Exception as e:\n    print(type(e).__name__, e.args)',
                "opzioni": ["MioErrore ('boom', 42)", "Exception ('boom', 42)", "MioErrore boom", "MioErrore ['boom', 42]"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "L'except Exception cattura anche le subclass; il tipo reale resta MioErrore e args è una tupla.",
            },
            {
                "tipo": "codice",
                "titolo": "Saldo insufficiente",
                "xp": 160,
                "lezione": """
# Errori che parlano la lingua del tuo programma

Un `SaldoInsufficiente` dice molto più di un generico `ValueError`,
e chi usa il tuo codice può catturare proprio quello.

Puoi anche dare all'eccezione un `__init__` con dati extra:

```python
class TroppoCaldo(Exception):
    def __init__(self, gradi):
        super().__init__(f"{gradi} gradi sono troppi")
        self.gradi = gradi
```
""",
                "missione": "Crea l'eccezione SaldoInsufficiente (subclass di Exception) e preleva(saldo, importo): restituisce il saldo rimasto, o solleva SaldoInsufficiente se importo > saldo.",
                "codice": "# 1. l'eccezione\n\n\n# 2. la funzione\ndef preleva(saldo, importo):\n    \n",
                "casi": [("issubclass(SaldoInsufficiente, Exception)", True), ("preleva(10, 5)", 5), ("preleva(10, 10)", 0),
                         ("preleva(10, 50)", ("__solleva__", "SaldoInsufficiente"))],
                "aiuto": "class SaldoInsufficiente(Exception):\n    pass\n\n...\n    if importo > saldo:\n        raise SaldoInsufficiente(\"saldo troppo basso\")",
                "soluzione": 'class SaldoInsufficiente(Exception):\n    pass\n\n\ndef preleva(saldo, importo):\n    if importo > saldo:\n        raise SaldoInsufficiente("saldo troppo basso")\n    return saldo - importo',
            },
            {
                "tipo": "quiz",
                "titolo": "L'ordine degli except",
                "xp": 60,
                "lezione": """
# Il primo che combacia vince

Python prova gli `except` dall'alto e si ferma al **primo** compatibile.
Un `except Exception` messo in cima cattura quasi tutto, e quelli sotto
diventano inutili.

Puoi catturare più tipi insieme con una **tupla**:

```python
except (ValueError, TypeError) as e:
    ...
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'try:\n    raise KeyError("k")\nexcept Exception:\n    print("E")\nexcept KeyError:\n    print("K")',
                "opzioni": ["K", "E", "E K", "KeyError"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "KeyError è una Exception: il primo except la cattura e il secondo non viene mai raggiunto.",
            },
            {
                "tipo": "quiz",
                "titolo": "finally vince sempre",
                "xp": 70,
                "lezione": """
# `finally` parte anche dopo un return

```python
def f():
    try:
        return "dal try"
    finally:
        print("pulizia")    # viene eseguito PRIMA che la funzione esca
```

Per questo `finally` è il posto giusto per chiudere file e connessioni.

E se dentro un `except` vuoi **rilanciare** l'errore dopo averlo gestito,
scrivi `raise` da solo.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'def f():\n    try:\n        return 1\n    finally:\n        print("fine", end=" ")\n\nprint(f())',
                "opzioni": ["1", "fine 1", "1 fine", "fine"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "Il return aspetta il finally: prima stampa \"fine \", poi print(f()) mostra 1.",
            },
            {
                "tipo": "quiz",
                "titolo": "La cima della gerarchia",
                "xp": 70,
                "lezione": """
# BaseException e Exception

Non tutte le eccezioni discendono da `Exception`:

```
BaseException
 ├── SystemExit           sys.exit()
 ├── KeyboardInterrupt    Ctrl+C
 ├── GeneratorExit
 └── Exception            tutto il resto
```

Per questo `except Exception:` **non** blocca Ctrl+C: è una scelta voluta.
Le tue eccezioni devono essere subclass di `Exception`, non di `BaseException`.
""",
                "domanda": "Quale di queste NON è una subclass di Exception?",
                "snippet": "try:\n    lavora()\nexcept Exception:\n    print(\"gestito\")\n# Ctrl+C qui dentro non viene gestito... perché?",
                "opzioni": ["ValueError", "KeyError", "KeyboardInterrupt", "ZeroDivisionError"],
                "giusta": 2,
                "spiegazione": "KeyboardInterrupt discende direttamente da BaseException, non da Exception.",
            },
        ],
    },
    {
        "nome": "Il Laboratorio Funzionale",
        "colore": "#bd93f9",
        "arte": r"""
        _____          ___
       |  λ  |        /   \
       |_____|       | map |
        |   |   ->    \___/   ->  [ ]
       /     \      filter
      /_______\    lambda x: x""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "lambda",
                "xp": 60,
                "lezione": """
# Funzioni senza nome

Una `lambda` è una funzione piccola, scritta in una riga:

```python
doppio = lambda x: x * 2
doppio(5)               # 10

somma = lambda a, b=1: a + b
somma(2)                # 3
```

Dopo i due punti ci va **una sola espressione**, che viene restituita
(niente `return`, niente `if` su più righe).
""",
                "domanda": "Cosa stampa?",
                "snippet": "f = lambda x, y=2: x * y\nprint(f(3), f(3, 3))",
                "opzioni": ["6 9", "5 6", "6 6", "Errore"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "f(3) usa y = 2: 6. f(3, 3) = 9.",
            },
            {
                "tipo": "quiz",
                "titolo": "map e filter",
                "xp": 70,
                "lezione": """
# Applicare una funzione a tutti

```python
list(map(lambda x: x * 2, [1, 2, 3]))          # [2, 4, 6]
list(filter(lambda x: x > 1, [1, 2, 3]))       # [2, 3]
list(map(str.upper, ["a", "b"]))                # ['A', 'B']
```

- `map(f, seq)` applica f a ogni elemento
- `filter(f, seq)` tiene solo gli elementi per cui f è vera
- restituiscono oggetti "pigri": servono `list()` per vederli

La list comprehension fa lo stesso: `[x * 2 for x in l]`.
""",
                "domanda": "Cosa stampa?",
                "snippet": "a = list(map(lambda x: x * 2, [1, 2, 3]))\nb = list(filter(lambda x: x > 1, [1, 2, 3]))\nprint(a, b)",
                "opzioni": ["[2, 4, 6] [2, 3]", "[2, 4, 6] [True, True]", "[1, 2, 3] [2, 3]", "[2, 4, 6] [False, True, True]"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "map raddoppia tutti; filter tiene solo i maggiori di 1.",
            },
            {
                "tipo": "codice",
                "titolo": "Ordina per chiave",
                "xp": 140,
                "lezione": """
# `key=`: ordinare con un criterio

`sorted`, `min`, `max` accettano `key=`, una funzione che dice **cosa
confrontare**:

```python
giocatori = [("Ada", 30), ("Leo", 12)]
sorted(giocatori, key=lambda g: g[1])    # per il secondo elemento
max(parole, key=len)                     # la parola più lunga
```
""",
                "missione": "per_eta(persone) riceve una lista di tuple (nome, età) e restituisce la lista ordinata per età crescente. Usa sorted con una lambda.",
                "codice": "def per_eta(persone):\n    \n",
                "casi": [('per_eta([("Ada", 36), ("Leo", 12), ("Bea", 20)])', [("Leo", 12), ("Bea", 20), ("Ada", 36)]),
                         ("per_eta([])", []), ('per_eta([("X", 1)])', [("X", 1)])],
                "richiede": [(r"\blambda\b", "Usa una lambda come key"), (r"\bsorted\s*\(", "Usa sorted()")],
                "aiuto": "return sorted(persone, key=lambda p: p[1])",
                "soluzione": "def per_eta(persone):\n    return sorted(persone, key=lambda p: p[1])",
            },
            {
                "tipo": "quiz",
                "titolo": "Comprehension avanzate",
                "xp": 70,
                "lezione": """
# Più for, if-else, dizionari

```python
[x * y for x in range(1, 3) for y in range(1, 3)]   # for annidati: [1, 2, 2, 4]
[x if x > 0 else 0 for x in l]                      # if-else va PRIMA del for
{k: v * 2 for k, v in d.items()}                     # dict comprehension
{x % 3 for x in range(10)}                           # set comprehension
```

L'**espressione condizionale** funziona anche fuori:
`stato = "pari" if n % 2 == 0 else "dispari"`.
""",
                "domanda": "Cosa stampa?",
                "snippet": "a = [x * y for x in range(1, 3) for y in range(1, 3)]\nb = [x if x % 2 else 0 for x in range(4)]\nprint(a, b)",
                "opzioni": ["[1, 2, 2, 4] [0, 1, 0, 3]", "[1, 4] [0, 1, 0, 3]", "[1, 2, 2, 4] [1, 3]", "[2, 4] [0, 1, 2, 3]"],
                "giusta": 0,
                "stampa": True,
                "spiegazione": "Le coppie (1,1), (1,2), (2,1), (2,2) danno 1, 2, 2, 4. I pari (x % 2 == 0, falso) diventano 0.",
            },
            {
                "tipo": "codice",
                "titolo": "Closure",
                "xp": 160,
                "lezione": """
# Funzioni che creano funzioni

Una funzione può restituire un'altra funzione. Quella interna **ricorda**
le variabili della funzione esterna, anche dopo che è finita: è una
**closure**.

```python
def crea_saluto(saluto):
    def saluta(nome):
        return f"{saluto}, {nome}!"
    return saluta              # senza parentesi: restituisci la funzione

ciao = crea_saluto("Ciao")
ciao("Ada")                    # 'Ciao, Ada!'
```
""",
                "missione": "crea_moltiplicatore(n) restituisce una funzione che moltiplica il suo argomento per n. Es: crea_moltiplicatore(3)(4) -> 12.",
                "codice": "def crea_moltiplicatore(n):\n    \n",
                "casi": [("crea_moltiplicatore(3)(4)", 12), ("crea_moltiplicatore(0)(99)", 0),
                         ("(lambda d, t: (d(5), t(5)))(crea_moltiplicatore(2), crea_moltiplicatore(3))", (10, 15)),
                         ("callable(crea_moltiplicatore(1))", True)],
                "aiuto": "def moltiplica(x):\n    return x * n\nreturn moltiplica",
                "soluzione": "def crea_moltiplicatore(n):\n    def moltiplica(x):\n        return x * n\n    return moltiplica",
            },
            {
                "tipo": "quiz",
                "titolo": "Generator",
                "xp": 70,
                "lezione": """
# `yield`: una funzione che si mette in pausa

Una funzione con `yield` è un **generator**: chiamarla non esegue niente,
restituisce un oggetto che produce i valori **uno alla volta**.

```python
def conta(n):
    i = 0
    while i < n:
        yield i      # consegna i e si ferma qui fino alla prossima richiesta
        i += 1

g = conta(3)
next(g)        # 0
next(g)        # 1
list(g)        # [2]   (quelli rimasti)
list(g)        # []    (un generator si consuma una volta sola)
```

Comodo per sequenze enormi o infinite: non le tiene in memoria.
""",
                "domanda": "Cosa stampa?",
                "snippet": "def gen():\n    yield 1\n    yield 2\n\ng = gen()\nprint(next(g), list(g), list(g))",
                "opzioni": ["1 [1, 2] [1, 2]", "1 [2] [2]", "1 [2] []", "1 [] []"],
                "giusta": 2,
                "stampa": True,
                "spiegazione": "next prende 1; list prende quello che resta (2); la seconda list trova il generator esaurito.",
            },
            {
                "tipo": "codice",
                "titolo": "Il generator di Fibonacci",
                "xp": 170,
                "lezione": """
# Una sequenza infinita... ma solo quanto serve

Nella sequenza di Fibonacci ogni numero è la somma dei due precedenti:
`0, 1, 1, 2, 3, 5, 8, 13...`

```python
a, b = 0, 1
a, b = b, a + b     # avanza di un passo
```

Il tuo generator deve produrre i **primi n** numeri con `yield`.
""",
                "missione": "fibonacci(n) è un generator che produce i primi n numeri di Fibonacci. list(fibonacci(6)) -> [0, 1, 1, 2, 3, 5]",
                "codice": "def fibonacci(n):\n    a, b = 0, 1\n    \n",
                "casi": [("list(fibonacci(6))", [0, 1, 1, 2, 3, 5]), ("list(fibonacci(0))", []), ("list(fibonacci(1))", [0]),
                         ("sum(fibonacci(10))", 88), ("type(fibonacci(3)).__name__", "generator")],
                "richiede": [(r"\byield\b", "Usa yield")],
                "aiuto": "for _ in range(n):\n    yield a\n    a, b = b, a + b",
                "soluzione": "def fibonacci(n):\n    a, b = 0, 1\n    for _ in range(n):\n        yield a\n        a, b = b, a + b",
            },
        ],
    },
    {
        "nome": "L'Archivio dei File",
        "colore": "#f1fa8c",
        "arte": r"""
     ________   ________   ________
    | dati.txt| | log.csv | |img.bin |
    |---------| |---------| |--------|
    | riga 1  | | a,b,c   | | 0xFF.. |
    | riga 2  | | 1,2,3   | | 0x00.. |
    |_________| |_________| |________|""",
        "livelli": [
            {
                "tipo": "quiz",
                "titolo": "Aprire un file",
                "xp": 60,
                "lezione": """
# open() e le modalità (mode)

```python
with open("note.txt", "w") as f:    # with chiude il file da solo alla fine
    f.write("ciao\\n")
```

| Modalità | Significato |
|---|---|
| `"r"` | lettura (default). Errore se il file non esiste |
| `"w"` | scrittura: **crea** il file o lo **svuota** se esiste |
| `"a"` | aggiunge in fondo (append) |
| `"x"` | crea un file nuovo: errore se esiste già |
| `"r+"` | lettura e scrittura |
| `"b"` | aggiunta alle altre: modalità binaria (`"rb"`, `"wb"`) |
| `"t"` | modalità testo (default) |
""",
                "domanda": "Quale modalità apre un file in scrittura cancellando quello che c'era?",
                "snippet": 'with open("diario.txt", "?") as f:\n    f.write("Oggi ho imparato Python\\n")',
                "opzioni": ['"a"', '"r"', '"w"', '"x"'],
                "giusta": 2,
                "spiegazione": "\"w\" svuota il file (o lo crea). \"a\" aggiunge in fondo, \"x\" fallisce se esiste già.",
            },
            {
                "tipo": "codice",
                "titolo": "Scrivere righe",
                "xp": 130,
                "lezione": """
# write() non va a capo da solo

```python
with open("spesa.txt", "w") as f:
    for cosa in ["pane", "latte"]:
        f.write(cosa + "\\n")     # l'a capo lo metti tu
```

`f.write()` restituisce il numero di caratteri scritti.
Esiste anche `f.writelines(lista)`, che però **non** aggiunge gli a capo.
""",
                "missione": "scrivi_righe(nome_file, righe) scrive ogni stringa della lista su una riga del file (ognuna seguita da \\n).",
                "codice": "def scrivi_righe(nome_file, righe):\n    \n",
                "casi": [("(scrivi_righe('a.txt', ['x', 'y']), open('a.txt').read())[-1]", "x\ny\n"),
                         ("(scrivi_righe('b.txt', []), open('b.txt').read())[-1]", ""),
                         ("(scrivi_righe('a.txt', ['nuovo']), open('a.txt').read())[-1]", "nuovo\n")],
                "richiede": [(r"\bopen\s*\(", "Usa open()")],
                "aiuto": 'with open(nome_file, "w") as f:\n    for r in righe:\n        f.write(r + "\\n")',
                "soluzione": 'def scrivi_righe(nome_file, righe):\n    with open(nome_file, "w") as f:\n        for r in righe:\n            f.write(r + "\\n")',
            },
            {
                "tipo": "quiz",
                "titolo": "read, readline, readlines",
                "xp": 70,
                "lezione": """
# Tre modi di leggere

```python
f.read()          # tutto il file in una stringa
f.read(5)         # i prossimi 5 caratteri
f.readline()      # la prossima riga, CON il suo "\\n" finale ('' a fine file)
f.readlines()     # lista delle righe RIMASTE
for riga in f:    # il modo più comodo: una riga alla volta
    ...
```

Il file ha un "cursore": ogni lettura riparte da dove si era fermata la precedente.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'with open("f.txt", "w") as f:\n    f.write("uno\\ndue\\ntre\\n")\n\nwith open("f.txt") as f:\n    a = f.readline()\n    b = f.readlines()\n\nprint(repr(a), len(b))',
                "opzioni": ["'uno' 3", "'uno\\n' 2", "'uno\\n' 3", "'uno\\ndue\\ntre\\n' 0"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "readline prende la prima riga con il suo \\n; readlines prende le 2 rimaste.",
            },
            {
                "tipo": "codice",
                "titolo": "Contare le righe",
                "xp": 130,
                "lezione": """
# Scorrere un file

```python
with open(nome) as f:
    for riga in f:
        print(riga.strip())    # strip() toglie anche il "\\n"
```

Gestisci anche il caso in cui il file **non esiste**: `open` solleva
`FileNotFoundError`.
""",
                "missione": "conta_righe(nome_file) restituisce quante righe ha il file, oppure -1 se il file non esiste.",
                "codice": "def conta_righe(nome_file):\n    \n",
                "casi": [("(open('t.txt', 'w').write('a\\nb\\nc\\n'), conta_righe('t.txt'))[-1]", 3),
                         ("(open('v.txt', 'w').write(''), conta_righe('v.txt'))[-1]", 0),
                         ("conta_righe('non_esiste.txt')", -1)],
                "richiede": [(r"FileNotFoundError|OSError|IOError", "Cattura FileNotFoundError")],
                "aiuto": "try:\n    with open(nome_file) as f:\n        return len(f.readlines())\nexcept FileNotFoundError:\n    return -1",
                "soluzione": "def conta_righe(nome_file):\n    try:\n        with open(nome_file) as f:\n            return len(f.readlines())\n    except FileNotFoundError:\n        return -1",
            },
            {
                "tipo": "quiz",
                "titolo": "Byte e bytearray",
                "xp": 70,
                "lezione": """
# Dati binari

In modalità binaria (`"rb"`, `"wb"`) si leggono e scrivono **byte**,
numeri da 0 a 255, non testo.

```python
b = bytes([72, 105])     # b'Hi'   immutable
b.decode()               # 'Hi'    da byte a testo (UTF-8)
"è".encode()             # b'\\xc3\\xa8'  da testo a byte: 2 byte!
ba = bytearray(3)        # bytearray(b'\\x00\\x00\\x00')  modificabile
ba[0] = 65               # ok; ba[0] = 300 -> ValueError
f.readinto(ba)           # riempie il bytearray leggendo dal file
```
""",
                "domanda": "Cosa stampa?",
                "snippet": 'dati = bytes([72, 105])\nprint(dati.decode(), len(dati), len("è".encode()))',
                "opzioni": ["Hi 2 1", "Hi 2 2", "72105 2 2", "b'Hi' 2 1"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "72 e 105 sono \"H\" e \"i\". In UTF-8 la \"è\" occupa 2 byte.",
            },
            {
                "tipo": "quiz",
                "titolo": "Errori dei file",
                "xp": 60,
                "lezione": """
# Quando i file fanno i capricci

Gli errori di input/output sono subclass di `OSError` (che si chiama anche
`IOError`). Ognuno ha un codice numerico `e.errno`, con nomi nel modulo `errno`:

| Eccezione | errno | Quando |
|---|---|---|
| `FileNotFoundError` | `errno.ENOENT` | il file non c'è |
| `PermissionError` | `errno.EACCES` | non hai i permessi |
| `IsADirectoryError` | `errno.EISDIR` | è una cartella |
| `FileExistsError` | `errno.EEXIST` | esiste già (modalità `"x"`) |

`e.strerror` contiene la descrizione dell'errore.
Anche `sys.stdin`, `sys.stdout` e `sys.stderr` sono "file" già aperti.
""",
                "domanda": "Cosa stampa?",
                "snippet": 'import errno\n\ntry:\n    open("non_esiste.txt")\nexcept OSError as e:\n    print(type(e).__name__, e.errno == errno.ENOENT)',
                "opzioni": ["OSError True", "FileNotFoundError True", "FileNotFoundError False", "IOError True"],
                "giusta": 1,
                "stampa": True,
                "spiegazione": "except OSError cattura la subclass FileNotFoundError, che ha errno ENOENT.",
            },
            {
                "tipo": "codice",
                "titolo": "BOSS: Il registro del drago",
                "xp": 280,
                "lezione": """
# Boss finale degli archivi!

Il drago tiene un registro CSV dei punti dei cavalieri, una riga per
partita, nel formato `nome,punti`:

```
Ada,10
Leo,5
Ada,7
```

Devi leggerlo e restituire un dizionario con il **totale** per cavaliere:
`{"Ada": 17, "Leo": 5}`.

- salta le righe vuote
- i punti vanno convertiti in `int`
- se il file non esiste restituisci un dizionario vuoto
""",
                "missione": "totali(nome_file) legge il registro e restituisce il dizionario nome -> punti totali.",
                "codice": "def totali(nome_file):\n    punti = {}\n    \n    return punti\n",
                "casi": [("(open('r.csv', 'w').write('Ada,10\\nLeo,5\\nAda,7\\n'), totali('r.csv'))[-1]", {"Ada": 17, "Leo": 5}),
                         ("(open('s.csv', 'w').write('Bo,1\\n\\nBo,2\\n'), totali('s.csv'))[-1]", {"Bo": 3}),
                         ("totali('manca.csv')", {})],
                "aiuto": 'try:\n    with open(nome_file) as f:\n        for riga in f:\n            riga = riga.strip()\n            if not riga:\n                continue\n            nome, p = riga.split(",")\n            punti[nome] = punti.get(nome, 0) + int(p)\nexcept FileNotFoundError:\n    pass',
                "soluzione": 'def totali(nome_file):\n    punti = {}\n    try:\n        with open(nome_file) as f:\n            for riga in f:\n                riga = riga.strip()\n                if not riga:\n                    continue\n                nome, p = riga.split(",")\n                punti[nome] = punti.get(nome, 0) + int(p)\n    except FileNotFoundError:\n        pass\n    return punti',
            },
        ],
    },
]
