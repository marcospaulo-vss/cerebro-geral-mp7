"""Monta as abas CONFIG, NOTAS, E-MAIL, GRUPO, AGENDA e INSCRITOS da planilha de mensageria do PB no modelo da planilha
do ATM 2 (só o formato; o conteúdo é todo do Patrimônio Brasil) e aplica o visual de seções em todas, inclusive na API.
Lê as abas antigas do PB do backup (PB_BACKUP=pasta com EMAIL.json e GRUPO.json) e o notas.md do projeto.
Uso: PB_BACKUP=<pasta> python3 -I monta-abas-modelo.py"""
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
    def linha(self, r): self.L.append((list(r) + [''] * self.n)[:self.n]); return len(self.L)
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

def email():
    old = json.load(open(os.path.join(BK, 'EMAIL.json')))['r']
    cab = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'HORÁRIO REAL', 'TESTE', 'STATUS', 'ENVIADOS', 'ENTREGUES', '% ENTREGA',
           'ABERTOS', '% ABERTURA', 'CLIQUES', '% CLIQUE', 'FALHAS', '% FALHAS', 'TIPO', 'ASSUNTOS A / B / C', 'PRÉ-CABEÇALHO', 'CAMPANHA AC', 'DESCADASTROS', 'OBSERVAÇÃO']
    a = Aba('E-MAIL', '📧 E-MAIL · ActiveCampaign · Seminário Patrimônio Brasil', 'Como ler: cada seção é uma etapa, em ordem de horário · STATUS: ENVIADA, AGENDADA, PENDENTE, CANCELADA · remetente Elaine Montenegro · sem custo', cab)
    st = {'ENVIADO': 'ENVIADA', 'REVISÃO': 'PENDENTE'}
    def conv(r):
        dt = r[1].split(' ')
        return [r[0], dt[0], dt[1] if len(dt) > 1 else '', r[2], lk(r[3], '🔗 link') if r[3].startswith('http') else r[3], r[4], r[5], dt[1] if r[6] == 'ENVIADO' and len(dt) > 1 else '',
                '', st.get(r[6], r[6]), r[7], r[8], r[9], r[10], r[11], r[12], r[13], r[14], r[15], r[17], '', '', r[16], '', 'Copy em revisão' if r[6] == 'REVISÃO' else '']
    grupos = [('⚙️ 1 · AUTOMÁTICO · onboarding (time)', lambda r: r[17] == 'AUTOMAÇÃO'), ('🔴 2 · AQUECIMENTO · LIVE 1 · seg 26/10', lambda r: r[0] == 'AQUECIMENTO'),
              ('🔁 3 · RECUPERAÇÃO DO GRUPO · fora do grupo · E1 a E5', lambda r: r[0] == 'RECUPERAÇÃO'), ('🟣 4 · CPL 1 · 09/11', lambda r: r[0] == 'CPL1'),
              ('🟣 5 · CPL 2 · 10/11', lambda r: r[0] == 'CPL2'), ('🟣 6 · CPL 3 · 11/11', lambda r: r[0] == 'CPL3')]
    dados = [r + [''] * 18 for r in old[1:40] if r[2] and r[0] not in ('TOTAL REALIZADO',)]
    for t, f in grupos:
        a.secao(t)
        for r in dados:
            if f(r): a.linha(conv(r))
    fim = len(a.L)
    a.total(['TOTAL REALIZADO', '', '', 'Só as linhas ENVIADA', '', '', '', '', '', '', f'=SUMIF(J1:J{fim};"ENVIADA";K1:K{fim})'])
    a.L[2][0] = f'="📧 E-MAILS ENVIADOS ATÉ AGORA: "&TEXT(K{len(a.L)};"#,##0")&"   ·   ENVIOS: "&COUNTIF(J1:J{fim};"ENVIADA")&" feitos, "&COUNTIF(J1:J{fim};"PENDENTE")&" pendentes"'
    a.grava([110, 85, 70, 300, 90, 260, 200, 75, 55, 90] + [75] * 9 + [90, 220, 200, 100, 90, 220])

def grupo():
    old = json.load(open(os.path.join(BK, 'GRUPO.json')))['r']
    cab = ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'HORÁRIO REAL', 'TESTE', 'STATUS', 'SOBRE O QUÊ', 'FORMATO', 'CONTA (SENDFLOW)', 'ARTE', 'LINK DA ARTE', 'OBSERVAÇÃO']
    a = Aba('GRUPO', '📲 GRUPOS · SendFlow · Seminário Patrimônio Brasil', 'Como ler: cada seção é uma etapa, em ordem de horário · mensagens para quem já está nos grupos (VIP e GERAL) · STATUS: ENVIADA, AGENDADA, PENDENTE, CANCELADA', cab)
    fases = []
    for r in old[1:70]:
        r = r + [''] * 11
        if not r[3]: continue
        f = r[0].strip()
        etapa = 'AQUECIMENTO' if f.startswith(('AQUEC', 'FALTA')) else f
        if etapa not in fases: fases.append(etapa)
    titulos = {'AQUECIMENTO': '🔴 1 · AQUECIMENTO E CONTAGEM · lives e faltam X dias', 'CPL1': '🟣 2 · CPL 1 · 09/11', 'CPL2': '🟣 3 · CPL 2 · 10/11', 'CPL3': '🟣 4 · CPL 3 · 11/11',
               'REPLAY': '⚪ 5 · REPLAY · 12/11', 'TREPLAY': '⚪ 6 · TREPLAY · 13/11', 'CARRINHO': '⚪ 7 · CARRINHO · 14/11', 'FECHAMENTO': '⚪ 8 · FECHAMENTO · 15/11'}
    for etapa in fases:
        a.secao(titulos.get(etapa, etapa))
        for r in old[1:70]:
            r = r + [''] * 11
            f = r[0].strip()
            if not r[3] or ('AQUECIMENTO' if f.startswith(('AQUEC', 'FALTA')) else f) != etapa: continue
            a.linha([f, r[1], r[2], r[3], lk(r[4], '🔗 link') if r[4].startswith('http') else r[4], 'Grupos VIP e GERAL', lk(r[5], '📄 abrir copy') if r[5].startswith('http') else r[5],
                     '', '', {'REVISÃO': 'PENDENTE', '': 'PENDENTE'}.get(r[7], r[7]), r[6], '', '', '', '', 'Copy em revisão' if r[7] == 'REVISÃO' else ''])
    fim = len(a.L)
    a.L[2][0] = f'="📲 GRUPOS: "&COUNTIF(J1:J{fim};"ENVIADA")&" mensagens feitas · "&COUNTIF(J1:J{fim};"PENDENTE")&" pendentes"'
    a.grava([120, 85, 70, 330, 90, 160, 110, 75, 55, 90, 260, 90, 120, 90, 90, 200])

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
    for r in [('2026-10-28 09:30', 'API', 'Live 2 · é hoje (arte dos especialistas)', 'PENDENTE', 'Claude', '~R$ 670', 'Arte precisa subir no gist'),
              ('2026-10-28 18:30', 'API + e-mail', 'Live 2 · falta 1 hora', 'PENDENTE', 'Claude', '~R$ 670', ''),
              ('2026-10-28 19:30', 'API + e-mail', 'Live 2 · ao vivo', 'PENDENTE', 'Claude', '~R$ 670', ''),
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
    config(); notas(); email(); grupo(); agenda(); inscritos()
