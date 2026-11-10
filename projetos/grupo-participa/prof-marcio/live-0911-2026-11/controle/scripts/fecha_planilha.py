import json,os,subprocess,sys
SID="1-CbvF1jza0_9Gm6WEijX0PCvL_FhDMSnXrKqSh2N-T8"; R="/Users/admcsm/orca/workspaces/cerebro-geral-mp7/ondine/automacao/planilha-local/planilha.py"
def p(*a):
    o=subprocess.run([sys.executable,"-I",R,*a],capture_output=True,text=True)
    if o.returncode: print("ERRO",a[:3],o.stdout[:400],o.stderr[:300])
    return o.stdout
def V(dados):
    for x in dados: p("gravar",SID,x["range"],json.dumps(x["values"],ensure_ascii=False))
def pct(r): return {"M":f'=IF(OR(K{r}="";L{r}="");"";L{r}/K{r})',"O":f'=IF(OR(L{r}="";N{r}="");"";N{r}/L{r})',"Q":f'=IF(OR(K{r}="";P{r}="");"";P{r}/K{r})',"S":f'=IF(OR(K{r}="";R{r}="");"";R{r}/K{r})'}
COLS="ABCDEFGHIJKLMNOPQRSTUVWX"
def linha(r,d):
    d=dict(d); d.update({k:v for k,v in pct(r).items() if k not in d})
    return {"range":f"{{aba}}!A{r}:X{r}","values":[[d.get(c,"") for c in COLS]]}
def cel(aba,rng,v): return {"range":f"{aba}!{rng}","values":v}
HD=["ETAPA","DATA","HORÁRIO","PEÇA / CAMPANHA","LINK","PÚBLICO / LISTA","COPY","HORÁRIO REAL","TESTE","STATUS","ENVIADOS","ENTREGUES","% ENTREGA","ABERTOS","% ABERTURA","CLIQUES","% CLIQUE","FALHAS","% FALHAS","PREVISTOS","CUSTO PREVISTO (R$)","CUSTO REAL (R$)","TEMPLATE / ARQUIVO / ASSUNTO","OBSERVAÇÃO"]
def put(aba,r,d):
    x=linha(r,d); x["range"]=x["range"].format(aba=aba); return x
