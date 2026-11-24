#!/usr/bin/env python3
# Monta as abas API, E-MAIL, GRUPO, LIGAÇÃO, SMS e PAINEL da MENSAGERIA (modelo do PB e do HT33).
# CUIDADO: regrava as abas do zero. Só rodar antes de haver status ou números preenchidos.
# Uso, da raiz do repo: python3 -I <este arquivo> --regravar   (menus e cores de status: conector do Google Sheets)
import json, subprocess, sys
M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
def pl(op, *a):
    r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', op, M, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a]], capture_output=True, text=True)
    j = json.loads(r.stdout or '{"ok":false}')
    if not j.get('ok'): print('ERRO', op, a[:1], r.stdout[:300], r.stderr[-200:])
    return j.get('r')
DIAS = [('CPL 1', '07/12/2026', 'SEG 07/12', '#FCE5CD'), ('CPL 2', '08/12/2026', 'TER 08/12', '#FFF2CC'), ('CPL 3', '09/12/2026', 'QUA 09/12', '#F4CCCC'), ('CPL 4', '10/12/2026', 'QUI 10/12', '#D9EAD3'), ('CPL 5', '11/12/2026', 'SEX 11/12', '#D0E0E3')]
O = 'Abertura da Sessão · só com ordem'
dez = lambda: [(h, '10 em 10 · durante o encontro') for h in ('20:10', '20:20', '20:30', '20:40', '20:50', '21:00')]
api = [('12:00', 'É hoje'), ('19:00', 'Falta 1 hora'), ('20:00', 'Começou'), ('20:20', 'Ainda dá tempo'), ('20:45', 'Ainda dá tempo · 2ª vez')]
em = [('12:00', 'É hoje'), ('19:00', 'Falta 1 hora'), ('20:00', 'Começou')]
fim = [('19:00', 'Falta 1 hora'), ('19:30', 'A sala está aberta'), ('19:50', 'Nome do grupo · começou'), ('20:00', 'Começou')]
def gr(manha, oferta):
    t = manha + fim + dez() + [('20:45', 'Ainda dá tempo')] + ([('21:30', O), ('21:35', 'Nome do grupo · agenda aberta · só com ordem')] if oferta else []) + [('22:00', 'Depois do encontro')]
    return sorted(t)
