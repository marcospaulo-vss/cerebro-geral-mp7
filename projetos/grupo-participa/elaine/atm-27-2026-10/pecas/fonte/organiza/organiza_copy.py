# Organiza as copies do ATM 2 (Dra. Elaine) num arquivo por peça, no mesmo modelo da planilha:
# copy/<canal>/<n-etapa>/<data>_<hora>_<código>_<nome>.md, com índice geral em copy/README.md e um por canal.
# Fontes: planilha (dados da linha), templates da Infobip (texto exato da API), HTML dos e-mails, MDs de grupo.
import json, os, re, html, unicodedata, sys

ORG = os.environ.get("ORG_DIR", os.path.dirname(os.path.abspath(__file__)))  # pasta de trabalho com o retrato da planilha e dos templates
PROJ = "/Users/admcsm/orca/cerebro-geral-mp7/projetos/grupo-participa/elaine/atm-27-2026-10"
C = PROJ + "/copy"
G = "https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw/"
HOJE = "2026-10-28"
TPL = json.load(open(f"{ORG}/tpls.json"))
DOCS = json.load(open(f"{ORG}/docs_novos.json")) if os.path.exists(f"{ORG}/docs_novos.json") else {}  # docs por etapa no Drive (sobe_drive.py)
ANT = "_antigos"  # onde ficam os MDs consolidados de antes (fonte)

ETAPAS = {"REATIVAÇÃO": ("1-reativacao", "1 · Reativação"), "METEÓRICO": ("2-meteorico", "2 · Meteórico"),
          "LIVE 27/10": ("3-live-27-10-cancelada", "3 · Live de 27/10 (cancelada)"), "REMARCAÇÃO": ("4-remarcacao", "4 · Remarcação"),
          "LIVE 28/10": ("5-live-28-10", "5 · Live de 28/10 (hoje)"), "RECUPERAÇÃO": ("6-recuperacao", "6 · Recuperação do grupo"),
          "AUTOMÁTICO": ("7-automatico", "7 · Automático")}
ICONE = {"ENVIADA": "✅ ENVIADA", "PENDENTE": "⏳ PENDENTE", "CANCELADA": "⚫ CANCELADA", "AGENDADA": "⏰ AGENDADA"}
CANAL = {"API": ("api", "API · WhatsApp (Infobip)"), "E-MAIL": ("email", "E-mail (ActiveCampaign)"), "GRUPO": ("grupo", "Grupos de WhatsApp (SendFlow)")}

def slug(s, n=48):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].strip("-")

def url_de(f):
    m = re.search(r'HYPERLINK\("([^"]+)"', f or ""); return m.group(1) if m else ""

def arte_de(*fs):
    for f in fs:
        m = re.search(r'raw/([^"]+\.jpg)', f or "")
        if m: return m.group(1)
    return ""

def ler(p): return open(p, encoding="utf-8").read()

def secao(arq, inicio):
    """Trecho de um MD que começa no cabeçalho que contém `inicio`, até o próximo cabeçalho do mesmo nível ou acima."""
    linhas = ler(arq).split("\n")
    for i, l in enumerate(linhas):
        m = re.match(r"^(#+) ", l)
        if m and inicio in l:
            nv = len(m.group(1)); fim = len(linhas)
            for j in range(i + 1, len(linhas)):
                m2 = re.match(r"^(#+) ", linhas[j])
                if m2 and len(m2.group(1)) <= nv: fim = j; break
            return "\n".join(linhas[i + 1:fim]).strip()
    raise SystemExit(f"seção não achada: {inicio} em {arq}")

def linha_tabela(arq, codigo):
    for l in ler(arq).split("\n"):
        if l.startswith(f"| {codigo} "):
            cel = [c.strip() for c in l.strip().strip("|").split("|")]; return cel
    raise SystemExit(f"linha não achada: {codigo} em {arq}")

