"""Esami simulati: il checkpoint delle basi, PCEP e PCAP.

Ogni esame è un "mondo" con un solo livello di tipo "esame". Le domande con
stampa=True vengono verificate da valida_livelli(): eseguendo lo snippet,
l'output deve essere esattamente la risposta giusta (oppure, se la risposta
è il nome di un errore, lo snippet deve sollevare proprio quell'errore).
"""


def Q(domanda, snippet, opzioni, giusta, spiegazione, stampa=True):
    return {"domanda": domanda, "snippet": snippet, "opzioni": opzioni, "giusta": giusta,
            "spiegazione": spiegazione, "stampa": stampa}


C = "Cosa stampa?"
# Negli esami veri (PCEP, PCAP) le domande sono in inglese, con queste formule
OUT = "What is the expected output of the following code?"
HAPPENS = "What happens when you run the following code?"

# ------------------------------------------------------------------ basi
DOMANDE_BASI = [
    Q(C, 'print("Ciao" + "!" * 3)', ["Ciao!!!", "Ciao!3", "Ciao!Ciao!Ciao!", "Errore"], 0,
      "* ha la precedenza su +: prima \"!\" * 3 = \"!!!\", poi si attacca a \"Ciao\"."),
    Q(C, "x = 5\nx = x * 2 + 1\nprint(x)", ["11", "15", "5", "12"], 0,
      "Si calcola a destra con il vecchio x (5): 5 * 2 + 1 = 11, poi si rimette in x."),
    Q(C, "print(7 // 2, 7 % 2, 7 / 2)", ["3 1 3.5", "3.5 1 3", "3 1 3", "4 1 3.5"], 0,
      "// è la divisione intera (3), % il resto (1), / la divisione vera (3.5)."),
    Q(C, 'print(type("5").__name__, type(5.0).__name__)', ["str float", "int float", "str int", "int int"], 0,
      "\"5\" tra virgolette è testo (str); 5.0 ha il punto, quindi è float."),
    Q(C, 'eta = 17\nif eta >= 18:\n    print("adulto")\nelif eta >= 14:\n    print("ragazzo")\nelse:\n    print("bambino")',
      ["adulto", "ragazzo", "bambino", "ragazzo e bambino"], 1, "17 >= 18 è falso, 17 >= 14 è vero: si ferma al secondo ramo."),
    Q(C, "print(True and not False or False)", ["True", "False", "None", "Errore"], 0,
      "not False = True; True and True = True; True or False = True."),
    Q(C, "tot = 0\nfor i in range(1, 5):\n    tot += i\nprint(tot)", ["10", "15", "4", "5"], 0,
      "range(1, 5) è 1, 2, 3, 4 (il 5 è escluso): la somma è 10."),
    Q(C, 'for i in range(10, 0, -3):\n    print(i, end=" ")', ["10 7 4 1", "10 7 4", "10 7 4 1 -2", "9 6 3"], 0,
      "Parte da 10 e scende di 3 finché resta sopra 0: 10, 7, 4, 1."),
    Q(C, "n = 0\nwhile n * n < 20:\n    n += 1\nprint(n)", ["4", "5", "20", "16"], 1,
      "4 * 4 = 16 < 20 quindi continua; con n = 5, 25 non è < 20 e il ciclo si ferma."),
    Q(C, 'nome = "Ada"\nprint(f"{nome}{len(nome)}")', ["Ada3", "Ada 3", "{nome}{len(nome)}", "Ada{3}"], 0,
      "La f-string sostituisce le espressioni tra graffe: \"Ada\" e 3, attaccati."),
    Q(C, 'print(int("3") + float("1.5"))', ["4.5", "31.5", "4", "Errore"], 0,
      "int(\"3\") = 3, float(\"1.5\") = 1.5: sommati fanno 4.5 (un float)."),
    Q(C, "x = 10\nx += 5\nx -= 3\nx *= 2\nprint(x)", ["24", "12", "22", "30"], 0,
      "10 + 5 = 15, - 3 = 12, * 2 = 24."),
]