REG = {
 'API': [api, api, api + [('21:30', O)], api[:4] + [('21:30', O)], api[:4] + [('21:30', O)]],
 'E-MAIL': [em, em, em + [('21:45', O)], em + [('21:45', O)], em + [('21:45', O)]],
 'GRUPO': [gr([('07:00', 'Nome e descrição do grupo'), ('09:00', 'É hoje'), ('14:00', 'Vídeo do dia'), ('17:00', 'Chame quem decide com você')], 0),
   gr([('09:00', 'Nome e descrição do grupo'), ('12:00', 'É hoje'), ('15:00', 'Enquete'), ('15:30', 'Vídeo do dia'), ('17:00', 'Chame quem decide com você')], 0),
   gr([('09:30', 'Nome, foto e descrição do grupo'), ('11:00', 'É hoje'), ('12:30', 'Enquete'), ('14:30', 'História do dia'), ('17:00', 'Chame quem decide com você')], 1),
   gr([('10:30', 'Nome e descrição do grupo'), ('11:30', 'É hoje'), ('12:30', 'Enquete'), ('15:00', 'Assista com a família'), ('17:00', 'Sua pergunta respondida')], 1),
   gr([('10:00', 'Nome, foto e descrição do grupo'), ('10:30', 'É hoje'), ('14:00', 'Enquete'), ('15:30', 'História do dia'), ('17:00', 'Chame quem decide com você')], 1)],
 'LIGAÇÃO': [[('18:10', 'O Seminário começa hoje')], [('19:00', 'Estamos quase na hora')], [('19:00', 'Estamos quase na hora')]],
 'SMS': [[('16:00', 'Lembrete do encontro')]] * 5,
}
CAB = {'API': ('📱 API · WhatsApp 1864', '#B9560A', 'TEMPLATE / NÚMERO', 'LIDOS', '% LIDOS'), 'E-MAIL': ('📧 E-MAIL · ActiveCampaign', '#B9560A', 'ASSUNTO', 'ABERTOS', '% ABERTURA'), 'GRUPO': ('📲 GRUPO · SendFlow', '#B9560A', 'FORMATO / CONTA', 'LIDOS', '% LIDOS'), 'LIGAÇÃO': ('📞 LIGAÇÃO · LigueLead', '#B9560A', 'ÁUDIO', 'ATENDIDAS', '% ATENDIDAS'), 'SMS': ('💬 SMS', '#B9560A', 'TEXTO / REMETENTE', 'LIDOS', '% LIDOS')}
LAR = [78, 92, 76, 300, 120, 200, 110, 124, 84, 88, 84, 84, 92, 78, 78, 74, 78, 190, 104]
FX = {}
def canal(n):
    tit, cor, det, ab, pab = CAB[n]; rows = [['' for _ in range(19)] for _ in range(4)]; regs = []; alt = []; secs = []; secrows = []
    H = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'STATUS', 'ENVIADOS', 'ENTREGUES', '% ENTREGA', ab, pab, 'CLIQUES', '% CLIQUE', 'FALHAS', '% FALHAS', det, 'CUSTO (R$)']
    for k, pecas in enumerate(REG[n]):
        et, data, dia, tom = DIAS[k]; s = len(rows) + 1; a, b = s + 2, s + 1 + len(pecas)
        rows.append([f'="{et}  ·  {dia}  ·  20h          "&COUNTIF(H{a}:H{b};"ENVIADO")&" de {len(pecas)} enviad"&IF({len(pecas)}=1;"a";"as")'] + [''] * 18); rows.append(H)
        for h, p in pecas:
            i = len(rows) + 1; pc = lambda x, y: f'=IF(SUM({y}{i})=0;"";TEXT({x}{i}/{y}{i};"0.0%"))'
            rows.append([et, data, h, p, '', '', '', 'PENDENTE', '', '', pc('J', 'I'), '', pc('L', 'J'), '', pc('N', 'J'), '', pc('P', 'I'), '', f'=IF(J{i}="";"";J{i}*CONFIG!$B$7)' if n == 'API' else ''])
        rows.append([''] * 19); secs.append((a, b)); secrows.append(s)
        regs += [{'r': f'A{s}:S{s}', 'mesclar': True, 'fundo': tom, 'cor': '#221F22', 'negrito': True, 'tam': 12, 'h': 'left'}, {'r': f'A{s+1}:S{s+1}', 'fundo': '#2F2F2F', 'cor': '#FFFFFF', 'negrito': True, 'tam': 9}, {'r': f'A{a}:A{b}', 'fundo': tom, 'negrito': True}, {'r': f'D{a}:D{b}', 'h': 'left', 'negrito': True}, {'r': f'A{s+1}:S{b}', 'borda': '#D0D0D0'}]
        alt += [[s, 1, 32], [s + 1, 1, 30], [a, b - a + 1, 28], [b + 1, 1, 12]]
    a, b = secs[0][0], secs[-1][1]; t = len(rows) + 1; S = lambda c: f'=SUM({c}{a}:{c}{b})'; pc = lambda x, y: f'=IF({y}{t}=0;"";TEXT({x}{t}/{y}{t};"0.0%"))'
    tot = sum(map(len, REG[n]))
    rows.append(['TOTAL', '', '', f'{tot} peças', '', '', '', f'=COUNTIF(H{a}:H{b};"ENVIADO")&" enviadas"', S('I'), S('J'), pc('J', 'I'), S('L'), pc('L', 'J'), S('N'), pc('N', 'J'), S('P'), pc('P', 'I'), '', S('S')])
    regs += [{'r': f'A{t}:S{t}', 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True, 'tam': 10}]; alt += [[t, 1, 32]]
    rows[0][0] = f'{tit} · Seminário de Estruturação Patrimonial · Dra. Elaine Montenegro'
    rows[1][0] = 'Uma seção por dia, em ordem de horário · STATUS: escolha no menu de cada linha · números e custo entram depois do envio'
    c = lambda s: f'COUNTIF(H{a}:H{b};"{s}")'
    rows[2][0] = f'="PEÇAS: {tot}     ·     ENVIADAS: "&{c("ENVIADO")}&"     ·     AGENDADAS: "&{c("AGENDADO")}&"     ·     PENDENTES: "&{c("PENDENTE")}&"     ·     ENVIOS: "&TEXT(SUM(I{a}:I{b});"#,##0")&"     ·     CUSTO: R$ "&TEXT(SUM(S{a}:S{b});"#,##0.00")'
    regs += [{'r': 'A1:S1', 'mesclar': True, 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True, 'tam': 15, 'h': 'left'}, {'r': 'A2:S2', 'mesclar': True, 'fundo': '#221F22', 'cor': '#D9D9D9', 'tam': 9, 'h': 'left'}, {'r': 'A3:S3', 'mesclar': True, 'fundo': '#F07A1A', 'cor': '#FFFFFF', 'negrito': True, 'tam': 11, 'h': 'left'}]
    alt += [[1, 1, 40], [2, 1, 22], [3, 1, 30], [4, 1, 12]]
    pl('gravar', f'{n}!A1:S{len(rows)}', rows)
    r = pl('formatar', n, {'regras': regs, 'alturas': alt, 'larguras': [[i + 1, w] for i, w in enumerate(LAR)]})
    FX[n] = (a, b, t, secs, secrows, len(rows)); print(n, tot, 'peças', len(rows), 'linhas', r)
