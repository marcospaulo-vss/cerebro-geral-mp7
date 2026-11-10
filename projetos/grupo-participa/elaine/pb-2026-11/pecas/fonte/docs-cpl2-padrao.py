"""CPL 2 (10/11): documentos de revisão no padrão de sempre (pedido do Marcos Paulo às 13h30: "não está padrão como te peço, com prévia, arte e copy"):
título, ficha, prévia de como o lead recebe (gera-previa.js + corta-previa.swift), arte do envio e copy. Fonte: copy/{grupo,api,email}/cpl2.md e os HTMLs do e-mail.
Um doc por linha da planilha (grupo, API e e-mail), links na coluna COPY. Uso: python3 -I docs-cpl2-padrao.py <pasta tmp> [--sem-previa] [--sem-docs]"""
import html, json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
PLAN = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
GISTDIR = os.path.expanduser('~/Downloads/gist-pb')
PASTA = {'grupo': '1dcMrhcz6yGnlCLkiGQ3N0HZCAFXUNZIV', 'api': '1oQ0bUmvw7BzBlfsPAUwIWDSGtVFKg_Jl', 'email': '17M7YjfSWh-A7sFXIrX_rkV9IVSDcpXAe'}
L = 'https://o.patrimoniobrasil.com.br/'
GRUPO_NOME = '🔴 HOJE DIA 2 ÀS 19H30 | Patrimônio Brasil VIP'
# código: (canal, linha(s), hora, arte no gist, arte no Drive, status, pedido de engajamento)
P = {
 'CPL2-GRUPO-01': ('grupo', [52], '12:00', 'pb_cpl2_hoje_calc.jpg', '19_-jJ9DeqxHL7Q86Gik2bVIZpY-KosyF', 'Enviado às 12h14 (VIP e GERAL, conta 1203)', 'comente ESTOU INDO'),
 'CPL2-GRUPO-01B': ('grupo', [53], '13:30', 'pb_cpl2_enquete_gente.jpg', '1XvSUcOH1SaJ6Zj7lv4nNQKbUn_EGxD02', 'Em revisão', 'responda a enquete'),
 'CPL2-GRUPO-02B': ('grupo', [55], '15:00', 'pb_cpl2_video_numero_capa.jpg', '1H1K_716_tIJsCKoadMVipuWfWzforwvL', 'Em revisão · vídeo pb_cpl2_video_numero.mp4 (1min42)', 'comente QUE NÚMERO É ESSE?'),
 'CPL2-GRUPO-03': ('grupo', [56], '17:00', 'pb_cpl2_familia_gente.jpg', '1L6LBkOWM6TzQF0Y3zr_EvRO0r46mfSqq', 'Em revisão', 'mande para quem decide junto + reaja com 🔥'),
 'CPL2-GRUPO-04': ('grupo', [57], '18:30', 'pb_cpl2_1hora_gente.jpg', '1MJPg3d4ahBgcJpVzKupTcXi2Pkm5iNlI', 'Em revisão', 'comente AGUARDANDO'),
 'CPL2-GRUPO-04B': ('grupo', [58], '19:00', 'pb_cpl2_sala_gente.jpg', '1mm7ZIgkXH0k4HuEsj6ExlC2QUwpk-ENq', 'Em revisão', 'escreva CHEGUEI no chat'),
 'CPL2-GRUPO-05': ('grupo', [59], '19:30', 'pb_cpl2_aovivo_gente.jpg', '1Y4seottZRCY2Mp9eTmElyGoHGsCAuFHq', 'Em revisão', 'entre agora'),
 'CPL2-GRUPO-05B': ('grupo', [60], '20:15', 'pb_cpl2_tempo_gente.jpg', '1giNk-NuRMVnCN-FFf_MmBKGl4aQcbUoZ', 'Só com ordem do Marcos Paulo', 'entre agora'),
 'CPL2-GRUPO-06': ('grupo', [61], '21:45', 'pb_cpl2_amanha_gente.jpg', '1Ho8jLRy8P_yOwcmb842uWjtT0-EbUfML', 'Em revisão', 'ative o lembrete de amanhã + reaja com 🔥'),
 'CPL2-API-01': ('api', [86, 87], '12:10', 'pb_cpl2_hoje_calc.jpg', '19_-jJ9DeqxHL7Q86Gik2bVIZpY-KosyF', 'Enviado de 12h10 a 12h16 (18.325 aceitos)', 'na arte: ative o lembrete + comente ESTOU INDO'),
 'CPL2-API-03': ('api', [88], '18:30', 'pb_cpl2_1hora_gente.jpg', '1MJPg3d4ahBgcJpVzKupTcXi2Pkm5iNlI', 'Template aprovado (Utilidade); envio a agendar', 'na arte: ative o lembrete + comente AGUARDANDO'),
 'CPL2-API-04': ('api', [89], '19:30', 'pb_cpl2_aovivo_gente.jpg', '1Y4seottZRCY2Mp9eTmElyGoHGsCAuFHq', 'Template aprovado (Utilidade); envio a agendar', 'entre agora'),
 'CPL2-API-05': ('api', [90], '20:00', 'pb_cpl2_tempo_gente.jpg', '1giNk-NuRMVnCN-FFf_MmBKGl4aQcbUoZ', 'Template aprovado; só com ordem do Marcos Paulo', 'entre agora'),
 'CPL2-API-06': ('api', [91], '20:15', 'pb_cpl2_tempo_gente.jpg', '1giNk-NuRMVnCN-FFf_MmBKGl4aQcbUoZ', 'Template aprovado; só com ordem do Marcos Paulo', 'entre agora'),
 'CPL2-EMAIL-01': ('email', [25], '12:47', 'pb_cpl2_hoje_calc.jpg', '19_-jJ9DeqxHL7Q86Gik2bVIZpY-KosyF', 'Enviado às 12h47 (lista 603, 19.430, campanha AC 3841)', 'ative o lembrete + comente ESTOU INDO'),
 'CPL2-EMAIL-02': ('email', [26], '19:30', 'pb_cpl2_aovivo_gente.jpg', '1Y4seottZRCY2Mp9eTmElyGoHGsCAuFHq', 'Agendado para 19h30 (lista 603, campanha AC 3840)', 'entre agora'),
}
TPL = {'CPL2-API-01': ('pb_2026_11_cpl2_hoje', 'Ativar o lembrete', 'cpl2-api-01'), 'CPL2-API-03': ('pb_2026_11_cpl2_1hora', 'Ativar o lembrete', 'cpl2-api-03'),
       'CPL2-API-04': ('pb_2026_11_cpl2_aovivo', 'Acessar', 'cpl2-api-04'), 'CPL2-API-05': ('pb_2026_11_cpl2_tempo', 'Acessar', 'cpl2-api-05'), 'CPL2-API-06': ('pb_2026_11_cpl2_tempo2', 'Acessar', 'cpl2-api-06')}
