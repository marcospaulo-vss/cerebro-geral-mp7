"""Régua completa da mensageria do Seminário Patrimônio Brasil, de 05/11 (contagem) a 15/11 (fechamento): uma copy por arquivo,
por fase e canal (API, e-mail, grupo, ligação), e o manifesto que alimenta a planilha de mensageria e a pasta do Drive.
Padrão de 05/11 (Marcos Paulo + método do Érico): comunicação do time para o lead; toda peça tem emoção e termina em uma ação:
antes da live "ative o lembrete", ao vivo "entre agora ao vivo", fora do grupo "entre agora no grupo", carrinho "garanta".
Temas e pontes de cada dia: planilha de roteiro (aba Resumo e abas CPL 1 a 3) e gp-operacoes concepcao.md, seções 3, 13 e 14.
Uso: python3 -I gera-regua-completa.py <pasta-do-projeto> <manifesto.json>"""
import json, os, re, shutil, sys
raiz, saida_manifesto = sys.argv[1:]
G_MQL, G_GERAL = 'https://sndflw.com/i/patrimonio-brasil', 'https://sndflw.com/i/leLpKuo5JJnax63biG07'
SAIR = '*Para parar de receber, aperte Sair*'
ASS = 'Time Patrimônio Brasil'
CHECKOUT = '[LINK_CHECKOUT]'
TIME_WA = 'https://wa.me/5521979674276'
TODOS = 'inscritos (listas 667, 668 e 669), sem quem já comprou'
OFERTA = ('Os 10 primeiros são atendidos pessoalmente pelos donos dos escritórios. Os 50 primeiros recebem [BÔNUS DOS 50 PRIMEIROS: '
          'redação a validar]. E a garantia é de devolução integral.')
COND = '[condição de 12 a 15/11 a definir: a de 11/11 vale só no dia]'
CH05 = 'Anunciar replay derruba o ao vivo (seminários anteriores: 9,64% para 2,39%). Pendência CH-05: o Arthur decide se o replay é anunciado à base toda.'
RESERVA = 'Se a Meta classificar como Marketing: tirar o parágrafo do meio e reenviar, mantendo a ação no final.'
TRANSM_LISTA = ['Transmissão 1 · seg 09/11 · Será que a sua família precisa de estruturação patrimonial?',
         'Transmissão 2 · ter 10/11 · Como evitar o inventário e proteger o seu patrimônio?',
         'Transmissão 3 · qua 11/11 · A ferramenta que protege o seu patrimônio de vez']
pecas = []

def q(txt):  # citação em bloco (como o lead recebe)
    return '\n'.join('>' + (' ' + l if l else '') for l in txt.strip().split('\n'))

def api(texto, botoes):
    return q(texto + '\n\n' + SAIR + '\n\n' + botoes) + '\n\n' + RESERVA

def email(assunto, pre, txt):
    txt = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'**\1**', txt)  # e-mail usa negrito, não o asterisco do WhatsApp
    return f'**Assunto:** {assunto}\n**Pré-cabeçalho:** {pre}\n\n' + q(txt + f'\n\n{ASS}')

def grava(pasta, fase, data, dia, hora, canal, cod, peca, publico, ideia, botao, arte, corpo, template=''):
    status = 'revisão'  # Marcos Paulo, 05/11: tudo em revisão
    sub = os.path.join(raiz, 'cpl', pasta, canal.lower().replace('-', '').replace('ç', 'c').replace('ã', 'a'))
    os.makedirs(sub, exist_ok=True)
    caminho = os.path.join(sub, cod.lower() + '.md')
    titulo = f'{cod} · {hora} · {peca}'
    texto = (f'---\ntipo: copy\ncanal: {canal}\nfase: {fase}\ncodigo: {cod}\natualizado: 2026-11-05\nstatus: {status}\n---\n\n# {titulo}\n\n'
             f'| | |\n|---|---|\n| Dia | {dia} · {fase} |\n| Hora | {hora} |\n| Canal | {canal} |\n' + (f'| Template | `{template}` |\n' if template else '') +
             f'| Público | {publico} |\n| Por que a pessoa age | {ideia} |\n| Botão / link | {botao} |\n| Arte | {arte} |\n| Status | {status} |\n\n' + corpo.strip() + '\n')
    open(caminho, 'w').write(texto)
    pecas.append(dict(fase=fase, data=data, hora=hora, canal=canal, codigo=cod, peca=peca, publico=publico, ideia=ideia, template=template,
                      botao=botao, arte=arte, status=status, arquivo=os.path.relpath(caminho, raiz), titulo=titulo))

for antigo in ('cpl-1', 'cpl-2', 'cpl-3', 'contagem', 'replay', 'treplay', 'carrinho', 'fechamento'):
    shutil.rmtree(os.path.join(raiz, 'cpl', antigo), ignore_errors=True)

# ---------------- Contagem (05 a 08/11) ----------------
L1 = '[LINK_CPL1]'
FORA = ('Sua inscrição está confirmada, mas os avisos e o link de cada transmissão saem pelo grupo oficial no WhatsApp, e você ainda não entrou.\n\n'
        'A gente não quer que você chegue até aqui e fique de fora justamente das noites que falam da sua família.\n\n*Entre agora no grupo* pelo botão abaixo ou pelo link:\n')
CTD = {4: ('05/11', 'quinta, 05/11', '0511', '{{1}}, faltam 4 dias para o Seminário Patrimônio Brasil: 09, 10 e 11/11, sempre às 19h30 (horário de Brasília).'),
       3: ('06/11', 'sexta, 06/11', '0611', '{{1}}, faltam 3 dias para o Seminário Patrimônio Brasil: 09, 10 e 11/11, sempre às 19h30 (horário de Brasília).'),
       2: ('07/11', 'sábado, 07/11', '0711', '{{1}}, faltam 2 dias para o Seminário Patrimônio Brasil: 09, 10 e 11/11, sempre às 19h30 (horário de Brasília).'),
       1: ('08/11', 'domingo, 08/11', '0811', '{{1}}, é amanhã: segunda, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil.')}
CTG = {3: 'Faltam 3 dias para a primeira noite do Seminário Patrimônio Brasil. Tudo o que você construiu vai ser de alguém um dia. A pergunta é como isso vai chegar até essa pessoa.',
       2: 'Faltam 2 dias para o Seminário Patrimônio Brasil. Chegar perto dessa conversa já é um cuidado com quem você ama, porque muita família só fala de patrimônio quando já não dá mais tempo de escolher.',
       1: 'Amanhã, às 19h30, começa o Seminário Patrimônio Brasil. Três noites para olhar para o futuro da sua família com calma, enquanto você ainda pode decidir como ele vai ser.'}
