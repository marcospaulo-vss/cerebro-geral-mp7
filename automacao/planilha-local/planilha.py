#!/usr/bin/env python3
# uso: planilha.py abas <id>
#      planilha.py ler <id> "<Aba!A1:C10>"
#      planilha.py formulas <id> "<Aba!A1:C10>"
#      planilha.py gravar <id> "<Aba!A1:C2>" '<json [[...],[...]]>'
#      planilha.py anexar <id> <Aba> '<json [[...]]>'
#      planilha.py limpar <id> "<Aba!A1:C10>"
#      planilha.py formatar <id> <Aba> '<json {"zerar","regras":[{r,fundo,cor,negrito,tam,mesclar,quebra,v,h,borda}],"alturas","larguras","congelar"}>'
#      planilha.py lote <id> '<json [requests do batchUpdate da API do Sheets]>'   (acesso total)
#      planilha.py meta <id> ["<fields>"]                 (abas, ids, mesclas, validações, proteções)
#      planilha.py valores <id> '<json [{"range","values"}]>' (grava como se digitado: fórmulas, datas, números)
#      planilha.py pasta <idPastaPai> "<nome>"            (Drive: cria ou acha a pasta)
#      planilha.py subir_url <idPasta> "<nome.jpg>" <url> (Drive: sobe o arquivo do link)
#      planilha.py doc_html <idPasta> "<nome do doc>" <arquivo.html> [--substituir] (Drive: Google Doc a partir do HTML)
#      planilha.py doc_trocar <idDoc> "<texto>" "<novo>"   (troca no próprio Doc, mantém id e comentários; devolve quantas)
# Config em ~/.config/planilha/ponte: 1ª linha a URL do app da web, 2ª a chave.
import json, os, sys, urllib.request
url, chave = open(os.path.expanduser(os.environ.get("PLANILHA_PONTE", "~/.config/planilha/ponte"))).read().split()[:2]
op, sid = sys.argv[1], sys.argv[2]
p = {"chave": chave, "op": op, "id": sid}
if op == "pasta": p["pai"], p["nome"] = sid, sys.argv[3]
if op == "subir_url": p["pasta"], p["nome"], p["url"] = sid, sys.argv[3], sys.argv[4]
if op == "doc_html": p["pasta"], p["nome"], p["html"], p["substituir"] = sid, sys.argv[3], open(sys.argv[4]).read(), "--substituir" in sys.argv
if op in ("ler", "formulas", "limpar", "gravar"): p["intervalo"] = sys.argv[3]
if op == "gravar": p["valores"] = json.loads(sys.argv[4])
if op == "anexar": p["aba"], p["valores"] = sys.argv[3], json.loads(sys.argv[4])
if op == "formatar": p["aba"] = sys.argv[3]; p.update(json.loads(sys.argv[4]))
if op == "lote": p["requests"] = json.loads(sys.argv[3])
if op == "meta" and len(sys.argv) > 3: p["campos"] = sys.argv[3]
if op == "valores": p["dados"] = json.loads(sys.argv[3])
if op == "doc_trocar": p["de"], p["para"] = sys.argv[3], sys.argv[4]
if op == "copiar_aba": p["origem"], p["aba"], p["nome"] = sys.argv[3], sys.argv[4], sys.argv[5]
if op == "renomear_aba": p["aba"], p["nome"] = sys.argv[3], sys.argv[4]
req = urllib.request.Request(url, data=json.dumps(p).encode(), headers={"Content-Type": "application/json"})
r = json.load(urllib.request.urlopen(req, timeout=300))
print(json.dumps(r, ensure_ascii=False))
sys.exit(0 if r.get("ok") else 1)
