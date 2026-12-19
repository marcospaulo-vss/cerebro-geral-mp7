#!/usr/bin/env python3
"""Revisão semanal do ditado: correções prováveis para aprovar e os números da semana.

Uso: revisar.py [dicionario.txt] [--dias 7] [--ate AAAA-MM-DD] [--saida arquivo.md]
Lê ~/Documents/ditado-historico/AAAA-MM-DD.md e grava revisao.md na mesma pasta, fora do repositório.
Imprime só o número de correções sugeridas, que o ditado.lua usa no aviso.

Tudo roda no Mac: sem rede e sem modelo. Nunca escreve trecho de ditado nem nome que não esteja no dicionário.
Para uma sugestão não voltar: uma palavra por linha em ~/Documents/ditado-historico/revisao-ignorar.txt
"""
import argparse, collections, ctypes, datetime as dt, difflib, functools, os, re, unicodedata
from teste_regras import NO_AR, Regras, ler, testar

PASTA = os.path.expanduser("~/Documents/ditado-historico/")
MAX_SUGESTOES = 15

# Termos de trabalho que valem como alvo mesmo fora do dicionário
TERMOS = """Claude Infobip ActiveCampaign SendFlow Switchy Unnichat ManyChat Hammerspoon WhatsApp Instagram YouTube
Telegram ClickUp Slack GitHub Obsidian Supabase Hostinger Builderall Artlist Canva Wispr Whisper webhook template
mensageria checklist dashboard""".split()
# Palavras que existem, mas aqui quase sempre são erro do motor: o corretor não as acusa.
# "inicio" = só conta quando abre o ditado, porque no meio pode ser uma pessoa.
SUSPEITAS = {"switch": ("Switchy", ""), "claudio": ("Claude", "inicio"), "cláudio": ("Claude", "inicio"),
             "cloud": ("Claude", "inicio"), "mensageira": ("mensageria", "")}
# Ruído conhecido: certo do jeito que está
RUIDO = set("""check bora etc back front end live lives poxa cadê clique cliques gif gifs mapeado agendado agende pitch
lead leads link links webinário webinar online offline feedback briefing copy copies post posts stories reels feed
story layout login mouse hosting checkout backend frontend app apps chat chats bot bots prompt prompts print prints zap beleza tá né pra pro pras pros
cara aí daí ok okay opa uai vixe eita show top tipo blz upsell downsell order bump deploy commit branch merge push pull
token tokens default update job jobs script scripts card cards grid zoom meet drive sheets docs""".split())
LIGACAO = set("a o as os de do da dos das no na nos nas e em para pra por com que".split())
NOMES = set("""ana arthur artur bruno carlos caio clara daniel deborah debora diego eduardo elaine erico fabio felipe
fernanda fernando gabriel gustavo helena hugo igor isa isabela joao jose julia juliana larissa leandro leonardo lucas
luiz luis marcela marcelo marcia marcio marco marcos maria mariana marina matheus mateus miguel natalia patricia paula
paulo pedro rafael ramon renata ricardo roberta roberto rodrigo sandra sergio silva souza santos thiago tiago vanessa
victor vitor vinicius alessandro jessica marquinho""".split())


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))


@functools.lru_cache(None)
def som(s):
    """Forma aproximada do som em português, sem espaço nem hífen."""
    s = re.sub(r"[^a-z0-9]", "", sem_acento(s))
    for a, b in (("ph", "f"), ("sh", "x"), ("ch", "x"), ("qu", "k"), ("ce", "se"), ("ci", "si"), ("ee", "i"),
                 ("oo", "u"), ("c", "k"), ("q", "k"), ("y", "i"), ("w", "u"), ("z", "s")):
        s = s.replace(a, b)
    return re.sub(r"(.)\1+", r"\1", s)


def parecido(a, b):
    r = lambda x, y: difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()
    return max(r(re.sub(r"[\W_]", "", sem_acento(a)), re.sub(r"[\W_]", "", sem_acento(b))), r(som(a), som(b)))


