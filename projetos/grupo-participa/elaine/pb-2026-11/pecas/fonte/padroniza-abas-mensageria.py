import json,os,re,subprocess,sys
PL='/Users/admcsm/orca/cerebro-geral-mp7/automacao/planilha-local/planilha.py';ID='1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
env=dict(os.environ,PLANILHA_PONTE=os.path.expanduser('~/.config/planilha/ponte.bak'))
def run(*a):
    o=subprocess.run(['python3','-I',PL,*a],capture_output=True,text=True,env=env,timeout=280)
    d=json.loads(o.stdout) if o.stdout.strip() else {'ok':False,'erro':o.stderr[-200:]}
    if not d.get('ok'): raise SystemExit(f'{a[:3]} {d}')
    return d['r']
ABAS={'API':(1742335956,'AE','#5C6BC0'),'GRUPO':(1554513761,'X','#34A853'),'LIGAÇÃO':(342071615,'U','#F9AB00'),'E-MAIL':(1156325612,'Y','#D32F2F')}
SEC={'🔁':'#F4CCCC','🔴':'#FCE5CD','🟡':'#FFF2CC','🟣':'#D9D2E9','⚪':'#EFEFEF','⚙':'#D0E0E3'}
K=['ENVIADOS','ENTREGUES','% ENTREGA','ABERTOS','% ABERTURA','CLIQUES','% CLIQUE','FALHAS','% FALHAS']
LEIA={'API':'Como ler: cada seção é uma etapa, em ordem de horário · 🟢 no grupo · 🟠 fora do grupo · STATUS: escolha no menu da coluna J (PENDENTE, REVISÃO, APROVADO, AGENDADO, ENVIADO, CANCELADO) · copy no Google Doc (coluna COPY)',
'GRUPO':'Como ler: cada seção é uma etapa, em ordem de horário · mensagens para quem já está nos grupos (VIP e GERAL) · STATUS: escolha no menu da coluna J (PENDENTE, REVISÃO, APROVADO, AGENDADO, ENVIADO, CANCELADO) · copy no Google Doc (coluna COPY)',
'LIGAÇÃO':'Como ler: cada seção é uma etapa, em ordem de horário · ligação gravada do LigueLead · STATUS: escolha no menu da coluna J (PENDENTE, REVISÃO, APROVADO, AGENDADO, ENVIADO, CANCELADO) · copy no Google Doc (coluna COPY)',
'E-MAIL':'Como ler: cada seção é uma etapa, em ordem de horário · STATUS: escolha no menu da coluna J (PENDENTE, REVISÃO, APROVADO, AGENDADO, ENVIADO, CANCELADO) · copy no Google Doc (coluna COPY)'}
def col(i):
    s=''
    i+=1
    while i: i,r=divmod(i-1,26);s=chr(65+r)+s
    return s
