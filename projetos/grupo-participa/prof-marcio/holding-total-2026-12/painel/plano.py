"""Plano inicial do HT34 (holding-total-2026-12) que o sistema de mensageria mostra enquanto a planilha de mensageria do HT34 não existe.
Fontes: concepção do HT34 v0.3 (Arthur, 25/11), pós-compra aprovado pelo Arthur em 26/11 e o artefato de mensageria do Arthur (27/11: um Meteórico só, oferta O1 a O7 nos grupos, C1-C2, E1-E5).
Sem copy inventada: toda peça nasce PENDENTE e sem texto; ações e horários dos Meteóricos o Arthur fecha depois. Sem dado de lead.
Quando a planilha existir, a coleta passa a gravar a chave `planilha` e este arquivo vira só o histórico do começo."""

TAG = 'holding-total-2026-12'
HOTMART_PRODUTOS = []  # id do produto do ingresso do HT34 na Hotmart; vazio = conta todo evento que chegar no roteador

# (etapa, canal, data, hora, peça, status, público, tipo, detalhe)
P = [
    # venda de ingressos: sempre no ar
    ('ISCA', 'API', '', '', 'Fluxo da isca · PDF do fluxograma e convite do HT34', 'PROGRAMADO', 'Quem baixa a isca (cm3)', 'AUTOMAÇÃO', 'No ar desde 23/11, retentativas até 18/12 10h'),
    ('RECUP CHECKOUT', 'API', '', '', 'Recuperação do checkout · até 1 minuto', 'PENDENTE', 'Pré-checkout e lead que não comprou', 'AUTOMAÇÃO', 'Frente 10 da concepção: "ou compra ou bloqueia"'),
    ('RECUP CHECKOUT', 'LIGAÇÃO', '', '', 'Recuperação do checkout · ligação', 'PENDENTE', 'Pré-checkout e lead que não comprou', '', 'Frente 10 da concepção'),
    ('RECUP CHECKOUT', 'E-MAIL', '', '', 'Abandono, PIX e cartão (AC 305, 306, 566 e 567)', 'PENDENTE', 'Pré-checkout', 'AUTOMAÇÃO', 'Conferir se seguem ligadas desde o HT33'),
    ('INDICAÇÃO', 'API', '', '', 'Indicação · o comprador vende outro ingresso', 'PENDENTE', 'Compradores do HT34', '', 'Frente 9 da concepção'),
    # oferta nos grupos (estratégia nova de 27/11: um Meteórico só e venda de ingresso pelos grupos). Fonte: artefato do Arthur; calendário muda depois da O1
    ('OFERTA', 'GRUPO', '27/11/2026', '12:30', 'O1 · os dois ingressos (imersão + Congresso)', 'PENDENTE', 'HT, LEAD, MISTO e MP', '', 'Envio pela equipe no SendFlow; arte A1'),
    ('OFERTA', 'E-MAIL', '27/11/2026', '20:00', 'O1 · os dois ingressos', 'PENDENTE', 'HT e LEAD', '', ''),
    ('OFERTA', 'GRUPO', '29/11/2026', '11:00', 'O2 · as 5 perguntas antes de responder sobre ITBI', 'PENDENTE', 'HT, LEAD e MISTO', '', 'Arte A2; conteúdo validado pelo Prof. Marcio'),
    ('OFERTA', 'E-MAIL', '29/11/2026', '11:00', 'O2 · as 5 perguntas sobre ITBI', 'PENDENTE', 'HT e LEAD', '', ''),
    ('OFERTA', 'GRUPO', '02/12/2026', '12:00', 'O3 · o erro que cabe numa linha do contrato', 'PENDENTE', 'HT, LEAD e MISTO', '', 'Arte A3'),
    ('OFERTA', 'E-MAIL', '02/12/2026', '12:00', 'O3 · o erro numa linha do contrato', 'PENDENTE', 'HT e LEAD', '', ''),
    ('OFERTA', 'GRUPO', '04/12/2026', '19:00', 'O4 · prova e o que acontece nos 3 dias', 'PENDENTE', 'HT, LEAD e MISTO', '', 'Arte A4'),
    ('OFERTA', 'E-MAIL', '04/12/2026', '19:00', 'O4 · faltam 6 dias', 'PENDENTE', 'HT e LEAD', '', ''),
    ('OFERTA', 'GRUPO', '08/12/2026', '12:00', 'O5 · faltam 2 dias para o bônus', 'PENDENTE', 'HT, LEAD e MISTO', '', 'Arte A5'),
    ('OFERTA', 'E-MAIL', '08/12/2026', '12:00', 'O5 · faltam 2 dias', 'PENDENTE', 'HT e LEAD', '', ''),
    ('OFERTA', 'GRUPO', '10/12/2026', '10:00', 'O6 · último dia do bônus', 'PENDENTE', 'HT, LEAD e MISTO', '', 'Arte A6'),
    ('OFERTA', 'E-MAIL', '10/12/2026', '10:00', 'O6 · último dia do bônus', 'PENDENTE', 'HT e LEAD', '', ''),
    ('OFERTA', 'E-MAIL', '10/12/2026', '20:00', 'O7 · termina às 23h59', 'PENDENTE', 'HT e LEAD', '', ''),
    # um Meteórico só (o Arthur arquiteta)
    ('METEÓRICO', 'GRUPO', '07/12/2026', '', 'Meteórico · começa a pressão', 'PENDENTE', 'a definir', '', 'Ações e horários: Arthur'),
    ('METEÓRICO', 'GRUPO', '14/12/2026', '', 'Meteórico · abertura de vagas e janela', 'PENDENTE', 'a definir', '', 'Ações e horários: Arthur'),
    # Congresso de bônus para quem comprou
    ('CONGRESSO', 'GRUPO', '10/12/2026', '19:00', 'C1 · o seu ingresso do Congresso', 'PENDENTE', 'Compradores', '', ''),
    ('CONGRESSO', 'E-MAIL', '10/12/2026', '19:00', 'C1 · o seu ingresso do Congresso', 'PENDENTE', 'Compradores', '', ''),
    ('CONGRESSO', 'GRUPO', '11/12/2026', '08:30', 'C2 · hoje começa o Congresso', 'PENDENTE', 'Compradores', '', ''),
    # pós-compra (aprovado pelo Arthur em 26/11): ativa quem entra no grupo e faz o check-in
    ('CONFIRMAÇÃO', 'API', '', '', 'Confirmação da compra · vídeo, grupo e formulário', 'PENDENTE', 'Compradores do HT34', 'AUTOMAÇÃO', 'Prazo 27/11 12h (tarefa 17tya50znyr); template ht34_on_u1 em análise'),
    ('CONFIRMAÇÃO', 'E-MAIL', '', '', 'E-mail da matrícula', 'PENDENTE', 'Compradores do HT34', 'AUTOMAÇÃO', 'Automação 650 do AC: desligar na tela antes (recebe abandono de carrinho)'),
    ('CONFIRMAÇÃO', 'GRUPO', '', '', 'AÇÃO · Descrição do grupo dos compradores', 'PENDENTE', 'Grupo dos compradores', '', 'Prazo 27/11 12h (tarefa 17tya50znyp); versão de 26/11 já aplicada'),
    ('RECUP ATIVAÇÃO', 'API', '', '', 'Recuperação da ativação · API', 'PENDENTE', 'Comprou e não entrou no grupo ou não fez o check-in', 'AUTOMAÇÃO', 'Para sozinho com grupo + check-in. Dia de cada disparo: tarefa 17tya50znyt'),
    ('RECUP ATIVAÇÃO', 'LIGAÇÃO', '', '', 'Recuperação da ativação · ligação', 'PENDENTE', 'Comprou e não ativou', '', 'Tarefa 17tya50znyt'),
    ('RECUP ATIVAÇÃO', 'E-MAIL', '', '', 'Recuperação da ativação · e-mail', 'PENDENTE', 'Comprou e não ativou', 'AUTOMAÇÃO', 'Tarefa 17tya50znyt'),
        ('VÉSPERA', 'GRUPO', '17/12/2026', '19:00', 'E1 · véspera: horário, link do Zoom, como se preparar', 'PENDENTE', 'Compradores', '', ''),
    ('VÉSPERA', 'E-MAIL', '17/12/2026', '19:00', 'E1 · véspera', 'PENDENTE', 'Compradores', '', ''),
    # evento
    ('DIA 1', 'GRUPO', '18/12/2026', '08:30', 'E2 · hoje, 10h', 'PENDENTE', 'Compradores', '', ''),
    ('DIA 1', 'E-MAIL', '18/12/2026', '08:30', 'E2 · hoje, 10h', 'PENDENTE', 'Compradores', '', ''),
    ('DIA 1', 'GRUPO', '18/12/2026', '09:50', 'E3 · sala aberta', 'PENDENTE', 'Compradores', '', ''),
    ('DIA 2', 'GRUPO', '19/12/2026', '08:30', 'E4 · dia 2', 'PENDENTE', 'Compradores', '', ''),
    ('DIA 2', 'GRUPO', '19/12/2026', '', 'Dia 2 · pitch da Implementação Assistida', 'PENDENTE', 'Grupo dos compradores', '', 'Pitch e link de checkout só com ordem dele'),
    ('DIA 3', 'GRUPO', '20/12/2026', '08:30', 'E5 · dia 3, fique até o fim', 'PENDENTE', 'Compradores', '', ''),
    ('DIA 3', 'GRUPO', '20/12/2026', '', 'Dia 3 · repitch', 'PENDENTE', 'Grupo dos compradores', '', 'Pitch e link de checkout só com ordem dele'),
]

