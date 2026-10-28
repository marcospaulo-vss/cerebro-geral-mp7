"""Monta as abas CONFIG, NOTAS, E-MAIL, GRUPO, AGENDA e INSCRITOS da planilha de mensageria do PB no modelo da planilha
do ATM 2 (só o formato; o conteúdo é todo do Patrimônio Brasil) e aplica o visual de seções em todas, inclusive na API.
Lê as abas antigas do PB do backup (PB_BACKUP=pasta com EMAIL.ler.json, GRUPO (ANTIGA).ler.json e LIGAÇÃO.ler.json), o notas.md do projeto
e o manifesto da régua completa (PB_MANIFESTO, saída do gera-regua-completa.py) com os ids dos docs em cpl/drive-ids.tsv.
Uso: PB_BACKUP=<pasta> PB_MANIFESTO=<manifesto.json> python3 -I monta-abas-modelo.py [config notas email grupo ligacao dashboard agenda inscritos]"""
import json, os, re, subprocess
PB = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
AQUI = os.path.dirname(os.path.abspath(__file__))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
BK = os.environ['PB_BACKUP']
VIP, GERAL = 'https://sndflw.com/i/patrimonio-brasil', 'https://sndflw.com/i/leLpKuo5JJnax63biG07'
YT = 'https://www.youtube.com/watch?v='
LIVES = [('Live 1 · seg 26/10', 'ZqeIRZK-GQI', 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'),
         ('Live 2 · qua 28/10', 'c_mM1GfBEcg', 'Como falar de herança com a família sem virar briga?'),
         ('Live 3 · seg 02/11', 'TdEQuWMrjvM', 'Testamento, doação ou seguro de vida evitam o inventário?'),
         ('Live 4 · qua 04/11', 'hp8sm-HKxLs', 'Como a reforma tributária muda o imposto que seus filhos vão pagar?')]
CORES = {'🔁': '#F4CCCC', '🔴': '#FCE5CD', '🟣': '#D9D2E9', '⚪': '#EFEFEF', '⚙️': '#E6E6E6', '🔵': '#CFE2F3', '🟢': '#D9EAD3', '🟡': '#FFF2CC'}

def ponte(*a):
    r = subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=300)
    d = json.loads(r.stdout)
    if not d.get('ok'): raise SystemExit(f'{a[0]} {a[2:3]}: {d.get("erro")}')
    return d['r']

def col(n):
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s