D=[]
# ---------- API: dia da live, números finais (logs Infobip lidos em 10/11)
D+=[cel("API","H26:X26",[["15:04 a 15:37","✅ 1203 às 14:59","ENVIADO",20974,16046,"",'',"",200,'',1103,'',20891,1575.18,1581.44,"seg_lead_u1 (L1, L3–L6) e seg_ex_u1 (L2) · arte mp_live_0911_seg_manha_v2 · botão Receber o áudio","Final (10/11): 16.046 entregues, 3.825 sem confirmação, 1.103 falhas. 200 tocaram em Receber o áudio (1,2% dos entregues). Custo real estimado a R$ 0,0754 por envio (queda do saldo)."]]),]
D[-1]["values"][0][5]=pct(26)["M"];D[-1]["values"][0][7]=pct(26)["O"];D[-1]["values"][0][9]=pct(26)["Q"];D[-1]["values"][0][11]=pct(26)["S"]
D+=[put("API",27,{"A":"3 AO CUBO","B":"09/11/2026","C":"10:07","D":"3 ao cubo M8 · ex-compradores · arte Uma Holding inteira","E":'=HYPERLINK("https://o.dominiodometodo.com.br/ind-comp-api";"🔗 ind-comp-api")',"F":"🟠 L2 Compradores","H":"10:06 a 10:09","I":"OK no 1203","J":"ENVIADO","K":14744,"L":11485,"P":274,"R":742,"T":15670,"U":1278.67,"V":1138.97,"W":"mp_live_0911_seg_3c_v2 (Utilidade)","X":"Final: 11.485 entregues, 2.519 sem confirmação, 742 falhas. Cliques: ind-comp-api tem 476 no total (08 e 09/11); ≈ 274 deste envio. Template pausado pela Meta depois (FIRST_PAUSED, qualidade)."}),
 put("API",28,{"A":"LEMBRETE","B":"09/11/2026","C":"18:00","D":"Lembrete das 18h · falta 1 hora · com áudio","E":"🔗 live-0911-*-api por lista (YouTube)","F":"🟠 Os 22 mil: L1 a L6","H":"18:00 a 18:04","I":"✅ 1203 às 16:47 e 17:50","J":"ENVIADO","K":20827,"L":15820,"P":88,"R":1031,"T":20891,"U":1575.18,"V":1570.36,"W":"mp_live_0911_seg18_u1 · Utilidade · arte mp_live_0911_seg_18h · botão Receber o áudio","X":"Final: 15.820 entregues. 164 tocaram em Receber o áudio (1,0%) e 88 clicaram no link da live da 2ª mensagem (0,6%): o caminho em 2 passos perde quase todos."}),
 put("API",29,{"A":"AO VIVO","B":"09/11/2026","C":"19:00","D":"Estamos ao vivo · uma mensagem só, botão direto para a live","E":'=HYPERLINK("https://o.dominiodometodo.com.br/live-0911-api";"🔗 live-0911-api (YouTube)")',"F":"🟠 Os 22 mil: L1 a L6","H":"18:56 a 19:00","I":"✅ 1203 às 18:56","J":"ENVIADO","K":20768,"L":15656,"P":704,"R":1031,"T":20891,"U":1575.18,"V":1565.91,"W":"mp_live_0911_aovivo_url_u1 · Utilidade · arte das 19h · botão URL Entrar na live","X":"seg19_u1 (botão de áudio) cancelado antes de sair. Os 704 cliques de live-0911-api somam este envio e o Ainda dá tempo das 19h19 (mesmo link)."}),
]
# nova seção API (linhas 37 a 41)
D+=[cel("API","A37:X38",[["🟣 5 · DURANTE A LIVE, PITCH E BOLETO · segunda, 09/11"]+[""]*23,HD]),
 put("API",39,{"A":"AO VIVO","B":"09/11/2026","C":"19:19","D":"Ainda dá tempo · print da live borrado com ATENÇÃO vermelho","E":'=HYPERLINK("https://o.dominiodometodo.com.br/live-0911-api";"🔗 live-0911-api (YouTube)")',"F":"🟠 Os 22 mil: L1 a L6","H":"19:19 a 19:23","I":"✅ 1203 às 19:19","J":"ENVIADO","K":20731,"L":15537,"R":1030,"T":20891,"U":1575.18,"V":1563.12,"W":"mp_live_0911_aovivo_url_u1 · arte mp_live_0911_adt","X":"Cliques somados aos 704 do envio das 19h (mesmo link)."}),
 put("API",40,{"A":"PITCH","B":"09/11/2026","C":"20:37","D":"Pitch · inscrições abertas, 30 vagas do bônus · mensagem livre (sem template)","E":'=HYPERLINK("https://o.nivelouro.com.br/api-i";"🔗 o.nivelouro.com.br/api-i (vendas)")',"F":"Só quem tocou em botão nas últimas 24h (janela aberta)","H":"20:35 a 20:37","I":"✅ 1203","J":"ENVIADO","K":348,"P":22,"R":0,"V":0,"W":"Mensagem livre com botão Garantir minha vaga","X":"Sem template para caber no teto: só 347 pessoas estavam na janela de 24h. Os 22 cliques de api-i somam pitch e boleto."}),
 put("API",41,{"A":"BOLETO","B":"09/11/2026","C":"22:32","D":"Boleto gerado e não pago · fecha às 23h59","E":'=HYPERLINK("https://o.nivelouro.com.br/api-i";"🔗 o.nivelouro.com.br/api-i (vendas)")',"F":"8 pessoas da planilha de vendas (boletos de 09/11)","H":"22:32","I":"✅ 1203 às 22:27 e 22:32","J":"ENVIADO","K":9,"R":0,"V":4.41,"W":"mp_live_0911_boleto_m2 · MARKETING (autorizado pelo Marcos Paulo)","X":"A lista não trazia o link de cada boleto: a mensagem avisa que o boleto foi ao e-mail e oferece Pix/cartão. 8 pessoas + 1203. Custo Marketing ≈ R$ 0,49."}),
]
# ---------- E-MAIL
nao=lambda m:["NÃO SAIU",m]
for r,mot in ((7,"Cota do ActiveCampaign travada até 09/11"),(8,"Cota do ActiveCampaign travada até 09/11"),(9,"Cota do ActiveCampaign travada até 09/11"),(10,"Cota do ActiveCampaign travada até 09/11"),(11,"Sem lista do segmento 6"),(12,"Base fria de 168 mil nunca recebeu: cota travada e depois decisão de não usar"),(16,"Cota travada no domingo"),(21,"Não foi enviado; só saíram o M7 da manhã e o Estamos ao vivo")):
    D.append(cel("E-MAIL",f"J{r}",[["NÃO SAIU"]])); D.append(cel("E-MAIL",f"X{r}",[[mot]]))