FASES = [  # na ordem da tela; o nome depois do " · " é o subtítulo da estação
    ['OFERTA', 'Oferta nos grupos · 27/11 a 10/12'], ['METEÓRICO', 'Meteórico · 07 a 14/12'], ['CONGRESSO', 'Congresso de bônus · 10 e 11/12'],
    ['ISCA', 'Fluxograma · sempre no ar'], ['RECUP CHECKOUT', 'Recuperação de compra · sempre no ar'], ['INDICAÇÃO', 'Indicação · sempre no ar'],
    ['CONFIRMAÇÃO', 'Pós-compra · confirmação'], ['RECUP ATIVAÇÃO', 'Ativação · até o check-in'], ['VÉSPERA', 'Véspera · qui 17/12'],
    ['DIA 1', 'Dia 1 · sex 18/12'], ['DIA 2', 'Dia 2 · sáb 19/12'], ['DIA 3', 'Dia 3 · dom 20/12'],
]


# Estrutura de venda de ingresso (aprovada pelo Marcos Paulo em 27/11): o lead anda Página → Checkout → Compra → Grupo → Check-in → Evento.
# Cada ação dele o tira do fluxo em que está e o põe no próximo (roteador no n8n, a montar). Números começam em zero e passam a vir
# da Hotmart, da página, do SendFlow e do Óbvio quando cada leitura for ligada. Tempos de cada passo: só com fonte (tarefa do Arthur).
def fl(id, nome, fase, gatilho, fonte, passos, sai, vai, obs=''):
    return {'id': id, 'nome': nome, 'fase': fase, 'gatilho': gatilho, 'fonte': fonte, 'passos': [{'c': c, 't': t, 'o': o} for c, t, o in passos],
            'sai': sai, 'vai': vai, 'obs': obs, 'st': 'NO AR' if id == 'isca' else 'PENDENTE', 'n': {'ent': 0, 'no': 0, 'conv': 0, 'sai': 0}}

