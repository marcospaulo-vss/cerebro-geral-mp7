"""Templates com imagem e sem a linha 'Aqui é...' (ordem do Marcos 15/12 12h43: o nome e a foto já aparecem no perfil)."""
import json, os, sys, urllib.request, urllib.error
D = os.path.expanduser('~/.config/infobip/'); IB, IK = 'https://8k6q23.api-us.infobip.com', open(D + 'api_key').read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
U = json.load(open(os.path.expanduser('~/.local/share/segredos/api_imgs.json')))
S1864, S7946 = open(D + 'remetente_1864').read().strip(), open(D + 'remetente_7946').read().strip()
SEM = 'o último encontro do Seminário de Estruturação Patrimonial da Família'; EV = '"A holding familiar acabou em 2026. O que você vai fazer em 2027?"'
LS, LW = 'https://o.guardioesdolegado.com.br/ultimo-encontro-ao-vivo-ap', 'https://o.holdingtotal.com.br/a-holding-acabou-ao-vivo-ap'
TPL = {
 'sem_07_2026_12_enc_hoje_u1i': (S1864, 'enc_hoje', 'Abrir no YouTube', LS, f'Olá, {{{{1}}}}.\n\nAviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é {SEM}, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.'),
 'sem_07_2026_12_enc_1hora_u1i': (S1864, 'enc_1hora', 'Abrir no YouTube', LS, f'Olá, {{{{1}}}}.\n\nAviso da sua inscrição: falta 1 hora para {SEM}, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.'),
 'sem_07_2026_12_enc_comecou_u2i': (S1864, 'enc_comecou', 'Acessar', LS, 'Olá, {{1}}.\n\nAtualização da sua inscrição: a transmissão do último encontro do Seminário de Estruturação Patrimonial da Família, marcada para 19h30 (horário de Brasília), já está no ar no YouTube.\n\nO link de acesso está no botão abaixo.'),
 'webinario_2026_12_convite_u2i': (S7946, 'web_convite', 'Ver o acesso', LW, f'Olá, {{{{1}}}}.\n\nAtualização sobre o grupo de que você participa: o encontro de hoje passou a ser pelo Zoom, às 19h30 (horário de Brasília), com o tema {EV}\n\nAs informações de acesso estão no botão abaixo.'),
 'webinario_2026_12_pouco_u1i': (S7946, 'web_pouco', 'Abrir o Zoom', LW, f'Olá, {{{{1}}}}.\n\nAviso da sua inscrição: o encontro {EV} pelo Zoom começa às 19h30 (horário de Brasília).\n\nO link de acesso está no botão abaixo.'),
 'webinario_2026_12_comecou_u1i': (S7946, 'web_comecou', 'Abrir o Zoom', LW, f'Olá, {{{{1}}}}.\n\nAviso da sua inscrição: o encontro {EV} pelo Zoom começou agora.\n\nO link de acesso está no botão abaixo.'),
}
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    try: return json.loads(urllib.request.urlopen(r, timeout=60).read() or b'{}')
    except urllib.error.HTTPError as e: return {'erro': e.code, 'msg': e.read().decode()[:300]}
ex = {}
for s in (S1864, S7946): ex.update({t['name']: t for t in req(f'{IB}/whatsapp/2/senders/{s}/templates')['templates']})
for n, (fr, img, bt, url, txt) in TPL.items():
    if n in ex: print(n, ex[n]['status'], ex[n]['category']); continue
    if '--status' in sys.argv: print(n, 'não existe'); continue
    s = {'header': {'format': 'IMAGE', 'example': U[img]}, 'body': {'text': txt, 'examples': ['Maria']}, 'buttons': [{'type': 'URL', 'text': bt, 'url': url}], 'type': 'MEDIA'}
    d = req(f'{IB}/whatsapp/2/senders/{fr}/templates', {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': s}); print(n, d.get('status'), d.get('category'), d.get('msg', ''))
