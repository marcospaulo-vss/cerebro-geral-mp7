"""tipo: script · atualizado: 2026-12-16
Grupo dos compradores do HT34 depois da suspensão do #1 (16/12): fecha o #2 (só admins falam), põe o link do check-in
no Óbvio e o passo a passo na descrição e manda o vídeo do check-in (VSL obrigado HT34, voz do Marcio, 1min58) com o link.
Ordem do Marcos Paulo 16/12 ~11h25: "fecha o grupo 2 com outro número; o vídeo precisa ser enviado no grupo para a pessoa
fazer o check-in; agende mensagens com o vídeo junto com o link do Óbvio; link do Óbvio e passo a passo na descrição".
Tudo pelo 0541 (admin real do #2; 1410, 1223 banidos e 5975 desconectado). Teste no Contingência pelo 0541 antes.
Uso: --subir | --teste | --fechar | --descricao | --agora | --agendar      Registro: ~/.local/share/ht34/grupo_video_checkin.json"""
import json, os, subprocess, sys, time, urllib.request, urllib.error
X = os.path.expanduser('~/.local/share/ht34/')
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
REL, C0541 = '6SO66LlVdd6j00IH2EYT', 'KQXPt5wwslHavxEWlJJ7'
C6536 = 'EH5lssFywI1uCDVvS30o'   # 16/12 12h15: envios no grupo do Marcio pelo 6536 (número do Marcio; regra numeros-por-especialista). 0541 é da Elaine
GRUPOS = ['120363432737707730']   # só o #2 (17 pessoas): no #4 o 0541 não é admin (fechar/descrição/vídeo deram forbidden às 11h56 com os dois)
CONT_REL, CONT_GID = 'JdyS5RoWxQk57twFG9Im', '120363409772085182'
VIDEO = 'https://drive.usercontent.google.com/download?id=1zNKHz0--foXMASwOqu2qkK3u8JxkLh08&export=download'  # 720p, 6,6 MB
L = 'https://o.holdingtotal.com.br/ht34-check-in-agora-g'; LS = 'https://o.holdingtotal.com.br/ht34-chame-seu-socio-g'
LSD = 'https://o.holdingtotal.com.br/ht34-chame-seu-socio-d'; EQ = 'https://hm.nivelouro.com.br/contato01'
PASSOS = ('1. Toque no link acima.\n2. Entre com o e-mail da sua compra.\n3. No primeiro acesso, a senha é *12345678*.\n'
          '4. Crie a sua senha e aceite o acordo de participante.')
DESCRICAO = ('Imersão Online Holding Total · Prof. Marcio · começa dia 18/12, às 10h.\n\n'   # 16/12: nunca "grupo oficial dos compradores" (ordem dele)
             'CHECK-IN OBRIGATÓRIO: sem o check-in, você não entra na sala ao vivo.\n'
             f'Faça agora: {L}\n\n' + PASSOS.replace('*', '') + '\n\n'
             f'SEU SÓCIO VAI COM VOCÊ, sem pagar nada a mais. Faça a matrícula dele: {LSD}\n\n'
             f'Travou em algum passo? Fale com a equipe: {EQ}')
def texto(abre, quando):
    return (f'{abre} *Assista a este vídeo de 2 minutos* e faça o seu check-in agora: {L}\n\n'
            f'Sem o check-in, você não entra na sala ao vivo {quando}.\n\n{PASSOS}\n\n'
            f'Travou em algum passo? Fale com a equipe: {EQ}\n\nProf. Marcio')
AGORA = ('ht34-vck-00', texto('Meus amigos, sejam bem-vindos ao grupo da Imersão.', 'no dia 18, às 10h'))
PECAS = {   # horário no múltiplo de 3, longe das rodadas da API (19h57, 9h57, 15h57)
 'ht34-vck-01': ('2026-12-16', '19:27', texto('Meus amigos, faltam 2 dias para a Imersão.', 'no dia 18, às 10h')),
 'ht34-vck-02': ('2026-12-17', '11:27', texto('Meus amigos, a Imersão começa amanhã.', 'amanhã, às 10h')),
 'ht34-vck-03': ('2026-12-17', '20:27', texto('Meus amigos, *amanhã, às 10h*, começa a Imersão.', 'amanhã')),
 'ht34-vck-04': ('2026-12-18', '08:27', texto('Meus amigos, *é hoje, às 10h*.', 'hoje')),
}
# 16/12 12h, pedido dele: "mensagens avisando com imagem: chame seu sócio, com o link do sócio" (artes/ht34_rec_socio.jpg, fonte/rec/gera.py)
SOCIO = ('Meus amigos, *a sua inscrição vale para 2*: chame o seu sócio para a Imersão, sem pagar nada a mais. Faça a matrícula dele agora: '
         f'{LS}\n\nÉ só preencher os dados do seu sócio e ele recebe o acesso para estar com você ao vivo, a partir do dia 18, às 10h.\n\n'
         f'Travou? Fale com a equipe: {EQ}\n\nProf. Marcio')
