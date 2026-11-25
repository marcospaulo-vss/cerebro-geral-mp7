"""HTML dos documentos do aquecimento no modelo novo (25/11): título, link, prévia, arte, copy, gancho do roteiro, modelo de setembro.
Sem ficha, tema e cuidados. Uso: python3 -I docs_aquecimento.py <previas.json> <saida>"""
import sys, os, json, html, hashlib
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../../painel']
import aquecimento as A, disparos_email as X, conteudo
PV=json.load(open(sys.argv[1])); OUT=sys.argv[2]; ID=json.load(open(D+'/aquecimento_ids.json')); GI='https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
R={r['id']:r for r in conteudo.monta()['rot']}; h=lambda t: ''.join(c if ord(c)<0x10000 else f'&#{ord(c)};' for c in html.escape(str(t),quote=False))
ROT={'L1':('L1',['A pergunta','Três famílias, três','A fila da lei']),'L2':('L2',['A conta que chega','Faça a conta','Depois eu vejo']),'L3':('L3',['Isso eu já','A história do seu Roberto','O que a maioria']),'V1':('V1',['A cena']*3),'V2':('V2',['A história da Fernanda']*3),'V3':('V3',['O silêncio']*3)}
MOM={'hoje':0,'1h':1,'agora':2}
def par(t): return '<p>'+h(t).replace('\n','<br>').replace('**','')+'</p>'
def gancho(k):
    a=k.split('-'); rid,bs=ROT[a[0]]; r=R[rid]; n=bs[MOM.get(a[1],0) if len(a)>1 else 0]; b=next((x for x in r['b'] if n.lower() in x['n'].lower()),r['b'][0]); tr=[x for x in b['p'] if not x.startswith(('(','[','**'))][:4]
    return f'<h2>Gancho do roteiro</h2><p><b>{h(rid)} · {h(b["n"])}</b></p><ul>'+''.join(f'<li>{h(x)}</li>' for x in tr)+'</ul>'
def doc(cod,tit,link,pid,arte,copy,k):
    im=''.join(f'<p><img src="{GI}previa_{n}.jpg" width="{round(w*1.333)}"></p>' for n,w,_ in PV[pid])
    H=f'<html><head><meta charset="utf-8"></head><body><h1>{h(tit)}</h1><p><b>Link:</b> {h(link)}</p><h2>Prévia</h2>{im}'+(f'<h2>Arte</h2><p><img src="{GI}{arte}.jpg" width="300"></p>' if arte else '')+f'<h2>Copy</h2>{copy}{gancho(k)}<h2>Modelo de setembro</h2><p>Sem modelo direto de setembro para esta peça.</p><h2>Observações da revisão</h2><p>[anotar aqui]</p></body></html>'
    f=f'{OUT}/{cod}.html'; open(f,'w').write(H); print(json.dumps([cod,tit+f' ({cod})','sha256:'+hashlib.sha256(H.encode()).hexdigest()+':'+f],ensure_ascii=False))
pp=lambda t: ''.join(par(x.replace('*','')) if False else par(x) for x in t.split('\n\n'))
for k,v in A.API.items(): doc(ID['API-'+k],f'AQUECIMENTO · API · {v[0][:5].replace("/","-")} · {v[1].replace(":","h")} · {v[2]}',v[6],'API-'+k,v[3],pp(v[4])+par('Rodapé: '+A.ROD)+par('Botões: '+' e '.join(b[0] for b in v[5])),k)
for k,v in A.G.items(): doc(ID['G-'+k],f'AQUECIMENTO · Grupo · {v[0][:5].replace("/","-")} · {v[1].replace(":","h")} · {v[2]}',v[5],'G-'+k,v[3],pp(v[4]),k)
for c,k in (('E033','L2-1h'),('E034','L2-agora'),('E035','L3-1h'),('E036','L3-agora')):
    v=X.P[c]; doc(c,f'AQUECIMENTO · E-mail · {v[1][:5].replace("/","-")} · {v[2].replace(":","h")} · {v[3]}',v[7],c,'',f'<h3>Assunto</h3>{par(v[4])}<h3>Prévia</h3>{par(v[5])}<h3>Texto</h3>{par("Olá, %FIRSTNAME%,")}'+''.join(par(X.limpo(x)) for x in v[8])+par('Um beijo no coração. Fique com Deus.\nDra. Elaine Montenegro')+f'<h3>Botão</h3>{par(v[6])}',k)
