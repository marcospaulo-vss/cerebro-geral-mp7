"""tipo: script
atualizado: 2026-12-03
Live 04 da Jornada (03/12, 19h30, Pilares do Planejamento Patrimonial): e-mails "falta 1 hora" (18h30) e "ao vivo" (19h30)
no AC do ALP, lista 6, remetente contato@alimapires.com.br; copy adaptada do texto que o MP mandou no grupo.
Cria a campanha já agendada (sdate em horário de Brasília) e manda teste ao MP. Uso: python3 email_live04.py"""
import json, os, urllib.request, urllib.parse
K = open(os.path.expanduser('~/.config/activecampaign/api_key_alp')).read().strip(); U = open(os.path.expanduser('~/.config/activecampaign/api_url_alp')).read().strip().rstrip('/')
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'copy', 'email', 'html')
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
def v3(r): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/api/3/{r}', headers={'Api-Token': K}), timeout=60))
L = '6'
PECAS = [('LIVE 04 · FALTA 1 HORA', 'Falta 1 hora: os pilares do planejamento patrimonial', 'live04_falta1h.html', '2026-12-03 18:30:00'),
         ('LIVE 04 · AO VIVO', '🔴 Estamos ao vivo: os pilares do planejamento patrimonial', 'live04_aovivo.html', '2026-12-03 19:30:00')]
for nome, assunto, arq, quando in PECAS:
    m = v1('message_add', {'format': 'html', 'subject': assunto, 'fromemail': 'contato@alimapires.com.br', 'fromname': 'Alessandro Lima Pires', 'reply2': 'contato@alimapires.com.br',
                           'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': open(os.path.join(H, arq)).read(), f'p[{L}]': L})['id']
    c = v1('campaign_create', {'type': 'single', 'name': f'[jrp-07-2026-12] {nome}', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': quando, f'p[{L}]': L, f'm[{m}]': '100'})['id']
    t = v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': c, 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message')
    k = v3(f'campaigns/{c}')['campaign']
    print(json.dumps({'peca': nome, 'campanha': c, 'mensagem': m, 'status': k['status'], 'sdate': k['sdate'], 'teste': t}, ensure_ascii=False))
