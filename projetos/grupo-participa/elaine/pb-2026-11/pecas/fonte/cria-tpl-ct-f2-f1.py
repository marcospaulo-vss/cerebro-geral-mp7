"""Faltam 2 (07/11) e Falta 1 (08/11) do PB, no 2976: um template por público (vip, geral, grupo), texto dos Docs CT-F2-* e CT-F1-*.
Formato do último aprovado como Utilidade (F4): imagem, botão de link, saída no rodapé. Reserva _b: sem o parágrafo do meio, para o caso de a Meta classificar a principal como Marketing.
Só cria os templates, não envia nada. Uso: python3 -I cria-tpl-ct-f2-f1.py [--status]"""
import json, os, sys, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
RAIZ = 'pb_2026_11_ct_f'
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith((RAIZ + '2', RAIZ + '1')): print(t['name'], t['status'], t['category'])
    sys.exit()
ABRE_FORA = {2: '{{1}}, faltam 2 dias para o Seminário Patrimônio Brasil: 09, 10 e 11/11, sempre às 19h30 (horário de Brasília).',
             1: '{{1}}, é amanhã: segunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil.'}
ABRE_G = {2: 'Lembrete da sua inscrição: {{1}}, faltam 2 dias para o Seminário Patrimônio Brasil: 09, 10 e 11/11, sempre às 19h30 (horário de Brasília).',
          1: 'Lembrete da sua inscrição: {{1}}, é amanhã: segunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil.'}
MEIO_G = {2: 'Chegar perto dessa conversa já é um cuidado com quem você ama, porque muita família só fala de patrimônio quando já não dá mais tempo de escolher.',
          1: 'Três noites para olhar para o futuro da sua família com calma, enquanto você ainda pode decidir como ele vai ser.'}
AVISO = 'Sua inscrição está confirmada, mas os avisos e o link de cada transmissão saem pelo grupo oficial no WhatsApp, e você ainda não entrou.'
MEIO = 'A gente não quer que você chegue até aqui e fique de fora justamente das noites que falam da sua família.'
for n, c in ((2, '0711'), (1, '0811')):
    img = f'{GIST}pb_cont_{n}_ig.jpg'
    for pub in ('vip', 'geral', 'grupo'):
        if pub == 'grupo':
            link, bt = f'https://o.patrimoniobrasil.com.br/ct-f{n}-g', 'Ativar o lembrete'
            ini, meio, fim = [ABRE_G[n]], [MEIO_G[n]], ['*Ative agora o lembrete* pelo botão abaixo, para não esquecer na hora.']
        else:
            link, bt = f'https://o.patrimoniobrasil.com.br/grupo-{pub}-{c}', 'Entrar no grupo agora'
            ini, meio, fim = [ABRE_FORA[n], AVISO], [MEIO], [f'*Entre agora no grupo* pelo botão abaixo ou pelo link:\n{link}']
        for suf, partes in (('', ini + meio + fim), ('_b', ini + fim)):
            nome, txt = f'{RAIZ}{n}_{pub}{suf}', '\n\n'.join(partes)
            assert 'aula' not in txt.lower()
            body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
                'header': {'format': 'IMAGE', 'example': img}, 'body': {'text': txt, 'examples': ['Maria']},
                'footer': {'text': 'Para parar mensagens, digite SAIR.'},
                'buttons': [{'type': 'URL', 'text': bt, 'url': link}], 'type': 'MEDIA'}}
            req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
            try:
                with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'), flush=True)
            except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300], flush=True)
            time.sleep(1)
