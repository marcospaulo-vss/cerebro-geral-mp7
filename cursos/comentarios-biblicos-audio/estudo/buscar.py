#!/usr/bin/env python3
"""Busca no acervo de comentários em áudio.

  python3 buscar.py "Rm 8.28"            vídeos que comentam e trechos que citam a passagem (com minuto)
  python3 buscar.py "Salmo 23"           capítulo inteiro
  python3 buscar.py -t "justificação"    busca de palavra ou frase no texto (sem acento, pt e en)
  opções: --lingua pt|en  --obra <slug>  -n <máximo de resultados>
Rode `python3 indexar.py` antes se entrou transcrição nova."""
import argparse, json, re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from biblia import POR_ORDEM, parse_ref, sem_acento

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[2]
LINHA = re.compile(r"^\*\*\[(\d[\d:]*)\]\((https://youtu\.be/[^)]+)\)\*\*\s?(.*)$")


def bate(r, o, c, v1, v2):
    if r[0] != o or (c and r[1] not in (c, None)):
        return False
    if r[1] is None:
        return not c
    if not v1 or not r[2]:
        return True
    a, b = r[2], r[3] or r[2]
    return not (b < v1 or a > (v2 or v1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("consulta")
    ap.add_argument("-t", "--texto", action="store_true")
    ap.add_argument("--lingua"); ap.add_argument("--obra")
    ap.add_argument("-n", type=int, default=40)
    a = ap.parse_args()
    dados = json.loads((BASE / "referencias.json").read_text(encoding="utf-8"))["arquivos"]
    dados = [d for d in dados if (not a.lingua or d["lingua"] == a.lingua) and (not a.obra or d["obra"] == a.obra)]

    if a.texto:
        alvo = sem_acento(a.consulta)
        n = 0
        for d in dados:
            for l in (REPO / (d["arq"] + ".md")).read_text(encoding="utf-8").splitlines():
                m = LINHA.match(l)
                if m and alvo in sem_acento(m.group(3)):
                    t = sem_acento(m.group(3)); i = t.find(alvo)
                    trecho = m.group(3)[max(0, i - 140): i + len(alvo) + 140]
                    print(f"- {d['titulo'][:80]} ({d['autor']}) [{m.group(1)}]({m.group(2)})\n  …{trecho}…\n  {d['arq']}.md")
                    n += 1
                    if n >= a.n:
                        return
        print(f"\n{n} trechos")
        return

    ref = parse_ref(a.consulta)
    if not ref:
        raise SystemExit("Não entendi a passagem. Ex.: 'Rm 8.28', 'Romanos 8', 'Salmo 23', 'Gn 1.1-2'.")
    o, c, v1, v2 = ref
    nome = POR_ORDEM[o][0]
    alvo = f"{nome} {c}" + (f":{v1}" + (f"-{v2}" if v2 else "") if v1 else "")
    com = [d for d in dados if any(bate(r, o, c, v1, v2) for r in d["refs"] if r[1] is not None)]
    print(f"## {alvo}\n\n### Vídeos que comentam ({len(com)})\n")
    for d in com[: a.n]:
        print(f"- {d['titulo']} · {d['autor']} · {d['duracao']}\n  {d['arq']}.md · {d['video']}")
    cit = []
    for d in dados:
        if d in com:
            continue
        for m in d["mencoes"]:
            if bate(m, o, c, v1, v2):
                cit.append((d, m))
    print(f"\n### Trechos que citam ({len(cit)})\n")
    for d, m in cit[: a.n]:
        print(f"- {d['titulo'][:80]} ({d['autor']}) [{m[4]}]({m[5]})\n  {d['arq']}.md")


if __name__ == "__main__":
    main()
