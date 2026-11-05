"""Régua completa da mensageria do Seminário Patrimônio Brasil, de 04/11 (contagem) a 15/11 (fechamento): uma copy por
arquivo, por fase e canal (API, e-mail, grupo, ligação), e o manifesto que alimenta a planilha de mensageria e a pasta do Drive.
Temas e pontes de cada dia: planilha de roteiro (aba Resumo e abas CPL 1 a 3) e gp-operacoes concepcao.md, seções 3, 13 e 14.
E-mail da Dra. Elaine em primeira pessoa ("nós"), citando só quem participa (Ana Vieira, 28/10). Oferta só por e-mail e grupo (API vira Marketing).
O aquecimento (lives 1 a 4) fica nos arquivos de aquecimento/ e entra no manifesto como está.
Uso: python3 -I gera-regua-completa.py <pasta-do-projeto> <manifesto.json>"""
import json, os, re, shutil, sys
raiz, saida_manifesto = sys.argv[1:]
G_MQL, G_GERAL = 'https://sndflw.com/i/patrimonio-brasil', 'https://sndflw.com/i/leLpKuo5JJnax63biG07'
SAIR = '*Para parar de receber, aperte Sair*'
ASS = 'Elaine Montenegro'  # e-mail da Dra. Elaine em primeira pessoa, citando quem participa (Ana Vieira, 28/10)
CHECKOUT = '[LINK_CHECKOUT]'
OFERTA = ('Os 10 primeiros são atendidos pessoalmente pelos donos dos escritórios. Os 50 primeiros recebem [BÔNUS DOS 50 PRIMEIROS: '
          'redação a validar; a palavra "manutenção" está em discussão]. E a garantia é de devolução integral.')
TRANSM_LISTA = ['Transmissão 1 · seg 09/11 · Será que a sua família precisa de estruturação patrimonial?',
         'Transmissão 2 · ter 10/11 · Como evitar o inventário e proteger o seu patrimônio?',
         'Transmissão 3 · qua 11/11 · A ferramenta que protege o seu patrimônio de vez']

CPLS = [
 dict(n=1, data='09/11', dia='segunda, 09/11', ord='primeira transmissão', ORD='Transmissão 1', link='[LINK_CPL1]', prox='[LINK_CPL2]',
      tema='Será que a sua família precisa de estruturação patrimonial?', papel='o problema',
      resumo='o problema que quase nenhuma família calcula: o que o inventário tira de quem fica, em dinheiro, em tempo e em briga',
      gancho='Hoje os especialistas do Patrimônio Brasil mostram o problema que quase nenhuma família calcula: como o patrimônio vai se perdendo '
             'em silêncio e o que o inventário tira de quem fica, em dinheiro, em tempo e em briga. Com casos reais.',
      andamento='Ainda vem o caso de uma família, contado do começo ao fim.',
      amanha='Amanhã, terça, às 19h30, é a segunda transmissão: como evitar o inventário e proteger o seu patrimônio, com os pais no controle dos bens. '
             'No meio da transmissão, você descobre o número da sua família na calculadora O Número.\n\nE um aviso: no dia 11, no fim da terceira transmissão, '
             'vamos fazer um convite para quem quiser aplicar isso na própria família.'),
 dict(n=2, data='10/11', dia='terça, 10/11', ord='segunda transmissão', ORD='Transmissão 2', link='[LINK_CPL2]', prox='[LINK_CPL3]',
      tema='Como evitar o inventário e proteger o seu patrimônio?', papel='a solução',
      resumo='como evitar o inventário mantendo os pais no controle dos bens; no meio da transmissão, a calculadora O Número é liberada',
      gancho='Ontem você viu o tamanho do problema. Hoje é o dia da solução: como organizar o patrimônio para a família não passar pelo '
             'inventário, sem que os pais percam o controle do que construíram. No meio da transmissão, a calculadora O Número é liberada, e você '
             'descobre o número da sua família.',
      andamento='Daqui a pouco a calculadora O Número é liberada: deixe o celular por perto.',
      amanha='Amanhã, quarta, às 19h30, é a terceira e última transmissão: o sistema que coloca tudo isso de pé na sua família.\n\nNo fim, vamos '
             'fazer um convite, com uma condição que vale só no dia 11. Se puder, assista com quem decide junto com você.'),
 dict(n=3, data='11/11', dia='quarta, 11/11', ord='terceira transmissão', ORD='Transmissão 3', link='[LINK_CPL3]', prox=CHECKOUT,
      tema='A ferramenta que protege o seu patrimônio de vez', papel='o sistema e o convite',
      resumo='o sistema que protege o patrimônio da família, passo a passo; no fim, o convite para quem quiser aplicar',
      gancho='Hoje é a última transmissão. Os especialistas mostram o sistema que coloca de pé tudo o que você viu: como ele funciona e como é feito, '
             'passo a passo, numa família como a sua. No fim, fazemos o convite para quem quiser aplicar: a Sessão de Viabilidade, com uma '
             'condição que vale só hoje, 11/11.',
      andamento='Daqui a pouco os especialistas apresentam o próximo passo para quem quiser aplicar na própria família.',
      amanha=''),
]

pecas = []

def q(txt):  # citação em bloco (como o lead recebe)
    return '\n'.join('>' + (' ' + l if l else '') for l in txt.strip().split('\n'))

def api(texto, botoes):
    return q(texto + '\n\n' + SAIR + '\n\n' + botoes)

def grava(pasta, fase, data, dia, hora, canal, cod, peca, publico, ideia, botao, arte, corpo, template='', status='revisão'):
    status = 'revisão'  # Marcos Paulo, 05/11: tudo em revisão
    if canal == 'E-mail' or cod.startswith(('CONT-', 'PONTE-')): return  # 05/11: PB sem e-mail, Ponte removida, contagem nova em copy/api e copy/grupo
    sub = os.path.join(raiz, 'cpl', pasta, canal.lower().replace('-', '').replace('ç', 'c').replace('ã', 'a'))
    os.makedirs(sub, exist_ok=True)
    caminho = os.path.join(sub, cod.lower() + '.md')
    titulo = f'{cod} · {hora} · {peca}'
    texto = (f'---\ntipo: copy\ncanal: {canal}\nfase: {fase}\ncodigo: {cod}\natualizado: 2026-11-05\nstatus: {status}\n---\n\n# {titulo}\n\n'
             f'| | |\n|---|---|\n| Dia | {dia} · {fase} |\n| Hora | {hora} |\n| Canal | {canal} |\n' + (f'| Template | `{template}` |\n' if template else '') +
             f'| Público | {publico} |\n| Ideia central | {ideia} |\n| Botão / link | {botao} |\n| Arte | {arte} |\n| Status | {status} |\n\n' + corpo.strip() + '\n')
    open(caminho, 'w').write(texto)
    pecas.append(dict(fase=fase, data=data, hora=hora, canal=canal, codigo=cod, peca=peca, publico=publico, ideia=ideia, template=template,
                      botao=botao, arte=arte, status=status, arquivo=os.path.relpath(caminho, raiz), titulo=titulo))

