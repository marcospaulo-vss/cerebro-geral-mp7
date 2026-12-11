"""tipo: script
atualizado: 2026-12-10
Dia 04 (10/12, 19h30): nova oportunidade para quem perdeu o Seminário ou para um parente (ordem do MP 10/12). Nunca replay/reprise/gravação.
AC do ALP, lista 6, remetente contato@alimapires.com.br, base visual copy/email/html/sem_falta1.html. Horários no múltiplo de 3.
11h57: sem link da live (ainda não temos): botão leva ao grupo, onde o link sai. 19h27: [LINK] da live (provisório: canal /live), trocar pelo oficial.
Uso: python3 email_dia4.py teste   (só rascunho status 0 + teste ao MP; agendar só com ordem)"""
import json, os, re, sys, urllib.request, urllib.parse
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); HT = os.path.join(RAIZ, 'copy/email/html')
LIVE = 'https://www.youtube.com/watch?v=zeXFvt-JsGM&utm_source=activecampaign&utm_medium=email&utm_campaign=jrp-07-2026-12&utm_content=dia4'  # link oficial do Dia 04 (MP 10/12 15h)
GRUPO = 'https://sndflw.com/i/jornadarevolucao'
PECAS = [
    ('1609', '2026-12-10 16:09:00', 'DIA 04 · NOVA OPORTUNIDADE', '%FIRSTNAME%, perdeu algum dia do Seminário? Hoje tem mais uma chance', 'Nova oportunidade · hoje 19h30',
     '%FIRSTNAME%, hoje tem mais uma chance!',
     ['Se você perdeu algum dia do Seminário da Jornada da Revolução Patrimonial, ou não conseguiu ficar até o fim, hoje é a sua vez.',
      'Hoje, <strong>10/12, às 19h30 (horário de Brasília)</strong>, eu abro <strong>uma nova oportunidade</strong> para você assistir: o custo de não planejar, como proteger o patrimônio sem perder o controle e o plano de ação para a sua família.',
      'E se alguém da sua família não conseguiu assistir, encaminhe este e-mail para essa pessoa. Planejamento patrimonial é decisão de família.',
      'O link para assistir já está no botão abaixo. Ative o lembrete no YouTube para não perder.'],
     '👉 Assistir hoje às 19h30', LIVE),
    ('1927', '2026-12-10 19:27:00', 'DIA 04 · COMEÇOU', '🔴 Começou: a sua nova oportunidade', 'Ao vivo agora · nova oportunidade', '%FIRSTNAME%, começou!',
     ['Se você perdeu algum dia do Seminário, entra agora e assiste comigo.', 'Chame quem decide com você e me conte no chat de onde vocês estão assistindo.'],
     '👉 Entrar agora', LIVE),
]
def html(selo, titulo, pars, botao, link):
    b = open(os.path.join(HT, 'sem_falta1.html'), encoding='utf-8').read()
    corpo = ''.join(f'<p style="margin:0 0 16px 0;">{p}</p>' for p in pars)
    b = b.replace('>Falta 1 dia · Seminário<', f'>{selo}<').replace('%FIRSTNAME%, falta 1 dia para o Seminário!', titulo)
    b = re.sub(r'(<td class="pad sans" style="padding:28px 40px 0 40px;[^>]*>).*?(</td></tr>)', lambda m: m.group(1) + corpo + m.group(2), b, count=1, flags=re.S)
    b = b.replace('https://sndflw.com/i/jornadarevolucao', link).replace('👉 Entrar no grupo do Seminário', botao)
    return b.replace('07, 08 e 09/12, às 19h30: o Seminário da Jornada da Revolução Patrimonial.', 'Hoje, 19h30: nova oportunidade de assistir ao Seminário')
for p in PECAS: open(os.path.join(HT, f'dia4_{p[0]}.html'), 'w').write(html(*p[4:]))
if sys.argv[1:] not in (['teste'], ['agendar']): sys.exit(print('html ok'))
AG = sys.argv[1:] == ['agendar']  # ordem do MP 10/12 ~16h: 'já mande com o link'
K = open(os.path.expanduser('~/.config/activecampaign/api_key_alp')).read().strip(); U = open(os.path.expanduser('~/.config/activecampaign/api_url_alp')).read().strip().rstrip('/')
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
Ls = '6'
for arq, quando, nome, assunto, *_ in PECAS:
    m = v1('message_add', {'format': 'html', 'subject': assunto, 'fromemail': 'contato@alimapires.com.br', 'fromname': 'Alessandro Lima Pires', 'reply2': 'contato@alimapires.com.br',
                           'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': open(os.path.join(HT, f'dia4_{arq}.html')).read(), f'p[{Ls}]': Ls})['id']
    c = v1('campaign_create', {'type': 'single', 'name': f'[jrp-07-2026-12] {nome}' + ('' if AG else ' · TESTE'), 'status': '1' if AG else '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': quando if AG else '2026-12-31 23:59:00', f'p[{Ls}]': Ls, f'm[{m}]': '100'})['id']
    t = v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': c, 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message')
    print(json.dumps({'peca': nome, 'rascunho': c, 'mensagem': m, 'teste': t}, ensure_ascii=False), flush=True)
