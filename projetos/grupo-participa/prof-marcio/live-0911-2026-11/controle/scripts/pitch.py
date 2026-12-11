import json,urllib.request,urllib.parse,os,sys,re,datetime
K=open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
U=open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
def v3(p): return json.load(urllib.request.urlopen(urllib.request.Request(U+p,headers={'Api-Token':K}),timeout=60))
def v1(a,d):
    q=urllib.parse.urlencode({'api_key':K,'api_action':a,'api_output':'json'})
    return json.load(urllib.request.urlopen(urllib.request.Request(U+'/admin/api.php?'+q,data=urllib.parse.urlencode(d).encode()),timeout=60))
m=v3('/api/3/messages/7218')['message'];h=m['html']
R=[('>Começou.<','>As inscrições abriram.<'),
('Começou. Hoje você vê a Holding da família Silva montada do começo ao fim, e quem estiver ao vivo ganha um presente.','Acabei de abrir, ao vivo, as inscrições do Método Perfeito 2027, com a condição exclusiva de quem está comigo hoje. Restam 30 vagas para o bônus de revisão do primeiro caso: 8 quintas comigo, de 14/01 a 11/03/2027.'),
('O acesso à live está no botão abaixo:','Garanta a sua vaga pelo botão abaixo:'),
('Entrar na live','Garantir minha vaga')]
for a,b in R:
    assert h.count(a)==1,a; h=h.replace(a,b)
h=re.sub(r'https://o\.dominiodometodo\.com\.br/live-0911-pc-email','https://o.nivelouro.com.br/email',h)
assert 'o.nivelouro.com.br/email' in h and 'live-0911' not in h
LS={'L1':694,'L2':695,'L3':696,'L4':697,'L5':698,'L6':699}
modo=sys.argv[1]
if modo=='teste':
    r=v1('message_add',{'format':'html','subject':'As inscrições abriram, ao vivo','preheader_text':'Condição exclusiva de quem está na live','fromemail':m['fromemail'],'fromname':m['fromname'],'reply2':m['fromemail'],'priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':h,'p[694]':694})
    c=v1('campaign_create',{'type':'single','name':'[mp-live-0911] TESTE pitch','status':'0','public':'0','tracklinks':'all','p[694]':694,f'm[{r["id"]}]':'100'})
    print(v1('campaign_send',{'email':open(os.path.expanduser('~/.config/activecampaign/test_email')).read().strip(),'campaignid':c['id'],'messageid':r['id'],'type':'mime','action':'test'}).get('result_message'));sys.exit()
now=datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
for l,lid in LS.items():
    r=v1('message_add',{'format':'html','subject':'As inscrições abriram, ao vivo','preheader_text':'Condição exclusiva de quem está na live','fromemail':m['fromemail'],'fromname':m['fromname'],'reply2':m['fromemail'],'priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':h,f'p[{lid}]':lid})
    c=v1('campaign_create',{'type':'single','name':f'[mp-live-0911] E-MAIL · PITCH · {l}','sdate':now,'status':'1','public':'0','tracklinks':'all','trackreads':'1','htmlunsub':'1',f'p[{lid}]':lid,f'm[{r["id"]}]':'100'})
    print(l,c.get('id'),c.get('result_message'))
