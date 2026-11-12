"""REPLAY (12/11): documentos no padrão (título, ficha, prévia, arte e copy) para grupo, API, e-mail e app (pedido do Marcos Paulo, 12/11).
Cópia do docs-cpl3-padrao.py, lendo copy/<canal>/replay.md. Gera prévias (gera-previa.js + corta-previa.swift, no gist) e um HTML por peça em <tmp>/docs/.
Uso: python3 -I docs-replay.py <pasta tmp> [--sem-previa]"""
import html, json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
GISTDIR = os.path.expanduser('~/Downloads/gist-pb')
GRUPO_NOME = '👨‍👩‍👧 HOJE 19H30 · ASSISTA COM A FAMÍLIA | PATRIMÔNIO BRASIL VIP #12'
DR = {'big': '1bJV3BWQq1W98QmMp81VrIncfWL6A26kq', 'hoje': '1pVAsrU0v0YFiiAJKXAarFffRT3Jj0Rvr', 'enquete': '1NzpC1cKsK_GX-AS1oqTeXZbNI9zmNGDX', 'familia': '1424h6o0Idbb7XssJTGiwdXHCAQEcmy3i',
      'duvidas': '1kiRo6X_VR4EYZ36LEDZStB3aY5cML8qM', '1hora': '1S60hk8OkpFXDN4byPGvk8KwTjs0a8-hq', 'sala': '11wLJfMueV3J59XNPyJSHXpEywTyWBVvE', 'aovivo': '1Me8LQSEdwhyxl2dur55zSN1s5XKSUA44',
      'gifaovivo': '1BPkWzlHjd0KABFDSxKQL0foQmTsKJSio', 'atrasado': '1vQZTPWikbV2t3f6OEb_2XKhPs_ngqswR', 'tempo': '1HL5IFuUx9kwTC1Tf3VpKn9UC9J1OVU4V', 'sessao': '1woCBCZGPwcZ8xZSY5MtCtarttKN059xz', 'pitch': '10Lk_YwsFHUcPBCF2KbQJuA58uDlc7DyV'}
# 12/11 12h10: artes v5 (padrão dos modelos, só texto); arquivo de cada arte no gist
ARQ = {'big': 'pb_rep_hoje_big.jpg', 'gifaovivo': 'pb_rep6_aovivo.jpg'}
arq = lambda a: ARQ.get(a, f'pb_rep6_{a}.jpg')
GIF = {'gifaovivo', 'atrasado', 'tempo'}
V = '?v=6'  # v2 (história da família): evita o cache do gist
# 12/11 10h40 (Marcos Paulo): as artes contam a história da família de ontem (mesmas cenas da régua da oferta); especialistas só nas estratégicas.
CAP = {'big': 'enviada às 11h28 (cena da família, letras maiores)', 'hoje': 'É HOJE (só texto, padrão dos modelos, sem selo)', 'enquete': 'QUAL É A SUA DÚVIDA? (card laranja, só texto)',
       'familia': 'ASSISTA COM A FAMÍLIA + caixa mande o link (só texto)', 'duvidas': 'SUA PERGUNTA RESPONDIDA AO VIVO (só texto)', '1hora': 'FALTA 1H + card 19H30 (só texto)',
       'sala': 'A SALA ESTÁ ABERTA (só texto, borda laranja)', 'aovivo': 'AO VIVO AGORA, quadro parado (thumb com os especialistas)', 'gifaovivo': 'GIF AO VIVO AGORA (4 s, alterna vermelho e branco; enviar em modo GIF)',
       'atrasado': 'GIF VOCÊ ESTÁ ATRASADO (4 s; enviar em modo GIF)', 'tempo': 'GIF AINDA DÁ TEMPO (4 s, barra correndo; enviar em modo GIF)', 'sessao': 'IMPORTANTE: SESSÃO DE VIABILIDADE ATÉ 23H59 (só texto)', 'pitch': 'SESSÃO DE VIABILIDADE · R$ 1.497 · SÓ ATÉ 23H59 (só texto)'}
