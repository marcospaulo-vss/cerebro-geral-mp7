"""tipo: script
atualizado: 2026-12-03
Teste no 1203 dos templates de API do Meteórico HT34 (mensagens 1 a 3) que a Meta APROVOU, remetente 7946. Um envio por template, uma vez só
(log ~/.local/share/ht34/api_teste_1203.jsonl). Não se registra na planilha (regra do teste). Uso: python3 teste_1203.py [--ver]"""
import json, os, re, sys
from templates import req, FROM, IMG, nome, CJ
C = json.load(open(CJ))
TESTE = re.sub(r'\D', '', open(os.path.expanduser('~/.config/infobip/teste_1203')).read())
LOG = os.path.expanduser('~/.local/share/ht34/api_teste_1203.jsonl'); ja = {json.loads(l)['tpl'] for l in open(LOG)} if os.path.exists(LOG) else set()
s, d = req('GET', f'/whatsapp/2/senders/{FROM}/templates'); T = {t['name']: t for t in d.get('templates', [])}
for k, c in C.items():
    n = nome(c['msg'], c['base']); t = T.get(n, {})
    print(n, t.get('status'), t.get('category'), '(já testado)' if n in ja else '')
    if '--ver' in sys.argv or n in ja or t.get('status') != 'APPROVED' or t.get('category') != 'UTILITY': continue  # Marketing não sai, nem no teste
    m = {'from': FROM, 'to': TESTE, 'content': {'templateName': n, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': ['Marcos']}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG[c['msg']]}}}}
    r = req('POST', '/whatsapp/1/message/template', {'bulkId': f'teste-ht34-api-{c["msg"]}-b{c["base"]}', 'messages': [m]})
    print('   ', r[0], str(r[1])[:120]); open(LOG, 'a').write(json.dumps({'tpl': n, 'r': r[0]}) + '\n')