FLUXOS = [
    fl('isca', 'Inscrição na página · fluxograma e dúvidas', 'antes', 'Lead se inscreve na página (antes do checkout)', 'Página do HT34',
       [('API', 'na hora', 'Fluxograma (PDF) e convite do HT34'), ('API', 'a definir', 'Respostas às dúvidas do Prof. Marcio'), ('E-MAIL', 'a definir', 'Fluxograma por e-mail')],
       'Compra o ingresso', 'compra', 'No ar desde 23/11 (retentativas até 18/12 10h); dúvidas: copy a receber'),
    fl('abandono', 'Carrinho abandonado', 'antes', 'Abriu o checkout e não pagou', 'Hotmart · abandono de carrinho',
       [('API', 'até 1 min', 'Recuperação do checkout'), ('E-MAIL', 'a definir', 'Abandono (AC 305)'), ('LIGAÇÃO', 'a definir', 'Ligação de recuperação'), ('SMS', 'a definir', 'SMS de recuperação')],
       'Compra o ingresso', 'compra', 'Frente 10 da concepção: "ou compra ou bloqueia"'),
    fl('boleto', 'Boleto gerado', 'antes', 'Gerou o boleto e ainda não pagou', 'Hotmart · boleto impresso',
       [('API', 'na hora', 'Link do boleto e prazo'), ('E-MAIL', 'a definir', 'Boleto (AC)'), ('API', 'a definir', 'Lembrete antes do vencimento')],
       'Boleto pago', 'compra'),
    fl('pix', 'Pix gerado e expirado', 'antes', 'Gerou o Pix e não pagou, ou o Pix expirou', 'Hotmart · Pix gerado / compra expirada',
       [('API', 'na hora', 'Código Pix'), ('E-MAIL', 'a definir', 'Pix (AC 306)'), ('API', 'ao expirar', 'Novo link de pagamento')],
       'Pix pago', 'compra'),
    fl('cartao', 'Cartão recusado', 'antes', 'Pagamento no cartão não passou', 'Hotmart · compra recusada',
       [('API', 'a definir', 'Tentar outro cartão ou Pix'), ('E-MAIL', 'a definir', 'Cartão (AC 566 e 567)'), ('LIGAÇÃO', 'a definir', 'Ajuda para pagar')],
       'Compra aprovada', 'compra'),
    fl('compra', 'Compra aprovada · confirmação', 'compra', 'Compra aprovada', 'Hotmart · compra aprovada',
       [('PÁGINA', 'na hora', 'Página de obrigado → Óbvio'), ('API', 'na hora', 'Confirmação: vídeo, grupo e formulário'), ('E-MAIL', 'na hora', 'E-mail da matrícula')],
       'Entra no grupo e faz o check-in', 'evento', 'Aprovado pelo Arthur em 26/11; template ht34_on_u1 em análise. Sem grupo ou check-in, vai para a recuperação da ativação', ),
    fl('ativa', 'Recuperação da ativação', 'depois', 'Comprou e não entrou no grupo ou não fez o check-in', 'Hotmart + SendFlow + Óbvio',
       [('API', 'a definir', 'Entrar no grupo e fazer o check-in'), ('SMS', 'a definir', 'Lembrete do check-in'), ('LIGAÇÃO', 'a definir', 'Ligação de ativação'), ('E-MAIL', 'a definir', 'Passo a passo do check-in')],
       'Entra no grupo e faz o check-in', 'evento', 'Dia de cada disparo: tarefa 17tya50znyt'),
    fl('indica', 'Indicação', 'depois', 'Comprador ativado', 'Compradores do HT34',
       [('API', 'a definir', 'O comprador indica outro ingresso')],
       'Indicado compra', 'compra', 'Frente 9 da concepção'),
]

