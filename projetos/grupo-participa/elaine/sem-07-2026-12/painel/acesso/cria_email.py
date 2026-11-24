"""Cria no ActiveCampaign a lista, o campo e o e-mail de criar/trocar senha do painel. Guarda os IDs em ids.json. Não envia nada. Uso: python3 -I cria_email.py"""
import json, os, urllib.request, urllib.parse, urllib.error
D=os.path.dirname(os.path.abspath(__file__)); C=os.path.expanduser('~/.config/activecampaign/'); BU=open(C+'base_url').read().strip().rstrip('/'); K=open(C+'api_key').read().strip()
def req(me,c,b=None,form=None):
    d=json.dumps(b).encode() if b is not None else (urllib.parse.urlencode(form).encode() if form else None)
    r=urllib.request.Request(BU+c,data=d,method=me,headers={'Api-Token':K,**({'Content-Type':'application/json'} if b is not None else {})})
    try:
        with urllib.request.urlopen(r,timeout=60) as x: return json.loads(x.read())
    except urllib.error.HTTPError as e: print(me,c,e.code,e.read().decode()[:400]); raise
def v1(a,form): return req('POST',f'/admin/api.php?api_action={a}&api_output=json',form=form)
P=D+'/ids.json'; I=json.load(open(P)) if os.path.exists(P) else {}
if 'lista' not in I:
    r=req('POST','/api/3/lists',{'list':{'name':'[PAINEL] ACESSO','stringid':'painel-acesso','sender_url':'https://advmais.com','sender_reminder':'Você tem acesso ao painel de mensageria.'}}); I['lista']=r['list']['id']
if 'campo' not in I:
    r=req('POST','/api/3/fields',{'field':{'type':'text','title':'Painel Link','descript':'Link de criar ou trocar senha do painel','perstag':'PAINEL_LINK','visible':0,'isrequired':0}}); I['campo']=r['field']['id']
    req('POST','/api/3/fieldRels',{'fieldRel':{'field':I['campo'],'relid':I['lista']}})
F='font-family:Poppins,Arial,Helvetica,sans-serif;'
html=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Acesso ao painel</title></head><body style="margin:0;padding:0;background:#ffffff;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:0 18px 32px;"><table role="presentation" width="520" cellpadding="0" cellspacing="0" style="max-width:520px;width:100%;"><tr><td style="height:6px;background:#F2690D;border-radius:0 0 6px 6px;font-size:1px;line-height:6px;">&nbsp;</td></tr><tr><td style="padding:30px 0 8px;{F}font-size:22px;font-weight:700;color:#222;">Crie a sua senha do painel</td></tr><tr><td style="{F}font-size:16px;line-height:1.6;color:#333;padding:0 0 22px;">Olá, %FIRSTNAME%. Use o botão abaixo para criar a sua senha no primeiro acesso, ou para trocar a senha que você esqueceu.</td></tr><tr><td style="padding:0 0 22px;"><a href="%PAINEL_LINK%" style="display:inline-block;background:#F2690D;color:#fff;text-decoration:none;{F}font-size:17px;font-weight:700;padding:15px 30px;border-radius:10px;">Criar ou trocar senha</a></td></tr><tr><td style="{F}font-size:14px;line-height:1.6;color:#666;">O link funciona uma vez só e vale por 1 hora. Se você não pediu, ignore este e-mail: a sua senha continua a mesma.</td></tr><tr><td style="{F}font-size:11px;color:#999;padding-top:26px;">%SENDER-INFO-SINGLELINE%<br><a href="%UNSUBSCRIBELINK%" style="color:#999;">Sair desta lista</a></td></tr></table></td></tr></table></body></html>'''
txt='Crie ou troque a sua senha do painel: %PAINEL_LINK%\n\nO link funciona uma vez e vale por 1 hora. Se você não pediu, ignore este e-mail.\n\n%SENDER-INFO-SINGLELINE%\n%UNSUBSCRIBELINK%'
f={'format':'mime','subject':'Seu acesso ao painel de mensageria','fromemail':'apoio@advmais.com','fromname':'Painel de Mensageria','reply2':'apoio@advmais.com','priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':html,'textconstructor':'editor','text':txt,f"p[{I['lista']}]":I['lista']}
if 'msg' in I: print(v1('message_edit',{**f,'id':I['msg']}).get('result_message'))
else: I['msg']=v1('message_add',f)['id']
if 'camp' not in I:
    r=v1('campaign_create',{'type':'single','name':'[PAINEL] Criar ou trocar senha','status':'0','public':'0','tracklinks':'none','trackreads':'0',f"p[{I['lista']}]":I['lista'],f"m[{I['msg']}]":'100'}); print(r.get('result_message')); I['camp']=r['id']
json.dump(I,open(P,'w'),indent=1); print(I)