# ------------------------------------------------------------------ PCEP
DOMANDE_PCEP = [
    Q("Which of the following statements about Python is true?", "# python3 programma.py",
      ["È interpretato: l'interprete legge ed esegue il codice sorgente",
       "Va compilato a mano in un file .exe prima di eseguirlo",
       "Un errore di sintassi in fondo al file non blocca le righe prima",
       "Distingue maiuscole e minuscole solo nelle stringhe"], 0,
      "Python è interpretato. Un SyntaxError blocca l'intero file prima di partire, e Python distingue sempre maiuscole e minuscole (Print non è print).",
      stampa=False),
    Q("Which of the following is NOT a valid variable name?", "_conto = 1\nconto2 = 2\n# 2conto = 3   ???\nConto = 4",
      ["_conto", "conto2", "2conto", "Conto"], 2,
      "Un nome non può iniziare con una cifra. _conto e Conto sono validi (e Conto è diverso da conto).", stampa=False),
    Q("The user enters 5. What is the expected output?", "x = input()\nprint(x * 2)", ["10", "55", "5 5", "Error"], 1,
      "input() restituisce sempre una stringa: \"5\" * 2 = \"55\". Serve int(input()) per avere un numero.", stampa=False),
    Q(OUT, 'print("a", "b", sep="", end="!")\nprint("c")', ["ab!c", "a b!c", "ab! c", "a b ! c"], 0,
      "sep=\"\" attacca i valori, end=\"!\" sostituisce il newline: il print dopo continua sulla stessa riga."),
    Q(OUT, "print(0o17 + 0b11)", ["18", "20", "1711", "14"], 0, "0o17 = 8 + 7 = 15, 0b11 = 3. Totale 18."),
    Q(OUT, "print(2 ** -1)", ["0.5", "-2", "0", "Error"], 0, "Un esponente negativo dà la frazione: 2 ** -1 = 1 / 2 = 0.5."),
    Q(OUT, "print(10 / 4 * 2, 10 // 4 * 2)", ["5.0 4", "5.0 5", "1.25 4", "5 4"], 0,
      "Si va da sinistra: 10 / 4 = 2.5, * 2 = 5.0. E 10 // 4 = 2, * 2 = 4."),
    Q(OUT, "print(-11 % 3)", ["1", "-2", "2", "-1"], 0,
      "In Python il resto ha il segno del divisore: -11 = 3 * (-4) + 1."),
    Q(OUT, 'print(3 * "ab" + "c")', ["abababc", "ababab c", "3abc", "abcabcabc"], 0,
      "Prima la moltiplicazione: \"ababab\", poi si attacca \"c\"."),
    Q(OUT, "x = 1\nx = x == 1\nprint(x)", ["True", "1", "False", "Error"], 0,
      "== ha precedenza più alta di =: si calcola x == 1 (True) e si mette in x."),
    Q(OUT, "print(1 < 2 < 3, 1 < 3 > 2 == 2)", ["True True", "True False", "False True", "Error"], 0,
      "I chained comparison valgono come and: (1 < 3) and (3 > 2) and (2 == 2)."),
    Q(OUT, "print(5 & 9, 5 | 9)", ["1 13", "14 1", "13 1", "1 14"], 0,
      "5 = 0101, 9 = 1001. AND tiene solo i bit comuni: 0001 = 1. OR li unisce: 1101 = 13."),
    Q(OUT, "print(int(2.99) + round(2.5) + round(3.5))", ["8", "9", "10", "7"], 0,
      "int(2.99) = 2 (tronca). round arrotonda a metà verso il pari: round(2.5) = 2, round(3.5) = 4."),
    Q(OUT, "print(None == 0, bool(\"\"), bool(\" \"))", ["False False True", "True False True", "False False False", "False True True"], 0,
      "None è diverso da 0. La stringa vuota è falsa, quella con uno spazio no."),
    Q(OUT, "i = 0\nwhile i < 5:\n    i += 2\nelse:\n    print(i)", ["6", "4", "5", "Nothing"], 0,
      "i passa da 0 a 2, 4, 6. Con 6 la condizione è falsa e il ciclo finisce senza break: parte l'else."),
    Q(OUT, 'for i in range(3):\n    for j in range(3):\n        if j == i:\n            break\n        print(j, end="")',
      ["001", "012", "0", "010"], 0, "break esce solo dal ciclo interno. i=0: niente; i=1: 0; i=2: 0 1."),
    Q(OUT, "l = [1, 2, 3, 4, 5]\nprint(l[-3:-1], l[::-2])", ["[3, 4] [5, 3, 1]", "[3, 4, 5] [5, 3, 1]", "[3, 4] [5, 4, 3]", "[2, 3] [5, 3, 1]"], 0,
      "-3:-1 va dal terzultimo al penultimo (escluso l'ultimo). ::-2 parte dalla fine saltando di 2."),
    Q(OUT, "l = [1, 2, 3]\nl.extend([4])\nl.append([5])\nprint(len(l))", ["5", "4", "6", "Error"], 0,
      "extend aggiunge gli elementi (il 4), append aggiunge la lista [5] come UN elemento: 5 in tutto."),
    Q(OUT, "a = [1, 2, 3]\nb = a\na = a + [4]\nprint(b)", ["[1, 2, 3]", "[1, 2, 3, 4]", "[4]", "None"], 0,
      "a + [4] crea una lista NUOVA e la assegna ad a. b punta ancora alla vecchia."),
    Q(OUT, "l = [5, 3, 8]\nl.sort()\nprint(l.index(8), l)", ["2 [3, 5, 8]", "2 [5, 3, 8]", "0 [3, 5, 8]", "None [3, 5, 8]"], 0,
      "Dopo sort la lista è [3, 5, 8] e l'8 è all'indice 2."),
    Q(OUT, "t = (1, [2, 3])\nt[1].append(4)\nprint(t)", ["(1, [2, 3, 4])", "TypeError", "(1, [2, 3])", "(1, [2, 3], 4)"], 0,
      "La tupla non cambia (contiene sempre la stessa lista), ma la lista dentro è mutable."),
    Q(OUT, 'd = {}\nd[1] = "a"\nd[True] = "b"\nprint(d)', ["{1: 'b'}", "{1: 'a', True: 'b'}", "{True: 'b'}", "Error"], 0,
      "True == 1, quindi per il dizionario sono la stessa chiave: il valore viene sovrascritto, la chiave resta 1."),
    Q(OUT, 'd = {"a": 1}\nfor k, v in d.items():\n    print(k * 2, v * 2)', ["aa 2", "a 2", "aa 11", "2 2"], 0,
      "k è la stringa \"a\" (ripetuta: \"aa\"), v è il numero 1 (raddoppiato: 2)."),
    Q(OUT, 'print(len({"a": 1, "b": 2, "a": 3}))', ["2", "3", "4", "Error"], 0,
      "Le chiavi sono uniche: la seconda \"a\" sovrascrive la prima. Restano 2 chiavi."),
    Q(OUT, 's = "Python"\nprint(repr(s[10:]), len(s[1:-1]))', ["'' 4", "IndexError", "'' 5", "'n' 4"], 0,
      "Uno slice fuori dai limiti dà la stringa vuota, senza errori. s[1:-1] è \"ytho\": 4 caratteri."),
    Q(OUT, 'print("abc" * 0 == "", "a" in "abc", "ac" in "abc")', ["True True False", "True True True", "False True False", "Error"], 0,
      "Una stringa per 0 è vuota. in cerca una sottostringa contigua: \"ac\" non c'è."),
    Q(OUT, 'print("-".join("abc"))', ["a-b-c", "-abc-", "abc", "a-b-c-"], 0,
      "join mette il separatore tra gli elementi di una sequenza: una stringa è una sequenza di caratteri."),
    Q(OUT, "def f(x, l=[]):\n    l.append(x)\n    return l\n\nf(1)\nprint(f(2))", ["[1, 2]", "[2]", "[1]", "Error"], 0,
      "Il valore di default viene creato UNA volta sola, quando si definisce la funzione: la lista è sempre la stessa."),
    Q(OUT, "def f(n):\n    if n <= 1:\n        return 1\n    return n + f(n - 1)\n\nprint(f(4))", ["10", "24", "4", "RecursionError"], 0,
      "f(4) = 4 + f(3) = 4 + 3 + f(2) = 4 + 3 + 2 + f(1) = 4 + 3 + 2 + 1 = 10."),
    Q(OUT, "def f(a, b):\n    return a - b\n\nprint(f(b=1, a=5))", ["4", "-4", "Error", "6"], 0,
      "Con i keyword argument l'ordine non conta: a = 5, b = 1."),
    Q(HAPPENS, "x = 5\n\ndef f():\n    print(x)\n    x = 3\n\nf()", ["5", "3", "UnboundLocalError", "NameError"], 2,
      "x viene assegnata dentro f, quindi è locale in TUTTA la funzione: il print la legge prima che abbia un valore."),
    Q(OUT, 'try:\n    print(1 / 0)\nexcept ArithmeticError:\n    print("A")\nexcept ZeroDivisionError:\n    print("Z")', ["A", "Z", "A Z", "ZeroDivisionError"], 0,
      "ZeroDivisionError è una subclass di ArithmeticError: il primo except la cattura."),
    Q(OUT, 'try:\n    int("x")\nexcept (TypeError, ValueError) as e:\n    print(type(e).__name__)', ["ValueError", "TypeError", "Exception", "x"], 0,
      "int(\"x\") solleva ValueError: il tipo giusto ma il valore non convertibile."),
]

