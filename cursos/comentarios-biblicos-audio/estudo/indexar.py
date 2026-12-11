#!/usr/bin/env python3
"""Lê todas as transcrições, acha as passagens bíblicas (título e menções no texto) e gera:
- referencias.json: dados para buscar.py
- indice-biblico/NN-livro.md: por livro e capítulo, as fontes que comentam e as que citam
- INDICE.md: os 66 livros, com contagem e links para o índice e o comentário
Custo zero: só regex, nada de modelo."""
import json, re
from collections import defaultdict
from datetime import date
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from biblia import LIVROS, POR_ORDEM, achar, sem_acento

BASE = Path(__file__).resolve().parent
TR = BASE.parent / "transcricoes"
REPO = BASE.parents[2]
HOJE = date.today().isoformat()

# Livro padrão de cada obra (quando o título só diz "Capítulo 9", "Salmo 23", "Parte 3").
PADRAO = {
    "matthew-henry-genesis": 1, "matthew-henry-diversos": 1, "hernandes-comentarios-expositivos": 1,
    "librivox-luther-en": 1, "matthew-henry-mateus": 40, "biblia-thompson-mateus": 40,
    "matthew-henry-salmos": 19, "wiersbe-salmos": 19, "spurgeon-tesouro-de-davi": 19,
    "spurgeon-tesouro-de-davi-mc": 19, "calvino-salmos": 19, "librivox-treasury-en": 19,
    "wiersbe-jo": 18, "wiersbe-proverbios": 20, "wiersbe-eclesiastes": 21, "wiersbe-lamentacoes": 25,
    "lloyd-jones-romanos": 45, "lloyd-jones-romans-en": 45, "lloyd-jones-ephesians-en": 49,
    "librivox-owen-en": 58,
}
# Obras inteiras sem capítulo no título (LibriVox em partes): livro pelo título.
TITULO_LIVRO = [(r"Acts", 44), (r"Book of Matthew", 40), (r"Romans", 45), (r"Ephesians", 49),
                (r"Colossians", 51), (r"Philippians", 50), (r"Galatians", 48), (r"Genesis", 1),
                (r"Exodus & Leviticus", 2), (r"Hebrews", 58)]
TEMATICAS = {"lloyd-jones-pregacao-e-pregadores": "Pregação", "lloyd-jones-preaching-en": "Pregação",
             "john-owen-pt": "Cristo e a expiação"}
LINHA = re.compile(r"^\*\*\[(\d[\d:]*)\]\((https://youtu\.be/[^)]+)\)\*\*\s?(.*)$")


def ler(p):
    txt = p.read_text(encoding="utf-8")
    fm = {}
    if txt.startswith("---"):
        cab, _, txt = txt[3:].partition("\n---")
        for l in cab.splitlines():
            if ":" in l:
                k, _, v = l.partition(":")
                fm[k.strip()] = v.strip().strip('"')
    titulo = next((l[2:].strip() for l in txt.splitlines() if l.startswith("# ")), p.stem)
    return fm, titulo, txt


def refs_do_titulo(obra, titulo):
    t = re.sub(r"\(\s*\d{4}\s*-\s*\d{4}\s*\)", "", titulo)  # tira (1662 - 1714)
    t = re.sub(r"\|\s*Parte\s*\d+|Part\s*\d+/\d+|Vol(ume|\.)\s*\d+|Sermão\s*\d+|sermao\s*\d+", "", t, flags=re.I)
    r = [x[:4] for x in achar(t)]
    pad = PADRAO.get(obra)
    if not r and pad:
        m = re.search(r"(?:Salmos?|Psalms?|Cap[ií]tulo|Chapter)\s*(\d{1,3})(?:\s*(?:ao|a|-|e|to)\s*(\d{1,3}))?", t, re.I)
        if m:
            c1 = int(m.group(1)); c2 = int(m.group(2)) if m.group(2) else c1
            if c2 < c1 or c2 > POR_ORDEM[pad][2]:
                c2 = c1
            if 1 <= c1 <= POR_ORDEM[pad][2]:
                r = [(pad, c, None, None) for c in range(c1, c2 + 1)]
    if not r:
        for pat, o in TITULO_LIVRO:
            if re.search(pat, titulo, re.I):
                r = [(o, None, None, None)]
                break
    if not r and pad:
        r = [(pad, None, None, None)]
    if pad and r and all(x[0] != pad for x in r) and obra not in ("librivox-luther-en",):
        # ex.: "Paul: A Servant..." sem ref; ou título cita outro livro de passagem
        r = [(pad, None, None, None)] + r
    return r