def email(assunto, pre, txt):
    return f'**Assunto:** {assunto}\n**Pré-cabeçalho:** {pre}\n\n' + q(txt + f'\n\n{ASS}')

for antigo in ('cpl-1', 'cpl-2', 'cpl-3', 'contagem', 'replay', 'treplay', 'carrinho', 'fechamento'):
    shutil.rmtree(os.path.join(raiz, 'cpl', antigo), ignore_errors=True)

# ---------------- Contagem e ponte (04 a 08/11) ----------------
CONT = [('04/11', 'quarta, 04/11', 5, 'quem são os especialistas: escritórios do Oiapoque ao Chuí, reunidos em 3 noites',
         'Faltam 5 dias para o Seminário Patrimônio Brasil.\n\nSão escritórios de todo o país, do Oiapoque ao Chuí, que trabalham todos os dias com o '
         'patrimônio de famílias como a sua. Nestas 3 noites, eles se reúnem para mostrar o que veem acontecer com o patrimônio das famílias.\n\n📅 9, 10 e 11/11, às 19h30 (Brasília)\n\n'
         '[Se a Live 4 for hoje: e hoje, às 19h30, tem a última live antes do seminário.]'),
        ('05/11', 'quinta, 05/11', 4, 'Transmissão 1: o problema que quase nenhuma família calcula',
         'Faltam 4 dias.\n\nNa *Transmissão 1*, segunda, 09/11, às 19h30, o tema é: *Será que a sua família precisa de estruturação patrimonial?*\n\n'
         'Os especialistas vão mostrar o que acontece com o patrimônio de uma família quando ninguém se prepara: o que se perde em silêncio e o que o inventário tira de quem fica.'),
        ('06/11', 'sexta, 06/11', 3, 'Transmissão 2: a solução e o número da sua família, ao vivo',
         'Faltam 3 dias.\n\nNa *Transmissão 2*, terça, 10/11, o tema é: *Como evitar o inventário e proteger o seu patrimônio?*\n\n'
         'E no meio da transmissão vamos liberar a calculadora *O Número*: você descobre, ao vivo, o número da sua família. Deixe o app do Patrimônio Brasil instalado [confirmar onde fica a calculadora: app ou central].'),
        ('07/11', 'sábado, 07/11', 2, 'Transmissão 3: o sistema, e um convite no fim',
         'Faltam 2 dias.\n\nNa *Transmissão 3*, quarta, 11/11, o tema é: *A ferramenta que protege o seu patrimônio de vez.*\n\n'
         'É a transmissão em que tudo se junta: o sistema, passo a passo. No fim, vamos fazer um convite para quem quiser aplicar na própria família, com uma condição que vale só naquele dia.'),
        ('08/11', 'domingo, 08/11', 1, 'é amanhã: a sala abre às 19h; assista com quem decide junto',
         'É amanhã. 🔴\n\nSegunda, 09/11, às 19h30 (Brasília), começa o Seminário Patrimônio Brasil. [Se houver sessão extra: a sala abre às 19h.]\n\n'
         'Uma sugestão: assista com quem decide junto com você sobre o patrimônio da família. O link sai aqui no grupo, amanhã.')]
for data, dia, n, ideia, txt in CONT:
    grava('contagem', 'CONTAGEM', data, dia, '11h', 'Grupo', f'CONT-GRUPO-{n}', f'faltam {n} dias' if n > 1 else 'é amanhã', 'todos os grupos (VIP e GERAL)', ideia, '—',
          f'`pb_cont_{n}.jpg` [a gerar]', q(f'*FALTAM {n} DIAS* ⏳\n\n' + txt.split('\n\n', 1)[1] if n > 1 else txt))
grava('contagem', 'CONTAGEM', '06/11', 'sexta, 06/11', '11h', 'E-mail', 'CONT-EMAIL-3', 'faltam 3 dias', 'toda a base (listas 667, 668 e 669)',
      'os 3 dias, um por um; na Transmissão 2, o número da sua família ao vivo', f'link do grupo do público · {G_MQL} · {G_GERAL} (fora) · página (no grupo)', '`pb_cont_3.jpg`', email(
      'Faltam 3 dias: o que você vai ver em cada noite', 'Seminário Patrimônio Brasil · 9, 10 e 11/11, às 19h30',
      '%FIRSTNAME%, faltam 3 dias para o Seminário Patrimônio Brasil.\n\nSão 3 noites, às 19h30 (horário de Brasília):\n\n' + '\n'.join(f'• {a}' for a in TRANSM_LISTA) +
      '\n\nNa segunda noite, vamos liberar a calculadora O Número, e você descobre, ao vivo, o número da sua família.\n\n'
      '[versão fora do grupo] O link de cada transmissão sai pelo grupo oficial no WhatsApp. Entre pelo botão para receber.\n\n**[Salvar as datas]** · fora do grupo: **[Entrar no grupo]**'))
grava('contagem', 'CONTAGEM', '07/11', 'sábado, 07/11', '11h', 'E-mail', 'CONT-EMAIL-2', 'faltam 2 dias', 'toda a base (listas 667, 668 e 669)',
      'traga quem decide: o seminário rende mais assistido a dois', f'{G_MQL} · {G_GERAL} (fora) · página (no grupo)', '`pb_cont_2.jpg`', email(
      'Quem decide com você sobre o patrimônio da família?', 'Faltam 2 dias para o Seminário Patrimônio Brasil.',
      '%FIRSTNAME%, faltam 2 dias.\n\nUma pergunta antes de segunda: quem decide junto com você sobre o patrimônio da família? Marido, esposa, filhos?\n\n'
      'O seminário rende mais quando é assistido por quem decide junto. Muita família adia essa conversa justamente porque falta uma hora certa para ela. '
      'Segunda, 09/11, às 19h30, pode ser essa hora.\n\n[versão fora do grupo] O link sai pelo grupo oficial no WhatsApp.\n\n**[Salvar o horário]** · fora do grupo: **[Entrar no grupo]**'))
grava('contagem', 'PONTE', '08/11', 'domingo, 08/11', '10h', 'API', 'PONTE-API-01', 'é amanhã · no grupo', 'no grupo (VIP e GERAL)',
      'amanhã às 19h30 começa; o link sai no grupo', '[LINK_CPL1] ou página do seminário', '`pb_ponte_amanha_esp.jpg` [a gerar]',
      '**Texto** (template `pb_2026_11_cpl_hoje`, com {{2}} = "amanhã, segunda, 09/11"):\n\n' + api(
      'Lembrete da sua inscrição: {{1}}, amanhã, segunda, 09/11, às 19h30 (horário de Brasília), acontece a primeira transmissão do Seminário Patrimônio Brasil, ao vivo. '
      'Tema: "Será que a sua família precisa de estruturação patrimonial?". O acesso está no botão abaixo.', '[Ver a transmissão] [Sair]'), 'pb_2026_11_cpl_hoje')
