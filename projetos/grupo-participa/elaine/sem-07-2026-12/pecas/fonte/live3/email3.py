"""E-mails da Live 3 (02/12) no AC, lista 732: rascunho, teste só para marcospaulo@, envio agora ou agendamento (horário de Brasília).
Botão leva ao grupo (link curto do Switchy). Texto e HTML de ../disparos_email.py. Rodar da raiz do repo.
Uso: python3 -I email.py <E004|E033|E034> --rascunho | --teste | --envio | --agendar "AAAA-MM-DD HH:MM" """
import csv, json, os, sys, time, urllib.parse, urllib.request
sys.dont_write_bytecode = True; cod, modo = sys.argv[1:3]; quando = sys.argv[3] if len(sys.argv) > 3 else ''
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..')); sys.argv = ['x']; import disparos_email as E
B = 'https://o.guardioesdolegado.com.br/'
GRUPO = 'Para receber as informações e ser lembrado na hora, entre no grupo do Seminário: lá eu envio o link para você ativar o lembrete da live.'
E.P['E006'] = E.P['E006'][:6] + ('ENTRAR NO GRUPO E ATIVAR O LEMBRETE', B + 'isso-eu-ja-resolvi-e', E.P['E006'][8][:-1] + ['É a última live antes do Seminário. ' + GRUPO])
E.P['E035'] = E.P['E035'][:6] + ('RECEBER O LINK NO GRUPO', B + 'falta-uma-peca-e', E.P['E035'][8][:-1] + ['O link da live chega no grupo do Seminário. Entre por aqui:'])
E.P['E036'] = E.P['E036'][:6] + ('RECEBER O LINK NO GRUPO', B + 'uma-peca-so-e', E.P['E036'][8][:-1] + ['O link da live está no grupo do Seminário. Entre por aqui:'])
CODIGO = {'E006': 'email-24', 'E035': 'email-25', 'E036': 'email-26'}[cod]; e = E.P[cod]; ass, pre = e[4], e[5]
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
IDS = os.path.expanduser('~/.local/share/sem-07/ac-live3.json'); I = json.load(open(IDS)) if os.path.exists(IDS) else {}
def v3(m, r, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=90).read())
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
NOME = f'[sem-07-2026-12] E-MAIL · {CODIGO} · {cod} · LIVE 3 · {e[3].split("· ")[-1]}'
html = E.corpo(cod); assert 'o.guardioesdolegado.com.br/' in html and '[LINK' not in html, 'falta o link do grupo'
if cod not in I:
    m = v1('message_add', {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': html, 'textconstructor': 'editor', 'text': E.texto(cod), 'p[732]': '732'})['id']
    v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}}); I[cod] = [None, m]; json.dump(I, open(IDS, 'w'))
mid = I[cod][1]; msg = v3('GET', f'messages/{mid}')['message']
print(cod, CODIGO, 'mensagem', mid, '|', msg['subject'], '|', msg['preheader_text'], '|', msg['fromname'], msg['fromemail'], '| link ok' if 'o.guardioesdolegado.com.br/' in msg['html'] else '| SEM LINK')
def existe(): return [x for x in v3('GET', 'campaigns?limit=20&orders[id]=DESC')['campaigns'] if x['name'] == NOME]
if modo == '--teste':
    if not I[cod][0]:
        r = v1('campaign_create', {'type': 'single', 'name': NOME + ' (rascunho)', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', 'p[732]': '732', f'm[{mid}]': '100'}); I[cod][0] = r['id']; json.dump(I, open(IDS, 'w'))
    print(v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': I[cod][0], 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
elif modo in ('--envio', '--agendar'):
    assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'; assert not existe(), 'já existe campanha com este nome: conferir no AC'
    if modo == '--agendar': assert time.mktime(time.strptime(quando, '%Y-%m-%d %H:%M')) - time.time() > 600, 'menos de 10 min'
    with open(os.path.expanduser(f'~/.local/share/sem-07/{CODIGO}.enviado'), 'x') as f: f.write(('agendado ' + quando) if quando else time.strftime('%F %T'))
    sd = (quando + ':00') if quando else time.strftime('%Y-%m-%d %H:%M:%S')
    try: r = v1('campaign_create', {'type': 'single', 'name': NOME, 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': sd, 'p[732]': '732', f'm[{mid}]': '100'}); print(r.get('result_message'), r.get('id'))
    except Exception as x: print('erro', repr(x)); time.sleep(20)
    time.sleep(5)
    for c in existe(): print(c['id'], 'status', c['status'], c['name'], 'sdate', c['sdate'], 'enviados', c['send_amt'])
