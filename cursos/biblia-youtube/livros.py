"""Cânon e reconhecimento do livro/capítulo no título do vídeo (pt, en, es)."""
import re, unicodedata

# (ordem, slug, nome pt, capítulos, nomes alternativos em minúsculo e sem acento)
LIVROS = [
 ("genesis","Gênesis",50,"genesis gen"),("exodo","Êxodo",40,"exodo exodus"),("levitico","Levítico",27,"levitico leviticos leviticus"),
 ("numeros","Números",36,"numeros numbers"),("deuteronomio","Deuteronômio",34,"deuteronomio deuteronomy"),("josue","Josué",24,"josue joshua"),
 ("juizes","Juízes",21,"juizes judges jueces"),("rute","Rute",4,"rute ruth rut"),("1-samuel","1 Samuel",31,"1 samuel"),("2-samuel","2 Samuel",24,"2 samuel"),
 ("1-reis","1 Reis",22,"1 reis 1 kings 1 reyes"),("2-reis","2 Reis",25,"2 reis 2 kings 2 reyes"),("1-cronicas","1 Crônicas",29,"1 cronicas 1 chronicles"),
 ("2-cronicas","2 Crônicas",36,"2 cronicas 2 chronicles"),("esdras","Esdras",10,"esdras ezra"),("neemias","Neemias",13,"neemias nehemiah nehemias"),
 ("tobias","Tobias",14,"tobias"),("judite","Judite",16,"judite"),("ester","Ester",10,"ester esther"),("1-macabeus","1 Macabeus",16,"1 macabeus"),("2-macabeus","2 Macabeus",15,"2 macabeus"),
 ("jo","Jó",42,"jo job"),("salmos","Salmos",150,"salmos salmo psalms psalm"),("proverbios","Provérbios",31,"proverbios proverbs"),
 ("eclesiastes","Eclesiastes",12,"eclesiastes eclesiaste ecclesiastes"),("cantares","Cânticos",8,"canticos dos canticos cantico dos canticos canticos cantares cantar de los cantares song of solomon song of songs"),
 ("sabedoria","Sabedoria",19,"sabedoria"),("eclesiastico","Eclesiástico",51,"eclesiastico"),
 ("isaias","Isaías",66,"isaias isaiah"),("jeremias","Jeremias",52,"jeremias jeremiah"),("lamentacoes","Lamentações",5,"lamentacoes lamentations lamentaciones"),("baruc","Baruc",6,"baruc"),
 ("ezequiel","Ezequiel",48,"ezequiel ezekiel"),("daniel","Daniel",12,"daniel"),("oseias","Oseias",14,"oseias hosea oseas"),("joel","Joel",3,"joel"),
 ("amos","Amós",9,"amos"),("obadias","Obadias",1,"obadias abdias obadiah"),("jonas","Jonas",4,"jonas jonah"),("miqueias","Miqueias",7,"miqueias micah miqueas"),
 ("naum","Naum",3,"naum nahum"),("habacuque","Habacuque",3,"habacuque habakkuk habacuc"),("sofonias","Sofonias",3,"sofonias zephaniah"),("ageu","Ageu",2,"ageu haggai hageo"),
 ("zacarias","Zacarias",14,"zacarias zechariah"),("malaquias","Malaquias",4,"malaquias malachi"),
 ("mateus","Mateus",28,"mateus matthew mateo"),("marcos","Marcos",16,"marcos mark"),("lucas","Lucas",24,"lucas luke"),("joao","João",21,"joao john juan"),
 ("atos","Atos",28,"atos acts hechos"),("romanos","Romanos",16,"romanos romans"),("1-corintios","1 Coríntios",16,"1 corintios 1 corinthians"),("2-corintios","2 Coríntios",13,"2 corintios 2 corinthians"),
 ("galatas","Gálatas",6,"galatas galatians"),("efesios","Efésios",6,"efesios ephesians"),("filipenses","Filipenses",4,"filipenses philippians"),("colossenses","Colossenses",4,"colossenses colossians colosenses"),
 ("1-tessalonicenses","1 Tessalonicenses",5,"1 tessalonicenses 1 thessalonians 1 tesalonicenses"),("2-tessalonicenses","2 Tessalonicenses",3,"2 tessalonicenses 2 thessalonians 2 tesalonicenses"),
 ("1-timoteo","1 Timóteo",6,"1 timoteo 1 timothy"),("2-timoteo","2 Timóteo",4,"2 timoteo 2 timothy"),("tito","Tito",3,"tito titus"),("filemom","Filemom",1,"filemom filemon philemon"),
 ("hebreus","Hebreus",13,"hebreus hebrews hebreos"),("tiago","Tiago",5,"tiago james santiago"),("1-pedro","1 Pedro",5,"1 pedro 1 peter"),("2-pedro","2 Pedro",3,"2 pedro 2 peter"),
 ("1-joao","1 João",5,"1 joao 1 john 1 juan"),("2-joao","2 João",1,"2 joao 2 john 2 juan"),("3-joao","3 João",1,"3 joao 3 john 3 juan"),("judas","Judas",1,"judas jude"),
 ("apocalipse","Apocalipse",22,"apocalipse revelation apocalipsis"),
]
DEUTERO = {"tobias","judite","1-macabeus","2-macabeus","sabedoria","eclesiastico","baruc"}
ORDEM = {l[0]: i + 1 for i, l in enumerate(LIVROS)}
INFO = {l[0]: l for l in LIVROS}

