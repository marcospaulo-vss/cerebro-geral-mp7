"""Live 3 (02/11) na aba API da planilha de mensageria do PB, no modelo da Live 2 (7 linhas: é hoje e falta 1 hora em
no grupo / fora VIP / fora GERAL, mais o ao vivo para todos). A seção da Live 3 tinha 3 linhas (37 a 39, modelo antigo):
o script confere que elas estão lá, insere 4 linhas abaixo da 39 (herdando a formatação) e grava A37:AE43.
Rodar no Mac (precisa de ~/.config/planilha/ponte):  python3 -I pecas/fonte/planilha-live3.py [--so-mostrar]"""
import json, os, subprocess, sys
PL = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
SID = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
YT = 'https://www.youtube.com/watch?v=TdEQuWMrjvM'
VIP, GERAL = 'https://sndflw.com/i/patrimonio-brasil', 'https://sndflw.com/i/leLpKuo5JJnax63biG07'
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
COPY = 'https://github.com/marcospaulo-vss/cerebro-geral-mp7/blob/main/projetos/grupo-participa/elaine/pb-2026-11/aquecimento/2026-11-02-live-3.md'
OBS = 'Modelo da Live 2, sem nomes (material oficial de 02/11 só traz o tema) · {{nomes}} = especialistas em estruturação patrimonial'
# (horário, peça, link, rótulo do link, público, bulk, template, arte)
L = [
 ('16:30', 'É hoje → live', YT, '🔗 live', '🟢 No grupo', 'pb-2026-11-live3-hoje-no-grupo', 'pb_2026_11_live_hoje', 'hoje'),
 ('16:30', 'É hoje → grupo VIP · acesso ao grupo pendente', VIP, '🔗 grupo VIP', '🟠 Fora do grupo VIP (MQL)', 'pb-2026-11-live3-hoje-fora-mql', 'pb_2026_11_live_grupo_hoje', 'hoje'),
 ('16:30', 'É hoje → grupo GERAL · acesso ao grupo pendente', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo GERAL (não MQL)', 'pb-2026-11-live3-hoje-fora-geral', 'pb_2026_11_live_grupo_hoje', 'hoje'),
 ('18:30', 'Falta 1 hora → live', YT, '🔗 live', '🟢 No grupo', 'pb-2026-11-live3-1hora-no-grupo', 'pb_2026_11_live_1hora', '1hora'),
 ('18:30', 'Falta 1 hora → grupo VIP · acesso não concluído', VIP, '🔗 grupo VIP', '🟠 Fora do grupo VIP (MQL)', 'pb-2026-11-live3-1hora-fora-mql', 'pb_2026_11_live_grupo_1hora', '1hora'),
 ('18:30', 'Falta 1 hora → grupo GERAL · acesso não concluído', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo GERAL (não MQL)', 'pb-2026-11-live3-1hora-fora-geral', 'pb_2026_11_live_grupo_1hora', '1hora'),
 ('19:30', 'Ao vivo → live', YT, '🔗 live', '🟢🟠 Todos os captados (no grupo + fora VIP + fora GERAL), sem quem pediu Sair', 'pb-2026-11-live3-aovivo-todos', 'pb_2026_11_live_aovivo', 'aovivo'),
]
linhas = []
for i, (h, peca, url, rot, pub, bulk, tpl, arte) in enumerate(L):
    n = 37 + i
    img = f'{GIST}pb_aq_live3_{arte}_tema.jpg'
    linhas.append(['LIVE 3', '02/11/2026', h, peca, f'=HYPERLINK("{url}";"{rot}")', pub, f'=HYPERLINK("{COPY}";"📄 abrir copy")',
        '', '', 'PENDENTE',
        f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;3;0));"")', f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;4;0));"")',
        f'=IFERROR(TEXT(L{n}/K{n};"0.0%");"")', '', '', '', '',
        f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;6;0));"")', f'=IFERROR(TEXT(R{n}/K{n};"0.0%");"")',
        'DISPARO', 0, f'=K{n}', tpl, f'=K{n}*0,07', OBS, 'R$ 0,07 por envio (Utilidade, Infobip 2976) × enviados',
        f'=IFERROR(X{n}/L{n};"")', '', '', f'=IMAGE("{img}")', f'=HYPERLINK("{img}";"abrir arte")'])
if '--so-mostrar' in sys.argv:
    print(json.dumps(linhas, ensure_ascii=False, indent=1)); sys.exit()
def pl(*a):
    r = subprocess.run([sys.executable, '-I', PL, *a], capture_output=True, text=True)
    if r.returncode: sys.exit(f'erro: {r.stdout}{r.stderr}')
    return json.loads(r.stdout)
atual = pl('ler', SID, 'API!A37:D40')['r']
print('antes:', json.dumps(atual, ensure_ascii=False))
col = [str(r[0]) if r else '' for r in atual] + [''] * 4
if col[:3] != ['LIVE 3'] * 3 or col[3] != '':
    sys.exit('as linhas 37 a 40 não estão como esperado (3 linhas LIVE 3 e uma em branco): nada foi gravado')
if any('grupo VIP' in str(r[3]) for r in atual if len(r) > 3):
    sys.exit('a Live 3 já está no modelo novo: nada foi gravado')
meta = pl('meta', SID, 'sheets(properties(sheetId,title))')
aba = next((x['properties']['sheetId'] for x in meta['r']['sheets'] if x['properties']['title'] == 'API'), None)
if aba is None: sys.exit(f'não achei o id da aba API: {meta}')
pl('lote', SID, json.dumps([{'insertDimension': {'range': {'sheetId': aba, 'dimension': 'ROWS', 'startIndex': 39, 'endIndex': 43}, 'inheritFromBefore': True}}]))
pl('valores', SID, json.dumps([{'range': 'API!A37:AE43', 'values': linhas}], ensure_ascii=False))
print('depois:', json.dumps(pl('ler', SID, 'API!A35:D45'), ensure_ascii=False)[:900])
