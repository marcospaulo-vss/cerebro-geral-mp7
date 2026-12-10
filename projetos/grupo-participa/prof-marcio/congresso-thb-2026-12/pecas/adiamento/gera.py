"""tipo: script · atualizado: 2026-12-10
Adiamento do Congresso (11-13/12 -> 15-17/01/2027): copies, e-mails, prévias e o doc da proposta. Não envia nada.
Datas, horários e isenção até 14/01: página timeholdingbrasil.com.br/congresso/ (lida em 10/12).
Uso: python3 -I gera.py <pasta de saida das prévias e do doc>   |   python3 -I gera.py --links   (cria os links no Switchy)"""
import base64, html, json, os, re, subprocess, sys, urllib.parse, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); DOM = 'o.timeholdingbrasil.com.br'; TAG = 'congresso-thb-2026-12'
NOME = '1º Congresso Online de Estruturação Patrimonial e de Negócios'
LINKS = {  # slug: (source, medium, content, term)
    'congresso-em-janeiro-ap': ('infobip', 'api', 'adiamento', 'inscritos'),
    'congresso-em-janeiro-e': ('activecampaign', 'email', 'adiamento', 'inscritos'),
    'congresso-em-janeiro-g': ('sendflow', 'grupo', 'adiamento', 'grupo-congresso'),
    'isencao-ate-14-01-ap': ('infobip', 'api', 'adiamento', 'nao-inscritos'),
    'isencao-ate-14-01-e': ('activecampaign', 'email', 'adiamento', 'nao-inscritos'),
    'isencao-ate-14-01-g': ('sendflow', 'grupo', 'adiamento', 'grupos-thb'),
    'hoje-nao-tem-congresso-e': ('activecampaign', 'email', 'lembrete-adiamento', 'inscritos'),
    'hoje-nao-tem-congresso-g': ('sendflow', 'grupo', 'lembrete-adiamento', 'grupo-congresso'),
}
L = lambda s: f'https://{DOM}/{s}'
P = [  # id, canal, quando, público, custo, assunto, pré, texto, botão, slug, arte
 ('G1', 'GRUPO', 'hoje, 10/12, 16h57', 'Grupos #1 e #2 do Congresso (516 pessoas)', 'R$ 0', '', '',
  f"""🚨 *COMUNICADO URGENTE*

O Congresso foi adiado. As novas datas são *15, 16 e 17 de janeiro*, ao vivo pelo Zoom.

Veja os horários de cada dia aqui: {L('congresso-em-janeiro-g')}

Não vai ter sala aberta nos dias 11, 12 e 13 de dezembro. A sua inscrição continua valendo para janeiro, e você não precisa se inscrever de novo.

Continue neste grupo, porque é aqui que eu vou te mandar o link do Zoom.

Se você conhece um colega do Time que ainda não se inscreveu, envie este link para ele. A isenção da inscrição agora vai até 14/01.

Prof. Marcio Carvalho de Sá""", '', 'congresso-em-janeiro-g', 1),
 ('E1', 'E-MAIL', 'hoje, 10/12, 16h57', 'Inscritos (lista 738): 591', 'R$ 0',
  '%FIRSTNAME%, o Congresso foi adiado para janeiro', 'As novas datas são 15, 16 e 17 de janeiro. A sua inscrição continua valendo.',
  f"""Olá, %FIRSTNAME%.

Eu te escrevo para avisar que o {NOME} foi adiado. Ele seria nos dias 11, 12 e 13 de dezembro e agora vai acontecer nos dias **15, 16 e 17 de janeiro de 2027**, ao vivo pelo Zoom.

**A sua inscrição continua valendo.** Você não precisa se inscrever de novo e não paga nada pela mudança.

Anote os novos horários, sempre de Brasília. Na sexta, 15/01, e no sábado, 16/01, a sala abre às 9h e o dia termina às 18h20. No domingo, 17/01, a sala abre às 9h e terminamos às 14h.

Não vai ter sala aberta nesta sexta, sábado e domingo. Eu vou te mandar o link do Zoom por e-mail e WhatsApp antes do dia 15 de janeiro.

Se você conhece um colega do Time que ainda não se inscreveu, encaminhe este e-mail para ele.""", 'Ver as novas datas', 'congresso-em-janeiro-e', 1),
 ('A1', 'API', 'hoje, 10/12, 16h57', 'Inscritos com celular: 586', 'até R$ 47', '', '',
  f"""Olá, {{{{1}}}}. Comunicado sobre a sua inscrição no {NOME}: o evento, que seria nos dias 11, 12 e 13 de dezembro, foi adiado.

As novas datas são 15, 16 e 17 de janeiro de 2027, ao vivo pelo Zoom.

A sua inscrição continua valendo e você não precisa se inscrever de novo. Para ver os horários de cada dia, use o botão abaixo.

Prof. Marcio Carvalho de Sá""", 'Ver as novas datas', 'congresso-em-janeiro-ap', 2),
 ('G2', 'GRUPO', 'hoje, 10/12, 17h57', 'Grupos do Time Holding Brasil (você confirma quais)', 'R$ 0', '', '',
  f"""🚨 *COMUNICADO URGENTE*

O {NOME} foi adiado para *15, 16 e 17 de janeiro*, ao vivo pelo Zoom.

Faça a sua inscrição aqui: {L('isencao-ate-14-01-g')}

Para quem é do Time, o prazo da isenção também mudou. Ele terminava hoje e agora vai até *14/01*. A inscrição custa R$ 997, e você não paga esse valor.

Se você já se inscreveu, a sua inscrição continua valendo para janeiro e você não precisa fazer de novo.

Prof. Marcio Carvalho de Sá""", '', 'isencao-ate-14-01-g', 1),
 ('E2', 'E-MAIL', 'hoje, 10/12, 17h57', 'Não inscritos (listas 759 a 766 e 741): 7.253', 'R$ 0',
  'Comunicado: o Congresso foi adiado para janeiro', 'A isenção da sua inscrição também mudou: agora vai até 14/01.',
  f"""Olá, %FIRSTNAME%.

Eu te escrevo para avisar que o {NOME} foi adiado. Ele seria nos dias 11, 12 e 13 de dezembro e agora vai acontecer nos dias **15, 16 e 17 de janeiro de 2027**, ao vivo pelo Zoom.

**O prazo da sua isenção também mudou.** Ele terminava hoje e agora vai até 14/01. A inscrição custa R$ 997. Membros do Time Holding Brasil, alunos e ex-alunos não pagam esse valor, mas precisam fazer a inscrição dentro do prazo.

A sua inscrição ainda não chegou para mim. Faça agora, porque leva menos de um minuto, e já reserve os três dias na sua agenda de janeiro.""", 'Fazer minha inscrição', 'isencao-ate-14-01-e', 1),
 ('A2', 'API', 'hoje, 10/12, 17h57', 'Não inscritos com celular: ~8.238, sem quem tocou em Sair', 'até R$ 660', '', '',
  f"""Olá, {{{{1}}}}. Comunicado sobre o {NOME}: o evento, que seria nos dias 11, 12 e 13 de dezembro, foi adiado para 15, 16 e 17 de janeiro de 2027, ao vivo pelo Zoom.

O prazo da sua isenção da taxa de inscrição também mudou e agora vai até 14/01.

A sua inscrição ainda não foi feita. Para fazer, use o botão abaixo.

Prof. Marcio Carvalho de Sá""", 'Fazer minha inscrição', 'isencao-ate-14-01-ap', 2),
 ('G3', 'GRUPO', 'sexta, 11/12, 8h27', 'Grupos #1 e #2 do Congresso', 'R$ 0', '', '',
  f"""Bom dia! Hoje seria o primeiro dia do Congresso, e eu passo para te lembrar que ele foi adiado. *A sala do Zoom não vai abrir hoje.*

Eu te espero nos dias *15, 16 e 17 de janeiro*. Reserve as datas na sua agenda: {L('hoje-nao-tem-congresso-g')}

A sua inscrição continua valendo.

Prof. Marcio Carvalho de Sá""", '', 'hoje-nao-tem-congresso-g', 1),
 ('E3', 'E-MAIL', 'sexta, 11/12, 8h27', 'Inscritos (lista 738): 591', 'R$ 0',
  '%FIRSTNAME%, hoje não tem Congresso', 'A sala do Zoom não vai abrir hoje. Eu te espero em 15, 16 e 17 de janeiro.',
  """Bom dia, %FIRSTNAME%.

Hoje seria o primeiro dia do Congresso, e eu passo para te lembrar que ele foi adiado. **A sala do Zoom não vai abrir hoje.**

Eu te espero nos dias 15, 16 e 17 de janeiro de 2027, ao vivo pelo Zoom. A sua inscrição continua valendo e você não precisa fazer mais nada.

Reserve agora os três dias na sua agenda.""", 'Ver as novas datas', 'hoje-nao-tem-congresso-e', 1),
]
GN = 'Congresso Online 15 a 17/01 · Time Holding Brasil'
GD = """Grupo oficial do 1º Congresso Online de Estruturação Patrimonial e de Negócios, realização do Time Holding Brasil.

NOVAS DATAS: 15, 16 e 17 de janeiro de 2027, ao vivo pelo Zoom.

O link da sala e os avisos da organização são enviados aqui. Pode silenciar o grupo, mas não saia dele."""
e = lambda t: html.escape(t, quote=False)
def email(p, arte):
    S = 'font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:25px;color:#1D1D1B'
    corpo = ''.join(f'<p style="margin:0 0 16px 0;{S}">' + re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e(x)) + '</p>' for x in p[7].split('\n\n'))
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      f'<title>{e(p[5].replace("%FIRSTNAME%, ", ""))}</title></head><body style="margin:0;padding:0;background:#f6f4f1">'
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f6f4f1"><tr><td align="center" style="padding:24px 12px">'
      '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff">'
      f'<tr><td><img src="{arte}" width="600" alt="Comunicado urgente: o Congresso foi adiado para 15, 16 e 17 de janeiro, ao vivo pelo Zoom" style="display:block;width:100%;height:auto;border:0"></td></tr>'
      f'<tr><td style="padding:32px">{corpo}<p style="margin:8px 0 24px 0"><a href="{L(p[9])}" target="_blank" style="display:inline-block;background:#d45a05;color:#ffffff;font-family:Arial,Helvetica,sans-serif;font-size:16px;font-weight:700;line-height:18px;text-decoration:none;padding:16px 30px;border-radius:8px">{p[8]}</a></p>'
      f'<p style="margin:0;{S}">Prof. Marcio Carvalho de S&aacute;</p></td></tr></table>'
      '<p style="margin:16px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;color:#6f6a65">Voc&ecirc; recebe este e-mail porque faz parte da comunidade do Time Holding Brasil. '
      '<a href="%UNSUBSCRIBELINK%" style="color:#6f6a65">Descadastrar</a></p></td></tr></table></body></html>')