for n, (data, dia, c, abre) in CTD.items():
    nome = f'Faltam {n} dias' if n > 1 else 'Falta 1 dia'
    if n != 4:
        grava('contagem', 'CONTAGEM', data, dia, 'a definir', 'API', f'CT-F{n}-G', f'{nome} · no grupo', 'no grupo (VIP e GERAL)', 'cuidar da família enquanto há tempo de escolher; não esquecer na hora', L1, f'`pb_cont_{n}_ig.jpg`',
              api('Lembrete da sua inscrição: ' + abre + '\n\n' + CTG[n].split('. ', 1)[1] + '\n\n*Ative agora o lembrete* pelo botão abaixo, para não esquecer na hora.', '[Ativar o lembrete] [Sair]'), f'pb_2026_11_ct_f{n}_grupo')
    for p, pn in (('vip', 'VIP'), ('geral', 'GERAL')):
        link = f'https://o.patrimoniobrasil.com.br/grupo-{p}-{c}'
        tp = f'pb_2026_11_rec_f4_{p}' if n == 4 else f'pb_2026_11_ct_f{n}_{p}'
        grava('contagem', 'CONTAGEM', data, dia, 'a definir', 'API', f'CT-F{n}-{p.upper()}', f'{nome} → grupo {pn}' + (' · recuperação' if n == 4 else ''), f'fora do grupo {pn}', 'não ficar de fora das noites que falam da sua família', link, f'`pb_cont_{n}_ig.jpg`',
              api(abre + '\n\n' + FORA + link, '[Entrar no grupo agora] [Sair]'), tp)
    if n != 4:
        grava('contagem', 'CONTAGEM', data, dia, '11h', 'Grupo', f'CT-GRUPO-F{n}', nome, 'todos os grupos', 'cuidar da família enquanto há tempo de escolher', L1, f'`pb_cont_{n}_ig.jpg`',
              q(f'*{nome.upper()}* ⏳\n\n{CTG[n]}\n\n📅 9, 10 e 11/11, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\n👉 *Ative agora o lembrete:* {L1}'))

