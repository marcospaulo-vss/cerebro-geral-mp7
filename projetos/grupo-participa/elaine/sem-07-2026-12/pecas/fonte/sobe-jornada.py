"""SÓ DEPOIS DAS 2 APROVAÇÕES. Grava o conteúdo da jornada (jornada.py) nas campanhas da automação 654 do AC e confere. Uso: python3 -I sobe-jornada.py [link-do-formulario]"""
import json, os, sys, urllib.request, urllib.parse, importlib.util as u
D=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True
s=u.spec_from_file_location('j',D+'/jornada.py'); m=u.module_from_spec(s); s.loader.exec_module(m)
C=os.path.expanduser('~/.config/activecampaign/'); BU=open(C+'base_url').read().strip().rstrip('/'); K=open(C+'api_key').read().strip()
def req(me,c,b=None,form=None):
    d=json.dumps(b).encode() if b is not None else (urllib.parse.urlencode(form).encode() if form else None)
    r=urllib.request.Request(BU+c,data=d,method=me,headers={'Api-Token':K,**({'Content-Type':'application/json'} if b is not None else {})})
    with urllib.request.urlopen(r,timeout=60) as x: return json.loads(x.read())
bl={b['id']:b for b in req('GET','/api/3/automations/654/blocks?limit=100')['automationBlocks']}
env=[b for b in sorted(bl.values(),key=lambda b:int(b['ordernum'])) if b['type']=='send']
assert len(env)==len(m.E), len(env)
por={}
for b,e in zip(env,m.E):  # a ordem dos blocos é a ordem da jornada
    cid=b['params']['campaignid']; assert b['params']['emailname'] in (e[5],) or b['params']['emailname'].startswith('[sem-07'), (b['params']['emailname'],e[5])
    cm=req('GET',f'/api/3/campaigns/{cid}/campaignMessages')['campaignMessages']
    if cm: por[e[5]]=(cid,cm[0]['messageid'])
out=[]
for e in m.E:
    n=e[0]; cod=f'email-{int(n):02d}'
    if e[5] not in por: print('FALTA',n,e[5]); continue
    cid,mid=por[e[5]]
    f={'id':mid,'format':'mime','subject':e[5],'fromemail':'apoio@advmais.com','fromname':'Elaine Montenegro','reply2':'apoio@advmais.com','priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':m.corpo(e),'textconstructor':'editor','text':m.texto(e),'p[733]':'733'}
    r=req('POST','/admin/api.php?api_action=message_edit&api_output=json',form=f)
    req('PUT',f'/api/3/campaigns/{cid}/edit',{'name':f'[sem-07-2026-12] E-MAIL · {cod} · JORNADA · {e[4]}'})
    g=req('GET',f'/api/3/messages/{mid}')['message']; h=g['html']
    ok=r['result_code']==1 and g['fromname']=='Elaine Montenegro' and g['fromemail']=='apoio@advmais.com' and 'sem_07_logo_email' in h and 'Poppins' in h and (f'jornada-{n}' in h or e[7]=='F') and e[8][0][:20] in h
    out.append([cod,cid,mid,e[4]]); print(cod,cid,mid,'OK' if ok else 'CONFERIR','FORMULÁRIO PENDENTE' if '[LINK DO' in h else '')
json.dump(out,open(D+'/jornada_ac.json','w'),ensure_ascii=False,indent=1)
print(len(out),'de',len(m.E))

# no ar: sai da lista de versões novas que o painel mostra (depois rode painel/sobe_painel.py)
f=D+'/pendente_ac.json'; feitos={o[0] for o in out}; json.dump([c for c in json.load(open(f)) if c not in feitos],open(f,'w'))
