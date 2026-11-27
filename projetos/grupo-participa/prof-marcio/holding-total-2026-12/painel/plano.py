"""Plano inicial do HT34 (holding-total-2026-12) que o sistema de mensageria mostra enquanto a planilha de mensageria do HT34 não existe.
Fontes: concepção do HT34 v0.3 (Arthur, 25/11), pós-compra aprovado pelo Arthur em 26/11 e o artefato de mensageria do Arthur (27/11: um Meteórico só, oferta O1 a O7 nos grupos, C1-C2, E1-E5).
Sem copy inventada: toda peça nasce PENDENTE e sem texto; ações e horários dos Meteóricos o Arthur fecha depois. Sem dado de lead.
Quando a planilha existir, a coleta passa a gravar a chave `planilha` e este arquivo vira só o histórico do começo."""

TAG = 'holding-total-2026-12'
PLANILHA = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'  # [holding-total-2026-12] HT34 · MENSAGERIA (criada em 27/11); a coleta lê daqui
PLANILHA_ISCA = '1uj6MWcfT2GiVrHL8o712ObYRVBdjn3FDuW_Ct3m8IKY'  # FLUXO DA ISCA (HT33 e HT34): o n8n grava cada entrada, toque e envio; a aba RESUMO tem os totais
PLANILHA_LEADS360 = '16PFy4elbr_GUCSp7uGxbjpsFK5lAnS346A-R595tulU'  # [holding-total-2026-12] HT34 · LEADS 360, pasta de acesso restrito; o n8n regrava a cada 15 min
PLANILHA_VENDAS = '1vjkQGRzd2o4sbI2uvaS973Y6-wc495IrGpBOeQVvjc0'
PLANILHA_PAGINAS = '1__yi90xe42WIlcEIi8dEigL0P-dNujFjC1PByuMVZFc'  # leads de todas as páginas (aba Leads: id, data, página, nome, e-mail, telefone, profissão, utm, sck, teste); só leitura
PLANILHA_ATIVACAO = '13ZFdEXrUpvEUQkHMZUNthyY6ACcj09Q-D9UDA3EYb0g'  # controle de ativação da equipe (DASHBOARD, Compradores HT 34, CONFIG); só leitura  # planilha de vendas do HT34 (Victor Hugo): só leitura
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

FASES = [  # etapas da planilha de MENSAGERIA do HT34; o nome depois do " · " é o subtítulo da estação
    ['OFERTA', 'Oferta · 27/11 a 10/12'], ['VALOR', 'Valor · conteúdo nos grupos'], ['METEÓRICO', 'Meteórico · 07 a 14/12'], ['COMPRADORES', 'Compradores · Congresso e imersão'],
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
       [('PÁGINA', 'na hora', 'Página de obrigado → Óbvio'), ('API', 'na hora', 'Vídeo de acesso à área de membros'), ('API', 'ao tocar em Já fiz', 'Link do grupo dos compradores'), ('E-MAIL', 'na hora', 'E-mail da matrícula')],
       'Entra no grupo e faz o check-in', 'evento', 'Onboarding dos compradores (aba ONBOARDING da planilha): template holding_total_2026_12_onb_video_u2 (vídeo + link holdingtotal.obv.io/login), em aprovação; ht34_on_u1 (grupo) aprovado, de reserva. Sem grupo ou check-in, vai para a recuperação da ativação', ),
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