D+=[cel("E-MAIL","K20:R20",[[20747,20577,pct(20)["M"],1634,pct(20)["O"],30,pct(20)["Q"],170]]),
 cel("E-MAIL","K23:R23",[[21856,21759,pct(23)["M"],1431,pct(23)["O"],49,pct(23)["Q"],97]]),
 cel("E-MAIL","S20:V20",[[pct(20)["S"],20747,0,0]]), cel("E-MAIL","S23:V23",[[pct(23)["S"],21856,0,0]]),
 cel("E-MAIL","X20",[["Final (10/11): 1.634 aberturas únicas (7,9%), 30 cliques, 15 descadastros."]]),
 cel("E-MAIL","H23",[["19:00 a 19:05 · não foi possível antecipar para 18h56"]]),
 cel("E-MAIL","X23",[["Final (10/11): 1.431 aberturas (6,6%), 49 cliques (Switchy: 56 nos live-0911-*-email), 6 descadastros."]]),
 cel("E-MAIL","A25:X26",[["🟣 4 · PITCH · segunda, 09/11, durante a live"]+[""]*23,HD]),
 put("E-MAIL",27,{"A":"PITCH","B":"09/11/2026","C":"20:32","D":"As inscrições abriram, ao vivo · 30 vagas do bônus","E":'=HYPERLINK("https://o.nivelouro.com.br/email";"🔗 o.nivelouro.com.br/email (vendas)")',"F":"🟠 L1 a L6, campanhas 3834 a 3839","H":"20:32","J":"ENVIADO","K":21845,"L":21745,"N":1437,"P":14,"R":100,"T":21845,"U":0,"V":0,"W":"Assunto: As inscrições abriram, ao vivo","X":"Ordem do Marcos Paulo. 1.437 aberturas (6,6%), 14 cliques; Switchy o.nivelouro.com.br/email: 16."}),
]
# ---------- LIGAÇÃO
D+=[cel("LIGAÇÃO","J8",[["NÃO SAIU"]]),cel("LIGAÇÃO","X8",[["B2 não foi gravada nem enviada."]]),
 cel("LIGAÇÃO","V9:X9",[[3302.0,"B3 - Voz de IA.mp3","Custo estimado: 22.432 × R$ 0,1472 (preço de 07/11). Métricas e custo real ainda a receber do painel da LigueLead."]])]
# ---------- GRUPO: 18h e 19h + seção durante a live
D+=[cel("GRUPO","H17:J17",[["18:00 · 1410 (Black) · Última Live às 18:25 pelo Marcio 2","","ENVIADO"]]),cel("GRUPO","E17",[['=HYPERLINK("https://o.dominiodometodo.com.br/live-0911-gb";"🔗 live-0911-gb (YouTube)")']]),
 cel("GRUPO","H18:J18",[["18:5x antigos (9 campanhas) · 18:57 Black e Última Live","","ENVIADO"]]),cel("GRUPO","D18",[["Estamos ao vivo · antecipado de 19h para 18h57"]]),
 cel("GRUPO","X18",[["Nos antigos saiu primeiro o daqui a pouco por engano: as 9 mensagens foram apagadas e trocadas pelo estamos ao vivo."]]),
 cel("GRUPO","A20:X21",[["🟣 3 · DURANTE A LIVE · segunda, 09/11 (copies completas na aba COPIES)"]+[""]*23,HD])]
