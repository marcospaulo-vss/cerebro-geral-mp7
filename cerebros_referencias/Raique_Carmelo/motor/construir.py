#!/usr/bin/env python3
"""Monta o cérebro a partir de dados/fichas/*.json.

Gera as fichas em Markdown (notas_curso/AAAA/), o mapa das pregações e os índices.
Arquivo cujo conteúdo não mudou não é regravado, para o git só mostrar mudança real.

Uso: construir.py [--data AAAA-MM-DD]
"""
import collections
import datetime
import json
import pathlib
import re
import sys
import zoneinfo

import comum

CEREBRO_REL = "cerebros_referencias/Raique_Carmelo"
VOC = json.loads((comum.MOTOR / "vocabulario.json").read_text(encoding="utf-8"))
TEMAS, SITUACOES = VOC["temas"], VOC["situacoes"]
MINUSCULAS = set(
    "a as o os e de da das do dos em no na nos nas um uma uns umas para por com que se ao aos à às".split()
)
TROCAS = {
    "Iveste": "Investe",
    "Návio": "Navio",
    "Condição Esta": "Condição Está",
    "Promessa Inesquecíveis": "Promessas Inesquecíveis",
    "Prt. 1": "Parte 1",
    "Pt. 02": "Parte 2",
    "Pt.01": "Parte 1",
    "Pt 01": "Parte 1",
    "Pt 02": "Parte 2",
    "Pt 03": "Parte 3",
    "Pt 04": "Parte 4",
    "Pt 05": "Parte 5",
    "- Parte": "Parte",
    "PROVISÃO": "Provisão",
    "ABALOU": "Abalou",
    "Manasses X Efraim": "Manassés x Efraim",
    "Get Onfire": "Get On Fire",
    "Derrubando Gigantes - Raique Carmelo": "Derrubando Gigantes",
    "Deus já Preparou": "Deus Já Preparou",
}
SERIES = [
    ("Tabernáculo de Moisés", r"Tabern"),
    ("Escolhido Antes de Estar Pronto", r"Escolhido Antes"),
    ("Não Esqueça o Que Deus Já Fez", r"N[ãa]o Esque[çc]a o Que"),
    ("O Perigo do Esquecimento", r"Perigo do Esquecimento"),
    ("Mantenha o Sonho Vivo", r"Mantenha o Sonho"),
    ("Caminhos Antigos", r"Caminhos Antigos"),
    ("Vencendo Gigantes", r"Vencendo (os )?Gigantes|Derrubando Gigantes"),
    ("Quando Deus te Esconde", r"Deus Te? ?Esconde"),
]


def titulo_limpo(bruto):
    t = bruto.split("|")[0].strip()
    t = re.sub(r"[^\w\s,.:;!?()'\"-]", "", t).strip()
    t = re.sub(r"\s*\((?:[^)]*)\)\s*$", "", t).strip()
    letras = [c for c in t if c.isalpha()]
    if letras and sum(c.isupper() for c in letras) / len(letras) > 0.6:
        palavras = t.lower().split()
        t = " ".join(
            p if i and p in MINUSCULAS else p[:1].upper() + p[1:] for i, p in enumerate(palavras)
        )
    for a, b in TROCAS.items():
        t = t.replace(a, b)
    t = re.sub(r"\s+pt\.?\s*0?(\d)\b", lambda m: f" Parte {m[1]}", t, flags=re.I)
    t = re.sub(r"\s+prt\.?\s*0?(\d)\b", lambda m: f" Parte {m[1]}", t, flags=re.I)
    return re.sub(r"\s+-\s+Parte", " Parte", t).strip()


def local(bruto):
    if re.search(r"Curitiba", bruto, re.I):
        return "Get Church Curitiba"
    if re.search(r"Conf ", bruto):
        return "Conferência Vida Abundante"
    if re.search(r"Floripa|Florian", bruto, re.I):
        return "Get Church Floripa"
    return "Get Church"


def serie(titulo):
    for nome, pad in SERIES:
        if re.search(pad, titulo, re.I):
            return nome
    return None