# Fluxo da isca no ar (n8n FLUXO DA ISCA · ENTRADA, BOTÕES e RETENTATIVAS, número 7946): textos dos templates aprovados na Infobip e das respostas do n8n, lidos em 27/11.
ISCA = {
 "ISCA-01": {
  "tipo": "Template Utilidade · na hora",
  "t": "O fluxograma e a pergunta do perfil",
  "txt": "📄 *Fluxograma da Holding Familiar.pdf*\n\nOlá, Nome. Aqui está o fluxograma de montagem da holding familiar que você solicitou. É só tocar no arquivo acima para abrir.\n\nPara eu te enviar os próximos materiais certos, me conta: você já trabalha com holding familiar, pretende começar ou só tem curiosidade?",
  "img": "",
  "bot": [
   [
    "ISCA_JT",
    "Já trabalho",
    "jt"
   ],
   [
    "ISCA_QC",
    "Quero começar",
    "qc"
   ],
   [
    "ISCA_CU",
    "Só curiosidade",
    "cu"
   ]
  ],
  "tpl": "ht33_isca_v2_01_u"
 },
 "ISCA-01-RT": {
  "tipo": "Retentativas · 24h e 48h sem toque",
  "t": "O fluxograma ficou aqui",
  "txt": "📄 *Fluxograma da Holding Familiar.pdf*\n\nAviso: o fluxograma de montagem da holding familiar que você solicitou está no arquivo acima. A sua resposta sobre o perfil ficou pendente.\n\nNome, para registrar, toque em Já trabalho, Quero começar ou Só curiosidade.\n\n— 48h depois —\nAviso: a sua resposta sobre o perfil, referente ao fluxograma de montagem da holding familiar que você solicitou, segue pendente. Esta é a última mensagem sobre o assunto.\n\nNome, para registrar, toque em uma das opções abaixo.",
  "img": "",
  "bot": [
   [
    "ISCA_JT",
    "Já trabalho",
    "jt"
   ],
   [
    "ISCA_QC",
    "Quero começar",
    "qc"
   ],
   [
    "ISCA_CU",
    "Só curiosidade",
    "cu"
   ]
  ],
  "tpl": "ht33_isca_v3_01_r24c_u + r48c_u",
  "soma": [
   "ISCA-01-R24",
   "ISCA-01-R48"
  ]
 },
 "JT-01": {
  "tipo": "Resposta ao toque · Já trabalho",
  "t": "A porta que o STF abriu",
  "txt": "Que bom, então essa conversa é para você.\n\nEm outubro o STF decidiu uma coisa que quase ninguém entendeu. No Tema 1.348, ele confirmou que a imunidade do ITBI na integralização vale para a holding qualquer que seja a atividade da empresa, inclusive a que aluga ou vende imóvel.\n\nAo mesmo tempo, o governo que começa em 2027 propõe taxar grandes fortunas e dividendos. Quem tem patrimônio vai procurar uma saída legal, e o seu cliente vai ligar perguntando. Inclusive aquele com imóvel alugado, a quem alguém disse que era arriscado.\n\nQuer que eu te mostre onde a imunidade ainda cai?",
  "img": "",
  "bot": [
   [
    "ISCA_JT_EXPLICA",
    "Me explica",
    "ex"
   ],
   [
    "ISCA_JT_DUVIDA",
    "Tenho uma dúvida",
    "du"
   ]
  ],
  "tpl": ""
 },
 "JT-01-RT": {
  "tipo": "Retentativas · 24h e 48h",
  "t": "Já trabalho: sem toque",
  "txt": "Aviso: o material sobre os pontos em que a imunidade do ITBI na holding ainda cai, que você pediu ao tocar em Já trabalho, ainda não foi enviado.\n\nNome, para receber, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.\n\n— 48h depois —\nAviso: o envio do material que você pediu ao tocar em Já trabalho segue pendente.\n\nNome, para confirmar, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.",
  "img": "",
  "bot": [
   [
    "ISCA_JT_EXPLICA",
    "Me explica",
    "ex"
   ],
   [
    "ISCA_JT_DUVIDA",
    "Tenho uma dúvida",
    "du"
   ]
  ],
  "tpl": "ht33_isca_v3_jt01_r24c_u + r48d_u",
  "soma": [
   "JT-01-R24",
   "JT-01-R48"
  ]
 },
 "JT-02": {
  "tipo": "Resposta ao toque · Me explica",
  "t": "Os limites e o convite do HT34",
  "txt": "A porta que o STF abriu é igual para todo mundo. O que separa um advogado do outro é passar por ela sem bater nos limites: simulação, fraude e o valor do imóvel acima do capital integralizado ainda derrubam a imunidade.\n\nAbre o fluxograma nos passos 4 a 14. É ali que o imóvel entra. A imunidade não é a holding. É a ordem certa das células.\n\nEsse é o mapa. No Holding Total eu te levo pelo caminho, ao vivo, de 18 a 20 de dezembro: da constituição ao contrato de honorários, e o que fazer com as holdings que você já montou.",
  "img": "",
  "bot": [
   [
    "",
    "Garantir meu acesso",
    "ur"
   ]
  ],
  "tpl": "botão para o.holdingtotal.com.br/api-i"
 },
 "JT-DUVIDA": {
  "tipo": "Resposta ao toque",
  "t": "Tenho uma dúvida: vai para a equipe",
  "txt": "Pode mandar a sua dúvida aqui mesmo. A minha equipe te responde por aqui.",
  "img": "",
  "bot": [],
  "tpl": ""
 },
 "QC-01": {
  "tipo": "Resposta ao toque · Quero começar",
  "t": "Por que 2027 é o ano de começar",
  "txt": "Boa hora para começar. E eu te explico por quê.\n\nEm outubro o STF decidiu uma coisa que quase ninguém entendeu: no Tema 1.348, ele confirmou que a imunidade do ITBI na integralização vale para a holding qualquer que seja a atividade da empresa. A partir disso, trabalhar com holding familiar em 2027 vai ser uma das profissões mais lucrativas do direito.\n\nE o governo que começa em 2027 propõe taxar grandes fortunas e dividendos. As famílias vão procurar quem sabe montar uma holding. Numa decisão de outubro, ninguém tem dez anos de experiência. Quem começa agora começa junto.\n\nQuer que eu te mostre o caminho até a primeira holding entregue?",
  "img": "",
  "bot": [
   [
    "ISCA_QC_EXPLICA",
    "Me explica",
    "ex"
   ],
   [
    "ISCA_QC_DUVIDA",
    "Tenho uma dúvida",
    "du"
   ]
  ],
  "tpl": ""
 },
 "QC-01-RT": {
  "tipo": "Retentativas · 24h e 48h",
  "t": "Quero começar: sem toque",
  "txt": "Aviso: o material sobre o caminho até a primeira holding familiar, que você pediu ao tocar em Quero começar, ainda não foi enviado.\n\nNome, para receber, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.\n\n— 48h depois —\nAviso: o envio do material que você pediu ao tocar em Quero começar segue pendente.\n\nNome, para confirmar, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.",
  "img": "",
  "bot": [
   [
    "ISCA_QC_EXPLICA",
    "Me explica",
    "ex"
   ],
   [
    "ISCA_QC_DUVIDA",
    "Tenho uma dúvida",
    "du"
   ]
  ],
  "tpl": "ht33_isca_v3_qc01_r24b_u + r48d_u",
  "soma": [
   "QC-01-R24",
   "QC-01-R48"
  ]
 },
 "QC-02": {
  "tipo": "Resposta ao toque · Me explica",
  "t": "O caminho e o convite do HT34",
  "txt": "Abre o fluxograma. Os passos 1 a 3 são comerciais: a Sessão de Viabilidade, o croqui e as minutas. É ali que o primeiro cliente fecha. Os passos 4 a 14 são onde o imóvel entra na holding.\n\nA porta que o STF abriu é igual para todo mundo. O que separa quem entrega de quem improvisa é a ordem certa das células e saber os limites que ainda derrubam a imunidade.\n\nEsse é o mapa. No Holding Total eu te levo pelo caminho, ao vivo, de 18 a 20 de dezembro: da constituição ao contrato de honorários, do zero, com exercícios e tira-dúvidas.",
  "img": "",
  "bot": [
   [
    "",
    "Garantir meu acesso",
    "ur"
   ]
  ],
  "tpl": "botão para o.holdingtotal.com.br/api-i"
 },
 "QC-DUVIDA": {
  "tipo": "Resposta ao toque",
  "t": "Tenho uma dúvida: vai para a equipe",
  "txt": "Pode mandar a sua dúvida aqui mesmo. A minha equipe te responde por aqui.",
  "img": "",
  "bot": [],
  "tpl": ""
 },
 "CU-01": {
  "tipo": "Resposta ao toque · Só curiosidade",
  "t": "O que é, em linguagem simples",
  "txt": "Curiosidade é um bom começo.\n\nHolding familiar é uma empresa que organiza o patrimônio da família: imóveis, participações e a sucessão, tudo numa ordem só.\n\nEm outubro o STF decidiu uma coisa importante sobre o ITBI na hora de levar imóvel para a holding. E o governo que começa em 2027 propõe taxar grandes fortunas e dividendos. Por isso muita família vai procurar esse assunto no ano que vem.\n\nMe diz uma coisa: você está olhando isso como profissional ou para o patrimônio da sua família?",
  "img": "",
  "bot": [
   [
    "ISCA_CU_PROF",
    "Como profissional",
    "pr"
   ],
   [
    "ISCA_CU_FAM",
    "Para minha família",
    "fa"
   ],
   [
    "ISCA_CU_FIM",
    "Só curiosidade mesmo",
    "fi"
   ]
  ],
  "tpl": ""
 },
 "CU-01-RT": {
  "tipo": "Retentativas · 24h e 48h",
  "t": "Só curiosidade: sem toque",
  "txt": "Aviso: a sua resposta sobre o uso do fluxograma de holding familiar ficou pendente.\n\nNome, para registrar, toque em Como profissional, Para minha família ou Só curiosidade mesmo.\n\n— 48h depois —\nAviso: a sua resposta sobre o uso, referente ao fluxograma de montagem da holding familiar que você solicitou, segue pendente. Esta é a última mensagem sobre o assunto.\n\nNome, para registrar, toque em uma das opções abaixo.",
  "img": "",
  "bot": [
   [
    "ISCA_CU_PROF",
    "Como profissional",
    "pr"
   ],
   [
    "ISCA_CU_FAM",
    "Para minha família",
    "fa"
   ],
   [
    "ISCA_CU_FIM",
    "Só curiosidade mesmo",
    "fi"
   ]
  ],
  "tpl": "r24d (Marketing: não sai) + r48d",
  "soma": [
   "CU-01-R24",
   "CU-01-R48"
  ]
 },
 "CU-FAM": {
  "tipo": "Resposta ao toque · Para minha família",
  "t": "O caminho da família não é o HT",
  "txt": "Entendi. Então o caminho é outro: o Holding Total é uma formação para advogados e contadores.\n\nPara a sua família, o primeiro passo é um diagnóstico do patrimônio, que diz se a holding faz sentido e qual caminho seguir. Quer que alguém da equipe converse com você?",
  "img": "",
  "bot": [
   [
    "ISCA_FAM_CONVERSAR",
    "Quero conversar",
    "co"
   ],
   [
    "ISCA_FAM_AGORA",
    "Agora não",
    "ag"
   ]
  ],
  "tpl": ""
 },
 "CU-FAM-RT": {
  "tipo": "Retentativas · 24h e 48h",
  "t": "Família: sem toque",
  "txt": "Aviso: a sua resposta sobre o diagnóstico do patrimônio da família ficou pendente.\n\nNome, para registrar, toque em Quero conversar ou em Agora não.\n\n— 48h depois —\nAviso: a sua resposta sobre o diagnóstico do patrimônio da família segue pendente. Esta é a última mensagem sobre o assunto.\n\nNome, para registrar, toque em Quero conversar ou em Agora não.",
  "img": "",
  "bot": [
   [
    "ISCA_FAM_CONVERSAR",
    "Quero conversar",
    "co"
   ],
   [
    "ISCA_FAM_AGORA",
    "Agora não",
    "ag"
   ]
  ],
  "tpl": "ht33_isca_v3_cufam_r24b_u + r48c_u",
  "soma": [
   "CU-FAM-R24",
   "CU-FAM-R48"
  ]
 },
 "CU-CONTATO": {
  "tipo": "Resposta ao toque · Quero conversar",
  "t": "Vai para o comercial",
  "txt": "Combinado. Alguém da equipe vai te chamar aqui mesmo. Se quiser, já me conta em poucas palavras o que a sua família tem hoje.",
  "img": "",
  "bot": [],
  "tpl": ""
 },
 "CU-FIM": {
  "tipo": "Resposta ao toque · Só curiosidade mesmo",
  "t": "Encerramento",
  "txt": "Obrigado pela sinceridade. O fluxograma é seu. Se um dia quiser entender mais, é só me escrever aqui.",
  "img": "",
  "bot": [],
  "tpl": ""
 }
}


def desenho():
    """Cartões do quadro de fluxos (mesmo desenho do onboarding do Seminário): um cartão por mensagem de cada fluxo.
    Texto só com fonte; enquanto não há copy aprovada, o cartão diz que a copy está a receber."""
    api = {}
    for f in FLUXOS:
        for i, p in enumerate(f['passos']):
            api['%s-%d' % (f['id'], i + 1)] = {'tipo': p['c'] + ' · ' + p['t'], 't': p['o'], 'txt': 'Copy a receber.', 'img': '', 'bot': [], 'tpl': ''}
    import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '../pecas')); import cria_tpl_onboarding as _T
    api['compra-2'].update({'txt': _T.TEXTO.replace('{{1}}', 'Maria'), 'img': 'https://drive.google.com/thumbnail?id=1zNKHz0--foXMASwOqu2qkK3u8JxkLh08&sz=w1000',
                            'bot': [['url' if b['type'] == 'URL' else 'reply', b['text'], 'b%d' % i] for i, b in enumerate(_T.BOTOES)], 'tpl': _T.NOME})
    api['compra-3'].update({'txt': _T.RESPOSTA_JA_FIZ, 'tpl': 'mensagem de sessão (resposta ao Já fiz)'})
    api.update(ISCA)
    return api