def html_txt(p):
    s = ler(p)
    s = re.sub(r"(?is)<(style|head|script)[^>]*>.*?</\1>", "", s)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s); s = re.sub(r"(?i)</(p|div|h\d|tr|li|table)>", "\n\n", s)
    s = re.sub(r'(?is)<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f"{re.sub('<[^>]+>', '', m.group(2)).strip()} [{m.group(1)}]", s)
    s = re.sub(r"<[^>]+>", "", s); s = html.unescape(s)
    s = re.sub(r"[ \t\xa0]+", " ", s); s = re.sub(r"\n\s*\n+", "\n\n", s)
    return "\n".join(l.strip() for l in s.strip().split("\n"))

def tpl_md(nome):
    t = TPL.get(nome)
    if not t: return f"Template `{nome}` não encontrado na Infobip."
    s = t["s"]; out = [f"**Template `{nome}`** · categoria {t['cat']} · {t['status']}", ""]
    if s.get("header"): out.append(f"Cabeçalho: {s['header'].get('format', '').lower().replace('image', 'imagem')}")
    out += ["", "```", s.get("body", {}).get("text", ""), "```", ""]
    if s.get("footer"): out.append(f"- Rodapé: {s['footer']['text']}")
    for b in s.get("buttons", []):
        out.append(f"- Botão: **{b['text']}**" + (f" → {b['url']}" if b.get("url") else " (resposta rápida)"))
    return "\n".join(out)

# ---------- fontes de grupo (código da planilha → onde está a copy) ----------
V2, V3, RM, RG = f"{C}/grupo/{ANT}/dia-da-live-v2.md", f"{C}/grupo/{ANT}/dia-da-live-v3.md", f"{C}/grupo/{ANT}/remarcacao-28-10.md", f"{C}/grupo/{ANT}/regua.md"
def gi_v2(cod): c = linha_tabela(V2, cod); return f"Arte: `{c[2]}`\n\n```\n{c[3]}\n```"
GRUPO_FONTE = {
    "GA1": lambda: secao(RG, "## GA1 "), "GA2": lambda: secao(RG, "## GA2 "), "GA3": lambda: secao(RG, "## GA3 "),
    "GA4": lambda: secao(RG, "## GA4 "), "GA5": lambda: secao(RG, "## GA5 "),
    "GA6": lambda: secao(V2, "### GA6 "), "GI1": lambda: gi_v2("GI1"),
    "GI2": lambda: secao(V3, "GI12"), "GA7": lambda: secao(V3, "GA14"), "GI3": lambda: secao(V3, "GI14"),
    "GI4": lambda: secao(V3, "GI16"), "GA8": lambda: secao(V3, "GA1830"), "GI5": lambda: secao(V3, "GI1830"),
    "GI6": lambda: secao(V3, "GI19"), "GI7": lambda: gi_v2("GI4"), "GA9": lambda: secao(V3, "GA1930"),
    "GI8": lambda: gi_v2("GI5"), "GI9": lambda: gi_v2("GI6"),
    "GI-RM1": lambda: secao(RM, "GI-RM1"), "GI-RM2": lambda: secao(RM, "GI-RM2"), "GA-RM1": lambda: secao(RM, "GA-RM1"),
    "Ações-RM": lambda: secao(RM, "Foto e descrição"),
    "Boas-vindas": lambda: "\n".join(ler(f"{C}/onboarding/grupo.md").split("\n")[13:]).strip(),
}
# régua de 28/10: mesma copy da peça equivalente de 27/10, com a data trocada antes de enviar
EQUIV_28 = {"GA10": "GA6", "GI10": "GI1", "GI11": "GI2", "GA11": "GA7", "GI12": "GI4", "GA12": "GA8", "GI13": "GI5",
            "GI14": "GI6", "GI15": "GI7", "GA13": "GA9", "GI16": "GI8", "GI17": "GI9"}

# ---------- fontes de e-mail ----------
H = f"{C}/email/html"
EMAIL_HTML = {"E1": "e1", "E2": "e2", "E3": "e3", "E4": "e4", "E5": "e5_v2", "E5-I": "e5i_v2", "E6": "e6_v2",
              "E7-N": "e7n_v2", "E7-I": "e7i_v2", "E8": "e8_v2", "E-RM1": "erm1", "E-RM1-I": "erm1i",
              # 28/10: a mesma copy aprovada pela Ana para 27/10 (o texto não cita data, só "hoje")
              "E10": "e10", "E10-I": "e10i", "E11": "e11", "E12-N": "e12n", "E12-I": "e12i", "E13": "e13"}
REAT = f"{C}/email/{ANT}/reativacao.md"; DV2 = f"{C}/email/{ANT}/dia-da-live-v2.md"
def assuntos_email(cod):
    try:
        if cod in ("E1", "E2", "E3"):
            s = secao(REAT, f"## {cod} ·"); a = re.search(r"- Assuntos: (.*)", s).group(1); p = re.search(r"- Pré-cabeçalho: (.*)", s).group(1); return a, p
        if cod in ("E5", "E6", "E7-N", "E5-I", "E7-I", "E8"):
            c = linha_tabela(DV2, cod); return c[3], c[4]
    except SystemExit: pass
    return "", ""

def codigo(peca):
    return re.split(r" v\d| · ", peca)[0].strip()

def bloco_meta(d):
    rows = [("Canal", d["canal"]), ("Etapa", d["etapa"]), ("Data e hora", d["quando"]), ("Público", d["publico"]), ("Status", d["status"])]
    rows += [(k, v) for k, v in d.get("extra", []) if v]
    if d.get("link"): rows.append(("Link da mensagem", d["link"]))
    if d.get("doc"): rows.append(("Copy no Google Docs", f"[abrir]({d['doc']})"))
    if d.get("doc_antigo") and d["doc_antigo"] != d.get("doc"): rows.append(("Doc de revisão (antigo)", f"[abrir]({d['doc_antigo']})"))
    rows.append(("Linha na planilha", d["linha"]))
    return "| | |\n|---|---|\n" + "\n".join(f"| {k} | {str(v).replace('|', '·')} |" for k, v in rows)

def escreve(canal, d, corpo):
    pasta = f"{C}/{CANAL[canal][0]}/{d['pasta']}"; os.makedirs(pasta, exist_ok=True)
    arq = f"{pasta}/{d['arquivo']}"
    arte = f"\n\n## Arte\n\n![{d['arte']}]({G}{d['arte']})\n\n`{d['arte']}` · [abrir]({G}{d['arte']})" if d.get("arte") else ""
    obs = f"\n\n## Observação\n\n{d['obs']}" if d.get("obs") else ""
    txt = f"---\ntipo: copy\nprojeto: sem-atm-27-2026-10\ncanal: {CANAL[canal][0]}\netapa: {d['pasta']}\nstatus: {d['st']}\natualizado: {HOJE}\n---\n\n# {d['titulo']}\n\n{bloco_meta(d)}\n\n## Copy\n\n{corpo.strip()}{arte}{obs}\n"
    open(arq, "w", encoding="utf-8").write(txt)
    return os.path.relpath(arq, C)

def linhas(t):
    v = json.load(open(f"{ORG}/{t}_v.json"))["r"]; f = json.load(open(f"{ORG}/{t}_f.json"))["r"]
    for n, (x, y) in enumerate(zip(v, f), 1):
        if len(x) > 9 and x[9] in ICONE: yield n, x + [""] * 32, y + [""] * 32

IDX = []
def registra(canal, d, rel): IDX.append((canal, d, rel))

def base(canal, n, x, y, hora_txt=None):
    et = ETAPAS[x[0]]; cod = codigo(x[3]); data = x[1]
    m = re.match(r"(\d\d)/(\d\d)", data); dd = f"2026-{m.group(2)}-{m.group(1)}" if m else "2026-10-22"
    hh = re.sub(r"\D", "", x[2])[:4] if re.match(r"\d", x[2]) else (slug(x[2], 12) or "automatico")
    nome = x[3].split(" · ", 1)[1] if " · " in x[3] else x[3]
    real = f" · saiu às {x[7]}" if x[7] and re.sub(r"\D", "", x[7])[:4] != re.sub(r"\D", "", x[2])[:4] else ""
    return {"pasta": et[0], "etapa": et[1], "canal": CANAL[canal][1], "cod": cod, "titulo": x[3], "st": x[9], "status": ICONE[x[9]],
            "quando": f"{data} · {x[2]}{real}", "publico": x[5], "link": url_de(y[4]) or (x[4] if x[4].startswith("http") else ""),
            "doc": (DOCS.get(f"{canal} linha {n}", {}).get("url", "").split("?")[0]) or url_de(y[6]), "doc_antigo": url_de(y[6]), "linha": f"{canal}, linha {n}", "arquivo": f"{dd}_{hh}_{slug(cod, 12)}_{slug(nome, 40)}.md"}

def api():
    for n, x, y in linhas("API"):
        d = base("API", n, x, y)
        nomes = []
        for nm in re.findall(r"(?<![a-z0-9])([a-z0-9]+_u\d)(?!\d)", x[3] + " " + x[22]):
            full = nm if nm.startswith("sem_") else "sem_atm_27_2026_10_" + nm
            if full not in nomes: nomes.append(full)
        if "insc_u1 / insc_u2" in x[22]: nomes = ["sem_atm_27_2026_10_insc_u1", "sem_atm_27_2026_10_insc_u2"]
        rem = "final 1864 (Dra. Elaine)" if "1864" in x[22] else ("final 2976" if "2976" in x[22] else "")
        d["extra"] = [("Template", ", ".join(f"`{t.split('2026_10_')[1]}`" for t in nomes)), ("Remetente", rem),
                      ("Enviados", x[10] if x[9] == "ENVIADA" else ""), ("Custo", x[23] if x[9] != "CANCELADA" else "R$ 0 (cancelado)")]
        d["arte"] = arte_de(y[29], y[30])
        if not d["arte"] and x[0] == "LIVE 28/10":
            d["arte"] = "sem_atm_27_rm1iv3.jpg" if "Inscritos" in x[5] else "sem_atm_27_rm1v3.jpg"
        corpo = "\n\n---\n\n".join(tpl_md(t) for t in nomes) if nomes else "A escrever (aguarda o checkout do Arthur)."
        d["obs"] = x[24]
        registra("API", d, escreve("API", d, corpo))

def email():
    for n, x, y in linhas("E-MAIL"):
        d = base("E-MAIL", n, x, y); cod = d["cod"]
        a, p = (x[20], x[21]) if x[20] else assuntos_email(cod)
        d["extra"] = [("Assuntos (A / B / C)", a), ("Pré-cabeçalho", p), ("Campanha no AC", x[22]), ("Enviados", x[10])]
        if cod in EMAIL_HTML:
            hp = f"{H}/{EMAIL_HTML[cod]}.html"; corpo = f"Texto do HTML que foi para o ActiveCampaign (`copy/email/html/{EMAIL_HTML[cod]}.html`):\n\n```\n{html_txt(hp)}\n```"
        elif x[0] == "AUTOMÁTICO":
            corpo = f"Teste A/B/C (só muda o botão). Texto da versão A (`copy/onboarding/html/onboarding_a.html`):\n\n```\n{html_txt(C + '/onboarding/html/onboarding_a.html')}\n```\n\nDetalhes das três versões: `copy/onboarding/email.md`."
        elif cod == "E9":
            corpo = "Rascunho no Google Docs (link acima). Sai no pitch, com o link do checkout do Arthur."
        else:
            corpo = "A escrever: régua de 27/10 com a data nova (quarta, 28/10). Aguarda o ok do Marcos Paulo."
        d["obs"] = x[24]
        registra("E-MAIL", d, escreve("E-MAIL", d, corpo))

def grupo():
    for n, x, y in linhas("GRUPO"):
        d = base("GRUPO", n, x, y); cod = d["cod"]
        d["extra"] = [("Sobre o quê", x[10]), ("Formato", x[11]), ("Conta no SendFlow", x[12])]
        d["arte"] = arte_de(y[13], y[14])
        if cod.startswith("Ação") or cod.startswith("Ações"):
            d["arquivo"] = d["arquivo"].replace(f"_{slug(cod, 12)}_", "_acao_")
            corpo = secao(RM, "Foto e descrição") if x[0] == "REMARCAÇÃO" else f"```\n{x[10]}\n```"
        elif cod in EQUIV_28:
            base27 = EQUIV_28[cod]
            corpo = f"> Copy aprovada pela Ana para o **{base27}** de 27/10, sem nenhuma mudança: o texto não cita data (fala \"hoje\" e \"19h30\"). Só a arte mudou: a mesma, com 28/10.\n\n{re.sub(r'(?m)^Arte: `[^`]*`', f'Arte: `{d["arte"].removesuffix(".jpg")}`', GRUPO_FONTE[base27]())}"
        elif cod in GRUPO_FONTE: corpo = GRUPO_FONTE[cod]()
        elif cod == "GI18": corpo = "A escrever com o checkout do Arthur (Sessão de Viabilidade)."
        else: raise SystemExit(f"sem fonte: {cod}")
        d["obs"] = x[15]
        registra("GRUPO", d, escreve("GRUPO", d, corpo))

def indices():
    cab = "| Etapa | Data e hora | Peça | Público | Status | Copy (GitHub) | Google Docs |\n|---|---|---|---|---|---|---|"
    def lin(d, rel, base_rel):
        doc = f"[abrir]({d['doc']})" if d.get("doc") else "—"
        pub = d["publico"].split(" ")[0]
        return f"| {d['etapa'].split(' · ')[0]} | {d['quando'].split(' · saiu')[0]} | {d['titulo'].replace('|', '·')} | {pub} | {d['status']} | [{os.path.basename(rel)}]({os.path.relpath(rel, base_rel)}) | {doc} |"
    geral = [f"---\ntipo: indice\nprojeto: sem-atm-27-2026-10\natualizado: {HOJE}\n---\n",
             "# Copies do ATM 2 da Dra. Elaine · índice",
             "",
             "No Drive: [00 · ÍNDICE POR ETAPA](https://docs.google.com/document/d/19b4URN7X7RhpYh2m6HkQ7iOJtzr-6JkCZuaKneVYuzs/edit), na pasta [00 · POR ETAPA](https://drive.google.com/drive/folders/1ZekcKeOvVTXRVNpA-gMyMXEYxP3fLsB5) dentro de 01.4.1 - MENSAGERIA (um Google Doc por peça, mesma árvore daqui). Na planilha, a coluna COPY de cada linha abre o doc da peça.",
             "",
             "Mesmo modelo da planilha de mensageria (abas API, E-MAIL e GRUPO): **canal → etapa → um arquivo por peça**, com o nome `data_hora_código_nome.md`. O código da peça (M1, H1-I, GA6, E-RM1…) é o mesmo da coluna PEÇA da planilha.",
             "",
             "```\ncopy/\n  api/     1-reativacao · 2-meteorico · 3-live-27-10-cancelada · 4-remarcacao · 5-live-28-10 · 6-recuperacao · 7-automatico\n  email/   (mesmas etapas) + html/ (o HTML que vai para o AC)\n  grupo/   (mesmas etapas) + imagens/\n  onboarding/  confirmação de inscrição (API, e-mail e grupo) com as variações A/B/C\n  <canal>/_antigos/  os arquivos consolidados de antes (só consulta)\n```",
             "",
             "Cada arquivo traz: canal, etapa, data e hora, público (🟠 não inscrito · 🟢 inscrito), status, template ou assunto, link, arte, link do Google Docs e a linha da planilha. API: texto exato do template aprovado na Infobip. E-mail: texto do HTML enviado. Grupo: a mensagem como vai no SendFlow.",
             ""]
    for canal in ("API", "E-MAIL", "GRUPO"):
        cd = CANAL[canal][0]; its = [(d, r) for c, d, r in IDX if c == canal]
        ordem = sorted(its, key=lambda t: (t[0]["pasta"], t[0]["arquivo"]))
        geral += [f"## {CANAL[canal][1]}", "", f"Índice do canal: [{cd}/README.md]({cd}/README.md)", "", cab] + [lin(d, r, ".") for d, r in ordem] + [""]
        ci = [f"---\ntipo: indice\nprojeto: sem-atm-27-2026-10\natualizado: {HOJE}\n---\n", f"# {CANAL[canal][1]} · copies por etapa", "", "Voltar: [índice geral](../README.md)", ""]
        for et in sorted({d["pasta"] for d, r in its}):
            ee = [(d, r) for d, r in ordem if d["pasta"] == et]
            ci += [f"## {ee[0][0]['etapa']}", "", cab] + [lin(d, r, cd) for d, r in ee] + [""]
        open(f"{C}/{cd}/README.md", "w", encoding="utf-8").write("\n".join(ci))
    open(f"{C}/README.md", "w", encoding="utf-8").write("\n".join(geral))

if __name__ == "__main__":
    api(); email(); grupo(); indices()
    json.dump([{"canal": c, **{k: v for k, v in d.items()}, "rel": r} for c, d, r in IDX], open(f"{ORG}/indice.json", "w"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(len(IDX), "peças", Counter((c, d["pasta"]) for c, d, r in IDX))
