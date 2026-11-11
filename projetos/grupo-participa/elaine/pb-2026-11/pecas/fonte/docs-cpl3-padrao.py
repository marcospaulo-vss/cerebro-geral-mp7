"""CPL 3 (11/11): documentos no padrão (título, ficha, prévia, arte e copy) para as copies novas de grupo, API e e-mail (pedido do Marcos Paulo às 9h50).
Gera as prévias (gera-previa.js + corta-previa.swift, publicadas no gist) e um HTML por peça em <tmp>/docs/, para subir como Google Doc pelo conector do Drive
(a ponte perdeu o escopo do Drive). Emoji fora do BMP vira imagem (Twemoji): na conversão do HTML o Drive estraga o emoji cru. Uso: python3 -I docs-cpl3-padrao.py <pasta tmp> [--sem-previa]"""
import html, json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
GISTDIR = os.path.expanduser('~/Downloads/gist-pb')
L = 'https://o.patrimoniobrasil.com.br/'
GRUPO_NOME = 'DIA 3 - ÚLTIMO DIA - PATRIMÔNIO BRASIL VIP #12'
DR = {'hoje': '1IG0Sk0bnHEaxjx6Up5PCDkZbUUXT_8FC', 'enquete': '1YzpkSS_T0NDdgILeDvoR1GV4jxX3_RSF', '30dias': '1zeVRpos6bg10QzB3-MkuHZrFY_JIotvf', 'familia': '16S7BXKwHycKS7gi2HfZejQl2J2whi8mY', '1hora': '1VguhELaX5xjmWHFz8h1hGOX-E3HMM1G0', 'sala': '1HYLZmEXYVVJ-l6hE972FhDD7cjpHgR1b', 'aovivo': '1bCg3oAE-ZwV_dlkssu21PqpjANo3794j', 'tempo': '1II8arhMVxmNf0VWJ6lNaayUBLUPmkTXj'}
# código: (canal, hora, arte, status, ação)
P = {
 'CPL3-GRUPO-01': ('grupo', '11:00', 'hoje', 'Em revisão', 'comente EU VOU'),
 'CPL3-GRUPO-01B': ('grupo', '12:30', 'enquete', 'Em revisão', 'responda a enquete'),
 'CPL3-GRUPO-02': ('grupo', '14:30', '30dias', 'Em revisão', 'comente PROTEGER'),
 'CPL3-GRUPO-03': ('grupo', '17:00', 'familia', 'Em revisão', 'mande para quem decide + reaja com 🔥 + enquete'),
 'CPL3-GRUPO-04': ('grupo', '18:30', '1hora', 'Em revisão', 'comente AGUARDANDO'),
 'CPL3-GRUPO-04B': ('grupo', '19:00', 'sala', 'Em revisão', 'escreva CHEGUEI no chat'),
 'CPL3-GRUPO-05': ('grupo', '19:30', 'aovivo', 'Em revisão', 'escreva no chat de onde assiste'),
 'CPL3-GRUPO-05B': ('grupo', '20:15', 'tempo', 'Só com ordem do Marcos Paulo', 'entre agora'),
 'CPL3-API-01': ('api', '12:00', 'hoje', 'Template na Meta (Utilidade)', 'na arte: ative o lembrete + comente EU VOU'),
 'CPL3-API-02': ('api', '18:30', '1hora', 'Template na Meta (Utilidade)', 'na arte: ative o lembrete + comente AGUARDANDO'),
 'CPL3-API-03': ('api', '19:30', 'aovivo', 'Template na Meta (Utilidade)', 'na arte: escreva de onde assiste'),
 'CPL3-API-04': ('api', '20:00', 'tempo', 'Template na Meta (Utilidade)', 'entre agora'),
 'CPL3-API-05': ('api', '20:15', 'tempo', 'Template na Meta (Utilidade)', 'entre agora'),
 'CPL3-EMAIL-01': ('email', '12:00', 'hoje', 'Em revisão (campanha a criar no AC)', 'ative o lembrete + comente EU VOU'),
 'CPL3-EMAIL-02': ('email', '19:30', 'aovivo', 'Em revisão (campanha a criar no AC)', 'entre agora + escreva de onde assiste'),
}
TPL = {'CPL3-API-01': ('pb_2026_11_cpl3_hoje', 'Ativar o lembrete', 'cpl3-api-01', 'É hoje, o dia mais importante'), 'CPL3-API-02': ('pb_2026_11_cpl3_1hora', 'Ativar o lembrete', 'cpl3-api-02', 'Falta 1 hora'),
       'CPL3-API-03': ('pb_2026_11_cpl3_aovivo', 'Acessar', 'cpl3-api-03', 'Começou'), 'CPL3-API-04': ('pb_2026_11_cpl3_tempo', 'Acessar', 'cpl3-api-04', 'Ainda dá tempo'), 'CPL3-API-05': ('pb_2026_11_cpl3_tempo2', 'Acessar', 'cpl3-api-05', 'Ainda dá tempo · 2ª vez')}