def previa(p):
    img = 'file://' + D + ('/comunicado-1080.png' if p[10] == 1 else '/comunicado-1200x628.png')
    if p[1] == 'E-MAIL':
        c = email(p, 'file://' + D + '/comunicado-1200x628.png').replace('%FIRSTNAME%', 'Maria')
        cab = f'<div style="background:#fff;padding:18px 24px;border-bottom:1px solid #ddd;font-family:Arial"><div style="font-size:20px;font-weight:700">{e(p[5].replace("%FIRSTNAME%","Maria"))}</div><div style="font-size:13px;color:#666;margin-top:6px"><b style="color:#222">Prof. Marcio Carvalho de Sá</b> · {e(p[6])}</div></div>'
        return re.sub(r'(<body[^>]*>)', lambda m: m[1] + cab, c), 640
    t = re.sub(r'(https?://\S+)', r'<span style="color:#027eb5">\1</span>', re.sub(r'\*([^*\n]+)\*', r'<b>\1</b>', e(p[7].replace('{{1}}', 'Maria')))).replace('\n', '<br>')
    bt = f'<div style="border-top:1px solid #e9edef;text-align:center;color:#027eb5;padding:12px;font-size:15px">↗ {p[8]}</div>' if p[8] else ''
    return (f'<!doctype html><meta charset=utf-8><body style="margin:0;background:#efeae2;padding:18px;font-family:-apple-system,Arial,sans-serif"><div style="background:#fff;border-radius:0 10px 10px 10px;padding:4px;width:390px">'
            f'<img src="{img}" style="width:100%;display:block;border-radius:7px"><div style="padding:8px 9px 10px;font-size:15px;line-height:1.4;color:#111b21">{t}</div>{bt}</div>'), 434
