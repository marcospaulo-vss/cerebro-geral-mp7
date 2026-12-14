"""tipo: script · atualizado: 2026-12-14
Fechamento do carrinho do ALP (14/12, a Sessão de Viabilidade fecha às 23h59), régua de urgência para os GRUPOS ANTIGOS #2 e #3 ([JRP] MAIO/26).
Ordem do MP 14/12 ~10h: urgência até 23h50, SEM valores, link em toda mensagem, mais GIF que foto (7 GIFs + 1 com foto).
Copy na voz dele: frases literais das lives (persona.md, seção 6) + descrição da Sessão já aprovada na oferta do Dia 04.
Horários em múltiplo de 3 e fora dos minutos das outras réguas do dia (Elaine 14:57/17:57/20:57, Marcio 18:54/19:57).
Uso: doc (gera o MD) · subir (GIFs no SendFlow do ALP) · teste (prévia no ALP - NOV) · agendar [F1 ...] (só com ordem: teste 5 min antes + envio)."""
import json, os, sys, time, subprocess, urllib.request, urllib.error, datetime as dt
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
ANTIGA, CONTA = '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw'  # [JRP] MAIO/26 · Disparo 1
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']  # #2 #3 · ALP - NOV
LINK = 'https://alimapires.com.br'
GIF = os.path.expanduser('~/Downloads/alp-fechamento-gif/'); LS = os.path.expanduser('~/.local/share/alp/'); MID, REG = LS + 'fech_1412_midia.json', LS + 'fech_1412.json'
HERE = os.path.dirname(os.path.abspath(__file__)); DOC = os.path.join(HERE, '../../copy/grupo/fechamento-1412.md'); IMG = os.path.join(HERE, '../../copy/grupo/imagens/fechamento-1412')
# código: (hora, arquivo do GIF, título, fonte da frase, texto)
P = {
'F1': ('11:54', 'alp_fech_1154', 'Hoje é o último dia', 'oferta do Dia 04 (descrição da Sessão)',
 f"*Hoje é o último dia.* ⏳\n\nA Sessão de Viabilidade com o incentivo do Resolvedor fecha *hoje, às 23h59*. Depois disso, a condição do Seminário não volta.\n\n👉 Veja aqui: {LINK}\n\nNa Sessão, eu olho o seu patrimônio, a sua família e os seus objetivos, e você sai sabendo se a holding é viável para vocês e qual caminho seguir."),
'F2': ('14:54', 'alp_fech_1454', 'O maior inimigo da família', 'live 14 [00:15:46] e live 10 [00:38:36]',
 f"*\"O inventário é hoje o maior inimigo da família brasileira.\"*\n\nEu repeti isso no Seminário porque vejo todo dia: a família resolvendo herança no momento de dor, com os bens travados e o patrimônio indo embora.\n\nNão precisa ser assim. Hoje, até as 23h59, a Sessão de Viabilidade ainda está aberta.\n\n👉 Veja aqui: {LINK}"),
'F3': ('17:54', 'alp_fech_1754', 'Decidir junto', 'live 13 [00:46:59]',
 f"*Essa decisão não se toma sozinho.*\n\nChame agora quem decide com você em casa e olhem juntos. Esse talvez seja um dos maiores atos de amor que você possa praticar em vida.\n\nA Sessão de Viabilidade fecha hoje, às 23h59.\n👉 {LINK}"),
'F4': ('19:54', 'alp_fech_1954', 'Faltam 4 horas', 'live 10 [00:33:20]',
 f"*Faltam 4 horas.* ⏰\n\nQuem não se planeja é engolido pelo sistema. E o cenário que se avizinha, com a reforma tributária e o imposto sobre a herança subindo, não espera ninguém.\n\nHoje, até as 23h59, você ainda dá o primeiro passo com a condição do Seminário.\n👉 {LINK}"),
'F5': ('21:54', 'alp_fech_2154', 'A água no joelho', 'live 24 [00:48:00]',
 f"*Faltam 2 horas.*\n\nA água tá no joelho. Daqui a pouco a água tá no seu pescoço.\n\nEu não quero que a sua família descubra isso no inventário. A Sessão de Viabilidade fecha hoje, às 23h59.\n👉 {LINK}"),
'F6': ('22:54', 'alp_fech_2254', 'Última hora (foto)', 'oferta do Dia 04',
 f"⏰ *Última hora.*\n\nÀ meia-noite, a Sessão de Viabilidade com o incentivo do Resolvedor sai do ar. Se você ficou de decidir hoje, a hora é agora.\n\n👉 {LINK}"),
'F7': ('23:24', 'alp_fech_2324', 'Faltam 30 minutos', 'live 21 [00:49:45]',
 f"*Faltam 30 minutos.*\n\nOu você vai ficar olhando a festa acontecer, ou você vai defender o seu patrimônio.\n\n👉 {LINK}"),
'F8': ('23:45', 'alp_fech_2345', 'Últimos minutos', 'live 07 [00:34:25]',
 f"*Últimos minutos.* Às 23h59 fecha.\n\nVocê pode ir embora, mas o seu legado fica. Decida pela sua família agora.\n\n👉 {LINK}\n\nUm forte abraço, fiquem com Deus."),
}
assert not any('R$' in v[4] or 'aula' in v[4].lower() for v in P.values()), 'valor ou "aula" na copy'
assert all(LINK in v[4] for v in P.values()), 'mensagem sem link'
def sf(path, b):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/' + path, json.dumps(b).encode(), H), timeout=120).read())
    except urllib.error.HTTPError as e:
        t = e.read().decode()[:300]; print('ERRO', e.code, t, flush=True)
        if 'blocked' in t: sys.exit('chave bloqueada: parar')
        return {}