METEORICOS = [
    {'n': 1, 'data': '2026-12-07', 'fim': '2026-12-14', 'tema': 'Pressão (07/12) e abertura de vagas (14/12)', 'grupo': {'criado': False, 'link': '', 'pessoas': 0}, 'api': 'a definir (Arthur)', 'insc': 0, 'pres': 0, 'vendas': 0},
]

EVENTO = [
    {'data': '2026-12-10', 'nome': 'Congresso · ingresso', 'o': 'C1', 'etapa': 'CONGRESSO'},
    {'data': '2026-12-11', 'nome': 'Congresso · começa', 'o': 'C2', 'etapa': 'CONGRESSO'},
    {'data': '2026-12-17', 'nome': 'Véspera', 'o': 'E1', 'etapa': 'VÉSPERA'},
    {'data': '2026-12-18', 'nome': 'Dia 1', 'o': 'Imersão das 10h às 18h, no Zoom', 'etapa': 'DIA 1'},
    {'data': '2026-12-19', 'nome': 'Dia 2 · pitch', 'o': 'Pitch da Implementação Assistida (só com ordem)', 'etapa': 'DIA 2'},
    {'data': '2026-12-20', 'nome': 'Dia 3 · repitch', 'o': 'Repitch (só com ordem)', 'etapa': 'DIA 3'},
]


def ht():
    return {'funil': {'pagina': 0, 'checkout': 0, 'compras': 0, 'grupo': 0, 'checkin': 0, 'meta': 200}, 'vendasDia': {},
            'fluxos': FLUXOS, 'meteoricos': METEORICOS, 'evento': EVENTO,
            'leituras': {'hotmart': False, 'pagina': False, 'sendflow': False, 'obvio': False},
            'planilhas': {'vendas': '', 'meteoricos': '', 'evento': ''}}


def linhas():
    n, out = {}, []
    for etapa, canal, data, hora, peca, st, pub, tipo, det in P:
        n[canal] = n.get(canal, 4) + 1
        out.append({'canal': canal, 'cod': '', 'ref': '', 'audio': '', 'link': '', 'copy': '', 'arte': '', 'tipo': tipo, 'texto': '', 'lista': '', 'estr': det,
                    'apr': '', 'linha': n[canal], 'etapa': etapa, 'data': data, 'hora': hora, 'peca': peca, 'status': st, 'pub': pub, 'det': '',
                    'env': '', 'ent': '', 'lid': '', 'cli': '', 'fal': '', 'custo': ''})
    return out


