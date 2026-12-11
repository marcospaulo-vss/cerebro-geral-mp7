"""ALP Dia 03 (09/12): 10 em 10 durante a live, pedido do Marcos Paulo 19h40. Só texto (sem tempo para GIF), horários no múltiplo de 3 antes (19:57, 20:18, 20:27, 20:39, 20:48),
entre as peças já agendadas (19:45 e 20:10). Grupo atual + antigos, pela conta Disparo 1. Uso: --teste | --agendar. Log ~/.local/share/alp/dia3_10em10.jsonl"""
import json, os, sys, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
L = lambda h: f'https://www.youtube.com/live/Gkkh_vmFYRo?utm_source=grupo&utm_medium=whatsapp&utm_campaign=jrp-07-2026-12&utm_content=dia3-{h.replace(":", "")}'
P = {
'19:57': "*Estou ao vivo agora no Dia 03.*\nHoje eu junto tudo em um plano de ação: organizar os seus bens, preparar a sucessão e garantir a continuidade do seu negócio.\n\n👉 Entre agora: {L}\n\n💬 Se você está assistindo, escreva PLANO no chat.",
'20:18': "*Uma pergunta para você:* se você faltasse amanhã, a sua família saberia o que fazer com o patrimônio?\n\nÉ isso que eu estou respondendo agora, ao vivo.\n\n👉 {L}",
'20:27': "*Patrimônio sem plano vira problema para quem fica.*\nAgora eu estou mostrando o passo a passo para isso não acontecer com a sua família.\n\n👉 Ainda dá tempo: {L}\n\n💬 Escreva FAMÍLIA no chat.",
'20:39': "*Estamos na parte mais importante do Dia 03.*\nÉ aqui que a estratégia vira ação para o seu patrimônio.\n\n👉 Entre agora: {L}",
'20:48': "*Ainda estou ao vivo.*\nSe você não conseguiu entrar até agora, entre nos minutos finais: é o fechamento do Seminário.\n\n👉 {L}",
}
LOG = os.path.expanduser('~/.local/share/alp/dia3_10em10.jsonl'); os.makedirs(os.path.dirname(LOG), exist_ok=True)
def envia(rel, gids, msgs, q=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs}, 'options': {'shippingSpeed': 'slow'}}
    if q: b['scheduledTo'] = q
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=90).read()).get('id')
    except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
txt = lambda h: {'type': 'extendedTextMessage', 'message': {'text': P[h].replace('{L}', L(h))}}
if '--teste' in sys.argv:
    m = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ALP Dia 03 · 10 em 10 (19:57, 20:18, 20:27, 20:39, 20:48)*'}}] + [txt(h) for h in P]
    print('teste', envia(ANTIGA, TESTE, m))
if '--agendar' in sys.argv:
    for h in P:
        q = f'2026-12-09T{h}:00-03:00'
        for nome, rel, g in (('atual', ATUAL, [GID]), ('antigos', ANTIGA, ANTIGOS)):
            r = envia(rel, g, [txt(h)], q); open(LOG, 'a').write(json.dumps({'h': h, 'grupo': nome, 'acao': r}) + '\n'); print(h, nome, r, flush=True); time.sleep(4)
