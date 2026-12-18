"""tipo: script · atualizado: 2026-12-18
Disparos › Evento no HT34 (pedido do Marcos Paulo, 18/12: "no sistema": dia 1, 2, 3 e, dentro, API | Grupo | E-mail com cada mensagem).
Põe evt_tela.js e evt_tela.css na tela do sistema e liga a sub-aba Evento (primeira e padrão) dentro de Disparos. Roda DEPOIS do patch_menu.py.
Mexe SÓ no nó "Tela" do fluxo "[sem-07-2026-12] PAINEL · tela" (fica desligado). Cópia antes em ~/.local/share/painel/backup/<data>-evento/.
Dados: chave evt34 (sobe_evento.py). Uso: python3 -I patch_evento.py [--mostrar]; depois automacao/sistema-mensageria/site/publicar.py --enviar"""
import json, os, re, subprocess, sys, tempfile, time, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'; WF = 'hO1I6Xqv8kzLMVyL'
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as x: t = x.read(); return json.loads(t) if t else {}
x = api('GET', '/workflows/' + WF); no = [n for n in x['nodes'] if n['name'] == 'Tela'][0]; s = no['parameters']['responseBody']; s0 = s
JA, JB, CA, CB = '/* HT34 evento: início */', '/* HT34 evento: fim */', '/* HT34 evento css: início */', '/* HT34 evento css: fim */'
for a, b in ((JA, JB), (CA, CB)):
    while a in s:
        j = s.index(b) + len(b); j += s[j] == '\n'; s = s[:s.index(a)] + s[j:]
js = open(os.path.join(D, 'evt_tela.js'), encoding='utf8').read().strip(); css = open(os.path.join(D, 'evt_tela.css'), encoding='utf8').read().strip()
s = s.replace('/* HT34 abas: fim */', JA + '\n' + js + '\n' + JB + '\n/* HT34 abas: fim */', 1)
s = s.replace('/* HT34 abas css: fim */', CA + '\n' + css + '\n' + CB + '\n/* HT34 abas css: fim */', 1)
def troca(a, b):
    global s
    if b in s: return
    if s.count(a) != 1: sys.exit(f'esperava 1x e achei {s.count(a)}x: {a[:90]!r}')
    s = s.replace(a, b)
troca("if(!sub.disp)sub.disp='grupo'", "if(!sub.disp)sub.disp='evento'")
troca("aba=='disp'?seg('disp',[['grupo','Grupo'],['api','API'],['email','E-mail']])", "aba=='disp'?seg('disp',[['evento','Evento por dia'],['grupo','Grupo'],['api','API'],['email','E-mail']])")
troca("if(aba=='disp')o+=htDisp(G)", "if(aba=='disp')o+=sub.disp=='evento'?htEvento(G):htDisp(G)")
troca("PROJ=='ht34'?[G.recht,G.acht,(G.ativ34||{}).agora]:0", "PROJ=='ht34'?[G.recht,G.acht,(G.ativ34||{}).agora,(G.evt34||{}).agora]:0")
sc = [m.group(1) for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>', s)]
with tempfile.TemporaryDirectory() as td:
    for i, c in enumerate(sc):
        p = os.path.join(td, f's{i}.js'); open(p, 'w', encoding='utf8').write(c)
        r = subprocess.run(['node', '-e', 'new Function(require("fs").readFileSync(process.argv[1],"utf8"))', p], capture_output=True, text=True)
        if r.returncode: sys.exit(f'erro de sintaxe no script {i}: {r.stderr[:600]}')
print('scripts conferidos:', len(sc), '· tamanho', len(s0), '→', len(s))
if s == s0: print('nada mudou'); sys.exit(0)
if '--mostrar' in sys.argv: p = os.path.join(tempfile.gettempdir(), 'tela_evento.html'); open(p, 'w', encoding='utf8').write(s); print('gravei', p); sys.exit(0)
pasta = os.path.expanduser('~/.local/share/painel/backup/' + time.strftime('%Y%m%d-%H%M%S') + '-evento'); os.makedirs(pasta, exist_ok=True)
open(os.open(pasta + f'/{WF}.json', os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(json.dumps(x, ensure_ascii=False))
no['parameters']['responseBody'] = s
api('PUT', '/workflows/' + WF, {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': {k: v for k, v in x['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow')}})
print('tela gravada com Disparos › Evento (publique com site/publicar.py --enviar) · cópia em', pasta)
