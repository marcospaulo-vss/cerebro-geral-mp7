"""tipo: script · atualizado: 2026-12-16
Recuperação no fluxograma das automações do HT34, no molde do fluxo de Ativação (pedido do Marcos, 16/12: estava em zero).
Troca SÓ o bloco da Ativação (ativ_tela.js, entre as marcas) no fluxo "[sem-07-2026-12] PAINEL · tela" e liga rcMapa no htFluxos.
O patch_ativacao.py de 14/12 não roda mais (o menu mudou em 15/12). Cópia antes em ~/.local/share/painel/backup/<data>-rec/.
Uso: python3 -I patch_rec_fluxo.py [--mostrar]   (depois: automacao/sistema-mensageria/site/publicar.py --enviar)"""
import json, os, sys, time, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'; WF = 'hO1I6Xqv8kzLMVyL'
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as x: t = x.read(); return json.loads(t) if t else {}
x = api('GET', '/workflows/' + WF); no = [n for n in x['nodes'] if n['name'] == 'Tela'][0]; s = no['parameters']['responseBody']; s0 = s
JA, JB = '/* HT34 ativação: início */', '/* HT34 ativação: fim */'
if s.count(JA) != 1 or s.count(JB) != 1: sys.exit('marcas da Ativação não encontradas 1x')
js = open(os.path.join(D, 'ativ_tela.js'), encoding='utf8').read().strip()
s = s[:s.index(JA)] + JA + '\n' + js + '\n' + JB + s[s.index(JB) + len(JB):]
a, b = "dir=haMapa(G);else if(x.id=='compra'", "dir=haMapa(G);else if(rcTem(x.id))dir=rcMapa(G,x.id);else if(x.id=='compra'"
if b not in s:
    if s.count(a) != 1: sys.exit(f'esperava 1x e achei {s.count(a)}x: {a}')
    s = s.replace(a, b)
print('tamanho', len(s0), '→', len(s))
if '--mostrar' in sys.argv: open('/private/tmp/claude-501/s/934781884597/scratchpad/tela_nova.html', 'w').write(s); sys.exit(0)
pasta = os.path.expanduser('~/.local/share/painel/backup/' + time.strftime('%Y%m%d-%H%M%S') + '-rec'); os.makedirs(pasta, exist_ok=True)
open(os.open(pasta + f'/{WF}.json', os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(json.dumps(x, ensure_ascii=False))
no['parameters']['responseBody'] = s
api('PUT', '/workflows/' + WF, {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': {k: v for k, v in x['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow')}})
print('tela gravada · cópia em', pasta)