EMAIL = {'CPL2-EMAIL-01': ('cpl2_e1_hoje.html', 'Quanto a sua família perderia no inventário? Hoje você descobre (no centavo)', 'A calculadora do inventário é liberada hoje, 19h30, só para quem estiver ao vivo.', 'cpl2-email-01'),
         'CPL2-EMAIL-02': ('cpl2_e2_aovivo.html', 'Maria, começou: o encontro 2 está ao vivo', 'Como evitar o inventário e proteger o seu patrimônio', 'cpl2-email-02')}
def secoes(arq):
    s = open(os.path.join(RAIZ, arq)).read(); d = {}
    for sec in s.split('\n## ')[1:]:
        tit, corpo = sec.split('\n', 1); d[tit.split(' · ')[0].strip()] = (tit, corpo)
    return d
G = secoes('copy/grupo/cpl2.md'); A = secoes('copy/api/cpl2.md')
def texto_grupo(corpo):
    linhas = [l for l in corpo.strip().split('\n') if not l.startswith('- ')]
    t = '\n'.join(linhas).strip(); t = t.split('**Roteiro')[0].split('**Enquete:**')[0].strip()
    return re.sub(r'\n{3,}', '\n\n', t)
def enquete(corpo):
    m = re.search(r'\*\*Enquete:\*\* (.+)\n((?:- .+\n?)+)', corpo)
    return (m.group(1), [x[2:] for x in m.group(2).strip().split('\n')]) if m else None
