"""tipo: script · atualizado: 2026-11-27
Docs das copies do HT34 no padrão (título, link, prévia, arte, copy; e-mail com prévia e HTML).
Fonte única do texto: copy/ht34-mensagens.md (plano da oferta direta, Arthur, 27/11). Nada é enviado.
Uso: <python com playwright> docs_copies.py <saida>   -> <saida>/<id>.html (doc) e docs.json (lista para subir no Drive)
As artes (opção A de cada pasta do Arthur, cópia pública na pasta 01.4.2 do HT34) ficam em <saida>/../art/aN.jpg."""
import os, re, sys, json, html, base64, hashlib
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); MD = open(D + '/../copy/ht34-mensagens.md', encoding='utf8').read()
B = [m.group(1).rstrip('\n') for m in re.finditer(r'```\n(.*?)```', MD, re.S)]  # blocos de texto, na ordem do plano
CP = {k: re.search(r"\*\*%s · [^*]*:\*\* \"(.*?)\"\n" % k, MD).group(1) for k in ('C1', 'C2', 'E1', 'E2', 'E3', 'E4', 'E5')}
ENQ = ['Conseguir o cliente', 'Cobrar o preço certo', 'Montar a holding (contrato e integralização)', 'Entregar e manter o cliente depois', 'Ainda estou começando']
# [CONEXÃO] por conjunto de grupos (seção 4 do plano). "aula" virou "live", como na O1 enviada (regra: copy sem "aula")
CON = [('HT (Holding Total antigos, 25/09, Fev/26, 23/08)', 'Meus amigos, vocês já passaram três dias comigo numa edição da imersão.'),
       ('LEAD (Grupos antigos de leads, Segredos, Webinários)', 'Meus amigos, vocês entraram neste grupo em um dos meus eventos sobre holding familiar.'),
       ('LEAD · Black (BF26 Live 03/11)', 'Meus amigos, vocês entraram neste grupo para a minha live de 03/11.'),
       ('LEAD · Consultoria e Técnicas de captação', 'Meus amigos, vocês estiveram comigo numa das minhas lives sobre holding familiar.'),
       ('MISTO (A PORTA DO ITBI, Imersão de setembro)', 'Meus amigos, se você já garantiu o seu ingresso, este aviso é para quem ainda não garantiu.')]
CONX = {'HT': CON[0][1], 'LEAD': CON[1][1], 'MISTO': CON[4][1]}
U = 'https://o.holdingtotal.com.br/'
ART = {n: ('https://drive.google.com/file/d/%s/view' % i, 'https://drive.google.com/drive/folders/%s' % f) for n, i, f in (
    ('a1', '1XaXXjUpxjSK5ozoInpIA-64SakCz23Hg', '1X5K4JMlw7X6EaTdamCfa4IdmCIj9ijwh'), ('a2', '1mnOeOav4YMU5qzWdroJ4pTCGLPZFByWv', '1j18hTgpmimXAhoES8K_jTiXuKgqVJM2G'),
    ('a3', '1IuXOQL4VZrLMQNmXWpC9oeu9aE7Uk_Yc', '1_kQ-eY875llme9EuOiormUL7VaJejRvz'), ('a4', '1Atw2Crue17Y4rkgmJJfHd-zEtcA-LTuB', '1rzV9t005l70svBiL56j8t17ZrYNlxWO6'),
    ('a5', '1U7e1VY10F2ZooKfgDP0Nsqg6_W9iJaPS', '1tN8O_G8kRN_EGcehIqaFREti2EWiIKRB'), ('a6', '1W9k4OOPaJdM6yvppPk4A9Fc1uV2fUuip', '14iIx88blUPxwAVHqaGlJoZpGVlYKoiZX'))}
