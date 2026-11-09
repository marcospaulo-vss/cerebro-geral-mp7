"""CPL 1 (09/11): copies de API e grupo do dia com "encontro" no lugar de "transmissão" (pedido do Marcos Paulo, 09/11 15h; copies do dia aprovadas).
Gera copy/api/cpl1.md e copy/grupo/cpl1.md, cria um Google Doc novo por peça (ficha, arte v3 e copy) nas pastas da CPL 1 e troca o link na planilha
(COPY, STATUS APROVADO, ARTE na GRUPO e TEMPLATE na API). Os docs antigos vão para APAGAR à mão.
Uso: python3 -I docs-cpl1-encontro.py --md | --docs"""
import html, json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
PLAN = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
PASTA = {'api': '1F5pwIuKFuvqVJUCgwSaPaLKDoHUGSopI', 'grupo': '1f7a48DvVEanOR6sYpe_m9-cGUi8fmDVb'}
L = 'https://o.patrimoniobrasil.com.br/'
ARTE = {'hoje': '1PlUIWvnaIxNJ-XH3kG15PWuUaqigudju', 'video': '1eBq0daTL4BPRjUvvkJTdyfhbFjXcImh2', '1hora': '1yLU-aWN0qXGU3hDVBKSpm7LkzLK0Ap7P',
        'aovivo': '1SS09u7E2yxUSKhRCpAUTvC9tFt6gUO0h', 'tempo': '1ky-uoaDk5YH2RWvhPddNN3jIUV0u8fRE', 'amanha': '1LqSwhEthBLbf34hJtvxyLizAAzTVZoaS'}
ROD = 'Para parar mensagens, digite SAIR.'
API_1H = ('Lembrete da sua inscrição: {{1}}, falta 1 hora para o primeiro encontro do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília).\n\n'
          'Daqui a 1 hora, você pode descobrir com calma o que muitas famílias só descobrem no pior momento.\n\n'
          '*Ative agora o lembrete* pelo botão abaixo, para entrar assim que começar.')
API_AV = ('Lembrete da sua inscrição: {{1}}, o primeiro encontro do Seminário Patrimônio Brasil já começou (19h30, horário de Brasília).\n\n'
          'Para acessar, toque no botão abaixo.')  # aovivo_f2 (o _e virou Marketing)