def carregar():
    trans = comum.carregar_transcricoes()
    pregacoes = []
    for arq in sorted(comum.FICHAS_JSON.glob("*.json")):
        d = json.loads(arq.read_text(encoding="utf-8"))
        tr = trans[d["video_id"]]
        m = tr["meta"]
        id_baixo = d["video_id"].lower().strip("-_")
        slug = tr["stem"]
        if slug.endswith(id_baixo):
            slug = slug[: -len(id_baixo)].rstrip("-_")
        tmap = {p["t"]: p for p in tr["paras"]}
        titulo = titulo_limpo(m["titulo"])
        pregacoes.append(
            {
                **d,
                "publicado": m["publicado"],
                "duracao": m["duracao"],
                "views": int(m.get("views", 0) or 0),
                "titulo": titulo,
                "titulo_original": m["titulo"],
                "local": local(m["titulo"]),
                "serie": serie(titulo),
                "slug": slug,
                "ano": m["publicado"][:4],
                "transcricao": tr["arquivo"].removesuffix(".md"),
                "url": m["fonte"],
                "tmap": tmap,
            }
        )
    pregacoes.sort(key=lambda p: (p["publicado"], p["slug"]))
    return pregacoes


def nota(p):
    return f"{CEREBRO_REL}/notas_curso/{p['ano']}/{p['slug']}"


def wl(p, tabela=False):
    sep = "\\|" if tabela else "|"
    return f"[[{nota(p)}{sep}{p['titulo']}]]"


def link(p, t):
    par = p["tmap"].get(t)
    if not par:
        return t
    return f"[{t}]({par['url']})"


def ordem_ref(ref):
    r = comum.interpretar_ref(ref)
    return (comum.LIVROS.index(r["livro"]), r["cap"], r["v1"] or 0, r["v2"] or 0)


def ponto(s):
    return s if s[-1:] in "?!." else s + "."


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_ficha(p, todas, data):
    linhas = [
        "---",
        "tipo: ficha",
        "cerebro: raique-carmelo",
        f"titulo: {yaml_str(p['titulo'])}",
        f"publicado: {p['publicado']}",
        f"duracao: {p['duracao']}",
        f"views: {p['views']}",
        f"local: {p['local']}",
    ]
    if p["serie"]:
        linhas.append(f"serie: {yaml_str(p['serie'])}")
    if p["texto_base"]:
        linhas.append("texto_base: [" + ", ".join(yaml_str(x) for x in p["texto_base"]) + "]")
    linhas += [
        "temas: [" + ", ".join(p["temas"]) + "]",
        f"fonte: {p['url']}",
        f"atualizado: {data}",
        "---",
        "",
        f"# {p['titulo']}",
        "",
        f"{p['publicado']} · {p['duracao']} · {p['local']} · [ver no YouTube]({p['url']}) · [[{p['transcricao']}|transcrição]]",
        "",
    ]
    if not p["e_pregacao_dele"]:
        linhas += [f"> **Não é pregação dele.** Prega neste vídeo: {p['pregador']}. {p['qualidade'].get('obs', '')}", ""]
    if p["texto_base"]:
        linhas.append(f"**Texto-base:** {', '.join(p['texto_base'])}")
        linhas.append("")
    linhas += [f"**Tese:** {p['tese']}", "", p["resumo"], ""]
    if p["serie"]:
        outras = [q for q in todas if q["serie"] == p["serie"] and q is not p]
        if outras:
            linhas += ["**Série:** " + p["serie"] + ": " + ", ".join(wl(q) for q in outras), ""]
    temas = " · ".join(TEMAS[t] for t in p["temas"])
    linhas += [f"**Temas:** {temas}", ""]
    if p["movimentos"]:
        linhas += ["## Caminho da pregação", ""]
        linhas += [f"- {link(p, m['t'])} **{ponto(m['titulo'])}** {m['ideia']}" for m in p["movimentos"]]
        linhas.append("")
    if p["achados"]:
        linhas += ["## Detalhes que ele tira do texto", ""]
        for a in p["achados"]:
            ref = f"**{a['ref']}.** " if a.get("ref") else ""
            linhas.append(f"- {link(p, a['t'])} {ref}{a['observacao']} Conclusão: {a['conclusao']}")
        linhas.append("")
    if p["frases"]:
        linhas += ["## Frases", "", "★ marca a frase que ele mesmo destaca, repetindo ou mandando anotar.", ""]
        for f in sorted(p["frases"], key=lambda f: comum.segundos(f["t"])):
            marca = "★ " if f.get("destaque") else ""
            linhas.append(f"- {marca}\"{f['texto']}\" ({link(p, f['t'])})")
        linhas.append("")
    if p["historias"]:
        linhas += ["## Histórias e comparações", ""]
        for h in p["historias"]:
            linhas.append(f"- {link(p, h['t'])} **{h['titulo']}** ({h['tipo']}). {h['resumo']}")
        linhas.append("")
    if p["situacoes"]:
        linhas += ["## Para quem", ""]
        for s in p["situacoes"]:
            linhas.append(f"- **{SITUACOES[s['id']]}:** {s['nota']} ({link(p, s['t'])})")
        linhas.append("")
    if p["aplicacoes"]:
        linhas += ["## O que ele manda fazer", ""]
        linhas += [f"- {a}" for a in p["aplicacoes"]]
        linhas.append("")
    if p["passagens"]:
        linhas += ["## Passagens", "", "| Referência | Minuto | Como usa |", "|---|---|---|"]
        for x in sorted(p["passagens"], key=lambda x: comum.segundos(x["t"])):
            linhas.append(f"| {x['ref']} | {link(p, x['t'])} | {x['uso']} |")
        linhas.append("")
    if p["personagens"]:
        linhas += [f"**Personagens:** {', '.join(p['personagens'])}", ""]
    if p["apelo"]:
        linhas += ["## Como termina", "", f"{link(p, p['apelo']['t'])} {p['apelo']['resumo']}", ""]
    if p["cuidados"]:
        linhas += ["## Antes de citar", ""]
        linhas += [f"- {link(p, c['t'])} ({c['tipo']}) {c['nota']}" for c in p["cuidados"]]
        linhas.append("")
    mesmas = mesma_passagem(p, todas)
    if mesmas:
        linhas += ["## Mesma passagem em outras pregações", ""]
        linhas += [f"- {wl(q)} ({q['publicado']}): {', '.join(q['texto_base'])}" for q in mesmas]
        linhas.append("")
    fora = [b for b in p["fora_do_ensino"]]
    obs = p["qualidade"].get("obs")
    if fora or obs:
        linhas += ["## Sobre o vídeo", ""]
        if obs:
            linhas.append(f"- Legenda {p['qualidade'].get('legenda', '')}: {obs}")
        if fora:
            trechos = ", ".join(f"{link(p, b['ini'])} a {link(p, b['fim'])} ({b['tipo']})" for b in fora)
            linhas.append(f"- Fora do ensino: {trechos}")
        linhas.append("")
    return "\n".join(linhas).rstrip() + "\n"


