#!/usr/bin/env python3
"""Gera o material de cada framework a partir das fichas.

Uso: pacotes.py <pasta_de_saida>
Cada pacote traz as pregações do tema. Onde o tema é central entra tudo; onde é
secundário entram tese, achados e frases destacadas.
"""
import json
import pathlib
import sys

import comum
import construir


def bloco(p, central):
    cab = f"## {p['publicado']} | {p['titulo']} | id {p['video_id']}"
    base = ", ".join(p["texto_base"]) or "sem texto único"
    l = [cab, f"Base: {base}", f"Tese: {p['tese']}"]
    if central:
        l += [f"Movimento [{m['t']}] {m['titulo']}: {m['ideia']}" for m in p["movimentos"]]
    l += [
        f"Achado [{a['t']}] ({a.get('ref') or 'sem referência'}) {a['observacao']} => {a['conclusao']}"
        for a in p["achados"]
    ]
    for f in p["frases"]:
        if central or f.get("destaque"):
            l.append(f"Frase [{f['t']}]{'*' if f.get('destaque') else ''} \"{f['texto']}\"")
    if central:
        l += [f"História [{h['t']}] ({h['tipo']}) {h['titulo']}: {h['resumo']}" for h in p["historias"]]
        l += [f"Situação [{s['t']}] {s['id']}: {s['nota']}" for s in p["situacoes"]]
        l += [f"Aplicação: {a}" for a in p["aplicacoes"]]
    l += [f"Cuidado [{c['t']}] ({c['tipo']}) {c['nota']}" for c in p["cuidados"]]
    return "\n".join(l)


def main():
    saida = pathlib.Path(sys.argv[1])
    saida.mkdir(parents=True, exist_ok=True)
    pregs = [p for p in construir.carregar() if p["e_pregacao_dele"]]
    for fw in json.loads((comum.MOTOR / "frameworks.json").read_text(encoding="utf-8")):
        temas = set(fw["temas"])
        centrais = [p for p in pregs if temas & set(p["temas"][:2]) or (fw.get("serie") and p["serie"] == fw["serie"])]
        secundarias = [p for p in pregs if temas & set(p["temas"][2:]) and p not in centrais]
        texto = [f"# Pacote: {fw['titulo']}", f"Centrais: {len(centrais)}. Secundárias: {len(secundarias)}.", ""]
        texto += [bloco(p, True) + "\n" for p in centrais]
        texto += [bloco(p, False) + "\n" for p in secundarias]
        arq = saida / f"{fw['n']:02d}-{fw['slug']}.txt"
        arq.write_text("\n".join(texto), encoding="utf-8")
        print(arq.name, len(centrais), len(secundarias), round(arq.stat().st_size / 1000), "KB")


if __name__ == "__main__":
    main()
