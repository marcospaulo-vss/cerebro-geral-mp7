"""Monta a aba API da planilha de mensageria do PB no modelo da planilha do ATM 2 (seções por etapa, 31 colunas,
gasto no topo, números puxados do PAINEL pelo bulkId). A aba foi copiada do modelo pela ponte (copiar_aba); aqui só
entram os valores e as fórmulas do PB. Devolve as linhas de seção e de cabeçalho para a formatação.
Uso: python3 -I monta-aba-api-modelo.py"""
import json, os, re, subprocess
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
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')
MAN = json.load(open(os.environ['PB_MANIFESTO']))  # gera-regua-completa.py
DOCS = dict(l.rstrip('\n').split('\t') for l in open(os.path.join(RAIZ, 'cpl', 'drive-ids.tsv')) if '\t' in l)
def doc(cod): return f'https://docs.google.com/document/d/{DOCS[cod]}/edit' if cod in DOCS else ''
def hh(h): return re.sub(r'^(\d{1,2})h(\d\d)?$', lambda m: f'{int(m.group(1)):02d}:{m.group(2) or "00"}', h)
# disparos da Live 2 já feitos: (momento, público) → aceitos (o 1203 vai junto no no-grupo)
ENVIADOS_L2 = {('hoje', 'no-grupo'): 7753, ('hoje', 'fora-mql'): 1164, ('hoje', 'fora-geral'): 2458,
               ('1hora', 'no-grupo'): 7739, ('1hora', 'fora-mql'): 1115, ('1hora', 'fora-geral'): 2420, ('aovivo', 'todos'): 11241}
REAL_L2 = {'hoje': '15:55', '1hora': '18:51', 'aovivo': '19:31'}
PUB = lambda s: ('🟢 ' if s.startswith('no grupo') else '🟠 ' if s.startswith('fora') else '🟢🟠 ') + s

def ponte(*a):
    r = subprocess.run(['python3', '-I', os.path.normpath(PONTE), *a], capture_output=True, text=True, timeout=300)
    d = json.loads(r.stdout)
    if not d.get('ok'): raise SystemExit(f'{a[0]}: {d.get("erro")}')
    return d['r']

_no_ar = {}
def no_ar(arte):
    if arte not in _no_ar:
        import urllib.request
        try: _no_ar[arte] = urllib.request.urlopen(urllib.request.Request(GIST + arte + '.jpg', method='HEAD'), timeout=20).status == 200
        except Exception: _no_ar[arte] = False
    return _no_ar[arte]

def lk(url, rot): return f'=HYPERLINK("{url}";"{rot}")' if url.startswith('http') else url

