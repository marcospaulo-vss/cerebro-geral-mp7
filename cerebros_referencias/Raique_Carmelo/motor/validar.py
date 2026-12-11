#!/usr/bin/env python3
"""Valida as fichas em dados/fichas contra as transcrições.

Uso: validar.py [--corrigir] [arquivo.json ...]
Confere estrutura, minutos, frases (na fala real), referências bíblicas e vocabulário.
Com --corrigir, ajusta o minuto de uma frase achada em outro parágrafo e padroniza a
grafia das referências; o que não dá para corrigir sozinho fica na lista de erros.
"""
import json
import pathlib
import re
import sys

import comum

VOC = json.loads((comum.MOTOR / "vocabulario.json").read_text(encoding="utf-8"))
OBRIG = [
    "video_id", "e_pregacao_dele", "pregador", "inicio_ensino", "fim_ensino", "fora_do_ensino",
    "texto_base", "tese", "resumo", "movimentos", "temas", "situacoes", "personagens",
    "passagens", "achados", "frases", "historias", "aplicacoes", "apelo", "cuidados", "qualidade",
]


def validar(arq, trans, lim, corrigir):
    erros, avisos = [], []
    try:
        d = json.loads(pathlib.Path(arq).read_text(encoding="utf-8"))
    except Exception as e:
        return [f"JSON inválido: {e}"], [], False
    mudou = False
    for k in OBRIG:
        if k not in d:
            erros.append(f"falta o campo {k}")
    if erros:
        return erros, avisos, False
    tr = trans.get(d["video_id"])
    if not tr:
        return [f"video_id desconhecido: {d['video_id']}"], avisos, False
    paras = tr["paras"]
    tempos = {p["t"] for p in paras}

    def conf_t(t, onde):
        if t not in tempos:
            erros.append(f"{onde}: minuto {t!r} não é início de parágrafo")

    def conf_ref(item, chave, onde):
        try:
            r = comum.interpretar_ref(item[chave], lim)
            novo = comum.formatar_ref(r)
            if novo != item[chave]:
                item[chave] = novo
                return True
        except ValueError as e:
            erros.append(f"{onde}: {e}")
        return False

    def encaixar(item, chave):
        """Leva o minuto de um limite de bloco ao início do parágrafo em que ele cai."""
        nonlocal mudou
        if item[chave] in tempos or not corrigir or not re.fullmatch(r"[0-9:]+", item[chave]):
            return
        seg = comum.segundos(item[chave])
        item[chave] = [p["t"] for p in paras if p["seg"] <= seg][-1]
        mudou = True

    encaixar(d, "fim_ensino")
    conf_t(d["inicio_ensino"], "inicio_ensino")
    conf_t(d["fim_ensino"], "fim_ensino")
    for b in d["fora_do_ensino"]:
        encaixar(b, "ini")
        encaixar(b, "fim")
        conf_t(b["ini"], "fora_do_ensino.ini")
        conf_t(b["fim"], "fora_do_ensino.fim")
        if b["tipo"] not in VOC["tipos_fora"]:
            erros.append(f"fora_do_ensino: tipo {b['tipo']!r}")
    for i, tb in enumerate(d["texto_base"]):
        try:
            novo = comum.formatar_ref(comum.interpretar_ref(tb, lim))
            if novo != tb:
                d["texto_base"][i] = novo
                mudou = True
        except ValueError as e:
            erros.append(f"texto_base: {e}")
    if len(d["tese"]) > 280:
        avisos.append(f"tese longa ({len(d['tese'])} caracteres)")
    n = len(d["resumo"].split())
    if d["e_pregacao_dele"] and not 60 <= n <= 170:
        avisos.append(f"resumo com {n} palavras")
    for campo, minimo in (("movimentos", 3), ("frases", 4), ("achados", 2), ("aplicacoes", 2)):
        if d["e_pregacao_dele"] and len(d[campo]) < minimo:
            avisos.append(f"{campo}: só {len(d[campo])}")
    for m in d["movimentos"]:
        conf_t(m["t"], "movimentos")
    for t in d["temas"]:
        if t not in VOC["temas"]:
            erros.append(f"tema fora do vocabulário: {t}")
    for s in d["situacoes"]:
        if s["id"] not in VOC["situacoes"]:
            erros.append(f"situação fora do vocabulário: {s['id']}")
        conf_t(s["t"], "situacoes")
    for p in d["passagens"]:
        conf_t(p["t"], f"passagens {p['ref']}")
        mudou |= conf_ref(p, "ref", "passagens")
    for a in d["achados"]:
        conf_t(a["t"], "achados")
        if a.get("ref"):
            mudou |= conf_ref(a, "ref", "achados")
    for f in d["frases"]:
        t_novo, nota = comum.localizar_frase(f["texto"], paras, f["t"])
        if nota < 0.85:
            erros.append(f"frase não encontrada ({nota:.2f}): {f['texto'][:70]!r}")
        elif t_novo != f["t"]:
            if corrigir:
                f["t"] = t_novo
                mudou = True
            else:
                erros.append(f"frase em outro minuto ({f['t']} -> {t_novo}): {f['texto'][:60]!r}")
    for h in d["historias"]:
        conf_t(h["t"], "historias")
        if h["tipo"] not in VOC["tipos_historia"]:
            erros.append(f"historias: tipo {h['tipo']!r}")
    for c in d["cuidados"]:
        conf_t(c["t"], "cuidados")
        if c.get("tipo") not in VOC["tipos_cuidado"]:
            erros.append(f"cuidados: tipo {c.get('tipo')!r}")
    if d["apelo"]:
        conf_t(d["apelo"]["t"], "apelo")
    if "—" in json.dumps(d, ensure_ascii=False):
        erros.append("tem travessão")
    if corrigir and mudou:
        pathlib.Path(arq).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    return erros, avisos, mudou


def main():
    args = sys.argv[1:]
    corrigir = "--corrigir" in args
    args = [a for a in args if a != "--corrigir"]
    arquivos = args or sorted(str(p) for p in comum.FICHAS_JSON.glob("*.json"))
    trans = comum.carregar_transcricoes()
    lim = comum.limites()
    ruins = 0
    for arq in arquivos:
        erros, avisos, mudou = validar(arq, trans, lim, corrigir)
        nome = pathlib.Path(arq).stem[:60]
        if erros or avisos:
            print(f"\n{nome}" + (" (corrigida)" if mudou else ""))
            for e in erros:
                print("  ERRO", e)
            for a in avisos:
                print("  aviso", a)
        ruins += bool(erros)
    print(f"\n{len(arquivos)} fichas, {ruins} com erro")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
