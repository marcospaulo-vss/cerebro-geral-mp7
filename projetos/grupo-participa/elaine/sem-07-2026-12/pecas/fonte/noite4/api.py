"""tipo: script · atualizado: 2026-12-10
API do Dia 4 (nova oportunidade), ordem do Marcos Paulo 10/12 10h44. Mesma lista e travas da 3ª noite (noite3/api.py, faltam3/f21.py): inscritos, sem quem já recebeu o código, sem equipe.
A046 11:57 noite_hoje_u2 ({{2}} = "nova") · A047 18:27 noite_1hora_u2 ({{2}} = "nova") · A048/A049 só se o template novo sair em Utilidade.
Botão: link próprio no Switchy (destino: grupo do Seminário até sair o link da transmissão).
Uso (da raiz do repo): python3 -I .../noite4/api.py A046 --contar | --preparar | --teste | --envio"""
import os, sys, time, json
D = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read()
ID, modo = sys.argv[1], sys.argv[2]; sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; exec(F[:F.index("modo = sys.argv[1]")], ns)
G = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/665c1528b8791b2f73bd273547318d4cd5adaf5d/sem_07_n4v2_api_'
API = {'A046': ('11:57', 'api-76', 'sem_07_2026_12_noite_hoje_u2', 'nova-oportunidade-ap', G + 'g068.jpg', ['nova']),
       'A047': ('18:27', 'api-77', 'sem_07_2026_12_noite_1hora_u2', 'daqui-a-pouco-n4-ap', G + 'g073.jpg', ['nova']),
       'A048': ('19:27', 'api-78', 'sem_07_2026_12_noite_hoje_u2', 'comecou-n4-ap', G + 'g076.jpg', ['nova']),  # 18h16: nova_comecou_u1 e noite_aovivo_u3/u4 saíram MARKETING; vai a hoje_u2 (Utilidade, verdadeira às 19h27)
       'A049': ('19:57', 'api-79', 'sem_07_2026_12_noite_ainda_u1', 'ainda-da-tempo-n4-ap', G + 'g077.jpg', ['nova']),  # 19h55 ordem do Marcos: nova_ainda_u1 saiu Marketing; vai a noite_ainda_u1 (Utilidade, {{2}} = nova)
       'A050': ('20:06', 'api-80', 'sem_07_2026_12_nova_cade_u1', 'cade-voce-n4-ap', G + 'g076.jpg', ['nova'])}  # 19h55 ordem do Marcos: cadê você, clone exato do noite_ainda_u1 (só nome e imagem mudam); só sai se aprovar UTILITY
HORA, COD, TPL, SLUG, IMG, EXTRA = API[ID]; TPL = os.environ.get('TPL_' + ID, TPL); LS = os.path.expanduser('~/.local/share/sem-07/'); LISTA = f'{LS}noite4-{COD}.lista.json'
TODOS = {t['name']: t for t in ns['get'](f"{ns['IB']}/whatsapp/2/senders/{ns['FROM']}/templates", ns['H'])['templates']}
assert TPL in TODOS and TODOS[TPL]['status'] == 'APPROVED' and TODOS[TPL]['category'] == 'UTILITY', (TPL, TODOS.get(TPL, {}).get('status'), TODOS.get(TPL, {}).get('category'))
def nomes():
    r = json.loads(ns['subprocess'].run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    o = {}
    for l in r:
        if len(l) > 3 and ns['norm'](l[3]): o.setdefault(ns['norm'](l[3]), (str(l[1]).strip().split() or [''])[0].title())
    return o
def msg(t, nome, b):
    td = {'body': {'placeholders': [nome or 'tudo bem'] + EXTRA}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}
    return {'from': ns['FROM'], 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
            'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': td}}
assert SLUG in ns['links_ver']([SLUG]), 'link do Switchy não existe'
print(ID, COD, TPL, HORA)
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
