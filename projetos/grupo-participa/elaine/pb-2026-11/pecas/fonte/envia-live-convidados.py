"""API do dia de live do PB (Lives 2 a 4) pelo 2976, com os nomes de quem está na live (orientação da Ana Vieira, 28/10).
hoje e 1hora: no grupo → live_hoje / live_1hora (botão = live) · fora VIP e fora GERAL → live_grupo_hoje / live_grupo_1hora (botão = grupo do público).
aovivo: todos → live_aovivo (botão = live). Um bulkId por público. Arte: pb_aq_live<n>_<momento>_conv2.jpg no gist.
Listas: infobip_<publico>.csv do segmenta-aquecimento.py (fora do git); na hora tira de novo quem pediu para sair. O 1203 vai junto no envio.
Uso: python3 -I envia-live-convidados.py <pasta> <live> <hoje|1hora|aovivo> --teste [no-grupo|fora-mql|fora-geral] | --contar | --envio"""
import csv, json, os, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
pasta, live, peca, modo, *resto = sys.argv[1:]
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
LIVES = {'2': ('quarta, 28/10', 'c_mM1GfBEcg', 'Deyse Engel Brandt, Anthony Sodré e Renan Martins', 'Como falar de herança com a família sem virar briga?')}
DIA, VIDEO, NOMES, TEMA = LIVES[live]
GRUPO = {'fora-mql': 'patrimonio-brasil', 'fora-geral': 'leLpKuo5JJnax63biG07'}
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
img = GIST + f'pb_aq_live{live}_{peca}_conv2.jpg'

def conf(pub, nome):
    """template, variáveis do corpo e fim do link do botão para cada público"""
    if peca == 'aovivo': return 'pb_2026_11_live_aovivo', [nome, NOMES, TEMA], VIDEO
    if pub == 'no-grupo':
        return (('pb_2026_11_live_hoje', [nome, DIA, NOMES, TEMA]) if peca == 'hoje' else ('pb_2026_11_live_1hora', [nome, NOMES, TEMA])) + (VIDEO,)
    return (('pb_2026_11_live_grupo_hoje', [nome, DIA, NOMES]) if peca == 'hoje' else ('pb_2026_11_live_grupo_1hora', [nome, NOMES])) + (GRUPO[pub],)

def msg(pub, tel, nome, b):
    tpl, ph, botao = conf(pub, nome or 'tudo bem')
    return {'from': FROM, 'to': tel, 'callbackData': b, 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': ph}, 'header': {'type': 'IMAGE', 'mediaUrl': img},
        'buttons': [{'type': 'URL', 'parameter': botao}, {'type': 'QUICK_REPLY', 'parameter': 'SAIR'}]}}}

def aprovados():
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H)
    return {t['name'] for t in json.load(urllib.request.urlopen(req, timeout=60)).get('templates', []) if t['status'] == 'APPROVED' and t['category'] == 'UTILITY'}

def enviar(msgs, b):
    ok, rej = 0, {}
    for i in range(0, len(msgs), 500):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': b, 'messages': msgs[i:i + 500]}).encode(),
                                     method='POST', headers={**H, 'Content-Type': 'application/json'})
        try: d = json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e: print('ERRO lote', i // 500 + 1, e.code, e.read()[:400]); break
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{b}: {ok} aceitos, rejeitados {rej}', flush=True)
    return ok, rej

def sairam():
    nk = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); s, cur = set(), None
    while True:
        u = 'https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else '')
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'X-N8N-API-KEY': nk})))
        s |= {''.join(c for c in str(r.get('telefone') or '') if c.isdigit()) for r in d['data']}; cur = d.get('nextCursor')
        if not cur: return s

PUBS = ('no-grupo', 'fora-mql', 'fora-geral')
precisa = {conf(p, 'x')[0] for p in PUBS}
falta = precisa - aprovados()
if falta and modo != '--contar': raise SystemExit(f'template ainda não aprovado como Utilidade: {sorted(falta)}')
if modo == '--teste':
    for p in (resto or PUBS):
        b = f'teste-pb-2026-11-live{live}-{peca}-{p}'; enviar([msg(p, TESTE, 'Marcos', b)], b)
else:
    fora, vistos, lotes = sairam(), set(), {}
    for p in PUBS:
        for x in csv.DictReader(open(f'{pasta}/infobip_{p}.csv', encoding='utf-8')):
            if x['telefone'] not in fora and x['telefone'] not in vistos:
                vistos.add(x['telefone']); lotes.setdefault(p, []).append(x)
    total = sum(len(v) for v in lotes.values())
    print(time.strftime('%H:%M:%S'), {p: len(v) for p, v in lotes.items()}, 'total', total, f'~R$ {total * 0.07:.2f}', flush=True)
    if modo == '--envio':
        res = {}
        for p, v in lotes.items():
            b = f'pb-2026-11-live{live}-{peca}-{p}'
            ms = [msg(p, x['telefone'], x['nome'], b) for x in v] + ([msg(p, TESTE, 'Marcos', b)] if p == 'no-grupo' else [])
            res[p] = enviar(ms, b)
        json.dump(res, open(f'{pasta}/resultado_live{live}_{peca}.json', 'w'))
