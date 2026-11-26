"""Plano inicial do HT34 (holding-total-2026-12) que o sistema de mensageria mostra enquanto a planilha de mensageria do HT34 não existe.
Fontes: concepção do HT34 v0.3 (Arthur, 25/11), tarefas do ClickUp dos Meteóricos (03, 10 e 15/12) e o pós-compra aprovado pelo Arthur em 26/11.
Sem copy inventada: toda peça nasce PENDENTE e sem texto; ações e horários dos Meteóricos o Arthur fecha depois. Sem dado de lead.
Quando a planilha existir, a coleta passa a gravar a chave `planilha` e este arquivo vira só o histórico do começo."""

TAG = 'holding-total-2026-12'

# (etapa, canal, data, hora, peça, status, público, tipo, detalhe)
P = [
    # venda de ingressos: sempre no ar
    ('ISCA', 'API', '', '', 'Fluxo da isca · PDF do fluxograma e convite do HT34', 'PROGRAMADO', 'Quem baixa a isca (cm3)', 'AUTOMAÇÃO', 'No ar desde 23/11, retentativas até 18/12 10h'),
    ('RECUP CHECKOUT', 'API', '', '', 'Recuperação do checkout · até 1 minuto', 'PENDENTE', 'Pré-checkout e lead que não comprou', 'AUTOMAÇÃO', 'Frente 10 da concepção: "ou compra ou bloqueia"'),
    ('RECUP CHECKOUT', 'LIGAÇÃO', '', '', 'Recuperação do checkout · ligação', 'PENDENTE', 'Pré-checkout e lead que não comprou', '', 'Frente 10 da concepção'),
    ('RECUP CHECKOUT', 'E-MAIL', '', '', 'Abandono, PIX e cartão (AC 305, 306, 566 e 567)', 'PENDENTE', 'Pré-checkout', 'AUTOMAÇÃO', 'Conferir se seguem ligadas desde o HT33'),
    ('INDICAÇÃO', 'API', '', '', 'Indicação · o comprador vende outro ingresso', 'PENDENTE', 'Compradores do HT34', '', 'Frente 9 da concepção'),
    # os três Meteóricos, só em grupo e sem API
    ('M1', 'GRUPO', '03/12/2026', '', 'Meteórico 1 · a conta dos 10 imóveis', 'PENDENTE', 'Grupo do Meteórico 1', '', 'Funcionamento e copy: Arthur (tarefa 17tya50z7xq)'),
    ('M2', 'GRUPO', '10/12/2026', '', 'Meteórico 2 · uma linha do contrato', 'PENDENTE', 'Grupo do Meteórico 2', '', 'Funcionamento e copy: Arthur (tarefa 17tya50z7xq)'),
    ('M3', 'GRUPO', '15/12/2026', '', 'Meteórico 3 · vender lenço em 2027, última turma', 'PENDENTE', 'Grupo do Meteórico 3', '', 'Funcionamento e copy: Arthur (tarefa 17tya50z7xq)'),
    # pós-compra (aprovado pelo Arthur em 26/11): ativa quem entra no grupo e faz o check-in
    ('CONFIRMAÇÃO', 'API', '', '', 'Confirmação da compra · vídeo, grupo e formulário', 'PENDENTE', 'Compradores do HT34', 'AUTOMAÇÃO', 'Prazo 27/11 12h (tarefa 17tya50znyr); template ht34_on_u1 em análise'),
    ('CONFIRMAÇÃO', 'E-MAIL', '', '', 'E-mail da matrícula', 'PENDENTE', 'Compradores do HT34', 'AUTOMAÇÃO', 'Automação 650 do AC: desligar na tela antes (recebe abandono de carrinho)'),
    ('CONFIRMAÇÃO', 'GRUPO', '', '', 'AÇÃO · Descrição do grupo dos compradores', 'PENDENTE', 'Grupo dos compradores', '', 'Prazo 27/11 12h (tarefa 17tya50znyp); versão de 26/11 já aplicada'),
    ('RECUP ATIVAÇÃO', 'API', '', '', 'Recuperação da ativação · API', 'PENDENTE', 'Comprou e não entrou no grupo ou não fez o check-in', 'AUTOMAÇÃO', 'Para sozinho com grupo + check-in. Dia de cada disparo: tarefa 17tya50znyt'),
    ('RECUP ATIVAÇÃO', 'LIGAÇÃO', '', '', 'Recuperação da ativação · ligação', 'PENDENTE', 'Comprou e não ativou', '', 'Tarefa 17tya50znyt'),
    ('RECUP ATIVAÇÃO', 'E-MAIL', '', '', 'Recuperação da ativação · e-mail', 'PENDENTE', 'Comprou e não ativou', 'AUTOMAÇÃO', 'Tarefa 17tya50znyt'),
    ('ATIVAÇÃO', 'GRUPO', '16/12/2026', '', 'Ativação dos compradores · dia 1', 'PENDENTE', 'Grupo dos compradores', '', 'Junto do Meteórico 3 (tarefa 17tya50z7z1)'),
    ('ATIVAÇÃO', 'GRUPO', '17/12/2026', '', 'Ativação dos compradores · dia 2, véspera', 'PENDENTE', 'Grupo dos compradores', '', 'Tarefa 17tya50z7z1'),
    # evento
    ('DIA 1', 'GRUPO', '18/12/2026', '', 'Dia 1 · é hoje e começou', 'PENDENTE', 'Grupo dos compradores', '', 'Imersão das 10h às 18h, no Zoom'),
    ('DIA 1', 'API', '18/12/2026', '', 'Dia 1 · link da sala', 'PENDENTE', 'Compradores do HT34', '', ''),
    ('DIA 2', 'GRUPO', '19/12/2026', '', 'Dia 2 · pitch da Implementação Assistida', 'PENDENTE', 'Grupo dos compradores', '', 'Pitch e link de checkout só com ordem dele'),
    ('DIA 3', 'GRUPO', '20/12/2026', '', 'Dia 3 · repitch', 'PENDENTE', 'Grupo dos compradores', '', 'Pitch e link de checkout só com ordem dele'),
]

