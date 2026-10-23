# Rodízio da L1 no ActiveCampaign sem passar do limite de contatos ativos do plano.
# Cada rodada: mede os ativos da conta, monta um lote do tamanho da folga (limite − margem − ativos),
# cria a lista, importa, espera a fila, envia o e-mail só para ela, espera terminar, apaga a lista
# e espera os ativos voltarem antes da próxima rodada. Assunto A/B/C alternado por lote.
# Fica fora: inscritos (lista 640) e os e-mails da L2/L3 (recebem pela lista 643). Retoma pelo arquivo de estado.
# uso: rodizio2.py <peca> <html> "<pré-cabeçalho>" "<assunto A>" "<assunto B>" "<assunto C>"
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
H = os.path.expanduser
U = open(H("~/.config/activecampaign/base_url")).read().strip()
K = open(H("~/.config/activecampaign/api_key")).read().strip()
peca, htmlf, pre, *assuntos = sys.argv[1:]
html = open(htmlf).read()
DIR = os.path.dirname(os.path.abspath(__file__))
LIMITE, MARGEM, MINIMO = 75000, 600, 1000
ESTADO = f"{DIR}/rodizio_{peca}.estado"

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
def total(rota): return int(v3("GET", rota)["meta"]["total"])
def conta(): return total("contacts?status=1&limit=1")
def fila(): return sum(int(x["contacts"]) for x in v3("GET", "import/bulk_import").get("outstanding", []))
def inscritos():
    s, off = set(), 0
    while True:
        r = v3("GET", f"contacts?listid=640&status=1&limit=100&offset={off}")
        s |= {c["email"].lower() for c in r.get("contacts", [])}
        if len(r.get("contacts", [])) < 100: return s
        off += 100
def importa(lote, lst, tag):
    corpo = {"contacts": [{"email": e, "first_name": nm, "tags": [tag], "subscribe": [{"listid": int(lst)}]} for e, nm in lote]}
    if "erro" not in v3("POST", "import/bulk_import", corpo): return
    if len(lote) == 1: log("e-mail recusado:", lote[0][0]); return
    m = len(lote) // 2; importa(lote[:m], lst, tag); importa(lote[m:], lst, tag)

est = json.load(open(ESTADO)) if os.path.exists(ESTADO) else {"feitos": [], "lote": 0, "enviados": 0}
fora = inscritos() | set(json.load(open(f"{DIR}/emails_l23.json"))) | set(est["feitos"])
resta = [(e, n) for e, n in json.load(open(f"{DIR}/emails_l1.json")).items() if e.lower() not in fora]
log(f"{peca}: {len(resta)} e-mails da L1 a enviar")
while resta:
    base = conta(); folga = LIMITE - MARGEM - base
    if folga < MINIMO:
        log(f"ativos {base}, folga {folga}: esperando"); time.sleep(120); continue
    n = est["lote"] + 1; lote, resta = resta[:folga], resta[folga:]
    nome = f"[sem-atm-27-2026-10] L1 RODIZIO {n} · {peca}"
    lst = v3("POST", "lists", {"list": {"name": nome, "stringid": f"sem-atm-27-l1-rod-{n}-{peca.lower()}",
             "sender_url": "https://atm.guardioesdolegado.com.br",
             "sender_reminder": "Você participou do Seminário de Estruturação Patrimonial da Família."}})["list"]["id"]
    log(f"lote {n}: ativos {base}, lista {lst}, importando {len(lote)}")
    for i in range(0, len(lote), 250):
        importa(lote[i:i+250], lst, f"[sem-atm-27-2026-10] L1 RODIZIO"); time.sleep(0.6)
    while fila() > 0: time.sleep(20)
    antes = -1
    while (a := total(f"contacts?listid={lst}&status=1&limit=1")) != antes: antes = a; time.sleep(30)
    log(f"lote {n}: {a} ativos na lista, conta {conta()} de {LIMITE}")
    assunto = assuntos[(n - 1) % len(assuntos)]
    m = v1("message_add", {"format": "html", "subject": assunto, "fromemail": "apoio@advmais.com", "fromname": "Elaine Montenegro",
                           "reply2": "apoio@advmais.com", "priority": "3", "charset": "utf-8", "encoding": "quoted-printable",
                           "htmlconstructor": "editor", "html": html, "textconstructor": "external", f"p[{lst}]": lst})["id"]
    v3("PUT", f"messages/{m}", {"message": {"preheader_text": pre}})
    c = v1("campaign_create", {"type": "single", "name": f"[sem-atm-27-2026-10] E-MAIL · {peca} · L1 RODIZIO {n} · v1",
                                "status": "1", "public": "1", "tracklinks": "all", "trackreads": "1", "htmlunsub": "1",
                                "sdate": time.strftime("%Y-%m-%d %H:%M:%S"), f"p[{lst}]": lst, f"m[{m}]": "100"})["id"]
    log(f"lote {n}: campanha {c} enviando (assunto: {assunto})")
    while (cp := v3("GET", f"campaigns/{c}").get("campaign", {})).get("status") != "5": time.sleep(60)
    log(f"lote {n}: enviado, send_amt={cp.get('send_amt')}")
    time.sleep(120)
    v3("DELETE", f"lists/{lst}")
    est = {"feitos": est["feitos"] + [e.lower() for e, _ in lote], "lote": n, "enviados": est["enviados"] + int(cp.get("send_amt") or 0)}
    json.dump(est, open(ESTADO, "w"))
    for _ in range(40):
        if conta() <= base + 300: break
        time.sleep(30)
    log(f"lote {n}: lista apagada, ativos {conta()}; enviados no total {est['enviados']}")
log(f"{peca}: rodízio concluído, {est['enviados']} enviados em {est['lote']} lotes")