def nucleo(certo):
    """Nome dentro do lado certo de uma troca: "no Switchy" conta como Switchy. Frase comum devolve ""."""
    ps = certo.split()
    while ps and ps[0].lower() in LIGACAO:
        ps.pop(0)
    nomes = len(ps) in (1, 2) and all(p[0].isupper() or not p.islower() for p in ps)
    return " ".join(ps) if nomes and re.fullmatch(r"[\w -]+", " ".join(ps)) else ""


def corretor():
    """Corretor pt-BR do próprio macOS, pelo ctypes. Devolve None se não der para usar."""
    try:
        o = ctypes.CDLL("/usr/lib/libobjc.A.dylib")
        ctypes.CDLL("/System/Library/Frameworks/AppKit.framework/AppKit")
        P = ctypes.c_void_p
        for f in (o.objc_getClass, o.sel_registerName):
            f.restype, f.argtypes = P, [ctypes.c_char_p]

        class Faixa(ctypes.Structure):
            _fields_ = [("inicio", ctypes.c_ulong), ("tamanho", ctypes.c_ulong)]

        def msg(alvo, sel, *a, volta=P, tipos=()):
            return ctypes.CFUNCTYPE(volta, P, P, *tipos)(("objc_msgSend", o))(alvo, o.sel_registerName(sel), *a)

        msg(o.objc_getClass(b"NSAutoreleasePool"), b"new")
        texto = lambda s: msg(o.objc_getClass(b"NSString"), b"stringWithUTF8String:", s.encode(), tipos=(ctypes.c_char_p,))
        c = msg(o.objc_getClass(b"NSSpellChecker"), b"sharedSpellChecker")
        msg(c, b"setAutomaticallyIdentifiesLanguages:", False, volta=None, tipos=(ctypes.c_bool,))
        if not any(msg(c, b"setLanguage:", texto(l), volta=ctypes.c_bool, tipos=(P,)) for l in ("pt_BR", "pt")):
            return None
        memo = {}

        def conhece(p):
            if p not in memo:
                memo[p] = msg(c, b"checkSpellingOfString:startingAt:", texto(p), 0,
                              volta=Faixa, tipos=(P, ctypes.c_long)).tamanho == 0
            return memo[p]
        return conhece if conhece("casa") and not conhece("xqzwk") else None
    except (OSError, AttributeError, ValueError):
        return None


def ditados(fim, dias):
    saida = []
    for d in range(dias):
        try:
            linhas = open(f"{PASTA}{fim - dt.timedelta(days=d)}.md", encoding="utf-8").read().split("\n")
        except FileNotFoundError:
            continue
        for l in linhas:
            p = l.split(" · ", 2)
            if l.startswith("- **") and len(p) == 3:
                saida.append(p[2].split(" ⟵ ditado original: ")[0].replace(" ⏎ ", "\n"))
    return saida


def quebradas(textos):
    """Ditados com ponto seguido de minúscula: é a emenda entre dois trechos de áudio."""
    return sum(bool(re.search(r"[.!?] +[a-zà-ÿ]", t)) for t in textos)


def conta(termo, textos):
    p = re.compile(r"(?<!\w)" + re.escape(termo) + r"(?!\w)", re.I)
    return sum(len(p.findall(t)) for t in textos)