# ------------------------------------------------------------------ PCAP
DOMANDE_PCAP = [
    Q(OUT, "import math\nprint(math.trunc(-3.7), math.floor(-3.7))", ["-3 -4", "-4 -3", "-3 -3", "-4 -4"], 0,
      "trunc taglia i decimali (verso zero), floor va verso il basso."),
    Q(HAPPENS, "from math import pi\nprint(math.pi)", ["3.141592653589793", "NameError", "ImportError", "AttributeError"], 1,
      "from math import pi definisce solo pi, non il nome math."),
    Q("Which import statement is NOT valid? (giochi is a package containing the module carte.py, which defines the function mescola)",
      "# giochi/\n#     __init__.py\n#     carte.py    -> def mescola(): ...",
      ["import giochi.carte", "from giochi import carte", "from giochi.carte import mescola", "import giochi.carte.mescola"], 3,
      "Con import ... si possono importare solo moduli e pacchetti, non funzioni: per quelle serve from ... import.", stampa=False),
    Q("What does the __pycache__ directory contain?", "import mio_modulo   # dopo, compare __pycache__/",
      ["I moduli compilati in bytecode (.pyc)", "I pacchetti scaricati da pip", "Le variabili globali salvate", "I log degli errori"], 0,
      "Python salva lì la versione compilata dei moduli importati, per caricarli più in fretta la volta dopo.", stampa=False),
    Q("Which function of the platform module returns the name of the operating system (e.g. 'Linux')?", "import platform\nprint(platform.???())",
      ["platform.system()", "platform.machine()", "platform.processor()", "platform.python_version()"], 0,
      "system() dà 'Linux', 'Windows' o 'Darwin'; machine() l'architettura (es. 'x86_64'); python_version() la versione di Python.", stampa=False),
    Q(OUT, 'import math\nprint("sqrt" in dir(math))', ["True", "False", "None", "Error"], 0, "dir(modulo) elenca i nomi definiti nel modulo, e sqrt c'è."),
    Q(OUT, "import random\nx = random.randint(1, 3)\nprint(x in [1, 2, 3])", ["True", "False", "It is random", "Error"], 0,
      "randint include entrambi gli estremi: il risultato è sempre 1, 2 o 3."),
    Q(OUT, 'print(chr(ord("a") + 2).upper())', ["C", "c", "99", "B"], 0, "ord(\"a\") + 2 è il codice di \"c\"; upper() la fa diventare \"C\"."),
    Q(OUT, 'print("abc" < "abd", "B" > "a")', ["True False", "True True", "False False", "False True"], 0,
      "\"c\" < \"d\". Le maiuscole hanno codici più bassi delle minuscole: \"B\" (66) < \"a\" (97)."),
    Q(OUT, 'print(sorted("bca"), "".join(sorted("bca")))', ["['a', 'b', 'c'] abc", "abc abc", "['abc'] abc", "Error"], 0,
      "sorted restituisce sempre una lista, anche partendo da una stringa. join la ricuce."),
    Q(OUT, 'print("Hello".center(9, "*"))', ["**Hello**", "*Hello***", "Hello****", "****Hello"], 0,
      "center allarga a 9 caratteri mettendo il riempimento metà a sinistra e metà a destra."),
    Q(OUT, 'print("a-b-c".split("-", 1))', ["['a', 'b-c']", "['a', 'b', 'c']", "['a-b', 'c']", "['a']"], 0,
      "Il secondo argomento è il numero massimo di tagli: 1 solo."),
    Q(OUT, 'print("ciao".capitalize(), "CIAO".swapcase())', ["Ciao ciao", "CIAO ciao", "Ciao Ciao", "ciao CIAO"], 0,
      "capitalize mette maiuscola solo la prima lettera; swapcase inverte maiuscole e minuscole."),
    Q(OUT, 's = "abc"\nprint(s.index("c"), "x" in s, s.endswith("bc"))', ["2 False True", "3 False True", "2 True True", "2 False False"], 0,
      "\"c\" è all'indice 2, \"x\" non c'è, e \"abc\" finisce con \"bc\"."),
    Q(OUT, 'print("1,2,3".replace(",", "", 1))', ["12,3", "123", "1,23", "1 2,3"], 0, "Il terzo argomento limita le sostituzioni a 1: solo la prima virgola."),
    Q(OUT, "class A:\n    x = []\n\n    def add(self, v):\n        self.x.append(v)\n\na, b = A(), A()\na.add(1)\nb.add(2)\nprint(a.x)",
      ["[1, 2]", "[1]", "[2]", "[]"], 0,
      "x è una variabile di CLASSE: la lista è condivisa tra tutte le istanze (append la modifica, non la riassegna)."),
    Q(HAPPENS, "class A:\n    def __init__(self):\n        self.__p = 1\n\na = A()\nprint(a.__p)", ["1", "AttributeError", "None", "NameError"], 1,
      "__p viene rinominato in _A__p (name mangling): a.__p non esiste."),
    Q(OUT, "class A:\n    pass\n\nclass B(A):\n    pass\n\nprint(isinstance(B(), A), issubclass(A, B), issubclass(A, A))",
      ["True False True", "True False False", "False False True", "True True True"], 0,
      "Un B è anche un A. A non discende da B. Ogni classe è subclass di se stessa."),
    Q(OUT, 'class A:\n    def __str__(self):\n        return "io sono A"\n\nprint(A())', ["io sono A", "<__main__.A object>", "A", "None"], 0,
      "print chiama str(), che usa __str__."),
    Q(OUT, 'class A:\n    def f(self):\n        return "A"\n\nclass B(A):\n    def f(self):\n        return super().f() + "B"\n\nprint(B().f())',
      ["AB", "BA", "B", "A"], 0, "super().f() chiama la versione di A (\"A\"), poi B aggiunge \"B\"."),
    Q(OUT, "class A:\n    pass\n\nclass B(A):\n    pass\n\nclass C(B):\n    pass\n\nprint([k.__name__ for k in C.__mro__])",
      ["['C', 'B', 'A', 'object']", "['C', 'B', 'A']", "['A', 'B', 'C']", "['object', 'A', 'B', 'C']"], 0,
      "La MRO parte dalla classe stessa e risale fino a object."),
    Q(OUT, "class C:\n    def __init__(self, v):\n        self.v = v\n\n    def __eq__(self, o):\n        return self.v == o.v\n\nprint(C(1) == C(1), C(1) is C(1))",
      ["True False", "True True", "False False", "False True"], 0, "__eq__ confronta i valori; is guarda se è lo stesso oggetto, e sono due oggetti diversi."),
    Q(OUT, "class P:\n    def __init__(self):\n        self.a = 1\n\np = P()\np.b = 2\nprint(len(p.__dict__), P.__name__)", ["2 P", "1 P", "2 p", "1 __main__"], 0,
      "Le variabili d'istanza si possono aggiungere anche dopo: __dict__ ne ha 2."),
    Q(OUT, 'class A:\n    x = 1\n\nprint(hasattr(A, "x"), hasattr(A(), "y"))', ["True False", "True True", "False False", "AttributeError"], 0,
      "hasattr non solleva errori: dice solo se l'attributo esiste."),
    Q(OUT, 'class A:\n    def __init__(self):\n        print("A", end="")\n\nclass B(A):\n    def __init__(self):\n        print("B", end="")\n\nB()',
      ["B", "AB", "BA", "A"], 0, "B ha il suo __init__ e non chiama super(): quello di A non parte."),
    Q(OUT, 'class A:\n    x = "A"\n\nclass B:\n    x = "B"\n\nclass C(A, B):\n    pass\n\nprint(C.x)', ["A", "B", "TypeError", "AB"], 0,
      "Con la multiple inheritance si cerca nelle superclass da sinistra a destra: A viene prima."),
    Q(OUT, "class E(Exception):\n    pass\n\ntry:\n    raise E\nexcept E as e:\n    print(isinstance(e, Exception), e.args)",
      ["True ()", "True None", "False ()", "True []"], 0, "E è una subclass di Exception; sollevata senza argomenti, args è la tupla vuota."),
    Q(OUT, 'try:\n    x = [1, 2][2]\nexcept IndexError:\n    print("I", end="")\nelse:\n    print("E", end="")\nfinally:\n    print("F", end="")',
      ["IF", "IEF", "EF", "I"], 0, "L'indice 2 non esiste: except (I), niente else, finally sempre (F)."),
    Q(HAPPENS, 'x = 0\nassert x, "zero!"\nprint("ok")', ["ok", "AssertionError", "zero!", "ValueError"], 1,
      "0 è falso: assert solleva AssertionError e il print non viene raggiunto."),
    Q(OUT, 'try:\n    raise Exception("x")\nexcept BaseException:\n    print("Base")', ["Base", "x", "Exception", "Nothing"], 0,
      "BaseException è la superclass di tutte: cattura anche Exception."),
    Q(OUT, 'e = ValueError("uno", "due")\nprint(len(e.args), e.args[1])', ["2 due", "1 uno due", "2 uno", "Error"], 0,
      "Un'eccezione è un oggetto normale: gli argomenti finiscono nella tupla args."),
    Q(OUT, "print(list(map(lambda x, y: x + y, [1, 2], [10, 20])))", ["[11, 22]", "[1, 2, 10, 20]", "[33]", "Error"], 0,
      "Con due sequenze, map passa alla funzione un elemento di ognuna, a coppie."),
    Q(OUT, "def esterna():\n    x = 1\n\n    def interna():\n        return x + 1\n    return interna\n\nprint(esterna()())", ["2", "1", "NameError", "<function>"], 0,
      "esterna() restituisce interna, che ricorda x = 1 (closure). Poi () la chiama: 2."),
    Q(OUT, "g = (x * 2 for x in range(3))\nprint(type(g).__name__, sum(g), sum(g))", ["generator 6 0", "generator 6 6", "list 6 6", "tuple 6 6"], 0,
      "Le parentesi tonde creano un generator, che si consuma la prima volta: la seconda somma è 0."),
    Q(OUT, 'print([c for c in "ciao" if c not in "aeiou"])', ["['c']", "['i', 'a', 'o']", "c", "['c', 'i']"], 0, "Restano solo le consonanti: c."),
    Q(OUT, 'print(list(filter(None, [0, 1, "", "a", None])))', ["[1, 'a']", "[0, '', None]", "[]", "Error"], 0,
      "Con None come funzione, filter tiene gli elementi \"veri\": 0, \"\" e None sono falsi."),
    Q(OUT, "print({x: x % 2 == 0 for x in range(3)})", ["{0: True, 1: False, 2: True}", "{0: 0, 1: 1, 2: 0}", "[True, False, True]", "{True, False}"], 0,
      "Una dict comprehension: chiave x, valore \"x è pari?\"."),
    Q(OUT, "def gen():\n    for i in range(3):\n        yield i * i\n\nprint(list(gen()))", ["[0, 1, 4]", "[0, 1, 2]", "[1, 4, 9]", "<generator>"], 0,
      "Il generator produce i quadrati di 0, 1, 2."),
    Q(OUT, 'with open("t.txt", "w") as f:\n    f.write("ab")\nwith open("t.txt", "a") as f:\n    f.write("cd")\nwith open("t.txt") as f:\n    print(f.read())',
      ["abcd", "cd", "ab", "ab cd"], 0, "\"w\" crea il file con ab, \"a\" aggiunge cd in fondo."),
    Q(OUT, 'f = open("x.txt", "w")\nprint(f.closed, end=" ")\nf.close()\nprint(f.closed)', ["False True", "True True", "False False", "True False"], 0,
      "closed è False finché non chiami close()."),
    Q("Which open mode should be used to read an image file?", 'with open("foto.png", "??") as f:\n    dati = f.read()', ['"rb"', '"r"', '"wb"', '"rt"'], 0,
      "Un'immagine non è testo: si apre in lettura binaria, \"rb\". f.read() restituisce allora dei bytes.", stampa=False),
    Q("Where should a program write its error messages?", "import sys\nprint(\"qualcosa è andato storto\", file=???)",
      ["sys.stderr", "sys.stdin", "sys.stdout", "sys.path"], 0,
      "sys.stderr è il canale degli errori: resta visibile anche se l'output normale viene rediretto in un file.", stampa=False),
    Q(OUT, 'b = bytearray(b"abc")\nb[0] = 65\nprint(b.decode())', ["Abc", "65bc", "abc", "TypeError"], 0,
      "Il bytearray è modificabile: il byte 65 è la lettera \"A\"."),
]

