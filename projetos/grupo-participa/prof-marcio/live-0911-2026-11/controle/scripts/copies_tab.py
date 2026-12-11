import json,subprocess,sys,re,datetime
SID="1-CbvF1jza0_9Gm6WEijX0PCvL_FhDMSnXrKqSh2N-T8"; R="/Users/admcsm/orca/workspaces/cerebro-geral-mp7/ondine/automacao/planilha-local/planilha.py"
def p(*a):
    o=subprocess.run([sys.executable,"-I",R,*a],capture_output=True,text=True)
    if o.returncode: print("ERRO",a[:3],o.stdout[:300])
T=json.load(open("tpl_textos.json"))
L=lambda u,t:f'=HYPERLINK("{u}";"{t}")'
DOC3="https://docs.google.com/document/d/1VoScBxDyCy-g5SC6aFbaWY8wU0KkqG5y0HgnnUcutpg/edit"; DOCC="https://docs.google.com/document/d/1B6ACYa340L590X9k0PrDypq3FWgSBbet8Zb-YXbwUJw/edit"; DOCL="https://docs.google.com/document/d/15_JgPg50-sGm7MnwCjxLQRV2YGBtQp1m2b_BbIbFL4s/edit"; DOCR="https://docs.google.com/document/d/13Ewf6VIkLyRU7uryll-NKo7R1-uUPZ7jeMXvyxdtZnc/edit"
# grupo: blocos do arquivo extraído
bl=[b for b in open("copies_grupo.txt").read().split("#### ")[1:]]
G=[]
for b in bl:
    h,_,txt=b.partition("\n"); ts=h.split()[0]
    t=(datetime.datetime.fromisoformat(ts)-datetime.timedelta(hours=3)).strftime("%H:%M")
    G.append((t,txt.strip()))