class Aba:
    """Monta título, linha de leitura, resumo e seções (título + cabeçalho + linhas), e depois grava e formata."""
    def __init__(self, nome, titulo, como, cab):
        self.nome, self.cab, self.n = nome, cab, len(cab)
        self.L, self.secoes, self.cabs, self.dados, self.totais = [], [], [], [], []
        self.linha([titulo]); self.linha([como]); self.linha(['']); self.resumo = 3
    def linha(self, r):
        r = ["'" + c if isinstance(c, str) and re.match(r'^\d{1,2}/\d{1,2}(/\d{4})?$', c) else c for c in r]  # data como texto
        self.L.append((list(r) + [''] * self.n)[:self.n]); return len(self.L)
    def secao(self, titulo):
        self.fecha()
        if len(self.L) > 3: self.linha([''])
        self.secoes.append(self.linha([titulo])); self.cabs.append(self.linha(self.cab)); self.ini = len(self.L) + 1
    def fecha(self):
        if getattr(self, 'ini', None) and len(self.L) >= self.ini: self.dados.append((self.ini, len(self.L)))
        self.ini = None
    def total(self, r): self.fecha(); self.linha(['']); self.totais.append(self.linha(r))
    def grava(self, larguras, alt_dados=24):
        self.fecha()
        u, N = col(self.n), len(self.L)
        ponte('formatar', PB, self.nome, json.dumps({'zerar': f'A1:{col(max(self.n, 31))}300'}))
        ponte('limpar', PB, f"'{self.nome}'!A1:{col(max(self.n, 31))}300")
        ponte('gravar', PB, f"'{self.nome}'!A1:{u}{N}", json.dumps(self.L))
        R = [{'r': f'A1:{u}{N}', 'tam': 10, 'v': 'middle', 'cor': '#1D1D1B'},
             {'r': f'A1:{u}1', 'mesclar': 1, 'fundo': '#1D1D1B', 'cor': '#FFFFFF', 'negrito': 1, 'tam': 14},
             {'r': f'A2:{u}2', 'mesclar': 1, 'fundo': '#FBF8F3', 'cor': '#555555', 'tam': 9, 'quebra': 1}]
        if self.L[2][0]: R.append({'r': f'A3:{u}3', 'mesclar': 1, 'fundo': '#EF7D00', 'cor': '#FFFFFF', 'negrito': 1, 'tam': 12})
        for s in self.secoes:
            R.append({'r': f'A{s}:{u}{s}', 'mesclar': 1, 'fundo': next((c for k, c in CORES.items() if self.L[s - 1][0].startswith(k)), '#EFEFEF'), 'negrito': 1, 'tam': 11})
        for c in self.cabs: R.append({'r': f'A{c}:{u}{c}', 'fundo': '#434343', 'cor': '#FFFFFF', 'negrito': 1, 'tam': 9, 'quebra': 1, 'h': 'center'})
        for a, b in self.dados: R += [{'r': f'A{a}:{u}{b}', 'borda': '#D9D9D9'}, {'r': f'A{a}:A{b}', 'negrito': 1}]
        for t in self.totais: R.append({'r': f'A{t}:{u}{t}', 'fundo': '#FFF2CC', 'negrito': 1, 'tam': 11})
        alt = [[1, 1, 34], [2, 1, 30], [3, 1, 30]] + [[s, 1, 28] for s in self.secoes] + [[c, 1, 34] for c in self.cabs] + [[a, b - a + 1, alt_dados] for a, b in self.dados]
        ponte('formatar', PB, self.nome, json.dumps({'regras': R, 'alturas': alt, 'larguras': [[i + 1, w] for i, w in enumerate(larguras)], 'congelar': 0}))
        print(self.nome, N, 'linhas,', len(self.secoes), 'seções')

def lk(url, rot): return f'=HYPERLINK("{url}";"{rot}")' if url.startswith('http') else url

