"""Grava no AC só os e-mails da jornada indicados (automação 654). Uso: python3 -I sobe-so.py 04 08"""
import json,os,sys,urllib.request,urllib.parse
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); so=sys.argv[1:]; sys.argv=['x']; import jornada as m
C=os.path.expanduser('~/.config/activecampaign/'); BU=open(C+'base_url').read().strip().rstrip('/'); K=open(C+'api_key').read().strip()
def req(me,c,b=None,form=None):
    d=json.dumps(b).encode() if b is not None else (urllib.parse.urlencode(form).encode() if form else None)
    return json.loads(urllib.request.urlopen(urllib.request.Request(BU+c,data=d,method=me,headers={'Api-Token':K,**({'Content-Type':'application/json'} if b is not None else {})}),timeout=90).read())
I={x[0]:x for x in json.load(open(D+'/jornada_ac.json'))}; f0=D+'/pendente_ac.json'; pen=json.load(open(f0))
for e in m.E:
    if e[0] not in so: continue
    cod='email-'+e[0]; _,cid,mid,_=I[cod]
    f={'id':mid,'format':'mime','subject':e[5],'fromemail':'apoio@advmais.com','fromname':'Elaine Montenegro','reply2':'apoio@advmais.com','priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':m.corpo(e),'textconstructor':'editor','text':m.texto(e),'p[733]':'733'}
    r=req('POST','/admin/api.php?api_action=message_edit&api_output=json',form=f); req('PUT',f'/api/3/campaigns/{cid}/edit',{'name':f'[sem-07-2026-12] E-MAIL · {cod} · JORNADA · {e[4]}'})
    g=req('GET',f'/api/3/messages/{mid}')['message']; h=g['html']; ok=r['result_code']==1 and g['subject']==e[5] and 'logo_oficial' in h and 'capa_' not in h and 'FORMUL' not in h.upper() and f'jornada-{e[0]}' in h and g['fromname']=='Elaine Montenegro'
    print(cod,cid,mid,'OK' if ok else 'CONFERIR',repr(g.get('preheader_text'))); 
    if ok and cod in pen: pen.remove(cod)
json.dump(pen,open(f0,'w'))