# ---------------- CPLs 1, 2 e 3 ----------------
CPLS = [
 dict(n=1, data='09/11', dia='segunda, 09/11', ord='primeira transmissão', ORD='Transmissão 1', link='[LINK_CPL1]', prox='[LINK_CPL2]',
      tema='Será que a sua família precisa de estruturação patrimonial?',
      por='ver o que o inventário tira de quem fica enquanto ainda há tempo de agir',
      a_hoje='Hoje você vai ver, em casos reais, o que o inventário tira de uma família quando ninguém se preparou. Vale reservar esta noite por quem você ama.',
      a_tarde='A conversa de hoje é sobre o que quase nenhuma família calcula: o que se perde em dinheiro, em tempo e em briga quando o inventário chega.',
      a_1h='Daqui a 1 hora, você pode descobrir com calma o que muitas famílias só descobrem no pior momento.',
      a_vivo='Começou. O que você vai ouvir agora é o que muita família gostaria de ter ouvido antes.',
      a_and='Ainda vem o caso de uma família, contado do começo ao fim. Pode ser a história que faltava para você olhar para a sua.',
      g_hoje='Toda família acha que ainda tem tempo para falar de patrimônio. Até o dia em que precisa resolver tudo de uma vez, no meio da dor.\n\nHoje a gente mostra, com casos reais, o que o inventário tira de quem fica: em dinheiro, em tempo e em briga.\n\nSe alguém precisa olhar para isso na sua família, que seja você, e que seja agora.',
      g_video='A gente separou este vídeo para você ver antes da transmissão de hoje 🎥\n\nO que uma vida inteira construiu pode ir se perdendo em silêncio, sem que ninguém perceba.',
      g_prep='Essa conversa não é só sua. É de quem vai ficar. ❤️',
      g_1h='Se algo acontecesse amanhã, a sua família saberia o que fazer?\n\nMuitas só encontram essa resposta no pior momento. Hoje, às 19h30, você pode encontrá-la com tempo de agir.',
      g_sala='Pegue um lugar tranquilo e, se puder, chame quem decide junto com você. É sobre a sua família que a gente vai falar hoje.',
      g_vivo='Tudo o que a gente vai mostrar agora é para a sua família nunca precisar aprender isso do jeito mais difícil.',
      g_and='Ainda vem o caso de uma família, contado do começo ao fim: como estava, o que perdeu e o que poderia ter sido diferente.',
      g_pos='Obrigado por ter ficado com a gente hoje 🙏\n\nSabemos que não é uma conversa fácil. Olhar para isso já é um ato de cuidado com a sua família.\n\nAmanhã vem a parte boa: como evitar o inventário e proteger o patrimônio, com os pais no controle do que construíram. E, ao vivo, você descobre o número da sua família na calculadora O Número.',
      e_assunto='Hoje, 19h30: se fosse amanhã, a sua família saberia o que fazer?', e_pre='Começa hoje o Seminário Patrimônio Brasil, ao vivo.',
      e_corpo='Pense em tudo o que você construiu até aqui. Agora pense em quem vai ter que cuidar disso um dia, talvez no momento mais difícil da vida dessa pessoa.\n\nÉ nesse momento que muitas famílias descobrem o inventário: as contas, a espera e as conversas que nunca aconteceram. E muitas só percebem depois o que poderia ter sido diferente.\n\nHoje, às 19h30 (horário de Brasília), o nosso time abre o Seminário Patrimônio Brasil com a pergunta *Será que a sua família precisa de estruturação patrimonial?* Com casos reais, sem juridiquês.\n\nVocê ainda está a tempo de saber antes.',
      e_vivo='Começou. A primeira transmissão do Seminário Patrimônio Brasil está no ar.\n\nA gente está mostrando agora o que quase nenhuma família calcula: o que o inventário tira de quem fica. Daqui a pouco, o caso de uma família, contado do começo ao fim.\n\nA melhor hora para ouvir isso é agora, enquanto é só uma conversa.'),
 dict(n=2, data='10/11', dia='terça, 10/11', ord='segunda transmissão', ORD='Transmissão 2', link='[LINK_CPL2]', prox='[LINK_CPL3]',
      tema='Como evitar o inventário e proteger o seu patrimônio?',
      por='sentir o alívio de ver que existe caminho, sem perder o controle do que construiu',
      a_hoje='Ontem veio o problema. Hoje vem o alívio: como proteger o patrimônio da família mantendo os pais no controle do que construíram.',
      a_tarde='Você trabalhou uma vida para construir o que tem. Hoje você vê como evitar o inventário sem abrir mão do controle, e a calculadora O Número é liberada ao vivo.',
      a_1h='Daqui a 1 hora, você vê o caminho e, durante a transmissão, descobre o número da sua família na calculadora O Número.',
      a_vivo='Começou. Hoje é o dia de sair da preocupação e ver o caminho.',
      a_and='Daqui a pouco a calculadora O Número é liberada, e você descobre o número da sua família. Deixe o celular por perto.',
      g_hoje='Ontem foi difícil de ouvir, a gente sabe. Hoje é o dia do alívio.\n\nVocê vai ver como organizar o patrimônio para a família não passar pelo inventário, sem que os pais percam o controle do que construíram.\n\nE, no meio da transmissão, a calculadora O Número é liberada: você descobre o número da sua família.',
      g_video='Antes da transmissão de hoje, veja este vídeo que a gente separou para você 🎥\n\nProteger a família não precisa significar abrir mão do que você construiu. É disso que a gente fala hoje.',
      g_prep='Hoje tem o número da sua família, ao vivo. É bom estar com quem decide junto com você nessa hora. ❤️',
      g_1h='Você construiu tudo isso para dar segurança a quem ama.\n\nDaqui a 1 hora, a gente mostra como fazer essa segurança chegar até eles, com você no controle.',
      g_sala='Deixe o celular por perto: hoje você vai usar a calculadora O Número durante a transmissão. E, se puder, assista com quem decide junto com você.',
      g_vivo='É agora que a preocupação de ontem começa a virar caminho.',
      g_and='Daqui a pouco a calculadora O Número é liberada. É o momento em que essa conversa deixa de ser sobre "as famílias" e passa a ser sobre a sua.',
      g_pos='Obrigado por ter ficado com a gente hoje 🙏\n\nAgora você já viu o problema e o caminho. Falta entender como isso fica de pé, na prática, numa família como a sua.\n\nAmanhã, às 19h30, é a terceira e última transmissão: o sistema, passo a passo. No fim, a gente faz um convite, com uma condição que vale só no dia 11. Se puder, assista com quem decide junto com você.',
      e_assunto='Hoje, 19h30: como proteger a sua família sem perder o controle', e_pre='Depois do problema, o caminho. E o número da sua família, ao vivo.',
      e_corpo='Ontem a conversa foi difícil, e a gente sabe disso. Poucas famílias param para pensar no que enfrentariam.\n\nHoje é o outro lado dessa história.\n\nÀs 19h30 (horário de Brasília), o nosso time mostra *como evitar o inventário e proteger o seu patrimônio*, sem que você perca o controle do que levou uma vida para construir.\n\nE, durante a transmissão, a calculadora O Número é liberada: você descobre, ao vivo, o número da sua família.\n\nDepois de hoje, essa preocupação pode começar a ter um caminho.',
      e_vivo='Começou. A segunda transmissão do Seminário Patrimônio Brasil está no ar.\n\nA gente está mostrando agora o caminho para proteger a família com você no controle. Daqui a pouco, a calculadora O Número é liberada, e aí a conversa passa a ser sobre a sua família.\n\nDeixe o celular por perto e venha.'),
 dict(n=3, data='11/11', dia='quarta, 11/11', ord='terceira transmissão', ORD='Transmissão 3', link='[LINK_CPL3]', prox=CHECKOUT,
      tema='A ferramenta que protege o seu patrimônio de vez',
      por='transformar a preocupação em decisão: ver o sistema e o próximo passo para a sua família',
      a_hoje='Hoje tudo se junta: o sistema que coloca de pé, numa família como a sua, tudo o que você viu nestas noites.',
      a_tarde='Você chegou até aqui porque se importa com o futuro da sua família. Hoje você vê, passo a passo, como essa proteção é feita de verdade.',
      a_1h='Daqui a 1 hora é a última transmissão. É a noite que junta tudo o que você viu e mostra como colocar isso de pé.',
      a_vivo='Começou a última transmissão. É aqui que tudo o que você viu nestas noites vira um passo a passo.',
      a_and='Daqui a pouco o nosso time apresenta o próximo passo para quem quiser aplicar isso na própria família.',
      g_hoje='Duas noites atrás, a pergunta era se a sua família precisava disso. Ontem, você viu que existe caminho.\n\nHoje é a noite de transformar preocupação em decisão: o sistema, passo a passo, numa família como a sua.\n\nE no fim a gente faz o convite para quem quiser aplicar, com uma condição que vale só hoje, 11/11.',
      g_video='Separamos este vídeo para você ver antes da última transmissão 🎥\n\nTudo o que você viu até aqui leva a uma pergunta: o que você vai fazer com isso pela sua família?',
      g_prep='Hoje pode ser a noite de uma decisão importante para a sua família. Decisões assim ficam mais leves quando são tomadas a dois. ❤️',
      g_1h='Muita família passa a vida adiando essa decisão, até o dia em que não pode mais escolher.\n\nVocê chegou até a última noite. Falta 1 hora para ver como fazer diferente.',
      g_sala='É a última noite. Chame quem decide junto com você e assistam do começo: é hoje que tudo se junta.',
      g_vivo='É a última transmissão, e a noite em que tudo o que você viu vira um passo a passo para a sua família.',
      g_and='Daqui a pouco o nosso time apresenta o próximo passo para quem quiser aplicar isso na própria família. Vale estar lá para decidir sabendo de tudo.',
      e_assunto='Hoje, 19h30: a noite de decidir pela sua família', e_pre='Última transmissão do Seminário Patrimônio Brasil, ao vivo.',
      e_corpo='Você não chegou até aqui por acaso. Vem acompanhando estas noites porque se importa com o que vai acontecer com a sua família.\n\nHoje, às 19h30 (horário de Brasília), é a última transmissão: *A ferramenta que protege o seu patrimônio de vez*. O sistema, passo a passo, numa família como a sua.\n\nNo fim, a gente faz um convite para quem quiser aplicar, com uma condição que vale só hoje, 11/11.\n\nSe puder, assista com quem decide junto com você. Essa decisão fica mais leve a dois.',
      e_vivo='Começou. A última transmissão do Seminário Patrimônio Brasil está no ar.\n\nÉ a noite em que tudo o que você viu vira um passo a passo. Daqui a pouco, o nosso time apresenta o próximo passo para quem quiser aplicar isso na própria família.\n\nVocê acompanhou até aqui. Venha ver como termina.'),
]
for c in CPLS:
    n, L, pasta, fase = c['n'], c['link'], f"cpl-{c['n']}", f"CPL {c['n']}"
    arte = lambda m: f'`pb_cpl{n}_{m}_esp.jpg` [a gerar]'
    G = lambda *a, **k: grava(pasta, fase, c['data'], c['dia'], *a, **k)
    tpl = lambda m: f'pb_2026_11_cpl{n}_{m}'
    LEMB, VIVO = '*Ative agora o lembrete* pelo botão abaixo.', '*Entre agora ao vivo* pelo botão abaixo.'
    data_txt = f"hoje, {c['dia']}, às 19h30 (horário de Brasília), é a {c['ord']} do Seminário Patrimônio Brasil"
    # API (Infobip 2976, Utilidade): emoção contida no meio, ação no final, nunca oferta
    G('08h30', 'API', f'CPL{n}-API-01', 'é hoje · ative o lembrete', 'no grupo (VIP e GERAL)', c['por'], L, arte('hoje'),
      api(f"Lembrete da sua inscrição: {{{{1}}}}, {data_txt}.\n\n{c['a_hoje']}\n\n{LEMB}", '[Ativar o lembrete] [Sair]'), tpl('hoje'))
    G('08h30', 'API', f'CPL{n}-API-01G', 'é hoje · entre no grupo', 'fora do grupo · VIP → grupo VIP · GERAL → grupo GERAL', 'o link de hoje sai pelo grupo; não ficar de fora', f'{G_MQL} · {G_GERAL}', arte('hoje'),
      api(f"Lembrete da sua inscrição: {{{{1}}}}, {data_txt}.\n\nO link e os avisos saem pelo grupo oficial no WhatsApp, e a gente não quer que você fique de fora justamente da noite que fala da sua família.\n\n*Entre agora no grupo* pelo botão abaixo.", '[Entrar no grupo agora] [Sair]') +
      '\n\nA partir das 14h, quem está fora do grupo também recebe o link da transmissão: no dia, o objetivo é a pessoa assistir.', tpl('grupo'))
    G('14h', 'API', f'CPL{n}-API-02', 'o que vamos tratar hoje · ative o lembrete', 'toda a base', c['por'], L, arte('tema'),
      api(f"Lembrete da sua inscrição: {{{{1}}}}, hoje, às 19h30 (horário de Brasília), tem transmissão do Seminário Patrimônio Brasil.\n\n{c['a_tarde']}\n\n{LEMB}", '[Ativar o lembrete] [Sair]'), tpl('tema'))
    G('18h30', 'API', f'CPL{n}-API-03', 'falta 1 hora · ative o lembrete', 'toda a base', c['por'], L, arte('1hora'),
      api(f"Lembrete da sua inscrição: {{{{1}}}}, falta 1 hora para a {c['ord']} do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília).\n\n{c['a_1h']}\n\n*Ative agora o lembrete* pelo botão abaixo, para entrar assim que começar.", '[Ativar o lembrete] [Sair]'), tpl('1hora'))
    G('19h30', 'API', f'CPL{n}-API-04', 'começou · entre agora ao vivo', 'toda a base', 'começou, e é sobre a sua família', L, arte('aovivo'),
      api(f"Atualização da sua inscrição: {{{{1}}}}, a {c['ord']} do Seminário Patrimônio Brasil começou agora.\n\n{c['a_vivo']}\n\n{VIVO}", '[Entrar ao vivo agora] [Sair]') + '\n\nHorário: o roteiro tem a sala aberta às 19h (sessão extra) e o ao vivo do grupo às 19h58 nos seminários anteriores. Proposta: 19h30. [confirmar com o Arthur]', tpl('aovivo'))
    G('20h15', 'API', f'CPL{n}-API-05', 'em andamento · ainda dá tempo', 'toda a base', c['a_and'], L, arte('andamento'),
      api(f"Atualização da sua inscrição: {{{{1}}}}, a transmissão de hoje do Seminário Patrimônio Brasil continua no ar.\n\n{c['a_and']}\n\n*Entre agora ao vivo* pelo botão abaixo: ainda dá tempo.", '[Entrar ao vivo agora] [Sair]'), tpl('andamento'))

    # E-mail (AC): só inscritos, texto inteiro, um botão
    G('08h', 'E-mail', f'CPL{n}-EMAIL-01', 'é hoje · ative o lembrete', TODOS, c['por'], L, arte('hoje'), email(
      c['e_assunto'], c['e_pre'], f"%FIRSTNAME%,\n\n{c['e_corpo']}\n\n*Ative agora o lembrete*, para estar com a gente às 19h30:\n\n**[Ativar o lembrete agora]**"))
    G('19h30', 'E-mail', f'CPL{n}-EMAIL-02', 'começou · entre agora ao vivo', TODOS, 'começou, e é sobre a sua família', L, arte('aovivo'), email(
      f'%FIRSTNAME%, começou: a {c["ord"]} está ao vivo', c['tema'], f"%FIRSTNAME%,\n\n{c['e_vivo']}\n\n**[Entrar ao vivo agora]**\n\nSe o botão não abrir, copie este link: {L}"))
    if n == 3:
        G('20h40', 'E-mail', 'CPL3-EMAIL-03', 'Sessão de Viabilidade aberta · garanta a sua', TODOS, 'decidir agora, com a condição de hoje', CHECKOUT, arte('carrinho'), email(
          'A Sessão de Viabilidade da sua família está aberta', 'A condição de hoje vale só em 11/11.',
          f'%FIRSTNAME%,\n\nVocê acompanhou estas noites e agora sabe o que muita família só descobre tarde demais. O que falta é saber como isso se aplica à sua.\n\nÉ para isso que existe a **Sessão de Viabilidade**: um dos escritórios do Patrimônio Brasil olha o patrimônio da sua família e mostra, com clareza, se a estruturação faz sentido no seu caso e como fazer.\n\n**Só hoje, 11/11:** [VALOR_SV_11_11, pagamento e hora do fim a definir: pendência 12].\n\n{OFERTA}\n\nDê esse passo pela sua família enquanto a decisão ainda é sua.\n\n**[Garantir a minha Sessão de Viabilidade agora]**') +
          '\n\nPeça de oferta: só e-mail e grupo. Por API, a Meta classificaria como Marketing.')

    # Grupo (SendFlow, o Marcos Paulo posta)
    G('07h', 'Grupo', f'CPL{n}-GRUPO-00', 'nome e descrição do grupo', 'todos os grupos VIP e GERAL', 'a programação dos 3 dias, com o de hoje em destaque', L, '—',
      f'**Nome do grupo:** PB · TRANSMISSÃO {n} HOJE 19H30 [confirmar padrão de nome com o Victor Hugo]\n\n**Descrição:**\n\n' + q(
      f"🔴 *SEMINÁRIO PATRIMÔNIO BRASIL · TRANSMISSÃO {n} HOJE, {c['data']}, ÀS 19H30 (BRASÍLIA)*\n\n*Tema de hoje:* {c['tema']}\n\n" + '\n'.join(f'• {a}' for a in TRANSM_LISTA) +
      f"\n\nDesconfie de links com desconto: os números oficiais são os deste grupo.\n\n👉 *Ative agora o lembrete:* {L}"))
    G('09h', 'Grupo', f'CPL{n}-GRUPO-01', 'é hoje · ative o lembrete', 'todos os grupos', c['por'], L, arte('hoje'), q(
      f"*É HOJE* 🔴\n\n{c['dia'].capitalize()}, às *19h30* (Brasília), é a *{c['ORD']}* do Seminário Patrimônio Brasil.\n\n{c['g_hoje']}\n\n👉 *Ative agora o lembrete:* {L}"))
    G('14h', 'Grupo', f'CPL{n}-GRUPO-02', 'vídeo do dia · ative o lembrete', 'todos os grupos', c['por'], L, '[VÍDEO DO DIA a receber]', q(
      f"{c['g_video']}\n\n*Hoje, 19h30 (Brasília):* {c['tema']}\n\n👉 *Assista e ative agora o lembrete:* {L}"))
    G('17h', 'Grupo', f'CPL{n}-GRUPO-03', 'chame quem decide junto', 'todos os grupos', 'essa decisão é da família, não só sua', L, '—', q(
      f"Faltam 2h30 para a *{c['ORD']}* ⏰\n\n{c['g_prep']}\n\nMarido, esposa, filhos: quem decide junto com você precisa ouvir isso também." + ('\n\nDeixe o celular por perto: a calculadora O Número é liberada durante a transmissão.' if n == 2 else '') + f"\n\n👉 *Mande agora este link para essa pessoa:* {L}"))
    G('18h30', 'Grupo', f'CPL{n}-GRUPO-04', 'falta 1 hora · ative o lembrete', 'todos os grupos', c['por'], L, arte('1hora'), q(
      f"*Falta 1 hora* ⏳\n\n{c['g_1h']}\n\n👉 *Ative agora o lembrete:* {L}"))
    G('19h', 'Grupo', f'CPL{n}-GRUPO-04B', 'a sala está aberta · entre agora', 'todos os grupos', 'chegar antes e assistir do começo', L, '—', q(
      f"A sala da *{c['ORD']}* já está aberta 🚪\n\n{c['g_sala']}\n\n[Se houver sessão extra: das 19h às 19h30, {{o que acontece na sessão extra: pendência 13}}.]\n\n👉 *Entre agora:* {L}"))
    G('19h30', 'Grupo', f'CPL{n}-GRUPO-05', 'estamos ao vivo · entre agora', 'todos os grupos', 'começou, e é sobre a sua família', L, arte('aovivo'), q(
      f"🔴 *ESTAMOS AO VIVO*\n\n{c['g_vivo']}\n\n👉 *Entre agora ao vivo:* {L}"))
    G('20h15', 'Grupo', f'CPL{n}-GRUPO-05B', 'ainda dá tempo · entre agora', 'todos os grupos', c['g_and'], L, '—', q(
      f"Ainda dá tempo ⏱️\n\n{c['g_and']}\n\n👉 *Entre agora ao vivo:* {L}"))
    if n < 3:
        G('21h45', 'Grupo', f'CPL{n}-GRUPO-06', 'depois da transmissão · ative o lembrete de amanhã', 'todos os grupos', 'antecipar o que vem amanhã', c['prox'], '—', q(
          f"{c['g_pos']}\n\n👉 *Ative agora o lembrete de amanhã:* {c['prox']}"))
    else:
        G('20h40', 'Grupo', 'CPL3-GRUPO-06', 'Sessão de Viabilidade aberta · garanta a sua', 'todos os grupos', 'decidir agora, com a condição de hoje', CHECKOUT, arte('carrinho'), q(
          f"*A Sessão de Viabilidade está aberta* 🔓\n\nVocê acompanhou até aqui porque se importa. Agora a gente olha para a sua família: um dos escritórios mostra, com clareza, se faz sentido no seu caso e como fazer.\n\nA condição de hoje vale só em 11/11, até [HORA DO FIM].\n\n✅ os 10 primeiros são atendidos pessoalmente pelos donos dos escritórios\n✅ os 50 primeiros recebem [BÔNUS DOS 50 PRIMEIROS: redação a validar]\n✅ garantia de devolução integral\n\n👉 *Garanta agora a sua Sessão de Viabilidade:* {CHECKOUT}"))
        G('[hora do fim − 1h]', 'Grupo', 'CPL3-GRUPO-07', 'falta 1 hora para acabar a condição', 'todos os grupos', 'escassez real: hora do fim e vagas reais', CHECKOUT, '—', q(
          f"Falta 1 hora para acabar a condição de hoje ⏳\n\nEssa decisão parece pequena perto do que ela protege.\n\n[Vagas reais: X dos 10 primeiros e Y dos 50 primeiros já preenchidas.]\n\n👉 *Garanta agora a sua Sessão de Viabilidade:* {CHECKOUT}"))
    hora_lig = '18h10' if n == 1 else '19h'
    G(hora_lig, 'Ligação', f'CPL{n}-LIG-01', 'ligação · lembrete da transmissão', '[público a definir: no grupo ou fora do grupo]', 'lembrar por que vale estar lá hoje', L, '—',
      "**Roteiro curto** (ligação gravada ou time):\n\n" + q(f"Oi, aqui é o time do Patrimônio Brasil. Hoje, às 19h30, tem a {c['ord']}: {c['tema'].rstrip('?')}. É uma conversa sobre o futuro da sua família, e a gente quer muito você lá. O link está no seu WhatsApp: entre assim que desligar. Até daqui a pouco."))

