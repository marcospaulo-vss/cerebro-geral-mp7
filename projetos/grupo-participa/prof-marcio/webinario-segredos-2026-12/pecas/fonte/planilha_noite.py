"""tipo: script · atualizado: 2026-12-15
Grava a noite do webinário (pecas_noite.py + registro agenda_noite.json) na planilha HT34 MENSAGERIA, aba GRUPO, a partir da linha 297.
Uso: python3 -I planilha_noite.py (regrava as linhas; status AGENDADO se já está no registro, senão PROGRAMADO)."""
import json, os, sys, subprocess
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import pecas_noite as N
SID = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'; RAIZ = os.path.abspath(os.path.join(D, *['..'] * 6))
R = json.load(open(os.path.expanduser('~/.local/share/segredos/agenda_noite.json')))
TIT = {'wn01': 'Pergunta do cliente', 'wn02': 'Zoom atualizado', 'wn03': 'A regra mudou em outubro', 'wn04': 'O 1º cliente de 2027', 'wn05': 'Uma família que você atende',
       'wn06': 'Uma hora e meia', 'wn07': 'Improvisar x ter método', 'wn08': '50 min sem gravação', 'wn09': 'Alarme 19h20', 'wn10': 'Meia hora, lugar tranquilo',
       'wn11': 'Checklist: sala abre em 10 min', 'wn12': 'Ao vivo: 2026 → 2027', 'wn13': 'Ainda dá tempo: o 1º cliente',
       'wa01': 'Convite: o link é a sala', 'wa02': 'O cliente vai perguntar', 'wa03': 'Manchete: a holding acabou', 'wa04': 'Quem é o 1º cliente?', 'wa05': 'O que sai num inventário',
       'wa06': 'Zoom instalado', 'wa07': 'Sem gravação', 'wa08': 'Improviso x método', 'wa09': 'A sala abre 19h20', 'wa10': 'Ao vivo: entre direto', 'wa11': 'Ainda dá tempo'}
PUB = {'atual': 'Grupo do webinário (Segredos #1 e #2) + 6 grupos do HT (Porta do ITBI e Holding em 2027)', 'ant': '48 grupos antigos do Marcio (campanha Segredos · antigos), por GID'}
CONTA = {'atual': 'GIF (MP4 gifPlayback) + legenda · 1410', 'ant': 'GIF (MP4 gifPlayback) + legenda · 5975 por GID'}
linhas = [['WEBINÁRIO 2027 · NOITE DE 10 EM 10 MIN (pedido do Marcos 15/12 16h3x) · teste de cada peça no Contingência 5 min antes pelo mesmo número · sem pitch'] + [''] * 30]
for c in sorted(N.P, key=lambda c: (N.P[c][1], c)):
    tr, h, g, s, _ = N.P[c]; r = R.get(c)
    st = 'AGENDADO' if r and all(len(a['id']) == 20 for a in r['acoes']) else 'PROGRAMADO'
    ids = ' · '.join(a['id'] for a in r['acoes']) if r else ''
    arte = R.get('urls', {}).get(g, '')
    linhas.append(['WEBINÁRIO 2027', '15/12/2026', h, 'GIF · ' + TIT[c], N.L(s) + ' → sala do Zoom', PUB[tr], 'abrir copy', st, '', '', '', '', '', '', '', '', '',
                   CONTA[tr], 'R$ 0,00', N.texto(c), 'web27-' + c, arte, '', '', 'web27-' + c, '', '', '', '', '', ids])
for c, (tr, q, t) in N.PITCH.items():
    linhas.append(['WEBINÁRIO 2027 · PITCH', '15/12/2026', q, 'PITCH · Holding Total (só com ordem do Marcos)', 'o.holdingtotal.com.br/web-grupo (atuais) · web-ga (antigos)', PUB[tr], 'abrir copy', 'PROGRAMADO', '', '', '', '', '', '', '', '', '',
                   CONTA[tr].replace('GIF (MP4 gifPlayback) + legenda', 'texto ou arte'), 'R$ 0,00', t, 'web27-' + c, '', '', '', 'web27-' + c, '', '', '', '', '', ''])
def run(*a): return subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', *a], capture_output=True, text=True, cwd=RAIZ).stdout
fim = 297 + len(linhas) - 1
print(run('gravar', SID, f'GRUPO!A297:AE{fim}', json.dumps(linhas, ensure_ascii=False))[:120])
lido = json.loads(run('ler', SID, f'GRUPO!A297:H{fim}'))['r']
print(fim, sum(1 for x in lido if len(x) > 7 and x[7] == 'AGENDADO'), 'agendados de', len(linhas) - 1)