M = json.load(open(MID)) if os.path.exists(MID) else {}; R = json.load(open(REG)) if os.path.exists(REG) else {}
def msg(c, rot=None):
    h, g, tit, fonte, t = P[c]; t = rot + '\n\n' + t if rot else t
    return {'type': 'videoMessage', 'message': {'video': {'url': M[g]}, 'gifPlayback': True, 'caption': t}}
def envia(rel, gids, msgs, quando=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs}, 'options': {'shippingSpeed': 'slow'}}
    if quando: b['scheduledTo'] = quando
    return sf('actions/send-messages', b).get('id')
a = sys.argv[1:]; SO = [x for x in a if x in P] or list(P)
if 'doc' in a:
    os.makedirs(IMG, exist_ok=True); L = ['---', 'tipo: copy', 'projeto: jrp-07-2026-12', 'canal: grupo (antigos #2 e #3)', 'atualizado: 2026-12-14', '---', '',
        '# Fechamento do carrinho · 14/12 · grupos antigos', '',
        'Ordem do Marcos Paulo (14/12, ~10h): régua de urgência para os grupos antigos, avisando que a Sessão de Viabilidade fecha **hoje às 23h59**. Comunicação até 23h50, **sem valores**, link em toda mensagem, mais GIF que foto.', '',
        '- **Grupos:** antigos #2 e #3 (campanha [JRP] MAIO/26), pela conta Disparo 1, envio lento, só mensagem.',
        f'- **Link:** {LINK} (o mesmo da oferta do Dia 04).',
        '- **Teste:** prévia no grupo ALP - NOV e teste 5 min antes de cada envio.',
        '- **Fonte da copy:** frases literais das lives dele (persona.md, seção 6). As transcrições do Seminário de dezembro estão privadas no YouTube; se o Marcos mandar, ajusto com o que ele falou nas noites.',
        '- **Horários:** múltiplo de 3, fora dos minutos das réguas da Elaine e do Marcio.',
        '- **Status:** EM REVISÃO. Nada agendado; agenda com a ordem dele.', '',
        '| Hora | Código | Peça | Arte |', '|---|---|---|---|'] + [f'| {v[0]} | {c} | {v[2]} | {"GIF com foto" if c == "F6" else "GIF"} |' for c, v in P.items()] + ['']
    for c, (h, g, tit, fonte, t) in P.items():
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', GIF + g + '.mp4', '-vf', 'fps=8,scale=360:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse', os.path.join(IMG, g + '.gif')], check=True)
        L += [f'## {c} · {h} · {tit}', '', f'![{c}](imagens/fechamento-1412/{g}.gif)', '', f'Fonte da frase: {fonte}. Arte: `{g}.mp4` (GIF no WhatsApp).', '', '```', t, '```', '']
    open(DOC, 'w').write('\n'.join(L)); print('doc', DOC)
if 'subir' in a:
    os.makedirs(LS, exist_ok=True)
    for c in SO:
        f = P[c][1] + '.mp4'
        if P[c][1] in M: continue
        x = sf('media/upload-url', {'fileName': f, 'contentType': 'video/mp4'}); time.sleep(6)
        M[P[c][1]] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + GIF + f, x['uploadUrl']], capture_output=True, text=True).stdout)['data']['url']
        json.dump(M, open(MID, 'w'), indent=1); print(c, 'subiu', flush=True)
if 'teste' in a:
    cab = {'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · ALP · Fechamento do carrinho 14/12 · grupos antigos #2 e #3 · EM REVISÃO*\nSem valores, link em toda mensagem. Nada agendado ainda.'}}
    print('previa', envia(ANTIGA, TESTE, [cab] + [msg(c, f'[{c} · {P[c][0]} · {P[c][2]}]') for c in SO]))
if 'agendar' in a:
    for c in SO:
        h = P[c][0]; q = dt.datetime.strptime('2026-12-14 ' + h, '%Y-%m-%d %H:%M')
        if c in R or q - dt.datetime.now() < dt.timedelta(minutes=7): print(c, 'já agendado ou perto demais'); continue
        tt = envia(ANTIGA, TESTE, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {c} · sai às {h} nos grupos antigos #2 e #3 —'}}, msg(c)], (q - dt.timedelta(minutes=5)).strftime('%Y-%m-%dT%H:%M:00-03:00')); time.sleep(5)
        e = envia(ANTIGA, ANTIGOS, [msg(c)], q.strftime('%Y-%m-%dT%H:%M:00-03:00')); time.sleep(5)
        R[c] = {'hora': h, 'teste': tt, 'envio': e}; json.dump(R, open(REG, 'w'), indent=1); print(c, R[c], flush=True)
