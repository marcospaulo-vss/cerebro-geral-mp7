"""Envio da API do aquecimento do PB (26/10, Live 1) pelo 2976, um bulkId por público.
no-grupo: pb_2026_11_aq_live (botão = live) · fora-mql e fora-geral: pb_2026_11_aq_agenda (botão = grupo de cada um).
Listas: infobip_<publico>.csv do segmenta-aquecimento.py (já sem quem pediu para sair).
Uso: python3 -I envia-aquecimento.py <pasta> <remetente> --seco | --teste <numero> | --envio [publico ...]"""
import csv, json, os, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
pasta, FROM, modo, *resto = sys.argv[1:]
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
TEMA = 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
CFG = {
 'no-grupo': ('pb_2026_11_aq_live', GIST + 'pb_aq_live1_hoje.jpg', lambda n: [n, 'hoje, segunda, 26/10', TEMA]),
 'fora-mql': ('pb_2026_11_aq_agenda', GIST + 'pb_aq_agenda_escura_live1.jpg', lambda n: [n]),
 'fora-geral': ('pb_2026_11_aq_agenda', GIST + 'pb_aq_agenda_escura_live1.jpg', lambda n: [n]),
}

def msg(pub, tel, nome, botao, bulk):
    tpl, img, ph = CFG[pub]
    return {'from': FROM, 'to': tel, 'callbackData': bulk, 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': ph(nome)}, 'header': {'type': 'IMAGE', 'mediaUrl': img},
        'buttons': [{'type': 'URL', 'parameter': botao}, {'type': 'QUICK_REPLY', 'parameter': 'SAIR'}]}}}

def enviar(msgs, bulk):
    ok, rej = 0, {}
    for i in range(0, len(msgs), 500):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 500]}).encode(),
                                     method='POST', headers={**H, 'Content-Type': 'application/json'})
        try: d = json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e: print('ERRO lote', i // 500 + 1, e.code, e.read()[:400]); break
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(f'{bulk}: {ok} aceitos, rejeitados {rej}', flush=True)
    return ok, rej

publicos = [p for p in CFG if not (modo == '--envio' and resto) or p in resto]
lista = {p: list(csv.DictReader(open(f'{pasta}/infobip_{p}.csv', encoding='utf-8'))) for p in publicos}
if modo == '--seco':
    for p, xs in lista.items(): print(p, CFG[p][0], len(xs), 'botão', xs[0]['botao'], f'~R$ {len(xs) * 0.07:.2f}')
    print('total', sum(map(len, lista.values())), f'~R$ {sum(map(len, lista.values())) * 0.07:.2f}')
elif modo == '--teste':
    for p, xs in lista.items(): enviar([msg(p, resto[0], 'Marcos', xs[0]['botao'], 'teste-pb-aq-2610-' + p)], 'teste-pb-aq-2610-' + p)
elif modo == '--envio':
    res = {}
    for p, xs in lista.items():
        bulk = 'pb-2026-11-aq-2610-' + p
        res[p] = enviar([msg(p, x['telefone'], x['nome'], x['botao'], bulk) for x in xs], bulk)
    json.dump(res, open(f'{pasta}/resultado_envio.json', 'w'))