def caps_base(p):
    caps = set()
    for tb in p["texto_base"]:
        r = comum.interpretar_ref(tb)
        caps.add((r["livro"], r["cap"]))
    return caps


def mesma_passagem(p, todas):
    meus = caps_base(p)
    return [q for q in todas if q is not p and meus & caps_base(q)]


def cabecalho(titulo, data, intro, tipo="indice"):
    return (
        f"---\ntipo: {tipo}\ncerebro: raique-carmelo\natualizado: {data}\n---\n\n# {titulo}\n\n"
        f"Voltar: [[{CEREBRO_REL}/PERFIL_E_FRAMEWORKS|perfil]] · [[{CEREBRO_REL}/CONSULTA_RAPIDA|consulta rápida]]\n\n{intro}\n\n"
    )


def idx_temas(pregs, data):
    txt = cabecalho(
        "Índice por tema",
        data,
        "Cada tema lista as pregações em que ele é central (entre os dois primeiros da ficha) e depois as que também tratam dele.",
    )
    contagem = collections.Counter(t for p in pregs for t in p["temas"])
    txt += "| Tema | Pregações |\n|---|---|\n"
    txt += "".join(f"| [[#{TEMAS[t]}]] | {n} |\n" for t, n in contagem.most_common())
    for t, _ in contagem.most_common():
        txt += f"\n## {TEMAS[t]}\n\n"
        centrais = [p for p in reversed(pregs) if t in p["temas"][:2]]
        outras = [p for p in reversed(pregs) if t in p["temas"][2:]]
        if centrais:
            txt += "**Central**\n\n" + "".join(f"- {p['publicado']} {wl(p)}: {p['tese']}\n" for p in centrais) + "\n"
        if outras:
            txt += "**Também trata**\n\n" + "".join(f"- {p['publicado']} {wl(p)}\n" for p in outras) + "\n"
    return txt


