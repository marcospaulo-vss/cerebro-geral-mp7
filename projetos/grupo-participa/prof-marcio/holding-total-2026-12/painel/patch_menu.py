"""tipo: script · atualizado: 2026-12-15
Menu enxuto do HT34 na tela do sistema: Visão geral, Ativação, Disparos (Grupo, API, E-mail), Automações (API, E-mail), Agenda, Verba.
Some do menu do HT34: API, E-mail, Grupos, SMS, Ligação, Compradores, Evento, Meteórico, Métricas, Materiais, Pessoas, Atualização
(o código continua na tela; o Seminário não muda). Desenho novo em menu_tela.js e menu_tela.css.
Mexe SÓ no nó "Tela" do fluxo "[sem-07-2026-12] PAINEL · tela" (fica desligado). Parte da tela que está no n8n, não do tela.html local.
Guarda cópia do fluxo em ~/.local/share/painel/backup/<data>-menu/. Roda de novo sem duplicar (bloco entre marcas, trocas que já estão feitas são puladas).
Uso: python3 -I patch_menu.py [--mostrar]   (depois: automacao/sistema-mensageria/site/publicar.py --enviar, senão o site da Hostinger não muda)"""
import json, os, re, subprocess, sys, tempfile, time, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'; WF = 'hO1I6Xqv8kzLMVyL'

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as x: t = x.read(); return json.loads(t) if t else {}

x = api('GET', '/workflows/' + WF); no = [n for n in x['nodes'] if n['name'] == 'Tela'][0]; s = no['parameters']['responseBody']; s0 = s
JA, JB, CA, CB = '/* HT34 menu: início */', '/* HT34 menu: fim */', '/* HT34 menu css: início */', '/* HT34 menu css: fim */'
for a, b in ((JA, JB), (CA, CB)):
    while a in s:
        j = s.index(b) + len(b); j += s[j] == '\n'
        s = s[:s.index(a)] + s[j:]
for m in ('/* HT34 abas: fim */', '/* HT34 abas css: fim */'):
    if s.count(m) != 1: sys.exit(f'esperava 1x a marca {m!r} e achei {s.count(m)}x')
js = open(os.path.join(D, 'menu_tela.js'), encoding='utf8').read().strip(); css = open(os.path.join(D, 'menu_tela.css'), encoding='utf8').read().strip()
s = s.replace('/* HT34 abas: fim */', JA + '\n' + js + '\n' + JB + '\n/* HT34 abas: fim */', 1)
s = s.replace('/* HT34 abas css: fim */', CA + '\n' + css + '\n' + CB + '\n/* HT34 abas css: fim */', 1)

def troca(a, b):
    global s
    if b in s: return
    if s.count(a) != 1: sys.exit(f'esperava 1x e achei {s.count(a)}x: {a[:90]!r}')
    s = s.replace(a, b)

# 1. menu do HT34
troca("ABAS_HT=[['geral','Visão geral'],['api','API'],['email','E-mail'],['grupo','Grupos'],['sms','SMS'],['lig','Ligação'],['comp','Compradores','Compradores'],['ativ','Ativação'],['evt','Evento'],['mete','Meteórico','Meteórico'],['agenda','Agenda','Gestão'],['verba','Verba'],['metr','Métricas'],['mat','Materiais'],['pess','Pessoas'],['atu','Atualização']];",
      "ABAS_HT=[['geral','Visão geral'],['ativ','Ativação'],['disp','Disparos','Envios'],['auto','Automações'],['agenda','Agenda','Gestão'],['verba','Verba']];")
# 2. ícones de Disparos (avião de papel) e Automações (o mesmo do fluxo)
troca("I.ativ=SV('<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M8 12.500l2.500 2.500L16 9.500\"/>')}",
      "I.ativ=SV('<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M8 12.500l2.500 2.500L16 9.500\"/>');I.disp=SV('<path d=\"M21 3L3 10.500l7 2.500 2.500 7z\"/><path d=\"M10 13L21 3\"/>');I.auto=I.flux}")
# 3. sub-abas e valores iniciais
troca("var nome=ABAS.filter(function(a){return a[0]==aba})[0][1];",
      "if(!sub.disp)sub.disp='grupo';if(!sub.auto)sub.auto='api';if(!sub.hmf)sub.hmf='tudo';var nome=ABAS.filter(function(a){return a[0]==aba})[0][1];")
troca("'<h1>'+nome+'</h1>')+(aba=='api'?seg('api',",
      "'<h1>'+nome+'</h1>')+(aba=='disp'?seg('disp',[['grupo','Grupo'],['api','API'],['email','E-mail']]):aba=='auto'?seg('auto',[['api','API'],['email','E-mail']]):aba=='api'?seg('api',")
# 4. o que cada aba desenha no HT34
troca("if(aba=='geral')o+=topo(G,d)", "if(aba=='geral'&&PROJ=='ht34')o+=htGeral(G,d);else if(aba=='geral')o+=topo(G,d)")
troca("if(aba=='verba')o+=verbaT(G,d);", "if(aba=='verba')o+=PROJ=='ht34'?htVerba(G,d):verbaT(G,d);")
troca("if(aba=='evt')o+=htEvt(G)}", "if(aba=='evt')o+=htEvt(G);if(aba=='disp')o+=htDisp(G);if(aba=='auto')o+=htAuto(G,d)}")
# 5. redesenha quando mudam as métricas das automações e da ativação
troca("G.liga,G.ht,aba=='grupo'", "G.liga,G.ht,PROJ=='ht34'?[G.recht,G.acht,(G.ativ34||{}).agora]:0,aba=='grupo'")

# confere a sintaxe de todo script embutido com o node
sc = [m.group(1) for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>', s)]
with tempfile.TemporaryDirectory() as td:
    for i, c in enumerate(sc):
        p = os.path.join(td, f's{i}.js'); open(p, 'w', encoding='utf8').write(c)
        r = subprocess.run(['node', '-e', 'new Function(require("fs").readFileSync(process.argv[1],"utf8"))', p], capture_output=True, text=True)
        if r.returncode: sys.exit(f'erro de sintaxe no script {i}: {r.stderr[:600]}')
print('scripts conferidos:', len(sc), '· tamanho', len(s0), '→', len(s))
if s == s0: print('nada mudou'); sys.exit(0)
if '--mostrar' in sys.argv: open(os.path.join(tempfile.gettempdir(), 'tela_menu.html'), 'w', encoding='utf8').write(s); print('gravei', os.path.join(tempfile.gettempdir(), 'tela_menu.html')); sys.exit(0)
pasta = os.path.expanduser('~/.local/share/painel/backup/' + time.strftime('%Y%m%d-%H%M%S') + '-menu'); os.makedirs(pasta, exist_ok=True)
open(os.open(pasta + f'/{WF}.json', os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(json.dumps(x, ensure_ascii=False))
no['parameters']['responseBody'] = s
api('PUT', '/workflows/' + WF, {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': {k: v for k, v in x['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow')}})
print('tela gravada com o menu enxuto do HT34 (o fluxo fica desligado; publique com site/publicar.py --enviar) · cópia em', pasta)
