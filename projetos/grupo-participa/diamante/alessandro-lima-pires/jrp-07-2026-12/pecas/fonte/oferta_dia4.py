"""tipo: script · atualizado: 2026-12-10
Oferta do ALP no Dia 04 (ordem do MP 20h33: "mesmo esquema da Elaine, mas não fala nada de valor"; link de oferta SÓ sai com ordem dele).
Sessão de Viabilidade com o incentivo do Resolvedor, link alimapires.com.br; a condição atual vale até 11/12 10h (print da oferta de 09/12). Nenhum valor na copy.
Peças: P1 pitch (na hora da ordem), P2 +30 min, P3 +1h, P4 23h48. Grupo atual + antigos (Disparo 1). Uso: --teste (só ALP - NOV) | --enviar P1 [P2 ...] (só com ordem)"""
import json, os, sys, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
LINK = 'https://alimapires.com.br'
P = {
 'P1': "*Agora, ao vivo, eu abri a Sessão de Viabilidade com o incentivo do Resolvedor.*\n\nÉ o primeiro passo do plano de ação: o meu time olha o seu patrimônio, a sua família e os seus objetivos, e você sai sabendo se a holding é viável para vocês e qual caminho seguir.\n\n👉 Veja aqui: " + LINK,
 'P2': "*Ficou com dúvida se a Sessão de Viabilidade é para você?*\n\nEla é para quem tem patrimônio e quer saber, antes de gastar com a estrutura, se a holding faz sentido para a família.\n\nA condição do Seminário vale até amanhã, 11/12, às 10h.\n\n👉 Veja aqui: " + LINK,
 'P3': "*Uma decisão sobre o patrimônio não se toma sozinho.*\n\nSe você quer levar essa conversa para casa com um plano na mão, a Sessão de Viabilidade é o primeiro passo.\n\n👉 Veja aqui: " + LINK,
 'P4': "*Antes de dormir, decida pela sua família.*\n\nA condição do Seminário para a Sessão de Viabilidade vale só até amanhã, às 10h.\n\n👉 Veja aqui: " + LINK,
}
LOG = os.path.expanduser('~/.local/share/alp/oferta_dia4.jsonl')
def envia(rel, gids, msgs):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs}, 'options': {'shippingSpeed': 'slow'}}
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=90).read()).get('id')
    except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
t = lambda k: {'type': 'extendedTextMessage', 'message': {'text': P[k]}}
assert not any('R$' in x for x in P.values()), 'valor na copy'
a = sys.argv[1:]
if '--teste' in a:
    cab = '*TESTE · ALP · Dia 04 · oferta SEM VALOR · SEGURADA até ordem do Marcos*\nP1 pitch (na hora da ordem) · P2 +30 min · P3 +1h · P4 23h48'
    print('teste', envia(ANTIGA, TESTE, [{'type': 'extendedTextMessage', 'message': {'text': cab}}] + sum([[{'type': 'extendedTextMessage', 'message': {'text': f'— {k} —'}}, t(k)] for k in P], [])))
if '--enviar' in a:
    feito = open(LOG).read() if os.path.exists(LOG) else ''
    for k in [x for x in a if x in P]:
        for nome, rel, g in (('atual', ATUAL, [GID]), ('antigos', ANTIGA, ANTIGOS)):
            if f'"{k}|{nome}"' in feito: print('já', k, nome); continue
            r = envia(rel, g, [t(k)]); open(LOG, 'a').write(json.dumps({'k': f'{k}|{nome}', 'acao': r, 'quando': time.strftime('%F %T')}) + '\n'); print(k, nome, r, flush=True); time.sleep(4)
