# Gera o controle de mensageria do projeto: controle/api.md e controle/email.md.
# Cada envio aparece por lista: imagem, copy embaixo e o link. Textos dos templates vêm da Infobip; os e-mails, do HTML em pecas/emails.
# Uso (na pasta do projeto): python3 -I pecas/fonte/gera-controle.py <número remetente da Infobip>   (precisa de INFOBIP_API_KEY e INFOBIP_BASE_URL)
import html, json, os, re, subprocess, sys, urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
O = 'https://o.holdingtotal.com.br/'
ZOOM = 'sala no Zoom (link completo, com senha, no botão "Entrar na sala"; fica na aba API da planilha)'

# Uma lista por bloco: (data, hora, peça, template, arte, link, enviados, status)
API = [
    ('Ex-alunos (não inscritos)', 'Infobip final 5211 · tag HT ATM - 19.10 - DISPAROS, sem os inscritos', [
        ('19/10', '20h10', 'R1 · a notícia', 'hm21_r1_u2', 'hm21_r1.jpg', O + 'infobip21', '6.545', 'FEITO'),
        ('20/10', '10h46', 'R2 · a pauta', 'hm21_r2_u1', 'hm21_r2.jpg', O + 'infobip21', '6.774', 'FEITO'),
        ('20/10', '17h27', 'M1 · amanhã, 19h30', 'hm21_m1l_u1', 'hm21_m1.jpg', O + 'atm-marcio-1', '6.698', 'FEITO'),
        ('21/10', '12h00', 'H1 · é hoje', 'hm21_h1_u1', 'hm21_h1.jpg', O + 'atm-marcio-1', '6.667', 'FEITO'),
        ('21/10', '14h00', 'T2 · acesso na página', 'hm21_t2_u1', 'hm21_t2.jpg', O + 'atm-marcio-1', '6.648', 'FEITO'),
        ('21/10', '18h30', 'L1 · falta 1 hora · página de inscrição', 'hm21_insc_l1_u2', 'atm_pagina_l1.jpg', O + 'atm-marcio-1', '6.621', 'AGENDADO'),
    ]),
    ('Compradores Acelera (não inscritos)', 'Infobip final 7946 · tag ATM MARCIO - 10.26 - COMPRADORES ACELERA_v2', [
        ('20/10', '17h27', 'Convite 1', 'atm_ace_c2_u1', 'atm_ace_c1.jpg', O + 'atm-marcio-2', '276', 'FEITO'),
        ('20/10', '20h21', 'Convite 2', 'atm_ace_c3_u1', 'atm_ace_c2.jpg', O + 'atm-marcio-2', '264', 'FEITO'),
        ('21/10', '12h00', 'H1 · é hoje', 'atm_ace_h1_u1', 'atm_ace_h1.jpg', O + 'atm-marcio-2', '253', 'FEITO'),
        ('21/10', '14h00', 'T2 · acesso na página', 'atm_ace_t2_u1', 'atm_ace_t1.jpg', O + 'atm-marcio-2', '245', 'FEITO'),
        ('21/10', '18h30', 'L1 · falta 1 hora · página de inscrição', 'atm_insc_l1_u2', 'atm_pagina_l1.jpg', O + 'atm-marcio-2', '242', 'AGENDADO'),
    ]),
    ('Pré-checkout (não inscritos)', 'Infobip final 7946 · tag ATM MARCIO - 10.26 - PRE-CHECKOUT HM_v2 (metades A e B: teste de arte)', [
        ('20/10', '17h27', 'Convite 1 · A', 'atm_pre_c2_u1', 'atm_pre_c1_a.jpg', O + 'atm-marcio-3', '1.539', 'FEITO'),
        ('20/10', '17h29', 'Convite 1 · B', 'atm_pre_c2_u1', 'atm_pre_c1_b.jpg', O + 'atm-marcio-3', '1.540', 'FEITO'),
        ('20/10', '20h21', 'Convite 2 · A', 'atm_pre_c3_u1', 'atm_pre_c2_a.jpg', O + 'atm-marcio-3', '1.181', 'FEITO'),
        ('20/10', '20h23', 'Convite 2 · B', 'atm_pre_c3_u1', 'atm_pre_c2_b.jpg', O + 'atm-marcio-3', '1.185', 'FEITO'),
        ('21/10', '12h00', 'H1 · A', 'atm_pre_h1_u1', 'atm_pre_h1_a.jpg', O + 'atm-marcio-3', '1.174', 'FEITO'),
        ('21/10', '12h00', 'H1 · B', 'atm_pre_h1_u1', 'atm_pre_h1_b.jpg', O + 'atm-marcio-3', '1.172', 'FEITO'),
        ('21/10', '14h00', 'T2 · A', 'atm_pre_t2_u1', 'atm_pre_t2_a.jpg', O + 'atm-marcio-3', '1.171', 'FEITO'),
        ('21/10', '14h00', 'T2 · B', 'atm_pre_t2_u1', 'atm_pre_t2_b.jpg', O + 'atm-marcio-3', '1.169', 'FEITO'),
        ('21/10', '18h30', 'L1 · falta 1 hora · página de inscrição', 'atm_insc_l1_u2', 'atm_pagina_l1.jpg', O + 'atm-marcio-3', '2.326', 'AGENDADO'),
    ]),
    ('Inscritos (lista 628 do ActiveCampaign + planilha de leads)', 'recebem sempre o link da sala; ex-alunos pelo 5211 (341), Acelera e pré-checkout pelo 7946 (78)', [
        ('21/10', '18h30', 'L1 · falta 1 hora · link da sala', 'hm21_sala_l1_u1 / atm_sala_l1_u1', 'atm_sala_l1.jpg', ZOOM, '419', 'AGENDADO'),
        ('21/10', '19h30', 'L2 · ao vivo · link da sala (só inscritos)', 'hm21_sala_l2_u1 / atm_sala_l2_u1', 'atm_l2.jpg', ZOOM, '419', 'AGENDADO'),
    ]),
    ('Inscritos fora do grupo (recuperação)', 'aba Recuperação da planilha de leads, lida às 18h12 · 160 telefones (5211: 136 · 7946: 24)', [
        ('21/10', '18h13', 'Entre no grupo', 'hm21_grupo_u1 / atm_grupo_u1', 'atm_grupo.jpg', 'https://sndflw.com/i/9NLbrUkpDQ1gTdcne7tX', '160 · R$ 12,56', 'FEITO'),
        ('21/10', '18h30', 'Entre no grupo · 2ª rodada', 'hm21_grupo_u2 / atm_grupo_u2', 'atm_grupo.jpg', 'https://sndflw.com/i/9NLbrUkpDQ1gTdcne7tX', '160', 'AGENDADO'),
    ]),
]

