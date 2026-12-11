#!/usr/bin/env python3
"""Gera a versão de leitura de cada transcrição: uma linha por parágrafo, com o minuto.

Uso: preparar_leitura.py <pasta_de_saida>
"""
import pathlib
import sys

import comum

saida = pathlib.Path(sys.argv[1])
saida.mkdir(parents=True, exist_ok=True)
for vid, tr in comum.carregar_transcricoes().items():
    m = tr["meta"]
    linhas = [
        f"video_id: {vid}",
        f"titulo: {m['titulo']}",
        f"publicado: {m['publicado']}  duracao: {m['duracao']}  views: {m.get('views', '')}",
        f"saida: {comum.FICHAS_JSON / (tr['stem'] + '.json')}",
        "",
    ]
    linhas += [f"[{p['t']}] {p['texto']}" for p in tr["paras"]]
    (saida / f"{tr['stem']}.txt").write_text("\n".join(linhas), encoding="utf-8")
print("ok", len(list(saida.glob("*.txt"))))