def secoes(arq):
    s = open(os.path.join(RAIZ, arq)).read(); d = {}
    for sec in s.split('\n## ')[1:]:
        tit, corpo = sec.split('\n', 1); d[tit.split(' · ')[0].strip()] = (tit, corpo)
    return d
G = secoes('copy/grupo/cpl3.md'); A = secoes('copy/api/cpl3.md'); E = secoes('copy/email/cpl3.md')
def texto_grupo(corpo):
    t = '\n'.join(l for l in corpo.strip().split('\n') if not l.startswith('- ')).split('**Enquete:**')[0].strip()
    return re.sub(r'\n{3,}', '\n\n', t)
def enquete(corpo):
    m = re.search(r'\*\*Enquete:\*\* (.+)\n((?:- .+\n?)+)', corpo)
    return (m.group(1), [x[2:] for x in m.group(2).strip().split('\n')]) if m else None
api_txt = {'CPL3-API-01': A['CPL3-API-01'][1].split('\n\nRodapé')[0].strip(), 'CPL3-API-02': A['CPL3-API-02'][1].split('\n\nRodapé')[0].strip()}
for c in ('CPL3-API-03', 'CPL3-API-04', 'CPL3-API-05'): api_txt[c] = A['CPL3-API-03, 04 e 05'][1].split('\n\nRodapé')[0].strip()
def email(cod):
    c = E[cod][1]; ass = re.search(r'\*\*Assunto:\*\* (.+)', c).group(1); pre = re.search(r'\*\*Pré-cabeçalho:\*\* (.+)', c).group(1)
    corpo = '\n'.join(l[2:] if l.startswith('> ') else '' for l in c.split('\n') if l.startswith('>')).strip()
    return ass, pre, corpo
V = lambda a: 'v3' if a in ('1hora', 'aovivo', 'tempo') else 'v2'
fmt = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(x)).replace('\n', '<br>')
tmp = sys.argv[1]; os.makedirs(os.path.join(tmp, 'docs'), exist_ok=True)
prev = []
for cod, (canal, hora, arte, st, cta) in P.items():
    pid = 'previa_' + cod.lower(); img = GIST + f'pb_cpl3_{arte}_{V(arte)}.jpg'
    if canal == 'grupo':
        t = texto_grupo(G[cod][1]); e = enquete(G[cod][1])
        if e: t += '\n\n📊 *Enquete:* ' + e[0] + '\n' + '\n'.join('○ ' + o for o in e[1])
        prev.append({'id': pid, 'tipo': 'grupo', 'img': img, 'texto': t, 'hora': hora, 'grupo': GRUPO_NOME, 'remetente': 'Patrimônio Brasil'})
    elif canal == 'api':
        prev.append({'id': pid, 'tipo': 'api', 'img': img, 'texto': api_txt[cod].replace('{{1}}', 'Maria'), 'rodape': 'Para parar mensagens, digite SAIR.', 'botoes': [{'t': TPL[cod][1], 'tipo': 'url'}], 'hora': hora, 'remetente': 'Patrimônio Brasil'})
    else:
        ass, pre, corpo = email(cod); paras = ''.join(f'<p style="font-size:16px;line-height:1.5">{fmt(p)}</p>' for p in corpo.replace('%FIRSTNAME%', 'Maria').split('\n\n') if p.strip())
        prev.append({'id': pid, 'tipo': 'emailhtml', 'corpo': f'<div style="max-width:560px;margin:0 auto;font-family:Arial"><img src="{img}" style="width:100%"><div style="padding:16px">{paras}</div></div>', 'assunto': ass.replace('%FIRSTNAME%', 'Maria'), 'pre': pre, 'remetente': 'Patrimônio Brasil', 'hora': hora})
