"""tipo: script · atualizado: 2026-12-14
Põe a aba Ativação do HT34 na tela do sistema (ativ_tela.js e ativ_tela.css), mexendo SÓ no fluxo "[sem-07-2026-12] PAINEL · tela".
Parte da tela que está no ar (não do tela.html local: em 14/12 o local estava com trechos duplicados de merge, hub0 em dobro).
Guarda cópia do fluxo antes em ~/.local/share/painel/backup/<data>-ativacao/. Roda de novo sem duplicar (troca o bloco entre marcas).
Uso: python3 -I patch_ativacao.py [--mostrar]   (depois: automacao/sistema-mensageria/site/publicar.py --enviar, senão o site da Hostinger não muda)"""
import json, os, sys, time, urllib.request, urllib.error
D = os.path.dirname(os.path.abspath(__file__))
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'; WF = 'hO1I6Xqv8kzLMVyL'

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as x: t = x.read(); return json.loads(t) if t else {}

x = api('GET', '/workflows/' + WF); no = [n for n in x['nodes'] if n['name'] == 'Tela'][0]; s = no['parameters']['responseBody']; s0 = s
JA, JB, CA, CB = '/* HT34 ativação: início */', '/* HT34 ativação: fim */', '/* HT34 ativação css: início */', '/* HT34 ativação css: fim */'
for a, b in ((JA, JB), (CA, CB)):
    if a in s: s = s[:s.index(a)] + s[s.index(b) + len(b):]
js = open(os.path.join(D, 'ativ_tela.js'), encoding='utf8').read().strip(); css = open(os.path.join(D, 'ativ_tela.css'), encoding='utf8').read().strip()
s = s.replace('/* HT34 abas: fim */', JA + '\n' + js + '\n' + JB + '\n/* HT34 abas: fim */', 1)
s = s.replace('/* HT34 abas css: fim */', CA + '\n' + css + '\n' + CB + '\n/* HT34 abas css: fim */', 1)
def troca(a, b):
    global s
    if b in s: return
    if s.count(a) != 1: sys.exit(f'esperava 1x e achei {s.count(a)}x: {a[:80]!r}')
    s = s.replace(a, b)
troca("['comp','Compradores','Compradores'],['evt'", "['comp','Compradores','Compradores'],['ativ','Ativação'],['evt'")
troca("I.evt=SV('<rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"2.500\"/><path d=\"M3 10h18M8 3v4M16 3v4M8 14h3v3H8z\"/>')",
      "I.evt=SV('<rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"2.500\"/><path d=\"M3 10h18M8 3v4M16 3v4M8 14h3v3H8z\"/>');I.ativ=SV('<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M8 12.500l2.500 2.500L16 9.500\"/>')")
troca("var h=HT(G),FL=h.fluxos,d=testes", "var h=HT(G),FL=haFluxos(h.fluxos),d=testes")
troca("else if(x.id=='compra'&&FX.api['compra-1'])dir=htCompra(G,h,d,x);", "else if(x.id=='ativa'&&((d0()||{}).ativ34||{}).comp)dir=haMapa(G);else if(x.id=='compra'&&FX.api['compra-1'])dir=htCompra(G,h,d,x);")
troca("if(aba=='comp')o+=htComp(G);if(aba=='evt')", "if(aba=='comp')o+=htComp(G);if(aba=='ativ')o+=htAtiv34(G);if(aba=='evt')")
print('tamanho', len(s0), '→', len(s))
if '--mostrar' in sys.argv: open('/private/tmp/claude-501/s/017228888524/scratchpad/tela_nova.html', 'w').write(s); sys.exit(0)
pasta = os.path.expanduser('~/.local/share/painel/backup/' + time.strftime('%Y%m%d-%H%M%S') + '-ativacao'); os.makedirs(pasta, exist_ok=True)
open(os.open(pasta + f'/{WF}.json', os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(json.dumps(x, ensure_ascii=False))
no['parameters']['responseBody'] = s
api('PUT', '/workflows/' + WF, {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': {k: v for k, v in x['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow')}})
print('tela gravada com a aba Ativação (o fluxo fica desligado; publique com site/publicar.py --enviar) · cópia em', pasta)