# (código, linha na planilha, hora, peça, público, arte, link, template, botão, texto)
API = [
 ('CPL1-API-03', 78, '18h30', 'Falta 1 hora · ative o lembrete', 'Todos os captados (no grupo + fora do grupo)', '1hora', 'cpl1-api-03', 'pb_2026_11_cpl1_1hora_e', 'Ativar o lembrete', API_1H),
 ('CPL1-API-04', 79, '19h30', 'Começou · entre agora ao vivo', 'Todos os captados (no grupo + fora do grupo)', 'aovivo', 'cpl1-api-04', 'pb_2026_11_cpl1_aovivo_f2', 'Acessar', API_AV),
 ('CPL1-API-05', 80, '20h15', 'Em andamento · ainda dá tempo', 'Todos os captados (no grupo + fora do grupo)', 'tempo', 'cpl1-api-05', 'pb_2026_11_cpl1_aovivo_f2 (mesmo texto do das 19h30, com a arte de ainda dá tempo: as 3 versões próprias viraram Marketing)', 'Acessar', API_AV),
]
G = [
 ('CPL1-GRUPO-00', 21, '07h', 'Nome e descrição do grupo', None, 'cpl1-grupo-00',
  'Nome do grupo: PB · ENCONTRO 1 HOJE 19H30\n\nDescrição:\n\n🔴 *SEMINÁRIO PATRIMÔNIO BRASIL · ENCONTRO 1 HOJE, 09/11, ÀS 19H30 (BRASÍLIA)*\n\n*Tema de hoje:* Será que a sua família precisa de estruturação patrimonial?\n\n'
  '• Encontro 1 · seg 09/11 · Será que a sua família precisa de estruturação patrimonial?\n• Encontro 2 · ter 10/11 · Como evitar o inventário e proteger o seu patrimônio?\n• Encontro 3 · qua 11/11 · A ferramenta que protege o seu patrimônio de vez\n\n'
  'Desconfie de links com desconto: os números oficiais são os deste grupo.\n\n👉 *Ative agora o lembrete:* {link}'),
 ('CPL1-GRUPO-01', 22, '09h', 'É hoje · ative o lembrete', 'hoje', 'cpl1-grupo-01',
  '*É HOJE* 🔴\n\nSegunda, 09/11, às *19h30* (Brasília), é o *Encontro 1* do Seminário Patrimônio Brasil.\n\nToda família acha que ainda tem tempo para falar de patrimônio. Até o dia em que precisa resolver tudo de uma vez, no meio da dor.\n\n'
  'Hoje a gente mostra, com casos reais, o que o inventário tira de quem fica: em dinheiro, em tempo e em briga.\n\nSe alguém precisa olhar para isso na sua família, que seja você, e que seja agora.\n\n👉 *Ative agora o lembrete:* {link}'),
 ('CPL1-GRUPO-02', 23, '14h', 'Vídeo do dia · ative o lembrete', 'video', 'cpl1-grupo-02',
  'A gente separou este vídeo para você ver antes do encontro de hoje 🎥\n\nO que uma vida inteira construiu pode ir se perdendo em silêncio, sem que ninguém perceba.\n\n*Hoje, 19h30 (Brasília):* Será que a sua família precisa de estruturação patrimonial?\n\n👉 *Assista e ative agora o lembrete:* {link}'),
 ('CPL1-GRUPO-03', 24, '17h', 'Chame quem decide junto', None, 'cpl1-grupo-03',
  'Faltam 2h30 para o *Encontro 1* ⏰\n\nEssa conversa não é só sua. É de quem vai ficar. ❤️\n\nMarido, esposa, filhos: quem decide junto com você precisa ouvir isso também.\n\n👉 *Mande agora este link para essa pessoa:* {link}'),
 ('CPL1-GRUPO-04', 25, '18h30', 'Falta 1 hora · ative o lembrete', '1hora', 'cpl1-grupo-04',
  '*Falta 1 hora* ⏳\n\nSe algo acontecesse amanhã, a sua família saberia o que fazer?\n\nMuitas só encontram essa resposta no pior momento. Hoje, às 19h30, você pode encontrá-la com tempo de agir.\n\n👉 *Ative agora o lembrete:* {link}'),
 ('CPL1-GRUPO-04B', 26, '19h', 'A sala está aberta · entre agora', None, 'cpl1-grupo-04b',
  'A sala do *Encontro 1* já está aberta 🪑\n\nPegue um lugar tranquilo e, se puder, chame quem decide junto com você. É sobre a sua família que a gente vai falar hoje.\n\n👉 *Entre agora:* {link}'),
 ('CPL1-GRUPO-05', 27, '19h30', 'Estamos ao vivo · entre agora', 'aovivo', 'cpl1-grupo-05',
  '🔴 *ESTAMOS AO VIVO*\n\nTudo o que a gente vai mostrar agora é para a sua família nunca precisar aprender isso do jeito mais difícil.\n\n👉 *Entre agora ao vivo:* {link}'),
 ('CPL1-GRUPO-05B', 28, '20h15', 'Ainda dá tempo · entre agora', 'tempo', 'cpl1-grupo-05b',
  'Ainda dá tempo ⏱️\n\nAinda vem o caso de uma família, contado do começo ao fim: como estava, o que perdeu e o que poderia ter sido diferente.\n\n👉 *Entre agora ao vivo:* {link}'),
 ('CPL1-GRUPO-06', 29, '21h45', 'Depois do encontro · ative o lembrete de amanhã', 'amanha', 'cpl1-grupo-06',
  'Obrigado por ter ficado com a gente hoje 🙏\n\nSabemos que não é uma conversa fácil. Olhar para isso já é um ato de cuidado com a sua família.\n\n'
  'Amanhã vem a parte boa: como evitar o inventário e proteger o patrimônio, com os pais no controle do que construíram. E, ao vivo, você descobre o número da sua família na nossa calculadora.\n\n👉 *Ative agora o lembrete de amanhã:* {link}'),
]
for p in API + G:
    t = p[-1].lower(); assert 'transmiss' not in t and 'aula' not in t and 'elaine' not in t, p[0]
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'&#{ord(c)};' for c in s)
def ponte(*a):
    d = json.loads(subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=240).stdout)
    if not d.get('ok'): raise SystemExit(d)
    return d['r']
def bloco(texto):
    return '<table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">' + ''.join('<p>' + html.escape(x).replace('\n', '<br>') + '</p>' for x in texto.split('\n\n')) + '</td></tr></table>'
