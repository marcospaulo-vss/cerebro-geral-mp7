"""API da 1ª noite (pecas.API): templates aprovados em Utilidade (cabeçalho imagem, {{1}} nome, {{2}} 1ª, botão → slug próprio da peça, destino a live).
Mesma lista e travas do live1/hoje_api.py (inscritos sem Sair, sem equipe, sem repetir o código). Lista preparada fica fora do git (tem telefone).
Uso (da raiz do repo): python3 -I .../noite1/api.py A032 --contar | --preparar | --teste | --envio"""
import os, sys, time, json
D = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, D); import pecas as P
F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read()
ID, modo = sys.argv[1], sys.argv[2]; sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; exec(F[:F.index("modo = sys.argv[1]")], ns)
HORA, COD, TPL, SLUG, _ = P.API[ID]; IMG = P.img(ID); LS = os.path.expanduser('~/.local/share/sem-07/'); LISTA = f'{LS}noite1-{COD}.lista.json'
def nomes():
    r = json.loads(ns['subprocess'].run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    o = {}
    for l in r:
        if len(l) > 3 and ns['norm'](l[3]): o.setdefault(ns['norm'](l[3]), (str(l[1]).strip().split() or [''])[0].title())
    return o
def msg(t, nome, b):
    return {'from': ns['FROM'], 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
            'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [nome or 'tudo bem', '1ª']}, 'header': {'type': 'IMAGE', 'mediaUrl': P.url(ID)}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}}}
T = {t['name']: t for t in ns['get'](f"{ns['IB']}/whatsapp/2/senders/{ns['FROM']}/templates", ns['H'])['templates']}.get(TPL)
assert T and T['status'] == 'APPROVED' and T['category'] == 'UTILITY', T and (T['status'], T['category'])
assert 'youtube.com/live/' in ns['links_ver']([SLUG])[SLUG]['url'], 'link não vai para a live'
if modo == '--contar':
    a, n, s = ns['alvo'](COD); print(f'{ID} {COD} inscritos {n} · vão receber {len(a)} (+1203) · custo até R$ {(len(a)+1)*.08:.2f}')
elif modo == '--preparar':
    a = ns['alvo'](COD)[0]; N = nomes(); json.dump({'t': time.time(), 'a': a, 'n': {x: N.get(x, '') for x in a}}, open(LISTA, 'w')); print(ID, 'lista', len(a))
elif modo == '--teste':
    # 07/12 (Marcos): o teste vai também para os números de ~/.config/infobip/teste_extra (Arthur Galvão); número fora do repo
    EX = os.path.expanduser('~/.config/infobip/teste_extra'); extra = [x.strip() for x in open(EX)] if os.path.exists(EX) else []
    print(ID, ns['enviar']([msg(ns['TESTE'], 'Marcos', f"teste-{ns['TAG']}-{COD}")] + [msg(x, 'Arthur', f"teste-{ns['TAG']}-{COD}") for x in extra if x], f"teste-{ns['TAG']}-{COD}-{int(time.time())}"))
    if '--so-extra' in sys.argv[2:]: pass
elif modo == '--envio':
    assert not os.path.exists(LS + 'PAUSADO'), 'PAUSADO'
    L = json.load(open(LISTA)) if os.path.exists(LISTA) and time.time() - json.load(open(LISTA))['t'] < 1200 else None
    a, N = (L['a'], L['n']) if L else (ns['alvo'](COD)[0], nomes()); assert 1 <= len(a) <= 2500, len(a)
    with open(f"{LS}{ns['TAG']}-{COD}.enviado", 'x') as f: f.write(time.strftime('%F %T'))
    m = [msg(x, N.get(x, ''), f"{ns['TAG']}-{COD}") for x in a + [ns['TESTE']]]
    for i in range(0, len(m), 500): print(ID, ns['enviar'](m[i:i+500], f"{ns['TAG']}-{COD}" + (f'-{i//500}' if i else ''))); time.sleep(1)
    print(ID, 'enviados', len(m), time.strftime('%H:%M:%S'))