if __name__ == '__main__':
    if '--links' in sys.argv:
        K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
        for s, (a, b, c, d) in LINKS.items():
            q = {'utm_source': a, 'utm_medium': b, 'utm_campaign': TAG, 'utm_content': c, 'utm_term': d, 'sck': '|'.join([a, b, TAG, c, d])}
            body = {'link': {'domain': DOM, 'id': s, 'url': 'https://timeholdingbrasil.com.br/congresso/?' + urllib.parse.urlencode(q), 'title': f'Congresso · {c} · {b} · {d}', 'tags': [TAG]}}
            r = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(body).encode(), method='POST', headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'})
            try: print(s, urllib.request.urlopen(r, timeout=60).status)
            except urllib.error.HTTPError as x: print(s, x.code, x.read()[:200])
        sys.exit()
    O = sys.argv[1]; os.makedirs(O, exist_ok=True); CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    for p in P:
        h, w = previa(p); f = f'{O}/{p[0]}'
        open(f + '.html', 'w').write(h + '<script>onload=()=>{document.title="H"+document.documentElement.scrollHeight}</script>')
        if p[1] == 'E-MAIL': open(f'{D}/email_{p[0]}.html', 'w').write(email(p, '[URL DA ARTE]'))
        base = [CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--user-data-dir={O}/prof', '--virtual-time-budget=3000']
        dom = subprocess.run(base + [f'--window-size={w},400', '--dump-dom', 'file://' + f + '.html'], capture_output=True, text=True).stdout
        alt = int(re.search(r'<title>H(\d+)', dom)[1])
        subprocess.run(base + [f'--window-size={w},{alt}', '--force-device-scale-factor=1.5', f'--screenshot={f}.png', 'file://' + f + '.html'], capture_output=True)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '80', f + '.png', '--out', f + '.jpg'], capture_output=True)
        open(f + '.txt', 'w').write(p[7]); print(p[0], alt, len(p[7]))
    b64 = lambda f, t='jpeg': f'data:image/{t};base64,' + base64.b64encode(open(f, 'rb').read()).decode()
    td = lambda x: f'<td style="border:1px solid #ccc;padding:5px">{x}</td>'
    doc = ('<html><head><meta charset="utf-8"></head><body style="font-family:Arial"><h1>Congresso adiado para 15, 16 e 17 de janeiro · proposta de mensagens</h1>'
           '<p>Proposta para aprovação. Nada foi enviado nem agendado. As datas, os horários e a isenção até 14/01 são os que estão hoje na página do Congresso.</p>'
           '<table style="border-collapse:collapse"><tr>' + ''.join(td(f'<b>{x}</b>') for x in ('Peça', 'Canal', 'Quando', 'Para quem', 'Custo')) + '</tr>'
           + ''.join('<tr>' + ''.join(td(e(p[i])) for i in range(5)) + '</tr>' for p in P) + '</table>'
           '<h2>Para confirmar antes de enviar</h2><p>1. A inscrição de quem já se inscreveu continua valendo para janeiro, sem fazer de novo. As mensagens G1, E1, A1, G2, G3 e E3 dizem isso.</p><p>2. Quais grupos do Time Holding Brasil recebem a G2.</p>'
           f'<h2>Arte</h2><p><img src="{b64(O + "/arte1.jpg")}" width="380"></p><p><img src="{b64(O + "/arte2.jpg")}" width="480"></p>')
    for p in P:
        doc += f'<h2>{p[0]} · {p[1]} · {p[2]}</h2><p><b>Para quem:</b> {e(p[3])}<br><b>Custo:</b> {p[4]}<br><b>Link:</b> {L(p[9])}' + (f'<br><b>Assunto:</b> {e(p[5])}<br><b>Prévia:</b> {e(p[6])}' if p[5] else '') + (f'<br><b>Botão:</b> {p[8]}' if p[8] else '') + '</p>'
        doc += f'<h3>Como a pessoa recebe</h3><p><img src="{b64(O + "/" + p[0] + ".jpg")}" width="{480 if p[1] == "E-MAIL" else 330}"></p><h3>Copy</h3>' + ''.join(f'<p>{e(x)}</p>' for x in p[7].replace('**', '').split('\n\n'))
    doc += f'<h2>Nome e descrição dos 2 grupos do Congresso</h2><p>Hoje os grupos ainda mostram "11 a 13/12".</p><p><b>Nome:</b> {GN}</p>' + ''.join(f'<p>{e(x)}</p>' for x in GD.split('\n\n')) + '</body></html>'
    open(O + '/doc.html', 'w').write(doc); print('doc', len(doc))
