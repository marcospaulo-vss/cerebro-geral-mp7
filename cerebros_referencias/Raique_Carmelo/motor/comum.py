"""Funções comuns do motor do cérebro do Raique Carmelo.

Lê as transcrições de cursos/pregacoes-raique-carmelo-youtube/transcricoes,
normaliza texto e interpreta referências bíblicas. Só leitura de dados.
"""
import difflib
import json
import pathlib
import re
import unicodedata

RAIZ = pathlib.Path(__file__).resolve().parents[3]
TRANSCRICOES = RAIZ / "cursos/pregacoes-raique-carmelo-youtube/transcricoes"
CEREBRO = RAIZ / "cerebros_referencias/Raique_Carmelo"
MOTOR = CEREBRO / "motor"
FICHAS_JSON = CEREBRO / "dados/fichas"

PARAGRAFO = re.compile(
    r"\*\*\[([0-9:]+)\]\((https://youtu\.be/[^)]*)\)\*\*(.*?)(?=\n\n\*\*\[|\Z)", re.S
)


def segundos(t):
    partes = [int(x) for x in t.split(":")]
    return sum(x * 60**i for i, x in enumerate(reversed(partes)))


def sem_acento(s):
    return "".join(
        c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn"
    ).lower()


def tokens(s):
    return re.findall(r"[a-z0-9]+", sem_acento(s))


def carregar_transcricoes():
    """Devolve {video_id: {arquivo, stem, meta, paras:[{t,seg,url,texto}]}}."""
    saida = {}
    for f in sorted(TRANSCRICOES.glob("20*/*.md")):
        bruto = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", bruto, re.S)
        meta = {}
        for linha in m.group(1).split("\n"):
            k, _, v = linha.partition(":")
            meta[k.strip()] = v.strip().strip('"')
        vid = meta["fonte"].split("v=")[-1]
        paras = []
        for t, url, texto in PARAGRAFO.findall(bruto[m.end() :]):
            paras.append(
                {
                    "t": t,
                    "seg": segundos(t),
                    "url": url,
                    "texto": re.sub(r"\s+", " ", texto).strip(),
                }
            )
        saida[vid] = {
            "arquivo": str(f.relative_to(RAIZ)),
            "stem": f.stem,
            "meta": meta,
            "paras": paras,
        }
    return saida


def cobertura(frase_tokens, alvo_tokens):
    """Fração das palavras da frase que aparecem, em ordem, no alvo."""
    if not frase_tokens:
        return 0.0
    sm = difflib.SequenceMatcher(None, frase_tokens, alvo_tokens, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(frase_tokens)


def localizar_frase(frase, paras, t=None):
    """Acha a frase na pregação. Devolve (melhor_t, nota), preferindo o parágrafo t."""
    ft = tokens(frase)
    melhor = (None, 0.0)
    indices = range(len(paras))
    if t is not None:
        for i, p in enumerate(paras):
            if p["t"] == t:
                janela = tokens(" ".join(x["texto"] for x in paras[max(0, i - 1) : i + 2]))
                nota = cobertura(ft, janela)
                if nota >= 0.85:
                    return t, nota
    for i in indices:
        janela = tokens(" ".join(x["texto"] for x in paras[i : i + 2]))
        # corte rápido: exige um pedaço em comum
        conj = set(janela)
        if sum(1 for w in ft if w in conj) / max(1, len(ft)) < 0.6:
            continue
        nota = cobertura(ft, janela)
        if nota > melhor[1]:
            melhor = (paras[i]["t"], nota)
    return melhor


LIVROS = [
    "Gênesis", "Êxodo", "Levítico", "Números", "Deuteronômio", "Josué", "Juízes", "Rute",
    "1 Samuel", "2 Samuel", "1 Reis", "2 Reis", "1 Crônicas", "2 Crônicas", "Esdras",
    "Neemias", "Ester", "Jó", "Salmos", "Provérbios", "Eclesiastes", "Cantares", "Isaías",
    "Jeremias", "Lamentações", "Ezequiel", "Daniel", "Oseias", "Joel", "Amós", "Obadias",
    "Jonas", "Miqueias", "Naum", "Habacuque", "Sofonias", "Ageu", "Zacarias", "Malaquias",
    "Mateus", "Marcos", "Lucas", "João", "Atos", "Romanos", "1 Coríntios", "2 Coríntios",
    "Gálatas", "Efésios", "Filipenses", "Colossenses", "1 Tessalonicenses",
    "2 Tessalonicenses", "1 Timóteo", "2 Timóteo", "Tito", "Filemom", "Hebreus", "Tiago",
    "1 Pedro", "2 Pedro", "1 João", "2 João", "3 João", "Judas", "Apocalipse",
]
ALIAS = {"salmo": "Salmos", "cantico dos canticos": "Cantares", "canticos": "Cantares"}
_POR_NOME = {sem_acento(l): l for l in LIVROS}
REF = re.compile(
    r"^(?P<livro>[1-3]? ?[^\d:]+?) (?P<cap>\d+)(?::(?P<v1>\d+)(?:-(?:(?P<cap2>\d+):)?(?P<v2>\d+))?)?$"
)


def limites():
    return json.loads((MOTOR / "biblia_limites.json").read_text(encoding="utf-8"))


def interpretar_ref(ref, lim=None):
    """Devolve dict da referência ou levanta ValueError com o motivo."""
    m = REF.match(ref.strip())
    if not m:
        raise ValueError(f"formato inválido: {ref!r}")
    nome = sem_acento(m["livro"].strip())
    livro = _POR_NOME.get(nome) or ALIAS.get(nome)
    if not livro:
        raise ValueError(f"livro desconhecido: {ref!r}")
    cap, v1 = int(m["cap"]), int(m["v1"]) if m["v1"] else None
    cap2 = int(m["cap2"]) if m["cap2"] else cap
    v2 = int(m["v2"]) if m["v2"] else v1
    lim = lim or limites()
    capitulos = lim[livro]
    for c in {cap, cap2}:
        if c < 1 or c > len(capitulos):
            raise ValueError(f"capítulo inexistente: {ref!r} ({livro} tem {len(capitulos)})")
    if v1 is not None:
        if v1 < 1 or v1 > capitulos[cap - 1]:
            raise ValueError(f"versículo inexistente: {ref!r}")
        if v2 < 1 or v2 > capitulos[cap2 - 1]:
            raise ValueError(f"versículo inexistente: {ref!r}")
        if (cap2, v2) < (cap, v1):
            raise ValueError(f"intervalo invertido: {ref!r}")
    return {"livro": livro, "cap": cap, "v1": v1, "cap2": cap2, "v2": v2}


def formatar_ref(r):
    base = f"{r['livro']} {r['cap']}"
    if r["v1"] is None:
        return base
    base += f":{r['v1']}"
    if (r["cap2"], r["v2"]) != (r["cap"], r["v1"]):
        base += f"-{r['cap2']}:{r['v2']}" if r["cap2"] != r["cap"] else f"-{r['v2']}"
    return base
