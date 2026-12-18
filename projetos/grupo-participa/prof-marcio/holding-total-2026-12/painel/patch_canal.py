"""tipo: script · atualizado: 2026-12-18
Disparos do HT34 no modelo do Seminário (pedido do Marcos 18/12 11h, print da API › Disparos do Seminário: "tudo de mensageria dessa forma, Dia 1, Dia 2, Dia 3").
Põe canal_tela.js na tela, as fases VÉSPERA e DIA 1 a 3 no HT_FASES e troca a sub-aba de Disparos: API, Grupo e E-mail viram o caminho de cartões por fase;
"Dia em colunas" (htEvento) continua. Mexe SÓ no nó "Tela" do fluxo "[sem-07-2026-12] PAINEL · tela". Cópia antes em ~/.local/share/painel/backup/<data>-canal/.
Uso: python3 -I patch_canal.py [--mostrar]; depois automacao/sistema-mensageria/site/publicar.py --enviar"""
import json, os, re, subprocess, sys, tempfile, time, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'; WF = 'hO1I6Xqv8kzLMVyL'
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as x: t = x.read(); return json.loads(t) if t else {}
x = api('GET', '/workflows/' + WF); no = [n for n in x['nodes'] if n['name'] == 'Tela'][0]; s = no['parameters']['responseBody']; s0 = s
JA, JB = '/* HT34 canal: início */', '/* HT34 canal: fim */'
while JA in s:
    j = s.index(JB) + len(JB); j += s[j] == '\n'; s = s[:s.index(JA)] + s[j:]
s = s.replace('/* HT34 abas: fim */', JA + '\n' + open(os.path.join(D, 'canal_tela.js'), encoding='utf8').read().strip() + '\n' + JB + '\n/* HT34 abas: fim */', 1)
def troca(a, b):
    global s
    if b in s: return
    if s.count(a) != 1: sys.exit(f'esperava 1x e achei {s.count(a)}x: {a[:90]!r}')
    s = s.replace(a, b)
troca('["COMPRADORES", "Compradores · imersão 18 a 20/12"]]', '["COMPRADORES", "Compradores · imersão 18 a 20/12"], ["VÉSPERA", "Véspera · 17/12"], ["DIA 1", "Dia 1 · 18/12"], ["DIA 2", "Dia 2 · 19/12"], ["DIA 3", "Dia 3 · 20/12"]]')
troca("if(!sub.disp)sub.disp='evento'", "if(!sub.disp)sub.disp='api'")
troca("aba=='disp'?seg('disp',[['evento','Evento por dia'],['grupo','Grupo'],['api','API'],['email','E-mail']])", "aba=='disp'?seg('disp',[['api','API'],['grupo','Grupo'],['email','E-mail'],['evento','Dia em colunas']])")
# "sem conexão": só depois de 2 falhas seguidas de rede, com nova tentativa em 3 s; erro de desenho não vira "sem conexão" (18/12)
troca(".catch(function(){erro='sem conexão, tentando de novo'})}", ".catch(function(e){if(e instanceof TypeError&&/fetch|network|load/i.test(e.message)||e instanceof SyntaxError){window.FALHA=(window.FALHA||0)+1;if(window.FALHA>1)erro='sem conexão, tentando de novo';setTimeout(busca1,3000)}else if(window.console)console.error(e)})}")
troca("D=j;CACHE[u0]=j;aplicaOV();erro='';", "D=j;CACHE[u0]=j;aplicaOV();erro='';window.FALHA=0;")
troca("E(FX?FX.api['api-00-sair'].txt:'')", "E(FX&&FX.api&&FX.api['api-00-sair']?FX.api['api-00-sair'].txt:'')")
troca("' · final 1864<b>'", "' · final '+(PROJ=='ht34'?'7946':'1864')+'<b>'")
troca("if(aba=='disp')o+=sub.disp=='evento'?htEvento(G):htDisp(G)", "if(aba=='disp')o+=sub.disp=='evento'?htEvento(G):htCanal(G)")
sc = [m.group(1) for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>', s)]
with tempfile.TemporaryDirectory() as td:
    for i, c in enumerate(sc):
        p = os.path.join(td, f's{i}.js'); open(p, 'w', encoding='utf8').write(c)
        r = subprocess.run(['node', '-e', 'new Function(require("fs").readFileSync(process.argv[1],"utf8"))', p], capture_output=True, text=True)
        if r.returncode: sys.exit(f'erro de sintaxe no script {i}: {r.stderr[:600]}')
print('scripts conferidos:', len(sc), '· tamanho', len(s0), '→', len(s))
if s == s0: print('nada mudou'); sys.exit(0)
if '--mostrar' in sys.argv: p = os.path.join(tempfile.gettempdir(), 'tela_canal.html'); open(p, 'w', encoding='utf8').write(s); print('gravei', p); sys.exit(0)
pasta = os.path.expanduser('~/.local/share/painel/backup/' + time.strftime('%Y%m%d-%H%M%S') + '-canal'); os.makedirs(pasta, exist_ok=True)
open(os.open(pasta + f'/{WF}.json', os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(json.dumps(x, ensure_ascii=False))
no['parameters']['responseBody'] = s
api('PUT', '/workflows/' + WF, {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': {k: v for k, v in x['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow')}})
print('tela gravada com Disparos no modelo do Seminário · cópia em', pasta)
