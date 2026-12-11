"""tipo: script
atualizado: 2026-12-08
Seminário Dia 02 (08/12, 19h30, "Como proteger seu patrimônio sem perder o controle?"): e-mails é hoje (13h), daqui a pouco (18h30, sem horário na copy),
ao vivo (19h30) e cadê você (20h10) no AC do ALP, lista 6, remetente contato@alimapires.com.br. Base visual: copy/email/html/sem_falta1.html.
Gera copy/email/html/dia2_*.html, cria a campanha agendada (sdate em Brasília) e manda teste ao MP. Uso: python3 email_dia2.py [so-html]"""
import json, os, re, sys, urllib.request, urllib.parse
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); HT = os.path.join(RAIZ, 'copy/email/html')
TEMA = 'Como proteger seu patrimônio sem perder o controle?'
L = lambda c: f'https://www.youtube.com/live/KrIFxo-DlRY?utm_source=email&utm_medium=email&utm_campaign=jrp-07-2026-12&utm_content={c}'
CALC = 'E eu vou abrir ao vivo a <strong>Calculadora do Inventário</strong>, para você estimar quanto um inventário custaria na realidade da sua família.'
PECAS = [
    ('hoje', '2026-12-08 13:00:00', 'SEMINÁRIO DIA 02 · É HOJE', '%FIRSTNAME%, hoje: como proteger seu patrimônio sem perder o controle?', 'É hoje · Dia 02', '%FIRSTNAME%, é hoje às 19h30!',
     ['Ontem eu mostrei quanto custa não planejar. Hoje eu mostro o caminho.',
      f'No Dia 02 do Seminário, <strong>"{TEMA}"</strong>, você vai ver como preparar a sucessão e proteger a sua família <strong>sem sair do comando</strong> dos seus bens e da sua empresa.',
      CALC, '📅 <strong>Hoje, 08/12, às 19h30 (horário de Brasília)</strong>, ao vivo no YouTube. Ative o lembrete no botão abaixo e comente <strong>EU VOU</strong> no vídeo.'],
     '👉 Ativar o lembrete', 'dia2-hoje'),
    ('daqui', '2026-12-08 18:30:00', 'SEMINÁRIO DIA 02 · DAQUI A POUCO', 'Daqui a pouco a gente começa o Dia 02', 'Daqui a pouco · Dia 02', '%FIRSTNAME%, daqui a pouco a gente começa!',
     [f'Daqui a pouco começa o Dia 02 do Seminário: <strong>"{TEMA}"</strong>', CALC,
      'Separe papel e caneta e chame quem decide com você. Deixe o link aberto.'],
     '👉 Deixar o link aberto', 'dia2-daqui'),
    ('aovivo', '2026-12-08 19:30:00', 'SEMINÁRIO DIA 02 · AO VIVO', '🔴 Estou ao vivo: Dia 02 do Seminário', 'Ao vivo agora · Dia 02', '%FIRSTNAME%, estou ao vivo!',
     [f'Começou o Dia 02 do Seminário: <strong>"{TEMA}"</strong>', 'Entre agora para não perder a Calculadora do Inventário.'],
     '👉 Entrar na live agora', 'dia2-aovivo'),
    ('cade', '2026-12-08 20:10:00', 'SEMINÁRIO DIA 02 · CADÊ VOCÊ', '%FIRSTNAME%, cadê você? Estou ao vivo', 'Ao vivo agora · Dia 02', '%FIRSTNAME%, cadê você?',
     [f'Estou ao vivo agora no Dia 02 do Seminário: <strong>"{TEMA}"</strong>', 'Não deixa para ver depois. Entre e mande a sua pergunta no chat.'],
     '👉 Entrar na live agora', 'dia2-cade'),
]
def html(selo, titulo, pars, botao, cont):
    b = open(os.path.join(HT, 'sem_falta1.html'), encoding='utf-8').read()
    corpo = ''.join(f'<p style="margin:0 0 16px 0;">{p}</p>' for p in pars)
    b = b.replace('>Falta 1 dia · Seminário<', f'>{selo}<').replace('%FIRSTNAME%, falta 1 dia para o Seminário!', titulo)
    b = re.sub(r'(<td class="pad sans" style="padding:28px 40px 0 40px;[^>]*>).*?(</td></tr>)', lambda m: m.group(1) + corpo + m.group(2), b, count=1, flags=re.S)
    b = b.replace('https://sndflw.com/i/jornadarevolucao', L(cont).replace('&', '&amp;')).replace('👉 Entrar no grupo do Seminário', botao)
    return b.replace('07, 08 e 09/12, às 19h30: o Seminário da Jornada da Revolução Patrimonial.', f'Hoje, 19h30: {TEMA}')
for p in PECAS: open(os.path.join(HT, f'dia2_{p[0]}.html'), 'w').write(html(*p[4:]))
if len(sys.argv) > 1: sys.exit(print('html ok'))
K = open(os.path.expanduser('~/.config/activecampaign/api_key_alp')).read().strip(); U = open(os.path.expanduser('~/.config/activecampaign/api_url_alp')).read().strip().rstrip('/')
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
def v3(r): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/api/3/{r}', headers={'Api-Token': K}), timeout=60))
Ls = '6'
for arq, quando, nome, assunto, *_ in PECAS:
    m = v1('message_add', {'format': 'html', 'subject': assunto, 'fromemail': 'contato@alimapires.com.br', 'fromname': 'Alessandro Lima Pires', 'reply2': 'contato@alimapires.com.br',
                           'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': open(os.path.join(HT, f'dia2_{arq}.html')).read(), f'p[{Ls}]': Ls})['id']
    c = v1('campaign_create', {'type': 'single', 'name': f'[jrp-07-2026-12] {nome}', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': quando, f'p[{Ls}]': Ls, f'm[{m}]': '100'})['id']
    t = v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': c, 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message')
    k = v3(f'campaigns/{c}')['campaign']
    print(json.dumps({'peca': nome, 'campanha': c, 'mensagem': m, 'status': k['status'], 'sdate': k['sdate'], 'teste': t}, ensure_ascii=False), flush=True)