# (lista, [(campanha, quando, arquivo HTML, assunto, enviados, status)])
EMAIL = [
    ('Ex-alunos · lista 633 (não inscritos: link da página atm-marcio-4)', [
        ('3553', '19/10 20h30 · E1', 'hm21_e1_seg-20h30', 'O cronograma da semana: terça e quinta, às 19h30', '5.795', 'FEITO'),
        ('3571', '20/10 12h12 · E1R (quem não abriu, lista 635)', 'hm21_e1r_ter-13h', 'A Holding de 3 células saiu do Sistema', '5.370', 'FEITO'),
        ('3574', '20/10 16h00 · E2', 'hm21_e2_ter-16h', 'Segue igual ou muda tudo?', '5.790', 'FEITO'),
        ('3579', '20/10 20h30 · E3 véspera', 'hm21_e3_ter-20h', 'Amanhã, a esta hora, eu já comecei', '5.786', 'FEITO'),
        ('3592', '21/10 12h03 · é hoje', 'hm21_e4_qua-10h', 'É hoje, às 19h30', '5.773', 'FEITO'),
        ('3593', '21/10 14h00 · acesso na página', 'hm21_e5_qua-14h', 'Hoje, 19h30: o acesso está aqui', '5.768', 'FEITO'),
        ('3594', '21/10 18h30 · falta 1 hora', 'hm21_e6_qua-18h30', 'Daqui a 1 hora eu entro ao vivo', '—', 'AGENDADO'),
        ('3595', '21/10 19h30 · começou', 'hm21_e7_qua-19h30', 'Começou. Ainda dá tempo', '—', 'SUSPENSO (ao vivo só para inscritos)'),
    ]),
    ('Compradores Acelera · lista 636 (não inscritos: página atm-marcio-5)', [
        ('3576', '20/10 18h30 · E1', 'atm_ace_e1_ter-18h30', 'A Holding de 3 células mudou', '264', 'FEITO'),
        ('3596', '21/10 12h03 · é hoje', 'atm_ace_e2_qua-10h', 'É hoje, às 19h30', '264', 'FEITO'),
        ('3597', '21/10 14h00 · acesso na página', 'atm_ace_e3_qua-14h', 'Hoje, 19h30: o acesso está aqui', '264', 'FEITO'),
        ('3598', '21/10 18h30 · falta 1 hora', 'atm_ace_e4_qua-18h30', 'Daqui a 1 hora eu entro ao vivo', '—', 'AGENDADO'),
        ('3599', '21/10 19h30 · começou', 'atm_ace_e5_qua-19h30', 'Começou. Ainda dá tempo', '—', 'SUSPENSO (ao vivo só para inscritos)'),
    ]),
    ('Pré-checkout · lista 637 (não inscritos: página atm-marcio-6)', [
        ('3577', '20/10 18h30 · E1', 'atm_pre_e1_ter-18h30', 'A Holding de 3 células mudou', '2.582', 'FEITO'),
        ('3600', '21/10 12h03 · é hoje', 'atm_pre_e2_qua-10h', 'É hoje, às 19h30', '2.580', 'FEITO'),
        ('3601', '21/10 14h00 · acesso na página', 'atm_pre_e3_qua-14h', 'Hoje, 19h30: o acesso está aqui', '2.578', 'FEITO'),
        ('3602', '21/10 18h30 · falta 1 hora', 'atm_pre_e4_qua-18h30', 'Daqui a 1 hora eu entro ao vivo', '—', 'AGENDADO'),
        ('3603', '21/10 19h30 · começou', 'atm_pre_e5_qua-19h30', 'Começou. Ainda dá tempo', '—', 'SUSPENSO (ao vivo só para inscritos)'),
    ]),
    ('Inscritos · lista 628 [atm-marcio-2026-10] LEADS (link da sala)', [
        ('3618', '21/10 18h30 · falta 1 hora', 'atm_insc_e1_qua-18h30', 'Daqui a 1 hora eu entro ao vivo: o link da sala', '~416', 'AGENDADO'),
        ('3619', '21/10 19h30 · começou', 'atm_insc_e2_qua-19h30', 'Começou. Entre na sala', '~416', 'AGENDADO'),
    ]),
]