api_txt = {}
a1 = A['CPL2-API-01'][1]; api_txt['CPL2-API-01'] = a1.split('\n\nRodapé')[0].strip()
api_txt['CPL2-API-03'] = A['CPL2-API-03'][1].split('\n\nRodapé')[0].strip()
t4 = A['CPL2-API-04, 05 e 06'][1].split('\n\nRodapé')[0].strip()
for c in ('CPL2-API-04', 'CPL2-API-05', 'CPL2-API-06'): api_txt[c] = t4
tmp = sys.argv[1]; os.makedirs(tmp, exist_ok=True)
prev = []
SO = [a for a in sys.argv[2:] if a.startswith('CPL2-')]
if SO: P = {k: v for k, v in P.items() if k in SO}
for cod, (canal, ls, hora, arte, drive, st, cta) in P.items():
    pid = 'previa_' + cod.lower()
    if canal == 'grupo':
        t = texto_grupo(G[cod][1]); e = enquete(G[cod][1])
        if e: t += '\n\n📊 *Enquete:* ' + e[0] + '\n' + '\n'.join('○ ' + o for o in e[1])
        prev.append({'id': pid, 'tipo': 'grupo', 'img': GIST + arte, 'texto': t, 'hora': hora, 'grupo': GRUPO_NOME, 'remetente': 'Patrimônio Brasil'})
    elif canal == 'api':
        tpl, bt, lk = TPL[cod]
        prev.append({'id': pid, 'tipo': 'api', 'img': GIST + arte, 'texto': api_txt[cod].replace('{{1}}', 'Maria'), 'rodape': 'Para parar mensagens, digite SAIR.', 'botoes': [{'t': bt, 'tipo': 'url'}], 'hora': hora, 'remetente': 'Patrimônio Brasil'})
    else:
        f, ass, pre, lk = EMAIL[cod]; h = open(os.path.join(RAIZ, 'copy/email/html', f)).read()
        corpo = re.search(r'<body[^>]*>(.*)</body>', h, re.S).group(1).replace('%FIRSTNAME%', 'Maria').replace('%SENDER-INFO-SINGLELINE%', 'Patrimônio Brasil · apoio@advmais.com').replace('%UNSUBSCRIBELINK%', '#')
        prev.append({'id': pid, 'tipo': 'emailhtml', 'corpo': corpo, 'assunto': ass, 'pre': pre, 'remetente': 'Patrimônio Brasil', 'hora': hora})
if '--sem-previa' not in sys.argv:
    json.dump(prev, open(os.path.join(tmp, 'previas.json'), 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(AQUI, 'gera-previa.js'), os.path.join(tmp, 'previas.json'), tmp], check=True, capture_output=True)
    subprocess.run(['swift', os.path.join(AQUI, 'corta-previa.swift'), tmp], check=True, capture_output=True)
    for p in prev:
        subprocess.run(['cp', os.path.join(tmp, p['id'] + '.jpg'), GISTDIR], check=True)
    subprocess.run('git add previa_cpl2-*.jpg && git commit -qm "PB CPL2 prévias" && git push -q', shell=True, cwd=GISTDIR)
    print('prévias ok', len(prev), flush=True)
if '--sem-docs' in sys.argv: sys.exit()
def ponte(*a):
    d = json.loads(subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=240).stdout)
    if not d.get('ok'): raise SystemExit(d)
    return d['r']
def bloco(t):
    paras = [p for p in t.strip().split('\n\n') if p.strip()]
    f = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(x)).replace('\n', '<br>')
    return '<table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">' + ''.join(f'<p>{f(p)}</p>' for p in paras) + '</td></tr></table>'
