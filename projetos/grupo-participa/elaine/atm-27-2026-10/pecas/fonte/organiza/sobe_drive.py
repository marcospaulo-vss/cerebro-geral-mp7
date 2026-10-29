# Sobe um Google Doc por peça para o Drive, na árvore "00 · POR ETAPA" (etapa → canal), a partir dos MDs de copy/.
# Guarda os links em docs_novos.json (chave: "CANAL linha N"). uso: python3 sobe_drive.py [--teste]
import json, os, re, html, subprocess, sys
ORG = os.environ.get("ORG_DIR", os.path.dirname(os.path.abspath(__file__)))
C = "/Users/admcsm/orca/cerebro-geral-mp7/projetos/grupo-participa/elaine/atm-27-2026-10/copy"
PL = "/Users/admcsm/orca/cerebro-geral-mp7/automacao/planilha-local/planilha.py"
RAIZ = "1ZekcKeOvVTXRVNpA-gMyMXEYxP3fLsB5"
NOME_ETAPA = {"1-reativacao": "1 · REATIVAÇÃO", "2-meteorico": "2 · METEÓRICO", "3-live-27-10-cancelada": "3 · LIVE 27-10 (CANCELADA)",
              "4-remarcacao": "4 · REMARCAÇÃO", "5-live-28-10": "5 · LIVE 28-10 (HOJE)", "8-live-29-10": "8 · LIVE 29-10 (HOJE)", "6-recuperacao": "6 · RECUPERAÇÃO DO GRUPO", "7-automatico": "7 · AUTOMÁTICO"}
NOME_CANAL = {"API · WhatsApp (Infobip)": "API", "E-mail (ActiveCampaign)": "E-MAIL", "Grupos de WhatsApp (SendFlow)": "GRUPO"}

def ponte(*a):
    r = subprocess.run(["python3", PL, *a], capture_output=True, text=True, timeout=300)
    try: return json.loads(r.stdout)
    except Exception: return {"ok": False, "erro": r.stdout[:300] + r.stderr[:300]}

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"!\[[^\]]*\]\(([^)]+)\)", r'<img src="\1" width="420">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"(?<![\"'>=])(https?://[^\s<|]+)", r'<a href="\1">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s); s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s

def md_html(md):
    md = re.sub(r"(?s)^---.*?---\n", "", md)
    out, i, L = [], 0, md.split("\n")
    while i < len(L):
        l = L[i]
        if l.startswith("```"):
            j = i + 1; buf = []
            while j < len(L) and not L[j].startswith("```"): buf.append(L[j]); j += 1
            body = "<br>".join(html.escape(b) if b.strip() else "&nbsp;" for b in buf)
            out.append(f'<table border="1" cellpadding="10" style="border-collapse:collapse;width:100%"><tr><td style="background:#F3F4F6;font-family:Arial">{body}</td></tr></table>'); i = j + 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(L) and L[i].startswith("|"):
                cel = [c.strip() for c in L[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-*", c) for c in cel): rows.append(cel)
                i += 1
            rows = [r for r in rows if any(r)]
            out.append('<table border="1" cellpadding="6" style="border-collapse:collapse">' + "".join(
                "<tr>" + "".join(f'<td style="{"background:#FFEDD5;font-weight:bold;" if k == 0 else ""}">{inline(c)}</td>' for k, c in enumerate(r)) + "</tr>" for r in rows) + "</table>")
            continue
        m = re.match(r"^(#+) (.*)", l)
        if m: out.append(f"<h{len(m.group(1))}>{inline(m.group(2))}</h{len(m.group(1))}>")
        elif l.startswith("> "): out.append(f'<p style="color:#9A3412"><i>{inline(l[2:])}</i></p>')
        elif l.startswith("- "): out.append(f"<p>• {inline(l[2:])}</p>")
        elif l.strip(): out.append(f"<p>{inline(l)}</p>")
        i += 1
    h = '<html><head><meta charset="utf-8"></head><body style="font-family:Arial">' + "\n".join(out) + "</body></html>"
    return "".join(f"&#{ord(ch)};" if ord(ch) > 127 else ch for ch in h)  # a ponte perde emoji de 4 bytes: tudo vira entidade

def main():
    idx = json.load(open(f"{ORG}/indice.json"))
    teste = "--teste" in sys.argv
    if teste: idx = idx[:1]
    pastas = json.load(open(f"{ORG}/pastas.json")) if os.path.exists(f"{ORG}/pastas.json") else {}
    feitos = json.load(open(f"{ORG}/docs_novos.json")) if os.path.exists(f"{ORG}/docs_novos.json") else {}
    for it in idx:
        chave = it["linha"].replace(", linha ", " linha ")
        if chave in feitos and not teste: continue
        pe = pastas.get(it["pasta"]) or ponte("pasta", RAIZ, NOME_ETAPA[it["pasta"]])["r"]; pastas[it["pasta"]] = pe
        kc = f'{it["pasta"]}/{it["canal"]}'
        pc = pastas.get(kc) or ponte("pasta", pe, NOME_CANAL[it["canal"]])["r"]; pastas[kc] = pc
        json.dump(pastas, open(f"{ORG}/pastas.json", "w"), indent=1)
        md = open(f'{C}/{it["rel"]}', encoding="utf-8").read()
        h = md_html(md); hp = f"{ORG}/tmp_doc.html"; open(hp, "w", encoding="utf-8").write(h)
        m = re.match(r"(\d{4})-(\d\d)-(\d\d)_([^_]+)_", os.path.basename(it["rel"]))
        quando = f"{m.group(3)}-{m.group(2)} {m.group(4)}" if m else ""
        nome = f"{NOME_CANAL[it['canal']]} · " + f'{it["titulo"][:70]} · {quando} · {it["st"]}'.replace("/", "-")
        nome = re.sub(r"[\U00010000-\U0010FFFF\uFE0F]", "", nome).replace("  ", " ")
        r = ponte("doc_html", pc, nome, hp, "--substituir")
        if not r.get("ok"): print("ERRO", chave, r); continue
        feitos[chave] = {"id": r["r"]["id"], "url": r["r"]["webViewLink"], "nome": nome, "pasta": pc}
        json.dump(feitos, open(f"{ORG}/docs_novos.json", "w"), ensure_ascii=False, indent=1)
        print("ok", chave, nome[:60])
    print(len(feitos), "docs")

if __name__ == "__main__":
    main()