grava('contagem', 'PONTE', '08/11', 'domingo, 08/11', '10h', 'API', 'PONTE-API-01G', 'é amanhã · fora do grupo', 'fora do grupo · VIP → grupo VIP · GERAL → grupo GERAL',
      'o link sai pelo grupo: entre hoje para receber amanhã', f'{G_MQL} · {G_GERAL}', '`pb_rec_grupo_esp.jpg`',
      '**Texto** (template `pb_2026_11_rec_ponte` [a criar], Utilidade):\n\n' + api(
      'Aviso aos inscritos: {{1}}, amanhã, segunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil. O link de cada transmissão sai pelo grupo de '
      'participantes no WhatsApp, e o seu acesso ao grupo ainda não foi concluído. Toque no botão abaixo para entrar.', '[Acessar o grupo] [Sair]'), 'pb_2026_11_rec_ponte')
grava('contagem', 'PONTE', '08/11', 'domingo, 08/11', '18h', 'E-mail', 'PONTE-EMAIL-01', 'é amanhã', 'toda a base (3 versões: no grupo, fora VIP, fora GERAL)',
      'amanhã começa; assista com quem decide', f'página do seminário · {G_MQL} · {G_GERAL}', '`pb_ponte_amanha_esp.jpg`', email(
      'Amanhã, 19h30: começa o Seminário Patrimônio Brasil', 'Três noites, com os especialistas do Patrimônio Brasil.',
      '%FIRSTNAME%, é amanhã.\n\nSegunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil.\n\n' + '\n'.join(f'• {a}' for a in TRANSM_LISTA) +
      '\n\nSe puder, assista com quem decide junto com você.\n\n[versão fora do grupo] O link de cada transmissão sai pelo grupo oficial no WhatsApp. Entre hoje para receber amanhã.\n\n'
      '**[Salvar o horário]** · fora do grupo: **[Entrar no grupo]**'))