def sugerir(textos, base, alvos, conhece, ignorar):
    """Counter {(escrito, sugestão): vezes} e quantas palavras foram omitidas por parecerem nome de pessoa."""
    achados, omitidas = collections.Counter(), set()
    partes = {sem_acento(p) for a in alvos for p in re.findall(r"\w+", a)}
    inteiros = {sem_acento(a) for a in alvos}
    comuns = {p: n for p, n in base.items() if n >= 5 and len(p) >= 6 and p.isalpha() and conhece and conhece(p)}
    memo = {}

    def sabe(p):
        b = sem_acento(p)
        return p in RUIDO or b in partes or (b[-1:] == "s" and b[:-1] in partes) or (conhece is not None and conhece(p))

    def nome(p):
        return sem_acento(p) in NOMES or (conhece is not None and not conhece(p) and conhece(p.capitalize()))

    def melhor(escrito, minimo):
        s = som(escrito)
        nota, alvo = max(((parecido(escrito, a), a) for a in alvos if som(a)[:1] == s[:1] and not re.search(r"\d", a)), default=(0, None))
        return (alvo, nota) if nota >= minimo else (None, 0)

    def palavra(p):
        if p in ignorar or p in SUSPEITAS or len(p) < 4 or sabe(p):
            return None
        if nome(p):
            omitidas.add(p)
            return None
        alvo = melhor(p, 0.74 if conhece else 0.88)[0]
        if alvo:
            return alvo
        # erro de português comum: só se a forma certa for frequente e a diferença não for só a terminação
        for c in sorted(comuns, key=lambda c: -comuns[c]):
            if abs(len(c) - len(p)) <= 1 and c[0] == p[0] and c[-2:] == p[-2:] and comuns[c] >= 4 * base[p] \
                    and len(p) >= 6 and parecido(p, c) >= 0.85:
                return c
        omitidas.add(p) if base[p] >= 2 else None
        return None

    def grupo(g):
        junto = " ".join(g)
        if junto in ignorar or len(som(junto)) < 6 or any(len(p) < 2 or p in SUSPEITAS or sem_acento(p) in NOMES for p in g):
            return None
        # "patrimônio no brasil" é frase normal, não erro de "Patrimônio Brasil"
        if sem_acento(" ".join(p for p in g if p not in LIGACAO)) in inteiros:
            return None
        alvo, nota = melhor(junto, 0.86 if not conhece or all(sabe(p) for p in g) else 0.8)
        # se um pedaço menor já é o termo, ou combina melhor, o resto é só a palavra vizinha
        for i, j in ((i, j) for i in range(len(g)) for j in range(i + 1, len(g) + 1) if j - i < len(g)):
            parte = " ".join(g[i:j])
            if sem_acento(parte) in inteiros or melhor(parte, 0.74)[1] >= nota:
                return None
        return alvo

    for t in textos:
        for frase in re.split(r"[^\w\s-]|\n", t.lower()):
            ps = re.findall(r"\w+", frase)
            i = 0
            while i < len(ps):
                for n in (3, 2, 1):
                    g = tuple(ps[i:i + n])
                    if len(g) < n or not all(p.isalpha() for p in g):
                        continue
                    if g not in memo:
                        memo[g] = palavra(g[0]) if n == 1 else grupo(g)
                    if memo[g]:
                        achados[(" ".join(g), memo[g])] += 1
                        i += n
                        break
                else:
                    i += 1
        for p, (alvo, onde) in SUSPEITAS.items():
            if p in ignorar or sem_acento(alvo) not in partes:
                continue
            n = bool(re.match(p + r"(?!\w)", t.strip().lower())) if onde else conta(p, [t])
            if n:
                achados[(p, alvo)] += n
    return achados, len(omitidas)


