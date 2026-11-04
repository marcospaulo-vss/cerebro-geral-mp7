import html,json,os,subprocess,time,urllib.request,urllib.error
D=os.path.dirname(os.path.abspath(__file__));R='/Users/admcsm/orca/cerebro-geral-mp7';P=R+'/projetos/grupo-participa/elaine/pb-2026-11'
PL=R+'/automacao/planilha-local/planilha.py';env=dict(os.environ,PLANILHA_PONTE=os.path.expanduser('~/.config/planilha/ponte.bak'))
G='https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
def run(*a):
    o=subprocess.run(['python3','-I',PL,*a],capture_output=True,text=True,env=env,timeout=280);d=json.loads(o.stdout) if o.stdout.strip() else {'ok':False,'e':o.stderr[-200:]}
    if not d.get('ok'): raise SystemExit(str(a[:3])+str(d))
    return d['r']
DEST={'vip':'https://sndflw.com/i/patrimonio-brasil','geral':'https://sndflw.com/i/leLpKuo5JJnax63biG07'}
def fora(n,link):
    if n==1: a='{{1}}, é amanhã: segunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil.\n\n'
    else: a=f'{{{{1}}}}, faltam {n} dias para o Seminário Patrimônio Brasil, dias 09, 10 e 11/11, sempre às 19h30.\n\n'
    return a+f'Sua inscrição está confirmada, mas os avisos e o acesso às transmissões saem pelo grupo oficial, e você ainda não entrou.\n\nToque no botão abaixo ou use o link:\n{link}'
def dentro(n):
    a='Lembrete da sua inscrição: {{1}}, amanhã, segunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil.\n\nO link da transmissão será enviado no grupo oficial, um pouco antes de começar.' if n==1 else f'Lembrete da sua inscrição: {{{{1}}}}, faltam {n} dias para o Seminário Patrimônio Brasil, em 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\nO link de cada transmissão será enviado no grupo oficial, um pouco antes de começar.'
    return a+' Fique de olho nas mensagens do grupo.'
DIA={4:('05/11','0511','qui'),3:('06/11','0611','sex'),2:('07/11','0711','sáb'),1:('08/11','0811','dom')}
API=[]
for n in (4,3,2,1):
    dt,c,_=DIA[n];nome='Faltam %d dias'%n if n>1 else 'Falta 1 dia'
    if n!=4: API.append(dict(cod=f'CT-F{n}-G',n=n,peca=f'{nome} · no grupo',pub='🟢 No grupo',tpl=f'pb_2026_11_ct_f{n}_grupo',txt=dentro(n),link='',bt=None))
    for p,pn in (('vip','VIP (MQL)'),('geral','GERAL')):
        l=f'https://o.patrimoniobrasil.com.br/grupo-{p}-{c}'
        API.append(dict(cod=f'CT-F{n}-{p.upper()}',n=n,peca=f'{nome} → grupo {p.upper()}'+(' · recuperação' if n==4 else ''),pub=f'🟠 Fora do grupo {pn}',tpl=(f'pb_2026_11_rec_f4_{p}' if n==4 else f'pb_2026_11_ct_f{n}_{p}'),txt=fora(n,l),link=l,bt='Entrar no grupo',slug=f'grupo-{p}-{c}',dest=DEST[p]))
F='📅 9, 10 e 11/11, às 19h30 (horário de Brasília), ao vivo no YouTube. O link sai aqui no grupo.'
GR=[dict(cod='CT-GRUPO-F3',n=3,peca='Faltam 3 dias',ideia='Dia 1: o problema',txt=f'*FALTAM 3 DIAS* ⏳\n\nNa segunda-feira, 09/11, às 19h30, começa o Seminário Patrimônio Brasil com a pergunta: *Será que a sua família precisa de estruturação patrimonial?*\n\nOs especialistas vão mostrar o que acontece com o patrimônio de uma família quando ninguém se prepara: o que se perde em silêncio e o que o inventário tira de quem fica.\n\n{F}'),
dict(cod='CT-GRUPO-F2',n=2,peca='Faltam 2 dias',ideia='Dia 2: a solução e O Número',txt=f'*FALTAM 2 DIAS* ⏳\n\nNa terça-feira, 10/11, o tema é: *Como evitar o inventário e proteger o seu patrimônio?*\n\nE, durante a transmissão, vamos liberar a calculadora *O Número*: você descobre, ao vivo, o número da sua família.\n\n{F}'),
dict(cod='CT-GRUPO-F1',n=1,peca='Falta 1 dia',ideia='Dia 3 e quem decide junto',txt='*FALTA 1 DIA* 🔴\n\nAmanhã, segunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil.\n\nNa quarta, 11/11, vem *A ferramenta que protege o seu patrimônio de vez*: o sistema, passo a passo. No fim, vamos fazer um convite para quem quiser aplicar na própria família, com uma condição que vale só naquele dia.\n\nUma sugestão: assista com quem decide junto com você sobre o patrimônio da família. O link sai aqui no grupo, amanhã.')]
for x in API+GR: assert 'aula' not in x['txt'].lower()
K=open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
for x in API:
    if not x.get('slug'): continue
    r=urllib.request.Request('https://api.switchy.io/v1/links/create',data=json.dumps({'link':{'domain':'o.patrimoniobrasil.com.br','id':x['slug'],'url':x['dest'],'title':x['peca'],'tags':['pb-2026-11','contagem']}}).encode(),headers={'Api-Authorization':K,'Content-Type':'application/json'},method='POST')
    try: urllib.request.urlopen(r,timeout=40)
    except urllib.error.HTTPError as e: print('link',x['slug'],e.code,e.read()[:120])
prev=[]
for x in API: prev.append(dict(id='previa_ct_'+x['cod'].lower(),tipo='api',img=f"{D}/pb_cont_{x['n']}_ig.jpg",texto=x['txt'].replace('{{1}}','Maria'),rodape='Para parar mensagens, digite SAIR.',botoes=[{'t':x['bt'],'tipo':'url'}] if x['bt'] else [],hora='11:00'))
for x in GR: prev.append(dict(id='previa_ct_'+x['cod'].lower(),tipo='grupo',img=f"{D}/pb_cont_{x['n']}_ig.jpg",texto=x['txt'],hora='11:00',grupo='Patrimônio Brasil'))
json.dump(prev,open(D+'/prev.json','w'),ensure_ascii=False)
json.dump({'API':API,'GR':GR},open(D+'/pecas.json','w'),ensure_ascii=False)
m=['---','tipo: copy','canal: api','atualizado: 2026-11-04','status: revisão','---','','# Contagem · API · 05 a 08/11','','Faltam 4: recuperação, só fora do grupo. Faltam 3 em diante: toda a base. Artes `imagens/pb_cont_<n>_ig.jpg`. Falta aprovar e cadastrar os templates.','']
for x in API: m+=[f"## {x['cod']} · {x['peca']} · `{x['tpl']}`",'']+['> '+l if l else '>' for l in x['txt'].split('\n')]+['']
open(P+'/copy/api/contagem.md','w').write('\n'.join(m))
m=['---','tipo: copy','canal: grupo','atualizado: 2026-11-04','status: revisão','---','','# Contagem · grupos · 06 a 08/11','','Artes `../api/imagens/pb_cont_<n>_ig.jpg`.','']
for x in GR: m+=[f"## {x['cod']} · {x['peca']}",'']+['> '+l if l else '>' for l in x['txt'].split('\n')]+['']
open(P+'/copy/grupo/contagem.md','w').write('\n'.join(m))
print(len(API),len(GR))