# ---------------- Replay (12/11) ----------------
R = lambda *a, **k: grava('replay', 'REPLAY', '12/11', 'quinta, 12/11', *a, **k)
LR = '[LINK_REPLAY]'
R('09h', 'Grupo', 'REP-GRUPO-00', 'nome e descrição: Sessão de Viabilidade aberta', 'todos os grupos', 'o grupo passa a ser o canal da Sessão de Viabilidade', CHECKOUT, '—',
  '**Nome do grupo:** PB · SESSÃO DE VIABILIDADE ABERTA [confirmar com o Victor Hugo]\n\n**Descrição:**\n\n' + q(f'🔓 *SESSÃO DE VIABILIDADE ABERTA*\n\nUm dos escritórios do Patrimônio Brasil olha o patrimônio da sua família e mostra se a estruturação faz sentido no seu caso.\n\n{COND}\n\n👉 *Garanta agora a sua:* {CHECKOUT}'))
R('13h', 'Grupo', 'REP-GRUPO-01', 'material: como conversar com quem decide', 'todos os grupos', 'objeção nº 1: "preciso falar com o marido ou a esposa"', 'material [PDF a definir]', '[PDF a receber]', q(
  f'"Preciso conversar com o meu marido, com a minha esposa, antes de decidir." 💬\n\nÉ natural pensar assim, e faz todo sentido. Essa decisão é da família.\n\nPor isso preparamos um material curto para ajudar nessa conversa, que muita gente adia por não saber como começar: [PDF]\n\n👉 *Baixe agora e converse hoje com quem decide junto com você.*'))
