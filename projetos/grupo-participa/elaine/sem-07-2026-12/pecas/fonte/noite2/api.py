"""API da 2ª noite (08/12, pecas.API A037–A040). Usa o template novo (n2v_*, 2 botões: YouTube e Resumo) se estiver APROVADO em Utilidade;
senão, o reserva aprovado (noite_*_u2, {{2}} = 2ª, 1 botão para a live). Mesma lista e travas da 1ª noite (noite1/api.py). Lista fica fora do git.
Uso (da raiz do repo): python3 -I .../noite2/api.py A037 --contar | --preparar | --teste | --envio"""
import os, sys, time, json
D = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, D); import pecas as P
F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read()
ID, modo = sys.argv[1], sys.argv[2]; extra_args = sys.argv[3:]; sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; exec(F[:F.index("modo = sys.argv[1]")], ns)
HORA, COD, TNOVO, TRES, SLUG, _ = P.API[ID]; LS = os.path.expanduser('~/.local/share/sem-07/'); LISTA = f'{LS}noite2-{COD}.lista.json'
TODOS = {t['name']: t for t in ns['get'](f"{ns['IB']}/whatsapp/2/senders/{ns['FROM']}/templates", ns['H'])['templates']}
ok = lambda n: n in TODOS and TODOS[n]['status'] == 'APPROVED' and TODOS[n]['category'] == 'UTILITY'
# ordem do Marcos 08/12 20h: resumo só uma vez; a partir do A040 vai o reserva (1 botão, só a live)
NOVO = ok(TNOVO) and '--reserva' not in extra_args and ID not in ('A040',); TPL = TNOVO if NOVO else TRES
assert ok(TPL), (TPL, TODOS.get(TPL, {}).get('status'), TODOS.get(TPL, {}).get('category'))
def nomes():
    r = json.loads(ns['subprocess'].run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    o = {}
    for l in r:
        if len(l) > 3 and ns['norm'](l[3]): o.setdefault(ns['norm'](l[3]), (str(l[1]).strip().split() or [''])[0].title())
    return o
def msg(t, nome, b):
    if NOVO: td = {'body': {'placeholders': [nome or 'tudo bem']}, 'header': {'type': 'IMAGE', 'mediaUrl': P.url(ID)}, 'buttons': [{'type': 'URL', 'parameter': SLUG}, {'type': 'URL', 'parameter': P.central(SLUG)}]}
    else: td = {'body': {'placeholders': [nome or 'tudo bem', '2ª']}, 'header': {'type': 'IMAGE', 'mediaUrl': P.url(ID)}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}
    return {'from': ns['FROM'], 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
            'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': td}}
lv = ns['links_ver']([SLUG, P.central(SLUG)])
assert 'youtube.com/live/' in lv[SLUG]['url'], 'link não vai para a live'
assert 'guardioesdolegado.com.br/central' in lv[P.central(SLUG)]['url'], 'resumo não vai para a central'
print(ID, COD, 'template', TPL, '(novo, 2 botões)' if NOVO else '(reserva, 1 botão)')
if modo == '--contar':
    a, n, s = ns['alvo'](COD); print(f'{ID} {COD} inscritos {n} · vão receber {len(a)} (+1203) · custo até R$ {(len(a)+1)*.08:.2f}')
elif modo == '--preparar':
    a = ns['alvo'](COD)[0]; N = nomes(); json.dump({'t': time.time(), 'a': a, 'n': {x: N.get(x, '') for x in a}}, open(LISTA, 'w')); print(ID, 'lista', len(a))
elif modo == '--teste':
    EX = os.path.expanduser('~/.config/infobip/teste_extra'); extra = [x.strip() for x in open(EX)] if os.path.exists(EX) else []
    print(ID, ns['enviar']([msg(ns['TESTE'], 'Marcos', f"teste-{ns['TAG']}-{COD}")] + [msg(x, 'Arthur', f"teste-{ns['TAG']}-{COD}") for x in extra if x], f"teste-{ns['TAG']}-{COD}-{int(time.time())}"))
elif modo == '--envio':
    assert not os.path.exists(LS + 'PAUSADO'), 'PAUSADO'
    L = json.load(open(LISTA)) if os.path.exists(LISTA) and time.time() - json.load(open(LISTA))['t'] < 1200 else None
    a, N = (L['a'], L['n']) if L else (ns['alvo'](COD)[0], nomes()); assert 1 <= len(a) <= 2500, len(a)
    with open(f"{LS}{ns['TAG']}-{COD}.enviado", 'x') as f: f.write(time.strftime('%F %T'))
    m = [msg(x, N.get(x, ''), f"{ns['TAG']}-{COD}") for x in a + [ns['TESTE']]]
    for i in range(0, len(m), 500): print(ID, ns['enviar'](m[i:i+500], f"{ns['TAG']}-{COD}" + (f'-{i//500}' if i else ''))); time.sleep(1)
    print(ID, 'enviados', len(m), time.strftime('%H:%M:%S'))
