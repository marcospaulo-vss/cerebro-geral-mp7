# E-mails do dia da live (27/10): teste 15 min antes, envio para os inscritos (lista 640) e registro na planilha.
# uso: email_dia.py teste <peça>  |  email_dia.py inscritos <peça>  |  email_dia.py registra <peça> <enviados>
# O envio para não inscritos sai pelo rodizio2.py; depois dele, chamar "registra".
import json, os, subprocess, sys, time, urllib.parse, urllib.request
H = os.path.expanduser
U = open(H("~/.config/activecampaign/base_url")).read().strip(); K = open(H("~/.config/activecampaign/api_key")).read().strip()
HT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../copy/email/html")
PONTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../../../../automacao/planilha-local/planilha.py")
PLANILHA = "1-Hiw6t2EFk1b8lU8_dtQGztFcTlTTgse3VWAqYtda9U"
TESTE = "marcospaulo@advmais.com"
PECAS = {  # peça: (html, pré-cabeçalho, assunto, rótulo na aba E-MAIL)
 "E5": ("e5_v2.html", "Hoje, às 19h30, pelo Zoom: o que as famílias organizadas fazem ainda em vida.", "Se você faltasse amanhã, seus filhos saberiam o que fazer?", "E5 v2"),
 "E6": ("e6_v2.html", "Hoje, das 19h30 às 20h30, uma hora pela sua família.", "Meus filhos se dão bem, não vai ter briga", "E6 v2"),
 "E7N": ("e7n_v2.html", "Ainda dá tempo de se inscrever e receber o link.", "Começo em 1 hora", "E7-N v2"),
 "E5I": ("e5i_v2.html", "Hoje, 19h30: o link da sala chega no grupo dos inscritos.", "Sua vaga de hoje, às 19h30, está garantida", "E5-I"),
 "E7I": ("e7i_v2.html", "Em 1 hora eu abro a sala. O link chega no grupo pouco antes de começar.", "Em 1 hora eu abro a sala para você", "E7-I v2"),
 "ERM1": ("erm1.html", "Quarta-feira, 28/10, às 19h30, pelo Zoom.", "Mudei a data: amanhã, às 19h30", "E-RM1"),
 "ERM1I": ("erm1i.html", "Quarta-feira, 28/10, às 19h30. O link da sala chega no grupo.", "Mudança de data: a sua vaga continua garantida", "E-RM1-I"),
 "E8": ("e8_v2.html", "Já começou. O link da sala está no grupo dos inscritos.", "Comecei. Entre agora.", "E8 v2"),
 # qua 28/10 (live remarcada): a mesma copy aprovada para 27/10, que não cita data
 "E10": ("e10.html", "Hoje, às 19h30, pelo Zoom: o que as famílias organizadas fazem ainda em vida.", "Se você faltasse amanhã, seus filhos saberiam o que fazer?", "E10"),
 "E10I": ("e10i.html", "Hoje, 19h30: o link da sala chega no grupo dos inscritos.", "Sua vaga de hoje, às 19h30, está garantida", "E10-I"),
 "E11": ("e11.html", "Hoje, das 19h30 às 20h30, uma hora pela sua família.", "Meus filhos se dão bem, não vai ter briga", "E11"),
 "E12N": ("e12n.html", "Ainda dá tempo de se inscrever e receber o link.", "Começo em 1 hora", "E12-N"),
 "E12I": ("e12i.html", "Em 1 hora eu abro a sala. O link chega no grupo pouco antes de começar.", "Em 1 hora eu abro a sala para você", "E12-I"),
 "E13": ("e13.html", "Já começou. Ainda dá tempo de entrar.", "Comecei. Entre agora.", "E13"),
}
def v3(m, r, c=None):
    q = urllib.request.Request(U + "/api/3/" + r, method=m, data=json.dumps(c).encode() if c else None, headers={"Api-Token": K, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=120))
def v1(a, d):
    q = urllib.parse.urlencode({"api_action": a, "api_key": K, "api_output": "json"})
    return json.load(urllib.request.urlopen(urllib.request.Request(f"{U}/admin/api.php?{q}", data=urllib.parse.urlencode(d).encode(), method="POST"), timeout=120))