R('18h30', 'Grupo', 'REP-GRUPO-02', 'falta 1 hora · ative o lembrete', 'todos os grupos', 'rever com a família antes de decidir', LR, '—', q(
  f'Falta 1 hora ⏳\n\nHoje, às 19h30, a gente reapresenta a *Transmissão 3*: *A ferramenta que protege o seu patrimônio de vez*.\n\nSe a vida não deixou você assistir ontem, ou se quem decide com você não viu, esta é a chance de ver juntos.\n\n👉 *Ative agora o lembrete:* {LR}') + f'\n\n{CH05}')
R('19h30', 'Grupo', 'REP-GRUPO-03', 'no ar · assista agora', 'todos os grupos', 'ver juntos o que faltou', LR, '—', q(
  f'🔴 *Está no ar a reapresentação da Transmissão 3.*\n\nPegue quem decide junto com você e assistam. Ver isso a dois hoje pode evitar uma conversa muito mais difícil no futuro.\n\n👉 *Entre agora:* {LR}') + f'\n\n{CH05}')
R('20h40', 'Grupo', 'REP-GRUPO-04', 'link da Sessão de Viabilidade · garanta a sua', 'todos os grupos', 'decidir logo depois de ver o convite', CHECKOUT, '—', q(
  f'Se você acabou de ver o convite, não deixe esse sentimento passar. 🔓\n\nMuita decisão importante fica para depois e acaba nunca acontecendo.\n\n{COND}\n\n👉 *Garanta agora a sua Sessão de Viabilidade:* {CHECKOUT}'))