def painel():
    q = lambda n: f"'{n}'" if n in ('E-MAIL', 'LIGAÇÃO') else n
    R = [['' for _ in range(12)] for _ in range(48)]
    R[0][0] = '📊 PAINEL · Seminário de Estruturação Patrimonial · Dra. Elaine Montenegro · 07, 08 e 09/12 · 20h'
    R[1][0] = 'Tudo por conta automática, a partir das abas de cada canal. Não precisa preencher nada aqui.'
    R[3] = ['CANAL', 'PEÇAS', 'ENVIADAS', 'AGENDADAS', 'APROVADAS', 'REVISÃO', 'PENDENTES', 'ENVIOS', 'ENTREGUES', '% ENTREGA', 'CLIQUES', 'CUSTO (R$)']
    for j, n in enumerate(REG):
        a, b = FX[n][0], FX[n][1]; i = 5 + j; h = f'{q(n)}!H{a}:H{b}'; c = lambda s: f'=COUNTIF({h};"{s}")'; s = lambda x: f'=SUM({q(n)}!{x}{a}:{x}{b})'
        R[i - 1] = [n, f'=COUNTIF({q(n)}!A{a}:A{b};"CPL ?")', c('ENVIADO'), c('AGENDADO'), c('APROVADO'), c('REVISÃO'), c('PENDENTE'), s('I'), s('J'), f'=IF(H{i}=0;"";TEXT(I{i}/H{i};"0.0%"))', s('N'), s('S')]
    k = 'ONBOARDING!K24:K90'; c = lambda s: f'=COUNTIF({k};"{s}")'
    R[9] = ['ONBOARDING', '=ONBOARDING!B10', c('ENVIADO'), c('AGENDADO'), c('APROVADO'), c('REVISÃO'), c('PENDENTE'), '=ONBOARDING!C10', '=ONBOARDING!D10', '=IF(H10=0;"";TEXT(I10/H10;"0.0%"))', '=ONBOARDING!H10', '=ONBOARDING!K10']
    R[10] = ['TOTAL'] + [f'=SUM({x}5:{x}10)' for x in 'BCDEFGHI'] + ['=IF(H11=0;"";TEXT(I11/H11;"0.0%"))', '=SUM(K5:K10)', '=SUM(L5:L10)']
    R[12] = ['DIA', 'DATA', 'API', 'E-MAIL', 'GRUPO', 'LIGAÇÃO', 'SMS', 'PEÇAS', 'ENVIADAS', 'ENVIOS', 'CLIQUES', 'CUSTO (R$)']
    for k in range(5):
        et, data, dia, _ = DIAS[k]; i = 14 + k; L = [et, data]; pe, en, vi, cl, cu = [], [], [], [], []
        for n in REG:
            S = FX[n][3]
            if k >= len(S): L.append('·'); continue
            a, b = S[k]; L.append(f'=COUNTIF({q(n)}!H{a}:H{b};"ENVIADO")&" de {b-a+1}"'); pe.append(str(b - a + 1)); en.append(f'COUNTIF({q(n)}!H{a}:H{b};"ENVIADO")')
            for l, x in ((vi, 'I'), (cl, 'N'), (cu, 'S')): l.append(f'SUM({q(n)}!{x}{a}:{x}{b})')
        R[i - 1] = L + ['=' + '+'.join(x) for x in (pe, en, vi, cl, cu)]
    R[20] = ['FUNIL DO ONBOARDING', '', '', 'PESSOAS', '% DOS INSCRITOS', '', 'PRÓXIMOS DISPAROS', '', '', '', '', '']
    for k in range(7): R[21 + k][0] = f'=ONBOARDING!A{13+k}'; R[21 + k][3] = f'=ONBOARDING!B{13+k}'; R[21 + k][4] = f'=ONBOARDING!C{13+k}'
    bl = ';'.join(f'ARRAYFORMULA(IF({q(n)}!B{FX[n][0]}:B{FX[n][1]}="";"";"{n}"))\\{q(n)}!A{FX[n][0]}:D{FX[n][1]}\\{q(n)}!H{FX[n][0]}:H{FX[n][1]}' for n in REG)
    R[21][6] = f'=IFERROR(QUERY({{{bl}}};"select Col3, Col4, Col1, Col2, Col5, Col6 where Col3 is not null and not Col6 matches \'ENVIADO|CANCELADO|NÃO ENVIADO\' order by Col3, Col4 limit 12";0);"")'
    pl('gravar', 'PAINEL!A1:L48', R)
    regs = [{'r': 'A1:L1', 'mesclar': True, 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True, 'tam': 16, 'h': 'left'}, {'r': 'A2:L2', 'mesclar': True, 'fundo': '#221F22', 'cor': '#D9D9D9', 'tam': 9, 'h': 'left'}]
    for l in (4, 13): regs += [{'r': f'A{l}:L{l}', 'fundo': '#F07A1A', 'cor': '#FFFFFF', 'negrito': True}]
    regs += [{'r': 'A21:E21', 'fundo': '#F07A1A', 'cor': '#FFFFFF', 'negrito': True}, {'r': 'G21:L21', 'fundo': '#F07A1A', 'cor': '#FFFFFF', 'negrito': True}, {'r': 'A5:A10', 'negrito': True, 'h': 'left'}, {'r': 'A10:L10', 'fundo': '#EAF3E6'}, {'r': 'A11:L11', 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True}, {'r': 'A4:L11', 'borda': '#D0D0D0'}, {'r': 'A13:L18', 'borda': '#D0D0D0'}, {'r': 'G21:L33', 'borda': '#D0D0D0'}, {'r': 'L5:L11', 'negrito': True}, {'r': 'K22:K33', 'h': 'left'}]
    for k in range(5): regs.append({'r': f'A{14+k}:A{14+k}', 'fundo': DIAS[k][3], 'negrito': True})
    for k in range(7): regs += [{'r': f'A{22+k}:C{22+k}', 'mesclar': True, 'h': 'left'}, {'r': f'A{22+k}:E{22+k}', 'borda': '#D0D0D0'}]
    regs += [{'r': 'A21:C21', 'mesclar': True, 'h': 'left'}, {'r': 'G21:L21', 'mesclar': True}]
    print('painel', pl('formatar', 'PAINEL', {'regras': regs, 'alturas': [[1, 1, 44], [2, 1, 22], [3, 1, 12], [4, 1, 32], [5, 7, 30], [12, 1, 16], [13, 1, 32], [14, 5, 30], [19, 2, 10], [21, 1, 32], [22, 12, 28]], 'larguras': [[1, 130]] + [[i, 100] for i in range(2, 11)] + [[11, 250], [12, 130]], 'congelar': 2}))
if '--regravar' not in sys.argv: sys.exit('Regrava tudo do zero. Use --regravar só se nada foi preenchido.')
for n in REG: canal(n)
painel(); print(json.dumps(FX))
