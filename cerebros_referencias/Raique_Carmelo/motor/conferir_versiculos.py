#!/usr/bin/env python3
"""Confere se cada passagem citada numa ficha bate com o que foi dito naquele minuto.

Precisa de um texto bíblico em JSON (formato thiagobodruk/biblia), que não fica no
repositório. Uso: conferir_versiculos.py <pasta_com_acf_aa_nvi_json> <saida.json>

Para cada passagem com versículo:
- confirmada: a referência foi dita ali, ou o texto do versículo aparece ali.
- revisar: nada disso, e entra com o versículo mais parecido com a fala, quando houver.
"""
import collections
import json
import pathlib
import re
import sys

import comum

PARADAS = set(
    "a o as os e de da do das dos em no na nos nas um uma para por com que se ao aos sua seu suas seus "
    "me te lhe nos vos eu tu ele ela nos eles elas nao mais como mas ou pois porque quando ja foi sera "
    "sao e esta este isso isto aquele aquela senhor deus disse diz ti ti mim vos todo toda todos todas "
    "ser ter ha tem assim entao aqui ali la".split()
)


def carregar_biblias(pasta):
    biblias = []
    for nome in ("acf", "aa", "nvi"):
        dados = json.loads((pathlib.Path(pasta) / f"{nome}.json").read_text(encoding="utf-8-sig"))
        biblias.append({l: b["chapters"] for l, b in zip(comum.LIVROS, dados)})
    return biblias


def conteudo(s):
    return [w for w in comum.tokens(s) if w not in PARADAS and len(w) > 2]


def versos(biblia, r):
    cap = r["cap"]
    if r["v1"] is None:
        return []
    saida = []
    c, v = cap, r["v1"]
    while (c, v) <= (r["cap2"], r["v2"]) and len(saida) < 6:
        capitulo = biblia[r["livro"]][c - 1]
        if v > len(capitulo):
            c, v = c + 1, 1
            continue
        saida.append(capitulo[v - 1])
        v += 1
    return saida


def referencia_dita(r, janela):
    txt = comum.sem_acento(janela)
    nome = comum.sem_acento(re.sub(r"^\d ", "", r["livro"])).rstrip("s")
    if nome not in txt:
        return False
    cap, v = r["cap"], r["v1"]
    padroes = [rf"{nome}\w*[ ,]+(?:capitulo )?(?:de numero )?{cap}\b"]
    if v:
        padroes += [rf"{nome}\w*[ ,]+{cap}:?{v}\b", rf"{nome}\w*[ ,]+{cap}{v}\b"]
    return any(re.search(p, txt) for p in padroes)


def main():
    biblias = carregar_biblias(sys.argv[1])
    trans = comum.carregar_transcricoes()
    lim = comum.limites()
    indice = collections.defaultdict(set)
    versos_todos = {}
    for livro, caps in biblias[0].items():
        for c, capitulo in enumerate(caps, 1):
            for v, texto in enumerate(capitulo, 1):
                chave = (livro, c, v)
                versos_todos[chave] = set(conteudo(texto))
                for w in versos_todos[chave]:
                    indice[w].add(chave)
    revisar, ok, sem_verso = [], 0, 0
    for arq in sorted(comum.FICHAS_JSON.glob("*.json")):
        d = json.loads(arq.read_text(encoding="utf-8"))
        paras = trans[d["video_id"]]["paras"]
        pos = {p["t"]: i for i, p in enumerate(paras)}
        for x in d["passagens"]:
            r = comum.interpretar_ref(x["ref"], lim)
            i = pos.get(x["t"], 0)
            janela = " ".join(p["texto"] for p in paras[max(0, i - 1) : i + 3])
            if referencia_dita(r, janela):
                ok += 1
                continue
            if r["v1"] is None:
                sem_verso += 1
                continue
            jt = set(conteudo(janela))
            melhor = 0.0
            for b in biblias:
                c = set(w for t in versos(b, r) for w in conteudo(t))
                if c:
                    melhor = max(melhor, len(c & jt) / len(c))
            if melhor >= 0.45:
                ok += 1
                continue
            # procura o versículo mais parecido com a fala
            pontos = collections.Counter()
            for w in jt:
                ch = indice.get(w, ())
                if 0 < len(ch) <= 400:
                    for k in ch:
                        pontos[k] += 1
            sug = None
            for k, _ in pontos.most_common(30):
                c = versos_todos[k]
                nota = len(c & jt) / max(1, len(c))
                if len(c) >= 4 and nota >= 0.7 and (sug is None or nota > sug[1]):
                    sug = (f"{k[0]} {k[1]}:{k[2]}", round(nota, 2))
            revisar.append(
                {
                    "arquivo": arq.name,
                    "ref": x["ref"],
                    "t": x["t"],
                    "uso": x["uso"],
                    "nota": round(melhor, 2),
                    "sugestao": sug,
                }
            )
    pathlib.Path(sys.argv[2]).write_text(json.dumps(revisar, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"confirmadas {ok}, capítulo inteiro sem conferência {sem_verso}, a revisar {len(revisar)}")


if __name__ == "__main__":
    main()
