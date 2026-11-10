import json,subprocess,sys
SID="1-CbvF1jza0_9Gm6WEijX0PCvL_FhDMSnXrKqSh2N-T8"; R="/Users/admcsm/orca/workspaces/cerebro-geral-mp7/ondine/automacao/planilha-local/planilha.py"
def p(*a):
    o=subprocess.run([sys.executable,"-I",R,*a],capture_output=True,text=True)
    if o.returncode: print("ERRO",a[:3],o.stdout[:300])
rows=[];fmt=[]
def sec(t,cor="#1F4E78"):
    rows.append([t,"","","",""]); n=len(rows); fmt.append({"r":f"A{n}:E{n}","fundo":cor,"cor":"#FFFFFF","negrito":True,"tam":11,"mesclar":True})
def hd(*c):
    rows.append(list(c)+[""]*(5-len(c))); n=len(rows); fmt.append({"r":f"A{n}:E{n}","fundo":"#D9D9D9","negrito":True})
def l(*c): rows.append(list(c)+[""]*(5-len(c)))
def tot(*c):
    l(*c); n=len(rows); fmt.append({"r":f"A{n}:E{n}","fundo":"#FFF2CC","negrito":True})
rows.append(["📌 RESUMO DA AÇÃO · Live de Encerramento do Método Perfeito · 09/11/2026, 19h","","","",""]); fmt.append({"r":"A1:E1","fundo":"#1F4E78","cor":"#FFFFFF","negrito":True,"tam":15,"mesclar":True})
rows.append(["Fechado em 10/11/2026. Base: 22.793 telefones e 21.939 e-mails (L1 a L6). Pico na live: 620 pessoas (informado pelo Marcos Paulo). Números da Infobip, do ActiveCampaign e do Switchy lidos em 10/11; cliques do Switchy não são únicos.","","","",""]); fmt.append({"r":"A2:E2","fundo":"#F3F3F3","mesclar":True,"tam":9,"quebra":True})
l()
sec("💰 1 · INVESTIMENTO")
hd("CANAL","O QUE","ENVIOS","CUSTO (R$)","COMO FOI MEDIDO")
C=[("API 07/11","Convites (6 listas)",22775,1622.85,"Queda do saldo da Infobip"),
("API 08/11","Comunicado da transmissão (6 listas)",21029,1585.06,"Queda do saldo"),
("API 09/11","3 ao cubo M8 (L2)",14744,1138.97,"Queda do saldo"),
("API 09/11","Lembrete é hoje",20974,1581.44,"Estimado a R$ 0,0754 por envio"),
("API 09/11","Falta 1 hora",20827,1570.36,"Estimado a R$ 0,0754"),
("API 09/11","Estamos ao vivo",20768,1565.91,"Estimado a R$ 0,0754"),
("API 09/11","Ainda dá tempo",20731,1563.12,"Estimado a R$ 0,0754"),
("API 09/11","Pitch (mensagem livre, janela de 24h)",348,0,"Sem template: sem custo de conversa"),
("API 09/11","Boleto (Marketing)",9,4.41,"Estimado a R$ 0,49"),
("LIGAÇÃO 07/11","B1 (L2) · 3.473 atendidas, 2.745 ouviram inteiro",4976,736.30,"Relatório LigueLead 1869861"),
("LIGAÇÃO 09/11","B3 voz de IA · 14.466 atendidas, 11.314 ouviram inteiro",22372,1733.88,"Relatório LigueLead 1870035 (14.449 créditos)"),
("E-MAIL","3 e-mails (M7, ao vivo, pitch)",64448,0,"Dentro do plano do ActiveCampaign"),
("GRUPO","SendFlow (Black, antigos, Última Live)","—",0,"Assinatura; sem custo por envio")]
for c in C: l(*c)
api=sum(c[3] for c in C if c[0].startswith("API")); lig=sum(c[3] for c in C if c[0].startswith("LIG")); T=api+lig
tot("TOTAL API","",sum(c[2] for c in C if c[0].startswith("API")),round(api,2),"")
tot("TOTAL LIGAÇÃO","",27348,round(lig,2),"")
tot("TOTAL GERAL","",'',round(T,2),f"Teto de R$ 16.000 · sobra ≈ R$ {16000-T:,.2f}".replace(",","X").replace(".",",").replace("X",".").replace("16,000","16.000"))
l("Custo por pessoa no pico","","",round(T/620,2),"R$ total ÷ 620 · o custo real da Infobip fecha na fatura (saldo dividido com o PB)")
l()
sec("📈 2 · DE ONDE VIERAM AS PESSOAS DA LIVE (09/11, cliques no link da live)")
hd("CANAL","ENVIADO","ENTREGUE / ABERTO","CLIQUES NA LIVE","LEITURA")
l("Grupos (SendFlow)","≈ 130 grupos (Black 4.607 pessoas + antigos + Última Live)","—",1232,"59% dos cliques. Antigos (live-0911-ga) 924 e Black (live-0911-gb) 308. Foi o canal que mais levou gente")
l("API 19h + 19h19, botão direto","41.499","31.193 entregues",704,"≈ 2,3% dos entregues por envio. Botão URL direto para a live")
l("API 18h, botão de áudio","20.827","15.820 entregues",88,"164 tocaram no áudio, 88 abriram a live: 0,6%. O caminho em 2 passos perde quase todos")
l("API por lista (live-0911-*-api)","—","—","incluído acima","")
l("E-mail Estamos ao vivo","21.856","1.431 aberturas (6,6%)",56,"3% dos cliques. Abertura baixa em todos os e-mails (6,6% a 7,9%)")
l("Ligação B3 (18h35 a 19h12)","22.372 discadas","14.466 atendidas (64,7%) · 11.314 ouviram inteiro","não rastreado","Avisou 14 mil pessoas na hora certa, mas sem URA: o digite 1 não funcionou (0 dígitos) e não há link para medir quem entrou")
tot("TOTAL","","",2080,"≈ 2.080 cliques para 620 no pico: parte das pessoas clicou mais de uma vez, parte entrou e saiu")
l()
sec("✅ 3 · O QUE FOI FEITO","#38761D")
for x in ["07/11 · API: convite para as 6 listas (22.775), com áudio do Prof. Marcio para ex-compradores e fluxograma; fluxo de botões no n8n (áudio + 2ª mensagem); saída (Sair) registrada",
"07/11 · Ligação B1 para 5.000 ex-compradores · listas no ActiveCampaign (21.939 ativos) e na Infobip · planilha de mensageria montada",
"07 e 08/11 · Grupos: convites e tragam o sócio (Black e antigos), gincana de indicação para alunos ativos",
"08/11 · API: comunicado da transmissão para 21.029, com link por lista (299 cliques)",
"09/11 · API: 3 ao cubo M8 (L2), lembrete é hoje, falta 1 hora, estamos ao vivo e ainda dá tempo para os 22 mil; pitch para 347 na janela; boleto para 8",
"09/11 · E-mail: 3 ao cubo M7 (20.747), estamos ao vivo (21.856) e pitch (21.845); cota liberada no dia",
"09/11 · Ligação B3 com voz de IA para os 22.432 · CSV único para a LigueLead",
"09/11 · Grupos: é hoje (130 grupos), falta 1 hora, estamos ao vivo; durante a live, rodízio do sorteio nos antigos (de 20 em 20 min) e prints da live nos Black pelo 0272; pitch, 30 vagas e 8 vagas com o link de vendas",
"09/11 · Links rastreados por canal e lista (Switchy), planilha com atualização automática até 21h e hook de atualização depois de cada envio"]: l(x)
l()
sec("❌ 4 · O QUE NÃO FOI FEITO","#990000")
for x in ["E-mail de convite (07/11) e 3 ao cubo M3 e M5 (07 e 08/11): cota do ActiveCampaign travada até 09/11",
"E-mail para a base geral fria L7 (168 mil e-mails): nunca saiu. Era o maior público disponível e sem custo por envio",
"Lembrete da manhã por e-mail (09/11) e e-mail das 18h (cancelado por decisão)",
"API M6 com o vídeo A2 (08/11): vídeo não gravado · fluxo do áudio das 18h de 08/11: não saiu",
"Ligação B2 (08/11): não gravada",
"Onboarding de quem se inscreveu na página (n8n): ficou desligado. O inscrito não recebeu confirmação nem link pelo WhatsApp",
"Grupos em que 1410 e 2536 não são admin (Holding Total, Webinário, Time Holding, Encerrados, ETHB, 176 dos Grupos Antigos Leads, BF Outros #8, Contadores #5): não receberam nada; o 9725 não foi usado",
"SMS: links criados (ind-*-sms e o.nivelouro.com.br/sms) e nenhum envio",
"Builderall: importação dos e-mails não foi feita",
"Lista de inscritos separada: todos receberam a mesma régua, sem diferenciar quem já tinha se inscrito",
"Nenhuma API entre 19h23 e o pitch (20h35), nem chamada para o sorteio das 20h40, por causa do teto"]: l(x)
l()
sec("🎯 5 · O QUE LEVOU AOS 620","#7B3F00")
for x in ["Grupos foram o principal canal: 59% dos cliques na live, a custo zero. Os grupos antigos sozinhos deram 924 cliques",
"O template das 19h com botão direto para a live rendeu 8 vezes mais que o de áudio das 18h (704 contra 88 cliques)",
"Envio antecipado do estamos ao vivo para 18h56 e o ainda dá tempo às 19h19 seguraram a entrada no começo",
"Durante a live, os prints com CTA nos Black trouxeram quem estava fora (live-0911-gb foi de 203 às 19h59 para 308 no fim)"]: l(x)
l()
sec("🚀 6 · O QUE PODERIA TER SIDO FEITO PARA CHEGAR A MAIS PESSOAS","#4A2C7A")
hd("AÇÃO","POR QUÊ","GANHO ESPERADO","CUSTO","QUANDO")
for x in [("Botão URL direto para a live em todos os lembretes (manhã e 18h), sem o áudio no meio","O áudio perde 99% no 2º passo; o direto converte ≈ 2,3%","+ 300 a 700 cliques","igual","Desde o 1º lembrete"),
("Garantir a cota do e-mail antes do evento e mandar convite e lembretes para L1 a L7 (190 mil)","Só 3 e-mails saíram e a L7 ficou de fora; e-mail não custa por envio","+ 100 a 300 cliques","R$ 0","D-3"),
("Melhorar a abertura do e-mail: aquecer o domínio, assunto curto com o nome, envio em horário de pico","Abertura de 6,6% a 7,9% é baixa","dobrar os cliques do e-mail","R$ 0","Antes da próxima live"),
("Chegar aos grupos sem admin: dar admin ao 1410/2536 ou usar o 9725","Cerca de 190 grupos não receberam nada, e grupo foi o melhor canal","+ 200 a 500 cliques","R$ 0","D-2"),
("Ligar o onboarding de inscritos: confirmação, entrar no grupo e lembrete com o link","Inscrito que recebe o link no WhatsApp volta mais","+ comparecimento dos inscritos","baixo","Ao abrir a inscrição"),
("Reduzir a pressão na L2 (8 APIs em 3 dias)","A Meta pausou 3 templates por qualidade baixa; cerca de 25% sem entrega","mais entrega na hora da live","menor","Planejar a régua"),
("SMS com o link da live para os cerca de 5 mil sem WhatsApp entregue","Esses números não recebem a API","+ 50 a 150 cliques","baixo","18h e 19h"),
("Ligação com URA ativa (digite 1 → SMS com o link da live) e 2ª ligação às 19h05: começou","A B3 foi atendida por 14.466, mas sem URA ninguém recebeu link; 78% ouvem o áudio inteiro","+ entradas no início, medidas pelo link do SMS","≈ R$ 1.750 por ligação","18h35 e 19h05"),
("API do sorteio às 20h30 só para quem tocou em botão (janela de 24h, mensagem livre)","Traz de volta para o sorteio e o pitch sem gastar template","+ retenção no pitch","≈ R$ 0","20h30"),
("Pedir para ativar o lembrete do YouTube na véspera, nos grupos e na API","O próprio YouTube avisa quando começa","+ entradas às 19h","R$ 0","D-1"),
("Medir cliques únicos e o pico por origem (UTM no YouTube Studio)","Hoje não dá para saber quantos dos 620 vieram de cada canal","decisão melhor","R$ 0","Na próxima live")]: l(*x)
l()
sec("⏳ 7 · PENDÊNCIAS DEPOIS DA LIVE","#434343")
for x in ["Desfazer a rota do 7946 (voltar a assinatura thb-ativos-botoes-7946 para o perfil antigo)",
"Fechar o custo real da Infobip pela fatura (saldo dividido com o PB)",
"Templates pausados pela Meta: ex_audio_u1, seg_3c_v2 e seg_ex_u1 (não reaproveitar)",
"on-0911-insc e on-0911-prog ainda apontam para o programa (só muda no painel do Switchy)"]: l(x)
p("gravar",SID,f"RESUMO!A1:E{len(rows)}",json.dumps(rows,ensure_ascii=False))
fmt+= [{"r":f"A4:E{len(rows)}","quebra":True,"v":"middle"}]
p("formatar",SID,"RESUMO",json.dumps({"regras":fmt,"larguras":[[1,420],[2,330],[3,170],[4,110],[5,330]],"congelar":2},ensure_ascii=False))
print(len(rows),round(api,2),round(lig,2),round(T,2),round(T/620,2))