R('18h30', 'API', 'REP-API-01', 'falta 1 hora · ative o lembrete', 'toda a base, sem quem já comprou [só se o CH-05 liberar]', 'rever com a família antes de decidir', LR, '—',
  api('Lembrete da sua inscrição: {{1}}, falta 1 hora para a reapresentação da terceira transmissão do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília).\n\nSe você não conseguiu assistir, ou se quem decide com você não viu, vocês podem ver juntos hoje.\n\n*Ative agora o lembrete* pelo botão abaixo.', '[Ativar o lembrete] [Sair]') + '\n\n' + CH05, 'pb_2026_11_rep_1hora')
R('19h30', 'API', 'REP-API-02', 'no ar · assista agora', 'toda a base, sem quem já comprou [só se o CH-05 liberar]', 'ver juntos o que faltou', LR, '—',
  api('Atualização da sua inscrição: {{1}}, a reapresentação da terceira transmissão do Seminário Patrimônio Brasil começou agora.\n\nÉ um bom momento para assistir com quem decide junto com você.\n\n*Entre agora* pelo botão abaixo.', '[Entrar agora] [Sair]') + '\n\n' + CH05, 'pb_2026_11_rep_noar')
R('18h', 'E-mail', 'REP-EMAIL-01', 'reapresentação hoje · ative o lembrete', TODOS, 'ver com quem decide junto antes de decidir', LR, '—', email(
  'Se a sua família ainda não viu, hoje vocês podem ver juntos', 'Reapresentação da Transmissão 3, hoje, às 19h30.',
  '%FIRSTNAME%,\n\nDepois de uma noite como a de ontem, é comum pensar: "a minha família precisa ver isso".\n\nHoje, às 19h30 (horário de Brasília), a gente reapresenta a terceira transmissão: *A ferramenta que protege o seu patrimônio de vez*. É o sistema, passo a passo, e o convite para quem quiser aplicar.\n\nSe a vida não deixou você assistir, ou se quem decide com você não viu, esta é a hora de sentar junto.\n\n*Ative agora o lembrete:*\n\n**[Ativar o lembrete agora]**') + f'\n\n{CH05}')
R('19h', 'Ligação', 'REP-LIG-01', 'ligação · estamos quase na hora', '[público a definir: no grupo ou fora do grupo]', 'ver com a família', LR, '—',
  '**Roteiro curto** (ligação gravada ou time):\n\n' + q('Oi, aqui é o time do Patrimônio Brasil. Hoje, às 19h30, a gente reapresenta a terceira transmissão, A ferramenta que protege o seu patrimônio de vez. Se puder, assista com quem decide junto com você. O link está no seu WhatsApp: entre assim que desligar. Até daqui a pouco.'))

# ---------------- Treplay (13/11) ----------------
T = lambda *a, **k: grava('treplay', 'TREPLAY', '13/11', 'sexta, 13/11', *a, **k)
LT = '[LINK_TREPLAY]'
T('09h', 'Grupo', 'TRE-GRUPO-01', 'hoje: estudo de caso · ative o lembrete', 'todos os grupos', 'ver uma família real do começo ao fim', LT, '—', q(
  f'Hoje, às 19h30, é o último encontro do Seminário Patrimônio Brasil 📂\n\nÉ uma coisa ouvir a teoria. É outra ver uma família de verdade: como estava, o que foi feito e como ficou. [caso a confirmar, com autorização]\n\nTalvez você reconheça a sua nessa história.\n\n👉 *Ative agora o lembrete:* {LT}'))
T('18h30', 'Grupo', 'TRE-GRUPO-02', 'falta 1 hora · ative o lembrete', 'todos os grupos', 'última chance de ver o caso ao vivo', LT, '—', q(
  f'Falta 1 hora para o último encontro ⏳\n\nSe você ainda está em dúvida, é este o encontro que pode ajudar: uma família, do começo ao fim.\n\n👉 *Ative agora o lembrete:* {LT}'))
T('19h30', 'Grupo', 'TRE-GRUPO-03', 'estamos ao vivo · entre agora', 'todos os grupos', 'ver o caso ao vivo', LT, '—', q(
  f'🔴 *ESTAMOS AO VIVO*\n\nComeçou o último encontro: a história de uma família, contada do começo ao fim.\n\n👉 *Entre agora ao vivo:* {LT}'))