# ---------------- CPLs 1, 2 e 3 ----------------
for c in CPLS:
    n, L, pasta, fase = c['n'], c['link'], f"cpl-{c['n']}", f"CPL {c['n']}"
    arte = lambda m: f'`pb_cpl{n}_{m}_esp.jpg` [a gerar]'
    G = lambda *a, **k: grava(pasta, fase, c['data'], c['dia'], *a, **k)
    tema = c['tema']
    # API (Infobip 2976, Utilidade, imagem): só lembrete e acesso, nunca oferta
    G('08h30', 'API', f'CPL{n}-API-01', 'é hoje · link da transmissão', 'no grupo (VIP e GERAL)', f"é hoje: {c['papel']}", L, arte('hoje'),
      '**Texto** ({{1}} nome · {{2}} dia · {{3}} transmissão · {{4}} tema):\n\n' + api('Lembrete da sua inscrição: {{1}}, hoje, {{2}}, às 19h30 (horário de Brasília), acontece a {{3}} do Seminário Patrimônio Brasil, ao vivo. Tema: "{{4}}". O acesso à transmissão está no botão abaixo.', '[Assistir à transmissão] [Sair]') +
      f"\n\n**Valores de hoje:** {{{{2}}}} = {c['dia']} · {{{{3}}}} = {c['ord']} · {{{{4}}}} = {tema}", 'pb_2026_11_cpl_hoje')
    G('08h30', 'API', f'CPL{n}-API-01G', 'é hoje · entrar no grupo', 'fora do grupo · VIP → grupo VIP · GERAL → grupo GERAL', 'o link sai pelo grupo: entre para receber', f'{G_MQL} · {G_GERAL}', arte('hoje'),
      '**Texto** ({{1}} nome · {{2}} dia · {{3}} transmissão · botão: fim do link do grupo):\n\n' + api('Lembrete da sua inscrição: {{1}}, hoje, {{2}}, às 19h30 (horário de Brasília), acontece a {{3}} do Seminário Patrimônio Brasil. O link da transmissão e os materiais de cada transmissão saem pelo grupo oficial no WhatsApp. Entre pelo botão abaixo para receber o acesso.', '[Entrar no grupo] [Sair]') +
      '\n\nA partir das 14h, quem está fora do grupo também recebe o link da transmissão: no dia, o objetivo é a pessoa assistir.', 'pb_2026_11_cpl_grupo')
    G('14h', 'API', f'CPL{n}-API-02', 'o que vamos tratar hoje', 'toda a base', c['resumo'], L, arte('tema'),
      '**Texto** ({{1}} nome · {{2}} o que vamos tratar):\n\n' + api('Lembrete da sua inscrição: {{1}}, hoje às 19h30 (horário de Brasília) tem transmissão do Seminário Patrimônio Brasil. O que vamos tratar: {{2}}. Deixe o horário reservado. O acesso está no botão abaixo.', '[Ver a transmissão] [Sair]') +
      f"\n\n**{{{{2}}}} hoje:** {c['resumo']}.", 'pb_2026_11_cpl_tema')
    G('18h30', 'API', f'CPL{n}-API-03', 'falta 1 hora', 'toda a base', f"falta 1 hora: {tema}", L, arte('1hora'),
      '**Texto** ({{1}} nome · {{2}} transmissão · {{3}} tema):\n\n' + api('Lembrete da sua inscrição: {{1}}, falta 1 hora para a {{2}} do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília). Tema: "{{3}}". O acesso está no botão abaixo.', '[Assistir à transmissão] [Sair]') +
      f"\n\n**Valores de hoje:** {{{{2}}}} = {c['ord']} · {{{{3}}}} = {tema}", 'pb_2026_11_cpl_1hora')
    G('19h30', 'API', f'CPL{n}-API-04', 'começou, ao vivo', 'toda a base', 'começou agora', L, arte('aovivo'),
      '**Texto** ({{1}} nome · {{2}} transmissão · {{3}} tema):\n\n' + api('Atualização da sua inscrição: {{1}}, a {{2}} do Seminário Patrimônio Brasil começou agora, ao vivo. Tema: "{{3}}". Entre pelo botão abaixo.', '[Entrar na transmissão] [Sair]') +
      f"\n\n**Valores de hoje:** {{{{2}}}} = {c['ord']} · {{{{3}}}} = {tema}\n\nHorário: o roteiro tem a sala aberta às 19h (sessão extra) e o ao vivo do grupo às 19h58 nos seminários anteriores. Proposta: 19h30. [confirmar com o Arthur]", 'pb_2026_11_cpl_aovivo')
    G('20h15', 'API', f'CPL{n}-API-05', 'em andamento, ainda dá tempo', 'toda a base', c['andamento'], L, arte('andamento'),
      '**Texto** ({{1}} nome · {{2}} frase do dia):\n\n' + api('Atualização da sua inscrição: {{1}}, a transmissão de hoje do Seminário Patrimônio Brasil está em andamento e a transmissão continua aberta. {{2}} Ainda dá tempo de entrar pelo botão abaixo.', '[Entrar na transmissão] [Sair]') +
      f"\n\n**{{{{2}}}} hoje:** {c['andamento']}", 'pb_2026_11_cpl_andamento')

    # E-mail (AC): voz do conjunto
    fora = '\n\n[versão fora do grupo] O link da transmissão e os materiais de cada transmissão saem pelo grupo oficial no WhatsApp. Entre pelo botão para receber.'
    G('08h', 'E-mail', f'CPL{n}-EMAIL-01', 'é hoje', 'no grupo → transmissão · fora VIP → grupo VIP · fora GERAL → grupo GERAL (3 campanhas)', f"é hoje: {c['papel']}", f'{L} · {G_MQL} · {G_GERAL}', arte('hoje'), email(
      f'Hoje, 19h30: {tema}', f"{c['ORD']} do Seminário Patrimônio Brasil, ao vivo.",
      f"Olá, %FIRSTNAME%,\n\nHoje, {c['dia']}, às 19h30 (horário de Brasília), é a {c['ord']} do Seminário Patrimônio Brasil.\n\n**Tema:** {tema}\n\n{c['gancho']}" + fora +
      '\n\n**[Assistir à transmissão]** · fora do grupo: **[Entrar no grupo]**\n\nAté as 19h30.'))
    G('18h30', 'E-mail', f'CPL{n}-EMAIL-02', 'falta 1 hora', 'toda a base (listas 667, 668 e 669 atualizadas)', f"falta 1 hora: {c['resumo']}", L, arte('1hora'), email(
      f'Em 1 hora: {tema}', 'Às 19h30, ao vivo.',
      f"%FIRSTNAME%, daqui a 1 hora começa a {c['ord']} do Seminário Patrimônio Brasil.\n\n**Hoje, às 19h30 (horário de Brasília):** {tema}\n\nVamos tratar de {c['resumo']}." +
      ('\n\nDeixe o celular por perto: a calculadora é liberada durante a transmissão.' if n == 2 else '') + '\n\n**[Assistir à transmissão]**\n\nNos vemos lá.'))
    G('19h30', 'E-mail', f'CPL{n}-EMAIL-03', 'começou, ao vivo', 'toda a base', 'começou agora', L, arte('aovivo'), email(
      '%FIRSTNAME%, começou: estamos ao vivo agora', f"A {c['ord']} do Seminário Patrimônio Brasil já está no ar.",
      f"%FIRSTNAME%, começou. A {c['ord']} do Seminário Patrimônio Brasil está ao vivo agora.\n\n**Tema de hoje:** {tema}\n\nEntre agora para acompanhar desde o início.\n\n**[Entrar na transmissão agora]**\n\nSe o botão não abrir, copie este link: {L}"))
    if n < 3:
        G('21h45', 'E-mail', f'CPL{n}-EMAIL-04', 'depois da transmissão · amanhã tem mais', 'toda a base', c['amanha'].split('\n')[0], c['prox'], arte('amanha'), email(
          'O que você viu hoje, e o que vem amanhã', c['amanha'].split(':')[0] + '.',
          f"%FIRSTNAME%, obrigado por estar com a gente hoje.\n\n{c['amanha']}\n\n**[Salvar o link da próxima transmissão]**"))
    else:
        G('20h40', 'E-mail', 'CPL3-EMAIL-04', 'Sessão de Viabilidade aberta', 'toda a base', 'logo depois do convite (pitch às 20h25): a condição de dia único, aberta agora', CHECKOUT, arte('carrinho'), email(
          'A Sessão de Viabilidade está aberta', 'A condição de hoje vale só em 11/11.',
          '%FIRSTNAME%, acabamos de apresentar, ao vivo, o próximo passo para quem quer aplicar o que viu nas três transmissões.\n\n'
          'É a **Sessão de Viabilidade**: um dos escritórios do Patrimônio Brasil olha o patrimônio da sua família e mostra se a estruturação faz sentido no seu caso, e como fazer.\n\n'
          f'**Só hoje, 11/11:** [VALOR_SV_11_11, pagamento e hora do fim a definir: pendência 12].\n\n{OFERTA}\n\n**[Quero a minha Sessão de Viabilidade]**') +
          '\n\nPeça de oferta: só e-mail e grupo. Por API, a Meta classificaria como Marketing (~R$ 0,35 por envio).', status='aguarda definição')
        G('[hora do fim − 1h30]', 'E-mail', 'CPL3-EMAIL-05', 'últimas horas da condição do dia', 'toda a base, sem quem já comprou', 'a condição de dia único termina hoje [hora real]', CHECKOUT, '—', email(
          'A condição de hoje termina às [HORA]', 'Sessão de Viabilidade · 11/11.',
          f'%FIRSTNAME%, a condição especial da Sessão de Viabilidade termina hoje, às [HORA DO FIM].\n\n{OFERTA}\n\n[Número real de vagas preenchidas, se houver.]\n\n**[Quero a minha Sessão de Viabilidade]**'), status='aguarda definição')

    # Grupo (SendFlow, o Marcos Paulo posta)
    G('07h', 'Grupo', f'CPL{n}-GRUPO-00', 'nome e descrição do grupo', 'todos os grupos VIP e GERAL', 'a programação dos 3 dias, com o de hoje em destaque', '—', '—',
      f'**Nome do grupo:** PB · TRANSMISSÃO {n} HOJE 19H30 [confirmar padrão de nome com o Victor Hugo]\n\n**Descrição:**\n\n' + q(
      f"🔴 *SEMINÁRIO PATRIMÔNIO BRASIL · TRANSMISSÃO {n} HOJE, {c['data']}, ÀS 19H30 (BRASÍLIA)*\n\n*Tema de hoje:* {tema}\n\n" + '\n'.join(f'• {a}' for a in TRANSM_LISTA) +
      '\n\nO link de cada transmissão sai aqui. Desconfie de links com desconto: os números oficiais são os deste grupo.'))
    G('09h', 'Grupo', f'CPL{n}-GRUPO-01', 'é hoje', 'todos os grupos', f"é hoje: {c['papel']}", L, arte('hoje'), q(
      f"*É HOJE* 🔴\n\nHoje, {c['dia']}, às *19h30* (horário de Brasília), é a *{c['ORD']}* do Seminário Patrimônio Brasil.\n\n*Tema:* {tema}\n\n{c['gancho']}\n\nSalve o horário. O link sai aqui no grupo."))
    G('14h', 'Grupo', f'CPL{n}-GRUPO-02', 'vídeo do dia + link', 'todos os grupos', c['resumo'], L, '[VÍDEO DO DIA a receber]', q(
      ('O Seminário Patrimônio Brasil começa hoje' if n == 1 else f"Hoje tem a {c['ORD']} do Seminário Patrimônio Brasil") + f" 🎥\n\nAssista ao vídeo e já deixe o link da transmissão salvo:\n👉 {L}\n\n*Hoje, 19h30 (Brasília):* {tema}"))
    G('17h', 'Grupo', f'CPL{n}-GRUPO-03', 'prepare-se para a transmissão', 'todos os grupos', 'chame quem decide junto', L, '—', q(
      f"Faltam 2h30 para a *{c['ORD']}* ⏰\n\nPara aproveitar a transmissão de hoje:\n✅ assista de um lugar tranquilo, de preferência no computador ou na TV\n✅ tenha papel e caneta por perto\n"
      "✅ chame quem decide junto com você sobre o patrimônio da família: marido, esposa, filhos" + ('\n✅ deixe o celular por perto: a calculadora O Número é liberada durante a transmissão' if n == 2 else '') + f"\n\nLink da transmissão: {L}"))
    G('18h30', 'Grupo', f'CPL{n}-GRUPO-04', 'falta 1 hora', 'todos os grupos', f'falta 1 hora: {tema}', L, arte('1hora'), q(f"*Falta 1 hora* ⏳\n\nÀs 19h30 começa a *{c['ORD']}*: {tema}\n\nEntre pelo link:\n👉 {L}"))
    G('19h', 'Grupo', f'CPL{n}-GRUPO-04B', 'a sala está aberta', 'todos os grupos', 'a sala abre às 19h (sessão extra antes da transmissão)', L, '—', q(
      f"A sala da *{c['ORD']}* já está aberta 🚪\n\n[Se houver sessão extra: antes da transmissão, das 19h às 19h30, {{o que acontece na sessão extra: conteúdo ou tira-dúvidas, pendência 13}}.]\n\n👉 {L}"), status='aguarda definição')
    G('19h30', 'Grupo', f'CPL{n}-GRUPO-05', 'estamos ao vivo', 'todos os grupos', 'começou agora', L, arte('aovivo'), q(f"🔴 *ESTAMOS AO VIVO*\n\nA *{c['ORD']}* do Seminário Patrimônio Brasil começou agora.\n\n👉 {L}"))
    G('20h15', 'Grupo', f'CPL{n}-GRUPO-05B', 'ainda dá tempo', 'todos os grupos', c['andamento'], L, '—', q(f"Ainda dá tempo de entrar ⏱️\n\n{c['andamento']}\n\n👉 {L}"))
    if n < 3:
        G('21h45', 'Grupo', f'CPL{n}-GRUPO-06', 'depois da transmissão · amanhã', 'todos os grupos', c['amanha'].split('\n')[0], c['prox'], '—', q(
          f"Obrigado a todos que estiveram com a gente na *{c['ORD']}* 🙏\n\n{c['amanha']}\n\nDeixe o link salvo:\n👉 {c['prox']}"))
    else:
        G('20h40', 'Grupo', 'CPL3-GRUPO-06', 'Sessão de Viabilidade aberta', 'todos os grupos', 'logo depois do convite: aberta agora, condição de hoje', CHECKOUT, arte('carrinho'), q(
          f"*A Sessão de Viabilidade está aberta* 🔓\n\nA condição de hoje vale só em 11/11, até [HORA DO FIM].\n\n✅ os 10 primeiros são atendidos pessoalmente pelos donos dos escritórios\n"
          f"✅ os 50 primeiros recebem [BÔNUS DOS 50 PRIMEIROS: redação a validar]\n✅ garantia de devolução integral\n\n👉 {CHECKOUT}"), status='aguarda definição')
        G('[hora do fim − 1h]', 'Grupo', 'CPL3-GRUPO-07', 'falta 1 hora para acabar a condição', 'todos os grupos', 'escassez real: hora do fim e vagas reais', CHECKOUT, '—', q(
          f"Falta 1 hora para acabar a condição de hoje ⏳\n\n[Vagas reais: X dos 10 primeiros e Y dos 50 primeiros já preenchidas.]\n\n👉 {CHECKOUT}"), status='aguarda definição')
    hora_lig = '18h10' if n == 1 else '19h'
    G(hora_lig, 'Ligação', f'CPL{n}-LIG-01', 'ligação · lembrete da transmissão', '[público a definir: no grupo ou fora do grupo]', 'lembrar a transmissão de hoje e o link', L, '—',
      f"**Roteiro curto** (ligação gravada ou time):\n\n" + q(f"Oi, aqui é do Seminário Patrimônio Brasil. Hoje, às 19h30, tem a {c['ord']}: {tema}. O link está no seu WhatsApp. Até daqui a pouco."),
      status='aguarda definição')

