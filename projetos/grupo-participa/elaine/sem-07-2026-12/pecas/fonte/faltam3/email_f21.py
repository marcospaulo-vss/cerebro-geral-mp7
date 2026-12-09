"""E-mails Faltam 2 (E011) e Falta 1 (E012) para os inscritos (lista 732), molde do email_f3.py; teste para os e-mails de ~/.config/teste_emails. E-mail "Faltam 3 dias" (04/12) no AC, lista 732 (inscritos): rascunho, teste só para marcospaulo@, envio agora ou agendamento (horário de Brasília).
Botão leva ao grupo do Seminário (faltam-3-dias-e). Capa = arte da API (capa_E090.jpg no gist). Molde: live3/email3.py. Rodar da raiz do repo.
Uso: python3 -I email_f3.py E090 --rascunho | --teste | --envio | --agendar "AAAA-MM-DD HH:MM" """
import csv, json, os, sys, time, urllib.parse, urllib.request
sys.dont_write_bytecode = True; cod, modo = sys.argv[1:3]; assert cod in ('E011', 'E012', 'E013', 'E014', 'E015', 'E016', 'E017', 'E018', 'E037', 'E038', 'E019', 'E020', 'E021', 'E039', 'E040', 'E022'); quando = sys.argv[3] if len(sys.argv) > 3 else ''
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..')); sys.argv = ['x']; import disparos_email as E
# E011 e E012 ficam como estão em disparos_email.py (ordem do Marcos 04/12: 'o e-mail permanece como está'); botão leva ao grupo
CODIGO = {'E011': 'email-47', 'E012': 'email-48', 'E013': 'email-49', 'E014': 'email-50', 'E015': 'email-51', 'E016': 'email-52', 'E017': 'email-53', 'E018': 'email-54', 'E037': 'email-55', 'E038': 'email-56', 'E019': 'email-57', 'E020': 'email-58', 'E021': 'email-59', 'E039': 'email-60', 'E040': 'email-61', 'E022': 'email-62'}[cod]; e = E.P[cod]; ass, pre = e[4], e[5]
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
IDS = os.path.expanduser('~/.local/share/sem-07/ac-faltam21.json'); I = json.load(open(IDS)) if os.path.exists(IDS) else {}
def v3(m, r, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=90).read())
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
NOME = f'[sem-07-2026-12] E-MAIL · {CODIGO} · {cod} · {e[3].upper()}'
html = E.corpo(cod); assert ('sndflw.com/i/seminario-2026-12' in html or 'o.guardioesdolegado.com.br/' in html) and '[LINK' not in html, 'falta o link do grupo'
if cod not in I:
    m = v1('message_add', {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': html, 'textconstructor': 'editor', 'text': E.texto(cod), 'p[732]': '732'})['id']
    v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}}); I[cod] = [None, m]; json.dump(I, open(IDS, 'w'))
mid = I[cod][1]; msg = v3('GET', f'messages/{mid}')['message']
print(cod, CODIGO, 'mensagem', mid, '|', msg['subject'], '|', msg['preheader_text'], '|', msg['fromname'], msg['fromemail'], '| link ok' if ('sndflw.com/i/seminario' in msg['html'] or 'o.guardioesdolegado.com.br/' in msg['html']) else '| SEM LINK')
def existe(): return [x for x in v3('GET', 'campaigns?limit=20&orders[id]=DESC')['campaigns'] if x['name'] == NOME]
if modo in ('--teste', '--rascunho'):
    if not I[cod][0]:
        r = v1('campaign_create', {'type': 'single', 'name': NOME + ' (rascunho)', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', 'p[732]': '732', f'm[{mid}]': '100'}); I[cod][0] = r['id']; json.dump(I, open(IDS, 'w'))
    print('rascunho', I[cod][0], NOME + ' (rascunho)', 'lista 732')
    if modo == '--rascunho': sys.exit()
    TE = os.path.expanduser('~/.config/teste_emails'); dest = [x.strip() for x in open(TE)] if os.path.exists(TE) else ['marcospaulo@advmais.com']
    for em in [x for x in dest if x]: print(em, v1('campaign_send', {'email': em, 'campaignid': I[cod][0], 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
elif modo in ('--envio', '--agendar'):
    assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'; assert not existe(), 'já existe campanha com este nome: conferir no AC'
    if modo == '--agendar': assert time.mktime(time.strptime(quando, '%Y-%m-%d %H:%M')) - time.time() > 600, 'menos de 10 min'
    with open(os.path.expanduser(f'~/.local/share/sem-07/{CODIGO}.enviado'), 'x') as f: f.write(('agendado ' + quando) if quando else time.strftime('%F %T'))
    sd = (quando + ':00') if quando else time.strftime('%Y-%m-%d %H:%M:%S')
    try: r = v1('campaign_create', {'type': 'single', 'name': NOME, 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': sd, 'p[732]': '732', f'm[{mid}]': '100'}); print(r.get('result_message'), r.get('id'))
    except Exception as x: print('erro', repr(x)); time.sleep(20)
    time.sleep(5)
    for c in existe(): print(c['id'], 'status', c['status'], c['name'], 'sdate', c['sdate'], 'enviados', c['send_amt'])
