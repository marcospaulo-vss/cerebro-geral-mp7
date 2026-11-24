"""Confere, daqui do Mac, se os convites dos grupos abrem (o WhatsApp recusa o servidor do n8n: 429) e grava no painel. Uso: python3 -I confere_convites.py"""
import json, os, re, time, urllib.request
K=open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); U='https://n8n.grupoparticipa.app.br/api/v1/data-tables/5pmeWE93C18XDlhE/rows'
G={'#1':'Bk9cu1hJrnm3DdcmYB7UEA','#2':'CwBPQeGZ0fK6zjYDzyUU6o'}; out=[]
for n,c in G.items():
    try: h=urllib.request.urlopen(urllib.request.Request('https://chat.whatsapp.com/'+c,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','ignore'); m=re.search(r'property="og:title" content="([^"]*)"',h); ok=bool(m.group(1).strip()) if m else None
    except Exception: ok=None
    out.append({'nome':n,'ok':ok}); time.sleep(2)
q=time.strftime('%Y-%m-%d %H:%M'); d={'filter':{'type':'and','filters':[{'columnName':'chave','condition':'eq','value':'convites'}]},'data':{'chave':'convites','valor':json.dumps(out),'quando':q}}
r=urllib.request.Request(U+'/upsert',data=json.dumps(d).encode(),method='POST',headers={'X-N8N-API-KEY':K,'Content-Type':'application/json'})
print(out,urllib.request.urlopen(r,timeout=30).status)