def ponte(*a):
    r = subprocess.run(["python3", "-I", os.path.normpath(PONTE), *a], capture_output=True, text=True, timeout=180)
    return json.loads(r.stdout or '{"ok": false}')
def campanha(peca, lst, prefixo, status):
    html, pre, assunto, _ = PECAS[peca]
    m = v1("message_add", {"format": "html", "subject": prefixo + assunto, "fromemail": "apoio@advmais.com", "fromname": "Elaine Montenegro", "reply2": "apoio@advmais.com",
                           "priority": "3", "charset": "utf-8", "encoding": "quoted-printable", "htmlconstructor": "editor", "html": open(os.path.join(HT, html)).read(), "textconstructor": "external", f"p[{lst}]": lst})["id"]
    v3("PUT", f"messages/{m}", {"message": {"preheader_text": pre}})
    c = v1("campaign_create", {"type": "single", "name": f"[sem-atm-27-2026-10] E-MAIL · {peca} · {'TESTE' if status == '0' else 'INSCRITOS'} · v2", "status": status, "public": "1",
                               "tracklinks": "all", "trackreads": "1", "htmlunsub": "1", "sdate": time.strftime("%Y-%m-%d %H:%M:%S"), f"p[{lst}]": lst, f"m[{m}]": "100"})["id"]
    return m, c
def registra(peca, enviados, obs):
    rot = PECAS[peca][3]; hora = time.strftime("%H:%M")
    linhas = ponte("ler", PLANILHA, "E-MAIL!A1:J150").get("r", [])
    for n, row in enumerate(linhas, 1):
        if len(row) > 9 and row[3].startswith(rot + " ") and row[9] != "ENVIADA":
            ponte("gravar", PLANILHA, f"E-MAIL!J{n}", json.dumps([["ENVIADA"]]))
            ponte("gravar", PLANILHA, f"E-MAIL!C{n}", json.dumps([[hora]]))
            if enviados: ponte("gravar", PLANILHA, f"E-MAIL!Y{n}", json.dumps([[f"{obs} · {enviados} enviados às {hora}"]]))
            break
    ag = ponte("ler", PLANILHA, "AGENDA!A1:G120").get("r", [])
    for n, row in enumerate(ag, 1):
        if len(row) > 3 and row[1] == "E-mail" and rot.split(" ")[0] in row[2] and row[3] not in ("FEITO", "CANCELADO"):
            ponte("gravar", PLANILHA, f"AGENDA!D{n}:G{n}", json.dumps([["FEITO", row[4], row[5], f"{enviados} enviados às {hora} · {obs}"]])); break
    ponte("anexar", PLANILHA, "NOTAS", json.dumps([[time.strftime("%d/%m/%Y"), hora, "E-mail", f"{peca} enviado", f"{enviados} enviados · {obs}", "FEITO", "ALTA", "script", "registro automático"]]))
    print(json.dumps({"planilha": f"{peca} registrado", "enviados": enviados}, ensure_ascii=False))
op, peca = sys.argv[1], sys.argv[2]
if op == "teste":
    lst = next(l["id"] for l in v3("GET", "lists?filters[name]=TESTE&limit=50")["lists"] if l["name"] == "[sem-atm-27-2026-10] TESTE")
    m, c = campanha(peca, lst, f"[TESTE 15 MIN ANTES · {peca}] ", "0")
    print(json.dumps({"teste": peca, "para": TESTE, "r": v1("campaign_send", {"email": TESTE, "campaignid": c, "messageid": m, "type": "mime", "action": "test"}).get("result_message"), "quando": time.strftime("%H:%M:%S")}, ensure_ascii=False))
elif op == "inscritos":
    m, c = campanha(peca, "640", "", "1")
    while (cp := v3("GET", f"campaigns/{c}").get("campaign", {})).get("status") != "5": time.sleep(30)
    print(json.dumps({"enviado": peca, "campanha": c, "send_amt": cp.get("send_amt"), "quando": time.strftime("%H:%M:%S")}))
    registra(peca, cp.get("send_amt"), f"campanha {c}, lista 640")
elif op == "registra":
    registra(peca, sys.argv[3], "rodízio L1+L2+L3")
