"""tipo: script · atualizado: 2026-12-10
Adiamento do Congresso (11-13/12 -> 15-17/01/2027): copies, e-mails, prévias e o doc da proposta. Não envia nada.
Datas, horários e isenção até 14/01: página timeholdingbrasil.com.br/congresso/ (lida em 10/12).
Uso: python3 -I gera.py <pasta de saida das prévias e do doc>   |   python3 -I gera.py --links   (cria os links no Switchy)"""
import base64, html, json, os, re, subprocess, sys, urllib.parse, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); DOM = 'o.timeholdingbrasil.com.br'; TAG = 'congresso-thb-2026-12'
NOME = '1º Congresso Online de Estruturação Patrimonial e de Negócios'
LINKS = {  # slug: (source, medium, content, term)
    'comunicado-do-congresso-ap': ('infobip', 'api', 'adiamento', 'todos'),
    'comunicado-do-congresso-e': ('activecampaign', 'email', 'adiamento', 'todos'),
    'comunicado-do-congresso-g': ('sendflow', 'grupo', 'adiamento', 'todos'),
}
L = lambda s: f'https://{DOM}/{s}'
P = [  # uma peça por canal, a mesma para inscritos e não inscritos (ordem dele, 10/12)
 ('GRUPO', 'GRUPO', 'hoje, 10/12, 16h57', 'Grupos do Congresso (516 pessoas) e grupos do Time Holding Brasil', 'R$ 0', '', '',
  f"""🚨 *COMUNICADO URGENTE*

O {NOME} foi adiado para os dias *15, 16 e 17 de janeiro de 2027*.

Veja as novas datas e faça a sua inscrição aqui: {L('comunicado-do-congresso-g')}

Se você já se inscreveu, a sua inscrição continua valendo. Se ainda não se inscreveu, aproveite: a isenção agora vai até 14/01.

Prof. Marcio Carvalho de Sá""", '', 'comunicado-do-congresso-g', 1),
 ('API', 'API', 'hoje, 10/12, 16h57', 'Todos com celular: ~8.824, sem quem tocou em Sair', 'até R$ 706', '', '',
  f"""Olá, {{{{1}}}}. Comunicado sobre o {NOME}: o evento, que seria nos dias 11, 12 e 13 de dezembro, foi adiado para os dias 15, 16 e 17 de janeiro de 2027.

Se você já se inscreveu, a sua inscrição continua valendo. Se ainda não se inscreveu, o prazo da sua isenção agora vai até 14/01.

Para ver as novas datas ou fazer a sua inscrição, use o botão abaixo.

Prof. Marcio Carvalho de Sá""", 'Ver datas e inscrição', 'comunicado-do-congresso-ap', 2),
 ('E-MAIL', 'E-MAIL', 'hoje, 10/12, 16h57', 'Todos com e-mail: 7.844', 'R$ 0',
  'Comunicado urgente: o Congresso foi adiado', 'As novas datas são 15, 16 e 17 de janeiro.',
  f"""Olá, %FIRSTNAME%.

Eu te escrevo para avisar que o {NOME}, que seria nos dias 11, 12 e 13 de dezembro, foi adiado para os dias **15, 16 e 17 de janeiro de 2027**.

Se você já se inscreveu, a sua inscrição continua valendo e você não precisa fazer mais nada.

Se ainda não se inscreveu, o prazo da sua isenção agora vai até **14/01**. Faça a sua inscrição no botão abaixo.""", 'Ver datas e inscrição', 'comunicado-do-congresso-e', 2),
]
GN = 'Congresso Online 15 a 17/01 · Time Holding Brasil'
GD = """Grupo oficial do 1º Congresso Online de Estruturação Patrimonial e de Negócios, realização do Time Holding Brasil.

NOVAS DATAS: 15, 16 e 17 de janeiro de 2027.

O link da sala e os avisos da organização são enviados aqui. Pode silenciar o grupo, mas não saia dele."""
e = lambda t: html.escape(t, quote=False)
def email(p, arte):
    S = 'font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:25px;color:#1D1D1B'
    corpo = ''.join(f'<p style="margin:0 0 16px 0;{S}">' + re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e(x)) + '</p>' for x in p[7].split('\n\n'))
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      f'<title>{e(p[5].replace("%FIRSTNAME%, ", ""))}</title></head><body style="margin:0;padding:0;background:#f6f4f1">'
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f6f4f1"><tr><td align="center" style="padding:24px 12px">'
      '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff">'
      f'<tr><td><img src="{arte}" width="600" alt="Comunicado urgente do Time Holding Brasil" style="display:block;width:100%;height:auto;border:0"></td></tr>'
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
           '<h2>Para confirmar antes de enviar</h2><p>1. A inscrição de quem já se inscreveu continua valendo para janeiro (as três mensagens dizem isso).</p><p>2. Quais grupos do Time Holding Brasil recebem a mensagem.</p>'
           f'<h2>Arte</h2><p><img src="{b64(O + "/arte1.jpg")}" width="380"></p><p><img src="{b64(O + "/arte2.jpg")}" width="480"></p>')
    for p in P:
        doc += f'<h2>{p[1]} · {p[2]}</h2><p><b>Para quem:</b> {e(p[3])}<br><b>Custo:</b> {p[4]}<br><b>Link:</b> {L(p[9])}' + (f'<br><b>Assunto:</b> {e(p[5])}<br><b>Prévia:</b> {e(p[6])}' if p[5] else '') + (f'<br><b>Botão:</b> {p[8]}' if p[8] else '') + '</p>'
        doc += f'<h3>Como a pessoa recebe</h3><p><img src="{b64(O + "/" + p[0] + ".jpg")}" width="{480 if p[1] == "E-MAIL" else 330}"></p><h3>Copy</h3>' + ''.join(f'<p>{e(x)}</p>' for x in p[7].replace('**', '').split('\n\n'))
    doc += f'<h2>Nome e descrição dos 2 grupos do Congresso</h2><p>Hoje os grupos ainda mostram "11 a 13/12".</p><p><b>Nome:</b> {GN}</p>' + ''.join(f'<p>{e(x)}</p>' for x in GD.split('\n\n')) + '</body></html>'
    open(O + '/doc.html', 'w').write(doc); print('doc', len(doc))
