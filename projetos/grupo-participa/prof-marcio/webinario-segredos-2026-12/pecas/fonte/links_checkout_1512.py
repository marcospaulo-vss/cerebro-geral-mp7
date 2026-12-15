"""tipo: script
atualizado: 2026-12-15
Links de oferta da noite de 15/12 (webinário e Seminário) no Switchy, padrão da planilha Links e UTMs do Victor: sck = source|medium|campaign|content|term."""
import json,os,sys,urllib.request
from urllib.parse import quote
SK=open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
H={'Api-Authorization':SK,'Content-Type':'application/json','User-Agent':'mensageria'}
def req(u,b,m='POST'): return json.load(urllib.request.urlopen(urllib.request.Request(u,json.dumps(b).encode(),H,method=m),timeout=60))
def ver(dom,ids): return {l['id']:l for l in req('https://graphql.switchy.io/v1/graphql',{'query':'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id url uniq}}'%dom,'variables':{'i':ids}})['data']['links']}
def url(base,s,m,c,co,t):
    sck='|'.join([s,m,c,co,t]); return f'{base}?utm_source={s}&utm_medium={m}&utm_campaign={c}&utm_content={co}&utm_term={t}&sck={quote(sck,safe="")}'
EV={
 'web':('o.holdingtotal.com.br','https://holdingtotal.com.br/','holding-total-2026-12','webinario-15-12',
   [('web-grupo','sendflow','grupo','carrinho','Grupos do webinário (SendFlow)'),('web-ga','sendflow','grupo','carrinho-grupos-antigos','Grupos antigos do Marcio (SendFlow)'),
    ('web-api','infobip','api','carrinho','API (Infobip)'),('web-email','ActiveCampaign','email','carrinho','E-mail (ActiveCampaign)'),('web-chat','zoom','chat','carrinho','Chat do Zoom (ao vivo)')]),
 'sem':('o.guardioesdolegado.com.br','https://guardioesdolegado.com.br/sv/','seminario-elaine-2026-12','ultimo-encontro-15-12',
   [('sv-grupo','sendflow','grupo','carrinho','Grupos do Seminário (SendFlow)'),('sv-ga','sendflow','grupo','carrinho-grupos-antigos','Grupos antigos da Elaine (SendFlow)'),
    ('sv-api','infobip','api','carrinho','API (Infobip)'),('sv-email','ActiveCampaign','email','carrinho','E-mail (ActiveCampaign)'),('sv-chat','youtube','chat','carrinho','Chat do YouTube (ao vivo)')]),
}
out={}
for ev,(dom,base,camp,cont,L) in EV.items():
    ex=ver(dom,[x[0] for x in L])
    for slug,s,m,t,canal in L:
        u=url(base,s,m,camp,cont,t)
        if slug in ex:
            if ex[slug]['url']!=u: req(f"https://api.switchy.io/v1/links/{ex[slug]['uniq']}",{'link':{'url':u}},'PUT')
        else: req('https://api.switchy.io/v1/links/create',{'link':{'domain':dom,'id':slug,'url':u,'title':f'{camp} · {cont} · {canal}','tags':[camp,'checkout']}})
    got=ver(dom,[x[0] for x in L])
    for slug,s,m,t,canal in L:
        u=url(base,s,m,camp,cont,t); ok=got.get(slug,{}).get('url')==u
        out.setdefault(ev,[]).append(dict(slug=slug,curto=f'https://{dom}/{slug}',canal=canal,s=s,m=m,c=camp,co=cont,t=t,longo=u,ok=ok))
        print(ev,slug,'OK' if ok else 'FALHOU',got.get(slug,{}).get('url'))
json.dump(out,open('links.json','w'),ensure_ascii=False,indent=1)