def linha(n, etapa, data, hora, peca, link, rot, publico, copy, status, tpl, bulk=None, fixo=None, arte=None, obs='', real=None, teste='', cliques=None, lidas=None):
    """n = número da linha na planilha; bulk = bulkId da Infobip (números vêm do PAINEL); fixo = enviados quando o PAINEL não tem."""
    r = [''] * 31
    data = "'" + data if re.match(r'^\d', data) else data  # texto: o Sheets não converte em data (e não some o zero)
    r[:10] = [etapa, data, hora, peca, lk(link, rot), publico, lk(copy, '📄 abrir copy') if copy else 'copy do time (antes da régua)',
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
        if cliques is not None: r[15], r[16] = cliques, f'=IFERROR(TEXT(P{n}/K{n};"0.0%");"")'
        if lidas is not None: r[13], r[14] = lidas, f'=IFERROR(TEXT(N{n}/K{n};"0.0%");"")'
    r[19], r[20], r[22], r[24] = 'DISPARO', 0 if status == 'ENVIADA' else '', tpl, obs
    if arte and not no_ar(arte):
        r[29], r[30] = '⚠️ arte ainda não subiu no gist', f'rodar sh ~/Downloads/sobe-arte.sh ({arte}.jpg)'
    elif arte:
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
    add('RECUPERAÇÃO', '06/10/2026', '17:27', 'PB - 26 - REC - GRUPOGERAL', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo GERAL', '', 'ENVIADA', 'PB - 26 - REC - GRUPOGERAL', fixo=150, obs='Antes da Infobip 2976 (time)', cliques=22, lidas=138)
    add('RECUPERAÇÃO', '06/10/2026', '17:40', 'PB - 26 - REC - GRUPOVIP', VIP, '🔗 grupo VIP', '🟠 Fora do grupo VIP', '', 'ENVIADA', 'PB - 26 - REC - GRUPOVIP', fixo=172, obs='Antes da Infobip 2976 (time)', cliques=31, lidas=152)
    add('RECUPERAÇÃO', '22/10/2026', '16:07', 'REC VIP · acesso ao grupo pendente', VIP, '🔗 grupo VIP', '🟠 MQL fora do grupo VIP', DOC_REC, 'ENVIADA', 'pb_2026_11_rec_grupo_mql_u1', 'pb-2026-11-rec-grupo-mql', 844, 'pb_rec_grupo_mql', teste='SIM')
    add('RECUPERAÇÃO', '22/10/2026', '16:35', 'REC GERAL · acesso ao grupo pendente', GERAL, '🔗 grupo GERAL', '🟠 Base geral fora do grupo', DOC_REC, 'ENVIADA', 'pb_2026_11_rec_grupo_geral_u2', 'pb-2026-11-rec-grupo-geral', 1879, 'pb_rec_grupo_geral', teste='SIM')
    add('RECUPERAÇÃO', '27/10/2026', '18:10', 'REC ESP · vaga confirmada, falta entrar no grupo (5 especialistas)', VIP, '🔗 grupo VIP', '🟠 Fora do grupo VIP (planilha de leads 18h10): 1.094', DOC_REC, 'ENVIADA', 'pb_2026_11_rec_grupo_esp', 'pb-2026-11-rec-esp-vip', 1094, 'pb_rec_grupo_esp', 'Teste no 1203 às 17h55; o 1203 foi junto no envio', teste='SIM')
    add('RECUPERAÇÃO', '27/10/2026', '18:10', 'REC ESP · vaga confirmada, falta entrar no grupo (5 especialistas)', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo GERAL, sem quem está no VIP: 2.069', DOC_REC, 'ENVIADA', 'pb_2026_11_rec_grupo_esp', 'pb-2026-11-rec-esp-geral', 2069, 'pb_rec_grupo_esp', teste='SIM')
    for d, n, t in (('28/10/2026', 1, 'acesso ao grupo pendente'), ('29/10/2026', 2, 'avisos já saem no grupo'), ('30/10/2026', 3, 'pendência no cadastro')):
        add('RECUPERAÇÃO', d, '12:30', f'3 ao cubo · dia {n} · {t}', VIP, '🔗 grupo VIP / GERAL', '🟠 Fora do grupo (VIP e GERAL), lista puxada na hora', DOC_REC, 'PENDENTE', f'pb_2026_11_rec_3c_d{n}', obs='~R$ 220 · aguarda ok')

    sec('🔴 2 · AQUECIMENTO · LIVE 1 · seg 26/10 · 19h30 · reeleição e patrimônio')
    yt = 'https://www.youtube.com/watch?v='
    add('LIVE 1', '26/10/2026', '12:13', 'É hoje → live', yt + YT[1], '🔗 live', '🟢 No grupo (VIP e GERAL)', doc('AQ-LIVE1-A-LIVE'), 'ENVIADA', 'pb_2026_11_aq_live', 'pb-2026-11-aq-2610-no-grupo', 6362, 'pb_aq_live1_hoje', teste='SIM')
    add('LIVE 1', '26/10/2026', '12:13', 'Agenda das lives → grupo VIP', VIP, '🔗 grupo VIP', '🟠 Fora do grupo: MQL', doc('AQ-LIVE1-A1'), 'ENVIADA', 'pb_2026_11_aq_agenda', 'pb-2026-11-aq-2610-fora-mql', 998, 'pb_aq_agenda_escura_live1', teste='SIM')
    add('LIVE 1', '26/10/2026', '12:13', 'Agenda das lives → grupo GERAL', GERAL, '🔗 grupo GERAL', '🟠 Fora do grupo: GERAL', doc('AQ-LIVE1-A1'), 'ENVIADA', 'pb_2026_11_aq_agenda', 'pb-2026-11-aq-2610-fora-geral', 2400, 'pb_aq_agenda_escura_live1', teste='SIM')
    add('LIVE 1', '26/10/2026', '18:30', 'Falta 1 hora → live', yt + YT[1], '🔗 live', '🟢🟠 ' + TODOS, doc('AQ-LIVE1-A-LIVE'), 'ENVIADA', 'pb_2026_11_aq_live_v2', 'pb-2026-11-live1-1hora', 9594, 'pb_aq_live1_1hora', teste='SIM')
    add('LIVE 1', '26/10/2026', '19:30', 'Estamos ao vivo → live', yt + YT[1], '🔗 live', '🟢🟠 ' + TODOS, doc('AQ-LIVE1-A-LIVE'), 'ENVIADA', 'pb_2026_11_aq_live_v2', 'pb-2026-11-live1-aovivo', 9528, 'pb_aq_live1_aovivo', teste='SIM')

    for n, dia, tema in ((2, 'qua 28/10', 'herança sem briga'), (3, 'seg 02/11', 'testamento, doação ou seguro'), (4, 'qua 04/11', 'reforma tributária')):
        sec(f'🔴 {n + 1} · AQUECIMENTO · LIVE {n} · {dia} · 19h30 · {tema}')
        d = dia.split()[1] + '/2026'
        if n == 2:  # 28/10: refeita às 15h com a orientação da Ana (nomes de quem participa, fotos, fora do grupo → link do grupo)
            nomes = 'com Deyse Engel Brandt, Anthony Sodré e Renan Martins'
            for hora, peca, m, pub, tpl, cod, lk_, rot in (
                    ('16:30', f'É hoje → live · {nomes}', 'hoje', '🟢 No grupo: 7.753', 'pb_2026_11_live_hoje', 'AQ-LIVE2-A2', yt + YT[2], '🔗 live'),
                    ('16:30', 'É hoje → grupo VIP · acesso ao grupo pendente', 'hoje', '🟠 Fora do grupo VIP (MQL): 1.164', 'pb_2026_11_live_grupo_hoje', 'AQ-LIVE2-A2G', VIP, '🔗 grupo VIP'),
                    ('16:30', 'É hoje → grupo GERAL · acesso ao grupo pendente', 'hoje', '🟠 Fora do grupo GERAL (não MQL): 2.458', 'pb_2026_11_live_grupo_hoje', 'AQ-LIVE2-A2G', GERAL, '🔗 grupo GERAL'),
                    ('18:30', f'Falta 1 hora → live · {nomes}', '1hora', '🟢 No grupo', 'pb_2026_11_live_1hora', 'AQ-LIVE2-A2-1H', yt + YT[2], '🔗 live'),
                    ('18:30', 'Falta 1 hora → grupo VIP · acesso não concluído', '1hora', '🟠 Fora do grupo VIP (MQL)', 'pb_2026_11_live_grupo_1hora', 'AQ-LIVE2-A2G-1H', VIP, '🔗 grupo VIP'),
                    ('18:30', 'Falta 1 hora → grupo GERAL · acesso não concluído', '1hora', '🟠 Fora do grupo GERAL (não MQL)', 'pb_2026_11_live_grupo_1hora', 'AQ-LIVE2-A2G-1H', GERAL, '🔗 grupo GERAL'),
                    ('19:30', f'Ao vivo → live · {nomes}', 'aovivo', '🟢🟠 ' + TODOS, 'pb_2026_11_live_aovivo', 'AQ-LIVE2-A2-AV', yt + YT[2], '🔗 live')):
                pubid = 'no-grupo' if pub.startswith('🟢 ') else 'fora-mql' if 'VIP' in pub else 'fora-geral' if 'GERAL' in pub else 'todos'
                feito = ENVIADOS_L2.get((m, pubid))
                add('LIVE 2', d, hora, peca, lk_, rot, pub, doc(cod), 'ENVIADA' if feito else 'AGENDADA' if m == 'aovivo' else 'PENDENTE', tpl, arte=f'pb_aq_live2_{m}_conv4',
                    bulk=f'pb-2026-11-live2-{m}-{pubid}' if feito else None, fixo=feito, real=feito and REAL_L2[m], teste='SIM' if feito else '', obs=('Arte com Deyse, Anthony e Renan · teste no 1203 às ' + ('15h52' if m == 'hoje' else '19h15 · 3 bulks: pb-2026-11-live2-aovivo-no-grupo 7.715, -fora-mql 1.111, -fora-geral 2.415' if m == 'aovivo' else '18h50 · saiu às 18h51 (atrasado, com ok do Marcos Paulo) · 45 que entraram no grupo passaram para o envio do no grupo')) if feito else '⏰ AGENDADA · teste no 1203 às 19h15 · envio às 19h30 · ~R$ 790' if m == 'aovivo' else ('⏳ AGUARDA SUA AUTORIZAÇÃO · teste no 1203 às ' + ('18h15' if m == '1hora' else '19h15') + ' · ' + ('~R$ 796 os 3 públicos' if m == '1hora' else '~R$ 796')))
            continue
        for hora, peca, m in (('09:30', 'É hoje → live', 'hoje'), ('18:30', 'Falta 1 hora → live', '1hora'), ('19:30', 'Estamos ao vivo → live', 'aovivo')):
            add(f'LIVE {n}', d, hora, peca, yt + YT[n], '🔗 live', '🟢🟠 ' + TODOS, doc(f'AQ-LIVE{n}-A{n}'), 'PENDENTE', 'pb_2026_11_aq_live_v2', arte=f'pb_aq_live{n}_{m}_esp',
                obs='~R$ 670 · ' + ('arte dos especialistas pronta' if n == 2 else 'arte a gerar (gera-arte-especialistas.js)') + (' · data a confirmar (04 ou 06/11)' if n == 4 else ''))

    def regua(fases):
        for p in MAN:
            if p['canal'] != 'API' or p['fase'] not in fases: continue
            st = 'PENDENTE'
            obs = ('Aguarda definição · ' if p['status'] == 'aguarda definição' else 'Copy em revisão · ') + ('~R$ 165' if p['codigo'].endswith('01G') else '~R$ 470' if p['codigo'].endswith('-01') and not p['codigo'].startswith('REP') else '~R$ 945')
            add(p['fase'], p['data'] + '/2026', hh(p['hora']), f"{p['peca']} · {p['ideia']}", p['botao'].split(' · ')[0], '🔗 grupo do público' if 'sndflw' in p['botao'] else '🔗 aula',
                PUB(p['publico']), doc(p['codigo']), st, p['template'] or 'a criar', obs=obs)
    sec('🟡 6 · PONTE · dom 08/11 · amanhã começa · no grupo → aula, fora → grupo do público')
    regua(('PONTE',))
    temas = {1: 'o problema', 2: 'a solução + calculadora O Número', 3: 'o sistema + convite (só e-mail e grupo levam a oferta)'}
    for n in (1, 2, 3):
        sec(f'🟣 {n + 6} · CPL {n} · {("09", "10", "11")[n - 1]}/11 · 19h30 · {temas[n]}')
        regua((f'CPL {n}',))
    sec('⚪ 10 · REPLAY · qui 12/11 · só se o Arthur liberar o anúncio do replay (CH-05) · treplay, carrinho e fechamento sem API (oferta vira Marketing)')
    regua(('REPLAY',))

    sec('⚙️ 11 · AUTOMÁTICO · confirmação e onboarding (time, antes da régua) · números lidos do relatório')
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
    L.append(['TOTAL PROJETADO', '', '', 'Realizado + pendente: 3 × R$ 220 (3 ao cubo) + 3 × R$ 800 (Live 2) + 6 × R$ 670 (lives 3 e 4) + R$ 635 (ponte) + 15 × R$ 945 (CPLs); replay (2 × R$ 945) fora, até o CH-05'] +
             [''] * 19 + [f'=X{t1}+3*220+3*800+6*670+635+15*945', f'=TEXT(X{t2};"R$ #,##0.00")&" · sem teto (orçamento aprovado pelo Arthur)"'] + [''] * 6)
    L[topo - 1][0] = f'="💰 GASTO ATÉ AGORA (API, só Utilidade): "&TEXT(X{t1};"R$ #,##0.00")&"   ·   PROJETADO ATÉ 15/11: "&TEXT(X{t2};"R$ #,##0.00")&"   ·   R$ 0,07 por envio"'
    return L, secoes, cabs, t1, t2

if __name__ == '__main__':
    L, secoes, cabs, t1, t2 = monta()
    N = len(L)
    ponte('formatar', PB, 'API', json.dumps({'zerar': 'A1:AE300'}))
    ponte('limpar', PB, "'API'!A1:AE300")
    ponte('gravar', PB, f"'API'!A1:AE{N}", json.dumps(L))
    # visual igual ao das outras abas (monta-abas-modelo.py): título, leitura, gasto, seções por cor, cabeçalhos, bordas
    CORES = {'🔁': '#F4CCCC', '🔴': '#FCE5CD', '🟣': '#D9D2E9', '⚪': '#EFEFEF', '⚙️': '#E6E6E6', '🟡': '#FFF2CC'}
    R = [{'r': f'A1:AE{N}', 'tam': 10, 'v': 'middle', 'cor': '#1D1D1B'},
         {'r': 'A1:AE1', 'mesclar': 1, 'fundo': '#1D1D1B', 'cor': '#FFFFFF', 'negrito': 1, 'tam': 14},
         {'r': 'A2:AE2', 'mesclar': 1, 'fundo': '#FBF8F3', 'cor': '#555555', 'tam': 9, 'quebra': 1},
         {'r': 'A3:AE3', 'mesclar': 1, 'fundo': '#EF7D00', 'cor': '#FFFFFF', 'negrito': 1, 'tam': 12}]
    for s in secoes: R.append({'r': f'A{s}:AE{s}', 'mesclar': 1, 'fundo': next((c for k, c in CORES.items() if L[s - 1][0].startswith(k)), '#EFEFEF'), 'negrito': 1, 'tam': 11})
    for c in cabs: R.append({'r': f'A{c}:AE{c}', 'fundo': '#434343', 'cor': '#FFFFFF', 'negrito': 1, 'tam': 9, 'quebra': 1, 'h': 'center'})
    ini = [c + 1 for c in cabs]; fim = [s - 2 for s in secoes[1:]] + [t1 - 2]
    for a, b in zip(ini, fim):
        if b >= a: R += [{'r': f'A{a}:AE{b}', 'borda': '#D9D9D9'}, {'r': f'A{a}:A{b}', 'negrito': 1}]
    R += [{'r': f'A{t1}:AE{t2}', 'fundo': '#FFF2CC', 'negrito': 1, 'tam': 11}]
    alt = [[1, 1, 34], [2, 1, 30], [3, 1, 30]] + [[s, 1, 28] for s in secoes] + [[c, 1, 34] for c in cabs] + [[a, b - a + 1, 60] for a, b in zip(ini, fim) if b >= a]
    larg = [110, 85, 70, 330, 110, 230, 110, 75, 55, 90] + [75] * 9 + [90, 75, 75, 200, 90, 260, 200, 90, 80, 80, 120, 110]
    ponte('formatar', PB, 'API', json.dumps({'regras': R, 'alturas': alt, 'larguras': [[i + 1, w] for i, w in enumerate(larg)], 'congelar': 0}))
    print(json.dumps({'linhas': len(L), 'secoes': secoes, 'cabecalhos': cabs, 'totais': [t1, t2]}))
