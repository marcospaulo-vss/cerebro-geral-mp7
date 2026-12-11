"""Livros da Bíblia (pt/en), nomes, abreviações e número de capítulos. Usado por indexar.py e buscar.py."""
import re, unicodedata

# (ordem, nome pt, slug, capítulos, variantes pt e en)
LIVROS = [
 (1, "Gênesis", "genesis", 50, "gn gen genesis gênesis"),
 (2, "Êxodo", "exodo", 40, "ex exo exodo êxodo exodus"),
 (3, "Levítico", "levitico", 27, "lv lev levitico levítico leviticus"),
 (4, "Números", "numeros", 36, "nm num numeros números numbers"),
 (5, "Deuteronômio", "deuteronomio", 34, "dt deut deuteronomio deuteronômio deuteronomy"),
 (6, "Josué", "josue", 24, "js jos josue josué joshua"),
 (7, "Juízes", "juizes", 21, "jz juizes juízes judges"),
 (8, "Rute", "rute", 4, "rt rute ruth"),
 (9, "1 Samuel", "1-samuel", 31, "1sm 1samuel 1sam"),
 (10, "2 Samuel", "2-samuel", 24, "2sm 2samuel 2sam"),
 (11, "1 Reis", "1-reis", 22, "1rs 1reis 1kings"),
 (12, "2 Reis", "2-reis", 25, "2rs 2reis 2kings"),
 (13, "1 Crônicas", "1-cronicas", 29, "1cr 1cronicas 1crônicas 1chronicles 1cronicas"),
 (14, "2 Crônicas", "2-cronicas", 36, "2cr 2cronicas 2crônicas 2chronicles"),
 (15, "Esdras", "esdras", 10, "ed esdras ezra"),
 (16, "Neemias", "neemias", 13, "ne neemias nehemiah"),
 (17, "Ester", "ester", 10, "et ester esther"),
 (18, "Jó", "jo", 42, "jó job"),
 (19, "Salmos", "salmos", 150, "sl salmo salmos psalm psalms ps"),
 (20, "Provérbios", "proverbios", 31, "pv prov proverbios provérbios proverbs"),
 (21, "Eclesiastes", "eclesiastes", 12, "ec ecl eclesiastes ecclesiastes"),
 (22, "Cantares", "cantares", 8, "ct cantares cânticos canticos"),
 (23, "Isaías", "isaias", 66, "is isaias isaías isaiah"),
 (24, "Jeremias", "jeremias", 52, "jr jer jeremias jeremiah"),
 (25, "Lamentações", "lamentacoes", 5, "lm lam lamentacoes lamentações lamentations"),
 (26, "Ezequiel", "ezequiel", 48, "ez ezequiel ezekiel"),
 (27, "Daniel", "daniel", 12, "dn dan daniel"),
 (28, "Oseias", "oseias", 14, "os oseias oséias hosea"),
 (29, "Joel", "joel", 3, "jl joel"),
 (30, "Amós", "amos", 9, "am amos amós"),
 (31, "Obadias", "obadias", 1, "ob obadias obadiah"),
 (32, "Jonas", "jonas", 4, "jn jonas jonah"),
 (33, "Miqueias", "miqueias", 7, "mq miqueias miquéias micah"),
 (34, "Naum", "naum", 3, "na naum nahum"),
 (35, "Habacuque", "habacuque", 3, "hc habacuque habakkuk"),
 (36, "Sofonias", "sofonias", 3, "sf sofonias zephaniah"),
 (37, "Ageu", "ageu", 2, "ag ageu haggai"),
 (38, "Zacarias", "zacarias", 14, "zc zacarias zechariah"),
 (39, "Malaquias", "malaquias", 4, "ml malaquias malachi"),
 (40, "Mateus", "mateus", 28, "mt mateus matthew mat"),
 (41, "Marcos", "marcos", 16, "mc marcos mark"),
 (42, "Lucas", "lucas", 24, "lc lucas luke"),
 (43, "João", "joao", 21, "joão joao john"),
 (44, "Atos", "atos", 28, "at atos acts"),
 (45, "Romanos", "romanos", 16, "rm rom romanos romans"),
 (46, "1 Coríntios", "1-corintios", 16, "1co 1cor 1corintios 1coríntios 1corinthians"),
 (47, "2 Coríntios", "2-corintios", 13, "2co 2cor 2corintios 2coríntios 2corinthians"),
 (48, "Gálatas", "galatas", 6, "gl gal galatas gálatas galatians"),
 (49, "Efésios", "efesios", 6, "ef efe efesios efésios ephesians eph"),
 (50, "Filipenses", "filipenses", 4, "fp fl filipenses philippians phil"),
 (51, "Colossenses", "colossenses", 4, "cl col colossenses colossians"),
 (52, "1 Tessalonicenses", "1-tessalonicenses", 5, "1ts 1tessalonicenses 1thessalonians"),
 (53, "2 Tessalonicenses", "2-tessalonicenses", 3, "2ts 2tessalonicenses 2thessalonians"),
 (54, "1 Timóteo", "1-timoteo", 6, "1tm 1timoteo 1timóteo 1timothy"),
 (55, "2 Timóteo", "2-timoteo", 4, "2tm 2timoteo 2timóteo 2timothy"),
 (56, "Tito", "tito", 3, "tt tito titus"),
 (57, "Filemom", "filemom", 1, "fm filemom philemon"),
 (58, "Hebreus", "hebreus", 13, "hb heb hebreus hebrews"),
 (59, "Tiago", "tiago", 5, "tg tiago james"),
 (60, "1 Pedro", "1-pedro", 5, "1pe 1pd 1pedro 1peter"),
 (61, "2 Pedro", "2-pedro", 3, "2pe 2pd 2pedro 2peter"),
 (62, "1 João", "1-joao", 5, "1jo 1joão 1joao 1john"),
 (63, "2 João", "2-joao", 1, "2jo 2joão 2joao 2john"),
 (64, "3 João", "3-joao", 1, "3jo 3joão 3joao 3john"),
 (65, "Judas", "judas", 1, "jd judas jude"),
 (66, "Apocalipse", "apocalipse", 22, "ap apocalipse revelation apoc"),
]