ORDEM = ('FEITO', 'AGENDADO', 'SUSPENSO', 'PENDENTE')
REGRA = ('**Regra:** quem se inscreveu recebe sempre o link da sala (Zoom); quem não se inscreveu recebe sempre a página de inscrição. '
         'O "falta 1 hora" vai para todos (cada público com o seu link); o "ao vivo" vai só para os inscritos.')


def ordena(envios, st):
    return sorted(envios, key=lambda e: next(i for i, o in enumerate(ORDEM) if e[st].startswith(o)))


def textos_infobip(remetente):
    key, base = os.environ['INFOBIP_API_KEY'], os.environ['INFOBIP_BASE_URL'].rstrip('/')
    req = urllib.request.Request(f'{base}/whatsapp/2/senders/{remetente}/templates',
                                 headers={'Authorization': 'App ' + key, 'Accept': 'application/json'})
    return {t['name']: t for t in json.load(urllib.request.urlopen(req, timeout=60))['templates']}


def cita(txt):
    return '\n'.join('> ' + l if l else '>' for l in txt.split('\n'))


def gera_api(remetente):
    ts = textos_infobip(remetente)
    out = ['---', 'tipo: controle', 'atualizado: 2026-10-21', '---', '',
           '# Controle de mensageria · API (WhatsApp)', '',
           'Voltar: [[projetos/grupo-participa/prof-marcio/atm-2026-10/README|ATM Marcio]] · outra aba: [[projetos/grupo-participa/prof-marcio/atm-2026-10/controle/email|E-mail]]. '
           'Por lista: o que cada uma recebeu, na ordem. Imagem, copy embaixo e o link. Gerado por `pecas/fonte/gera-controle.py` (texto puxado da Infobip).', '']
    out += [REGRA, '']
    for grupo in ORDEM:
        linhas = [(lista, e) for lista, _, envios in API for e in envios if e[7].startswith(grupo)]
        if not linhas: continue
        out += [f'## {grupo}', '', '| Lista | Envio | Data | Hora | Template | Link | Enviados | Status |', '|---|---|---|---|---|---|---|---|']
        for lista, (d, h, peca, tpl, _, link, n, st) in linhas:
            out.append(f'| {lista} | {peca} | {d} | {h} | `{tpl}` | {"Zoom" if link == ZOOM else link.replace(O, "")} | {n} | {st} |')
        out.append('')
    out += ['# Peça a peça, por lista']
    for lista, origem, envios in API:
        out += ['', f'## {lista}', '', f'Origem: {origem}.']
        for d, h, peca, tpl, arte, link, n, st in ordena(envios, 7):
            tpl = tpl.split(' / ')[0]
            t = ts.get(tpl, {}).get('structure', {})
            bot = ' · '.join(b['text'] for b in t.get('buttons', []))
            out += ['', f'### {d} · {h} · {peca} · {st}', '', f'![{arte}](../pecas/artes/{arte})', '',
                    cita(t.get('body', {}).get('text', '(texto não encontrado na Infobip)')), '',
                    f'- **Template:** `{tpl}` ({ts.get(tpl, {}).get("category", "?")}) · rodapé "{t.get("footer", {}).get("text", "")}" · botões: {bot}',
                    f'- **Link:** {link}', f'- **Enviados:** {n}']
    open(os.path.join(RAIZ, 'controle', 'api.md'), 'w').write('\n'.join(out) + '\n')