ASS = {n: re.search(r'### O%d .*?\n\nAssunto(?: do e-mail)?: (.*?)\n' % n, MD, re.S).group(1) for n in range(1, 8)}
CORPO = {1: B[0], 2: B[2], 3: B[3], 4: B[4], 5: B[5], 6: B[6]}
TEMA = {1: 'os dois eventos, imersão + Congresso até 10/12', 2: 'as 5 perguntas antes de responder sobre ITBI', 3: 'o erro que cabe numa linha do contrato', 4: 'quem ensina; faltam 6 dias', 5: 'faltam 2 dias', 6: 'último dia'}
GH = {1: ('27/11', '12h30', 7), 2: ('29/11', '12h30', 11), 3: ('02/12', '12h30', 20), 4: ('04/12', '19h30', 27), 5: ('08/12', '12h30', 36), 6: ('10/12', '09h00', 41)}
EH = {1: ('27/11', '12h30'), 2: ('29/11', '12h30'), 3: ('02/12', '12h00'), 4: ('04/12', '19h30'), 5: ('08/12', '12h00'), 6: ('10/12', '09h00'), 7: ('10/12', '20h00')}
REV = {2: 'Conteúdo técnico (ITBI): o Prof. Marcio revisa antes do envio (regra do plano).', 3: 'Conteúdo técnico (integralização): o Prof. Marcio revisa antes do envio (regra do plano).'}

e = lambda t: html.escape(str(t), quote=False)
def wpp(t): return re.sub(r'(https?://\S+|\[[A-ZÁÉÍÓÚÂÊÔÃÕÇ ]+[^\]]*\])', r'<span class=lk>\1</span>', re.sub(r'\*([^*\n]+)\*', r'<b>\1</b>', e(t))).replace('\n', '<br>')