def config():
    a = Aba('CONFIG', '⚙️ CONFIG · Seminário Patrimônio Brasil · tudo o que a mensageria do PB usa', 'Uma linha por item: o valor, onde fica, o status e a observação. Só do Patrimônio Brasil.', ['ITEM', 'VALOR', 'ONDE', 'STATUS', 'OBSERVAÇÃO'])
    a.L[2] = [''] * 5
    a.secao('🔵 PADRÃO DE NOME')
    a.linha(['Tag do evento', 'pb-2026-11', 'Todo template, disparo, lista e campanha', 'PADRÃO', 'Template pb_2026_11_… · Infobip [pb-2026-11] … · bulkId pb-2026-11-…'])
    a.linha(['Listas no AC', '667 NO GRUPO · 668 FORA MQL · 669 FORA GERAL', 'ActiveCampaign', 'JÁ EXISTE', 'Refeitas a partir da planilha de leads antes de cada envio'])
    a.secao('🔵 EVENTO')
    a.linha(['Seminário', 'Patrimônio Brasil · 09, 10 e 11/11, 19h30 (Brasília)', 'patrimoniobrasil.com.br', 'CONFIRMADO', 'Seminário conjunto dos Diamantes Vermelhos; 5 especialistas'])
    a.linha(['Depois das aulas', 'Replay 12/11 · treplay 13/11 · carrinho fecha 15/11', '', 'A DEFINIR', 'Régua de replay e fechamento a montar'])
    for nome, yid, tema in LIVES: a.linha([nome + ' · 19h30', lk(YT + yid, YT + yid), 'YouTube', 'NO AR', tema])
    a.secao('🟢 GRUPOS (SendFlow)')
    a.linha(['Grupo VIP (MQL)', lk(VIP, VIP), 'SendFlow', 'NO AR', 'Botão dos MQL fora do grupo'])
    a.linha(['Grupo GERAL', lk(GERAL, GERAL), 'SendFlow', 'NO AR', 'Botão da base geral fora do grupo'])
    a.secao('🔵 NÚMEROS')
    a.linha(['Infobip · Patrimônio Brasil', 'final 2976', 'Remetente de toda API do PB', 'ATIVO', 'Ordem do Marcos Paulo em 27/10: toda API do PB sai por este número'])
    a.linha(['Infobip · Dra. Elaine', 'final 1864', 'Só para a Dra. Elaine', 'NÃO USAR NO PB', ''])
    a.linha(['Teste antes de disparo', 'final 1203', '', 'REGRA', 'Teste de 15 a 10 min antes de todo disparo; o 1203 também vai junto no envio'])
    a.linha(['Quem pediu Sair', 'tabela WBKD4nFRvMeFJ1dC', 'n8n', 'ATIVO', 'Tirada de toda lista de API'])
    a.secao('🟡 CUSTO')
    a.linha(['Utilidade', 'R$ 0,07 por envio', 'Infobip 2976', 'MEDIDO', 'Medido em 22/10'])
    a.linha(['Marketing', '~R$ 0,35 por envio', '', 'NÃO USAR', 'Template que vira Marketing não é usado'])
    a.linha(['Orçamento de API', 'Sem teto fixo', '', 'COM O ARTHUR', 'O que o Arthur aprovar (projeção em planos/projecao-custo-api.md)'])
    a.secao('🔵 PLANILHAS, DOCUMENTOS E ARTES')
    a.linha(['Planilha de leads', lk('https://docs.google.com/spreadsheets/d/1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0/edit', 'abrir'), 'Abas Recuperação Grupo VIP e Geral', 'ATIVA', 'Base de toda lista de envio'])
    a.linha(['Mensageria de recuperação', lk('https://docs.google.com/document/d/1VqIeH_yBc90LH-8hL0ke2OejiH21yKDF9eDGqcZpB1I/edit', 'abrir'), 'Google Docs', 'PARA REVISÃO', 'Copies de API e e-mail da recuperação'])
    a.linha(['Plano de recuperação (Arthur)', lk('https://docs.google.com/document/d/1zuSNNdHlXyz9Mmb8YE37ciHObAebBZyzOkB_RMkVt8k/edit', 'abrir'), 'Google Docs', 'ENVIADO', 'Quantos, canal, quem e datas'])
    a.linha(['Régua para revisão', lk('https://drive.google.com/drive/folders/15LqpXTirD28921vzrYesiUtnC1qa2oLi', 'abrir pasta'), 'Drive', 'ATIVA', 'Um Google Doc por peça'])
    a.linha(['Artes', 'Identidade dos especialistas (fundo branco, arcos laranja, 5 especialistas)', 'gist das artes · gera-arte-especialistas.js', 'PADRÃO', 'Base: criativo oficial do PB no Drive'])
    a.grava([230, 330, 260, 130, 420])