T('21h', 'Grupo', 'TRE-GRUPO-04', 'as dúvidas de hoje · garanta a sua', 'todos os grupos', 'tirar a dúvida que ainda segura a decisão', CHECKOUT, '—', q(
  f'As 3 perguntas que mais apareceram hoje 💬\n\nSe alguma delas é a sua, você não está sozinho. Dúvida é sinal de quem leva a sério a própria família.\n\n1. [pergunta real 1 + resposta]\n2. [pergunta real 2 + resposta]\n3. [pergunta real 3 + resposta]\n\n{COND}\n\n👉 *Garanta agora a sua Sessão de Viabilidade:* {CHECKOUT}'))
T('09h', 'E-mail', 'TRE-EMAIL-01', 'hoje: estudo de caso · ative o lembrete', TODOS, 'ver uma família real do começo ao fim', LT, '—', email(
  'Hoje: a história de uma família, do começo ao fim', 'Último encontro do Seminário Patrimônio Brasil, às 19h30.',
  '%FIRSTNAME%,\n\nDepois destas noites, é normal ainda ficar uma pergunta: "será que isso funciona para uma família como a minha?".\n\nHoje, às 19h30 (horário de Brasília), no último encontro, o nosso time abre o caso de uma família do começo ao fim: como estava, o que foi feito e como ficou. [caso a confirmar, com autorização]\n\nÀs vezes é vendo a história de outra família que a gente entende o que quer para a nossa.\n\n*Ative agora o lembrete:*\n\n**[Ativar o lembrete agora]**'))
T('19h', 'Ligação', 'TRE-LIG-01', 'ligação · estamos quase na hora', '[público a definir: no grupo ou fora do grupo]', 'ver uma família real', LT, '—',
  '**Roteiro curto** (ligação gravada ou time):\n\n' + q('Oi, aqui é o time do Patrimônio Brasil. Hoje, às 19h30, é o último encontro, com a história de uma família do começo ao fim. Se você ainda tem dúvida, a gente acha que esse encontro pode ajudar. O link está no seu WhatsApp: entre assim que desligar. Até daqui a pouco.'))

# ---------------- Carrinho (14/11) ----------------
K = lambda *a, **k: grava('carrinho', 'CARRINHO', '14/11', 'sábado, 14/11', *a, **k)
K('10h', 'Grupo', 'CAR-GRUPO-01', 'áudio para ouvir com a família', 'todos os grupos', 'abrir a conversa em casa, sem peso', CHECKOUT, '[ÁUDIO a gravar]', q(
  f'Sábado é um bom dia para essa conversa 🎧\n\nA gente gravou um áudio de 5 minutos para você ouvir com quem decide junto. Sem pressa, em casa, como essa conversa merece.\n\n[áudio]\n\n👉 *Ouça agora e, se fizer sentido para vocês, garanta a sua Sessão:* {CHECKOUT}'))
K('18h', 'Grupo', 'CAR-GRUPO-02', 'as dúvidas mais comuns · garanta a sua', 'todos os grupos', 'tirar o que ainda segura a decisão', CHECKOUT, '—', q(
  f'As dúvidas mais comuns 💬\n\nQuase todas no fundo são a mesma: "será que é para a minha família?". É exatamente isso que a Sessão de Viabilidade responde.\n\n[3 perguntas e respostas validadas]\n\nFecha amanhã, domingo, às [HORA].\n\n👉 *Garanta agora a sua Sessão de Viabilidade:* {CHECKOUT}'))
K('10h', 'E-mail', 'CAR-EMAIL-01', '"é para quem tem muito patrimônio?"', TODOS, 'descobrir se é para a própria família', CHECKOUT, '—', email(
  '"Isso é para quem tem muito patrimônio?"', 'Uma dúvida muito comum, e a resposta honesta.',
  f'%FIRSTNAME%,\n\nÉ uma dúvida muito comum, e dá para entender: ninguém quer parecer exagerado, nem gastar com o que não precisa.\n\nA resposta honesta é que quem diz se faz sentido não é o tamanho do patrimônio, é o caso da sua família. Por isso a Sessão de Viabilidade existe: um escritório olha o seu caso e diz, com clareza, se vale a pena e como fazer.\n\nO que pesa, no fim, é não ficar para sempre com essa dúvida.\n\n{COND}\n\n**[Garantir a minha Sessão de Viabilidade agora]**'))
K('18h', 'E-mail', 'CAR-EMAIL-02', 'tempo e manutenção', TODOS, 'perceber que adiar também é uma decisão', CHECKOUT, '—', email(
  'Quanto tempo isso toma da sua família?', 'Sessão de Viabilidade · até domingo, 15/11.',
  f'%FIRSTNAME%,\n\nOutra dúvida frequente: "quanto tempo isso vai tomar?" e "dá trabalho manter depois?".\n\n[Resposta validada pelos especialistas: tempo da Sessão, o que a família faz e o que o escritório faz, e como funciona depois. Sem prometer economia.]\n\nA agenda vai estar sempre cheia. Mas o tempo que sua família perderia sem isso ninguém escolhe quando vai ser.\n\nFecha amanhã, domingo, às [HORA].\n\n{COND}\n\n**[Garantir a minha Sessão de Viabilidade agora]**'))