def vezes(n):
    return f"{n} vez" if n == 1 else f"{n} vezes"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dicionario", nargs="?")
    ap.add_argument("--dias", type=int, default=7)
    ap.add_argument("--ate", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("--saida", default=PASTA + "revisao.md")
    a = ap.parse_args()
    aqui = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dicionario.txt")
    termos, regras = ler(a.dicionario or (aqui if os.path.exists(aqui) else NO_AR))
    if os.path.exists(PASTA + "dicionario-pessoal.txt"):
        meus = ler(PASTA + "dicionario-pessoal.txt")
        termos, regras = termos + meus[0], regras + meus[1]
    try:
        ignorar = {l.strip().lower() for l in open(PASTA + "revisao-ignorar.txt", encoding="utf-8")}
    except FileNotFoundError:
        ignorar = set()

    semana = ditados(a.ate, a.dias)
    antes = ditados(a.ate - dt.timedelta(days=a.dias), a.dias)
    # o que o dicionário já conserta não volta como sugestão
    r = Regras(regras)
    atuais = [r.aplicar(t) for t in semana]
    mes = ditados(a.ate, max(30, a.dias))
    base = collections.Counter(p for t in mes for p in re.findall(r"\w+", t.lower()))

    pessoa = lambda t: any(sem_acento(p) in NOMES for p in re.findall(r"\w+", t))
    vistos, alvos = set(), []
    for t in termos + [nucleo(b) for _, b, _ in regras] + TERMOS:
        if t.lower() not in vistos and "\n" not in t and len(t) >= 4 and len(t.split()) <= 2 and not pessoa(t):
            vistos.add(t.lower())
            alvos.append(t)
    conhece = corretor()
    achados, omitidas = sugerir(atuais, base, alvos, conhece, ignorar)
    so_inicio = {p for p, (_, onde) in SUSPEITAS.items() if onde}
    falhas_hoje = set(testar(termos, regras)[0])
    # entra o que se repete no mês ou aponta para um nome, e só se a troca não brigar com o dicionário
    candidatas = [(e, c, n) for (e, c), n in achados.most_common() if conta(e, mes) >= 2 or c in alvos and c != c.lower()]
    sugestoes = [x for x in candidatas[:MAX_SUGESTOES]
                 if set(testar(termos, regras + [(x[0], x[1], 0)])[0]) <= falhas_hoje]

    def placar(textos):
        """{nome: [certos, errados]}, errado = forma que o dicionário já troca ou que foi achada agora."""
        p = {}
        resto = [t.encode() for t in textos]
        canon = {c.lower(): c for c in alvos}
        for pad, _, e, c, _ in r.lista:
            c = canon.get(c.lower()) or canon.get(nucleo(c).lower())
            if not c or e.lower() == c.lower():
                continue
            n = sum(len(pad.findall(t)) for t in resto)
            resto = [pad.sub(b"", t) for t in resto]
            p.setdefault(c, [0, 0])[1] += n
        for (e, c), n in achados.items():
            if c in alvos:
                p.setdefault(c, [0, 0])[1] += n
        for c in alvos:
            p.setdefault(c, [0, 0])[0] = conta(c, [t.decode() for t in resto])
        return p

    nomes = {c: v for c, v in placar(semana).items() if sum(v)}
    certos, errados = (sum(v[i] for v in nomes.values()) for i in (0, 1))
    ini = a.ate - dt.timedelta(days=a.dias - 1)
    pct = lambda x, y: f"{100 * x / y:.0f}%" if y else "0%"

    s = [f"# Revisão do ditado, {ini:%d/%m} a {a.ate:%d/%m/%Y}", "", "## Correções prováveis", ""]
    if sugestoes:
        s += ["Nada muda sozinho. Se concordar, use menu 🎙 > Palavras sugeridas.", ""]
        s += [f"- {e} => {c} ({vezes(n)}{', no começo do ditado' if e in so_inicio else ''})" for e, c, n in sugestoes]
        if any(e in so_inicio for e, _, _ in sugestoes):
            s += ["", "\"No começo do ditado\": a troca vale para o texto todo. Só aprove se você não dita essa palavra com outro sentido."]
    else:
        s.append("Nenhuma nesta semana.")
    s += ["", "## Números da semana", "",
          f"- Ditados: {len(semana)} (período anterior: {len(antes)})",
          f"- Com frase quebrada no meio: {quebradas(semana)}, ou {pct(quebradas(semana), len(semana))}"
          f" (período anterior: {pct(quebradas(antes), len(antes))})",
          f"- Nomes de ferramenta e de trabalho: {vezes(certos)} certo e {vezes(errados)} errado, ou {pct(certos, certos + errados)} de acerto"]
    piores = sorted(((v[1], v[0], c) for c, v in nomes.items() if v[1]), reverse=True)[:8]
    if piores:
        s += ["", "Os que mais erram:", ""] + [f"- {c}: certo {ok}, errado {er}" for er, ok, c in piores]
    rodape = []
    if len(candidatas) > len(sugestoes):
        rodape.append(f"Sugestões deixadas de fora, por excesso ou por brigar com outra troca: {len(candidatas) - len(sugestoes)}.")
    if omitidas:
        rodape.append(f"Palavras estranhas sem sugestão, ou que parecem nome de pessoa: {omitidas}. Não aparecem aqui, de propósito.")
    if not conhece:
        rodape.append("O corretor do Mac não respondeu: a lista pode ter mais ruído.")
    if rodape:
        s += [""] + rodape
    with open(a.saida, "w", encoding="utf-8") as f:
        f.write("\n".join(s) + "\n")
    print(len(sugestoes))


if __name__ == "__main__":
    main()