SEGM="É hoje. Às 19h eu monto ao vivo a Holding da família Silva, do primeiro contato aos contratos prontos para a junta comercial. E no final eu sorteio a implementação da tua primeira Holding comigo.\n\nQuem estiver comigo ao vivo ganha um presente. Separa esse horário. A sala de espera abre às 18h45.\n\nO acesso está no botão abaixo.\n\nFique com Deus,\nProf. Marcio"
SEG18="Daqui a uma hora eu estou ao vivo. A sala de espera abre às 18h45.\n\nPega um caderno, chama o teu sócio e já deixa o link aberto. Às 19h em ponto eu começo.\n\nO acesso está no botão abaixo.\n\nForte abraço,\nProf. Marcio"
FLUX="Você baixou o fluxograma. Segunda, às 19h, eu monto uma Holding inteira com ele, ao vivo: a da família Silva, do primeiro contato aos contratos prontos para a junta comercial. Gravei esse áudio para você.\n\nQuem estiver ao vivo ganha um presente. No final, eu sorteio 4 pessoas: três ganham 1 hora de consultoria comigo, gravada, e uma ganha a implementação da primeira Holding junto comigo e com a minha equipe.\n\nChama o teu sócio. E não vai ter replay.\n\nInscreva-se para a live e para o sorteio pelo botão abaixo.\n\nUm beijo no seu coração,\nProf. Marcio"
DET="O fluxograma de montagem de uma Holding sai do papel na segunda. Às 19h, eu monto uma Holding inteira ao vivo: a da família Silva, do primeiro contato aos contratos prontos para a junta comercial.\n\nQuem estiver ao vivo ganha um presente. E no final eu sorteio a implementação da primeira Holding junto comigo e com a minha equipe. Não vai ter replay.\n\nInscreva-se para a live e para o sorteio pelo botão abaixo.\n\nFique com Deus,\nProf. Marcio"
PITCH="As inscrições do Método Perfeito 2027 estão abertas agora, ao vivo, com a condição exclusiva de quem está na live.\n\nRestam 30 vagas para o bônus de revisão do primeiro caso: 8 quintas comigo, de 14/01 a 11/03/2027.\n\nGaranta a sua vaga pelo botão abaixo.\n\nProf. Marcio"
E1="Hoje, às 19h, ao vivo.\n\n%FIRSTNAME%,\n\nHoje, às 19h, eu monto ao vivo uma Holding inteira: a da família Silva, do primeiro contato aos contratos prontos para a junta comercial.\n\nE tem mais. Quem estiver ao vivo ganha um presente. No final, eu sorteio 4 pessoas: três ganham 1 hora de consultoria comigo, gravada, e uma ganha a implementação da primeira Holding junto comigo e com a minha equipe. Convidados que já vivem de Holding entram ao vivo comigo. E eu abro a Revisão do Primeiro Caso, com vagas limitadas.\n\nChama o teu sócio, que ele entra junto. Não vai ter replay. Às 23h59 as inscrições fecham e não reabrem.\n\nInscreva-se para a live e para o sorteio: [Quero me inscrever]\n\nForte abraço,\nProf. Marcio"
E2="Começou.\n\n%FIRSTNAME%,\n\nComeçou. Hoje você vê a Holding da família Silva montada do começo ao fim, e quem estiver ao vivo ganha um presente.\n\nO acesso à live está no botão abaixo: [Entrar na live]\n\nUm beijo no seu coração,\nProf. Marcio"
E3="As inscrições abriram.\n\n%FIRSTNAME%,\n\nAcabei de abrir, ao vivo, as inscrições do Método Perfeito 2027, com a condição exclusiva de quem está comigo hoje. Restam 30 vagas para o bônus de revisão do primeiro caso: 8 quintas comigo, de 14/01 a 11/03/2027.\n\nGaranta a sua vaga pelo botão abaixo: [Garantir minha vaga]\n\nUm beijo no seu coração,\nProf. Marcio"
t=lambda n:T[n]["body"]
rows=[["🖋️ COPIES · tudo o que foi enviado, texto exato"]+[""]*9,
["Uma linha por peça, em ordem de envio. API: texto do template como está na Infobip e, abaixo, a 2ª mensagem que o botão devolve. Grupo: texto como saiu no SendFlow. Horários de Brasília. Sem dado de lead."]+[""]*9,
["CANAL","DATA","HORA","PEÇA","PÚBLICO","TEMPLATE / ASSUNTO","BOTÃO · LINK","COPY","STATUS","RESULTADO"]]
A=rows.append
A(["API","07/11","11:19","Convite com áudio · ex-compradores","L2 (15.663)","mp_live_0911_ex_audio_u1 · Utilidade","Receber o áudio → áudio + Quero me inscrever (on-0911-l2)",t("mp_live_0911_ex_audio_u1")+"\n\n— 2ª mensagem: Gravei esse áudio com um convite bem pessoal, porque é uma coisa que eu nunca tinha feito antes. Você que já foi meu aluno merece ouvir primeiro. (+ botão Quero me inscrever)","ENVIADO","11.900 entregues · template pausado pela Meta (qualidade baixa)"])
A(["API","07/11","13:20","Convite com áudio · fluxograma","L3 e L4 (3.164)","mp_live_0911_lead_audio_u1 · Utilidade","Receber o áudio → áudio + Quero me inscrever (on-0911-flux)",t("mp_live_0911_lead_audio_u1")+"\n\n— 2ª mensagem: "+FLUX,"ENVIADO","1.920 entregues"])
A(["API","07/11","13:27","Convite sem áudio · leads","L1, L5, L6 (3.948)","mp_live_0911_lead_det_u1 · Utilidade","Ver detalhes → Quero me inscrever (on-0911-det)",t("mp_live_0911_lead_det_u1")+"\n\n— 2ª mensagem: "+DET,"ENVIADO","2.933 entregues"])
A(["API","08/11","15:00","Comunicado da transmissão · texto do áudio","L1 a L6 (21.029)","mp_live_0911_dom_l{1..6}_v1 · Utilidade","Ver detalhes → ind-<lista>-api",t("mp_live_0911_dom_l2_v1"),"ENVIADO","16.439 entregues · 299 cliques"])
A(["API","09/11","10:06","3 ao cubo M8 · ex-compradores","L2 (14.744)","mp_live_0911_seg_3c_v2 · Utilidade","Ver detalhes → ind-comp-api",t("mp_live_0911_seg_3c_v2"),"ENVIADO","11.485 entregues · ≈ 274 cliques · template pausado depois"])
A(["API","09/11","15:04","Lembrete é hoje · com áudio","L1 a L6 (20.974)","mp_live_0911_seg_lead_u1 / seg_ex_u1 · Utilidade","Receber o áudio → áudio da manhã + Entrar na live (ind-<lista>-api)",t("mp_live_0911_seg_lead_u1")+"\n\n— 2ª mensagem: "+SEGM,"ENVIADO","16.046 entregues · 200 tocaram no botão"])
A(["API","09/11","18:00","Falta 1 hora · com áudio","L1 a L6 (20.827)","mp_live_0911_seg18_u1 · Utilidade","Receber o áudio → áudio das 18h + Entrar na live (live-0911-<lista>-api)",t("mp_live_0911_seg18_u1")+"\n\n— 2ª mensagem: "+SEG18,"ENVIADO","15.820 entregues · 164 toques · 88 cliques na live"])
A(["API","09/11","18:56","Estamos ao vivo · botão direto","L1 a L6 (20.768)","mp_live_0911_aovivo_url_u1 · Utilidade · arte das 19h","Entrar na live → live-0911-api (YouTube)",t("mp_live_0911_aovivo_url_u1"),"ENVIADO","15.656 entregues · 704 cliques (somados ao das 19h19)"])
A(["API","09/11","19:19","Ainda dá tempo · print borrado com ATENÇÃO","L1 a L6 (20.731)","mp_live_0911_aovivo_url_u1 · arte mp_live_0911_adt","Entrar na live → live-0911-api (YouTube)",t("mp_live_0911_aovivo_url_u1"),"ENVIADO","15.537 entregues"])
A(["API","09/11","20:35","Pitch · mensagem livre","347 na janela de 24h","sem template","Garantir minha vaga → o.nivelouro.com.br/api-i",PITCH,"ENVIADO","22 cliques em api-i (com o boleto)"])
A(["API","09/11","22:32","Boleto gerado","8 da planilha de vendas","mp_live_0911_boleto_m2 · Marketing","link no texto → o.nivelouro.com.br/api-i",t("mp_live_0911_boleto_m2"),"ENVIADO","8 + 1203"])
A(["E-MAIL","09/11","12:46","3 ao cubo M7","L1 a L5 (20.747)","Assunto: Hoje, 19h: uma Holding inteira montada ao vivo","Quero me inscrever → ind-<lista>-email",E1,"ENVIADO","1.634 aberturas (7,9%) · 30 cliques"])
A(["E-MAIL","09/11","19:00","Estamos ao vivo","L1 a L6 (21.856)","Assunto: Estamos ao vivo","Entrar na live → live-0911-<lista>-email",E2,"ENVIADO","1.431 aberturas (6,6%) · 49 cliques"])
A(["E-MAIL","09/11","20:32","Pitch","L1 a L6 (21.845)","Assunto: As inscrições abriram, ao vivo","Garantir minha vaga → o.nivelouro.com.br/email",E3,"ENVIADO","1.437 aberturas (6,6%) · 14 cliques"])
A(["E-MAIL","07 e 08/11","—","Convites, 3 ao cubo M3 e M5, lembrete da manhã","L1 a L7","rascunhos 3787 a 3812",L(DOCC,"📄 convites v04"),"Textos nos docs: "+"convites v04, 3 ao cubo v04 e lembretes v02","NÃO SAIU","Cota do ActiveCampaign travada até 09/11"])
A(["LIGAÇÃO","07/11","tarde","B1 · você já foi meu aluno","L2 (5.000)","áudio gravado","WhatsApp",L(DOCR,"📄 roteiros v01"),"ENVIADO","R$ 736"])
A(["LIGAÇÃO","09/11","18:3x","B3 · daqui a pouco ao vivo (voz de IA)","Os 22.432","B3 - Voz de IA.mp3","digite 1",L(DOCR,"📄 roteiros v01"),"ENVIADO","métricas a receber"])
A(["GRUPO","07 e 08/11","—","Convites e tragam o sócio (Black e antigos) · gincana","Black, antigos e alunos ativos","sem mídia","ind-fdg-grupo / ind-la-grupo",L(DOCC,"📄 convites v04"),"ENVIADO","ver aba GRUPO"])
A(["GRUPO","09/11","16:25","É hoje","130 grupos (Black 18 + antigos 112)","texto","ind-fdg-grupo / ind-la-grupo",L(DOCL,"📄 lembretes v02"),"ENVIADO",""])
mapa={1:("Daqui a pouco ao vivo","Última Live 18h25; antigos 18h5x (apagado e trocado)","ENVIADO / APAGADO nos antigos"),2:("Estamos ao vivo","Antigos 18h5x; Black e Última Live 18h57 (com live-0911-gb)","ENVIADO"),3:("Ainda dá tempo (1ª do rodízio Black)","Black · 0272","ENVIADO")}
for i,(h,txt) in enumerate(G,1):
    if "patrimoniobrasil" in txt: A(["GRUPO","09/11",h,"Print do PB por engano","Grupos do PB","—","—",txt,"CANCELADO","nada saiu"]); continue
    pe,pub,st=mapa.get(i,(None,None,None))
    if pe is None:
        if "o.nivelouro" in txt: pe,pub,st=("Pitch · link de vendas","Black (0272) ou todos os grupos","ENVIADO")
        elif "sorteio" in txt.lower() or "sócio" in txt: pe,pub,st=("Rodízio do sorteio","Antigos de 20 em 20 min; nos Black só a 1ª saiu","ENVIADO nos antigos · CANCELADO nos Black")
        else: pe,pub,st=("Print da live borrado com CTA" if "Agora" in txt or "Estou" in txt else "Ao vivo","Black · 0272","ENVIADO")
    lk=re.findall(r"https://\S+",txt); A(["GRUPO","09/11",h,pe,pub,"imagem + legenda",lk[0] if lk else "",txt,st,""])
rows=[(r+[""]*10)[:10] for r in rows]
p("gravar",SID,f"COPIES!A1:J{len(rows)}",json.dumps(rows,ensure_ascii=False))
p("formatar",SID,"COPIES",json.dumps({"regras":[{"r":"A1:J1","fundo":"#7B3F00","cor":"#FFFFFF","negrito":True,"tam":14,"mesclar":True},{"r":"A2:J2","fundo":"#F3F3F3","mesclar":True,"tam":9,"quebra":True},{"r":"A3:J3","fundo":"#D9D9D9","negrito":True},{"r":f"A4:J{len(rows)}","quebra":True,"v":"top"}],"larguras":[[1,70],[2,70],[3,55],[4,220],[5,170],[6,200],[7,200],[8,560],[9,120],[10,200]],"congelar":3},ensure_ascii=False))
print("linhas",len(rows))
