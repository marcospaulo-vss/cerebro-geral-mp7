"""tipo: script
atualizado: 2026-12-07
Seminário Dia 01 (07/12, 19h30, "Seu patrimônio está preparado para continuar sem você?"): e-mails é hoje (13h), daqui a pouco (18h30) e ao vivo (19h30)
no AC do ALP, lista 6, remetente contato@alimapires.com.br; copy em dia1.py (HTML em copy/email/html/dia1_*.html).
Cria a campanha já agendada (sdate em horário de Brasília) e manda teste ao MP. Uso: python3 email_dia1.py"""
import json, os, urllib.request, urllib.parse
K = open(os.path.expanduser('~/.config/activecampaign/api_key_alp')).read().strip(); U = open(os.path.expanduser('~/.config/activecampaign/api_url_alp')).read().strip().rstrip('/')
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'copy', 'email', 'html')
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
def v3(r): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/api/3/{r}', headers={'Api-Token': K}), timeout=60))
L = '6'
PECAS = [('SEMINÁRIO DIA 01 · É HOJE', 'É hoje: o seu patrimônio está preparado para continuar sem você?', 'dia1_hoje.html', '2026-12-07 13:00:00'),
         ('SEMINÁRIO DIA 01 · DAQUI A POUCO', 'Daqui a pouco, às 19h30, a gente começa', 'dia1_daqui.html', '2026-12-07 18:30:00'),
         ('SEMINÁRIO DIA 01 · AO VIVO', '🔴 Estamos ao vivo: Dia 01 do Seminário', 'dia1_aovivo.html', '2026-12-07 19:30:00')]
for nome, assunto, arq, quando in PECAS:
    m = v1('message_add', {'format': 'html', 'subject': assunto, 'fromemail': 'contato@alimapires.com.br', 'fromname': 'Alessandro Lima Pires', 'reply2': 'contato@alimapires.com.br',
                           'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': open(os.path.join(H, arq)).read(), f'p[{L}]': L})['id']
    c = v1('campaign_create', {'type': 'single', 'name': f'[jrp-07-2026-12] {nome}', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': quando, f'p[{L}]': L, f'm[{m}]': '100'})['id']
    t = v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': c, 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message')
    k = v3(f'campaigns/{c}')['campaign']
    print(json.dumps({'peca': nome, 'campanha': c, 'mensagem': m, 'status': k['status'], 'sdate': k['sdate'], 'teste': t}, ensure_ascii=False))