def notas():
    a = Aba('NOTAS', '📝 NOTAS · Patrimônio Brasil · tudo o que foi feito, na ordem', 'Vem do notas.md do projeto. Uma linha por ação.', ['DATA', 'HORA', 'CANAL', 'AÇÃO / ALTERAÇÃO', 'DETALHE / RESULTADO', 'STATUS', 'IMPORTÂNCIA', 'QUEM', 'OBSERVAÇÃO'])
    a.L[2] = [''] * 9
    data, linhas = '', []
    for ln in open(os.path.join(AQUI, '../../notas.md'), encoding='utf-8'):
        m = re.match(r'## (\d\d/\d\d/\d{4})', ln)
        if m: data = m.group(1); continue
        if not ln.startswith('| ') or ln.startswith('| Hora') or ln.startswith('|---'): continue
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) < 5: continue
        hora, d = c[0], data
        m = re.match(r'(\d\d/\d\d)\s+(.*)', hora)
        if m: d, hora = m.group(1) + '/2026', m.group(2)
        txt = re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', c[2]).replace('**', '').replace('`', '')
        linhas.append([d, hora, c[1], txt[:300], txt[300:900], c[3], c[4], 'Claude', ''])
    a.secao('🔵 AÇÕES DO PROJETO')
    for r in linhas: a.linha(r)
    a.grava([95, 70, 80, 520, 420, 95, 95, 80, 160], alt_dados=40)

MAN = json.load(open(os.environ['PB_MANIFESTO']))  # gera-regua-completa.py
DOCS = dict(l.rstrip('\n').split('\t') for l in open(os.path.join(AQUI, '../../cpl/drive-ids.tsv')) if '\t' in l)
def bk(nome): return json.load(open(os.path.join(BK, nome)))['r']
def doc(cod): return lk(f'https://docs.google.com/document/d/{DOCS[cod]}/edit', '📄 abrir copy') if cod in DOCS else ''
def hh(h): return re.sub(r'^(\d{1,2})h(\d\d)?$', lambda m: f'{int(m.group(1)):02d}:{m.group(2) or "00"}', h)
def assunto(p):
    md = p.get('corpo') or open(os.path.join(AQUI, '../..', p['arquivo'])).read()
    m = re.search(r'\*\*Assunto:\*\* (.+)', md); n = re.search(r'\*\*Pré-cabeçalho:\*\* (.+)', md)
    return (m.group(1).strip() if m else ''), (n.group(1).strip() if n else '')
def pub(s):
    if s == 'ver arquivo': return 'Toda a base (no grupo + fora VIP + fora GERAL)'
    return s[0].upper() + s[1:]
def obs(p): return 'Aguarda definição (ver colchetes no doc)' if p['status'] == 'aguarda definição' else 'Copy em revisão'
def da_regua(canal, fases):
    for p in MAN:
        if p['canal'] == canal and p['fase'] in fases: yield p
SECOES = [('🔴', 'AQUECIMENTO · LIVES 2 A 4 · 28/10, 02/11 e 04/11', ('AQUECIMENTO',)), ('🟡', 'CONTAGEM E PONTE · 04 a 08/11', ('CONTAGEM', 'PONTE')),
          ('🟣', 'CPL 1 · seg 09/11 · o problema', ('CPL 1',)), ('🟣', 'CPL 2 · ter 10/11 · a solução + calculadora O Número', ('CPL 2',)),
          ('🟣', 'CPL 3 · qua 11/11 · o sistema + abertura da Sessão de Viabilidade', ('CPL 3',)), ('⚪', 'REPLAY · qui 12/11', ('REPLAY',)),
          ('⚪', 'TREPLAY · sex 13/11', ('TREPLAY',)), ('⚪', 'CARRINHO · sáb 14/11', ('CARRINHO',)), ('⚪', 'FECHAMENTO · dom 15/11', ('FECHAMENTO',))]

def email():
    old = bk('EMAIL.ler.json')
    cab = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'HORÁRIO REAL', 'TESTE', 'STATUS', 'ENVIADOS', 'ENTREGUES', '% ENTREGA',
           'ABERTOS', '% ABERTURA', 'CLIQUES', '% CLIQUE', 'FALHAS', '% FALHAS', 'TIPO', 'ASSUNTO', 'PRÉ-CABEÇALHO', 'CAMPANHA AC', 'IDEIA CENTRAL', 'OBSERVAÇÃO']
    a = Aba('E-MAIL', '📧 E-MAIL · ActiveCampaign · Seminário Patrimônio Brasil', 'Como ler: cada seção é uma etapa, em ordem de horário · STATUS: ENVIADA, AGENDADA, PENDENTE, CANCELADA · voz do conjunto, assinado "Especialistas do Patrimônio Brasil" · sem custo · copy de cada peça no Google Doc (coluna COPY)', cab)
    st = {'ENVIADO': 'ENVIADA', 'REVISÃO': 'PENDENTE'}
    def conv(r):
        dt = r[1].split(' ')
        return [r[0] or 'AUTOMÁTICO', dt[0], dt[1] if len(dt) > 1 else '', r[2], lk(r[3], '🔗 link') if r[3].startswith('http') else r[3], r[4], r[5], dt[1] if r[6] == 'ENVIADO' and len(dt) > 1 else '',
                '', st.get(r[6], r[6]), r[7], r[8], r[9], r[10], r[11], r[12], r[13], r[14], r[15], r[17], '', '', r[16], '', '']
    dados = [r + [''] * 18 for r in old[1:40] if r[2] and r[0] not in ('TOTAL REALIZADO',) and not r[0].startswith('CPL')]
    for t_, f in [('⚙️ 1 · AUTOMÁTICO · onboarding (time)', lambda r: r[17] == 'AUTOMAÇÃO'), ('🔴 2 · AQUECIMENTO · LIVE 1 · seg 26/10', lambda r: r[0] == 'AQUECIMENTO'),
                  ('🔁 3 · RECUPERAÇÃO DO GRUPO · fora do grupo · E1 a E5', lambda r: r[0] == 'RECUPERAÇÃO')]:
        a.secao(t_)
        for r in dados:
            if f(r): a.linha(conv(r))
    for k, (em, tit, fases) in enumerate(SECOES, 4):
        a.secao(f'{em} {k} · {tit}')
        for p in da_regua('E-mail', fases):
            if p['fase'] == 'AQUECIMENTO' and p['data'] in ('26/10',): continue
            ass, pre = assunto(p)
            pp = pub(p['publico'])
            if p['fase'] == 'AQUECIMENTO' and p['peca'].count(' · ') >= 4: pp = p['peca'].split(' · ')[-1][0].upper() + p['peca'].split(' · ')[-1][1:]
            hora = '16:30' if ' tarde ' in p['peca'] else hh(p['hora'])
            a.linha([p['fase'], p['data'] + '/2026', hora, p['peca'].replace('`', ''), p['botao'] if p['botao'].startswith('[') else '', pp, doc(p['codigo']), '', '', 'PENDENTE',
                     '', '', '', '', '', '', '', '', '', 'DISPARO', ass, pre, '', p['ideia'], '⛔ BLOQUEADO NO AC: revisão da importação de hoje parou as campanhas 3744 a 3746 (0 enviados) · reenvio assim que o AC liberar' if p['codigo'].startswith('AQ-LIVE2') else obs(p)])
    fim = len(a.L)
    a.total(['TOTAL REALIZADO', '', '', 'Só as linhas ENVIADA', '', '', '', '', '', '', f'=SUMIF(J1:J{fim};"ENVIADA";K1:K{fim})', '', '', f'=SUMIF(J1:J{fim};"ENVIADA";N1:N{fim})', '', f'=SUMIF(J1:J{fim};"ENVIADA";P1:P{fim})'])
    a.L[2][0] = f'="📧 E-MAILS ENVIADOS ATÉ AGORA: "&TEXT(K{len(a.L)};"#,##0")&"   ·   PEÇAS: "&COUNTIF(J1:J{fim};"ENVIADA")&" enviadas, "&COUNTIF(J1:J{fim};"PENDENTE")&" pendentes"'
    a.grava([110, 85, 70, 300, 90, 260, 110, 75, 55, 90] + [75] * 9 + [90, 300, 240, 100, 300, 220])

