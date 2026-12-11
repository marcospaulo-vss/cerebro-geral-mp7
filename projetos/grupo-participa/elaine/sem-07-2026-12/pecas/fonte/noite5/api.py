"""tipo: script · atualizado: 2026-12-11
API do Dia 5 (encontro no Zoom 17h), pedido do Marcos 11/12 10h4x. Base: noite4/api.py (Dia 4, nova oportunidade). Mesma lista e travas da 3ª noite (noite3/api.py, faltam3/f21.py): inscritos, sem quem já recebeu o código, sem equipe.
A046 11:57 noite_hoje_u2 ({{2}} = "nova") · A047 18:27 noite_1hora_u2 ({{2}} = "nova") · A048/A049 só se o template novo sair em Utilidade.
Botão: link próprio no Switchy (destino: grupo do Seminário até sair o link da transmissão).
Uso (da raiz do repo): python3 -I .../noite5/api.py A051 --contar | --preparar | --teste | --envio"""
import os, sys, time, json
D = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read()
ID, modo = sys.argv[1], sys.argv[2]; sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; exec(F[:F.index("modo = sys.argv[1]")], ns)
IMG = {k: M for k, M in {"sem_07_n5_z01.jpg": "https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/17fceb99-1247-48bf-8ed8-11f32dd494be/sem_07_n5_z01.jpg", "sem_07_n5_z02.jpg": "https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/e247ff53-ab48-4014-a6ab-fc29b3d5a997/sem_07_n5_z02.jpg", "sem_07_n5_z03.jpg": "https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/991d35f7-f30d-4f83-9348-824c3314d6ea/sem_07_n5_z03.jpg", "sem_07_n5_z04.jpg": "https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/2b1611d7-adaa-4e8a-9734-a1284e5edeef/sem_07_n5_z04.jpg", "sem_07_n5_z05.jpg": "https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/857e4fd9-ae72-4528-97d2-5fa1ea6af465/sem_07_n5_z05.jpg", "sem_07_n5_z06.jpg": "https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/8266d267-deff-43be-9ff8-92a70f4a77f6/sem_07_n5_z06.jpg", "sem_07_n5_z01b.jpg": "https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/119d83b0-911b-465f-829d-4e37dd057099/sem_07_n5_z01b.jpg"}.items()}
API = {'A051': ('11:57', 'api-81', 'sem_07_2026_12_zoom_hoje', 'zoom-hoje-ap', IMG['sem_07_n5_z01b.jpg'], []),
       'A052': ('16:27', 'api-82', 'sem_07_2026_12_zoom_pouco', 'zoom-daqui-a-pouco-ap', IMG['sem_07_n5_z04.jpg'], []),
       'A053': ('16:57', 'api-83', 'sem_07_2026_12_zoom_comecou', 'zoom-sala-aberta-ap', IMG['sem_07_n5_z05.jpg'], [])}
HORA, COD, BASE, SLUG, IMG, EXTRA = API[ID]; LS = os.path.expanduser('~/.local/share/sem-07/'); LISTA = f'{LS}noite5-{COD}.lista.json'
TODOS = {t['name']: t for t in ns['get'](f"{ns['IB']}/whatsapp/2/senders/{ns['FROM']}/templates", ns['H'])['templates']}
ok = lambda n: TODOS.get(n, {}).get('status') == 'APPROVED' and TODOS.get(n, {}).get('category') == 'UTILITY'
TPL = BASE + '_u1i' if ok(BASE + '_u1i') else BASE + '_u1t'  # com imagem se passou em Utilidade; senão só texto
assert TPL in TODOS and TODOS[TPL]['status'] == 'APPROVED' and TODOS[TPL]['category'] == 'UTILITY', (TPL, TODOS.get(TPL, {}).get('status'), TODOS.get(TPL, {}).get('category'))
def nomes():
    r = json.loads(ns['subprocess'].run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    o = {}
    for l in r:
        if len(l) > 3 and ns['norm'](l[3]): o.setdefault(ns['norm'](l[3]), (str(l[1]).strip().split() or [''])[0].title())
    return o
def msg(t, nome, b):
    td = {'body': {'placeholders': [nome or 'tudo bem'] + EXTRA}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}
    if TPL.endswith('_u1i'): td['header'] = {'type': 'IMAGE', 'mediaUrl': IMG}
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
