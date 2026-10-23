# Rodízio da L1 no ActiveCampaign (limite de contatos ativos do plano).
# Para cada lote: cria a lista, importa, espera a fila zerar, envia o e-mail só para ela,
# espera o envio terminar e apaga a lista (os contatos voltam a inativos). Depois o próximo lote.
# Cada lote recebe um assunto (A, B, C, A, B): o teste de assunto acontece entre lotes.
# uso: rodizio.py <peca> <html> "<pré-cabeçalho>" "<assunto A>" "<assunto B>" "<assunto C>" [lote inicial]
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
H = os.path.expanduser
U = open(H("~/.config/activecampaign/base_url")).read().strip()
K = open(H("~/.config/activecampaign/api_key")).read().strip()
peca, htmlf, pre, *rest = sys.argv[1:]
assuntos = rest[:3]; ini = int(rest[3]) if len(rest) > 3 else 1
html = open(htmlf).read()
DIR = os.path.dirname(os.path.abspath(__file__))

def log(*a): print(time.strftime("%d/%m %H:%M:%S"), *a, flush=True)
def v3(metodo, rota, corpo=None):
    req = urllib.request.Request(U + "/api/3/" + rota, method=metodo, data=json.dumps(corpo).encode() if corpo else None,
                                 headers={"Api-Token": K, "Content-Type": "application/json"})
    for t in range(5):
        try:
            r = urllib.request.urlopen(req, timeout=300); b = r.read()
            return json.loads(b) if b else {}
        except urllib.error.HTTPError as e:
            if e.code == 400: return {"erro": e.read().decode()[:300]}
            time.sleep(10)
        except Exception: time.sleep(10)
    return {}
def v1(acao, dados):
    q = urllib.parse.urlencode({"api_action": acao, "api_key": K, "api_output": "json"})
    req = urllib.request.Request(f"{U}/admin/api.php?{q}", data=urllib.parse.urlencode(dados).encode(), method="POST")
    return json.load(urllib.request.urlopen(req, timeout=300))
def fila():
    return sum(int(x["contacts"]) for x in v3("GET", "import/bulk_import").get("outstanding", []))
def ativos(lista):
    return int(v3("GET", f"contacts?listid={lista}&status=1&limit=1")["meta"]["total"])

for n in range(ini, 6):
    contatos = list(json.load(open(f"{DIR}/l1_lote{n}.json")).items())
    nome = f"[sem-atm-27-2026-10] L1 LOTE {n} · {peca}"
    lst = v3("POST", "lists", {"list": {"name": nome, "stringid": f"sem-atm-27-l1-lote-{n}-{peca.lower()}",
             "sender_url": "https://atm.guardioesdolegado.com.br",
             "sender_reminder": "Você participou do Seminário de Estruturação Patrimonial da Família."}})["list"]["id"]
    log(f"lote {n}: lista {lst} criada, importando {len(contatos)}")
    for i in range(0, len(contatos), 250):
        corpo = {"contacts": [{"email": e, "first_name": nm, "tags": [f"[sem-atm-27-2026-10] L1 LOTE {n}"],
                               "subscribe": [{"listid": int(lst)}]} for e, nm in contatos[i:i+250]]}
        v3("POST", "import/bulk_import", corpo); time.sleep(0.6)
    while fila() > 0: time.sleep(30)
    antes = -1
    while (a := ativos(lst)) != antes: antes = a; time.sleep(30)
    log(f"lote {n}: {a} ativos na lista")
    assunto = assuntos[(n - 1) % 3]
    m = v1("message_add", {"format": "html", "subject": assunto, "fromemail": "apoio@advmais.com", "fromname": "Elaine Montenegro",
                           "reply2": "apoio@advmais.com", "priority": "3", "charset": "utf-8", "encoding": "quoted-printable",
                           "htmlconstructor": "editor", "html": html, "textconstructor": "external", f"p[{lst}]": lst})["id"]
    v3("PUT", f"messages/{m}", {"message": {"preheader_text": pre}})
    agora = time.strftime("%Y-%m-%d %H:%M:%S")
    c = v1("campaign_create", {"type": "single", "name": f"[sem-atm-27-2026-10] E-MAIL · {peca} · L1 LOTE {n} · v1",
                                "status": "1", "public": "1", "tracklinks": "all", "trackreads": "1", "htmlunsub": "1",
                                "sdate": agora, f"p[{lst}]": lst, f"m[{m}]": "100"})["id"]
    log(f"lote {n}: campanha {c} enviando (assunto: {assunto})")
    while True:
        cp = v3("GET", f"campaigns/{c}")["campaign"]
        if cp["status"] == "5": break
        time.sleep(60)
    log(f"lote {n}: enviado, send_amt={cp.get('send_amt')}")
    time.sleep(120)
    v3("DELETE", f"lists/{lst}")
    log(f"lote {n}: lista {lst} apagada")
log(f"{peca}: rodízio concluído")
