"""Desenho dos fluxos (API e e-mail) que o painel mostra: textos, botões e prévia dos e-mails. Só copy, nenhum dado de pessoa. Usado por sobe_painel.py; se a copy mudar, rode o sobe_painel.py de novo."""
import json, os, re, subprocess
D=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(D); RAIZ=os.path.abspath(P+'/../../../..')
G='https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
LK='https://sndflw.com/i/seminario-2026-12'
API={
 'api-00':{'t':'Confirmação de inscrição','tipo':'Template de Utilidade','tpl':'insc_u4','img':G+'sem_07_insc.jpg','txt':'Olá! Aqui é a Dra. Elaine Montenegro.\n\nAviso: a sua inscrição no meu Seminário de Estruturação Patrimonial da Família está registrada para os dias 7, 8 e 9 de dezembro, às 19h30 (horário de Brasília), pelo YouTube.\n\nO link de acesso é enviado somente no grupo oficial do WhatsApp. Toque em Entrar no grupo para receber o link.','rod':'Para parar de receber mensagens, aperte Sair.','bot':[['SEM07_GRUPO','Entrar no grupo','grupo'],['SEM07_SAIR','Sair','sair']]},
 'api-00-grupo':{'t':'Link do grupo','tipo':'Resposta ao botão','img':G+'sem_07_grupo.jpg','txt':'Sua inscrição está 98% concluída. ✅\n\n*Falta só 1 passo: entre no grupo oficial do Seminário.*\n\n👉 '+LK+'\n\nÉ lá, e só lá, que eu envio o link de cada encontro e os avisos. Quem não entra, não recebe.\n\nSó eu e a minha equipe falamos por lá. Não é grupo de conversa.','bot':[]},
 'api-00-pergunta':{'t':'Você já entrou no grupo?','tipo':'Automática, 5 segundos depois','txt':'Você já entrou no grupo?\n\nToque em *Já entrei* para eu liberar o próximo passo.','bot':[['SEM07_ENTREI','Já entrei','entrei'],['SEM07_AINDA','Ainda não','ainda']]},
 'api-00-entrei':{'t':'Boas-vindas','tipo':'Resposta ao botão','txt':'Que bom ter você no grupo. 🧡\n\nAnote na sua agenda: *7, 8 e 9 de dezembro, às 19h30 (horário de Brasília), no YouTube.*\n\nFique por perto: é no grupo que eu envio o link de cada encontro.\n\nTe espero no dia 7.\nDra. Elaine Montenegro','bot':[]},
 'api-00-ainda':{'t':'Link de novo','tipo':'Resposta ao botão','txt':'Sem problema. O link é este:\n👉 '+LK+'\n\nLeva menos de 30 segundos. Sem o grupo, o link dos encontros não chega até você.\n\nEntrou? Toque em *Já entrei*.','bot':[['SEM07_ENTREI','Já entrei','entrei']]},
 'api-00-sair':{'t':'Saída confirmada','tipo':'Resposta ao botão','txt':'Pronto. Você não vai mais receber as minhas mensagens sobre este Seminário.','bot':[]},
}
# esperas reais da automação 654 (blocos do AC em 24/11): 1 dia; nos dias 3, 6, 9 e 12 o 2º sai 10 h depois e o seguinte 14 h depois
def emails():
    j=open(P+'/copy/email/jornada/jornada.md').read(); out=[]
    h=open(P+'/copy/email/html/confirmacao_v3.html').read()
    out.append({'cod':'email-00','dia':0,'espera':'na hora','nome':'Confirmação de inscrição','assunto':'Sua vaga está confirmada, %FIRSTNAME% (falta 1 passo)','pre':'','bot':'ENTRAR NO GRUPO','html':h,'auto':'653'})
    ant=0
    for m in re.finditer(r'## (\d\d) · dia (\d+) · (\d)º do dia · (.+?)\n(.*?)(?=\n## |\Z)',j,re.S):
        n,dia,o,nome,c=m.groups(); dia=int(dia); g=lambda k:(re.search(r'\*\*'+k+r':\*\* (.*)',c) or [0,''])[1].strip()
        esp='10 horas depois' if o=='2' else ('14 horas depois' if ant and ant[1]=='2' else '1 dia depois')
        out.append({'cod':'email-'+n,'dia':dia,'espera':esp,'nome':nome.strip(),'assunto':g('Assunto'),'pre':g('Pré-cabeçalho'),'bot':g('Botão'),'html':open(f'{P}/copy/email/jornada/html/jornada_{n}.html').read(),'auto':'654'}); ant=(dia,o)
    return out
