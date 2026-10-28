"""Monta a aba API da planilha de mensageria do PB no modelo da planilha do ATM 2 (seções por etapa, 31 colunas,
gasto no topo, números puxados do PAINEL pelo bulkId). A aba foi copiada do modelo pela ponte (copiar_aba); aqui só
entram os valores e as fórmulas do PB. Devolve as linhas de seção e de cabeçalho para a formatação.
Uso: python3 -I monta-aba-api-modelo.py"""
import json, os, subprocess
PB = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
PONTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py')
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
VIP, GERAL = 'https://sndflw.com/i/patrimonio-brasil', 'https://sndflw.com/i/leLpKuo5JJnax63biG07'
YT = {1: 'ZqeIRZK-GQI', 2: 'c_mM1GfBEcg', 3: 'TdEQuWMrjvM', 4: 'hp8sm-HKxLs'}
DOC_REC = 'https://docs.google.com/document/d/1VqIeH_yBc90LH-8hL0ke2OejiH21yKDF9eDGqcZpB1I/edit'
CAB = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'HORÁRIO REAL', 'TESTE', 'STATUS', 'ENVIADOS',
       'ENTREGUES', '% ENTREGA', 'ABERTOS', '% ABERTURA', 'CLIQUES', '% CLIQUE', 'FALHAS', '% FALHAS', 'TIPO', 'MARKETING', 'UTILIDADE',
       'TEMPLATE / NÚMERO', 'CUSTO (R$)', 'OBSERVAÇÃO', 'COMO O CUSTO FOI APURADO', 'CUSTO POR ENTREGUE', '100% UTIL (US$)', '100% UTIL (R$)',
       'ARTE', 'LINK DA ARTE']
TODOS = 'Todos os captados (no grupo + fora VIP + fora GERAL), sem quem pediu Sair'

def ponte(*a):
    r = subprocess.run(['python3', '-I', os.path.normpath(PONTE), *a], capture_output=True, text=True, timeout=300)
    d = json.loads(r.stdout)
    if not d.get('ok'): raise SystemExit(f'{a[0]}: {d.get("erro")}')
    return d['r']

def lk(url, rot): return f'=HYPERLINK("{url}";"{rot}")' if url.startswith('http') else url

def linha(n, etapa, data, hora, peca, link, rot, publico, copy, status, tpl, bulk=None, fixo=None, arte=None, obs='', real=None, teste=''):
    """n = número da linha na planilha; bulk = bulkId da Infobip (números vêm do PAINEL); fixo = enviados quando o PAINEL não tem."""
    r = [''] * 31
    r[:10] = [etapa, data, hora, peca, lk(link, rot), publico, lk(copy, '📄 abrir copy') if copy else 'texto do template na Infobip',
              real if real is not None else (hora if status == 'ENVIADA' else ''), teste, status]
    if status == 'ENVIADA':
        if bulk:
            r[10] = f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;3;0));{fixo or 0})'
            r[11] = f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;4;0));"")'
            r[17] = f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;6;0));"")'
        else:
            r[10] = fixo
        r[12] = f'=IFERROR(TEXT(L{n}/K{n};"0.0%");"")'
        r[18] = f'=IFERROR(TEXT(R{n}/K{n};"0.0%");"")'
        r[21] = f'=K{n}'
        r[23] = f'=K{n}*0,07'
        r[25] = 'R$ 0,07 por envio (Utilidade, Infobip 2976) × enviados'
        r[26] = f'=IFERROR(X{n}/L{n};"")'
    r[19], r[20], r[22], r[24] = 'DISPARO', 0 if status == 'ENVIADA' else '', tpl, obs
    if arte:
        r[29], r[30] = f'=IMAGE("{GIST}{arte}.jpg")', f'=HYPERLINK("{GIST}{arte}.jpg";"abrir arte")'
    return r

