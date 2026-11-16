"""Cria campanha de e-mail do PB no AC (remetente Elaine Montenegro) e manda teste.
Uso: python3 -I campanha-ac.py <peca> <html> <listids,> <assunto> <pre> <rascunho | AAAA-MM-DD HH:MM no horário de Brasília (a conta do AC está em Brasília; em 16/11 o horário "de Chicago" disparou na hora)> [email-teste]"""
import json, os, sys, urllib.parse, urllib.request
H = os.path.expanduser
U = open(H('~/.config/activecampaign/base_url')).read().strip(); K = open(H('~/.config/activecampaign/api_key')).read().strip()
peca, htmlf, listas, assunto, pre, sdate, *teste = sys.argv[1:]

def v1(action, data, metodo='POST'):
    q = urllib.parse.urlencode({'api_action': action, 'api_key': K, 'api_output': 'json', **({} if metodo == 'POST' else data)})
    req = urllib.request.Request(f'{U}/admin/api.php?{q}', data=urllib.parse.urlencode(data).encode() if metodo == 'POST' else None, method=metodo)
    return json.load(urllib.request.urlopen(req))

d = {'format': 'html', 'subject': assunto, 'preheader_text': pre, 'fromemail': 'apoio@advmais.com', 'fromname': os.environ.get('FROMNAME', 'Elaine Montenegro'),
     'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor',
     'html': open(htmlf).read(), 'textconstructor': 'external'}
for l in listas.split(','): d[f'p[{l}]'] = l
m = v1('message_add', d)
if not m.get('id'): sys.exit(json.dumps(m))
urllib.request.urlopen(urllib.request.Request(f"{U}/api/3/messages/{m['id']}", data=json.dumps({'message': {'preheader_text': pre}}).encode(),
                                              method='PUT', headers={'Api-Token': K, 'Content-Type': 'application/json'}))
c = {'type': 'single', 'name': f'[pb-2026-11] E-MAIL · {peca}', 'status': '0' if sdate == 'rascunho' else '1', 'public': '1',
     'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-10-26 00:00:00' if sdate == 'rascunho' else sdate + ':00',
     f"m[{m['id']}]": '100'}
for l in listas.split(','): c[f'p[{l}]'] = l
r = v1('campaign_create', c)
res = {'peca': peca, 'campanha': r.get('id'), 'mensagem': m['id'], 'r': r.get('result_message')}
if teste and r.get('id'):
    t = v1('campaign_send', {'email': teste[0], 'campaignid': r['id'], 'messageid': m['id'], 'type': 'mime', 'action': 'test'}, 'GET')
    res['teste'] = t.get('result_message')
print(json.dumps(res, ensure_ascii=False))
