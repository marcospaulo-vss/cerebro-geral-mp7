"""tipo: script · atualizado: 2026-12-15
Encerramento do carrinho do Seminário (12 a 15/12), tarefa do ClickUp 17tya517c8u (Arthur, prazo 12/12 18h).
Copy palavra por palavra do artefato do Arthur (SvhFiphw9BRAWapZ54nTAz, aprovado 12/12 10h5x): 23 peças de grupo e 9 e-mails.
Só grupos dos inscritos (atuais #2 #3 #4 #9) e e-mail (lista 732 menos compradores). Sem API.
Links: só o Radar (sv-grupo / sv-email). Peça com [LINK ...] fica "aguardando link" com o horário reservado.
Horário de envio = múltiplo de 3 anterior ao do artefato (regra de 09/12). Terça 20h: webinário do HT34, nada entre 19h55 e 20h10."""
import re
SVG = 'https://r.guardioesdolegado.com.br/sv-grupo'; SVE = 'https://r.guardioesdolegado.com.br/sv-email'
COST, LIVE, FORM = 'https://www.youtube.com/live/a9DxbpFoHXU', 'https://o.guardioesdolegado.com.br/ultimo-encontro-ao-vivo-g', '[LINK DO FORMULÁRIO DE DÚVIDAS]'
LIVE_E = 'https://o.guardioesdolegado.com.br/ultimo-encontro-ao-vivo-e'  # 15/12 10h: link do YouTube U378wvfMwUM pelo Switchy (ordem dele)
# código: (data, hora do artefato, hora de envio, título, texto)
GRUPO = {
'EG01': ('12/12', '12:00', '14:57', 'Carrinho estendido até terça', f"""Meus queridos guardiões do legado, tenho uma notícia. 💛

Muita gente me escreveu depois do terceiro encontro: "Doutora, eu preciso conversar em casa antes de decidir."

Eu ouvi vocês. *A Sessão de Viabilidade fica aberta até terça-feira, 15/12, à noite.*

E não para por aí:

*Amanhã, domingo, das 9h às 21h,* eu deixo no ar os melhores momentos dos três encontros, num vídeo só. Para quem não pôde estar presente, ou para quem quer mostrar para a família.

*Terça, às 19h30,* eu volto ao vivo para a nossa live de encerramento. Vou tirar dúvidas e conversar com vocês.

Se você já decidiu, o caminho é este:
🔗 {SVG}"""),
'EG02': ('12/12', '16:00', '15:57', 'Decidir junto com quem decide em casa', f"""Guardião do legado, uma pergunta sincera:

*Quem decide com você as coisas importantes da sua casa?*

Pode ser o seu marido, a sua esposa, um filho. Uma decisão sobre o legado da família não se toma sozinho, e eu sei disso.

Foi por isso que eu estendi o prazo até terça à noite.

Amanhã, domingo, das 9h às 21h, você vai ter os melhores momentos dos três encontros num vídeo só. *Sente com essa pessoa e assistam juntos.*

E quem entra agora já recebe o *Família Unida*: o conteúdo do Seminário numa plataforma para você compartilhar com o seu cônjuge e com os seus filhos.

🔗 {SVG}"""),
'EG03': ('12/12', '20:30', '20:27', 'Lembrete de amanhã', f"""Boa noite, guardiões. 🌙

Só para deixar anotado na agenda de vocês:

*Amanhã, domingo, das 9h às 21h:* os melhores momentos dos três encontros, num vídeo só. Eu mando o link aqui no grupo logo cedo.

*Terça, 19h30:* live de encerramento, ao vivo comigo.

Quem já está decidido não precisa esperar:
🔗 {SVG}

Durmam com Deus. Amanhã a gente se vê."""),
'EG04': ('13/12', '09:00', '08:57', 'Está no ar: melhores momentos', f"""Bom dia, guardiões do legado! ☀️

*Está no ar.* Os melhores momentos dos três encontros, num vídeo só, até as 21h de hoje:
🔗 {COST}

Se você perdeu algum dia, este é o momento. Se assistiu tudo, chame quem decide com você na sua casa e assistam juntos.

A Sessão de Viabilidade segue aberta até terça à noite:
🔗 {SVG}"""),
'EG05': ('13/12', '11:30', '12:57', 'O testamento que não evita o inventário', f"""Uma das partes que mais gerou mensagens foi esta:

*"Doutora, mas eu já fiz testamento. Estou resolvido, certo?"*

Não está. O testamento não evita o inventário. Ele diz para quem vão os bens, mas a família ainda passa pelo inventário, com o custo e a demora que vocês viram nos encontros.

Esse trecho está nos melhores momentos de hoje, até as 21h:
🔗 {COST}

E se você já entendeu que precisa olhar para o seu caso com calma:
🔗 {SVG}"""),
'EG06': ('13/12', '14:30', '14:27', 'O caso Rafael', f"""Guardião, você lembra do *Rafael*?

Um apartamento. Uma família que achava que estava tudo certo. E, no inventário, *quase metade do valor ficou pelo caminho.*

Eu conto essa história porque ela é mais comum do que parece. E porque, quando acontece, não tem mais o que fazer.

A história dele está nos melhores momentos dos três encontros, no ar até as 21h:
🔗 {COST}

Na Sessão de Viabilidade, a gente olha para a sua família antes que isso aconteça:
🔗 {SVG}"""),
'EG07': ('13/12', '17:30', '17:27', 'O ano que vem eu resolvo', f"""Tem uma frase que eu escuto há muitos anos:

*"Ano que vem eu resolvo, Doutora."*

E o ano que vem vira o outro. E o outro. Até o dia em que a família precisa resolver sem a pessoa que podia ter decidido.

Este ano é diferente: *a reforma tributária colocou data nessa decisão.*

Ainda dá tempo de ver os melhores momentos hoje, até as 21h:
🔗 {COST}

E a Sessão de Viabilidade fica aberta até terça à noite:
🔗 {SVG}"""),
'EG08': ('13/12', '20:00', '19:57', 'Última hora dos melhores momentos', f"""⏰ *Última hora.*

Às 21h os melhores momentos dos três encontros saem do ar.

Se você ainda não assistiu, ou se quer mostrar para alguém da sua família, é agora:
🔗 {COST}

E na terça, às 19h30, eu volto ao vivo para a nossa live de encerramento. Já deixa reservado na sua agenda.

🔗 {SVG}"""),
'EG09': ('14/12', '09:00', '10:27', 'Convite para a live de terça', f"""Bom dia, guardiões do legado.

Amanhã, *terça, às 19h30,* eu volto ao vivo.

É a nossa *live de encerramento.* Vou responder as dúvidas que vocês mandaram, conversar com cada um que estiver lá e encerrar esse movimento que foi tão bonito.

É também o fechamento da oportunidade de 2026: a Sessão de Viabilidade fica aberta só até amanhã à noite.

Salve o link da live:
🔗 {LIVE}

Se já decidiu:
🔗 {SVG}"""),
'EG10': ('14/12', '12:00', '11:57', 'Mande a sua dúvida para a live (formulário)', f"""Guardião, quero que a live de amanhã seja feita para você.

*Qual é a dúvida que ainda te impede de decidir?*

Deixe a sua pergunta neste formulário e eu respondo ao vivo, *terça, às 19h30:*

📝 {FORM}

Pode ser sobre imóvel, sobre os filhos, sobre o testamento, sobre a reforma. Nenhuma pergunta é boba quando o assunto é a família.

🔗 Link da live: {LIVE}"""),
'EG11': ('14/12', '15:00', '14:57', 'Agenda em fevereiro e sete dias', f"""Duas coisas que muita gente me perguntou:

*1. "Doutora, dezembro é corrido, com Natal e Ano Novo."*
Eu sei. Por isso a agenda das Sessões é em *fevereiro*. Você decide agora e faz a Sessão com calma, depois das festas.

*2. "E se eu mudar de ideia?"*
Você compra pela Hotmart e tem *sete dias* para cancelar lá mesmo, sem precisar falar comigo.

A Sessão de Viabilidade fecha amanhã à noite.
🔗 {SVG}"""),
'EG12': ('14/12', '18:00', '17:57', 'Família Unida: a conversa na mesa de fim de ano', f"""Natal está chegando. A família vai estar reunida. 🎄

Quem garante a Sessão de Viabilidade recebe o *Família Unida*: o conteúdo do Seminário numa plataforma, para você compartilhar com o seu cônjuge e com os seus filhos.

É o material para levar para a mesa de fim de ano. Para essa conversa começar do jeito certo.

Fecha amanhã à noite:
🔗 {SVG}"""),
'EG13': ('14/12', '21:00', '20:57', 'Amanhã é o último dia', f"""Boa noite, guardiões. 🌙

*Amanhã é o último dia.*

Às 19h30 eu estou ao vivo na live de encerramento. À noite, a Sessão de Viabilidade fecha, e com ela a oportunidade de 2026.

Converse hoje com quem decide com você. Amanhã a gente fecha juntos.

🔗 Live: {LIVE}
🔗 Sessão: {SVG}"""),
'EG14': ('15/12', '08:30', '08:27', 'Bom dia do último dia', f"""Bom dia, guardiões do legado! ☀️

*Hoje é o dia.*

🗓 *19h30:* live de encerramento, ao vivo comigo.
🔒 *Hoje à noite:* a Sessão de Viabilidade fecha.

É o fechamento da oportunidade de 2026, e eu quero viver esse momento com vocês.

🔗 Live: {LIVE}
🔗 Sessão: {SVG}"""),
'EG15': ('15/12', '12:00', '11:57', 'Por que este ano é diferente', f"""Guardião, se você está em dúvida entre agora e depois, pense nisso:

Nos outros anos, o *"ano que vem eu resolvo"* custava tempo.

Este ano, *a reforma tributária colocou data nessa decisão.* Deixar para depois tem outro peso.

Hoje à noite a Sessão fecha. E às 19h30 eu estou ao vivo para responder o que ainda te segura.

🔗 {SVG}"""),
'EG16': ('15/12', '16:00', '15:57', 'Faltam poucas horas', f"""Faltam poucas horas para a nossa live de encerramento. ⏳

*Hoje, 19h30.* Eu vou estar lá para tirar as suas dúvidas e para encerrar esse movimento que foi tão bonito.

Chame quem decide com você em casa para assistir junto.

🔗 {LIVE}

E se você já decidiu, não precisa esperar a live:
🔗 {SVG}"""),
'EG17': ('15/12', '18:30', '18:27', '1 hora para a live', f"""*Daqui a 1 hora eu estou ao vivo.* 🔴

Live de encerramento, 19h30.

Pegue um café, chame quem decide com você e venha com as suas dúvidas.

🔗 {LIVE}"""),
'EG18': ('15/12', '19:20', '19:18', 'Começando em 10 minutos', f"""Guardiões, *começa em 10 minutos.*

Já estou me preparando para falar com vocês. 💛

🔗 {LIVE}"""),
'EG19': ('15/12', '19:32', '19:30', 'Estamos ao vivo', f"""🔴 *ESTAMOS AO VIVO!*

A Dra. Elaine já está na live de encerramento. Entre agora e mande a sua dúvida no chat:
🔗 {LIVE}"""),
'EG20': ('15/12', '19:50', '19:48', 'Durante a live: a Sessão está aberta', f"""Estou ao vivo respondendo as dúvidas de vocês. 🔴

Quem já decidiu durante a live, o caminho é este:
🔗 {SVG}

Lembrando: a agenda das Sessões é em fevereiro, e você tem sete dias para cancelar pela Hotmart.

Ainda dá tempo de entrar na live:
🔗 {LIVE}"""),
'EG21': ('15/12', '20:20', '20:18', 'Durante a live: decidir junto', f"""A live continua. 🔴

Muita gente no chat está decidindo junto com o marido, com a esposa, com os filhos ao lado. Isso me emociona.

Quem garante a Sessão hoje recebe o *Família Unida* para continuar essa conversa em casa.

🔗 {SVG}
🔗 Live: {LIVE}"""),
'EG22': ('15/12', '21:15', '21:15', 'Depois da live: últimas horas', f"""Obrigada a cada guardião que esteve comigo hoje. 💛

Foi um encerramento lindo, para um movimento lindo.

Agora são as *últimas horas.* A Sessão de Viabilidade fecha *hoje à noite*, e com ela a oportunidade de 2026.

Se você ficou de conversar em casa, a hora é agora.

🔗 {SVG}"""),
'EG23': ('15/12', '23:29', '23:27', 'Últimos minutos', f"""⏰ *Últimos minutos.*

A Sessão de Viabilidade fecha às 23h59. Depois de hoje, essa oportunidade de 2026 não volta.

Se o seu coração já decidiu, não deixe para o "ano que vem".

🔗 {SVG}

Um beijo no coração, guardiões. Fiquem com Deus."""),
}
FIM = ['Um beijo no coração. Fique com Deus.', 'Dra. Elaine Montenegro']
BT = 'Quero garantir a minha Sessão'
# código: (data, hora do artefato, hora de envio, título, assunto A, assunto B, pré-cabeçalho, parágrafos)  · [PRIMEIRO NOME] vira %FIRSTNAME%
EMAIL = {
'EE01': ('12/12', '18:00', '17:57', 'Aviso da extensão, do domingo e da live de terça', 'Estendi o prazo até terça, [PRIMEIRO NOME]', 'Muita gente me pediu, e eu ouvi',
 'Amanhã tem os melhores momentos dos três encontros, das 9h às 21h. Terça eu volto ao vivo.', [
 '[PRIMEIRO NOME], eu decidi estender o prazo.',
 'Depois do nosso terceiro encontro, recebi muitas mensagens parecidas: "Doutora, faz sentido, mas eu preciso conversar em casa antes." Uma decisão sobre o patrimônio da família merece essa conversa, e eu não quero que ninguém fique de fora por pressa.',
 'Por isso, a Sessão de Viabilidade fica aberta até terça-feira, 15/12, à noite.',
 'Anote duas datas.',
 'Amanhã, domingo, das 9h às 21h, eu deixo no ar os melhores momentos dos três encontros, num vídeo só. Se você não pôde estar presente em algum dia, é a sua chance de ver o que mais importou. Se esteve, é o vídeo para mostrar a quem decide com você.',
 'Terça, às 19h30, eu volto ao vivo para a live de encerramento. Vou tirar as dúvidas que ficaram, conversar com vocês e fechar esse movimento que foi tão bonito. É o fechamento da oportunidade de 2026.',
 'Se você já sabe que quer garantir a sua Sessão, o botão abaixo leva direto para a página.']),
'EE02': ('13/12', '09:05', '09:03', 'Melhores momentos no ar', 'Está no ar, [PRIMEIRO NOME]: os melhores momentos', 'Só hoje, das 9h às 21h',
 'Os três encontros num vídeo só. Assista com quem decide com você em casa.', [
 '[PRIMEIRO NOME], bom dia.',
 'Já está no ar o vídeo com os melhores momentos dos três encontros. Fica disponível hoje, das 9h às 21h, e depois sai do ar.',
 f'Assistir ao vídeo: {COST}',
 'Nele você vê o que mais pesou nesses três dias. Por que o testamento não evita o inventário. O que aconteceu com o Rafael. E por que a reforma tributária colocou data numa decisão que muitas famílias vinham empurrando.',
 'Se você puder, assista ao lado de quem decide com você em casa. É uma conversa que fica mais leve quando os dois ouvem a mesma coisa.',
 'E se, depois de assistir, você quiser garantir a sua Sessão de Viabilidade, ela segue aberta até terça à noite.']),
'EE03': ('13/12', '18:00', '17:57', 'Últimas horas dos melhores momentos', 'Sai do ar às 21h, [PRIMEIRO NOME]', 'A frase mais cara que eu escuto no escritório',
 'Os melhores momentos dos três encontros ficam no ar só até as 21h de hoje.', [
 '[PRIMEIRO NOME], o vídeo com os melhores momentos dos três encontros sai do ar hoje às 21h.',
 f'Assistir antes das 21h: {COST}',
 'Eu queria te contar uma coisa que eu vejo há muitos anos. A frase mais cara que eu escuto no escritório é "ano que vem eu resolvo". Não porque a pessoa não se importa. É justamente porque se importa tanto que quer fazer com calma, e a calma vai empurrando a decisão.',
 'Este ano, a reforma tributária colocou data nessa decisão. E é por isso que eu insisti tanto nos três encontros.',
 'A Sessão de Viabilidade é o primeiro passo, e é com calma: a agenda das Sessões é em fevereiro, depois das festas. O que você decide agora é garantir o seu lugar.',
 'E você compra pela Hotmart com sete dias para cancelar, sem precisar falar comigo. Pode decidir com tranquilidade.']),
'EE04': ('14/12', '09:30', '09:27', 'Convite para a live de encerramento', 'Amanhã eu volto ao vivo, [PRIMEIRO NOME]', 'Nosso último encontro de 2026',
 'Terça, 19h30: live de encerramento. Traga as suas dúvidas.', [
 '[PRIMEIRO NOME], amanhã eu volto ao vivo e queria muito te ver lá.',
 'Terça, 15/12, às 19h30, faço a live de encerramento. É o nosso último encontro deste ano: vou responder as dúvidas que ficaram, conversar com quem estiver presente e fechar esse movimento que foi tão bonito.',
 f'Link da live: {LIVE}',
 'É também o fechamento da oportunidade de 2026. A Sessão de Viabilidade fica aberta até amanhã à noite e depois fecha.',
 'Se você ainda tem uma dúvida, guarde para a live, que eu respondo ao vivo. Se você já sabe que quer olhar para o seu caso, não precisa esperar até amanhã.']),
'EE05': ('14/12', '19:00', '18:57', 'Reta final: decidir junto', 'Amanhã fecha, [PRIMEIRO NOME]', 'Para a conversa na mesa de fim de ano',
 'Quem entra agora recebe o Família Unida para compartilhar com a família.', [
 '[PRIMEIRO NOME], amanhã à noite a Sessão de Viabilidade fecha.',
 'Eu sei que muita gente está esperando conversar em casa, e isso é bonito. Decisão sobre o legado da família se toma junto com quem decide com você.',
 'Para ajudar essa conversa, quem garante a Sessão agora recebe o Família Unida: o conteúdo do Seminário numa plataforma, para você compartilhar com o seu cônjuge e com os seus filhos. É o material perfeito para a mesa de fim de ano.',
 'E para tirar o peso de dezembro: a agenda das Sessões é em fevereiro. Você garante agora e faz a Sessão com calma, depois das festas. Se mudar de ideia, são sete dias para cancelar pela Hotmart, sem precisar falar comigo.',
 f'Amanhã, às 19h30, eu estou ao vivo na live de encerramento: {LIVE}']),
'EE06': ('15/12', '08:00', '07:57', 'Último dia, live às 19h30', 'Hoje é o último dia, [PRIMEIRO NOME]', 'Hoje às 19h30 eu volto ao vivo',
 'Live de encerramento às 19h30. A Sessão fecha hoje à noite.', [
 '[PRIMEIRO NOME], bom dia. Hoje é o último dia.',
 f'Às 19h30 eu volto ao vivo para a live de encerramento: {LIVE}',
 'E hoje à noite a Sessão de Viabilidade fecha. É o fechamento da oportunidade de 2026.',
 'Nesses três encontros eu te mostrei por que o testamento não evita o inventário, o que aconteceu com o Rafael e por que a reforma tributária colocou data nessa decisão. Agora é com você e com quem decide com você em casa.',
 'Se ainda tem dúvida, me encontra às 19h30. Se já decidiu, o caminho está aqui embaixo.']),
'EE07': ('15/12', '18:30', '18:27', 'Daqui a 1 hora', 'Daqui a 1 hora, [PRIMEIRO NOME]', 'Às 19h30 eu estou ao vivo',
 'Última live de 2026. A Sessão fecha hoje à noite.', [
 '[PRIMEIRO NOME], daqui a uma hora eu estou ao vivo.',
 f'Live de encerramento, hoje às 19h30: {LIVE}',
 'É a última vez que eu falo com vocês sobre isso em 2026. Vou responder as dúvidas, conversar com quem estiver presente e fechar esse movimento que foi tão bonito.',
 'Se puder, assista ao lado de quem decide com você em casa.',
 'A Sessão de Viabilidade fecha hoje à noite.']),
'EE08': ('15/12', '19:30', '19:27', 'Estamos ao vivo', 'Estou ao vivo agora, [PRIMEIRO NOME]', 'Começou: live de encerramento',
 'Entre agora e traga a sua dúvida.', [
 '[PRIMEIRO NOME], estou ao vivo agora.',
 f'Entrar na live: {LIVE}',
 'Venha com as suas dúvidas. Eu vou responder o que eu conseguir, conversar com vocês e encerrar esse movimento que foi tão bonito.',
 'Hoje à noite a Sessão de Viabilidade fecha.']),
'EE09': ('15/12', '21:30', '21:27', 'Últimas horas', 'Últimas horas, [PRIMEIRO NOME]', 'Fecha hoje, às 23h59',
 'A live acabou. A Sessão de Viabilidade fecha hoje, às 23h59.', [
 '[PRIMEIRO NOME], obrigada por ter caminhado comigo nesses dias.',
 'A live de encerramento acabou, e foi um momento muito bonito. Agora são as últimas horas: a Sessão de Viabilidade fecha hoje, às 23h59, e com ela a oportunidade de 2026.',
 'Eu não vou te prometer que vai ter outra chance como esta. O que eu posso te dizer é o que eu vejo há muitos anos: o "ano que vem eu resolvo" é a decisão que mais custa para as famílias. E este ano, a reforma tributária colocou data nela.',
 'Se você ainda está pensando, lembre: a agenda das Sessões é em fevereiro, você recebe o Família Unida para compartilhar com a família e tem sete dias para cancelar pela Hotmart.']),
}
NOTA = {'EG01': 'Saiu atrasada: era 12h, a cópia do artefato só abriu às 14h1x.', 'EG03': 'Peça extra do artefato: se o Arthur quiser só 3 no sábado, esta é a que sai.',
        'EG19': 'Voz da equipe (terceira pessoa); versão em 1ª pessoa na nota do artefato.', 'EG21': 'Conferir com o moderador se há famílias juntas no chat; senão, trocar a 2ª frase.',
        'EG22': 'Ajustar para 5 min depois do fim real da live.', 'EE09': 'Ajustar para 10 min depois do fim real da live.', 'EG10': 'Formulário montado na segunda.',
        'EG04': 'Não saiu: link do Costelão chegou às 12h3x (bom dia fora de hora). EG05 virou a 1ª com o link.', 'EG05': 'Saiu às 12:57 (era 11:27): link do Costelão chegou às 12h3x.', 'EE02': 'Não saiu: link chegou às 12h3x e o texto é de bom dia.'}
