"""tipo: script · atualizado: 2026-12-09
Pitch do Dia 03 (ordem do MP 20h53, print da oferta no grupo Execução): Sessão de Viabilidade com o incentivo do Resolvedor, R$ 780 até 10/12 10h (depois R$ 997,20 até 11/12 10h; R$ 1.197,12 até 14/12 23h59).
Link de compra dado pelo MP: alimapires.com.br. Grupo atual + antigos (Disparo 1) e e-mail lista 6. Uso: --teste | --grupo | --email"""
import json, os, re, sys, time, urllib.request, urllib.parse, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
LINK = 'https://alimapires.com.br'
TXT = ("*Agora, ao vivo, eu abri a Sessão de Viabilidade com o incentivo do Resolvedor.*\n\n"
       "É o primeiro passo do plano de ação: o meu time olha o seu patrimônio, a sua família e os seus objetivos, e você sai sabendo se a holding é viável para vocês e qual caminho seguir.\n\n"
       "*Até amanhã, 10/12, às 10h, ela sai por R$ 780.* Depois disso, o valor sobe.\n\n"
       f"👉 Garanta a sua aqui: {LINK}")
LOG = os.path.expanduser('~/.local/share/alp/pitch_dia3.jsonl')
def envia(rel, gids, msgs):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs}, 'options': {'shippingSpeed': 'slow'}}
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=90).read()).get('id')
    except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
M = [{'type': 'extendedTextMessage', 'message': {'text': TXT}}]
a = sys.argv[1:]
if '--teste' in a: print('teste', envia(ANTIGA, TESTE, [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ALP · pitch Dia 03*'}}] + M))
if '--grupo' in a:
    assert not (os.path.exists(LOG) and 'grupo' in open(LOG).read()), 'grupo já enviado'
    for nome, rel, g in (('atual', ATUAL, [GID]), ('antigos', ANTIGA, ANTIGOS)):
        r = envia(rel, g, M); open(LOG, 'a').write(json.dumps({'peca': 'pitch-grupo', 'grupo': nome, 'acao': r, 'quando': time.strftime('%F %T')}) + '\n'); print('grupo', nome, r, flush=True); time.sleep(5)
if '--email' in a:
    RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); HT = os.path.join(RAIZ, 'copy/email/html')
    b = open(os.path.join(HT, 'sem_falta1.html'), encoding='utf-8').read()
    pars = ['Agora, ao vivo, no encerramento do Seminário, eu abri a <strong>Sessão de Viabilidade com o incentivo do Resolvedor</strong>.',
            'É o primeiro passo do plano de ação: o meu time olha o seu patrimônio, a sua família e os seus objetivos, e você sai sabendo se a holding é viável para vocês e qual caminho seguir.',
            '<strong>Até amanhã, 10/12, às 10h, ela sai por R$ 780.</strong> Depois disso, o valor sobe.']
    corpo = ''.join(f'<p style="margin:0 0 16px 0;">{p}</p>' for p in pars)
    b = b.replace('>Falta 1 dia · Seminário<', '>Sessão de Viabilidade<').replace('%FIRSTNAME%, falta 1 dia para o Seminário!', '%FIRSTNAME%, a sua Sessão de Viabilidade está aberta')
    b = re.sub(r'(<td class="pad sans" style="padding:28px 40px 0 40px;[^>]*>).*?(</td></tr>)', lambda m: m.group(1) + corpo + m.group(2), b, count=1, flags=re.S)
    b = b.replace('https://sndflw.com/i/jornadarevolucao', LINK).replace('👉 Entrar no grupo do Seminário', '👉 Garantir a minha Sessão').replace('07, 08 e 09/12, às 19h30: o Seminário da Jornada da Revolução Patrimonial.', 'R$ 780 até amanhã, 10/12, às 10h.')
    assert LINK in b and 'sndflw' not in b
    open(os.path.join(HT, 'dia3_pitch.html'), 'w').write(b)
    KA = open(os.path.expanduser('~/.config/activecampaign/api_key_alp')).read().strip(); U = open(os.path.expanduser('~/.config/activecampaign/api_url_alp')).read().strip().rstrip('/')
    v1 = lambda x, d: json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={x}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': KA}), timeout=150))
    m = v1('message_add', {'format': 'html', 'subject': '%FIRSTNAME%, a sua Sessão de Viabilidade está aberta (R$ 780 até amanhã, 10h)', 'fromemail': 'contato@alimapires.com.br', 'fromname': 'Alessandro Lima Pires', 'reply2': 'contato@alimapires.com.br',
                          'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': b, 'p[6]': '6'})['id']
    print('teste e-mail', v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': '0', 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message') if False else 'pula')
    sdate = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(time.time() + 120))
    c = v1('campaign_create', {'type': 'single', 'name': '[jrp-07-2026-12] SEMINÁRIO DIA 03 · PITCH SESSÃO DE VIABILIDADE', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': sdate, 'p[6]': '6', 'm[%s]' % m: '100'})['id']
    for em in ('marcospaulo@advmais.com', 'arthur@advmais.com'): print('teste', em.split('@')[0], v1('campaign_send', {'email': em, 'campaignid': c, 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message'))
    open(LOG, 'a').write(json.dumps({'peca': 'pitch-email', 'campanha': c, 'mensagem': m, 'sdate': sdate}) + '\n'); print('email campanha', c, 'sai', sdate)