# ---------------- Replay (12/11), treplay (13/11), carrinho (14/11) e fechamento (15/11) ----------------
CH05 = 'Anunciar replay derruba o ao vivo (seminários anteriores: 9,64% para 2,39%). Pendência CH-05: o Arthur decide se o replay é anunciado à base toda.'
COND = '[condição de 12 a 15/11 a definir: a de 11/11 vale só no dia]'
R = lambda *a, **k: grava('replay', 'REPLAY', '12/11', 'quinta, 12/11', *a, **k)
R('09h', 'Grupo', 'REP-GRUPO-00', 'nome e descrição: Sessão de Viabilidade aberta', 'todos os grupos', 'o grupo passa a ser o canal da Sessão de Viabilidade', CHECKOUT, '—',
  '**Nome do grupo:** PB · SESSÃO DE VIABILIDADE ABERTA [confirmar com o Victor Hugo]\n\n**Descrição:**\n\n' + q(f'🔓 *SESSÃO DE VIABILIDADE ABERTA*\n\nUm dos escritórios do Patrimônio Brasil olha o patrimônio da sua família e mostra se a estruturação faz sentido no seu caso.\n\n{COND}\n\n👉 {CHECKOUT}'), status='aguarda definição')
R('09h', 'E-mail', 'REP-EMAIL-01', 'o que ficou de ontem', 'toda a base, sem quem já comprou', 'o resumo das 3 transmissões e o próximo passo para quem não decidiu', CHECKOUT, '—', email(
  'O que a sua família precisa decidir depois destas 3 noites', 'Sessão de Viabilidade aberta.',
  '%FIRSTNAME%, nas três transmissões do Seminário Patrimônio Brasil você viu:\n\n• o problema: o que o inventário tira de quem fica;\n• a solução: como evitar o inventário com os pais no controle dos bens;\n• o sistema: como isso é feito, passo a passo.\n\n'
  f'O próximo passo é a **Sessão de Viabilidade**: um escritório do Patrimônio Brasil olha o caso da sua família e mostra se faz sentido, e como fazer.\n\n{COND}\n\n**[Quero a minha Sessão de Viabilidade]**'), status='aguarda definição')
R('13h', 'Grupo', 'REP-GRUPO-01', 'material: como conversar com quem decide', 'todos os grupos', 'objeção nº 1: "preciso falar com o marido ou a esposa"', 'material [PDF a definir]', '[PDF a receber]', q(
  'Muita gente nos escreveu ontem: "preciso conversar com o meu marido / a minha esposa antes de decidir". 💬\n\nFaz todo sentido. Por isso preparamos um material curto para essa conversa: [PDF].\n\n'
  f'Se a decisão for de vocês dois, a Sessão de Viabilidade pode ser feita junto.\n\n👉 {CHECKOUT}'), status='aguarda definição')
