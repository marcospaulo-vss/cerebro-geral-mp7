"""Lista Rio 16 mil do Victor Hugo (09/12 16h52, não inscritos: 4.038 MQL + 11.962 não MQL), 3ª noite. Ordem do Marcos Paulo 19h12: um 'ao vivo' e um 'continua ao vivo',
horários em múltiplos de 3 (teste de numerologia). Templates Utilidade n3_aovivo_conv_u1 e n3_segue_conv_u1 (1 botão → live). Lista em ~/.local/share/sem-07/rio16k (fora do git).
Uso (da raiz): python3 -I .../noite3/rio16k.py AOVIVO|SEGUE --status | --teste | --envio"""
import os, sys, json, re, time
D = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read(); PECA_, modo = sys.argv[1], sys.argv[2]; sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; exec(F[:F.index("modo = sys.argv[1]")], ns)
LS = os.path.expanduser('~/.local/share/sem-07/'); W = LS + 'rio16k/'
PECAS = {'AOVIVO': ('sem_07_2026_12_n3_aovivo_conv_u1', 'ao-vivo-n3-rio-ap', 'api-rio-1'), 'SEGUE': ('sem_07_2026_12_n3_segue_conv_u1', 'continua-n3-rio-ap', 'api-rio-2')}
TPL, SLUG, COD = PECAS[PECA_]; IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/sem_07_n3_a043.jpg'
T = {t['name']: t for t in ns['get'](f"{ns['IB']}/whatsapp/2/senders/{ns['FROM']}/templates", ns['H'])['templates']}
st = (T.get(TPL, {}).get('status'), T.get(TPL, {}).get('category')); print(PECA_, TPL, st)
if modo == '--status': sys.exit()
assert st == ('APPROVED', 'UTILITY'), st
def alvo():
    r = json.load(open(W + 'lista.json'))['r'][1:]
    ins = set()
    for f in os.listdir(LS):
        if f.startswith('noite3-api-7') and f.endswith('.lista.json'): ins |= set(json.load(open(LS + f))['a'])
    sai = {ns['norm'](x['telefone']) for x in ns['tabela']('932K3I6K72cv8HFO')}; o, vis = [], set()
    for l in r:
        t = re.sub(r'\D', '', str(l[1] if len(l) > 1 else ''))
        if not re.fullmatch(r'55\d{10,11}', t) or t in vis or t in ins or ns['norm'](t) in sai: continue
        vis.add(t); n = (str(l[0]).strip().split() or [''])[0].title(); o.append((t, n if len(n) > 1 else ''))
    return o
def msg(t, nome, b):
    return {'from': ns['FROM'], 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
            'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [nome or 'tudo bem']}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}}}
if modo == '--teste':
    EX = os.path.expanduser('~/.config/infobip/teste_extra'); extra = [x.strip() for x in open(EX)] if os.path.exists(EX) else []
    print(ns['enviar']([msg(ns['TESTE'], 'Marcos', f'teste-{COD}')] + [msg(x, 'Arthur', f'teste-{COD}') for x in extra if x], f'teste-sem07-{COD}-{int(time.time())}'))
elif modo == '--envio':
    a = alvo(); print('vão receber', len(a), '· custo até R$', round(len(a) * .08, 2)); assert 1000 <= len(a) <= 16100
    with open(f'{W}{COD}.enviado', 'x') as f: f.write(time.strftime('%F %T'))
    m = [msg(t, n, f'sem-07-2026-12-{COD}') for t, n in a] + [msg(ns['TESTE'], 'Marcos', f'sem-07-2026-12-{COD}')]
    json.dump([t for t, _ in a], open(f'{W}{COD}.para.json', 'w'))
    for i in range(0, len(m), 500): ns['enviar'](m[i:i+500], f'sem-07-2026-12-{COD}-{i//500}'); time.sleep(1)
    print(PECA_, 'enviados', len(m), time.strftime('%H:%M:%S'))