def docs():
    f=lambda op,r:json.loads(subprocess.run(['python3','-I','automacao/planilha-local/planilha.py',op,'1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE',r],capture_output=True,text=True,cwd=RAIZ).stdout)['r']
    d={}
    for a,g in zip(f('ler',"'ONBOARDING'!A24:A55"),f('formulas',"'ONBOARDING'!G24:G55")):
        u=re.search(r'"(https://docs[^"]+)"',str(g[0]))
        if u and str(a[0]).startswith('sem-07'): d[a[0].replace('sem-07-2026-12-','')]=u[1]
    return d
def versoes(api,ems):
    import hashlib
    h=lambda x:hashlib.sha1(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:10]
    return {**{k:{'v':h([v['txt'],v.get('img'),v['bot'],v.get('rod')]),'n':v['t']} for k,v in api.items()},**{e['cod']:{'v':h([e['assunto'],e['pre'],e['bot'],e['html']]),'n':e['nome']} for e in ems}}
def copias():
    # e-mails de disparo: o texto que está em Aprovação (pecas/fonte/disparos_email.py)
    import sys, hashlib, importlib.util as u
    sys.dont_write_bytecode=True; s=u.spec_from_file_location('disparos_email',P+'/pecas/fonte/disparos_email.py'); m=u.module_from_spec(s); s.loader.exec_module(m)
    c={k:{'assunto':m.P[k][4],'pre':m.P[k][5],'bot':m.P[k][6],'falta':'' if m.P[k][7]=='G' or str(m.P[k][7]).startswith('http') else m.P[k][7],'obs':m.OBS.get(k,''),'html':m.corpo(k)} for k in m.P}
    s=u.spec_from_file_location('live1',P+'/pecas/fonte/live1/pecas.py'); L=u.module_from_spec(s); s.loader.exec_module(L)
    for k,i in (('email-17','E002'),('email-18','E031'),('email-19','E032')): c[i]={'assunto':L.EMAIL[k][1],'pre':L.EMAIL[k][2],'bot':L.EMAIL[k][3],'falta':'' if L.pronto else '[HORÁRIO E LINK DA LIVE 1]','obs':'','html':L.corpo(k)}
    s=u.spec_from_file_location('aquecimento',P+'/pecas/fonte/aquecimento.py'); A=u.module_from_spec(s); s.loader.exec_module(A); ID=json.load(open(P+'/pecas/fonte/aquecimento_ids.json'))
    for k,i in (('api-15','A015'),('api-16','A016'),('api-17','A017')): c[i]={'texto':L.API[k][1],'img':G+{'api-15':'sem_07_live1_hoje','api-16':'sem_07_live1_1hora','api-17':'sem_07_live1_comecou'}[k]+'.jpg','botoes':[['','Abrir a live'],['','Sair']],'falta':'' if L.pronto else '[HORÁRIO E LINK DA LIVE 1]'}
    for k,v in A.API.items(): c[ID['API-'+k]]={'texto':v[4],'img':G+v[3]+'.jpg','botoes':[['',b[0]] for b in v[5]],'falta':v[6]}
    for k,v in A.G.items(): c[ID['G-'+k]]={'texto':v[4],'img':G+v[3]+'.jpg','falta':v[5]}
    # Faltam 3 dias (04/12): API (aviso aprovado em Utilidade), e-mail E092 e grupo, textos de pecas/fonte/faltam3/
    F=open(P+'/pecas/fonte/faltam3/f3.py').read(); ns={'OI':'Olá! Aqui é a Dra. Elaine Montenegro.\n\n'}
    exec(F[F.index('MOTIVO = ('):F.index('PECA = {')],ns); exec(F[F.rindex('GRUPO_TXT = ('):F.index('EMAIL_SLUG = ')],ns)
    c['F3-API']={'texto':ns['AVISO'],'img':G+'sem_07_f3v2_api.jpg','botoes':[['','Ver mais informações'],['','Sair']],'falta':''}
    c['F3-GRUPO']={'texto':ns['GRUPO_TXT'],'img':G+'sem_07_f3v2_grupo.jpg','falta':''}
    # Faltam 2 e Falta 1 (05 e 06/12): API com imagem e grupo em GIF, textos de pecas/fonte/faltam3/f21.py (e-mails ficam os E011 e E012 de disparos_email.py)
    F=open(P+'/pecas/fonte/faltam3/f21.py').read(); n2={'OI':'Olá! Aqui é a Dra. Elaine Montenegro.\n\n'}; exec(F[F.index('PECA = {'):F.index('EMAIL_SLUG = ')],n2)
    for k,cid in (('api-60','F2-API'),('api-61','F1-API')): p=n2['PECA'][k]; c[cid]={'texto':p[5],'img':G+p[4],'botoes':[['','Ver mais informações'],['','Sair']],'falta':''}
    for cid,(arq,txt) in n2['PECAS_GRUPO'].items(): c[cid]={'texto':txt,'img':G+arq.replace('.mp4','.jpg'),'video':G+arq,'falta':''}
    # CPL 1 · É hoje (07/12): grupo G016 e API A031 (template noite_hoje_u1); e-mail E013 vem de disparos_email.py
    c['G016']={'texto':open(P+'/pecas/fonte/live1/grupo_hoje.txt').read().strip(),'img':G+'sem_07_cpl1_hoje_grupo.jpg','falta':''}
    c['A031']={'texto':'Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é a 1ª noite do Seminário de Estruturação Patrimonial da Família, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.','img':G+'sem_07_cpl1_hoje_api.jpg','botoes':[['','Acessar']],'falta':''}
    # CPL 1 · 1ª noite (07/12, ordem do Marcos 12h): grupo G017–G030 e API A032–A035 de pecas/fonte/noite1/pecas.py (artes novas por peça)
    s=u.spec_from_file_location('noite1',P+'/pecas/fonte/noite1/pecas.py'); N1=u.module_from_spec(s); s.loader.exec_module(N1)
    for i in N1.GRUPO: c[i]={'texto':N1.texto_grupo(i),'img':N1.url(i),**({'video':N1.video(i)} if N1.video(i) else {}),'falta':''}
    for i in N1.API: c[i]={'texto':N1.texto_api(i),'img':N1.url(i),'botoes':[['','Acessar']],'falta':''}
    # CPL 2 · 2ª noite (08/12, da transcrição): grupo G035–G047 e API A037–A040 de pecas/fonte/noite2/pecas.py; e-mails E017, E018, E037, E038 vêm de disparos_email.py
    s=u.spec_from_file_location('noite2',P+'/pecas/fonte/noite2/pecas.py'); N2=u.module_from_spec(s); s.loader.exec_module(N2)
    for i in N2.GRUPO: c[i]={'texto':N2.texto_grupo(i),'img':N2.url(i),**({'video':N2.video(i)} if N2.video(i) else {}),'falta':''}
    for i in N2.API: c[i]={'texto':N2.texto_api(i),'img':N2.url(i),'botoes':[['','Abrir no YouTube'],['','Resumo da 1ª noite']],'falta':''}
    Fe=open(P+'/pecas/fonte/faltam3/email_f3.py').read(); exec(Fe[Fe.index("E.P['E092'] ="):Fe.index('CODIGO = ')],{'E':m})
    c['E092']={'assunto':m.P['E092'][4],'pre':m.P['E092'][5],'bot':m.P['E092'][6],'falta':'','obs':'Botão leva ao grupo do Seminário','html':m.corpo('E092')}
    return c,{k:hashlib.sha1(json.dumps([v.get(z) for z in ('assunto','pre','bot','html','texto','img')],ensure_ascii=False).encode()).hexdigest()[:8] for k,v in c.items()}