def grupo():
    old = bk('GRUPO (ANTIGA).ler.json')
    cab = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'HORÁRIO REAL', 'TESTE', 'STATUS', 'IDEIA CENTRAL', 'FORMATO', 'CONTA (SENDFLOW)', 'ARTE', 'ENVIADOS', 'OBSERVAÇÃO']
    a = Aba('GRUPO', '📲 GRUPOS · SendFlow · Seminário Patrimônio Brasil', 'Como ler: cada seção é uma etapa, em ordem de horário · mensagens para quem já está nos grupos (VIP e GERAL) · STATUS: ENVIADA, AGENDADA, PENDENTE, CANCELADA · copy no Google Doc (coluna COPY)', cab)
    a.secao('🔴 1 · AQUECIMENTO · avisos das lives (plano do time)')
    for r in old[1:10]:
        r = r + [''] * 11
        if not r[3] or not r[0].startswith('AQUEC'): continue
        a.linha([r[0], r[1], r[2], r[3], lk(r[4], '🔗 live') if r[4].startswith('http') else r[4], 'Grupos VIP e GERAL', lk(r[5], '📄 abrir copy') if r[5].startswith('http') else r[5],
                 '', '', 'CANCELADA' if r[1].startswith('28/10') else 'PENDENTE', 'aviso da live do dia', 'texto', '', '', '',
                 'Cancelada: na Live 2 só API e e-mail, nada no grupo (Marcos Paulo e Ana Vieira, 28/10)' if r[1].startswith('28/10') else 'Roteiro: convite de live sai por API, e-mail, SMS e ligação, não como rotina no grupo; confirmar se vai'])
    for k, (em, tit, fases) in enumerate(SECOES[1:], 2):
        a.secao(f'{em} {k} · {tit}')
        for p in da_regua('Grupo', fases):
            fmt = 'nome + descrição' if 'descrição' in p['peca'] else 'vídeo' if 'vídeo' in p['peca'] else 'PDF' if 'material' in p['peca'] else 'áudio' if 'áudio' in p['peca'] else 'imagem + texto' if p['arte'] not in ('—', '') else 'texto'
            a.linha([p['fase'], p['data'] + '/2026', hh(p['hora']), p['peca'], p['botao'] if p['botao'] not in ('—',) else '', pub(p['publico']), doc(p['codigo']), '', '', 'PENDENTE',
                     p['ideia'], fmt, '', p['arte'].replace('`', ''), '', obs(p)])
    fim = len(a.L)
    a.L[2][0] = f'="📲 GRUPOS: "&COUNTIF(J1:J{fim};"ENVIADA")&" mensagens feitas · "&COUNTIF(J1:J{fim};"PENDENTE")&" pendentes"'
    a.grava([120, 85, 70, 300, 110, 180, 110, 75, 55, 90, 320, 110, 120, 200, 80, 260])

