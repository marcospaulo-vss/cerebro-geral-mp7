#!/usr/bin/env python3
"""Confere se os cérebros de referência estão roteáveis e no padrão mínimo.

Uso, na raiz do repositório: python3 automacao/checar_cerebros.py
Sai com código 1 se houver ERRO. AVISO não reprova.
"""
import os
import re
import sys

BASE = "cerebros_referencias"
ROTEADOR = f"{BASE}/CONTEXT.md"
SKILL = ".claude/skills/conselho-de-especialistas/SKILL.md"
SEM_PADRAO = {"Raian_Santos"}  # só tom e leitura, sem método
MIN_REGRAS = 5
erros, avisos = [], []


def ler(caminho):
    if not os.path.exists(caminho):
        return ""
    with open(caminho, errors="ignore") as arq:
        return arq.read()


def alvo(link):
    return link if os.path.exists(link) else link + ".md"


def titulos(texto):
    return {re.sub(r"\s+", " ", t).strip().lower() for t in re.findall(r"^#+\s+(.+)$", texto, re.M)}


def checar_links(origem, nivel=erros):
    for bruto in re.findall(r"\[\[([^\]]+)\]\]", ler(origem)):
        cru = bruto.split("|")[0].rstrip("\\")
        if not cru or cru.startswith("#"):
            continue  # âncora na própria nota, ou exemplo sem destino
        link, _, ancora = cru.partition("#")
        destino = alvo(link)
        if not os.path.exists(destino):
            nivel.append(f"{origem}: link quebrado [[{cru}]]")
        elif ancora and destino.endswith(".md"):
            if ancora.strip().lower() not in titulos(ler(destino)):
                avisos.append(f"{origem}: seção inexistente [[{cru}]]")


def secao(texto, nome):
    achado = re.search(rf"^#+\s+[^\n]*{nome}[^\n]*$(.*?)(?=^#+\s|\Z)", texto, re.M | re.S | re.I)
    return achado.group(1) if achado else ""


def main():
    pastas = sorted(d for d in os.listdir(BASE) if os.path.isdir(f"{BASE}/{d}"))
    roteador = ler(ROTEADOR)
    if not roteador:
        erros.append(f"falta {ROTEADOR}")
    trabalho = secao(roteador, "Trabalho")
    pessoal = secao(roteador, "Pessoal")
    por_area, geral, skill = ler(f"{BASE}/mapa-por-area.md"), ler(f"{BASE}/MAPA_MENTAL_GERAL.md"), ler(SKILL)

    for pasta in pastas:
        de_trabalho = pasta in trabalho
        if not de_trabalho and pasta not in pessoal:
            erros.append(f"{pasta}: fora do roteador")
        for nome, texto in (("mapa-por-area", por_area), ("MAPA_MENTAL_GERAL", geral)):
            if pasta not in texto:
                erros.append(f"{pasta}: fora de {nome}")
        raiz = f"{BASE}/{pasta}"
        if not os.path.exists(f"{raiz}/PERFIL_E_FRAMEWORKS.md"):
            erros.append(f"{pasta}: sem PERFIL_E_FRAMEWORKS.md")
        if not de_trabalho or pasta in SEM_PADRAO:
            continue
        if pasta not in skill:
            erros.append(f"{pasta}: fora da skill conselho-de-especialistas")
        mapa = ler(f"{raiz}/MAPA_MENTAL.md")
        regras = len(re.findall(r"^- \*\*Se\*\*", secao(mapa, "Decis"), re.M))
        if regras < MIN_REGRAS:
            erros.append(f"{pasta}: {regras} regras em Decisões (mínimo {MIN_REGRAS})")
        if not secao(mapa, "Ligações com outros"):
            erros.append(f"{pasta}: sem Ligações com outros cérebros")
        frameworks = os.listdir(f"{raiz}/frameworks") if os.path.isdir(f"{raiz}/frameworks") else []
        if not frameworks:
            erros.append(f"{pasta}: sem frameworks")
        tem_limite = any(re.search("risco|limite|seguranca", f) for f in frameworks)
        perfil = ler(f"{raiz}/PERFIL_E_FRAMEWORKS.md")
        if not tem_limite and not re.search(r"^#+ .*(Limite|Risco|Cuidado)", perfil + mapa, re.M | re.I):
            erros.append(f"{pasta}: sem limites e riscos")
        checar_links(f"{raiz}/MAPA_MENTAL.md", avisos)

    checar_links(ROTEADOR)
    checar_links(f"{BASE}/mapa-por-area.md")
    checar_links(f"{BASE}/MAPA_MENTAL_GERAL.md")
    checar_links("cursos/INDEX.md")

    print(f"{len(pastas)} cérebros conferidos")
    for marca, itens in (("ERRO", erros), ("AVISO", avisos)):
        for item in sorted(set(itens)):
            print(f"{marca}: {item}")
    print(f"{len(set(erros))} erros, {len(set(avisos))} avisos")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