def idx_situacoes(pregs, data):
    txt = cabecalho(
        "Índice por situação de vida",
        data,
        "Para achar o que ele diz a quem está passando por algo. Cada linha traz a fala e o minuto para abrir no vídeo.",
    )
    por = collections.defaultdict(list)
    for p in pregs:
        for s in p["situacoes"]:
            por[s["id"]].append((p, s))
    txt += "".join(f"- [[#{SITUACOES[k]}]] ({len(v)})\n" for k, v in sorted(por.items(), key=lambda kv: -len(kv[1])))
    for k, v in sorted(por.items(), key=lambda kv: -len(kv[1])):
        txt += f"\n## {SITUACOES[k]}\n\n"
        for p, s in sorted(v, key=lambda x: x[0]["publicado"], reverse=True):
            txt += f"- {wl(p)} ({link(p, s['t'])}): {s['nota']}\n"
    return txt


def idx_versiculos(pregs, data):
    txt = cabecalho(
        "Índice por versículo",
        data,
        "Todas as passagens lidas ou citadas, na ordem da Bíblia. ◆ marca um detalhe que ele tira do texto. **Base** marca a passagem central da pregação. Só o nome do livro e o capítulo significa que ele tratou do capítulo como um todo.",
    )
    itens = collections.defaultdict(list)
    for p in pregs:
        for tb in p["texto_base"]:
            itens[tb].append((p, None, "Texto-base da pregação.", "base"))
        for x in p["passagens"]:
            if x["ref"] in p["texto_base"]:
                continue
            itens[x["ref"]].append((p, x["t"], x["uso"], "uso"))
        for a in p["achados"]:
            if a.get("ref"):
                itens[a["ref"]].append((p, a["t"], f"{a['observacao']} Conclusão: {a['conclusao']}", "achado"))
    por_livro = collections.defaultdict(lambda: collections.defaultdict(list))
    for ref, lista in itens.items():
        r = comum.interpretar_ref(ref)
        por_livro[r["livro"]][r["cap"]].append((ref, lista))
    livros = [l for l in comum.LIVROS if l in por_livro]
    def n_livro(l):
        return sum(len(x[1]) for c in por_livro[l].values() for x in c)
    txt += " · ".join(f"[[#{l}]] ({n_livro(l)})" for l in livros) + "\n"
    for l in livros:
        txt += f"\n## {l}\n"
        for cap in sorted(por_livro[l]):
            txt += f"\n### {l} {cap}\n\n"
            for ref, lista in sorted(por_livro[l][cap], key=lambda x: ordem_ref(x[0])):
                txt += f"**{ref}**\n\n"
                for p, t, texto, tipo in sorted(lista, key=lambda x: x[0]["publicado"], reverse=True):
                    marca = {"base": "**Base.** ", "achado": "◆ ", "uso": ""}[tipo]
                    minuto = f" ({link(p, t)})" if t else ""
                    txt += f"- {marca}{wl(p)}{minuto}: {texto}\n"
                txt += "\n"
    return txt