ST = 'REVISÃO (nada enviado; link do encontro de hoje e links rastreados a confirmar)'
P = {
 'REP-GRUPO-00': ('grupo', '09:00', None, 'REVISÃO (troca de nome só com ok)', '—'),
 'REP-GRUPO-01': ('grupo', '11:28', 'big', 'ENVIADO às 11h28 (VIP, GERAL e antigos)', 'comente EU VOU no chat'),
 'REP-GRUPO-02': ('grupo', '12:30', 'enquete', ST, 'responda a enquete'),
 'REP-GRUPO-03': ('grupo', '15:00', 'familia', ST, 'mande para quem decide + reaja com ❤️'),
 'REP-GRUPO-04': ('grupo', '17:00', 'duvidas', ST, 'escreva a sua pergunta no chat'),
 'REP-GRUPO-05': ('grupo', '18:30', '1hora', ST, 'comente AGUARDANDO'),
 'REP-GRUPO-06': ('grupo', '19:00', 'sala', ST, 'escreva CHEGUEI'),
 'REP-GRUPO-07': ('grupo', '19:30', 'gifaovivo', ST, 'escreva a sua pergunta'),
 'REP-GRUPO-07B': ('grupo', '19:45', 'atrasado', ST, 'entrar agora'),
 'REP-GRUPO-07C': ('grupo', '20:15', 'tempo', ST, 'entrar agora'),
 'REP-GRUPO-08': ('grupo', 'depois do convite', 'pitch', 'PARA APROVAR · só sai com ORDEM do Marcos Paulo (R$ 1.497 até 23h59)', 'garantir a Sessão'),
 'REP-API-01': ('api', '12:00', 'hoje', 'REVISÃO · template a enviar à Meta (Utilidade)', 'na arte: comente EU VOU'),
 'REP-API-02': ('api', '18:30', '1hora', 'REVISÃO · template a enviar à Meta (Utilidade)', 'na arte: comente AGUARDANDO'),
 'REP-API-03': ('api', '19:30', 'aovivo', 'REVISÃO · template a enviar à Meta (Utilidade)', 'na arte: escreva a sua pergunta'),
 'REP-API-04': ('api', 'depois do convite', 'pitch', 'PARA APROVAR · só sai com ORDEM do Marcos Paulo · sem compradores', 'garantir a Sessão (botão → página da Sessão)'),
 'REP-EMAIL-01': ('email', '12:00', 'hoje', 'REVISÃO · AC parado por limite de contatos', 'ativar o lembrete'),
 'REP-EMAIL-02': ('email', '19:30', 'aovivo', 'REVISÃO · AC parado por limite de contatos', 'entrar e escrever a pergunta'),
 'REP-APP-01': ('app', '14:00', None, 'REVISÃO', 'comente EU VOU'),
 'REP-APP-02': ('app', '18:30', None, 'REVISÃO', 'comente AGUARDANDO'),
 'REP-APP-03': ('app', '19:30', None, 'REVISÃO', 'escreva a sua pergunta'),
}
TPL = {'REP-API-01': ('pb_2026_11_rep_hoje', 'Ativar o lembrete', 'de-novo-hoje-ap', 'Hoje, de novo'), 'REP-API-02': ('pb_2026_11_rep_1hora', 'Ativar o lembrete', 'falta-1h-hoje-ap', 'Falta 1 hora'),
       'REP-API-03': ('pb_2026_11_rep_aovivo', 'Acessar', 'ao-vivo-hoje-ap', 'Começou'), 'REP-API-04': ('pb_2026_11_rep_tempo2', 'Acessar', 'ainda-da-tempo-2-hoje-ap', 'Pitch da Sessão R$ 1.497')}
def secoes(arq):
    s = open(os.path.join(RAIZ, arq)).read(); d = {}
    for sec in s.split('\n## ')[1:]:
        tit, corpo = sec.split('\n', 1); d[tit.split(' · ')[0].strip()] = (tit, corpo)
    return d
G = secoes('copy/grupo/replay.md'); A = secoes('copy/api/replay.md'); E = secoes('copy/email/replay.md'); AP = secoes('copy/app/replay.md')
def texto_grupo(corpo):
    t = '\n'.join(l for l in corpo.strip().split('\n') if not (l.startswith('- ') and len(l) < 60 and not l.startswith('- **'))).split('**Enquete:**')[0].strip()
    return re.sub(r'\n{3,}', '\n\n', t)