# ---------- prévias (como a pessoa recebe) ----------
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{background:#fff;font-family:-apple-system,'Helvetica Neue',Arial,sans-serif}#t{width:430px;background:#efeae2;overflow:hidden}.ba{display:flex;align-items:center;gap:11px;background:#075e54;color:#fff;padding:13px 14px}.av{width:40px;height:40px;border-radius:50%;background:#fb7d04;display:flex;align-items:center;justify-content:center;font-weight:700}.no{font-weight:600;font-size:15.5px;line-height:1.2}.su{font-size:12px;opacity:.85;margin-top:2px}.ch{padding:14px 12px 18px;background:#efeae2 radial-gradient(#e2dccf 1px,transparent 1px) 0 0/18px 18px}.di{margin:0 auto 10px;width:max-content;background:#e1f2fb;color:#54656f;font-size:12px;padding:4px 10px;border-radius:8px}.ms{background:#fff;border-radius:0 10px 10px 10px;max-width:372px;padding:4px;box-shadow:0 1px .5px rgba(0,0,0,.13)}.ms img{width:100%;display:block;border-radius:7px}.tx{padding:7px 8px 2px;font-size:14.5px;line-height:1.4;color:#111b21}.ho{text-align:right;font-size:11px;color:#8696a0;padding:0 8px 3px}.qu{font-size:13px;font-weight:600;color:#c2410c;padding:4px 8px 2px}.lk{color:#027eb5}.pp{line-height:1.4}.po{padding:6px 8px}.po b{display:block;font-size:14.5px;margin-bottom:4px;color:#111b21;font-weight:600}.po small{display:block;color:#8696a0;font-size:12px;margin-bottom:8px}.op{display:flex;align-items:center;gap:9px;padding:7px 0;font-size:14px;color:#111b21;border-top:1px solid #f0f2f5}.op i{width:18px;height:18px;border:2px solid #8696a0;border-radius:50%}.vv{text-align:center;color:#027eb5;font-size:14px;padding:9px 0 3px;border-top:1px solid #f0f2f5}"""
def gr(corpo, img='', nome='Grupos antigos do Prof. Marcio', hora='', poll=None):
    cab = f'<div class=ba><div class=av>M</div><div><div class=no>{e(nome)}</div><div class=su>Só administradores enviam mensagens</div></div></div>'
    m = f'<div class=qu>~ Prof. Marcio</div>' + (f'<img src="{img}">' if img else '')
    if poll: m += f'<div class=po><b>{e(corpo)}</b><small>Selecione uma opção</small>' + ''.join(f'<div class=op><i></i>{e(o)}</div>' for o in poll) + '<div class=vv>Ver votos</div></div>'
    else: m += '<div class=tx>' + '<div class=pp>&nbsp;</div>'.join(f'<div class=pp>{wpp(x)}</div>' for x in corpo.split(chr(10) * 2)) + '</div>'
    return cab + f'<div class=ch><div class=di>HOJE</div><div class=ms>{m}<div class=ho>{hora}</div></div></div>'
def caixa(ass, pre, corpo, hora):
    F = 'font-family:Arial,Helvetica,sans-serif;'; c = re.search(r'<body[^>]*>(.*)</body>', corpo, re.S)[1].replace('%FIRSTNAME%', 'Maria').replace('%UNSUBSCRIBELINK%', '#')
    return (f'<div style="padding:18px 22px;border-bottom:1px solid #e5e5e5;{F}"><div style="font-size:19px;font-weight:700;color:#202124;margin-bottom:11px">{e(ass)}</div>'
            f'<div style="display:flex;gap:10px;align-items:center"><div style="width:38px;height:38px;border-radius:50%;background:#fb7d04;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700">M</div>'
            f'<div><div style="font-size:14px;color:#202124"><b>Prof. Marcio</b></div><div style="font-size:12px;color:#5f6368">para mim · {hora}</div></div></div>'
            f'<div style="margin-top:10px;font-size:12.5px;color:#5f6368">Prévia na caixa de entrada: {e(pre)}</div></div>{c}')

# ---------- e-mail (HTML para o ActiveCampaign, no modelo dos e-mails do Prof. Marcio) ----------
def email_html(ass, pre, texto, link, botao='GARANTIR O MEU INGRESSO'):
    ps = [p.strip() for p in texto.split('\n\n') if p.strip()]
    ps = [p for p in ps if p not in ('[CONEXÃO]',) and not p.startswith('[LINK') and not p.startswith('https://')]
    ass_ = [p for p in ps if p.startswith('Forte abraço')]; ps = [p for p in ps if not p.startswith('Forte abraço')]
    td = lambda p: f'<tr><td style="padding:0 0 18px 0;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.6;color:#1B1E23">{e(p).replace(chr(10), "<br>")}</td></tr>'
    corpo = td('Olá, %FIRSTNAME%.') + ''.join(td(p) for p in ps if not p.startswith('Olá'))
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(ass)}</title></head>
<body style="margin:0;padding:0;background:#FFFFFF">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">{e(pre)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#FFFFFF">
<tr><td align="center" style="padding:0">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#FFFFFF">
<tr><td style="height:6px;background:#E8700A;font-size:0;line-height:0">&nbsp;</td></tr>
<tr><td style="padding:32px 32px 8px 32px;font-family:Arial,Helvetica,sans-serif">
  <div style="font-size:15px;font-weight:bold;color:#1B1E23">Prof. Marcio Carvalho de Sá</div>
  <div style="font-size:12px;letter-spacing:2px;color:#6B7079;margin-top:4px">IMERSÃO HOLDING TOTAL · 18 A 20/12</div>
</td></tr>
<tr><td style="padding:28px 32px 0 32px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
{corpo}
</table></td></tr>
<tr><td align="center" style="padding:10px 32px 10px 32px">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
  <tr><td align="center" bgcolor="#E8700A" style="border-radius:12px;background:#E8700A;box-shadow:0 6px 0 #B5560A">
    <a href="{link}" target="_blank" style="display:block;padding:22px 20px;font-family:Arial,Helvetica,sans-serif;font-size:20px;font-weight:bold;letter-spacing:1px;color:#FFFFFF;text-decoration:none">{botao} &rarr;</a>
  </td></tr></table>