def no_ar(cods):
    """Assunto, pré-cabeçalho e HTML que estão no AC agora (o que a pessoa recebe), para os e-mails com versão nova em aprovação.
    email-NN da confirmação e da jornada = mensagem 7431+NN no AC (conferido em 26/11)."""
    import urllib.request
    d=os.path.expanduser('~/.config/activecampaign/'); K=open(d+'api_key').read().strip(); U=open(d+'base_url').read().strip().rstrip('/')
    o={}
    for c in cods:
        n=int(c[-2:])
        if n>16: continue
        m=json.loads(urllib.request.urlopen(urllib.request.Request(f'{U}/api/3/messages/{7431+n}',headers={'Api-Token':K}),timeout=60).read())['message']
        o[c]={'assunto':m['subject'],'pre':m.get('preheader_text') or '','html':m.get('html') or ''}
    return o
def pendentes():
    f=P+'/pecas/fonte/pendente_ac.json'
    return json.load(open(f)) if os.path.exists(f) else []
MODELOS=json.load(open(D+'/modelos.json'))
def monta():
    em=emails()
    import sys; sys.path.insert(0,D); import conteudo
    cp,vc=copias()
    return {'copias':cp,'vc':vc,'pendAC':pendentes(),'noAr':no_ar(pendentes()),'conteudo':conteudo.monta(),'modelos':MODELOS,'versoes':versoes(API,em),'setembro':json.load(open(D+'/setembro.json')),'api':API,'emails':em,'docs':docs(),'planilha':'https://docs.google.com/spreadsheets/d/1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE/edit'}
if __name__=='__main__':
    f=monta(); print(len(json.dumps(f)),len(f['emails']),len(f['docs'])); [print(e['cod'],e['dia'],e['espera'],e['assunto'],'|',e['bot']) for e in f['emails']]