def ligacao():
    old = bk('LIGAÇÃO.ler.json')
    cab = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'STATUS', 'ENTREGUES', 'ATENDIDOS', 'CUSTO (R$)', 'OBSERVAÇÃO']
    a = Aba('LIGAÇÃO', '📞 LIGAÇÃO · Seminário Patrimônio Brasil', 'Lembrete por ligação nos dias de aula (concepção, seção 13). Quem faz e para quem: a definir com o Arthur.', cab)
    a.secao('🟣 1 · AULAS · 09, 10 e 11/11')
    for p in da_regua('Ligação', ('CPL 1', 'CPL 2', 'CPL 3')):
        a.linha([p['fase'], p['data'] + '/2026', hh(p['hora']), p['peca'], p['botao'], pub(p['publico']), doc(p['codigo']), 'PENDENTE', '', '', '', obs(p)])
    a.secao('⚪ 2 · REPLAY E TREPLAY · 12 e 13/11 (plano do time)')
    for r in old[1:]:
        r = r + [''] * 11
        if r[0] in ('REPLAY', 'TREPLAY'): a.linha([r[0], r[1], r[2], r[3], '', '[a definir]', '', 'PENDENTE', '', '', '', 'A definir'])
    a.grava([110, 85, 70, 280, 110, 220, 110, 90, 80, 80, 90, 260])

