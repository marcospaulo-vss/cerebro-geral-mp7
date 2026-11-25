import json,sys,os
sys.path.insert(0,'.'); import parse
T=json.load(open('todos.json')); D=json.load(open('docs2.json')); PV=json.load(open('../prev/previas.json')); GI='https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
LK='https://sndflw.com/i/seminario-2026-12'
os.makedirs('o3',exist_ok=True); [os.remove('o3/'+f) for f in os.listdir('o3')]
sem=[]; out={}
B='/Users/admcsm/orca/cerebro-geral-mp7/projetos/grupo-participa/elaine/sem-07-2026-12/painel'; sys.dont_write_bytecode=True; sys.path.insert(0,B); import conteudo
RR={r['id']:r for r in conteudo.monta()['rot']}
GA={'E003':('V1','A cena'),'E004':('L2','A conta que chega'),'E005':('V2','A história da Fernanda'),'E006':('L3','Isso eu já'),'E007':('V3','O silêncio'),'E002':('L1','A pergunta'),'E031':('L1','Três famílias, três'),'E032':('L1','A fila da lei'),'A015':('L1','A pergunta'),'A016':('L1','Três famílias, três'),'A017':('L1','A fila da lei')}
def gan(k):
    r=RR[GA[k][0]]; b=next(x for x in r['b'] if GA[k][1].lower() in x['n'].lower()); return [f"{r['id']} · {b['n']}"]+[x for x in b['p'] if not x.startswith(('(','[','**'))][:4]
u16=lambda s:len(s.encode('utf-16-le'))//2
def imgs(k,c):
    k2=k if k in PV else {'API':'vazio-api','GRUPO':'vazio-grupo','SMS':'vazio-sms','LIGAÇÃO':'vazio-lig'}.get(c)
    return PV.get(k2)
def dele(a,b): return {'deleteContentRange':{'range':{'startIndex':a,'endIndex':b}}}
def par(a,b,s): return {'updateParagraphStyle':{'range':{'startIndex':a,'endIndex':b},'paragraphStyle':{'namedStyleType':s},'fields':'namedStyleType'}}
def im(i,n,w,h): return {'insertInlineImage':{'uri':f'{GI}previa_{n}.jpg','location':{'index':i},'objectSize':{'width':{'magnitude':w,'unit':'PT'},'height':{'magnitude':h,'unit':'PT'}}}}
def bloco(at,link,I):
    t1=f'Link: {link}\n'; t2='Prévia\n'; t=t1+t2+'\n'*len(I); L=u16(t); a=at+u16(t1); b=a+u16(t2)
    return [{'insertText':{'location':{'index':at},'text':t}},par(at,at+L,'NORMAL_TEXT'),par(a,b,'HEADING_2')]+[im(b+j,*I[j]) for j in reversed(range(len(I)))]
for k,v in T.items():
    d=D.get(v['doc'])
    if not d: sem.append(k); continue
    P=parse.paras(d); I=imgs(k,v['canal']); H2={p[2].strip():p for p in reversed(P) if p[3]=='HEADING_2'}; link=v['link'] or 'a definir'
    if not I: sem.append(k+' sem prévia'); continue
    if 'Prévia' in H2 and v['canal']!='ONB': sem.append(k+' já tem prévia'); continue
    q=[]
    if 'Ficha' in H2:
        if 'Cuidados' in H2: q.append(dele(H2['Cuidados'][0],H2['Copy'][0]))
        nx=H2.get('Gancho do roteiro') or H2.get('Copy')
        # nas peças de aquecimento não há gancho antes da Copy: o tema some e a Copy vem em seguida
        fim=nx[0]; ini=P[1][0]
        if 'Gancho do roteiro' not in H2:
            q=[]
            if k in GA: x='Gancho do roteiro\n'+'\n'.join(gan(k))+'\n'; a=H2['Arte'][0]; q=[{'insertText':{'location':{'index':a},'text':x}},par(a+18,a+u16(x),'NORMAL_TEXT'),par(a,a+17,'HEADING_2')]
        q+=[dele(ini,fim)]+bloco(ini,link,I)
        if k=='E006': pass
    elif v['canal']=='ONB':
        tb=next(e for e in (d.get('body') or d['tabs'][0]['documentTab']['body'])['content'] if 'table' in e); f=next(p for p in P if p[3]=='HEADING_2')
        pr=H2['Prévia']; j=P.index(pr); pt=P[j+1]; cp=H2['Copy']
        # de baixo para cima: copy (assunto), prévia, tabela
        val=lambda lab: next((P[i+1][2].rstrip('\n') for i,p in enumerate(P) if p[2]==lab+'\n'),'')
        if k.startswith('email'): q.append({'insertText':{'location':{'index':cp[1]},'text':f"Assunto: {val('Assunto')}\nPrévia: {val('Pré-cabeçalho')}\nBotão: {val('Botão')}\n"}})
        q+= [dele(pt[0],pt[1]-1),{'insertText':{'location':{'index':pt[0]},'text':'\n'*(len(I)-1)}}] if len(I)>1 else [dele(pt[0],pt[1]-1)]
        q+=[im(pt[0]+j,*I[j]) for j in reversed(range(len(I)))]
        t=f'Link: {v["link"] or "esta mensagem não leva link"}\n'
        q+=[dele(tb['startIndex'],f[0]),{'insertText':{'location':{'index':tb['startIndex']},'text':t}},par(tb['startIndex'],tb['startIndex']+u16(t),'NORMAL_TEXT')]
    else:
        h=next(p for p in P if p[3]=='HEADING_2' or p[2].startswith('Assunto:')); ini=P[1][0]; e=P[-1][1]-1; x='\nGancho do roteiro\n'+'\n'.join(gan(k)); q+=[{'insertText':{'location':{'index':e},'text':x}},par(e+1,e+18,'HEADING_2'),par(e+19,e+u16(x),'NORMAL_TEXT'),dele(ini,h[0])]+bloco(ini,'a definir',I)
    out[k]={'documentId':v['doc'],'requests':q,'writeControl':{'requiredRevisionId':d['revisionId']}}
    json.dump(out[k],open(f'o3/{k}.json','w'),ensure_ascii=False)
json.dump(out,open('ops.json','w'),ensure_ascii=False); print(len(out),sem,sum(len(json.dumps(x)) for x in out.values())//1000,'KB'); print(json.dumps(out['G023'],ensure_ascii=False)[:1500]); print(json.dumps(out['email-04'],ensure_ascii=False)[:1200])