SOCIO_PECAS = {'ht34-soc-00': None, 'ht34-soc-01': ('2026-12-16', '17:27'), 'ht34-soc-02': ('2026-12-17', '15:27')}
for c, t in [AGORA] + [(c, p[2]) for c, p in PECAS.items()]: assert 'aula' not in t.lower() and L in t.split('\n\n')[0], c
REG = X + 'grupo_video_checkin.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
def req(m, u, b=None):
    for _ in range(4):
        q = urllib.request.Request('https://sendflow.pro/sendapi/' + u, data=json.dumps(b).encode() if b is not None else None, headers=H, method=m)
        try: r = json.loads(urllib.request.urlopen(q, timeout=90).read())
        except urllib.error.HTTPError as e:
            t = e.read().decode()
            try: r = json.loads(t)
            except Exception: return {'erro': e.code, 'msg': t[:300]}
        if r.get('code') != 'rate-limit-exceeded': return r
        print('limite do SendFlow, esperando', r.get('retryAfterMs'), 'ms', flush=True); time.sleep(min(90, (r.get('retryAfterMs') or 30000) / 1000 + 3))
    return r
def subir():
    if R.get('video'): return
    f = X + 'video_checkin_720.mp4'
    if not os.path.exists(f): subprocess.run(['curl', '-sL', '-o', f, VIDEO], check=True)
    d = req('POST', 'media/upload-url', {'fileName': 'ht34_video_checkin.mp4', 'contentType': 'video/mp4'})
    up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
    R['video'] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + f, up],
                                           capture_output=True, text=True).stdout)['data']['url']
    salva(); print('vídeo', R['video'])
# 16/12 12h2x, ordem dele: sócio em GIF sem foto do Marcio (logo do HT com fade in/out e 'Convide o seu sócio'), fonte/ativ-gif/gera.js socio
def gif_socio(t): return {'type': 'videoMessage', 'message': {'video': {'url': R['socio_gif']}, 'gifPlayback': True, 'caption': t}}
def img(t): return {'type': 'imageMessage', 'message': {'image': {'url': R['socio_img']}, 'caption': t}}
def msg(t): return {'type': 'videoMessage', 'message': {'video': {'url': R['video']}, 'caption': t}}
def envia(ids, rel, t, quando=None, mencao=True, m=None, conta=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [conta or C6536], 'to': {'type': 'groups', 'ids': ids}, 'data': {'messages': [m or msg(t)]}}
    if mencao: b['options'] = {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}
    if quando: b['scheduledTo'] = quando
    return req('POST', 'actions/send-messages', b)