# ---------------- Fechamento (15/11) ----------------
F = lambda *a, **k: grava('fechamento', 'FECHAMENTO', '15/11', 'domingo, 15/11', *a, **k)
FG = 'escassez real: só hora e vagas verdadeiras'
GAR = f'👉 *Garanta agora a sua Sessão de Viabilidade:* {CHECKOUT}'
F('09h', 'Grupo', 'FEC-GRUPO-00', 'nome e descrição: último dia', 'todos os grupos', FG, CHECKOUT, '—', '**Nome do grupo:** PB · ÚLTIMO DIA [confirmar com o Victor Hugo]\n\n**Descrição:**\n\n' + q(f'⏳ *ÚLTIMO DIA* da Sessão de Viabilidade: hoje, até [HORA].\n\n{GAR}'))
F('12h', 'Grupo', 'FEC-GRUPO-01', 'último dia', 'todos os grupos', FG, CHECKOUT, '—', q(f'*Último dia* ⏳\n\nA Sessão de Viabilidade fecha hoje, às [HORA].\n\nA vida vai continuar corrida na semana que vem. É assim que essa decisão vai sendo adiada há anos em tantas famílias. Hoje ela pode ser diferente na sua.\n\n{GAR}'))
F('15h', 'Grupo', 'FEC-GRUPO-02', 'faltam poucas horas', 'todos os grupos', FG, CHECKOUT, '—', q(f'Faltam [X] horas ⏳\n\nVocê não precisa decidir tudo hoje. Só precisa dar o primeiro passo: deixar um especialista olhar o caso da sua família.\n\n[vagas reais, se houver número]\n\n{GAR}'))
F('18h', 'Grupo', 'FEC-GRUPO-03', 'a conversa de hoje', 'todos os grupos', 'decidir junto', CHECKOUT, '—', q(f'Faltam [X] horas 💬\n\nSe a decisão é de vocês dois, esta é a hora daquela conversa. Domingo à noite, à mesa, é um bom lugar para pensar em quem vocês querem proteger.\n\n{GAR}'))
F('[hora do fim − 1h]', 'Grupo', 'FEC-GRUPO-04', 'falta 1 hora', 'todos os grupos', FG, CHECKOUT, '—', q(f'*Falta 1 hora para fechar* ⏳\n\nDaqui a uma hora, esta condição termina. O cuidado com a sua família continua sendo seu.\n\n{GAR}'))
F('[hora do fim]', 'Grupo', 'FEC-GRUPO-05', 'encerramos', 'todos os grupos', 'cumprir o prazo e manter a relação', TIME_WA, '—', q(f'*Encerramos.* 🙏\n\nObrigado a todos que estiveram com a gente nestas noites. Falar do futuro da família não é fácil, e vocês vieram mesmo assim.\n\nSeguimos à disposição.\n\n👉 *Se ficou alguma dúvida, fale agora com o nosso time:* {TIME_WA}'))
BT = '**[Garantir a minha Sessão de Viabilidade agora]**'
F('09h', 'E-mail', 'FEC-EMAIL-01', 'último dia', TODOS, 'decidir hoje, antes de virar mais um ano adiado', CHECKOUT, '—', email('Último dia', 'A Sessão de Viabilidade fecha hoje, às [HORA].',
  f'%FIRSTNAME%,\n\nHoje é o último dia. A Sessão de Viabilidade fecha às [HORA].\n\nVocê já sabe o que está em jogo. Sabe o que o inventário tira de quem fica, e sabe que existe caminho. O que falta é só o primeiro passo, e ele não exige decidir tudo: é deixar um especialista olhar o caso da sua família.\n\n{COND}\n\n{BT}'))
F('15h', 'E-mail', 'FEC-EMAIL-02', 'o que vai mudar na segunda', TODOS, 'perceber que adiar também é escolher', CHECKOUT, '—', email('Amanhã é segunda', 'A Sessão de Viabilidade fecha hoje, às [HORA].',
  f'%FIRSTNAME%,\n\nAmanhã é segunda. A rotina volta, a agenda enche, e essa conversa fica para depois. É assim que ela vai sendo adiada em tantas famílias, até o dia em que não dá mais para escolher.\n\nHoje ainda dá. A Sessão de Viabilidade fecha às [HORA].\n\n{BT}'))
F('[hora do fim − 1h]', 'E-mail', 'FEC-EMAIL-03', 'falta 1 hora', TODOS, FG, CHECKOUT, '—', email('Falta 1 hora', 'A Sessão de Viabilidade fecha às [HORA].',
  f'%FIRSTNAME%,\n\nFalta 1 hora. Às [HORA], a Sessão de Viabilidade fecha.\n\nA decisão é sua, e a gente respeita qualquer uma. Só não queremos que ela seja tomada por esquecimento.\n\n{BT}'))
F('[hora do fim]', 'E-mail', 'FEC-EMAIL-04', 'encerramos', TODOS, 'cumprir o prazo e manter a relação', TIME_WA, '—', email('Encerramos, e obrigado', 'Obrigado por ter estado com a gente nestas noites.',
  f'%FIRSTNAME%,\n\nA Sessão de Viabilidade está encerrada.\n\nObrigado por ter estado com a gente. Falar do futuro da família não é fácil, e você veio mesmo assim. O que você viu nestas noites continua valendo, e esperamos que essa conversa siga viva aí na sua casa.\n\nSe ficou alguma dúvida, *fale agora com o nosso time:*\n\n**[Falar com o time]** ({TIME_WA})'))

json.dump(pecas, open(saida_manifesto, 'w'), ensure_ascii=False, indent=1)
for arq, canal in (('copy/api/contagem.md', 'api'), ('copy/grupo/contagem.md', 'grupo')):
    open(os.path.join(raiz, arq), 'w').write(f'---\ntipo: indice\ncanal: {canal}\natualizado: 2026-11-05\nstatus: revisão\n---\n\n# Contagem · {canal}\n\nA contagem de 05 a 08/11 foi refeita e mora em `cpl/contagem/{canal}/`, uma peça por arquivo. Gerada por `pecas/fonte/gera-regua-completa.py`.\n')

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
L = ['---', 'tipo: plano', 'atualizado: 2026-11-05', 'status: para revisão; gerado por pecas/fonte/gera-regua-completa.py (não editar à mão)', '---', '',
     '# Régua completa da mensageria · Seminário Patrimônio Brasil', '',
     'Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]]. Fontes: planilha de roteiro (aba Resumo e abas CPL 1 a 3) e gp-operacoes `projetos/2026-11-seminario-conjunto/concepcao.md` (seções 3, 5, 13, 14 e 18). '
     'Cadência dos seminários anteriores: planilha de mensageria do SEM JUL26 e `2026-09-seminario-elaine/`. Na planilha de mensageria do PB, as abas API, E-MAIL, GRUPO e LIGAÇÃO saem deste mesmo manifesto; no Drive, um Google Doc por peça.', '',
     '## Regras', '', '- Nunca usar a palavra proibida: é live ou transmissão.',
     '- Cada peça puxa o tema do dia: o problema (Transmissão 1), a solução (Transmissão 2), o sistema e o convite (Transmissão 3).',
     '- Não entregar a conta do inventário antes da Transmissão 2; nenhuma alíquota sem fonte jurídica; sem "blindagem", sem promessa de economia, sem escassez falsa (só hora e vagas reais).',
     '- Toda peça: comunicação do time, emoção e, no final, uma única ação. Antes da live: ative o lembrete. Ao vivo: entre agora ao vivo. Fora do grupo: entre agora no grupo. Carrinho: garanta a sua Sessão.',
     '- API só lembrete e acesso, Utilidade, pelo 2976. Oferta só no grupo e no e-mail. E-mail de volta desde 05/11: 15 peças, só para inscritos; depende da cota do ActiveCampaign.',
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
      '- Ligações (18h10 e 19h): quem faz e para quem. Cota do ActiveCampaign para os e-mails de 09 a 11/11. Link do lembrete do YouTube em cada transmissão.',
      '- Público das ligações.']
open(os.path.join(raiz, 'planos', 'regua-completa.md'), 'w').write('\n'.join(L) + '\n')
from collections import Counter
print(len(pecas), 'peças', dict(Counter(p['fase'] for p in pecas)), dict(Counter(p['canal'] for p in pecas)))