def enquete(corpo):
    m = re.search(r'\*\*Enquete:\*\* (.+)\n((?:- .+\n?)+)', corpo)
    return (m.group(1), [x[2:] for x in m.group(2).strip().split('\n')]) if m else None
api_txt = {c: A[c][1].split('\n\nRodapé')[0].strip() for c in ('REP-API-01', 'REP-API-02')}
api_txt['REP-API-03'] = A['REP-API-03 e 04'][1].split('\n\nRodapé')[0].strip()
api_txt['REP-API-04'] = api_txt['REP-API-03']
def email(cod):
    c = E[cod][1]; ass = re.search(r'\*\*Assunto:\*\* (.+)', c).group(1); pre = re.search(r'\*\*Pré-cabeçalho:\*\* (.+)', c).group(1)
    corpo = '\n'.join(l[2:] if l.startswith('> ') else '' for l in c.split('\n') if l.startswith('>')).strip()
    return ass, pre, corpo
fmt = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(x)).replace('\n', '<br>')
SO = next((a.split('=',1)[1].split(',') for a in sys.argv if a.startswith('--so=')), None)
if SO: P = {k: v for k, v in P.items() if k in SO}
tmp = sys.argv[1]; os.makedirs(os.path.join(tmp, 'docs'), exist_ok=True)
prev = []
for cod, (canal, hora, arte, st, cta) in P.items():
    if not arte: continue
    pid = 'previa_' + cod.lower(); img = GIST + arq(arte) + V; h = hora if ':' in hora else '20:40'
    if canal == 'grupo':
        t = texto_grupo(G[cod][1]); e = enquete(G[cod][1])
        if e: t += '\n\n📊 *Enquete:* ' + e[0] + '\n' + '\n'.join('○ ' + o for o in e[1])
        prev.append({'id': pid, 'tipo': 'grupo', 'img': img, 'texto': t, 'hora': h, 'grupo': GRUPO_NOME, 'remetente': 'Patrimônio Brasil'})
    elif canal == 'api':
        prev.append({'id': pid, 'tipo': 'api', 'img': img, 'texto': api_txt[cod].replace('{{1}}', 'Maria'), 'rodape': 'Para parar mensagens, digite SAIR.', 'botoes': [{'t': TPL[cod][1], 'tipo': 'url'}], 'hora': h, 'remetente': 'Patrimônio Brasil'})
    else:
        ass, pre, corpo = email(cod); paras = ''.join(f'<p style="font-size:16px;line-height:1.5">{fmt(p)}</p>' for p in corpo.replace('%FIRSTNAME%', 'Maria').split('\n\n') if p.strip())
        prev.append({'id': pid, 'tipo': 'emailhtml', 'corpo': f'<div style="max-width:560px;margin:0 auto;font-family:Arial"><img src="{img}" style="width:100%"><div style="padding:16px">{paras}</div></div>', 'assunto': ass.replace('%FIRSTNAME%', 'Maria'), 'pre': pre, 'remetente': 'Patrimônio Brasil', 'hora': h})
if '--sem-previa' not in sys.argv:
    json.dump(prev, open(os.path.join(tmp, 'previas.json'), 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(AQUI, 'gera-previa.js'), os.path.join(tmp, 'previas.json'), tmp], check=True, capture_output=True)
    subprocess.run(['swift', os.path.join(AQUI, 'corta-previa.swift'), tmp], check=True, capture_output=True)
    for p in prev: subprocess.run(['cp', os.path.join(tmp, p['id'] + '.jpg'), GISTDIR], check=True)
    subprocess.run('git add previa_rep-*.jpg && git commit -qm "PB replay prévias" && git push -q', shell=True, cwd=GISTDIR)
    print('prévias ok', len(prev), flush=True)
def bloco(t):
    return '<table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">' + ''.join(f'<p>{fmt(p)}</p>' for p in t.strip().split('\n\n') if p.strip()) + '</td></tr></table>'