if '--sem-previa' not in sys.argv:
    json.dump(prev, open(os.path.join(tmp, 'previas.json'), 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(AQUI, 'gera-previa.js'), os.path.join(tmp, 'previas.json'), tmp], check=True, capture_output=True)
    subprocess.run(['swift', os.path.join(AQUI, 'corta-previa.swift'), tmp], check=True, capture_output=True)
    for p in prev: subprocess.run(['cp', os.path.join(tmp, p['id'] + '.jpg'), GISTDIR], check=True)
    subprocess.run('git add previa_cpl3-*.jpg && git commit -qm "PB CPL3 prévias" && git push -q', shell=True, cwd=GISTDIR)
    print('prévias ok', len(prev), flush=True)
def bloco(t):
    return '<table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">' + ''.join(f'<p>{fmt(p)}</p>' for p in t.strip().split('\n\n') if p.strip()) + '</td></tr></table>'
CANAL = {'grupo': 'Grupo do WhatsApp (SendFlow) · VIP e GERAL do PB', 'api': 'API do WhatsApp (Infobip, número final 2976) · toda a base (~18,3 mil)', 'email': 'E-mail (ActiveCampaign) · inscritos, sem quem já comprou'}
TIT_PREV = {'grupo': 'Prévia no grupo do WhatsApp', 'api': 'Prévia no WhatsApp (API, número do PB)', 'email': 'Prévia do e-mail aberto'}
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'<img src="https://cdn.jsdelivr.net/gh/jdecked/twemoji@15.1.0/assets/72x72/{ord(c):x}.png" width="16" height="16" alt="">' for c in s)
idx = {}
for cod, (canal, hora, arte, st, cta) in P.items():
    if canal == 'grupo':
        tit = G[cod][0]; copy = texto_grupo(G[cod][1]); e = enquete(G[cod][1]); link = re.search(r'https://o\.patrimoniobrasil\.com\.br/[\w-]+', G[cod][1]).group(0)
    elif canal == 'api':
        tpl, bt, lk, nome = TPL[cod]; tit = f'{cod} · {hora} · {nome}'; e = None; link = L + lk
        copy = api_txt[cod] + f'\n\nRodapé: Para parar mensagens, digite SAIR.\n\nBotão: {bt} → {link}'
    else:
        ass, pre, corpo = email(cod); tit = E[cod][0]; e = None; link = L + {'CPL3-EMAIL-01': 'ultimo-dia-e', 'CPL3-EMAIL-02': 'ao-vivo-e'}[cod]
        copy = f'**Assunto:** {ass}\n**Pré-cabeçalho:** {pre}\n\n{corpo}\n\nBotão → {link}'
    ficha = [('Dia', 'quarta, 11/11 · CPL 3 · último encontro (19h30)'), ('Hora', hora), ('Canal', CANAL[canal]), ('Link rastreado', link),
             ('Arte', f'pb_cpl3_{arte}_{V(arte)}.jpg (fundo Artlist + Bernadete, Anthony e Bruno)'), ('Ação do lead', cta), ('Status', st)] + ([('Template', TPL[cod][0] + ' (Utilidade)')] if canal == 'api' else [])
    h = f'<h1>{html.escape(tit)}</h1><table border="1" cellpadding="5">' + ''.join(f'<tr><td><b>{a}</b></td><td>{html.escape(b)}</td></tr>' for a, b in ficha) + '</table>'
    h += f'<h2>{TIT_PREV[canal]}</h2><p><img src="{GIST}previa_{cod.lower()}.jpg" width="{470 if canal == "email" else 300}"></p><p style="color:#888">Nome de exemplo: Maria.</p>'
    h += f'<h2>Arte do envio</h2><p><img src="{GIST}pb_cpl3_{arte}_{V(arte)}.jpg" width="320"></p><p><a href="https://drive.google.com/file/d/{DR[arte]}/view">Abrir a arte no Drive</a> (1080 × 1350)</p>'
    h += '<h2>Copy</h2>' + bloco(copy)
    if e: h += '<p><b>Enquete (logo depois da arte):</b> ' + html.escape(e[0]) + '</p><ul>' + ''.join(f'<li>{html.escape(o)}</li>' for o in e[1]) + '</ul>'
    f = os.path.join(tmp, 'docs', cod + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>')
    idx[cod] = {'titulo': f'{tit} · 11-11', 'arquivo': f, 'canal': canal}
json.dump(idx, open(os.path.join(tmp, 'docs.json'), 'w'), ensure_ascii=False, indent=1); print('docs ok', len(idx))