_INTRO = """
# {titolo}

{descrizione}

- **{n} domande**, **{minuti} minuti**
- Per superarlo: almeno il **70%** di risposte giuste
- Domande e risposte sono **mescolate** a ogni tentativo
- Come all'esame vero, le domande di PCEP e PCAP sono **in inglese** (le spiegazioni no)
- Dopo ogni risposta vedi la spiegazione
- Stelle: 3 dal 95%, 2 dall'85%, 1 dal 70%

> **Salta qui:** puoi tentare l'esame anche senza aver finito la sezione.
> Se lo superi, tutti i livelli della sezione si sbloccano.
"""


def _esame(id_, nome, colore, arte, titolo, descrizione, domande, minuti, xp):
    return {
        "id": id_, "esame": True, "nome": nome, "colore": colore, "arte": arte,
        "livelli": [{
            "id": id_, "tipo": "esame", "titolo": titolo, "xp": xp, "minuti": minuti, "soglia": 0.7,
            "domande": domande,
            "lezione": _INTRO.format(titolo=titolo, descrizione=descrizione, n=len(domande), minuti=minuti),
        }],
    }


CHECKPOINT = _esame(
    "E1", "Checkpoint: le basi", "#50fa7b", r"""
        _______
       |  ___  |
       | | ✓ | |
       | |___| |
       |_______|""",
    "Checkpoint delle basi",
    "Un ripasso di tutto quello che hai visto finora: print, variabili, tipi, if e cicli.",
    DOMANDE_BASI, 15, 300)

PCEP = _esame(
    "E2", "Esame simulato PCEP", "#8be9fd", r"""
     ___________
    '._==_==_=_.'
    .-\:  PCEP /-.
   | (|:.     |) |
    '-|:.     |-'
      \::.    /
       '::. .'""",
    "Simulazione esame PCEP-30-02",
    "Come il vero esame **PCEP** (Certified Entry-Level Python Programmer) del Python Institute: "
    "basi del linguaggio, tipi e operatori, controllo del flusso, collezioni, funzioni ed eccezioni.",
    DOMANDE_PCEP, 40, 600)

PCAP = _esame(
    "E3", "Esame simulato PCAP", "#bd93f9", r"""
     ___________
    '._==_==_=_.'
    .-\:  PCAP /-.
   | (|:.     |) |
    '-|:.     |-'
      \::.    /
       '::. .'""",
    "Simulazione esame PCAP-31-03",
    "Come il vero esame **PCAP** (Certified Associate Python Programmer): moduli e pacchetti, "
    "stringhe, programmazione a oggetti, eccezioni avanzate, programmazione funzionale e file.",
    DOMANDE_PCAP, 65, 900)