FASES = [  # na ordem da tela; o nome depois do " · " é o subtítulo da estação
    ['ISCA', 'Fluxo da isca · sempre no ar'], ['RECUP CHECKOUT', 'Recuperação do checkout · sempre no ar'], ['INDICAÇÃO', 'Indicação · sempre no ar'],
    ['M1', 'Meteórico 1 · qui 03/12'], ['M2', 'Meteórico 2 · qui 10/12'], ['M3', 'Meteórico 3 · ter 15/12'],
    ['CONFIRMAÇÃO', 'Pós-compra · confirmação'], ['RECUP ATIVAÇÃO', 'Recuperação da ativação · até o check-in'], ['ATIVAÇÃO', 'Ativação · 16 e 17/12'],
    ['DIA 1', 'Dia 1 · sex 18/12'], ['DIA 2', 'Dia 2 · sáb 19/12, pitch'], ['DIA 3', 'Dia 3 · dom 20/12, repitch'],
]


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
            {'tipo': 'METEÓRICO', 'data': '2026-12-03', 'hora': '', 'tema': 'Meteórico 1 · A conta dos 10 imóveis', 'link': '', 'onde': 'Grupo', 'st': ''},
            {'tipo': 'METEÓRICO', 'data': '2026-12-10', 'hora': '', 'tema': 'Meteórico 2 · Uma linha do contrato', 'link': '', 'onde': 'Grupo', 'st': ''},
            {'tipo': 'METEÓRICO', 'data': '2026-12-15', 'hora': '', 'tema': 'Meteórico 3 · Vender lenço em 2027', 'link': '', 'onde': 'Grupo', 'st': ''},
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
    }