def dashboard():
    cab = ['CANAL', 'PEÇAS NA RÉGUA', 'ENVIADAS', 'PENDENTES', 'ENVIOS (PESSOAS)', 'ABERTOS / LIDAS', 'CLIQUES', 'FALHAS', 'CUSTO (R$)', 'ONDE']
    a = Aba('DASHBOARD', '📊 DASHBOARD · Seminário Patrimônio Brasil · visão consolidada da mensageria', 'Tudo por fórmula, das abas API, E-MAIL, GRUPO e LIGAÇÃO (e do PAINEL, que lê a Infobip). Régua completa e um Google Doc por peça no Drive (CONFIG).', cab)
    a.L[2] = [''] * 10
    a.secao('🔵 POR CANAL')
    c = lambda aba, col, st: f'=COUNTIF(\'{aba}\'!{col}:{col};"{st}")'
    s = lambda aba, scol, vcol: f'=SUMIF(\'{aba}\'!{scol}:{scol};"ENVIADA";\'{aba}\'!{vcol}:{vcol})'
    a.linha(['📱 API (Infobip 2976)', f"=COUNTIF('API'!J:J;\"ENVIADA\")+COUNTIF('API'!J:J;\"PENDENTE\")", c('API', 'J', 'ENVIADA'), c('API', 'J', 'PENDENTE'),
             s('API', 'J', 'K'), s('API', 'J', 'L'), s('API', 'J', 'P'), s('API', 'J', 'R'), s('API', 'J', 'X'), 'aba API'])
    a.linha(['📧 E-mail (AC)', f"=COUNTIF('E-MAIL'!J:J;\"ENVIADA\")+COUNTIF('E-MAIL'!J:J;\"PENDENTE\")", c('E-MAIL', 'J', 'ENVIADA'), c('E-MAIL', 'J', 'PENDENTE'),
             s('E-MAIL', 'J', 'K'), s('E-MAIL', 'J', 'N'), s('E-MAIL', 'J', 'P'), s('E-MAIL', 'J', 'R'), 0, 'aba E-MAIL'])
    a.linha(['📲 Grupo (SendFlow)', f"=COUNTIF('GRUPO'!J:J;\"ENVIADA\")+COUNTIF('GRUPO'!J:J;\"PENDENTE\")", c('GRUPO', 'J', 'ENVIADA'), c('GRUPO', 'J', 'PENDENTE'), '', '', '', '', 0, 'aba GRUPO'])
    a.linha(['📞 Ligação', f"=COUNTIF('LIGAÇÃO'!H:H;\"ENVIADA\")+COUNTIF('LIGAÇÃO'!H:H;\"PENDENTE\")", c('LIGAÇÃO', 'H', 'ENVIADA'), c('LIGAÇÃO', 'H', 'PENDENTE'), '', '', '', '', '', 'aba LIGAÇÃO'])
    f_ = len(a.L)
    a.total(['TOTAL'] + [f'=SUM({col(k)}{f_ - 3}:{col(k)}{f_})' for k in range(2, 10)] + [''])
    a.secao('🟡 CUSTO DE API')
    a.linha(['Gasto até agora', '', '', '', '', '', '', '', "=VLOOKUP(\"TOTAL REALIZADO\";'API'!A:X;24;0)", 'R$ 0,07 por envio Utilidade'])
    a.linha(['Projetado até 15/11', '', '', '', '', '', '', '', "=VLOOKUP(\"TOTAL PROJETADO\";'API'!A:X;24;0)", 'sem teto: orçamento aprovado pelo Arthur'])
    a.grava([220, 120, 100, 100, 130, 130, 100, 100, 120, 260])