</td></tr>
<tr><td style="padding:24px 32px 0 32px;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.6;color:#1B1E23">Forte abraço,<br><b>Prof. Marcio</b></td></tr>
<tr><td style="padding:36px 32px 32px 32px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.6;color:#9A9EA6;border-top:1px solid #EEEBE6">
  Você recebe este e-mail porque participou de um evento do Prof. Marcio. <a href="%UNSUBSCRIBELINK%" style="color:#9A9EA6">Não quero mais receber</a>.
</td></tr>
</table></td></tr></table>
</body></html>"""

def troca(t, con, link): return t.replace('[CONEXÃO]', con).replace('[LINK O1]', link).replace('[LINK O2]', link).replace('[LINK O3]', link).replace('[LINK O4]', link).replace('[LINK O5]', link).replace('[LINK O6]', link).replace('[LINK O7]', link).replace('[LINK MP]', link)
def pre_de(t):  # pré-cabeçalho: a primeira frase do próprio texto (sem copy nova)
    p = [x for x in t.split('\n\n') if x.strip() and not x.startswith(('[CONEXÃO]', 'Olá'))][0]
    return re.split(r'(?<=[.:?])\s', p)[0][:110]

# ---------- peças ----------
P = []  # cada uma: id, canal, fase, titulo, aba, linha, link, quando, publico, status, antes, previas[(rotulo, tipo, dados)], arte, copy[(rotulo, texto)], email{ass,pre,html}
def peca(**k): P.append(k)
for n in range(1, 7):
    d, h, ln = GH[n]; a = 'a%d' % n; t = CORPO[n] if n > 1 else B[0]
    vs = [('Versão HT', B[1] if n == 1 else t, 'HT', f'{U}ht34-o{n}-ht'), ('Versão LEAD', t, 'LEAD', f'{U}ht34-o{n}-lead'), ('Versão MISTO', t, 'MISTO', f'{U}ht34-o{n}-misto')]
    pv = [(r + f' · {U[8:]}ht34-o{n}-{k.lower()}', 'grupo', {'corpo': troca(x, CONX[k], l), 'img': a, 'hora': h.replace('h', ':')}) for r, x, k, l in vs[:2]]
    cp = [('Versão LEAD e MISTO (troque [CONEXÃO] pela linha do conjunto, abaixo)' if n > 1 else 'Versão LEAD e MISTO (O1)', t)] + ([('Versão HT (O1: troca o segundo parágrafo)', B[1])] if n == 1 else [])
    if n == 1: cp.append(('Versão MP (segurada: falta o link de inscrição com isenção)', B[8])); pv.append(('Versão MP · link a definir', 'grupo', {'corpo': B[8], 'img': '', 'hora': '12:30'}))
    if n == 2: cp.append(('Versão MP', B[11])); pv.append(('Versão MP · o.holdingtotal.com.br/ht34-o2-mp', 'grupo', {'corpo': B[11], 'img': '', 'hora': '12:30'}))
    antes = ['O1 já saiu em 27/11, 12h30 (42.473 participantes, 9 campanhas). Este doc é o registro do que foi enviado.'] if n == 1 else \
            [REV.get(n, ''), f'Links ht34-o{n}-ht, -lead e -misto: conferir no Switchy antes do envio.', 'Arte: o Arthur fez 4 opções (pasta abaixo); a prévia usa a opção A até ele escolher.'] + \
            ([] if n == 2 else ['MP: versão MP desta onda ainda não foi escrita (só a arte A%d-MP no plano).' % n])
    peca(id=f'grupo-o{n}', canal='GRUPO', fase='OFERTA DIRETA', titulo=f'O{n} · {TEMA[n]}', aba='GRUPO', linha=ln, link=' · '.join(f'{U}ht34-o{n}-{s}' for s in ('ht', 'lead', 'misto')) + (' · MP: o.holdingtotal.com.br/ht34-o2-mp' if n == 2 else ''),
         quando=f'{d}/2026 · {h} · SendFlow', publico='HT, LEAD, MISTO' + (' + MP (versão MP)' if n <= 2 else ' (+ MP quando houver versão MP)'), status='ENVIADO' if n == 1 else 'PENDENTE',
         antes=[x for x in antes if x], previas=pv, arte=a, copy=cp, conexao=True)
peca(id='grupo-28-09h', canal='GRUPO', fase='OFERTA DIRETA', titulo='Útil: os 5 documentos antes da primeira reunião', aba='GRUPO', linha=9, link='sem link (curto de valor)', quando='28/11/2026 · 09h00 · SendFlow',
     publico='HT, LEAD, MISTO', status='PENDENTE', antes=['Conteúdo técnico: o Prof. Marcio revisa antes do envio (regra do plano).'], previas=[('Grupo', 'grupo', {'corpo': B[9], 'hora': '09:00'})], arte='', copy=[('Mensagem', B[9])])
peca(id='grupo-28-19h30', canal='GRUPO', fase='OFERTA DIRETA', titulo='Enquete: a maior dificuldade com holding', aba='GRUPO', linha=10, link='sem link (enquete nativa do WhatsApp, uma resposta só)', quando='28/11/2026 · 19h30 · SendFlow',
     publico='HT, LEAD, MISTO', status='PENDENTE', antes=['Testar antes num grupo travado ("só admin fala") se o participante consegue votar.'], previas=[('Enquete', 'grupo', {'corpo': B[10], 'poll': ENQ, 'hora': '19:30'})], arte='',
     copy=[('Pergunta', B[10]), ('Opções (uma resposta só)', '\n'.join('- ' + o for o in ENQ))])
FR = re.search(r'Frase por opção \(o Prof. Marcio valida\):\n(.*?)\n\n', MD, re.S).group(1)
peca(id='grupo-29-19h30', canal='GRUPO', fase='OFERTA DIRETA', titulo='Resultado da enquete', aba='GRUPO', linha=12, link='sem link', quando='29/11/2026 · 19h30 · SendFlow', publico='HT, LEAD, MISTO', status='PENDENTE',
     antes=['Às 18h, somar os votos de todos os grupos no SendFlow e trocar os campos entre colchetes.', 'Melhor ainda: áudio de até 1 minuto do Prof. Marcio com a mesma ideia, e o texto vai junto.', 'As frases por opção o Prof. Marcio valida.'],
     previas=[('Grupo (com os campos ainda por trocar)', 'grupo', {'corpo': B[12], 'hora': '19:30'})], arte='', copy=[('Mensagem', B[12]), ('Frase por opção (vai no lugar de [FRASE DA OPÇÃO MAIS VOTADA])', FR.replace('**', ''))])
CH = {'C1': ('10/12', '19h00', 47), 'C2': ('11/12', '08h30', 48), 'E1': ('17/12', '19h00', 49), 'E2': ('18/12', '08h30', 50), 'E3': ('18/12', '09h50', 51), 'E4': ('19/12', '08h30', 52), 'E5': ('20/12', '08h30', 53)}
CT = {'C1': 'o seu ingresso do Congresso', 'C2': 'hoje começa o Congresso', 'E1': 'amanhã às 10h começa a imersão', 'E2': 'hoje às 10h', 'E3': 'a sala está aberta', 'E4': 'dia 2', 'E5': 'último dia'}
for k, (d, h, ln) in CH.items():
    lk = '[LINK DO CONGRESSO]' if k.startswith('C') else '[LINK DO ZOOM]'
    antes = [f'Falta {lk} (a receber).'] + (['Falta o horário do Congresso ([HORA]).'] if k in ('C1', 'C2') else []) + (['Horário das 10h às 18h e câmera aberta vêm do HT33: confirmar no HT34.'] if k == 'E1' else []) + (['"Dia de fechar o contrato" depende da grade do Prof. Marcio.'] if k == 'E4' else [])
    peca(id='grupo-' + k.lower(), canal='GRUPO', fase='COMPRADORES', titulo=f'{k} · {CT[k]}', aba='GRUPO', linha=ln, link=lk, quando=f'{d}/2026 · {h} · SendFlow', publico='Compradores HT34 (grupo holding-total-2026-12)', status='PENDENTE',
         antes=antes, previas=[('Grupo dos compradores', 'grupo', {'corpo': CP[k], 'hora': h.replace('h', ':'), 'nome': 'Imersão Holding Total 34'})], arte='', copy=[('Mensagem', CP[k])])
for n in range(1, 8):
    d, h = EH[n]; t = CORPO.get(n, B[7]); ass = ASS[n]
    vs = [('HT', B[1], f'{U}ht34-o1-ht-em'), ('LEAD', B[0], f'{U}ht34-o1-lead-em')] if n == 1 else [('', t, f'{U}ht34-o{n}-e')]
    em = []
    for r, x, l in vs:
        pre = pre_de(x); hh = email_html(ass, pre, x, l); em.append((r, pre, hh, l))
    antes = (['O e-mail da O1 está PENDENTE na planilha, mas a O1 do grupo já saiu às 12h30: confirmar se vai sair.'] if n == 1 else [f'Link ht34-o{n}-e: a criar (página nova do HT34).']) + ([REV[n]] if n in REV else []) + \
            (['Falta o horário do Congresso ([HORA]).'] if n == 7 else []) + ['Pré-cabeçalho: primeira frase do próprio texto (o plano não traz um); trocar se o Arthur quiser outro.']
    peca(id=f'email-o{n}', canal='E-MAIL', fase='OFERTA DIRETA', titulo=f'O{n} · {ass}', aba='E-MAIL', linha=6 + n, link=' · '.join(x[3] for x in em), quando=f'{d}/2026 · {h} · ActiveCampaign',
         publico='Base do AC (sem Acelera, Seminário, compradores HT33/HT34, THB)', status='PENDENTE', antes=antes, previas=[(('Versão ' + r + ' · ' if r else '') + 'e-mail aberto', 'mail', {'ass': ass, 'pre': pre, 'html': hh, 'hora': h.replace('h', ':')}) for r, pre, hh, l in em],
         arte='a%d' % n if n <= 6 else '', copy=[(('Versão ' + r if r else 'Texto'), x) for r, x, l in vs], email=[{'versao': r, 'ass': ass, 'pre': pre, 'html': hh} for r, pre, hh, l in em])

# ---------- render e doc ----------
def b64(p): return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def main(O):
    from playwright.sync_api import sync_playwright
    os.makedirs(O + '/prev', exist_ok=True); AR = os.path.abspath(O + '/../art'); out = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell')
        pg = b.new_page(viewport={'width': 640, 'height': 900}, device_scale_factor=2)
        for p in P:
            imgs = []
            for j, (rot, tipo, dd) in enumerate(p['previas']):
                w = 640 if tipo == 'mail' else 430
                corpo = caixa(dd['ass'], dd['pre'], dd['html'], dd['hora']) if tipo == 'mail' else gr(dd['corpo'], ('file://%s/%s.jpg' % (AR, dd['img'])) if dd.get('img') else '', dd.get('nome', 'Grupos antigos do Prof. Marcio'), dd.get('hora', ''), dd.get('poll'))
                f = f'{O}/prev/{p["id"]}-{j}.html'; open(f, 'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body><div id=t style="width:{w}px{";background:#fff" if tipo == "mail" else ""}">{corpo}</div>')
                pg.goto('file://' + f); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(120)
                hgt = pg.evaluate("Math.ceil(document.getElementById('t').getBoundingClientRect().height)")
                lim = 1100 if tipo == 'mail' else 820; cortes = sorted(set(pg.evaluate("[...document.querySelectorAll('#t tr,#t .ms,#t .ms img,#t .pp')].map(x=>Math.ceil(x.getBoundingClientRect().bottom))") + [hgt]))
                y, k, partes = 0, 0, []
                while y < hgt:
                    f2 = hgt if hgt - y <= lim else max([c for c in cortes if y + 200 < c <= y + lim] or [y + lim]); k += 1
                    jp = f'{O}/prev/{p["id"]}-{j}-{k}.jpg'; pg.screenshot(path=jp, type='jpeg', quality=82, full_page=True, clip={'x': 0, 'y': y, 'width': w, 'height': f2 - y}); partes.append((jp, w, f2 - y)); y = f2
                os.remove(f); imgs.append((rot, partes))
            out.append(doc(p, imgs, AR, O))
        b.close()
    json.dump(out, open(O + '/docs.json', 'w'), ensure_ascii=False, indent=1); print(len(out), 'docs em', O)

def doc(p, imgs, AR, O):
    H = [f'<h1>HT34 · {e(p["canal"])} · {e(p["quando"].split(" · ")[0][:5])} {e(p["quando"].split(" · ")[1])} · {e(p["titulo"])}</h1>',
         f'<p><b>Link:</b> {e(p["link"])}</p>', f'<p><b>Quando:</b> {e(p["quando"])} · <b>Para quem:</b> {e(p["publico"])} · <b>Status:</b> {e(p["status"])} (aba {p["aba"]}, linha {p["linha"]})</p>']
    if p['antes']: H.append('<p><b>Antes de enviar:</b></p><ul>' + ''.join(f'<li>{e(x)}</li>' for x in p['antes']) + '</ul>')
    H.append('<h2>Prévia</h2>')
    for rot, partes in imgs:
        H.append(f'<p><i>{e(rot)}</i></p>')
        for jp, w, h in partes:
            ww = 420 if w == 640 else 330; H.append(f'<p><img src="{b64(jp)}" width="{ww}" height="{round(h * ww / w)}"></p>')
    if p['arte']:
        v, pa = ART[p['arte']]; H.append('<h2>Arte</h2>' + f'<p><img src="{b64(AR + "/" + p["arte"] + ".jpg")}" width="300" height="375"></p>' + f'<p>Arte {p["arte"].upper()} (opção A): {v}<br>Opções do Arthur: {pa}</p>')
    H.append('<h2>Copy</h2>')
    for rot, t in p['copy']: H.append(f'<h3>{e(rot)}</h3>' + ''.join(f'<p>{e(x).replace(chr(10), "<br>")}</p>' for x in t.split('\n\n')))
    if p.get('conexao'): H.append('<h3>[CONEXÃO]: primeira linha por conjunto de grupos</h3><ul>' + ''.join(f'<li><b>{e(a)}:</b> {e(b)}</li>' for a, b in CON) + '<li><b>MP:</b> versão MP inteira, sem [CONEXÃO]</li><li><b>CNHF AGO26:</b> fora até o Arthur confirmar</li></ul>')
    for m in p.get('email', []):
        H.append(f'<h2>E-mail{" · versão " + m["versao"] if m["versao"] else ""}</h2><p><b>Assunto:</b> {e(m["ass"])}<br><b>Pré-cabeçalho:</b> {e(m["pre"])}<br><b>Remetente:</b> Prof. Marcio</p><h3>HTML (colar no ActiveCampaign)</h3>'
                 + ''.join(f'<p style="font-family:Courier New,monospace;font-size:8pt;margin:0">{e(l) or "&nbsp;"}</p>' for l in m['html'].split('\n')))
    f = f'{O}/{p["id"]}.html'; open(f, 'w').write('<html><head><meta charset="utf-8"></head><body>' + ''.join(H) + '</body></html>')
    if p.get('email'):
        for m in p['email']: open(f'{O}/{p["id"]}{"-" + m["versao"].lower() if m["versao"] else ""}.email.html', 'w').write(m['html'])
    nome = f'{p["quando"][:5].replace("/", "-")} {p["quando"].split(" · ")[1]} · {p["titulo"]}'
    return {'id': p['id'], 'arquivo': f, 'sha': hashlib.sha256(open(f, 'rb').read()).hexdigest(), 'nome': nome, 'canal': p['canal'], 'fase': p['fase'], 'aba': p['aba'], 'linha': p['linha']}

if __name__ == '__main__': main(os.path.abspath(sys.argv[1]))
