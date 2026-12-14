"""tipo: script · atualizado: 2026-12-14
Régua do grupo dos compradores do HT34 (Imersão Online Holding Total #1, campanha holding-total-2026-12) até 18/12, só sobre o check-in.
Pedido do Marcos Paulo 14/12: "GIF causando urgência: você só vai conseguir se fizer o check-in; o grupo vai ser somente para check-in;
uns três toques no dia ou mais". Decisão dele sobre a minha proposta: menção a todos (sem os admins), sem nome de ninguém;
quem ainda falta recebe o aviso individual pela API (ativacao_api.py).
GIF por modelo (fonte/ativ-gif/gera.js → artes/gif-ativ/*.mp4), legenda com motivo (sem check-in não entra), link do Switchy
o.holdingtotal.com.br/ht34-check-in-agora-g (antes do "ver mais") e os 4 passos com a senha (regra do check-in).
Envio pelo 1410 (admin do grupo). Prévia no Contingência pelo 0541, em ordem.
Uso: --subir (sobe os MP4 no SendFlow) | --teste | --agendar      Registro: ~/.local/share/ht34/grupo_ativ.json"""
import json, os, subprocess, sys, time, urllib.request, urllib.error
B = os.path.dirname(os.path.abspath(__file__)); X = os.path.expanduser('~/.local/share/ht34/')
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
REL, GID, C1410 = '6SO66LlVdd6j00IH2EYT', '120363433098296076', '2a8oyMqu4Gd99qnPSEnw'
CONT_REL, CONT_GID, C0541 = 'JdyS5RoWxQk57twFG9Im', '120363409772085182', 'KQXPt5wwslHavxEWlJJ7'
L = 'https://o.holdingtotal.com.br/ht34-check-in-agora-g'; EQ = 'https://hm.nivelouro.com.br/contato01'
PASSOS = ('1. Toque no link acima.\n2. Entre com o e-mail da sua compra.\n3. No primeiro acesso, a senha é *12345678*.\n'
          '4. Crie a sua senha e aceite o acordo de participante.')
def passos(): return (f'Meus amigos, *o check-in leva 2 minutos* e é ele que libera a sua entrada na sala ao vivo no dia 18. '
                      f'Se você ainda não fez, faça agora: {L}\n\n{PASSOS}\n\nTravou em algum passo? Fale com a equipe: {EQ}\n\nProf. Marcio')
def turma(): return (f'Meus amigos, *a maior parte da turma já fez o check-in* na área de membros. Se você ainda não fez, '
                     f'é o que falta para você entrar no dia 18, às 10h: {L}\n\n{PASSOS}\n\nSe você já fez, está tudo certo do seu lado. Obrigado.\n\nProf. Marcio')
