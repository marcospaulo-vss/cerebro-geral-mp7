"""tipo: script · atualizado: 2026-12-09
Régua da oferta do ALP até 23h59 (ordem do MP 21h55, link dele alimapires.com.br): Sessão de Viabilidade com o incentivo do Resolvedor, R$ 780 até 10/12 10h, depois R$ 997,20 (print da oferta).
Sem "acaba hoje": o valor vale até amanhã 10h. Horários múltiplo de 3: 22:27, 22:57, 23:48. Grupo atual + antigos (Disparo 1). Uso: --teste | --agendar"""
import json, os, sys, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
LINK = 'https://alimapires.com.br'
P = {
 '22:27': "*A Sessão de Viabilidade com o incentivo do Resolvedor está aberta.*\n\nÉ o primeiro passo do plano de ação que eu mostrei no Seminário: o meu time olha o seu patrimônio, a sua família e os seus objetivos, e você sai sabendo se a holding é viável para vocês e qual caminho seguir.\n\n*Até amanhã, 10/12, às 10h, ela sai por R$ 780.* Depois disso, o valor sobe.\n\n👉 Garanta a sua aqui: " + LINK,
 '22:57': "*Ficou com dúvida se a Sessão de Viabilidade é para você?*\n\nEla é para quem tem patrimônio e quer saber, antes de gastar com a estrutura, se a holding faz sentido para a família.\n\nO valor de *R$ 780* vale até amanhã, 10/12, às 10h. Depois disso, ele sobe para R$ 997,20.\n\n👉 Garanta a sua aqui: " + LINK,
 '23:48': "*Antes de dormir, decida pela sua família.*\n\nA Sessão de Viabilidade com o incentivo do Resolvedor sai por *R$ 780* só até amanhã, às 10h.\n\n👉 Garanta a sua aqui: " + LINK,
}
LOG = os.path.expanduser('~/.local/share/alp/oferta_noite_dia3.jsonl')
def envia(rel, gids, msgs, q=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs}, 'options': {'shippingSpeed': 'slow'}}
    if q: b['scheduledTo'] = q
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=90).read()).get('id')
    except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
t = lambda h: {'type': 'extendedTextMessage', 'message': {'text': P[h]}}
if '--teste' in sys.argv: print('teste', envia(ANTIGA, TESTE, [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ALP · oferta até 23h59 (22h27, 22h57, 23h48)*'}}] + [t(h) for h in P]))
if '--agendar' in sys.argv:
    feito = open(LOG).read() if os.path.exists(LOG) else ''
    for h in P:
        for nome, rel, g in (('atual', ATUAL, [GID]), ('antigos', ANTIGA, ANTIGOS)):
            if f'"{h}|{nome}"' in feito: print('já', h, nome); continue
            r = envia(rel, g, [t(h)], f'2026-12-09T{h}:00-03:00'); open(LOG, 'a').write(json.dumps({'k': f'{h}|{nome}', 'acao': r}) + '\n'); print(h, nome, r, flush=True); time.sleep(4)