def doc(cod, titulo, ficha, arte, texto, extra=''):
    h = f'<h1>{html.escape(titulo)}</h1><p><b>Status:</b> aprovado (copies do dia aprovadas pelo Marcos Paulo em 09/11; "transmissão" trocado por "encontro").</p><table border="1" cellpadding="5">' + ''.join(f'<tr><td><b>{x}</b></td><td>{html.escape(y)}</td></tr>' for x, y in ficha) + '</table>'
    h += '<h2>Arte</h2>' + (f'<p><img src="{GIST}pb_cpl1_grupo_{arte}_v3.jpg" width="320"></p><p><a href="https://drive.google.com/file/d/{ARTE[arte]}/view">Abrir a arte no Drive</a></p>' if arte else '<p>Esta peça sai sem arte.</p>')
    h += '<h2>Copy</h2>' + bloco(texto) + extra
    return f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>'
modo = sys.argv[1]
if modo == '--md':
    a = ['---', 'tipo: copy', 'atualizado: 2026-11-09', '---', '', '# CPL 1 · API (09/11)', '', 'Texto dos templates da Infobip (final 2976), com "encontro" no lugar de "transmissão". {{1}} = primeiro nome. Rodapé: ' + ROD, '']
    for c, _, hr, peca, pub, arte, link, tpl, bt, txt in API:
        a += [f'## {c} · {hr} · {peca}', '', f'- Público: {pub}', f'- Template: {tpl}', f'- Arte: pb_cpl1_grupo_{arte}_v3.jpg', f'- Botão: {bt} → {L}{link}', '', txt, '']
    g = ['---', 'tipo: copy', 'atualizado: 2026-11-09', '---', '', '# CPL 1 · grupo (09/11)', '', 'Grupos VIP e GERAL, com "encontro" no lugar de "transmissão".', '']
    for c, _, hr, peca, arte, link, txt in G:
        g += [f'## {c} · {hr} · {peca}', '', f'- Arte: ' + (f'pb_cpl1_grupo_{arte}_v3.jpg' if arte else 'sem arte'), f'- Link: {L}{link}', '', txt.replace('{link}', L + link), '']
    open(os.path.join(RAIZ, 'copy/api/cpl1.md'), 'w').write('\n'.join(a)); open(os.path.join(RAIZ, 'copy/grupo/cpl1.md'), 'w').write('\n'.join(g)); print('md ok')
if modo == '--docs':
    tmp = sys.argv[2]; os.makedirs(tmp, exist_ok=True); novos = {}
    for c, lin, hr, peca, pub, arte, link, tpl, bt, txt in API:
        fi = [('Dia', 'segunda, 09/11 · CPL 1'), ('Hora', hr), ('Canal', 'API (Infobip, final 2976)'), ('Público', pub), ('Template', tpl), ('Botão', f'{bt} → {L}{link}'), ('Rodapé', ROD)]
        f = os.path.join(tmp, c + '.html'); open(f, 'w').write(doc(c, f'{c} · {hr} · {peca}', fi, arte, txt, '<p>{{1}} = primeiro nome.</p>'))
        novos[c] = ponte('doc_html', PASTA['api'], f'{c} · {hr} · {peca} · encontro', f)['id']; print(c, novos[c], flush=True)
    for c, lin, hr, peca, arte, link, txt in G:
        fi = [('Dia', 'segunda, 09/11 · CPL 1'), ('Hora', hr), ('Canal', 'Grupo (VIP e GERAL)'), ('Link', L + link)]
        f = os.path.join(tmp, c + '.html'); open(f, 'w').write(doc(c, f'{c} · {hr} · {peca}', fi, arte, txt.replace('{link}', L + link)))
        novos[c] = ponte('doc_html', PASTA['grupo'], f'{c} · {hr} · {peca} · encontro', f)['id']; print(c, novos[c], flush=True)
    hl = lambda i: f'=HYPERLINK("https://docs.google.com/document/d/{i}/edit";"📄 abrir copy")'
    for c, lin, hr, peca, pub, arte, link, tpl, bt, txt in API:
        ponte('gravar', PLAN, f'API!G{lin}', json.dumps([[hl(novos[c])]])); ponte('gravar', PLAN, f'API!J{lin}', '[["APROVADO"]]'); ponte('gravar', PLAN, f'API!W{lin}', json.dumps([[tpl.split(' ')[0] + ' · 2976']]))
    for c, lin, hr, peca, arte, link, txt in G:
        ponte('gravar', PLAN, f'GRUPO!G{lin}', json.dumps([[hl(novos[c])]])); ponte('gravar', PLAN, f'GRUPO!J{lin}', '[["APROVADO"]]')
        if arte: ponte('gravar', PLAN, f'GRUPO!W{lin}', json.dumps([[f'=HYPERLINK("https://drive.google.com/file/d/{ARTE[arte]}/view";"🖼 abrir arte")']]))
    json.dump(novos, open(os.path.join(tmp, 'novos.json'), 'w'), indent=1); print('planilha ok')