def agenda():
    a = Aba('AGENDA', '🗓️ AGENDA · Patrimônio Brasil · o que saiu e o que está marcado', 'Uma linha por envio ou tarefa, em ordem de horário (Brasília).', ['QUANDO', 'CANAL', 'AÇÃO', 'STATUS', 'QUEM', 'CUSTO', 'OBSERVAÇÃO'])
    a.L[2] = [''] * 7
    a.secao('🟢 FEITO')
    for r in [('2026-10-22 16:07', 'API', 'Recuperação VIP (844)', 'FEITO', 'Claude', 'R$ 59,08', ''), ('2026-10-22 16:35', 'API', 'Recuperação GERAL (1.879)', 'FEITO', 'Claude', 'R$ 131,53', ''),
              ('2026-10-26 12:13', 'API', 'Live 1 · é hoje (no grupo) + agenda (fora VIP e GERAL)', 'FEITO', 'Claude', 'R$ 683,20', '9.760 envios'),
              ('2026-10-26 12:14', 'E-mail', 'E1 agenda das lives (3 listas)', 'FEITO', 'Claude', 'R$ 0', '10.147 envios'),
              ('2026-10-26 18:30', 'API + e-mail', 'Live 1 · falta 1 hora', 'FEITO', 'Claude', 'R$ 671,58', 'API 9.594 · e-mail 10.143'),
              ('2026-10-26 19:30', 'API + e-mail', 'Live 1 · ao vivo', 'FEITO', 'Claude', 'R$ 666,96', 'API 9.528 · e-mail 10.142'),
              ('2026-10-27 15:45', 'Chat', 'Plano de recuperação para o Arthur', 'FEITO', 'Claude', '', 'Doc no Drive; ok do custo pendente'),
              ('2026-10-27 18:10', 'API', 'Recuperação com a arte dos especialistas (VIP 1.094 + GERAL 2.069)', 'FEITO', 'Claude', 'R$ 221,41', 'Teste no 1203 às 17h55')]:
        a.linha(r)
    a.secao('🟡 MARCADO OU PENDENTE')
    for r in [('2026-10-28 15:55', 'API', 'Live 2 · é hoje (no grupo 7.753 → live · fora VIP 1.164 e fora GERAL 2.458 → grupo)', 'FEITO', 'Claude', '~R$ 796', '11.375 aceitos, 0 rejeitados · teste no 1203 às 15h52'),
              ('2026-10-28 tarde', 'E-mail', 'Live 2 · é hoje (E3, E3G)', 'BLOQUEADO', 'AC', 'R$ 0', 'AC parou as campanhas (revisão da importação de hoje) · reenviar quando liberar'),
              ('2026-10-28 18:30', 'API', 'Live 2 · falta 1 hora (no grupo → live · fora VIP/GERAL → grupo)', 'AGUARDA OK', 'Claude', '~R$ 796', 'Teste no 1203 às 18h15 · precisa da autorização do Marcos Paulo'),
              ('2026-10-28 18:30', 'E-mail', 'Live 2 · falta 1 hora (E4, E4G)', 'BLOQUEADO', 'AC', 'R$ 0', 'Depende do AC liberar'),
              ('2026-10-28 19:30', 'API', 'Live 2 · ao vivo (todos → live)', 'AGUARDA OK', 'Claude', '~R$ 796', 'Teste no 1203 às 19h15 · precisa da autorização do Marcos Paulo'),
              ('2026-10-28 19:30', 'E-mail', 'Live 2 · ao vivo (E5)', 'BLOQUEADO', 'AC', 'R$ 0', 'Depende do AC liberar'),
              ('2026-10-28 a 30/10 12:30', 'API', 'Recuperação 3 ao cubo (d1 a d3)', 'PENDENTE', 'Claude', '~R$ 220 por dia', 'Aguarda ok do Arthur'),
              ('2026-10-28 a 30/10 09:00', 'E-mail', 'Recuperação E2 a E4', 'PENDENTE', 'Claude', 'R$ 0', ''),
              ('2026-11-02 / 04', 'API + e-mail', 'Lives 3 e 4 (é hoje, falta 1 hora, ao vivo)', 'PENDENTE', 'Claude', '~R$ 670 por toque', 'Artes a gerar'),
              ('2026-11-08 10:00', 'API + e-mail', 'Ponte · amanhã começa', 'PENDENTE', 'Claude', '~R$ 165', 'Template a criar'),
              ('2026-11-09 a 11', 'API + e-mail + grupo', 'CPL 1, 2 e 3', 'PENDENTE', 'Claude', '~R$ 945 por toque', 'Copies em revisão')]:
        a.linha(r)
    a.grava([170, 120, 420, 100, 100, 120, 300])

def inscritos():
    a = Aba('INSCRITOS', '👥 NO GRUPO · Patrimônio Brasil · evolução', 'Quantos inscritos estão nos grupos do SendFlow e quantos estão fora, a cada leitura da planilha de leads.', ['QUANDO', 'NO GRUPO', 'FORA DO GRUPO', 'DEPOIS DE'])
    a.L[2] = [''] * 4
    a.secao('🟢 LEITURAS')
    for r in [('2026-10-23 17:30', '6.677', '3.450', 'Antes do 3 ao cubo'), ('2026-10-27 11:25', '6.686', '4.461 (3.219 com WhatsApp válido)', 'Live 1 e recuperação de 22/10'),
              ('2026-10-27 18:10', '', '3.845 (3.153 com WhatsApp válido)', 'Lista do disparo dos especialistas')]:
        a.linha(r)
    a.grava([170, 120, 260, 300])

if __name__ == '__main__':
    import sys
    for f in (sys.argv[1:] or ['config', 'notas', 'email', 'grupo', 'ligacao', 'dashboard', 'agenda', 'inscritos']): globals()[f]()
