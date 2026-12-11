"""ALP Dia 04 (10/12, nova oportunidade, live zeXFvt-JsGM): 10 em 10 durante a live, pedido do Marcos Paulo 18h05 ("organiza até o de 10 em 10"). Só texto, no padrão aprovado do Dia 03,
entre as peças já agendadas (19:27, 19:42, 20:09): 19:51, 20:00, 20:18, 20:27, 20:39, 20:48. Grupo atual + antigos, pela conta Disparo 1. Uso: --teste | --agendar. Log ~/.local/share/alp/dia4_10em10.jsonl"""
import json, os, sys, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
L = lambda h: f'https://www.youtube.com/watch?v=zeXFvt-JsGM&utm_source=grupo&utm_medium=whatsapp&utm_campaign=jrp-07-2026-12&utm_content=dia4-{h.replace(":", "")}'
P = {
'19:51': "*Estou ao vivo agora, na sua nova oportunidade.*\nSe você perdeu algum dia do Seminário, é agora que você pega o que ficou para trás.\n\n👉 Entre agora: {L}\n\n💬 Se você está assistindo, escreva CHEGUEI no chat.",
'20:00': "*Uma pergunta para você:* se você faltasse amanhã, a sua família saberia o que fazer com o patrimônio?\n\nÉ isso que eu estou respondendo agora, ao vivo.\n\n👉 {L}",
'20:18': "*Patrimônio sem plano vira problema para quem fica.*\nAgora eu estou mostrando o passo a passo para isso não acontecer com a sua família.\n\n👉 Ainda dá tempo: {L}\n\n💬 Escreva FAMÍLIA no chat.",
'20:27': "*Chame quem decide com você.*\nSe o seu cônjuge ou os seus filhos não viram, coloque a transmissão para eles agora.\n\n👉 {L}",
'20:39': "*Estamos na parte mais importante de hoje.*\nÉ aqui que a estratégia vira ação para o seu patrimônio.\n\n👉 Entre agora: {L}",
'20:48': "*Ainda estou ao vivo.*\nSe você não conseguiu entrar até agora, entre nos minutos finais.\n\n👉 {L}",
}
LOG = os.path.expanduser('~/.local/share/alp/dia4_10em10.jsonl'); os.makedirs(os.path.dirname(LOG), exist_ok=True)
def envia(rel, gids, msgs, q=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs}, 'options': {'shippingSpeed': 'slow'}}
    if q: b['scheduledTo'] = q
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=90).read()).get('id')
    except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
txt = lambda h: {'type': 'extendedTextMessage', 'message': {'text': P[h].replace('{L}', L(h))}}
if '--teste' in sys.argv:
    m = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ALP Dia 04 · 10 em 10 (19:51, 20:00, 20:18, 20:27, 20:39, 20:48), atual e antigos*'}}] + [txt(h) for h in P]
    print('teste', envia(ANTIGA, TESTE, m))
if '--agendar' in sys.argv:
    for h in P:
        q = f'2026-12-10T{h}:00-03:00'
        for nome, rel, g in (('atual', ATUAL, [GID]), ('antigos', ANTIGA, ANTIGOS)):
            r = envia(rel, g, [txt(h)], q); open(LOG, 'a').write(json.dumps({'h': h, 'grupo': nome, 'acao': r}) + '\n'); print(h, nome, r, flush=True); time.sleep(4)
