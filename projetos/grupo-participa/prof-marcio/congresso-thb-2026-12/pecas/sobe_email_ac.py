"""tipo: script · atualizado: 2026-11-30
Sobe o HTML, o assunto e o pré-cabeçalho numa mensagem de campanha do AC (rascunho). Não envia nada.
Uso: python3 -I sobe_email_ac.py <message_id> <arquivo.html> "<assunto>" "<preheader>" """
import json, os, sys, urllib.request
B = open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
K = open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
mid, arq, assunto, pre = sys.argv[1:5]
html = open(arq).read()
b = {'message': {'html': html, 'subject': assunto, 'preheader_text': pre, 'name': assunto.replace('%FIRSTNAME%, ', '')[:100]}}
r = urllib.request.Request(f'{B}/api/3/messages/{mid}', data=json.dumps(b).encode(), method='PUT', headers={'Api-Token': K, 'Content-Type': 'application/json'})
d = json.load(urllib.request.urlopen(r, timeout=60))['message']
print(mid, d['subject'], '|', d.get('preheader_text'), '| html', len(d['html']), 'confere', d['html'] == html)