_ORD = {"1":"1","1o":"1","1a":"1","i":"1","primeiro":"1","primeira":"1","primer":"1","primera":"1","first":"1",
        "2":"2","2o":"2","2a":"2","ii":"2","segundo":"2","segunda":"2","second":"2",
        "3":"3","3o":"3","3a":"3","iii":"3","terceiro":"3","terceira":"3","tercera":"3","third":"3"}
_ALVO = "samuel|reis|reyes|kings|cronicas|chronicles|corintios|corinthians|tessalonicenses|thessalonians|tesalonicenses|timoteo|timothy|pedro|peter|joao|john|juan|macabeus"
_ORD_RX = re.compile(r"\b(" + "|".join(sorted(_ORD, key=len, reverse=True)) + r")\s*"
                     r"(?:(?:livro|libro|carta|epistola|book|letter|epistle|de|dos|das|do|da|del|a|aos|ao|of|the|to|sao|san|sagrado)\s+)*(?=(?:" + _ALVO + r")\b)")

def norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    t = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", t)).strip()
    t = re.sub(r"\b([123])[ao]?(?=(?:" + _ALVO + r")\b)", r"\1 ", t)
    t = re.sub(r"\b([123])(?=[a-z])", r"\1 ", t)
    t = re.sub(r"\b([123]) ([oa]) ", r"\1\2 ", t)
    t = _ORD_RX.sub(lambda m: _ORD[m.group(1)] + " ", t)
    return t

_NOMES = []
for s, _, _, alt in LIVROS:
    # nomes alternativos separados por espaço: reagrupa "1 samuel" e expressões longas
    partes, i, toks = [], 0, alt.split()
    while i < len(toks):
        if toks[i] in "123" and i + 1 < len(toks):
            partes.append(toks[i] + " " + toks[i + 1]); i += 2
        else:
            partes.append(toks[i]); i += 1
    if s == "cantares":
        partes = ["canticos dos canticos", "cantico dos canticos", "cantar de los cantares", "song of solomon", "song of songs", "canticos", "cantares"]
    for p in partes:
        _NOMES.append((p, s))
_NOMES.sort(key=lambda x: -len(x[0]))
_RX = re.compile(r"\b(" + "|".join(re.escape(n) for n, _ in _NOMES) + r")\b(?:\s+(\d{1,3})(?![a-z0-9]|\s+(?:a|ao|o)\s+(?:\d|carta)|\s+carta|\s+ao?\b))?")
_MAPA = dict(_NOMES)

def achar(titulo):
    """Devolve (slug, capítulo ou None) pelo primeiro livro citado no título, ou (None, None)."""
    m = _RX.search(norm(titulo))
    if not m:
        return None, None
    s = _MAPA[m.group(1)]
    cap = int(m.group(2)) if m.group(2) else None
    if cap is not None and not 1 <= cap <= INFO[s][2]:
        cap = None
    return s, cap