GB='=HYPERLINK("https://o.dominiodometodo.com.br/live-0911-gb";"🔗 live-0911-gb")'; GA='=HYPERLINK("https://o.dominiodometodo.com.br/live-0911-ga";"🔗 live-0911-ga")'; GV='=HYPERLINK("https://o.nivelouro.com.br/grupo";"🔗 o.nivelouro.com.br/grupo (vendas)")'
BL="Black: 3 campanhas, 20 grupos, 4.607 pessoas"; AN="Antigos (Marcio 1 e 2) e Última Live"; TO="Todos: Black (0272), Última Live e antigos (Marcio 1 e 2)"
G=[("AO VIVO","19:15","Ainda dá tempo · sorteio · arte AO VIVO AGORA",GB,BL,"19:15 · 0272","ENVIADO","mp_live_0911_aovivo_a","Só a 1ª ficou: as 27 seguintes (19h25 a 20h45) foram canceladas por decisão do Marcos Paulo."),
 ("AO VIVO","19:20 a 20:40","Rodízio do sorteio, de 20 em 20 min · artes AO VIVO AGORA",GA,AN,"19:20, 19:40, 20:00, 20:20, 20:40","ENVIADO","mp_live_0911_aovivo_{a,b,c,d}","5 textos sobre o sorteio (4 pessoas: 3 consultorias de 1 h e 1 implementação da primeira Holding)."),
 ("AO VIVO","19:27","Print borrado · estou revelando o sistema",GB,BL,"19:27 · 0272","ENVIADO","mp_live_0911_sistema",""),
 ("AO VIVO","19:59","Print borrado · ESTOU AO VIVO",GB,BL,"19:59 · 0272","ENVIADO","mp_live_0911_aovivo3",""),
 ("AO VIVO","20:01","Print borrado · cadastrando o caso da família Silva",GB,BL,"20:01 · 0272","ENVIADO","mp_live_0911_caso",""),
 ("PITCH","20:10","Print do calendário 2027 · abriu agora",GV,BL,"20:10 · 0272","ENVIADO","mp_live_0911_calendario2027 (sem edição)","Saiu com o link de vendas antes da ordem; corrigido às 20h2x com o link da live."),
 ("PITCH","20:17","Print Restam 30 vagas",GV,BL,"20:17 · 0272","ENVIADO","mp_live_0911_30vagas (sem edição)","Idem: reenviado com o link da live."),
 ("AO VIVO","20:23","Calendário 2027 e 30 vagas reenviados com o link da live",GB,BL,"20:23 · 0272","ENVIADO","calendario2027 · 30vagas","Regra registrada: link de vendas só quando o Marcos Paulo mandar."),
 ("AO VIVO","20:27","Print borrado · convidado especial",GB,BL,"20:27 · 0272","ENVIADO","mp_live_0911_convidado",""),
 ("PITCH","20:32","Pitch · inscrições abertas + 30 vagas",GV,TO,"20:32","ENVIADO","mp_live_0911_30vagas","Ordem do Marcos Paulo."),
 ("PITCH","20:47","Faltam só 8 vagas",GV,TO,"20:47","ENVIADO","mp_live_0911_8vagas (sem edição)","Ordem do Marcos Paulo."),
 ("ERRO EVITADO","20:41","Print do PB mandado por engano",'',"Grupos do PB","cancelado antes de sair","CANCELADO","pb_cpl1_aovivo_print_2046","CALMA MANDEI ERRADO: as 6 ações canceladas, nada saiu."),]
for i,(a,h,pe,lk,pub,hr,st,art,obs) in enumerate(G):
    r=22+i; D.append(put("GRUPO",r,{"A":a,"B":"09/11/2026","C":h,"D":pe,"E":lk,"F":pub,"H":hr,"J":st,"W":art,"X":obs}))
D.append(cel("GRUPO","A35:X35",[["Cliques no dia (Switchy, não únicos): live-0911-ga 924 · live-0911-gb 308 · o.nivelouro.com.br/grupo 150 · ind-la-grupo 486 · ind-fdg-grupo 179 (cumulativos desde 07/11)"]+[""]*23]))
for x in D:
    V([x])
print("ok",len(D))