for hora, canal, cod, peca, ideia, corpo in [
    ('18h30', 'Grupo', 'REP-GRUPO-02', 'falta 1 hora para a reapresentação', 'reapresentação da Transmissão 3 hoje, para quem não decidiu', q('Hoje, às 19h30, reapresentamos a *Transmissão 3*: *A ferramenta que protege o seu patrimônio de vez*.\n\nPara quem não conseguiu assistir ou quer rever com a família.\n\n👉 [LINK_REPLAY]')),
    ('19h30', 'Grupo', 'REP-GRUPO-03', 'reapresentação no ar', 'no ar agora', q('🔴 A reapresentação da *Transmissão 3* está no ar.\n\n👉 [LINK_REPLAY]')),
    ('18h30', 'E-mail', 'REP-EMAIL-02', 'falta 1 hora para a reapresentação', 'reapresentação da Transmissão 3 hoje', email('Hoje, 19h30: a Transmissão 3 de novo, para quem não viu', 'Reapresentação do Seminário Patrimônio Brasil.', '%FIRSTNAME%, hoje, às 19h30 (horário de Brasília), reapresentamos a terceira transmissão: A ferramenta que protege o seu patrimônio de vez.\n\nSe você não assistiu, ou quer rever com quem decide junto, é a hora.\n\n**[Assistir à reapresentação]**')),
    ('19h30', 'E-mail', 'REP-EMAIL-03', 'reapresentação no ar', 'no ar agora', email('Está no ar: a Transmissão 3 de novo', 'Reapresentação do Seminário Patrimônio Brasil.', '%FIRSTNAME%, a reapresentação da terceira transmissão começou agora.\n\n**[Entrar agora]**'))]:
    R(hora, canal, cod, peca, 'toda a base, sem quem já comprou' if canal == 'E-mail' else 'todos os grupos', ideia, '[LINK_REPLAY]', '—', corpo + f'\n\n{CH05}', status='aguarda definição')
for hora, cod, tpl, txt in [('18h30', 'REP-API-01', 'pb_2026_11_cpl_1hora', 'Lembrete da sua inscrição: {{1}}, falta 1 hora para a {{2}} do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília). Tema: "{{3}}". O acesso está no botão abaixo.'),
                            ('19h30', 'REP-API-02', 'pb_2026_11_cpl_aovivo', 'Atualização da sua inscrição: {{1}}, a {{2}} do Seminário Patrimônio Brasil começou agora, ao vivo. Tema: "{{3}}". Entre pelo botão abaixo.')]:
    R(hora, 'API', cod, 'falta 1 hora' if hora == '18h30' else 'no ar', 'toda a base, sem quem já comprou [só se o CH-05 liberar]', 'reapresentação da Transmissão 3', '[LINK_REPLAY]', '—',
      api(txt, '[Assistir] [Sair]') + '\n\n**Valores:** {{2}} = reapresentação da terceira transmissão · {{3}} = A ferramenta que protege o seu patrimônio de vez\n\n' + CH05, tpl, status='aguarda definição')
R('20h40', 'Grupo', 'REP-GRUPO-04', 'link da Sessão de Viabilidade', 'todos os grupos', 'logo depois do convite reapresentado', CHECKOUT, '—', q(f'Para quem acabou de ver o convite na reapresentação: 🔓\n\n{COND}\n\n👉 {CHECKOUT}'), status='aguarda definição')
R('20h40', 'E-mail', 'REP-EMAIL-04', 'link da Sessão de Viabilidade', 'toda a base, sem quem já comprou', 'logo depois do convite reapresentado', CHECKOUT, '—', email('O link da Sessão de Viabilidade', 'Para quem acabou de ver o convite.', f'%FIRSTNAME%, este é o link da Sessão de Viabilidade, para quem acabou de ver o convite na reapresentação.\n\n{COND}\n\n**[Quero a minha Sessão de Viabilidade]**'), status='aguarda definição')

ROT = '**Roteiro curto** (ligação gravada ou time):\n\n'
R('19h', 'Ligação', 'REP-LIG-01', 'ligação · estamos quase na hora', '[público a definir: no grupo ou fora do grupo]', 'lembrar a reapresentação de hoje e o link', '[LINK_REPLAY]', '—',
  ROT + q('Oi, aqui é do Seminário Patrimônio Brasil. Estamos quase na hora: hoje, às 19h30, reapresentamos a terceira transmissão, A ferramenta que protege o seu patrimônio de vez. O link está no seu WhatsApp. Até daqui a pouco.'))

T = lambda *a, **k: grava('treplay', 'TREPLAY', '13/11', 'sexta, 13/11', *a, **k)
T('09h', 'Grupo', 'TRE-GRUPO-01', 'hoje: estudo de caso', 'todos os grupos', 'um caso de família, do começo ao fim, na sessão extra', '[LINK_TREPLAY]', '—', q('Hoje, às 19h30, tem o último encontro do Seminário Patrimônio Brasil. 📂\n\nNa sessão extra, os especialistas abrem um caso de família do começo ao fim: como estava, o que foi feito e como ficou. [caso a confirmar]\n\n👉 [LINK_TREPLAY]'), status='aguarda definição')
T('09h', 'E-mail', 'TRE-EMAIL-01', 'hoje: estudo de caso', 'toda a base, sem quem já comprou', 'um caso de família, do começo ao fim', '[LINK_TREPLAY]', '—', email('Hoje: um caso de família, do começo ao fim', 'Último encontro do Seminário Patrimônio Brasil, às 19h30.', '%FIRSTNAME%, hoje, às 19h30 (horário de Brasília), é o último encontro do Seminário Patrimônio Brasil.\n\nOs especialistas abrem um caso de família do começo ao fim: como estava, o que foi feito e como ficou.\n\n**[Salvar o horário]**'), status='aguarda definição')
T('18h30', 'Grupo', 'TRE-GRUPO-02', 'falta 1 hora', 'todos os grupos', 'último encontro em 1 hora', '[LINK_TREPLAY]', '—', q('Falta 1 hora para o último encontro ⏳\n\n👉 [LINK_TREPLAY]'), status='aguarda definição')
T('19h30', 'Grupo', 'TRE-GRUPO-03', 'estamos ao vivo', 'todos os grupos', 'no ar agora', '[LINK_TREPLAY]', '—', q('🔴 *ESTAMOS AO VIVO*\n\nO último encontro do Seminário Patrimônio Brasil começou.\n\n👉 [LINK_TREPLAY]'), status='aguarda definição')
T('19h30', 'E-mail', 'TRE-EMAIL-02', 'estamos ao vivo', 'toda a base, sem quem já comprou', 'no ar agora', '[LINK_TREPLAY]', '—', email('Começou: o último encontro', 'Seminário Patrimônio Brasil.', '%FIRSTNAME%, o último encontro começou agora.\n\n**[Entrar agora]**'), status='aguarda definição')
T('21h', 'Grupo', 'TRE-GRUPO-04', 'as dúvidas de hoje', 'todos os grupos', 'responder as objeções que apareceram no encontro', CHECKOUT, '—', q(f'As 3 perguntas que mais apareceram hoje: 💬\n\n1. [pergunta real 1 + resposta]\n2. [pergunta real 2 + resposta]\n3. [pergunta real 3 + resposta]\n\n{COND}\n\n👉 {CHECKOUT}'), status='aguarda definição')

T('19h', 'Ligação', 'TRE-LIG-01', 'ligação · estamos quase na hora', '[público a definir: no grupo ou fora do grupo]', 'lembrar o último encontro de hoje e o link', '[LINK_TREPLAY]', '—',
  ROT + q('Oi, aqui é do Seminário Patrimônio Brasil. Estamos quase na hora: hoje, às 19h30, é o último encontro, com um caso de família do começo ao fim. O link está no seu WhatsApp. Até daqui a pouco.'))