VETADAS = ['holding', 'blindagem', 'replay', 'gravação', ' aula', 'meu seminário', 'frente a frente', 'r$', 'hotmart.com', 'pay.hotmart']
for _c, _v in EMAIL.items(): EMAIL[_c] = _v[:7] + ([x.replace(LIVE, LIVE_E) for x in _v[7]],)
# 14/12: ordem dele "pode mandar enquanto não tenho o link" → sai sem a linha do link da live
SEM_LINK = {'EG09', 'EG13'}
def tira_live(t): return re.sub(r'(Salve o link da live:\n)?🔗 (Live: |Link da live: )?' + re.escape(LIVE) + r'\n*', '', t).rstrip()
for _c in SEM_LINK: GRUPO[_c] = GRUPO[_c][:4] + (tira_live(GRUPO[_c][4]),)
def falta(t): return [x for x in (COST, LIVE, FORM) if x.startswith("[") and x in t]
def checa():
    for c, v in list(GRUPO.items()) + list(EMAIL.items()):
        t = ' '.join(x if isinstance(x, str) else ' '.join(x) for x in v).lower()
        assert not [w for w in VETADAS if w in t], (c, [w for w in VETADAS if w in t])
        h = int(v[2][-2:]); assert h % 3 == 0, (c, v[2])
checa()