def idx_personagens(pregs, data):
    txt = cabecalho(
        "Índice por personagem bíblico",
        data,
        "Personagens com papel real na pregação. As pregações em que a pessoa aparece no texto-base vêm junto com as demais, da mais nova para a mais antiga.",
    )
    por = collections.defaultdict(list)
    for p in pregs:
        for n in p["personagens"]:
            por[n].append(p)
    ordem = sorted(por.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    txt += " · ".join(f"[[#{n}]] ({len(v)})" for n, v in ordem) + "\n"
    for n, v in ordem:
        txt += f"\n## {n}\n\n"
        txt += "".join(f"- {p['publicado']} {wl(p)}: {p['tese']}\n" for p in reversed(v))
    return txt


def agrupar_frases(pregs):
    grupos = []
    for p in pregs:
        for f in p["frases"]:
            tk = comum.tokens(f["texto"])
            chave = set(tk)
            achou = None
            for g in grupos:
                inter = len(chave & g["chave"])
                if inter / max(1, min(len(chave), len(g["chave"]))) < 0.8:
                    continue
                if comum.cobertura(tk, g["tokens"]) >= 0.8 or comum.cobertura(g["tokens"], tk) >= 0.8:
                    achou = g
                    break
            if achou:
                achou["ocorrencias"].append((p, f))
            else:
                grupos.append({"chave": chave, "tokens": tk, "texto": f["texto"], "ocorrencias": [(p, f)]})
    return grupos


def idx_frases(pregs, data):
    grupos = agrupar_frases(pregs)
    total = sum(len(g["ocorrencias"]) for g in grupos)
    txt = cabecalho(
        "Banco de frases",
        data,
        f"{total} falas dele, copiadas da legenda e conferidas contra a transcrição. ★ marca a frase que ele mesmo destacou. Antes de usar em público, ouça no vídeo: a legenda pode ter erro.",
    )
    repetidas = [g for g in grupos if len({o[0]["video_id"] for o in g["ocorrencias"]}) >= 2]
    repetidas.sort(key=lambda g: -len({o[0]["video_id"] for o in g["ocorrencias"]}))
    if repetidas:
        txt += "## As que voltam em mais de uma pregação\n\n"
        for g in repetidas:
            ons = ", ".join(
                f"{wl(p)} ({link(p, f['t'])})" for p, f in sorted(g["ocorrencias"], key=lambda o: o[0]["publicado"])
            )
            txt += f"- \"{g['texto']}\": {ons}\n"
        txt += "\n"
    por = collections.defaultdict(list)
    for g in grupos:
        p, f = g["ocorrencias"][0]
        por[p["temas"][0] if p["temas"] else "outros"].append((p, f))
    for t in sorted(por, key=lambda k: -len(por[k])):
        txt += f"## {TEMAS.get(t, 'Outros')}\n\n"
        for p, f in sorted(por[t], key=lambda x: (not x[1].get("destaque"), x[0]["publicado"])):
            marca = "★ " if f.get("destaque") else ""
            txt += f"- {marca}\"{f['texto']}\" ({wl(p)}, {link(p, f['t'])})\n"
        txt += "\n"
    return txt


def idx_historias(pregs, data):
    nomes = {
        "testemunho": "Testemunhos da vida dele",
        "ilustracao": "Causos e ilustrações",
        "analogia": "Comparações",
        "humor": "Humor",
    }
    txt = cabecalho(
        "Histórias, testemunhos e comparações",
        data,
        "O que ele conta para fazer a ideia entrar. Nomes de terceiros ficam de fora.",
    )
    por = collections.defaultdict(list)
    for p in pregs:
        for h in p["historias"]:
            por[h["tipo"]].append((p, h))
    for tipo, nome in nomes.items():
        if not por[tipo]:
            continue
        txt += f"## {nome} ({len(por[tipo])})\n\n"
        for p, h in sorted(por[tipo], key=lambda x: x[0]["publicado"], reverse=True):
            txt += f"- **{h['titulo']}** ({wl(p)}, {link(p, h['t'])}). {h['resumo']}\n"
        txt += "\n"
    return txt


def idx_cuidados(pregs, data):
    nomes = {
        "fato": "Fatos a conferir",
        "original": "Alegações sobre hebraico e grego",
        "doutrina": "Leituras dele que outros cristãos contestam",
        "conselho": "Conselhos com risco",
        "legenda": "Trechos incompreensíveis",
    }
    txt = cabecalho(
        "Antes de citar",
        data,
        "O que apareceu nas fichas como ponto a conferir. Registro de cautela, não crítica: pregação não é fonte verificada.",
    )
    por = collections.defaultdict(list)
    for p in pregs:
        for c in p["cuidados"]:
            por[c["tipo"]].append((p, c))
    for tipo, nome in nomes.items():
        if not por[tipo]:
            continue
        txt += f"## {nome} ({len(por[tipo])})\n\n"
        for p, c in sorted(por[tipo], key=lambda x: x[0]["publicado"], reverse=True):
            txt += f"- {wl(p)} ({link(p, c['t'])}): {c['nota']}\n"
        txt += "\n"
    return txt


def mapa_pregacoes(pregs, data):
    dele = [p for p in pregs if p["e_pregacao_dele"]]
    txt = (
        f"---\ntipo: indice\ncerebro: raique-carmelo\natualizado: {data}\n---\n\n# Mapa das pregações\n\n"
        f"Voltar: [[{CEREBRO_REL}/PERFIL_E_FRAMEWORKS|perfil]] · [[{CEREBRO_REL}/CONSULTA_RAPIDA|consulta rápida]]\n\n"
        f"{len(dele)} pregações dele, da mais nova para a mais antiga. Cada título abre a ficha; a ficha abre o vídeo no minuto e a transcrição.\n\n"
    )
    series = collections.defaultdict(list)
    for p in pregs:
        if p["serie"]:
            series[p["serie"]].append(p)
    if series:
        txt += "## Séries e sequências\n\n"
        for nome, lista in series.items():
            txt += f"- **{nome}:** " + " · ".join(wl(p) for p in lista) + "\n"
        txt += "\n"
    txt += "## Mais vistas\n\n"
    for p in sorted(dele, key=lambda p: -p["views"])[:10]:
        txt += f"- {wl(p)} ({p['views']:,} views)\n".replace(",", ".")
    txt += "\n"
    for ano in sorted({p["ano"] for p in pregs}, reverse=True):
        lista = [p for p in reversed(pregs) if p["ano"] == ano]
        txt += f"## {ano} ({len(lista)})\n\n| Data | Pregação | Texto-base | Tese |\n|---|---|---|---|\n"
        for p in lista:
            base = ", ".join(p["texto_base"]) or "sem texto único"
            txt += f"| {p['publicado']} | {wl(p, True)} | {base} | {p['tese'].replace('|', '/')} |\n"
        txt += "\n"
    return txt


CITA = re.compile(r"\{\{([\w-]+)@([0-9:]+)\}\}")


def render_framework(arq, pregs, data, erros):
    """Troca os códigos {{id@minuto}} por links e confere cada citação."""
    por_id = {p["video_id"]: p for p in pregs}
    bruto = arq.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", bruto, re.S)
    corpo = bruto[m.end():] if m else bruto
    for q, vid, t in re.findall(r'"([^"]{12,})"\s*\{\{([\w-]+)@([0-9:]+)\}\}', corpo):
        if vid in por_id:
            _, nota_q = comum.localizar_frase(q, list(por_id[vid]["tmap"].values()), t)
            if nota_q < 0.85:
                erros.append(f"{arq.name}: citação não confere em {vid}@{t}: {q[:60]!r}")

    def troca(x):
        vid, t = x[1], x[2]
        p = por_id.get(vid)
        if not p or t not in p["tmap"]:
            erros.append(f"{arq.name}: código inválido {x[0]}")
            return x[0]
        return f"([{p['titulo']}, {t}]({p['tmap'][t]['url']}))"

    corpo = CITA.sub(troca, corpo)
    if "—" in corpo:
        erros.append(f"{arq.name}: tem travessão")
    titulo = re.search(r"^# (.+)$", corpo, re.M)[1]
    cab = (
        f"---\ntipo: nota\ncurso: pregacoes-raique-carmelo-youtube\ntema: {titulo}\natualizado: {data}\n---\n\n"
    )
    return cab + corpo.lstrip()


def gravar(rel, conteudo, contagem):
    alvo = comum.RAIZ / rel
    alvo.parent.mkdir(parents=True, exist_ok=True)
    tira = lambda s: re.sub(r"^atualizado: .*$", "", s, flags=re.M)
    if alvo.exists() and tira(alvo.read_text(encoding="utf-8")) == tira(conteudo):
        return
    alvo.write_text(conteudo, encoding="utf-8")
    contagem["gravados"] += 1


def main():
    data = datetime.datetime.now(zoneinfo.ZoneInfo("America/Sao_Paulo")).date().isoformat()
    if "--data" in sys.argv:
        data = sys.argv[sys.argv.index("--data") + 1]
    pregs = carregar()
    contagem = collections.Counter()
    esperados = set()
    for p in pregs:
        rel = f"{nota(p)}.md"
        esperados.add(rel)
        gravar(rel, render_ficha(p, pregs, data), contagem)
    dele = [p for p in pregs if p["e_pregacao_dele"]]
    gravar(f"{CEREBRO_REL}/notas_curso/00-mapa-das-pregacoes.md", mapa_pregacoes(pregs, data), contagem)
    gravar(f"{CEREBRO_REL}/indices/por-tema.md", idx_temas(dele, data), contagem)
    gravar(f"{CEREBRO_REL}/indices/por-situacao.md", idx_situacoes(dele, data), contagem)
    gravar(f"{CEREBRO_REL}/indices/por-versiculo.md", idx_versiculos(dele, data), contagem)
    gravar(f"{CEREBRO_REL}/indices/por-personagem.md", idx_personagens(dele, data), contagem)
    gravar(f"{CEREBRO_REL}/indices/frases.md", idx_frases(dele, data), contagem)
    gravar(f"{CEREBRO_REL}/indices/historias.md", idx_historias(dele, data), contagem)
    gravar(f"{CEREBRO_REL}/indices/antes-de-citar.md", idx_cuidados(dele, data), contagem)
    erros = []
    for arq in sorted((comum.CEREBRO / "dados/frameworks").glob("*.md")):
        gravar(f"{CEREBRO_REL}/frameworks/{arq.name}", render_framework(arq, pregs, data, erros), contagem)
    for e in erros:
        print("ERRO", e)
    print(f"{len(pregs)} fichas lidas, {contagem['gravados']} arquivos gravados, {len(erros)} erros de framework")


if __name__ == "__main__":
    main()