K = lambda *a, **k: grava('carrinho', 'CARRINHO', '14/11', 'sábado, 14/11', *a, **k)
K('10h', 'E-mail', 'CAR-EMAIL-01', '"é para quem tem muito patrimônio?"', 'toda a base, sem quem já comprou', 'objeção: não é só para quem tem muito; quem decide é o caso da família', CHECKOUT, '—', email(
  '"Isso é para quem tem muito patrimônio?"', 'A dúvida que mais recebemos nesta semana.',
  '%FIRSTNAME%, é a dúvida que mais recebemos desde quarta.\n\nA resposta curta: quem diz se faz sentido não é o tamanho do patrimônio, é o caso da família. Por isso a Sessão de Viabilidade existe: um escritório olha o seu caso e diz, com clareza, se vale a pena e como fazer.\n\n'
  f'{COND}\n\n**[Quero a minha Sessão de Viabilidade]**'), status='aguarda definição')
K('10h', 'Grupo', 'CAR-GRUPO-01', 'áudio para ouvir com a família', 'todos os grupos', 'um áudio de 5 minutos para ouvir com quem decide junto', CHECKOUT, '[ÁUDIO a gravar]', q(f'Um áudio de 5 minutos para ouvir com quem decide junto com você 🎧\n\n[áudio]\n\n👉 {CHECKOUT}'), status='aguarda definição')
K('18h', 'E-mail', 'CAR-EMAIL-02', 'tempo e manutenção', 'toda a base, sem quem já comprou', 'objeções: "não tenho tempo" e "dá trabalho manter"', CHECKOUT, '—', email(
  'Quanto tempo isso toma da sua família?', 'Sessão de Viabilidade · até domingo, 15/11.',
  '%FIRSTNAME%, outra dúvida frequente: "quanto tempo isso vai tomar?" e "dá trabalho manter depois?".\n\n[Resposta validada pelos especialistas: tempo da Sessão, o que a família faz e o que o escritório faz, e como funciona depois. Sem prometer economia.]\n\n'
  f'{COND}\n\n**[Quero a minha Sessão de Viabilidade]**'), status='aguarda definição')
K('18h', 'Grupo', 'CAR-GRUPO-02', 'as dúvidas mais comuns', 'todos os grupos', 'tempo, manutenção, "não é para mim"', CHECKOUT, '—', q(f'As dúvidas mais comuns sobre a Sessão de Viabilidade 💬\n\n[3 perguntas e respostas validadas]\n\nO carrinho fecha amanhã, domingo, às [HORA].\n\n👉 {CHECKOUT}'), status='aguarda definição')

F = lambda *a, **k: grava('fechamento', 'FECHAMENTO', '15/11', 'domingo, 15/11', *a, **k)
F('09h', 'Grupo', 'FEC-GRUPO-00', 'nome e descrição: último dia', 'todos os grupos', 'último dia, hora real do fim', CHECKOUT, '—', '**Nome do grupo:** PB · ÚLTIMO DIA [confirmar com o Victor Hugo]\n\n**Descrição:**\n\n' + q(f'⏳ *ÚLTIMO DIA* da Sessão de Viabilidade: hoje, até [HORA].\n\n👉 {CHECKOUT}'), status='aguarda definição')
F('09h', 'E-mail', 'FEC-EMAIL-01', 'último dia', 'toda a base, sem quem já comprou', 'hoje é o último dia; o que a família leva da Sessão', CHECKOUT, '—', email('Último dia', 'A Sessão de Viabilidade fecha hoje, às [HORA].', f'%FIRSTNAME%, hoje é o último dia para garantir a Sessão de Viabilidade. Fecha às [HORA].\n\n{COND}\n\n**[Quero a minha Sessão de Viabilidade]**'), status='aguarda definição')
for hora, cod, txt in [('12h', 'FEC-GRUPO-01', 'Último dia ⏳ A Sessão de Viabilidade fecha hoje, às [HORA].'),
                       ('15h', 'FEC-GRUPO-02', 'Faltam [X] horas ⏳ [vagas reais, se houver número].'),
                       ('18h', 'FEC-GRUPO-03', 'Faltam [X] horas. Se a decisão é de vocês dois, essa é a hora da conversa. 💬'),
                       ('[hora do fim − 1h]', 'FEC-GRUPO-04', 'Falta 1 hora para fechar ⏳'),
                       ('[hora do fim]', 'FEC-GRUPO-05', 'Encerramos. 🙏 Obrigado a todos que estiveram com a gente nestas noites. [mensagem de encerramento]')]:
    F(hora, 'Grupo', cod, txt.split(' ⏳')[0].split(' 🙏')[0].split('. Se')[0], 'todos os grupos', 'escassez real: só hora e vagas verdadeiras', CHECKOUT, '—', q(txt + ('' if cod.endswith('05') else f'\n\n👉 {CHECKOUT}')), status='aguarda definição')
F('18h', 'E-mail', 'FEC-EMAIL-02', 'faltam poucas horas', 'toda a base, sem quem já comprou', 'faltam poucas horas, hora real', CHECKOUT, '—', email('Faltam poucas horas', 'A Sessão de Viabilidade fecha hoje, às [HORA].', '%FIRSTNAME%, a Sessão de Viabilidade fecha hoje, às [HORA].\n\n**[Quero a minha Sessão de Viabilidade]**'), status='aguarda definição')

# ---------------- Aquecimento: cada seção de copy dos arquivos de aquecimento/ vira uma peça do manifesto ----------------
AQ = [('aquecimento/2026-10-26-live-1.md', 'Live 1', '26/10'), ('aquecimento/2026-10-28-live-2.md', 'Live 2', '28/10'),
      ('aquecimento/2026-11-02-live-3.md', 'Live 3', '02/11'), ('aquecimento/2026-11-04-live-4.md', 'Live 4', '04/11'),
      ('aquecimento/grupo.md', 'Semana', '26/10')]
for arq, live, data in []:  # 05/11: aquecimento já enviado fica fora da régua; os docs são o registro do que saiu
    txt = open(os.path.join(raiz, arq)).read()
    for sec in re.split(r'\n(?=## )', txt)[1:]:
        h = sec.split('\n', 1)[0][3:].strip()
        canal = 'API' if '· API' in h else 'E-mail' if 'E-mail' in h else 'Grupo' if arq.endswith('grupo.md') else None
        if not canal: continue
        cod = h.split(' · ')[0].strip() if canal != 'Grupo' else ('G-SEMANA' if 'Mensagem' in h else 'G-DESCRICAO')
        cod = f"AQ-{live.replace(' ', '')}-{cod}".upper().replace('AQ-SEMANA-', 'AQ-')
        hora = next((p for p in h.split(' · ') if re.match(r'^\d{1,2}h', p)), '')
        pecas.append(dict(fase='AQUECIMENTO', data=data, hora=hora, canal=canal, codigo=cod, peca=h, publico='ver arquivo', ideia='', template='', botao='', arte='',
                          status='para revisão', arquivo=arq, titulo=f"{cod} · {h.replace('`', '')}", corpo=f"# {cod} · {h}\n\nFonte: {arq}\n\n{sec.split(chr(10), 1)[1].strip()}\n"))

