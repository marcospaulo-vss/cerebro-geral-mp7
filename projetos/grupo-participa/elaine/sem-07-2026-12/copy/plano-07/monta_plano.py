"""Monta plano-07.html: plano de mensageria até a 1ª noite (02 a 07/12) para apresentar.
Reaproveita o CSS, as artes (foto, GIF) e a revisão compartilhada da régua dos grupos antigos (copy/grupo/antigos/regua-modelo.html).
Peças em pecas.py. Rodar da raiz do repo: python3 -I projetos/grupo-participa/elaine/sem-07-2026-12/copy/plano-07/monta_plano.py"""
import importlib.util, json, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)); A = os.path.normpath(R + '/../grupo/antigos')
sys.path.insert(0, A)
spec = importlib.util.spec_from_file_location('pecas', R + '/pecas.py'); pc = importlib.util.module_from_spec(spec); spec.loader.exec_module(pc)
# fotos, logo e fonte: as mesmas do montador da régua (sem rodar o resto dele)
src = open(A + '/monta_regua.py').read(); cab = src[:src.index('LINK =')]
ns = {'__file__': A + '/monta_regua.py'}; exec(compile(cab, 'cab', 'exec'), ns)
tpl = open(A + '/regua-modelo.html').read()
style = tpl[tpl.index('<style>'):tpl.index('</style>') + 8]
js_arte = tpl[tpl.index('function esc(s)'):tpl.index('var box=document')]
js_rev = tpl[tpl.index('/* ---------- revisão compartilhada'):tpl.index('</script>')]
pag = open(R + '/plano-modelo.html').read()
M = pc.P
for k, v in (('%%STYLE%%', style), ('%%JSARTE%%', js_arte), ('%%JSREV%%', js_rev), ('%%CRIT%%', json.dumps(pc.CRIT, ensure_ascii=False)),
             ('%%ETAPAS%%', json.dumps(pc.E, ensure_ascii=False)), ('%%DIAEST%%', json.dumps(pc.DIA, ensure_ascii=False)), ('%%MSGS%%', json.dumps(M, ensure_ascii=False).replace('</', '<\\/')),
             ('%%FOTOS%%', json.dumps(ns['F'])), ('%%SIMB%%', ns['SIMB']), ('%%LOGO%%', ns['LOGO']), ('%%N4%%', ns['N4']), ('%%N7%%', ns['N7'])):
    pag = pag.replace(k, v)
assert '%%' not in pag, re.findall(r'%%\w+%%', pag)
cont = {c: sum(1 for m in M if m['canal'] == c) for c in ('grupo', 'api', 'email')}
open(R + '/plano-07.html', 'w').write(pag); print('ok', len(pag) // 1024, 'KB', cont)