def monta():
    L, secoes, cabs = [], [], []
    def sec(titulo):
        if L: L.append([''] * 31)
        L.append([titulo] + [''] * 30); secoes.append(len(L))
        L.append(CAB[:]); cabs.append(len(L))
    def add(*a, **k): L.append(linha(len(L) + 1, *a, **k))
    L.append(['📱 API · WhatsApp Infobip 2976 · Seminário Patrimônio Brasil (09, 10 e 11/11, 19h30)'] + [''] * 30)
    L.append(['Como ler: cada seção é uma etapa, em ordem de horário · 🟢 no grupo (link da live ou da aula) · 🟠 fora do grupo (link do grupo do público: VIP ou GERAL) · '
              'STATUS: ENVIADA, AGENDADA, PENDENTE, CANCELADA · só templates Utilidade (R$ 0,07) · toda API do PB sai pelo 2976; a Dra. Elaine usa o 1864'] + [''] * 30)
    L.append(['(gasto: fórmula no fim)'] + [''] * 30); topo = len(L)

    sec('🔁 1 · RECUPERAÇÃO DO GRUPO · inscritos que não entraram no grupo · só API e e-mail')
    add('RECUPERAÇÃO', '06/10/2026', '17:27', 'PB - 26 - REC - GRUPOGERAL', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo GERAL', '', 'ENVIADA', 'PB - 26 - REC - GRUPOGERAL', fixo=150, obs='Antes da Infobip 2976 (time)')
    add('RECUPERAÇÃO', '06/10/2026', '17:40', 'PB - 26 - REC - GRUPOVIP', VIP, '🔗 grupo VIP', '🟠 Fora do grupo VIP', '', 'ENVIADA', 'PB - 26 - REC - GRUPOVIP', fixo=172, obs='Antes da Infobip 2976 (time)')
    add('RECUPERAÇÃO', '22/10/2026', '16:07', 'REC VIP · acesso ao grupo pendente', VIP, '🔗 grupo VIP', '🟠 MQL fora do grupo VIP', '', 'ENVIADA', 'pb_2026_11_rec_grupo_mql_u1', 'pb-2026-11-rec-grupo-mql', 844, 'pb_rec_grupo_mql', teste='SIM')
    add('RECUPERAÇÃO', '22/10/2026', '16:35', 'REC GERAL · acesso ao grupo pendente', GERAL, '🔗 grupo GERAL', '🟠 Base geral fora do grupo', '', 'ENVIADA', 'pb_2026_11_rec_grupo_geral_u2', 'pb-2026-11-rec-grupo-geral', 1879, 'pb_rec_grupo_geral', teste='SIM')
    add('RECUPERAÇÃO', '27/10/2026', '18:10', 'REC ESP · vaga confirmada, falta entrar no grupo (5 especialistas)', VIP, '🔗 grupo VIP', '🟠 Fora do grupo VIP (planilha de leads 18h10): 1.094', DOC_REC, 'ENVIADA', 'pb_2026_11_rec_grupo_esp', 'pb-2026-11-rec-esp-vip', 1094, 'pb_rec_grupo_esp', 'Teste no 1203 às 17h55; o 1203 foi junto no envio', teste='SIM')
    add('RECUPERAÇÃO', '27/10/2026', '18:10', 'REC ESP · vaga confirmada, falta entrar no grupo (5 especialistas)', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo GERAL, sem quem está no VIP: 2.069', DOC_REC, 'ENVIADA', 'pb_2026_11_rec_grupo_esp', 'pb-2026-11-rec-esp-geral', 2069, 'pb_rec_grupo_esp', teste='SIM')
    for d, n, t in (('28/10/2026', 1, 'acesso ao grupo pendente'), ('29/10/2026', 2, 'avisos já saem no grupo'), ('30/10/2026', 3, 'pendência no cadastro')):
        add('RECUPERAÇÃO', d, '12:30', f'3 ao cubo · dia {n} · {t}', VIP, '🔗 grupo VIP / GERAL', '🟠 Fora do grupo (VIP e GERAL), lista puxada na hora', DOC_REC, 'PENDENTE', f'pb_2026_11_rec_3c_d{n}', obs='~R$ 220 · aguarda ok')
    add('RECUPERAÇÃO', '08/11/2026', '10:00', 'Ponte · amanhã começa, o link sai no grupo', VIP, '🔗 grupo VIP / GERAL', '🟠 Fora do grupo (VIP e GERAL)', DOC_REC, 'PENDENTE', 'pb_2026_11_rec_ponte (a criar)', obs='~R$ 165')

    sec('🔴 2 · AQUECIMENTO · LIVE 1 · seg 26/10 · 19h30 · reeleição e patrimônio')
    yt = 'https://www.youtube.com/watch?v='
    add('LIVE 1', '26/10/2026', '12:13', 'É hoje → live', yt + YT[1], '🔗 live', '🟢 No grupo (VIP e GERAL)', '', 'ENVIADA', 'pb_2026_11_aq_live', 'pb-2026-11-aq-2610-no-grupo', 6362, 'pb_aq_live1_hoje', teste='SIM')
    add('LIVE 1', '26/10/2026', '12:13', 'Agenda das lives → grupo VIP', VIP, '🔗 grupo VIP', '🟠 Fora do grupo: MQL', '', 'ENVIADA', 'pb_2026_11_aq_agenda', 'pb-2026-11-aq-2610-fora-mql', 998, 'pb_aq_agenda_escura_live1', teste='SIM')
    add('LIVE 1', '26/10/2026', '12:13', 'Agenda das lives → grupo GERAL', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo: GERAL', '', 'ENVIADA', 'pb_2026_11_aq_agenda', 'pb-2026-11-aq-2610-fora-geral', 2400, 'pb_aq_agenda_escura_live1', teste='SIM')
    add('LIVE 1', '26/10/2026', '18:30', 'Falta 1 hora → live', yt + YT[1], '🔗 live', '🟢🟠 ' + TODOS, '', 'ENVIADA', 'pb_2026_11_aq_live_v2', 'pb-2026-11-live1-1hora', 9594, 'pb_aq_live1_1hora', teste='SIM')
    add('LIVE 1', '26/10/2026', '19:30', 'Estamos ao vivo → live', yt + YT[1], '🔗 live', '🟢🟠 ' + TODOS, '', 'ENVIADA', 'pb_2026_11_aq_live_v2', 'pb-2026-11-live1-aovivo', 9528, 'pb_aq_live1_aovivo', teste='SIM')

    for n, dia, tema in ((2, 'qua 28/10', 'herança sem briga'), (3, 'seg 02/11', 'testamento, doação ou seguro'), (4, 'qua 04/11', 'reforma tributária')):
        sec(f'🔴 {n + 1} · AQUECIMENTO · LIVE {n} · {dia} · 19h30 · {tema}')
        d = dia.split()[1] + '/2026'
        for hora, peca, m in (('09:30', 'É hoje → live', 'hoje'), ('18:30', 'Falta 1 hora → live', '1hora'), ('19:30', 'Estamos ao vivo → live', 'aovivo')):
            add(f'LIVE {n}', d, hora, peca, yt + YT[n], '🔗 live', '🟢🟠 ' + TODOS, '', 'PENDENTE', 'pb_2026_11_aq_live_v2', arte=f'pb_aq_live{n}_{m}_esp' if n == 2 else None,
                obs='Arte dos especialistas' if n == 2 else 'Arte a gerar (gera-arte-especialistas.js)')

    for n, d in ((1, '09/11/2026'), (2, '10/11/2026'), (3, '11/11/2026')):
        sec(f'🟣 {n + 5} · CPL {n} · {d[:5]} · 19h30 · aula {n} do seminário')
        for hora, peca, pub in (('08:30', 'É hoje → aula', '🟢 No grupo'), ('08:30', 'É hoje → grupo do público', '🟠 Fora do grupo (VIP e GERAL)'),
                                ('14:00', 'O que vamos tratar hoje → aula', '🟢🟠 ' + TODOS), ('18:30', 'Falta 1 hora → aula', '🟢🟠 ' + TODOS),
                                ('19:30', 'Começou, ao vivo → aula', '🟢🟠 ' + TODOS), ('20:15', 'Em andamento, ainda dá tempo → aula', '🟢🟠 ' + TODOS)):
            add(f'CPL {n}', d, hora, peca, f'[LINK_CPL{n}] (a definir)', '', pub, '', 'PENDENTE', 'a criar', obs='Copy em revisão · ~R$ 945')

    sec('⚪ 9 · REPLAY, TREPLAY E FECHAMENTO · 12 a 15/11 · a definir')
    for e, d in (('REPLAY', '12/11/2026'), ('TREPLAY', '13/11/2026'), ('FECHAMENTO', '15/11/2026')):
        add(e, d, '', f'{e}: a definir', '', '', '', '', 'PENDENTE', '')

    sec('⚙️ 10 · AUTOMÁTICO · confirmação e onboarding (time, antes da régua) · números lidos do relatório')
    old = json.load(open(os.environ['PB_API_ANTIGA']))['r']
    for r in old[1:22]:
        if r[0] == 'AUTOMAÇÃO' and r[7] in ('ENVIADA', 'DESATIVADA') and r[9]:
            n = len(L) + 1
            v = int(r[9].replace('.', ''))
            row = [''] * 31
            row[:10] = ['AUTOMÁTICO', '—', 'automático', r[3], r[4] or '', r[5], r[6], '', '—', 'ENVIADA' if r[7] == 'ENVIADA' else 'CANCELADA']
            row[10], row[17], row[19], row[21] = v, int(r[12].replace('.', '') or 0), 'AUTOMAÇÃO', v
            row[23], row[24], row[25] = f'=K{n}*0,05', ('Desativada' if r[7] == 'DESATIVADA' else '') + (f' · lidas {r[10]}' if r[10] else ''), 'R$ 0,05 (valor do time)'
            L.append(row)
    fim = len(L)
    L.append([''] * 31)
    t1 = len(L) + 1
    L.append(['TOTAL REALIZADO', '', '', 'Só as linhas ENVIADA'] + [''] * 6 + [f'=SUMIF(J7:J{fim};"ENVIADA";K7:K{fim})'] + [''] * 12 +
             [f'=SUMIF(J7:J{fim};"ENVIADA";X7:X{fim})', f'=TEXT(X{t1};"R$ #,##0.00")'] + [''] * 6)
    t2 = len(L) + 1
    L.append(['TOTAL PROJETADO', '', '', 'Realizado + estimativa do que está pendente (~R$ 220 por toque de recuperação, ~R$ 670 por toque de live, ~R$ 945 por toque de CPL)'] +
             [''] * 19 + [f'=X{t1}+3*220+165+3*3*670+6*945*3', f'=TEXT(X{t2};"R$ #,##0.00")&" · sem teto (orçamento aprovado pelo Arthur)"'] + [''] * 6)
    L[topo - 1][0] = f'="💰 GASTO ATÉ AGORA (API, só Utilidade): "&TEXT(X{t1};"R$ #,##0.00")&"   ·   PROJETADO ATÉ 15/11: "&TEXT(X{t2};"R$ #,##0.00")&"   ·   R$ 0,07 por envio"'
    return L, secoes, cabs, t1, t2

if __name__ == '__main__':
    L, secoes, cabs, t1, t2 = monta()
    ponte('limpar', PB, "'API'!A1:AE200")
    ponte('gravar', PB, f"'API'!A1:AE{len(L)}", json.dumps(L))
    print(json.dumps({'linhas': len(L), 'secoes': secoes, 'cabecalhos': cabs, 'totais': [t1, t2]}))
