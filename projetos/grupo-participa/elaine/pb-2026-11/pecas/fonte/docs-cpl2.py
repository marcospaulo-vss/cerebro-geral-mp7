"""CPL 2 (10/11): um Google Doc por peça a partir de copy/{grupo,api,email}/cpl2.md (movimento de engajamento + presente ao vivo),
nas pastas do CPL 2 no Drive, e o link na coluna COPY da planilha (GRUPO, API e E-MAIL). Status dos docs: revisão. Uso: python3 -I docs-cpl2.py <pasta tmp>"""
import html, json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
PLAN = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
PASTA = {'api': '1oQ0bUmvw7BzBlfsPAUwIWDSGtVFKg_Jl', 'grupo': '1dcMrhcz6yGnlCLkiGQ3N0HZCAFXUNZIV', 'email': '17M7YjfSWh-A7sFXIrX_rkV9IVSDcpXAe'}
LINHAS = {'CPL2-GRUPO-01': ('GRUPO', [52]), 'CPL2-GRUPO-01B': ('GRUPO', [53]), 'CPL2-GRUPO-02B': ('GRUPO', [55]), 'CPL2-GRUPO-03': ('GRUPO', [56]),
          'CPL2-GRUPO-04': ('GRUPO', [57]), 'CPL2-GRUPO-04B': ('GRUPO', [58]), 'CPL2-GRUPO-05': ('GRUPO', [59]), 'CPL2-GRUPO-05B': ('GRUPO', [60]),
          'CPL2-GRUPO-06': ('GRUPO', [61]), 'CPL2-API-01': ('API', [86, 87]), 'CPL2-API-03': ('API', [88]), 'CPL2-API-04, 05 e 06': ('API', [89, 90, 91]),
          'CPL2-EMAIL-01': ("'E-MAIL'", [25]), 'CPL2-EMAIL-02': ("'E-MAIL'", [26])}
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
ARTE = {'CPL2-GRUPO-01': ('pb_cpl2_hoje_calc.jpg', '19_-jJ9DeqxHL7Q86Gik2bVIZpY-KosyF'), 'CPL2-API-01': ('pb_cpl2_hoje_calc.jpg', '19_-jJ9DeqxHL7Q86Gik2bVIZpY-KosyF'),
        'CPL2-EMAIL-01': ('pb_cpl2_hoje_calc.jpg', '19_-jJ9DeqxHL7Q86Gik2bVIZpY-KosyF'), 'CPL2-GRUPO-01B': ('pb_cpl2_enquete_calc.jpg', '1r48Bx0w86MT6-frJdM07_NAztBsens7A'),
        'CPL2-GRUPO-02B': ('pb_cpl2_numero_calc.jpg', '12uIHPYGnykQTCMyxKu0QgDa1T6fvFquE'), 'CPL2-GRUPO-03': ('pb_cpl2_familia_calc.jpg', '1D1riovmEr-Bq0P4tJabVRO-GQWP84y5c'),
        'CPL2-GRUPO-04': ('pb_cpl2_1hora_calc.jpg', '1v5T6R9ISO0eUXvNAakjGUIL9mGxosig8'), 'CPL2-API-03': ('pb_cpl2_1hora_calc.jpg', '1v5T6R9ISO0eUXvNAakjGUIL9mGxosig8'),
        'CPL2-GRUPO-04B': ('pb_cpl2_sala_calc.jpg', '1bZ7DC-pwYKesx8aaXsHQ0GOjjeFIkXED'), 'CPL2-GRUPO-05': ('pb_cpl2_aovivo_calc.jpg', '17lAdrX5TTd9JBzVTvIhrYlQQDVCmOkXi'),
        'CPL2-API-04, 05 e 06': ('pb_cpl2_aovivo_calc.jpg', '17lAdrX5TTd9JBzVTvIhrYlQQDVCmOkXi'), 'CPL2-EMAIL-02': ('pb_cpl2_aovivo_calc.jpg', '17lAdrX5TTd9JBzVTvIhrYlQQDVCmOkXi'),
        'CPL2-GRUPO-05B': ('pb_cpl2_tempo_calc.jpg', '152H-BY8_3JrTpxvtAe73RYke883u4CqO'), 'CPL2-GRUPO-06': ('pb_cpl2_amanha_calc.jpg', '1jkYYuuGAX8YrqyzluWVtkZZXGaOhxPif')}
SO = set(sys.argv[2:])  # códigos a refazer; vazio = todos
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'&#{ord(c)};' for c in s)
def ponte(*a):
    d = json.loads(subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=240).stdout)
    if not d.get('ok'): raise SystemExit(d)
    return d['r']
def md2html(t):
    out = []
    for par in re.split(r'\n\s*\n', t.strip()):
        linhas = par.split('\n')
        if all(l.startswith('- ') for l in linhas): out.append('<ul>' + ''.join(f'<li>{html.escape(l[2:])}</li>' for l in linhas) + '</ul>'); continue
        if all(l.startswith('>') for l in linhas): par = '\n'.join(l.lstrip('> ').rstrip() for l in linhas)
        s = html.escape(par).replace('\n', '<br>'); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); out.append(f'<p>{s}</p>')
    return ''.join(out)
tmp = sys.argv[1]; os.makedirs(tmp, exist_ok=True); novos = {}
for canal in ('grupo', 'api', 'email'):
    s = open(os.path.join(RAIZ, f'copy/{canal}/cpl2.md')).read()
    cab = s.split('\n## ')[0].split('---', 2)[2]
    for sec in s.split('\n## ')[1:]:
        tit, corpo = sec.split('\n', 1); cod = tit.split(' · ')[0].strip()
        if cod not in LINHAS or (SO and cod not in SO): continue
        h = (f'<h1>{html.escape(tit)}</h1><p><b>Status:</b> em revisão (10/11).</p>' + (f'<h2>Arte</h2><p><img src="{GIST}{ARTE[cod][0]}" width="320"></p><p><a href="https://drive.google.com/file/d/{ARTE[cod][1]}/view">Abrir a arte no Drive</a></p>' if cod in ARTE else '<p>Arte: em preparo.</p>') +
             f'<p><b>Contexto do dia:</b></p>{md2html(cab)}<h2>Peça</h2>'
             '<table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">'
             f'{md2html(corpo)}</td></tr></table>')
        f = os.path.join(tmp, cod.replace(' ', '_').replace(',', '') + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>')
        novos[cod] = ponte('doc_html', PASTA[canal], f'{tit} · 10-11', f)['id']; print(cod, novos[cod], flush=True)
hl = lambda i: f'=HYPERLINK("https://docs.google.com/document/d/{i}/edit";"📄 abrir copy")'
for cod, (aba, ls) in LINHAS.items():
    if cod not in novos: continue
    for l in ls: ponte('gravar', PLAN, f'{aba}!G{l}', json.dumps([[hl(novos[cod])]]))
json.dump(novos, open(os.path.join(tmp, 'novos.json'), 'w'), indent=1); print('planilha ok')