def porta(abre): return f'{abre} Se você ainda não fez, faça agora: {L}\n\n{PASSOS}\n\nTravou? Fale com a equipe: {EQ}\n\nProf. Marcio'
SEM = 'e *sem o check-in, você não entra*.'
# código → (data, hora, gif, texto). Horários no múltiplo de 3, longe das rodadas da API (9h57, 15h57, 18h57 de 14/12).
PECAS = {
 'ht34-ativ-g-01': ('2026-12-14', '16:27', 'passos', passos()),
 'ht34-ativ-g-02': ('2026-12-14', '19:27', 'turma', turma()),
 'ht34-ativ-g-03': ('2026-12-14', '21:27', 'porta-4', porta(f'Meus amigos, *faltam 4 dias* para a Imersão, {SEM}')),
 'ht34-ativ-g-04': ('2026-12-15', '11:27', 'passos', passos()),
 'ht34-ativ-g-05': ('2026-12-15', '17:27', 'turma', turma()),
 'ht34-ativ-g-06': ('2026-12-15', '20:27', 'porta-3', porta(f'Meus amigos, *faltam 3 dias* para a Imersão, {SEM}')),
 'ht34-ativ-g-07': ('2026-12-16', '11:27', 'passos', passos()),
 'ht34-ativ-g-08': ('2026-12-16', '17:27', 'turma', turma()),
 'ht34-ativ-g-09': ('2026-12-16', '20:27', 'porta-2', porta(f'Meus amigos, *faltam 2 dias* para a Imersão, {SEM}')),
 'ht34-ativ-g-10': ('2026-12-17', '11:27', 'passos', passos()),
 'ht34-ativ-g-11': ('2026-12-17', '17:27', 'turma', turma()),
 'ht34-ativ-g-12': ('2026-12-17', '20:27', 'porta-1', porta(f'Meus amigos, *amanhã, às 10h*, começa a Imersão, {SEM}')),
 'ht34-ativ-g-13': ('2026-12-18', '07:57', 'porta-0', porta('Meus amigos, *é hoje, às 10h*. Sem o check-in, a sala não abre para você.')),
 'ht34-ativ-g-14': ('2026-12-18', '08:57', 'passos', passos().replace('na sala ao vivo no dia 18', 'na sala ao vivo hoje, às 10h')),
 'ht34-ativ-g-15': ('2026-12-18', '09:39', 'porta-0', porta('Meus amigos, *a sala abre às 10h*, e sem o check-in você não entra.')),
}
for c, (_, _, _, t) in PECAS.items(): assert 'aula' not in t.lower() and L in t.split('\n\n')[0], c
REG = X + 'grupo_ativ.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
def req(m, u, b=None):
    for _ in range(4):   # limite de uso: espera o que a API pede e tenta de novo (no máximo 4 vezes)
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
    U = R.setdefault('urls', {})
    for g in sorted({p[2] for p in PECAS.values()} - set(U)):
        f = os.path.join(B, 'artes', 'gif-ativ', g + '.mp4'); d = req('POST', 'media/upload-url', {'fileName': f'ht34_ativ_{g}.mp4', 'contentType': 'video/mp4'})
        up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        U[g] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + f, up], capture_output=True, text=True).stdout)['data']['url']
        # o último quadro em jpg, para a prévia do doc e do sistema
        d = req('POST', 'media/upload-url', {'fileName': f'ht34_ativ_{g}.jpg', 'contentType': 'image/jpeg'}); up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        R.setdefault('jpg', {})[g] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + f[:-4] + '.jpg', up], capture_output=True, text=True).stdout)['data']['url']
        salva(); print(g, U[g])
def gif(g, t): return {'type': 'videoMessage', 'message': {'video': {'url': R['urls'][g]}, 'gifPlayback': True, 'caption': t}}
if __name__ == '__main__':
    a = sys.argv
    if '--subir' in a: subir()
    if '--teste' in a:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · HT34 · GRUPO DOS COMPRADORES · CHECK-IN ATÉ 18/12*\nOrdem de horário, pelo 1410, mencionando todos (sem os admins). A primeira linha de cada legenda é só desta prévia.'}}]
        ms += [gif(g, f'[PRÉVIA · {d[8:10]}/{d[5:7]} {h} · {c}]\n\n{t}') for c, (d, h, g, t) in PECAS.items() if c in (a[a.index('--teste') + 1:] or PECAS)]
        print('teste', req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]},
              'data': {'messages': ms}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 6, 'max': 10}}}))
    if '--agendar' in a:
        for c, (d, h, g, t) in PECAS.items():
            if c in R.get('acoes', {}): continue
            if time.strftime('%Y-%m-%d %H:%M') > f'{d} {h}': print(c, 'horário já passou, pulei'); continue
            r = req('POST', 'actions/send-messages', {'releaseId': REL, 'accountsFrom': 'accounts', 'accounts': [C1410], 'to': {'type': 'groups', 'ids': [GID]},
                    'data': {'messages': [gif(g, t)]}, 'scheduledTo': f'{d}T{h}:00-03:00', 'options': {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}})
            R.setdefault('acoes', {})[c] = r.get('id') or r.get('data', {}).get('id') or str(r); salva(); print(c, d, h, R['acoes'][c], flush=True); time.sleep(6)
            # teste 5 min antes, no Contingência pelo 0541 (regra: teste antes de todo envio, agendado junto com a peça)
            th = time.strftime('%H:%M', time.gmtime(time.mktime(time.strptime(f'{d} {h}', '%Y-%m-%d %H:%M')) - 300 - time.timezone))
            if time.strftime('%Y-%m-%d %H:%M') < f'{d} {th}':
                r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]},
                        'data': {'messages': [gif(g, f'[TESTE · sai às {h} no grupo dos compradores · {c}]\n\n{t}')]}, 'scheduledTo': f'{d}T{th}:00-03:00'})
                R.setdefault('testes', {})[c] = r.get('id') or r.get('data', {}).get('id') or str(r); salva(); print('  teste', th, R['testes'][c], flush=True); time.sleep(6)