json.dump(pecas, open(saida_manifesto, 'w'), ensure_ascii=False, indent=1)
for arq, canal in (('copy/api/contagem.md', 'API'), ('copy/grupo/contagem.md', 'Grupo')):
    for cod, peca in re.findall(r'^## (CT-\S+) · (.+?)(?: · `.*)?$', open(os.path.join(raiz, arq)).read(), re.M):
        n = re.search(r'F(\d)', cod).group(1); d = {'4': '05/11', '3': '06/11', '2': '07/11', '1': '08/11'}[n]
        pecas.append(dict(fase='CONTAGEM', data=d, hora='a definir' if canal == 'API' else '11h', canal=canal, codigo=cod, peca=peca, publico='ver arquivo', ideia='', status='revisão', arquivo=arq))

# ---------------- planos/regua-completa.md: temas e grade, uma linha por peça ----------------
TEMAS = [('Live 1 · seg 26/10', 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?', 'o que muda e o que não muda; as 3 contas do inventário (dinheiro, tempo, briga)', 'Dra. Elaine (âncora), Bernadete e Zanella', 'anúncio de 09, 10 e 11/11'),
         ('Live 2 · qua 28/10', 'Como falar de herança com a família sem virar briga?', 'a conversa que a família adia; objeção "preciso falar com o marido ou a esposa"', 'Deyse Engel (âncora), Renan Santos e Anthony Sodré', 'assistir ao seminário com quem decide junto'),
         ('Live 3 · seg 02/11', 'Testamento, doação ou seguro de vida evitam o inventário?', 'o que cada caminho resolve e o que não resolve', 'Bruno Couto (âncora)', 'primeira menção à Sessão de Viabilidade'),
         ('Live 4 · qua 04/11 (ou 06/11)', 'Como a reforma tributária muda o imposto que seus filhos vão pagar?', 'o que muda e quanto custa esperar (só com fonte jurídica)', 'Anthony Sodré e Zanella', 'ensaio do convite de 11/11, RSVP, traga quem decide'),
         ('Transmissão 1 · seg 09/11', CPLS[0]['tema'], 'o problema: erosão silenciosa, inventário como descapitalização, casos reais', 'Prof. Marcio e os Diamantes', 'amanhã o número da sua família; no dia 11 haverá um convite'),
         ('Transmissão 2 · ter 10/11', CPLS[1]['tema'], 'a solução: institucionalizar com os pais no controle; calculadora O Número ao vivo (20h21)', 'Prof. Marcio e os Diamantes', 'que sistema é esse? amanhã, condição de dia único; traga quem decide'),
         ('Transmissão 3 · qua 11/11', CPLS[2]['tema'], 'o sistema, passo a passo; convite às 20h25, repitch às 20h55', 'Prof. Marcio (convite) e Diamantes (objeções)', 'Sessão de Viabilidade em dia único'),
         ('Replay · qui 12/11', 'mesmo título da Transmissão 3', 'reapresenta o sistema e o convite (efeito W)', 'a definir', 'carrinho aberto (anúncio: pendência CH-05)'),
         ('Treplay · sex 13/11', 'mesmo título', 'estudo de caso na sessão extra; urgência e escassez reais', 'a definir', 'carrinho aberto'),
         ('Fechamento · dom 15/11', '—', 'fim do carrinho (hora a definir)', 'Arthur', '—')]
L = ['---', 'tipo: plano', 'atualizado: 2026-10-28', 'status: para revisão; gerado por pecas/fonte/gera-regua-completa.py (não editar à mão)', '---', '',
     '# Régua completa da mensageria · Seminário Patrimônio Brasil', '',
     'Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]]. Fontes: planilha de roteiro (aba Resumo e abas CPL 1 a 3) e gp-operacoes `projetos/2026-11-seminario-conjunto/concepcao.md` (seções 3, 5, 13, 14 e 18). '
     'Cadência dos seminários anteriores: planilha de mensageria do SEM JUL26 e `2026-09-seminario-elaine/`. Na planilha de mensageria do PB, as abas API, E-MAIL, GRUPO e LIGAÇÃO saem deste mesmo manifesto; no Drive, um Google Doc por peça.', '',
     '## Regras', '', '- Nunca usar a palavra proibida: é live ou transmissão.',
     '- Cada peça puxa o tema do dia: o problema (Transmissão 1), a solução (Transmissão 2), o sistema e o convite (Transmissão 3).',
     '- Não entregar a conta do inventário antes da Transmissão 2; nenhuma alíquota sem fonte jurídica; sem "blindagem", sem promessa de economia, sem escassez falsa (só hora e vagas reais).',
     '- API só lembrete e acesso, Utilidade, pelo 2976. Oferta só no grupo. O PB não envia e-mail desde 29/10.',
          '- Sorteio só dentro da live. A calculadora não fala em "economia".', '',
     '## Temas de cada dia', '', '| Dia | Título | O que se aborda | Quem fala | Gancho |', '|---|---|---|---|---|']
L += [f'| {a} | {b} | {c} | {d} | {e} |' for a, b, c, d, e in TEMAS]
L += ['', '## Grade (uma linha por peça)', '', '| Fase | Data | Hora | Canal | Código | Peça | Público | Ideia central | Status | Arquivo |', '|---|---|---|---|---|---|---|---|---|---|']
ordem = lambda p: (p['data'][3:] + p['data'][:2], re.sub(r'^(\d)h', r'0\1h', p['hora'] or '99'))
for p in sorted(pecas, key=ordem):
    L.append(f"| {p['fase']} | {p['data']} | {p['hora']} | {p['canal']} | {p['codigo']} | {p['peca']} | {p['publico']} | {p['ideia']} | {p['status']} | `{p['arquivo']}` |")
L += ['', '## Pendências que travam peças (status "aguarda definição")', '',
      '- Links da transmissão das 3 transmissões e onde acontece; link do replay e do treplay.',
      '- Link do checkout, valor e pagamento do dia 11, hora do fim da condição de dia único (pendência 12), condição de 12 a 15/11, redação do bônus dos 50 primeiros.',
      '- Replay anunciado à base ou não (CH-05); sessão extra às 19h (pendência 13); ao vivo às 19h30 ou 19h58.',
      '- Vídeo do dia, PDF da conversa com o cônjuge, áudio de 14/11, caso do treplay.',
      '- Ligações (18h10 e 19h): quem faz e para quem. Data da Live 4 (04 ou 06/11). Template `pb_2026_11_rec_ponte`.',
      '- Público das ligações.']
open(os.path.join(raiz, 'planos', 'regua-completa.md'), 'w').write('\n'.join(L) + '\n')
from collections import Counter
print(len(pecas), 'peças', dict(Counter(p['fase'] for p in pecas)), dict(Counter(p['canal'] for p in pecas)))