# O Drive estraga caractere fora do BMP (emoji de 4 bytes) na conversão do HTML: o emoji entra como imagem pequena (Twemoji), que o Drive embute.
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'<img src="https://cdn.jsdelivr.net/gh/jdecked/twemoji@15.1.0/assets/72x72/{ord(c):x}.png" width="16" height="16" alt="">' for c in s)
CANAL = {'grupo': 'Grupo do WhatsApp (SendFlow) · VIP e GERAL do PB · conta 1203', 'api': 'API do WhatsApp (Infobip, número final 2976) · toda a base (~18,3 mil)', 'email': 'E-mail (ActiveCampaign) · lista 603 Patrimônio Brasil - Geral · remetente Patrimônio Brasil'}
TIT_PREV = {'grupo': 'Prévia no grupo do WhatsApp', 'api': 'Prévia no WhatsApp (API, número do PB)', 'email': 'Prévia do e-mail aberto'}
novos = {}
for cod, (canal, ls, hora, arte, drive, st, cta) in P.items():
    if canal == 'grupo': tit, corpo = G[cod]; copy = texto_grupo(corpo); e = enquete(corpo)
    elif canal == 'api':
        tpl, bt, lk = TPL[cod]; tit = f'{cod} · {hora} · ' + {'CPL2-API-01': 'É hoje', 'CPL2-API-03': 'Falta 1 hora', 'CPL2-API-04': 'Começou', 'CPL2-API-05': 'Ainda dá tempo', 'CPL2-API-06': 'Ainda dá tempo · 2ª vez'}[cod]
        copy = api_txt[cod] + f'\n\nRodapé: Para parar mensagens, digite SAIR.\n\nBotão: {bt} → {L}{lk}'; e = None
    else:
        f, ass, pre, lk = EMAIL[cod]; tit = f'{cod} · {hora} · ' + ('É hoje · a calculadora do inventário' if cod.endswith('01') else 'Começou · ao vivo')
        copy = f'**Assunto:** {ass.replace("Maria", "%FIRSTNAME%")}\n**Pré-cabeçalho:** {pre}\n\n' + re.sub(r'<[^>]+>', ' ', re.search(r'<h1[^>]*>(.*?)</h1>', open(os.path.join(RAIZ, 'copy/email/html', f)).read(), re.S).group(1)).strip() + f'\n\n(Texto completo como na prévia acima; HTML em copy/email/html/{f}. Botão → {L}{lk})'; e = None
    link = re.search(r'https://o\.patrimoniobrasil\.com\.br/[\w-]+', corpo if canal == 'grupo' else L + (TPL[cod][2] if canal == 'api' else EMAIL[cod][3])).group(0)
    ficha = [('Dia', 'terça, 10/11 · CPL 2 · Encontro 2 (19h30)'), ('Hora', hora), ('Canal', CANAL[canal]), ('Link rastreado', link),
             ('Arte', arte), ('Pedido de engajamento', cta), ('Status', st)] + ([('Template', TPL[cod][0] + ' (Utilidade)')] if canal == 'api' else [])
    h = f'<h1>{html.escape(tit)}</h1><table border="1" cellpadding="5">' + ''.join(f'<tr><td><b>{a}</b></td><td>{html.escape(b)}</td></tr>' for a, b in ficha) + '</table>'
    h += f'<h2>{TIT_PREV[canal]}</h2><p><img src="{GIST}previa_{cod.lower()}.jpg" width="{470 if canal == "email" else 300}"></p><p style="color:#888">Nome de exemplo: Maria.</p>'
    h += f'<h2>Arte do envio</h2><p><img src="{GIST}{arte}" width="320"></p><p><a href="https://drive.google.com/file/d/{drive}/view">' + ('Abrir o vídeo no Drive</a> (1min42, 9 MB)' if arte.endswith('_capa.jpg') else 'Abrir a arte no Drive</a> (1080 × 1350)') + '</p>'
    h += '<h2>Copy</h2>' + bloco(copy)
    if e: h += '<p><b>Enquete (logo depois da arte):</b> ' + html.escape(e[0]) + '</p><ul>' + ''.join(f'<li>{html.escape(o)}</li>' for o in e[1]) + '</ul>'
    if cod == 'CPL2-GRUPO-02B':
        rot = G[cod][1].split('**Roteiro')[1] if '**Roteiro' in G[cod][1] else ''
        if rot: h += '<h2>Roteiro sugerido para o vídeo</h2>' + bloco('**Roteiro' + rot)
    f = os.path.join(tmp, cod + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>')
    novos[cod] = ponte('doc_html', PASTA[canal], f'{tit} · 10-11', f)['id']
    print(cod, novos[cod], flush=True)
hl = lambda i: f'=HYPERLINK("https://docs.google.com/document/d/{i}/edit";"📄 abrir copy")'
ABA = {'grupo': 'GRUPO', 'api': 'API', 'email': "'E-MAIL'"}
for cod, (canal, ls, *_ ) in P.items():
    for l in ls: ponte('gravar', PLAN, f'{ABA[canal]}!G{l}', json.dumps([[hl(novos[cod])]]))
json.dump(novos, open(os.path.join(tmp, 'novos.json'), 'w'), indent=1); print('planilha ok')
