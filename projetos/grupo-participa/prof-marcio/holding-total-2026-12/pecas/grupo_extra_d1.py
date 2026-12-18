"""tipo: script · atualizado: 2026-12-18
Reforço "já começamos" nos grupos na manhã do Dia 1 (ordem do Marcos 18/12 ~10h15: "de 10 em 10 minutos falando que já começamos").
10 mensagens com GIF (g-d1-on; g-d1-t1 na do tema), HT34 #2 e Turma Método Perfeito, pelo 0541, link próprio por peça (Switchy, -g → Óbvio).
Fatos só da régua (evento_regua.py). Registro: ~/.local/share/ht34/grupo_extra_d1.json
GIFs próprios por peça (v2, 18/12 10h30: "altere um pouco, use do Zoom e fotos"): sala online, palco, notificação, conversa, agenda; gera.js + fonte/evento-gif/extra_d1.json.
Uso: --links | --midia | --previa | --agendar"""
import json, os, sys, time, urllib.request, urllib.error
X = os.path.expanduser('~/.local/share/ht34/'); REG = X + 'grupo_extra_d1.json'
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
CONT_REL, CONT_GID, C0541 = 'JdyS5RoWxQk57twFG9Im', '120363409772085182', 'KQXPt5wwslHavxEWlJJ7'
ALVOS = [('6SO66LlVdd6j00IH2EYT', '120363432737707730', 'HT34 #2'), ('qPm2UwYZiGE75hU5iN48', '120363436862173118', 'Método Perfeito')]
MID = json.load(open(X + 'grupo_evento2.json'))['midia']; OBVIO = 'https://holdingtotal.obv.io/login'
AC = 'Primeiro acesso: e-mail da sua compra e senha *12345678*.'
P = [  # (cod, hora, gif, slug, texto)
 ('g-d1-x01', '10:27', 'g-d1-on', 'ht34-ja-comecamos-g', 'Já começamos! A Imersão Online Holding Total está ao vivo agora, e hoje é o dia da base: o que é uma holding de verdade e quem paga por ela.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x02', '10:39', 'g-d1-x02', 'ht34-estamos-ao-vivo-g', 'Estamos ao vivo! Se você ainda não entrou, ainda dá tempo de acompanhar o primeiro dia.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x03', '10:45', 'g-d1-x03', 'ht34-de-onde-voce-assiste-g', 'Quem já está na sala: escreva no chat de onde você está assistindo. Quem ainda não entrou: a transmissão está acontecendo agora.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x04', '11:06', 'g-d1-x04', 'ht34-quem-paga-por-holding-g', 'Ao vivo agora: os 7 tipos de cliente que pagam por uma holding familiar. Todo mundo que tem pelo menos um imóvel no Brasil é um possível cliente seu.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x05', '11:15', 'g-d1-x05', 'ht34-ainda-da-tempo-g', 'Ainda dá tempo: o primeiro dia da Imersão segue ao vivo agora. Deixe a sua pergunta no chat da transmissão, eu respondo ao vivo.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x06', '11:24', 'g-d1-x06', 'ht34-pegue-daqui-g', 'Já estamos há mais de uma hora ao vivo, e a manhã continua. Entre agora e acompanhe a partir daqui.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x07', '11:33', 'g-d1-x07', 'ht34-entre-na-sala-g', 'Estamos ao vivo agora. Teve dificuldade para entrar? Fale com a minha equipe de suporte: https://hm.nivelouro.com.br/secretaria-g\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x08', '11:42', 'g-d1-x08', 'ht34-duvidas-e-insights-g', 'Separe uma folha com dois lados, "Dúvidas" e "Insights", e entre agora. A manhã do primeiro dia segue ao vivo.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x09', '11:51', 'g-d1-x09', 'ht34-antes-do-almoco-g', 'Ao vivo agora: quem paga por uma holding e como montar do jeito certo. Entre antes da pausa do almoço.\n\n👉 Entre agora: {L}\n' + AC),
 ('g-d1-x10', '12:00', 'g-d1-x10', 'ht34-fim-da-manha-g', 'Últimos minutos da manhã, ao vivo agora. Depois do almoço tem sessão extra de dúvidas e as 3 fases de uma holding.\n\n👉 Entre agora: {L}\n' + AC),
]
def req(m, u, b=None):
    q = urllib.request.Request('https://sendflow.pro/sendapi/' + u, data=json.dumps(b).encode() if b is not None else None, headers=H, method=m)
    try: return json.loads(urllib.request.urlopen(q, timeout=90).read())
    except urllib.error.HTTPError as e:
        t = e.read().decode()[:300]
        if 'api-key-blocked' in t: sys.exit('PAROU: api-key-blocked')
        return {'erro': e.code, 'txt': t}
def sobe(cod):
    M = json.load(open(X + 'extra_d1_midia.json')) if os.path.exists(X + 'extra_d1_midia.json') else {}
    if cod in M: return M[cod]
    d = req('POST', 'media/upload-url', {'fileName': f'ht34_{cod}.mp4', 'contentType': 'video/mp4'}); up = d.get('uploadUrl') or (d.get('data') or {}).get('uploadUrl')
    if not up: sys.exit(f'PAROU upload {cod}: {d}')
    import subprocess
    o = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'artes/gif-evento', cod + '.mp4'), up], capture_output=True, text=True).stdout)
    M[cod] = o['data']['url']; json.dump(M, open(X + 'extra_d1_midia.json', 'w'), indent=1); time.sleep(3); return M[cod]
def msg(p): return {'type': 'videoMessage', 'message': {'video': {'url': MID.get(p[2]) or sobe(p[2])}, 'caption': p[4].replace('{L}', 'https://o.holdingtotal.com.br/' + p[3]) + '\n\nProf. Marcio', 'gifPlayback': True, 'mimetype': 'video/mp4'}}
a = sys.argv[1:]
if '--links' in a:
    SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for p in P:
        b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': p[3], 'url': OBVIO, 'title': f'HT34 grupo · {p[0]}', 'tags': ['holding-total-2026-12', 'evento', 'grupo']}}
        q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
        try: urllib.request.urlopen(q, timeout=60); print('link ok', p[3])
        except urllib.error.HTTPError as e: print('link', p[3], e.code, e.read()[:100])
        time.sleep(0.5)
if '--midia' in a:
    for p in P: print(p[0], sobe(p[2]))
if '--previa' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA v2 · reforço "já começamos" com GIFs novos* (sala online, palco, fotos do Marcio) · 10:39 a 12:00, HT34 #2 e Turma Método Perfeito, pelo 0541.'}}]
    for p in [q for q in P if (len(a) < 2 or q[0] in a)]: ms += [{'type': 'extendedTextMessage', 'message': {'text': f'*18/12 {p[1]}* · {p[0]}'}}, msg(p)]
    for i in range(0, len(ms), 20):
        r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]}, 'data': {'messages': ms[i:i + 20]}}); print('prévia', r.get('id') or r); time.sleep(20)
if '--agendar' in a:
    R = json.load(open(REG)) if os.path.exists(REG) else {}
    for p in P:
        for rel, gid, nome in ALVOS:
            k = p[0] + '|' + nome
            if k in R: continue
            b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [gid]}, 'data': {'messages': [msg(p)]}, 'scheduledTo': f'2026-12-18T{p[1]}:00-03:00'}
            x = req('POST', 'actions/send-messages', b); i = x.get('id')
            if not i: sys.exit(f'PAROU em {k}: {x}')
            R[k] = i; json.dump(R, open(REG, 'w'), indent=1); print(k, i); time.sleep(20)
