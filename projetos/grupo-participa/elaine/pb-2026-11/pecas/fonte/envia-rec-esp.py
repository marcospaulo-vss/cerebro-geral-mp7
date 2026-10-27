"""Recuperação de grupo do PB com a arte dos especialistas (27/10), pelo 2976. Mesma copy e mesma arte para os dois públicos;
muda só o fim do link do botão: VIP (MQL) patrimonio-brasil, GERAL leLpKuo5JJnax63biG07.
Lista lida na hora das abas Recuperação Grupo VIP e Geral da planilha de leads: fora do grupo (Não ou Saiu), telefone válido,
sem profissionais, sem quem pediu Sair (n8n) e sem duplicado (quem está no VIP não recebe pelo GERAL).
Remetente em ~/.config/infobip/remetente_2976.
Uso: python3 -I envia-rec-esp.py --contar | --criar-tpl | --status | --teste <numero> [vip|geral] | --envio"""
import json, os, re, subprocess, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
NU, NK = os.environ['N8N_API_URL'] + '/api/v1', os.environ['N8N_API_KEY']
FROM, TPL = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip(), 'pb_2026_11_rec_grupo_esp'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_esp.jpg'
LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
PONTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py')
LINK = {'vip': 'patrimonio-brasil', 'geral': 'leLpKuo5JJnax63biG07'}
TEXTO = ('Aviso aos inscritos: {{1}}, a sua vaga no Seminário Patrimônio Brasil está confirmada: 09, 10 e 11/11, às 19h30, '
         'com os especialistas do Patrimônio Brasil.\n\n'
         'O seu acesso ao grupo de participantes ainda não foi concluído. É por esse grupo que enviamos o link de cada aula, '
         'os materiais e os avisos de horário.\n\n'
         'Para concluir o seu acesso, toque no botão abaixo.')
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}

def norm(t):
    t = re.sub(r'\D', '', t or '').lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None

def aba(nome):
    r = subprocess.run(['python3', '-I', os.path.normpath(PONTE), 'ler', LEADS, f"'{nome}'!A1:P20000"], capture_output=True, text=True, timeout=300)
    v = json.loads(r.stdout)['r']
    return [dict(zip(v[0], x + [''] * (len(v[0]) - len(x)))) for x in v[1:]]

def primeiro(nome):
    p = (nome or '').strip().split(' ')[0].capitalize()
    return p if p.isalpha() and len(p) > 1 else 'participante'

def lista():
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request(f'{NU}/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': NK})))
        sair |= {r['telefone'] for r in d['data'] if r.get('telefone')}
        cur = d.get('nextCursor')
        if not cur: break
    out, vistos = {}, set()
    for pub, nome in (('vip', 'Recuperação Grupo VIP'), ('geral', 'Recuperação Grupo Geral')):
        linhas = [x for x in aba(nome) if x['Entrou no grupo?'] in ('Não', 'Saiu') and 'rofission' not in x['Perfil']]
        out[pub] = {}
        for x in linhas:
            t = norm(x['Telefone'])
            if t and t not in sair and t not in vistos: vistos.add(t); out[pub][t] = primeiro(x['Nome'])
        print(f'{pub}: {len(linhas)} fora do grupo | a enviar {len(out[pub])} | ~R$ {len(out[pub]) * 0.07:.2f}')
    print(f'total a enviar {sum(map(len, out.values()))} | ~R$ {sum(map(len, out.values())) * 0.07:.2f}')
    return out

def criar_tpl():
    body = {'name': TPL, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TEXTO, 'examples': ['Maria']},
        'footer': {'text': 'Para parar de receber, aperte Sair'},
        'buttons': [{'type': 'URL', 'text': 'Acessar o grupo', 'url': 'https://sndflw.com/i/{{1}}', 'example': 'https://sndflw.com/i/patrimonio-brasil'},
                    {'type': 'QUICK_REPLY', 'text': 'Sair'}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(TPL, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(TPL, e.code, e.read().decode()[:500])

def status():
    ts = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H)))['templates']
    st = next(((t['status'], t['category']) for t in ts if t['name'] == TPL), None)
    print(TPL, st)
    return st == ('APPROVED', 'UTILITY')

def enviar(pub, tels, bulk):
    ok, rej, itens = 0, {}, list(tels.items())
    for i in range(0, len(itens), 500):
        body = {'bulkId': bulk, 'messages': [{'from': FROM, 'to': t, 'content': {'templateName': TPL, 'language': 'pt_BR',
                'templateData': {'body': {'placeholders': [n]}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG},
                                 'buttons': [{'type': 'URL', 'parameter': LINK[pub]}, {'type': 'QUICK_REPLY', 'parameter': 'SAIR'}]}},
                'callbackData': bulk} for t, n in itens[i:i + 500]]}
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
        try: d = json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e: print('ERRO lote', i // 500 + 1, e.code, e.read()[:400]); break
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(f'{bulk}: {ok} aceitos, rejeitados {rej}')
    return ok, rej

if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == '--contar': lista()
    elif modo == '--criar-tpl': criar_tpl()
    elif modo == '--status': status()
    elif not status(): sys.exit('template ainda não está APPROVED/UTILITY')
    elif modo == '--teste':
        pub = sys.argv[3] if len(sys.argv) > 3 else 'vip'
        enviar(pub, {sys.argv[2]: 'Marcos'}, f'teste-pb-2026-11-rec-esp-{pub}')
    elif modo == '--envio':
        tels = lista(); tels['vip'][open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()] = 'Marcos'  # 1203 recebe junto, na hora
        res = {pub: enviar(pub, t, f'pb-2026-11-rec-esp-{pub}') for pub, t in tels.items()}
        print(json.dumps(res))
