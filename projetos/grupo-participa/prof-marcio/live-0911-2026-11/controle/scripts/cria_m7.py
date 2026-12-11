import json,urllib.request,urllib.parse,os,sys
K=open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
U=open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
def v3(p):
    r=urllib.request.Request(U+p,headers={'Api-Token':K});return json.load(urllib.request.urlopen(r,timeout=60))
def v1(action,data):
    q=urllib.parse.urlencode({'api_key':K,'api_action':action,'api_output':'json'})
    r=urllib.request.Request(U+'/admin/api.php?'+q,data=urllib.parse.urlencode(data).encode())
    return json.load(urllib.request.urlopen(r,timeout=60))
m=v3('/api/3/messages/7178')['message']
html=m['html']
LS={'L1':(694,'pc'),'L2':(695,'comp'),'L3':(696,'fdg'),'L4':(697,'ffg'),'L5':(698,'ln')}
out={}
for l,(lid,code) in LS.items():
    h=html.replace('ind-comp-email',f'ind-{code}-email')
    assert f'ind-{code}-email' in h
    r=v1('message_add',{'format':'html','subject':m['subject'],'preheader_text':m.get('preheader_text') or '','fromemail':m['fromemail'],'fromname':m['fromname'],'reply2':m['fromemail'],'priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':h,f'p[{lid}]':lid})
    mid=r.get('id'); 
    c=v1('campaign_create',{'type':'single','name':f'[mp-live-0911] E-MAIL · SEG manhã · M7 3 ao cubo · {l}','status':'0','public':'0','tracklinks':'all','trackreads':'1','htmlunsub':'1',f'p[{lid}]':lid,f'm[{mid}]':'100'})
    out[l]={'lista':lid,'msg':mid,'camp':c.get('id'),'ok':c.get('result_code'),'err':c.get('result_message') if not c.get('result_code') else ''}
    print(l,out[l])
json.dump(out,open('m7_campanhas.json','w'))
