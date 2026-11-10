import json,urllib.request,urllib.parse,os,sys,re
K=open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
U=open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
def v3(p): return json.load(urllib.request.urlopen(urllib.request.Request(U+p,headers={'Api-Token':K}),timeout=60))
def v1(action,data):
    q=urllib.parse.urlencode({'api_key':K,'api_action':action,'api_output':'json'})
    return json.load(urllib.request.urlopen(urllib.request.Request(U+'/admin/api.php?'+q,data=urllib.parse.urlencode(data).encode()),timeout=60))
LS={'L1':(694,'pc'),'L2':(695,'comp'),'L3':(696,'fdg'),'L4':(697,'ffg'),'L5':(698,'ln'),'L6':(699,'la')}
CRIA=sys.argv[1] in ('cria','teste'); out={}
for cid in ([3806,3812] if sys.argv[1]=='teste' else range(3801,3813)):
    c=v3(f'/api/3/campaigns/{cid}')['campaign']; l=c['name'].split('·')[-1].strip(); mo='18' if 'SEG 18h' in c['name'] else '19'
    lid,code=LS[l]; mid=v3(f'/api/3/campaigns/{cid}/campaignMessages')['campaignMessages'][0]['messageid']
    m=v3(f'/api/3/messages/{mid}')['message']; h=m['html']
    links=sorted(set(re.findall(r'o\.dominiodometodo\.com\.br/[\w-]+',h)))
    assert h.count('Inscreva-se para a live e para o sorteio:')==1 and h.count('Quero me inscrever')==1
    h2=h.replace(f'ind-{code}-email',f'live-0911-{code}-email').replace('Inscreva-se para a live e para o sorteio:','O acesso à live está no botão abaixo:').replace('Quero me inscrever','Entrar na live')
    links2=sorted(set(re.findall(r'o\.dominiodometodo\.com\.br/[\w-]+',h2)))
    bad=[w for w in ('black','friday','aula') if re.search(r'\b'+w+r'\b',re.sub('<[^>]+>',' ',h2),re.I)]
    print(cid,l,mo,repr(m['subject']),links,'->',links2,'bad',bad,flush=True)
    if not CRIA: continue
    assert links2==[f'o.dominiodometodo.com.br/live-0911-{code}-email'] and not bad
    r=v1('message_add',{'format':'html','subject':m['subject'],'preheader_text':m.get('preheader_text') or '','fromemail':m['fromemail'],'fromname':m['fromname'],'reply2':m['fromemail'],'priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':h2,f'p[{lid}]':lid})
    if sys.argv[1]=='teste':
        tc=v1('campaign_create',{'type':'single','name':f'[mp-live-0911] TESTE {mo}h','status':'0','public':'0','tracklinks':'all',f'p[{lid}]':lid,f'm[{r.get("id")}]':'100'})
        print(v1('campaign_send',{'email':open(os.path.expanduser('~/.config/activecampaign/test_email')).read().strip() if os.path.exists(os.path.expanduser('~/.config/activecampaign/test_email')) else '','campaignid':tc.get('id'),'messageid':r.get('id'),'type':'mime','action':'test'}).get('result_message'));continue
    nm=r.get('id')
    cc=v1('campaign_create',{'type':'single','name':f'[mp-live-0911] E-MAIL · SEG {mo}h · LINK DA LIVE · {l}','sdate':f'2026-11-09 {mo}:00:00','status':'1','public':'0','tracklinks':'all','trackreads':'1','htmlunsub':'1',f'p[{lid}]':lid,f'm[{nm}]':'100'})
    out[f'{mo}_{l}']={'lista':lid,'msg':nm,'camp':cc.get('id'),'ok':cc.get('result_code'),'err':cc.get('result_message')}
    print(out[f'{mo}_{l}'],flush=True)
if CRIA: json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'e1819_campanhas.json'),'w'))