CANAL = {'grupo': 'Grupo do WhatsApp (SendFlow) · VIP e GERAL do PB + espelho nos antigos pela 9725 (link -ga)', 'api': 'API do WhatsApp (Infobip, número final 2976) · toda a base (~18,3 mil), sem SAIR e sem compradores', 'email': 'E-mail (ActiveCampaign) · inscritos, sem quem já comprou', 'app': 'App do Patrimônio Brasil (notificação, até 300 caracteres)'}
TIT_PREV = {'grupo': 'Prévia no grupo do WhatsApp', 'api': 'Prévia no WhatsApp (API, número do PB)', 'email': 'Prévia do e-mail aberto'}
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'<img src="https://cdn.jsdelivr.net/gh/jdecked/twemoji@15.1.0/assets/72x72/{ord(c):x}.png" width="16" height="16" alt="">' for c in s)
lk = lambda s: (re.search(r'https://o\.patrimoniobrasil\.com\.br/[\w-]+', s) or [None])[0] or '—'
idx = {}
for cod, (canal, hora, arte, st, cta) in P.items():
    e = None
    if canal == 'grupo':
        tit = G[cod][0]; e = enquete(G[cod][1]); link = lk(G[cod][1])
        copy = G[cod][1].strip() if cod == 'REP-GRUPO-00' else texto_grupo(G[cod][1])
    elif canal == 'api':
        tpl, bt, l2, nome = TPL[cod]; tit = f'{cod} · {hora[:5].replace(":", "h")} · {nome}'; link = 'https://o.patrimoniobrasil.com.br/' + l2
        copy = api_txt[cod] + f'\n\nRodapé: Para parar mensagens, digite SAIR.\n\nBotão: {bt} → {link}'
    elif canal == 'email':
        ass, pre, corpo = email(cod); tit = E[cod][0]; link = lk(E[cod][1])
        copy = f'**Assunto:** {ass}\n**Pré-cabeçalho:** {pre}\n\n{corpo}\n\nBotão → {link}'
    else:
        tit = AP[cod][0]; c = AP[cod][1]; link = lk(c)
        ti = re.search(r'\*\*Título:\*\* (.+)', c).group(1); tx = re.search(r'\*\*Texto:\*\* (.+)', c).group(1); bo = re.search(r'\*\*Botão:\*\* (.+)', c).group(1)
        copy = f'**Título:** {ti}\n\n**Texto:** {tx}\n\n**Botão:** {bo}\n\n{len(tx)} caracteres (limite do app: 300). Sem foto.'
    ficha = [('Dia', 'quinta, 12/11 · REPLAY · o 3º encontro de novo, com as dúvidas ao vivo (19h30, a confirmar)'), ('Hora', hora), ('Canal', CANAL[canal]), ('Link rastreado', link + (' (a criar no Switchy)' if link != '—' else '')),
             ('Arte', f'{arq(arte)} · {CAP[arte]}' if arte else 'sem arte'), ('Ação do lead', cta), ('Status', st)] + ([('Template', TPL[cod][0] + ' (Utilidade, a enviar à Meta)')] if canal == 'api' else [])
    h = f'<h1>{html.escape(tit)}</h1><table border="1" cellpadding="5">' + ''.join(f'<tr><td><b>{a}</b></td><td>{html.escape(b)}</td></tr>' for a, b in ficha) + '</table>'
    if arte:
        h += f'<h2>{TIT_PREV[canal]}</h2><p><img src="{GIST}previa_{cod.lower()}.jpg{V}" width="{470 if canal == "email" else 300}"></p><p style="color:#888">Nome de exemplo: Maria.</p>'
        h += f'<h2>Arte do envio</h2><p><img src="{GIST}{arq(arte)}{V}" width="320"></p><p><a href="https://drive.google.com/file/d/{DR[arte]}/view">{'Abrir o GIF (MP4) no Drive' if arte in GIF else 'Abrir a arte no Drive'}</a> (1080 × 1080)</p>'
    h += '<h2>Copy</h2>' + bloco(copy)
    if e: h += '<p><b>Enquete (logo depois da arte):</b> ' + html.escape(e[0]) + '</p><ul>' + ''.join(f'<li>{html.escape(o)}</li>' for o in e[1]) + '</ul>'
    f = os.path.join(tmp, 'docs', cod + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>')
    idx[cod] = {'titulo': f'{tit} · 12-11' + (' · v4' if arte else ''), 'arquivo': f, 'canal': canal}
json.dump(idx, open(os.path.join(tmp, 'docs.json'), 'w'), ensure_ascii=False, indent=1); print('docs ok', len(idx))
