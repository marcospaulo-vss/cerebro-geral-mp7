"""tipo: script · atualizado: 2026-12-18
Aba Disparos › Evento do HT34 no sistema (pedido do Marcos Paulo, 18/12 ~10h: "no sistema, não no artefato": um dia por vez,
três colunas lado a lado, API | Grupo | E-mail, cada mensagem separada, com a copy, a arte e se já saiu).
Monta as peças com ../pecas/painel_evento.py --dados (régua, textos dos templates, registro do SendFlow e logs do relógio)
e grava a chave evt34 na tabela ht34_painel do n8n. Só texto de peça e links de mídia; nenhum dado de lead.
Na primeira vez (--fluxo) põe a leitura da chave evt34 no fluxo "[holding-total-2026-12] PAINEL · dados" (mexe só nesse trecho).
Rodar de novo depois de cada envio ou mudança da régua (o próprio painel marca "saiu" quando passa a hora de uma peça agendada).
Uso: python3 -I sobe_evento.py [--fluxo]"""
import json, os, subprocess, sys, time, urllib.parse, urllib.request, urllib.error
D = os.path.dirname(os.path.abspath(__file__))
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
FLUXO, TAB = '[holding-total-2026-12] PAINEL · dados', 'ht34_painel'

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:400]); raise

if '--fluxo' in sys.argv:
    wf = next(w for w in api('GET', '/workflows?limit=250')['data'] if w['name'] == FLUXO); x = api('GET', '/workflows/' + wf['id'])
    A = "const __av = $('Painel guardado').all().find(x => x.json.chave === 'ativ34'); __o.ativ34 = __av ? JSON.parse(__av.json.valor) : null;\n"
    B = "const __ev = $('Painel guardado').all().find(x => x.json.chave === 'evt34'); __o.evt34 = __ev ? JSON.parse(__ev.json.valor) : null;\n"
    mud = 0
    for n in x['nodes']:
        c = n['parameters'].get('jsCode', '')
        if A in c and B not in c: n['parameters']['jsCode'] = c.replace(A, A + B); mud += 1
    if mud:
        pasta = os.path.expanduser('~/.local/share/painel/backup/' + time.strftime('%Y%m%d-%H%M%S') + '-evento'); os.makedirs(pasta, exist_ok=True)
        open(os.open(pasta + '/dados.json', os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(json.dumps(api('GET', '/workflows/' + wf['id']), ensure_ascii=False))
        api('PUT', '/workflows/' + wf['id'], {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': {k: v for k, v in x['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow', 'saveDataSuccessExecution', 'saveExecutionProgress')}})
    print('fluxo de dados:', 'leitura do evt34 posta em', mud, 'nó(s)' if mud else 'já lia o evt34')

v = subprocess.run(['python3', '-I', os.path.join(D, '..', 'pecas', 'painel_evento.py'), '--dados'], capture_output=True, text=True, check=True).stdout
j = json.loads(v); assert j['itens'], 'nenhuma peça'
tb = next(t['id'] for t in api('GET', '/data-tables?limit=100')['data'] if t['name'] == TAB)
f = urllib.parse.quote(json.dumps({'type': 'and', 'filters': [{'columnName': 'chave', 'condition': 'eq', 'value': 'evt34'}]}))
api('DELETE', f'/data-tables/{tb}/rows/delete?filter={f}')
api('POST', f'/data-tables/{tb}/rows', {'data': [{'chave': 'evt34', 'valor': json.dumps(j, ensure_ascii=False), 'quando': str(int(time.time() * 1000))}]})
print('evt34 gravado:', len(j['itens']), 'peças,', len(v) // 1024, 'KB')
# 18/12: depois do evt34, a mensagem fiel de cada peça (msg34) para o "abrir peça" de Disparos
subprocess.run(['python3', '-I', os.path.join(D, 'sobe_mensagens.py')], check=False)
