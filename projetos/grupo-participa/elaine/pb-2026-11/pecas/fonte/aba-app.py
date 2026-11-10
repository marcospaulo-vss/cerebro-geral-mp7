"""Aba APP da planilha do PB (pedido do Marcos Paulo, 10/11): uma linha por aviso no app do PB, no padrão das abas de canal.
Lê copy/app/cpl1.md, cpl2.md e cpl3.md, cria um Google Doc por aviso na pasta 08 · APP do Drive e escreve a aba (seções por dia + replay e treplay a definir).
Uso: python3 -I aba-app.py <pasta tmp>"""
import html, json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
PLAN = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'; PASTA = '1yG9gcLs6PNxhVDI-jLvOEXu_wa7_au76'
def ponte(*a):
    d = json.loads(subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=240).stdout)
    if not d.get('ok'): raise SystemExit(d)
    return d['r']
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'&#{ord(c)};' for c in s)
pecas = []
for n in ('1', '2', '3'):
    s = open(os.path.join(RAIZ, f'copy/app/cpl{n}.md')).read()
    for sec in s.split('\n## ')[1:]:
        tit, corpo = sec.split('\n', 1); cod = tit.split(' · ')[0].strip()
        campo = lambda k: (re.search(rf'\*\*{k}:\*\* (.+)', corpo) or [None, ''])[1].split(' · **')[0].strip()
        hora = tit.split(' · ')[1].replace('h', ':') if len(tit.split(' · ')) > 2 else ''
        hora = hora if ':' in hora and len(hora.split(':')[1]) == 2 else (hora + '00' if hora.endswith(':') else hora)
        link = re.search(r'https://o\.patrimoniobrasil\.com\.br/[\w-]+', corpo).group(0)
        pecas.append(dict(n=n, cod=cod, tit=tit, hora=hora, peca=' · '.join(tit.split(' · ')[2:]) or tit, titulo=campo('Título'), texto=campo('Texto'), botao=campo('Botão').split(' → ')[0], link=link, corpo=corpo))
longos = [(p['cod'], len(p['texto'])) for p in pecas if len(p['texto']) > 300]
if longos: raise SystemExit(f'Texto acima de 300 caracteres (limite do app): {longos}')
tmp = sys.argv[1]; os.makedirs(tmp, exist_ok=True)
for p in pecas:
    h = (f'<h1>{html.escape(p["tit"])}</h1><p><b>Canal:</b> app do Patrimônio Brasil (notificação, só texto). Envio pelo painel do app.</p>'
         '<table cellpadding="14" style="width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">'
         f'<p><b>Título:</b> {html.escape(p["titulo"])}</p><p><b>Texto:</b> {html.escape(p["texto"])}</p><p><b>Botão:</b> {html.escape(p["botao"])} → {p["link"]}</p></td></tr></table>')
    foto = re.search(r'imagens/(pb_[\w]+\.jpg)`(?: \(Drive ([\w-]+)\))?', p['corpo'])
    if foto:
        h += f'<h2>Prévia da foto do aviso</h2><p><img src="https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/{foto.group(1)}" width="480"></p>'
        if foto.group(2): h += f'<p><a href="https://drive.google.com/file/d/{foto.group(2)}/view">Abrir a foto no Drive</a> (1600 × 900)</p>'
    else: h += '<p>Sem foto.</p>'
    f = os.path.join(tmp, p['cod'] + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>')
    p['doc'] = ponte('doc_html', PASTA, f'{p["tit"]} · app', f)['id']; print(p['cod'], p['doc'], flush=True)
DATA = {'1': ('CPL 1', '09/11/2026'), '2': ('CPL 2', '10/11/2026'), '3': ('CPL 3', '11/11/2026')}
CAB = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'HORÁRIO REAL', 'TESTE', 'STATUS', 'ENVIADOS', 'ENTREGUES', '% ENTREGA', 'ABERTOS', '% ABERTURA', 'CLIQUES', '% CLIQUE', 'FALHAS', '% FALHAS', 'CUSTO (R$)', 'OBSERVAÇÃO']
ST = {'CPL1-APP-01': ('17:05', 'ENVIADO', 'Enviado pelo painel do app pelo Marcos Paulo (horário do envio a confirmar). Com a arte horizontal pb_cpl1_app_hoje.jpg.'),
      'CPL2-APP-01': ('', 'REVISÃO', 'Refeito às 15h20 (foto de calculadora, mais sobre o evento); envio pelo painel do app com o Marcos Paulo.')}
linhas = [['📱 APP · Seminário Patrimônio Brasil'] + [''] * 20,
          ['Como ler: uma linha por aviso no app do PB (notificação no celular, só texto) · envio pelo painel do app, com o Marcos Paulo · título, texto e botão no Google Doc da coluna COPY · STATUS: escolha no menu da coluna J'] + [''] * 20,
          ['="📱 APP: "&COUNTIF(J7:J60;"ENVIADO")&" enviados · "&COUNTIF(J7:J60;"REVISÃO")&" em revisão · "&COUNTIF(J7:J60;"APROVADO")&" aprovados"'] + [''] * 20, [''] * 21,
          ['🟣 1 · ENCONTROS · 09, 10 e 11/11'] + [''] * 20, CAB]
for p in pecas:
    l = len(linhas) + 1; real, st, obs = ST.get(p['cod'], ('', 'REVISÃO', 'Copy em revisão (padrão do CPL 2). Envio pelo painel do app.'))
    linhas.append([DATA[p['n']][0], "'" + DATA[p['n']][1], "'" + (real if p['cod'] == 'CPL1-APP-01' else p['hora']), p['peca'] if p['cod'] != 'CPL1-APP-01' else 'É hoje', f'=HYPERLINK("{p["link"]}";"🔗 {DATA[p["n"]][0]} · YouTube")', 'Quem tem o app do PB',
                   f'=HYPERLINK("https://docs.google.com/document/d/{p["doc"]}/edit";"📄 abrir copy")', ("'" + real + ' (a confirmar)') if real else '', '', st, '', '', '', '', '',
                   f'=IFERROR(VALUE(VLOOKUP("{p["link"].rsplit("/", 1)[1]}";PAINEL!$Y:$Z;2;0));"")', '', '', '', 'R$ 0,00', f'Título: {p["titulo"]} · {obs}'])
linhas += [[''] * 21, ['⚪ 2 · REPLAY E TREPLAY · 12 e 13/11 (a definir com o time)'] + [''] * 20, CAB,
           ['REPLAY', "'12/11/2026", 'a definir', 'Replay no ar · assista enquanto está disponível', '[LINK_REPLAY]', 'Quem tem o app do PB', 'A ESCREVER', '', '', 'PENDENTE', '', '', '', '', '', '', '', '', '', 'R$ 0,00', 'Falta o link do replay e o horário.'],
           ['TREPLAY', "'13/11/2026", 'a definir', 'Última chance de assistir', '[LINK_TREPLAY]', 'Quem tem o app do PB', 'A ESCREVER', '', '', 'PENDENTE', '', '', '', '', '', '', '', '', '', 'R$ 0,00', 'Falta o link e o horário.']]
ponte('limpar', PLAN, 'APP!A1:U60')
ponte('gravar', PLAN, f'APP!A1:U{len(linhas)}', json.dumps(linhas, ensure_ascii=False))
print('aba ok', len(linhas))