def chaves():
    """Chaves da tabela ht34_painel, no mesmo formato que a coleta do Seminário grava."""
    return {
        'planilha': {'linhas': linhas(), 'vagas': {}},
        'metas': {'inscritos': 200, 'grupo': 0, 'verba': 0, 'total': 0, 'plig': 0.12, 'psms': 0.07, 'sobra': 0, 'ini': '2026-11-23', 'fim': '2026-12-17'},
        'verba': [],  # orçamento de mensageria: a definir (teto do projeto inteiro R$ 25.000, concepção seção 8)
        'lives': [
            {'tipo': 'METEÓRICO', 'data': '2026-12-07', 'hora': '', 'tema': 'Meteórico · pressão e abertura de vagas (até 14/12)', 'link': '', 'onde': 'Grupo', 'st': ''},
            {'tipo': 'ENCONTRO', 'data': '2026-12-18', 'hora': '10:00', 'tema': 'Dia 1 · Imersão Online Holding Total', 'link': '', 'onde': 'Zoom', 'st': ''},
            {'tipo': 'ENCONTRO', 'data': '2026-12-19', 'hora': '10:00', 'tema': 'Dia 2 · Imersão e pitch da Implementação Assistida', 'link': '', 'onde': 'Zoom', 'st': ''},
            {'tipo': 'ENCONTRO', 'data': '2026-12-20', 'hora': '10:00', 'tema': 'Dia 3 · Imersão e repitch', 'link': '', 'onde': 'Zoom', 'st': ''},
        ],
        'listas': [
            {'cod': 'L01', 'nome': 'Compradores do HT34', 'onde': 'Planilha de vendas do HT34 (Victor Hugo)', 'link': 'https://docs.google.com/spreadsheets/d/1vjkQGRzd2o4sbI2uvaS973Y6-wc495IrGpBOeQVvjc0/edit', 'pes': '', 'em': '23/11/2026', 'como': 'Só leitura', 'obs': ''},
            {'cod': 'L02', 'nome': 'Leads da isca', 'onde': '[holding-total-2026-12] FLUXO DA ISCA · LEADS', 'link': 'https://docs.google.com/spreadsheets/d/1I_np2ZQy6MTb1TVh3khDu-kX2irAMCXHqGQN26ewhHM/edit', 'pes': '', 'em': '23/11/2026', 'como': 'n8n a cada 15 min', 'obs': ''},
            {'cod': 'L03', 'nome': 'Checkout sem compra', 'onde': 'a receber do Marcos Paulo', 'link': '', 'pes': '', 'em': '', 'como': '', 'obs': ''},
        ],
        'materiais': [
            {'g': 'Estratégia', 'n': 'Concepção do HT34 (v0.3)', 'u': 'https://docs.google.com/document/d/1JQi4wvCtn2h8DQO40n6dqayxoZzOeGH7vIQ2gpUbb1w/edit', 's': 'PRONTO', 'q': 'Drive', 'o': 'Narrativa aprovada em 25/11; temas jurídicos aguardam o Prof. Marcio'},
            {'g': 'Pastas', 'n': 'Mensageria do HT34 (01.4.2)', 'u': 'https://drive.google.com/drive/folders/1VgiadllU4qmr-6LTCFTOs9HRRoHo56p4', 's': 'PRONTO', 'q': 'Drive', 'o': 'Fases criadas pelo Victor em 23/11'},
            {'g': 'Identidade', 'n': 'Capa do grupo do HT34', 'u': '', 's': 'PRONTO', 'q': 'Repositório', 'o': 'Aplicada em 26/11'},
        ],
        'liga': {'api': False, 'email': False, 'quem': '', 'em': ''},
        'leads': {'total': 0, 'testes': 0, 'horas': {}, 'origens': {}, 'ult': []},
        'ht': ht(),
    }


def desenho():
    """Cartões do quadro de fluxos (mesmo desenho do onboarding do Seminário): um cartão por mensagem de cada fluxo.
    Texto só com fonte; enquanto não há copy aprovada, o cartão diz que a copy está a receber."""
    api = {}
    for f in FLUXOS:
        for i, p in enumerate(f['passos']):
            api['%s-%d' % (f['id'], i + 1)] = {'tipo': p['c'] + ' · ' + p['t'], 't': p['o'], 'txt': 'Copy a receber.', 'img': '', 'bot': [], 'tpl': ''}
    return api