if __name__ == '__main__':
    a = sys.argv
    # 17/12 11h55: 6536 desconectado desde 16/12 ~12h (nada dele saiu). Ordem do Marcos: usar o 0541 (foto trocada para o evento).
    # 11:27 de hoje (vck-02) vai às 12:03; 15:27 (sócio), 20:27 e 18/12 08:27 refeitos pelo 0541.
    REF = {'ht34-vck-02b': ('2026-12-17', '12:03', None), 'ht34-soc-02b': ('2026-12-17', '15:27', 'socio'),
           'ht34-vck-03b': ('2026-12-17', '20:27', 'ht34-vck-03'), 'ht34-vck-04b': ('2026-12-18', '08:27', 'ht34-vck-04')}
    def peca(c, o):
        if o == 'socio': return gif_socio(SOCIO)
        return msg(PECAS[o or 'ht34-vck-02'][2])
    if '--teste-0541' in a:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · HT34 · GRUPO #2 · refeitos pelo 0541 (6536 desconectado)*\nVídeo do check-in hoje 12:03 (no lugar das 11:27), GIF do sócio 15:27, vídeo 20:27 e 18/12 08:27.'}}] + [peca(c, o) for c, (_, _, o) in REF.items()]
        r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]}, 'data': {'messages': ms}})
        R.setdefault('testes', []).append(r); salva(); print('teste 0541', r)
    if '--refazer-0541' in a:
        for c, (d, h, o) in REF.items():
            if c in R.setdefault('acoes', {}): continue
            r = envia(GRUPOS, REL, None, f'{d}T{h}:00-03:00', m=peca(c, o), conta=C0541); R['acoes'][c] = r.get('id') or r; salva(); print(c, d, h, r); time.sleep(8)
    if '--subir' in a: subir()
    if '--subir-socio' in a and not R.get('socio_img'):
        d = req('POST', 'media/upload-url', {'fileName': 'ht34_rec_socio.jpg', 'contentType': 'image/jpeg'}); up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        R['socio_img'] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary',
                                    '@' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'artes', 'ht34_rec_socio.jpg'), up], capture_output=True, text=True).stdout)['data']['url']; salva(); print('imagem', R['socio_img'])
    if '--teste-socio' in a:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · HT34 · GRUPO DOS COMPRADORES #2 · CHAME SEU SÓCIO + DESCRIÇÃO NOVA*\nPelo 0541, menção a todos (sem os admins). Agora, 16/12 17:27 e 17/12 15:27.\n\nDESCRIÇÃO NOVA:\n' + DESCRICAO}}, img(SOCIO)]
        r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]}, 'data': {'messages': ms}})
        R.setdefault('testes', []).append(r); salva(); print('teste sócio', r)
    if '--subir-socio-gif' in a and not R.get('socio_gif'):
        d = req('POST', 'media/upload-url', {'fileName': 'ht34_socio_gif.mp4', 'contentType': 'video/mp4'}); up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        R['socio_gif'] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary',
                                    '@' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'artes', 'gif-ativ', 'socio.mp4'), up], capture_output=True, text=True).stdout)['data']['url']; salva(); print('gif', R['socio_gif'])
    if '--teste-socio-gif' in a:
        r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]},
                'data': {'messages': [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · HT34 · GRUPO #2 · CONVIDE O SEU SÓCIO (GIF, sem foto)*\n16/12 17:27 e 17/12 15:27, pelo 0541.'}}, gif_socio(SOCIO)]}})
        R.setdefault('testes', []).append(r); salva(); print('teste gif', r)
    if '--socio-gif' in a:
        for c, q in {'ht34-soc-01g': ('2026-12-16', '17:27'), 'ht34-soc-02g': ('2026-12-17', '15:27')}.items():
            if c in R.setdefault('acoes', {}): continue
            r = envia(GRUPOS, REL, None, f'{q[0]}T{q[1]}:00-03:00', m=gif_socio(SOCIO)); R['acoes'][c] = r.get('id') or r; salva(); print(c, q, r); time.sleep(8)
    if '--teste-6536' in a:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · HT34 · GRUPO #2 · agora pelo 6536 (número do Prof. Marcio)*\nVídeo do check-in: 16/12 19:27, 17/12 11:27 e 20:27, 18/12 08:27. GIF do sócio: 16/12 17:27 e 17/12 15:27.'}}, msg(PECAS['ht34-vck-01'][2]), gif_socio(SOCIO)]
        r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C6536], 'to': {'type': 'groups', 'ids': [CONT_GID]}, 'data': {'messages': ms}})
        R.setdefault('testes', []).append(r); salva(); print('teste 6536', r)
    if '--socio' in a:
        for c, q in SOCIO_PECAS.items():
            if c in R.setdefault('acoes', {}): continue
            r = envia(GRUPOS, REL, None, f'{q[0]}T{q[1]}:00-03:00' if q else None, m=img(SOCIO)); R['acoes'][c] = r.get('id') or r; salva(); print(c, q, r); time.sleep(8)
    if '--teste' in a:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · HT34 · GRUPO DOS COMPRADORES #2 e #4 · VÍDEO DO CHECK-IN*\nPelo 0541, mencionando todos (sem os admins). Primeira linha de cada legenda só nesta prévia.\n\nDESCRIÇÃO NOVA:\n' + DESCRICAO}}]
        ms += [msg(f'[PRÉVIA · agora · {AGORA[0]}]\n\n{AGORA[1]}')] + [msg(f'[PRÉVIA · {d[8:10]}/{d[5:7]} {h} · {c}]\n\n{t}') for c, (d, h, t) in PECAS.items()]
        r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]},
                'data': {'messages': ms}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 6, 'max': 10}}})
        R.setdefault('testes', []).append(r); salva(); print('teste', r)
    if '--fechar' in a:
        r = req('POST', 'actions/close-group', {'releaseId': REL, 'accountIds': [C0541], 'groupIds': GRUPOS}); R['fechar'] = r; salva(); print('fechar', r)
    if '--descricao' in a:
        r = req('POST', 'actions/update-group-description', {'releaseId': REL, 'accountIds': [C0541], 'groupIds': GRUPOS, 'description': DESCRICAO})
        R['descricao'] = r; salva(); print('descrição', r)
    if '--agora' in a and AGORA[0] not in R.setdefault('acoes', {}):
        r = envia(GRUPOS, REL, AGORA[1]); R['acoes'][AGORA[0]] = r.get('id') or r; salva(); print(AGORA[0], r)
    if '--agendar' in a:
        for c, (d, h, t) in PECAS.items():
            if c in R.setdefault('acoes', {}): continue
            if time.strftime('%Y-%m-%d %H:%M') > f'{d} {h}': print(c, 'horário já passou, pulei'); continue
            r = envia(GRUPOS, REL, t, f'{d}T{h}:00-03:00'); R['acoes'][c] = r.get('id') or r; salva(); print(c, d, h, r); time.sleep(8)