def texto_email(f):
    s = open(f).read()
    s = re.sub(r'(?is)<(style|head)[^>]*>.*?</\1>', '', s)
    s = re.sub(r'(?i)<br\s*/?>|</p>|</h\d>|</tr>|</div>', '\n', s)
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    return '\n\n'.join(l.strip() for l in s.split('\n') if l.strip())


def print_email(nome):
    pasta = os.path.join(RAIZ, 'pecas', 'emails', 'prints')
    os.makedirs(pasta, exist_ok=True)
    png = os.path.join(pasta, nome + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=700,1500',
                    '--screenshot=' + png, 'file://' + os.path.join(RAIZ, 'pecas', 'emails', nome + '.html')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '75', png, '--out', png[:-4] + '.jpg'],
                   stdout=subprocess.DEVNULL, check=True)
    os.remove(png)


def gera_email():
    out = ['---', 'tipo: controle', 'atualizado: 2026-10-21', '---', '',
           '# Controle de mensageria · E-mail (ActiveCampaign)', '',
           'Voltar: [[projetos/grupo-participa/prof-marcio/atm-2026-10/README|ATM Marcio]] · outra aba: [[projetos/grupo-participa/prof-marcio/atm-2026-10/controle/api|API]]. '
           'Por lista: imagem do e-mail, assunto e copy embaixo, e o link. Remetente "Prof. Marcio Carvalho de Sá". Gerado por `pecas/fonte/gera-controle.py`.', '']
    out += [REGRA, '']
    for grupo in ORDEM:
        linhas = [(lista, e) for lista, envios in EMAIL for e in envios if e[5].startswith(grupo)]
        if not linhas: continue
        out += [f'## {grupo}', '', '| Lista | Campanha | Envio | Assunto | Enviados | Status |', '|---|---|---|---|---|---|']
        for lista, (c, quando, _, assunto, n, st) in linhas:
            out.append(f'| {lista.split(" · ")[0]} | {c} | {quando} | {assunto} | {n} | {st} |')
        out.append('')
    out += ['# Peça a peça, por lista']
    for lista, envios in EMAIL:
        out += ['', f'## {lista}']
        for c, quando, arq, assunto, n, st in ordena(envios, 5):
            f = os.path.join(RAIZ, 'pecas', 'emails', arq + '.html')
            print_email(arq)
            link = re.search(r'https://(o\.holdingtotal\.com\.br|us02web\.zoom\.us)/[\w\[\]-]+', open(f).read())
            out += ['', f'### {quando} · campanha {c} · {st}', '', f'**Assunto:** {assunto}', '',
                    f'![{arq}](../pecas/emails/prints/{arq}.jpg)', '', cita(texto_email(f)), '',
                    f'- **Link:** {link.group(0) if link else "—"}', f'- **Enviados:** {n}', f'- **HTML:** `pecas/emails/{arq}.html`']
    open(os.path.join(RAIZ, 'controle', 'email.md'), 'w').write('\n'.join(out) + '\n')


os.makedirs(os.path.join(RAIZ, 'controle'), exist_ok=True)
gera_api(sys.argv[1])
gera_email()
print('controle/api.md e controle/email.md gerados')