ORDINAIS = {"primeira": "1", "primeiro": "1", "first": "1", "i": "1", "segunda": "2", "segundo": "2",
            "second": "2", "ii": "2", "terceira": "3", "terceiro": "3", "third": "3", "iii": "3"}


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


# variante (sem acento, sem espaço) -> ordem
VARIANTE = {}
for o, nome, slug, caps, var in LIVROS:
    for v in var.split() + [nome]:
        VARIANTE[sem_acento(v).replace(" ", "")] = o
POR_ORDEM = {o: (nome, slug, caps) for o, nome, slug, caps, _ in LIVROS}

# Abreviações de 2 letras só valem seguidas de capítulo e versículo (evita "is", "am", "at"... em texto corrido).
CURTAS = {v for v in VARIANTE if len(v) <= 3 and not v[0].isdigit()} - {"jo"}

_nomes = sorted({sem_acento(v).lstrip("123 ") for _, nome, _, _, var in LIVROS for v in var.split() + [nome]} - {""}, key=len, reverse=True)
_alt = "|".join(re.escape(n).replace(r"\ ", r"\s?") for n in _nomes if not n[0].isdigit())
# prefixo numérico: "1", "1º", "I", "primeira"...
_pref = r"(?:(?P<num>[123])\s?[ºª°]?\s?|(?P<rom>iii|ii|i)\s|(?P<ord>primeira|primeiro|segunda|segundo|terceira|terceiro|first|second|third)\s)?"
REF = re.compile(
    r"\b" + _pref + r"(?P<livro>" + _alt + r")\.?\s{0,2}(?:cap[ií]tulo|chapter|cap\.?)?\s{0,2}(?P<cap>\d{1,3})"
    r"(?:\s?(?:[:.,]|\s(?:verso|versos|vers[ií]culo|vers[ií]culos|verse|verses|v\.?)\s?)\s?(?P<v1>\d{1,3})(?:\s?(?:-|a|to|e|and|,)\s?(?P<v2>\d{1,3}))?)?",
    re.I)


def achar(texto, so_com_versiculo_curta=True):
    """Devolve [(ordem, cap, v1, v2, início, fim)] das referências válidas no texto."""
    out = []
    t = sem_acento(texto)
    for m in REF.finditer(t):
        livro = m.group("livro").replace(" ", "")
        num = m.group("num") or ORDINAIS.get(m.group("rom") or m.group("ord") or "", "")
        chave = (num + livro) if num else livro
        o = VARIANTE.get(chave)
        if o is None and num:  # "1 João" escrito só "João" com número solto antes
            continue
        if o is None:
            continue
        if not num and livro in CURTAS and so_com_versiculo_curta and not m.group("v1"):
            continue
        cap = int(m.group("cap"))
        caps = POR_ORDEM[o][2]
        if not 1 <= cap <= caps:
            continue
        v1 = int(m.group("v1")) if m.group("v1") else None
        v2 = int(m.group("v2")) if m.group("v2") else None
        out.append((o, cap, v1, v2, m.start(), m.end()))
    return out


def parse_ref(s):
    """'Rm 8.28', 'Romanos 8', 'Salmo 23' -> (ordem, cap, v1, v2) ou None."""
    r = achar(s, so_com_versiculo_curta=False)
    return r[0][:4] if r else None