def main():
    arquivos = sorted(p for p in TR.glob("*/*/*.md") if p.name != "INDICE.md")
    dados = []
    tema = defaultdict(list)
    comenta = defaultdict(lambda: defaultdict(list))  # livro -> cap(0=geral) -> [idx]
    cita = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))  # livro -> cap -> idx -> n
    for i, p in enumerate(arquivos):
        fm, titulo, txt = ler(p)
        obra = p.parent.name
        rel = p.relative_to(REPO).with_suffix("").as_posix()
        refs = refs_do_titulo(obra, titulo)
        mencoes = []
        for l in txt.splitlines():
            m = LINHA.match(l)
            if not m:
                continue
            for o, c, v1, v2, *_ in achar(m.group(3)):
                mencoes.append([o, c, v1, v2, m.group(1), m.group(2)])
        dados.append({"arq": rel, "obra": obra, "nome_obra": fm.get("obra", obra), "autor": fm.get("autor", ""),
                      "lingua": fm.get("lingua", ""), "titulo": titulo, "video": fm.get("video", ""),
                      "duracao": fm.get("duracao", ""), "palavras": int(fm.get("palavras", 0) or 0),
                      "refs": [list(r) for r in refs], "mencoes": mencoes})
        if obra in TEMATICAS:
            tema[TEMATICAS[obra]].append(i)
        vistos = set()
        for o, c, *_ in refs:
            if (o, c) not in vistos:
                comenta[o][c or 0].append(i); vistos.add((o, c))
        proprios = {(o, c) for o, c, *_ in refs} | {(o, None) for o, *_ in refs}
        for o, c, *_ in mencoes:
            if (o, c) in proprios or (o, None) in proprios and PADRAO.get(obra) == o:
                continue
            cita[o][c][i] += 1
    (BASE / "referencias.json").write_text(json.dumps({"atualizado": HOJE, "arquivos": dados}, ensure_ascii=False),
                                           encoding="utf-8")

    def link(i, rotulo=None):
        d = dados[i]
        return f"[[{d['arq']}|{rotulo or d['titulo']}]]"

    pasta = BASE / "indice-biblico"; pasta.mkdir(exist_ok=True)
    linhas_ind = []
    for o, nome, slug, caps, _ in LIVROS:
        nc = sum(len(v) for v in comenta[o].values())
        ncit = sum(len(v) for v in cita[o].values())
        nm = f"{o:02d}-{slug}"
        coment = BASE / "livros" / f"{nm}.md"
        ccol = f"[[cursos/comentarios-biblicos-audio/estudo/livros/{nm}\\|comentário]]" if coment.exists() else "a fazer"
        linhas_ind.append(f"| {o} | [[cursos/comentarios-biblicos-audio/estudo/indice-biblico/{nm}\\|{nome}]] | {nc} | {ncit} | {ccol} |")
        out = [f"---\ntipo: indice\natualizado: {HOJE}\nlivro: \"{nome}\"\ngerado_por: estudo/indexar.py\n---\n",
               f"# {nome}: o que o acervo tem\n",
               "Gerado automaticamente; não edite à mão (rode `python3 indexar.py`). "
               f"Comentário do livro: {ccol.replace(chr(92), '')}. Índice geral: [[cursos/comentarios-biblicos-audio/estudo/INDICE]].\n",
               "**Comenta** = vídeo dedicado à passagem. **Cita** = a passagem aparece dentro de outro vídeo (link vai ao vídeo; o minuto está em `buscar.py`).\n"]
        if comenta[o].get(0):
            out.append("## O livro todo ou sem capítulo no título\n")
            out += [f"- {link(i)} ({dados[i]['nome_obra']})" for i in comenta[o][0]]
            out.append("")
        for c in range(1, caps + 1):
            com = comenta[o].get(c, [])
            cit = sorted(cita[o].get(c, {}).items(), key=lambda kv: -kv[1])
            if not com and not cit:
                continue
            out.append(f"## {nome} {c}\n")
            for i in com:
                vs = sorted({(r[2], r[3]) for r in dados[i]["refs"] if r[0] == o and r[1] == c and r[2]})
                v = (" · v. " + ", ".join(f"{a}-{b}" if b else f"{a}" for a, b in vs)) if vs else ""
                out.append(f"- Comenta: {link(i)}{v} ({dados[i]['autor']})")
            if cit:
                mostra = cit[:12]
                out.append("- Cita: " + "; ".join(f"{link(i, dados[i]['titulo'][:70])} ({n}x)" for i, n in mostra)
                           + (f"; e mais {len(cit) - 12}" if len(cit) > 12 else ""))
            out.append("")
        (pasta / f"{nm}.md").write_text("\n".join(out), encoding="utf-8")

    tem = []
    for t, idx in tema.items():
        tem.append(f"- **{t}:** " + "; ".join(link(i) for i in idx))
    indice = [f"---\ntipo: indice\natualizado: {HOJE}\n---\n",
              "# Estudo bíblico: índice por livro\n",
              "Tudo o que o acervo de [[cursos/comentarios-biblicos-audio/CURSO|comentários em áudio]] diz de cada livro da Bíblia. "
              "Como perguntar e buscar: [[cursos/comentarios-biblicos-audio/estudo/COMO-ESTUDAR]].\n",
              "| # | Livro | Vídeos que comentam | Vídeos que citam | Comentário |", "|---|---|---|---|---|",
              *linhas_ind, "", "## Obras temáticas (não seguem um livro)\n", *tem, ""]
    (BASE / "INDICE.md").write_text("\n".join(indice), encoding="utf-8")
    tot_m = sum(len(d["mencoes"]) for d in dados)
    print(f"{len(dados)} arquivos, {tot_m} menções a passagens, {sum(1 for d in dados if d['refs'])} com passagem no título")
    for o in (1, 18, 19, 20, 21, 25, 40, 45, 49):
        print(f"  {POR_ORDEM[o][0]}: comenta {sum(len(v) for v in comenta[o].values())}, sem capítulo {len(comenta[o].get(0, []))}")


if __name__ == "__main__":
    main()