lote=[];blocos={}
for ab,(sid,ult,tab) in ABAS.items():
    q="'"+ab+"'"
    v=run('ler',ID,f"{q}!A1:AE230")
    run('gravar',ID,f"{q}!A2",[[LEIA[ab]]].__repr__().replace("'",'"'))
    if ab=='LIGAÇÃO': run('gravar',ID,f"{q}!A3",json.dumps([['="📞 LIGAÇÕES: "&COUNTIF(J7:J100;"ENVIADO")&" enviadas · "&COUNTIF(J7:J100;"AGENDADO")&" agendadas · "&COUNTIF(J7:J100;"PENDENTE")&" pendentes"']],ensure_ascii=False))
    rows={}
    sec=None;cor='#EFEFEF';blk=[];R=[];alt=[]
    regras=[{'r':f'A1:{ult}1','fundo':'#1F1F1F','cor':'#FFFFFF','negrito':True,'tam':14,'v':'middle'},
            {'r':f'A2:{ult}2','fundo':'#F3F3F3','cor':'#555555','negrito':False,'tam':9,'v':'middle'},
            {'r':f'A3:{ult}3','fundo':'#FFF2E5','cor':'#B45309','negrito':True,'tam':11,'v':'middle'},
            {'r':f'A4:{ult}4','fundo':'#FFFFFF'}]
    alt=[[1,1,36],[2,1,24],[3,1,30],[4,1,8]]
    cur=None
    n=max(i for i,r in enumerate(v,1) if any(str(c).strip() for c in r))
    for i,r in enumerate(v,1):
        if i<5: continue
        if i>n: alt.append([i,1,22]); continue
        a=str(r[0]) if r else ''; pop=[c for c in r[1:] if str(c).strip()]
        if a=='ETAPA':
            regras.append({'r':f'A{i}:{ult}{i}','fundo':'#2F2F2F','cor':'#FFFFFF','negrito':True,'tam':9,'h':'center','v':'middle'});alt.append([i,1,28])
            if ab=='GRUPO': run('gravar',ID,f"{q}!K{i}:S{i}",json.dumps([K],ensure_ascii=False))
            if ab=='LIGAÇÃO':
                run('gravar',ID,f"{q}!H{i}:I{i}",json.dumps([['HORÁRIO REAL','TESTE']],ensure_ascii=False));run('gravar',ID,f"{q}!K{i}:S{i}",json.dumps([['ENVIADOS','ENTREGUES','% ENTREGA','ATENDIDOS','% ATENDIDOS','CLIQUES','% CLIQUE','FALHAS','% FALHAS']],ensure_ascii=False))
            cur=[i+1,i];blk.append(cur);continue
        if not a and not pop:
            cur=None; regras.append({'r':f'A{i}:{ult}{i}','fundo':'#FFFFFF'});alt.append([i,1,10]);continue
        if not pop and re.match(r'^[^\wÀ-ÿ]',a):
            e=next((k for k in SEC if a.startswith(k)),None);cor=SEC.get(e,'#EFEFEF')
            regras.append({'r':f'A{i}:{ult}{i}','fundo':cor,'cor':'#1F1F1F','negrito':True,'tam':11,'v':'middle'});alt.append([i,1,30]);cur=None;continue
        if a.startswith('TOTAL') or a.startswith('CUSTO'):
            regras.append({'r':f'A{i}:{ult}{i}','fundo':'#EFEFEF','cor':'#1F1F1F','negrito':True,'tam':10,'v':'middle'});alt.append([i,1,26]);cur=None;continue
        if cur is not None: cur[1]=i
        regras+= [{'r':f'A{i}:{ult}{i}','fundo':'#FFFFFF','cor':'#333333','negrito':False,'tam':10,'v':'middle'},{'r':f'A{i}','fundo':cor,'negrito':True},{'r':f'J{i}','h':'center','negrito':True},{'r':f'K{i}:S{i}','h':'center'}];alt.append([i,1,23])
    blk=[b for b in blk if b[1]>=b[0]];blocos[ab]=blk
    if ab in('GRUPO','LIGAÇÃO'):
        for a,b in blk:
            lin=[]
            for i in range(a,b+1):
                k=str(v[i-1][10]) if len(v[i-1])>10 else ''
                lin.append([f'=IFERROR(L{i}/K{i};"")','', f'=IFERROR(N{i}/L{i};"")','',f'=IFERROR(P{i}/L{i};"")','',f'=IFERROR(R{i}/K{i};"")'])
            for j,cc in enumerate(['M','O','Q','S']):
                run('gravar',ID,f"{q}!{cc}{a}:{cc}{b}",json.dumps([[l[j*2]] for l in lin],ensure_ascii=False))
    lg=[(1,108),(2,84),(3,72),(4,290),(5,72),(6,200),(7,88),(8,110),(9,60),(10,112),(11,78),(12,78),(13,74),(14,78),(15,78),(16,70),(17,70),(18,68),(19,70)]
    for c in range(20,32): lg.append((c,130))
    obs={'API':25,'GRUPO':24,'LIGAÇÃO':21,'E-MAIL':25}[ab];lg.append((obs,360))
    for i in range(0,len(regras),120):
        p={'regras':regras[i:i+120]}
        if i+120>=len(regras): p.update(alturas=alt,larguras=[list(x) for x in lg],congelar=3)
        run('formatar',ID,ab,json.dumps(p,ensure_ascii=False))
    print(ab,'blocos',blk,'regras',len(regras),flush=True)
    lote+=[{'updateSheetProperties':{'properties':{'sheetId':sid,'gridProperties':{'hideGridlines':True,'frozenRowCount':3,'frozenColumnCount':4},'tabColorStyle':{'rgbColor':{'red':int(tab[1:3],16)/255,'green':int(tab[3:5],16)/255,'blue':int(tab[5:7],16)/255}}},'fields':'gridProperties.hideGridlines,gridProperties.frozenRowCount,gridProperties.frozenColumnCount,tabColorStyle'}},
      {'repeatCell':{'range':{'sheetId':sid,'startRowIndex':0,'endRowIndex':240,'startColumnIndex':1,'endColumnIndex':31},'cell':{'userEnteredFormat':{'wrapStrategy':'CLIP'}},'fields':'userEnteredFormat.wrapStrategy'}},
      {'repeatCell':{'range':{'sheetId':sid,'startRowIndex':0,'endRowIndex':240,'startColumnIndex':0,'endColumnIndex':1},'cell':{'userEnteredFormat':{'wrapStrategy':'OVERFLOW_CELL'}},'fields':'userEnteredFormat.wrapStrategy'}}]
    for c,fmt in ((10,'#,##0'),(11,'#,##0'),(13,'#,##0'),(15,'#,##0'),(17,'#,##0')): lote.append({'repeatCell':{'range':{'sheetId':sid,'startRowIndex':4,'endRowIndex':240,'startColumnIndex':c,'endColumnIndex':c+1},'cell':{'userEnteredFormat':{'numberFormat':{'type':'NUMBER','pattern':fmt}}},'fields':'userEnteredFormat.numberFormat'}})
    if ab in('GRUPO','LIGAÇÃO'):
        for c in (12,14,16,18): lote.append({'repeatCell':{'range':{'sheetId':sid,'startRowIndex':4,'endRowIndex':240,'startColumnIndex':c,'endColumnIndex':c+1},'cell':{'userEnteredFormat':{'numberFormat':{'type':'PERCENT','pattern':'0.0%'}}},'fields':'userEnteredFormat.numberFormat'}})
    lote.append({'setDataValidation':{'range':{'sheetId':sid,'startRowIndex':0,'endRowIndex':400,'startColumnIndex':9,'endColumnIndex':10}}})
    for a,b in blk: lote.append({'setDataValidation':{'range':{'sheetId':sid,'startRowIndex':a-1,'endRowIndex':b,'startColumnIndex':9,'endColumnIndex':10},'rule':{'condition':{'type':'ONE_OF_LIST','values':[{'userEnteredValue':x} for x in ('PENDENTE','REVISÃO','APROVADO','AGENDADO','ENVIADO','CANCELADO')]},'strict':True,'showCustomUi':True}}})
    for val,bg,fg in (('ENVIADO','#D9EAD3','#1E6B34'),('AGENDADO','#CFE2F3','#0B5394'),('APROVADO','#D0F0E0','#0F6B4F'),('REVISÃO','#FCE5CD','#B45F06'),('PENDENTE','#FFF2CC','#7F6000'),('CANCELADO','#EFEFEF','#666666')):
        h=lambda s:{'red':int(s[1:3],16)/255,'green':int(s[3:5],16)/255,'blue':int(s[5:7],16)/255}
        lote.append({'addConditionalFormatRule':{'index':0,'rule':{'ranges':[{'sheetId':sid,'startRowIndex':4,'endRowIndex':400,'startColumnIndex':9,'endColumnIndex':10}],'booleanRule':{'condition':{'type':'TEXT_EQ','values':[{'userEnteredValue':val}]},'format':{'backgroundColor':h(bg),'textFormat':{'foregroundColor':h(fg),'bold':True}}}}}})
for sid in (1742335956,1554513761,342071615,1156325612):
    for find,rep,rx in (('AULAS','LIVES',False),('Aulas','Lives',False),(r'Aula ([123])','Dia $1',True),('aulas','lives',False),(r'\baula\b','live',True)):
        lote.append({'findReplace':{'find':find,'replacement':rep,'sheetId':sid,'matchCase':True,'searchByRegex':rx}})
json.dump(lote,open(os.path.dirname(os.path.abspath(__file__))+'/lote.json','w'),ensure_ascii=False)
print('lote',len(lote))
