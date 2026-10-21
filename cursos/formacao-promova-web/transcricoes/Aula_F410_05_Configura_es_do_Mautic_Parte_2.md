---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.01 - Configurações do Mautic"
tag: "#F410"
message_id: 412
tamanho_mb: 378.04
atualizado: 2026-10-19
---

# #F410 05. Configurações do Mautic (Parte 2)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.01 - Configurações do Mautic`
- **Tamanho do Arquivo Original:** `378.04 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] 10 mil e-mails, de hora em hora ele vai ficar nesse um mês inteirinho tentando mandar esses 10 mil e-mails aí, até o Vinícius chegar e falar assim, nossa, acabou o crédito, ou então completou lá o ciclo do cartão dele e passou, entendeu? Então assim, eu particularmente não, eu prefiro que isso dê erro, ele não faça mais nada, porque pra mim é melhor, assim, na minha visão é uma opção boa, entendeu?
[00:27 - 00:30] Mas tem casos que você quer realmente que aconteça, entendeu?
[00:30 - 00:37] Não, não, Luiz, pra mim, assim, eu quero que o cara receba e-mail a qualquer custo, mesmo que demore uma semana pra poder corrigir o problema, entendeu?
[00:38 - 00:40] Então vai lá e marca uma hora ali, marca um dia, entendeu?
[00:41 - 00:45] No meu caso, eu optei por, prefiro que não envie mesmo, sabe?
[00:45 - 00:46] Assim, pra não...
[00:46 - 00:46] Ah.
[00:47 - 00:52] Mas vai dar urgência também, né? Assim, eu não mando no mal de nenhum e-mail urgente, entendeu?
[00:53 - 00:55] Tanto é que eu vou supor, assim, o link da aula, por exemplo.
[00:56 - 01:01] Eu preferi colocar no Telegram, porque eu tenho alguns problemas com o e-mail.
[01:02 - 01:08] Tem provedor que segura o e-mail, você viu no grupo lá, a gente, ah, eu recebi o e-mail às quatro, eu olhei, todo mundo saiu às dez.
[01:09 - 01:13] Tem gente que recebeu o e-mail meio dia, uma hora, eu vi lá a hora da abertura, entendeu?
[01:13 - 01:15] Então, assim, porque o provedor segura.
[01:16 - 01:22] Então, assim, eu preferi criar o Telegram pra uma coisa muito urgente, porque o Telegram eu sei que não segura.
[01:22 - 01:24] Eu publiquei a mensagem, todo mundo recebe.
[01:24 - 01:28] Não tem bounce no Telegram, não tem spam no Telegram, não tem nada ali, entendeu?
[01:29 - 01:30] Se eu publiquei, todo mundo recebe.
[01:31 - 01:34] Mas, assim, o e-mail, esses e-mails que são de marketing, né?
[01:34 - 01:39] Porque daí, se vai chegar ou não, não depende 100% de mim.
[01:39 - 01:41] Depende do Hotmail, do Gmail, tudo isso aí, né?
[01:42 - 01:49] Então, assim, eu, no meu caso, como eu não mando nada muito crítico pelo Maltic, né?
[01:49 - 01:53] Eu mando informação, eu mando convite, mas se o cara não recebeu também, ele não vai morrer por causa disso, entendeu?
[01:54 - 02:00] Mas vamos, pô, tem clientes que falam, não, Luiz, se o Vinícius não receber o e-mail do meu convite, eu quero que ele receba.
[02:00 - 02:04] Aí eu tenho que vir aqui e marcar o Maltic, continuar tentando mandar, entendeu?
[02:05 - 02:10] Vai, Rosa, muito do como que você quer que as coisas funcionem, entendeu?
[02:11 - 02:14] Luiz, mas só pra confirmar meu entendimento aqui.
[02:14 - 02:14] Entendi.
[02:14 - 02:26] Pra o Maltic ficar continuando, né, essas tentativas infinitas vezes, só se for uma campanha que não tenha limite de término, né?
[02:26 - 02:26] Isso.
[02:26 - 02:27] De data.
[02:27 - 02:29] Se tiver data, não cai aqui, entendeu?
[02:30 - 02:35] É que tem campanha que manda um e depois já manda outro, por exemplo, só.
[02:35 - 02:40] Esse mandar um, esse daí, ele vai ficar internamente ali, se falhar logo no primeiro, entendeu?
[02:40 - 02:42] Entendi.
[02:43 - 02:52] Então, se a campanha tem data, aí beleza, assim, a própria campanha, fala assim, ó, não executa mais esse cara aqui, porque já passou o dia dele, um dia depois, né, dois dias depois, né?
[02:53 - 02:54] Então não vai acontecer.
[02:56 - 03:08] Mas, por exemplo, me veio a ideia na cabeça aqui, se for uma própria, se você faz um formulário, onde o envio de confirmação do formulário é uma campanha, por exemplo, ele continua enviando esse, tentando enviar esse e-mail infinito às vezes, né?
[03:09 - 03:09] Até conseguir.
[03:10 - 03:11] Entendi.
[03:12 - 03:13] Show de bolso.
[03:13 - 03:24] Aí foi o que eu falei, vamos supor assim, ó, se tiver mil pessoas, dez mil pessoas ali, ele vai ficar processando isso daí de hora em hora e aí pode ser que o seu molde fique lento, porque é uma coisa que você não tá prevendo, né?
[03:24 - 03:26] É uma carga que você não tá prevendo, entendeu?
[03:26 - 03:28] A ideia era ele enviar o e-mail e acabou.
[03:29 - 03:33] Mano, ele vai ficar tentando, tentando, tentando, fica o tempo todo rodando aquilo ali.
[03:34 - 03:43] Mas aí nesse caso que eu citei agora, de um formulário, né, uma campanha pra formulário, se o cara se cadastrou e dá esse problema aí, o cara nunca vai receber um e-mail de confirmação do formulário, né?
[03:44 - 03:44] Não.
[03:45 - 03:46] Não recebe.
[03:47 - 03:51] Se você marcar aqui como nunca, aí ele não recebe mais.
[03:52 - 03:57] Mas se você pôr uma hora aqui, o mouse vai ficar de hora em hora tentando mandar esse e-mail pra ele.
[03:57 - 04:02] Mas uma hora ele consegue de fato ou ele vai ficar tentando, tentando, tentando, tentando várias vezes?
[04:02 - 04:04] É que assim, é que depende do que que é o erro.
[04:04 - 04:15] Vamos supor assim, ó, se for um erro, na hora que você foi mandar a campanha, o seu servidor caiu, depois que você subir de novo ele vai conseguir rodar.
[04:16 - 04:20] Se foi um erro que ele foi mandar e-mail e não tinha crédito, a hora que você pôr o crédito ele vai conseguir mandar.
[04:21 - 04:21] Entendeu?
[04:21 - 04:23] É difícil ter um erro eterno ali, entendeu?
[04:23 - 04:25] Geralmente os erros eles se corrigem, né?
[04:26 - 04:29] Mas assim, a questão é quanto tempo vai demorar pra acontecer isso daí, entendeu?
[04:30 - 04:31] Sim.
[04:31 - 04:36] Porque eu falei, vamos supor, o Vinícius vai viajar lá, então vai ficar um mês inteiro dando esse erro aí, até ele vir e pagar.
[04:36 - 04:37] Acontece isso aí, entendeu?
[04:38 - 04:43] Mas, geralmente, assim, é difícil dar um erro ali, né?
[04:44 - 04:51] O caso mais comum que eu acho que é de dar erro, que eu vejo assim, de dar erro, é isso aí de faltar crédito e integração, né?
[04:51 - 04:55] Vamos supor assim, você configurou lá um HubSpot, por exemplo, pro Malte que mandar.
[04:56 - 04:58] Tem gente que vai no HubSpot e muda o token.
[04:59 - 05:01] Tem gente que tem esse hábito de ficar mudando o token.
[05:02 - 05:05] E aí, o token que tá no Malte que é antigo, entendeu?
[05:05 - 05:11] Então, na hora que ele fosse comunicar, ele vai falar, opa, não consegui autenticar lá no HubSpot, o token não é válido.
[05:11 - 05:12] E aí, ele tá dando esse erro, entendeu?
[05:12 - 05:19] Então, geralmente é isso, assim, é senha que mudou ou é crédito de algum sistema que acabou, entendeu?
[05:20 - 05:22] Então, vamos supor assim, você não usa o HubSpot, usa o Pipe Drive.
[05:23 - 05:25] O Pipe Drive, você paga um limite de leads.
[05:25 - 05:29] Aí, vamos supor que você tá mandando, mandando, mandando, até que você extrapolou o limite de leads.
[05:29 - 05:35] Aí, o Pipe Drive fala assim, opa, você tem 10 mil leads comigo aqui, você tá mandando 11, eu já não tô mais aceitando.
[05:35 - 05:38] Aí, ele vai ficar tentando, entendeu?
[05:38 - 05:44] Ele continua tentando mandar, e o Pipe Drive continua negando, porque ele já ultrapassou o plano.
[05:45 - 05:47] Então, a solução seria você fazer um upgrade, entendeu?
[05:47 - 05:51] Só que se você não fizer o upgrade, vai ficar ali, eternamente, mandando.
[05:53 - 05:53] Entendeu, né?
[05:55 - 05:59] Aí, pessoal, aqui tem essas duas opções, que são do Maltic 4,
[06:01 - 06:05] que você pode vir em campanhas, acho que não tem campanha nesse Maltic aqui.
[06:05 - 06:08] Você pode não usar os gráficos, tá vendo aqui, ó?
[06:09 - 06:10] Não usar os gráficos de campanha.
[06:11 - 06:15] Lembra que eu comentei com vocês que o maior problema do Maltic são os gráficos, né, de desempenho,
[06:16 - 06:17] pra ele poder montar esse gráfico aqui, ó?
[06:17 - 06:19] Isso aqui é treta pra Maltic poder fazer.
[06:20 - 06:22] Um Maltic grande, no Maltic pequeno, não.
[06:23 - 06:24] Mas eu posso vir aqui e desabilitar, né?
[06:24 - 06:25] Então, quer dizer o quê?
[06:25 - 06:31] Quando eu desabilito, eu tô informando pro Maltic que eu não quero que ele faça essa contagem aqui.
[06:32 - 06:36] Ele vai fazer uma vez e ele vai respeitar aquele meu cash lá.
[06:37 - 06:42] Ah, eu coloquei no cash, que é pra fazer de 10 em 10 horas, por exemplo, de uma em uma hora, por exemplo.
[06:43 - 06:45] Ele vai respeitar aquele cash.
[06:45 - 06:47] Então, eu posso abrir a campanha agora, fechar, abrir de novo.
[06:48 - 06:51] Ele não tá indo no banco contar, ele tá usando a informação que ele já tem.
[06:52 - 06:53] Até que chega uma hora que ela expira.
[06:54 - 07:00] Então, assim, no Maltic grande, é importante você marcar esse cara como não.
[07:01 - 07:04] No Maltic pequeno, você pode vir aqui e pôr como sim.
[07:04 - 07:09] No Maltic grande, né, aí sim, tanto faz esse Maltic grande ou não, né?
[07:09 - 07:12] Que é você vir aqui, ó, e permitir que tenha um filtro aqui, ó.
[07:12 - 07:13] Tá vendo esse fio de data aqui, ó?
[07:14 - 07:17] Esse filtrinho aqui, você pode vir aqui e desabilitar ele, ó.
[07:18 - 07:21] Se você quer que tenha ou não tenha um filtrinho de data ali.
[07:21 - 07:25] Mas, assim, esse do Sumare Statistics, ele é específico do Maltic 4.
[07:25 - 07:30] E ele vai ajudar você nesse sentido de você evitar que toda vez que abrir uma campanha,
[07:30 - 07:32] ele tenha que contar tudo na campanha.
[07:32 - 07:34] Ele não vai mais ficar contando na campanha, entendeu?
[07:34 - 07:39] Então, é uma bobeirinha que tem ali, mas que tem uma boa praticidade aí.
[07:41 - 07:43] E aí, a gente chega nas configurações de e-mail,
[07:43 - 07:46] que eu acho que são as configurações mais importantes do Maltic, né?
[07:46 - 07:47] Essas configurações aqui, ó.
[07:47 - 07:51] Então, aqui, acho que todo mundo já configurou essa tela, né?
[07:51 - 07:52] Você vai pôr o seu nome de remetente.
[07:53 - 07:55] Você vai pôr o endereço de remetente.
[07:56 - 07:58] Esse e-mail para a resposta é o seguinte.
[07:58 - 08:02] Às vezes você manda um e-mail, eu mando lá luiz.partic.com
[08:02 - 08:07] e quem responder, eu quero que caia no meu help aqui, no meu suporte.
[08:08 - 08:11] Então, você vem aqui e coloca help.partic.com.
[08:11 - 08:17] Então, você vai mandar o e-mail como Luiz, mas se alguém responder, é o help que vai responder.
[08:18 - 08:19] É um Frankenstein.
[08:19 - 08:21] Dificilmente, também, você vai querer fazer isso daí, né?
[08:21 - 08:23] Quem mandou o que quer receber a resposta, né?
[08:23 - 08:26] Mas é possível fazer isso aqui, né, gente?
[08:26 - 08:28] Você mudar o endereço aí que vai receber a resposta.
[08:29 - 08:33] Sei lá, alguém que fala assim, ah, um político, por exemplo.
[08:33 - 08:37] O e-mail vai com o nome dele, mas responde para o assessor.
[08:37 - 08:38] Beleza.
[08:38 - 08:38] Entendeu?
[08:39 - 08:41] Imaginando um caso disso daí, né?
[08:41 - 08:42] Mas seria mais ou menos isso daí.
[08:43 - 08:46] Aqui também, ó, é o caminho do bounce.
[08:48 - 08:51] Esse caminho do bounce aqui, é...
[08:51 - 08:56] Alguns poucos provedores, quando dá um bounce, ele retorna o e-mail para você.
[08:56 - 09:01] Ele te manda o e-mail de volta e fala, olha, você tentou mandar o e-mail para o Luiz, mas o Luiz não existe.
[09:02 - 09:04] Está cada vez mais em desuso isso daí, né?
[09:04 - 09:06] Esse e-mail de retorno.
[09:07 - 09:09] Então, assim, geralmente vai vir para o e-mail que mandou.
[09:10 - 09:14] Aqui você pode vir aqui e falar assim, ó, se der problema, manda para o Vinícius.
[09:15 - 09:16] Os e-mails que falhar.
[09:18 - 09:22] Geralmente, pessoal, assim, algum uso também desse cenário aqui é o seguinte, né?
[09:22 - 09:24] Como eu disse, poucos vão mandar.
[09:25 - 09:31] Mas você vai poder receber lá, eu fui mandar um e-mail para o Thiago, Thiago Lourenço, arroba GMAO.
[09:31 - 09:35] Aí ele vai para o GMAO, GMAO fala, opa, não tem Thiago aqui.
[09:35 - 09:36] O e-mail volta.
[09:37 - 09:40] Aí eu vou poder olhar para, nossa, tentou mandar para GMAO, é GMAO.
[09:41 - 09:45] Eu venho aqui no Maltic e arrumo o contato dele e continuo mandando daí, entendeu?
[09:45 - 09:48] Assim, um dos poucos casos que seria útil isso daqui.
[09:49 - 09:52] Mas, geralmente, você vai deixar esse cara aqui em branco, esse cara aqui em branco,
[09:53 - 09:55] para quando tiver uma resposta, venha para quem mandou o e-mail.
[09:56 - 10:01] Então, é uma configuração que tem aqui, mas que geralmente você não preenche ela.
[10:03 - 10:08] Aqui, a gente vai configurar os provedores de SMTP do Maltic.
[10:09 - 10:14] O Maltic 3 e também o Maltic 4 já tem aqui a opção do Amazon SES API.
[10:15 - 10:19] Então, você tem o Amazon SES SMTP e o Amazon SES API.
[10:20 - 10:22] O Elastic E-mail também vai por API.
[10:23 - 10:29] Aqui, o SMTP do SendGrid também tem API do SendGrid.
[10:29 - 10:34] Qual que é a diferença, pessoal, de você usar um SMTP e usar uma API?
[10:36 - 10:39] Tem provedor que bloqueia o SMTP.
[10:39 - 10:43] Ele bloqueia a portinha onde sai o e-mail por SMTP.
[10:44 - 10:46] Então, eu tenho que usar a API.
[10:46 - 10:49] A API nunca se bloqueia a porta dela.
[10:49 - 10:51] É uma requisição HTTP.
[10:52 - 10:56] Então, quem cria conta no DigitalOcean, por exemplo,
[10:57 - 11:01] no DigitalOcean é isso aí, ele bloqueia a conexão de entrada.
[11:01 - 11:02] Então, você não recebe.
[11:03 - 11:07] No Vultor, eu já vi no Vultor algumas VPs,
[11:07 - 11:09] que eu não sei por que, se é por política do Vultor
[11:09 - 11:13] ou se por alguma regrinha que a pessoa sofreu lá,
[11:14 - 11:17] bloqueou até o envio pela porta SMTP.
[11:17 - 11:21] Então, quem estava usando o Amazon SES pela SMTP
[11:21 - 11:25] teve que ir lá e configurar um novo token para poder usar pela API.
[11:26 - 11:27] Senão, o e-mail não saía.
[11:28 - 11:32] Hoje em dia, nos tempos modernos, 2022, que a gente está aqui hoje,
[11:33 - 11:36] eu aconselho você a usar um provedor que te oferece a API.
[11:37 - 11:41] Nem questão de problema com porta, mas é questão de desempenho.
[11:41 - 11:44] O e-mail sai bem mais rápido quando ele sai por API.
[11:45 - 11:48] Por SMTP, pessoal, o SMTP, assim,
[11:49 - 11:52] ele vai abrir uma conexão por vez por IP.
[11:52 - 11:54] Então, como eu tenho um servidor mandando e-mail,
[11:55 - 11:56] eu vou mandar um e-mail de um por um.
[11:57 - 12:00] Então, se eu tenho 100 mil e-mails, vai sair um por um do Maltic.
[12:01 - 12:02] E aí, sai devagar.
[12:03 - 12:04] Porque é assim que o SMTP funciona.
[12:05 - 12:07] Uma máquina abre uma porta de uma outra máquina,
[12:08 - 12:09] manda o e-mail, fecha a porta.
[12:10 - 12:12] A hora que fecha a porta, eu posso ir lá e abrir de novo.
[12:12 - 12:16] E fica nessa, o dia todo, mandando e-mail.
[12:16 - 12:20] Por API, eu consigo mandar uma pancada de e-mail por vez,
[12:20 - 12:23] 50 e-mails por vez, 100 e-mails por vez.
[12:23 - 12:25] Então, ao invés de eu ficar mandando um por um por segundo,
[12:26 - 12:29] eu poderia mandar 30 por segundo, 40 por segundo, 50 por segundo,
[12:30 - 12:32] só pelo fato de eu usar a API.
[12:32 - 12:35] Porque ela foi feita para ser mais rápida mesmo.
[12:36 - 12:41] Então, assim, eu aconselho, quem usa SendGrid, Elastic E-mail, Amazon,
[12:42 - 12:43] conecta por API.
[12:43 - 12:46] Você vai ver que os seus e-mails vão sair mais rápido do Maltic.
[12:47 - 12:48] Vai ter uma entrega mais rápida.
[12:49 - 12:52] Por SMTP, não é errado, não é ruim.
[12:53 - 12:55] Mas é um protocolo que já é antigo.
[12:55 - 12:57] Já é uma tecnologia que hoje...
[12:57 - 12:59] Hoje em dia eu tenho API que me resolve ela.
[12:59 - 13:03] Então, eu prefiro usar uma tecnologia mais nova nesse sentido.
[13:03 - 13:07] Se você está usando aqui, por exemplo, o Mailjet é por API,
[13:08 - 13:09] o Mandril é por API,
[13:09 - 13:11] esse daqui, o Momento é por API.
[13:12 - 13:12] Agora, você fala assim,
[13:12 - 13:14] Ah, Luiz, eu estou usando aqui um...
[13:14 - 13:16] O SparkPost também é por API.
[13:17 - 13:20] Ah, Luiz, eu estou usando aqui um provedor que não tem API.
[13:20 - 13:21] Beleza, se você vem aqui,
[13:22 - 13:24] Outro servidor SMTP.
[13:25 - 13:27] E aí você vai preencher aqui o endereço do servidor,
[13:27 - 13:29] usuários, a senha do servidor, normal.
[13:29 - 13:31] Só que entenda que quando for por SMTP,
[13:31 - 13:33] vai um por vez.
[13:33 - 13:36] Seu e-mail, ele tem 100 mil e-mails para mandar.
[13:37 - 13:39] Literalmente, ele vai mandar 100 mil,
[13:39 - 13:40] um por vez, esses 100 mil aí.
[13:41 - 13:43] Quando você vai usar por API, por exemplo,
[13:44 - 13:46] o padrão do Malti, que acho que são 25,
[13:47 - 13:49] acho que é 25, 35,
[13:49 - 13:51] é que cada provedor tem um ali.
[13:51 - 13:53] Eu sei que no Amazon 6, o padrão é 14,
[13:54 - 13:56] que é o limite mínimo que a Amazon te dá.
[13:57 - 13:59] Então, assim que você cria uma conta no Amazon 6,
[13:59 - 14:01] ele te dá por padrão 14 e-mails por segundo.
[14:02 - 14:04] Que é o limite mínimo deles.
[14:04 - 14:06] Então, o Malti já é ajustado.
[14:06 - 14:08] Mas assim, você sai de um e-mail por segundo
[14:08 - 14:10] para 14 e-mails por segundo.
[14:11 - 14:14] Para poder ir lá e disparar o seu e-mail mais rápido.
[14:15 - 14:17] Então, assim, a diferença é essa, gente.
[14:17 - 14:18] Um dia eu vou me perguntar,
[14:18 - 14:19] qual é a diferença do SMTP para API?
[14:20 - 14:20] SMTP.
[14:21 - 14:25] Qual é o risco de ter onde está rodando o seu Malti?
[14:25 - 14:28] A sua VPS esteja bloqueada?
[14:28 - 14:29] Quem vai definir isso?
[14:29 - 14:31] Não sou eu, não é o Malti, não é vocês.
[14:32 - 14:33] É o provedor que vocês usam.
[14:33 - 14:36] Então, um belo dia, o DigitalOsh pode falar assim,
[14:36 - 14:38] ó, Rose, cortei aqui o seu SMTP.
[14:40 - 14:42] Ou seja, você não vai mais poder se comunicar
[14:42 - 14:44] com nenhum outro provedor por SMTP.
[14:44 - 14:46] Você vai ter que se comunicar por API.
[14:47 - 14:50] Lógico que o DigitalOsh não vai fazer isso assim do dia para a noite, né?
[14:50 - 14:51] Mas, dando um exemplo, né?
[14:51 - 14:52] Pode ser que um dia aconteça isso.
[14:53 - 14:57] Então, lembre-se que o SMTP, você corre o risco de um bloqueio,
[14:57 - 14:59] por qualquer motivo, e ele é mais lento.
[15:00 - 15:04] A API, você não corre risco de bloqueio, e ela é mais rápida, né?
[15:04 - 15:06] Então, assim, é um...
[15:06 - 15:09] Acredito que com um tempo, o Malti vai deixar um tempo aqui o SMTP, né?
[15:09 - 15:11] Por questão de compatibilidade, né?
[15:12 - 15:16] Mas, assim, a tendência mesmo é que vocês sempre usem a API.
[15:17 - 15:17] Beleza?
[15:18 - 15:19] Ela é mais...
[15:19 - 15:21] Ela é mais...
[15:21 - 15:22] É, mais moderna, né?
[15:22 - 15:24] É uma tecnologia mais abrangente, né?
[15:26 - 15:28] Pessoal, alguns provedores...
[15:28 - 15:29] Luiz, o que significa?
[15:30 - 15:31] Pode falar.
[15:33 - 15:34] O que significa a API?
[15:34 - 15:35] Oi?
[15:36 - 15:37] Não ouviu.
[15:37 - 15:38] O que significa a API?
[15:41 - 15:43] API, o que significa?
[15:43 - 15:47] API, Rosi, é um endereço que um sistema te dá
[15:47 - 15:50] para que um outro sistema possa se comunicar com ele.
[15:50 - 15:51] Entendendo?
[15:51 - 15:54] Então, vamos supor assim, o Malti que tem um endereço,
[15:54 - 15:55] um endereço de API,
[15:56 - 15:58] que ele permite que outros sistemas venham,
[15:59 - 16:00] se autentiquem, né?
[16:00 - 16:03] Eles forneçam lá um usuário, uma senha para autenticar,
[16:04 - 16:06] e cadastra um novo contato, por exemplo.
[16:07 - 16:08] Então, os programadores, eles criam...
[16:08 - 16:15] Eles vão criar um sisteminha para poder ir lá e injetar um novo lead no Malti pela API.
[16:16 - 16:18] A API de e-mail é a mesma coisa.
[16:18 - 16:21] É um endereço que a Amazon me dá e fala assim,
[16:21 - 16:24] Luiz, você vai pôr o seu usuário e senha
[16:24 - 16:28] e você vai desenvolver um sistema que vai se conectar nesse endereço aqui
[16:28 - 16:29] para poder enviar e-mail.
[16:29 - 16:35] Então, são pontos de entrada que os sistemas têm para que outros sistemas comuniquem com ele.
[16:36 - 16:37] Entendeu?
[16:37 - 16:42] Um sistema que não tem uma API, por exemplo,
[16:42 - 16:44] não tem como automatizar ele, por exemplo.
[16:47 - 16:47] Pode falar.
[16:48 - 16:50] Então, o meu está com uma API da Amazon.
[16:51 - 16:51] Isso.
[16:51 - 16:56] Eu coloco no API, eu tenho que fazer alguma coisa lá?
[16:57 - 16:59] Ou não, já vai direto?
[16:59 - 17:00] O seu já está com uma API?
[17:00 - 17:01] Para trocar.
[17:02 - 17:05] Não, o meu está com só o CES.
[17:06 - 17:07] Só esse daqui, né?
[17:07 - 17:08] Amazon CES.
[17:09 - 17:10] Aqui, ó.
[17:10 - 17:11] Amazon CES.
[17:12 - 17:12] Tem o API.
[17:13 - 17:16] Só com o Amazon CES, ele vai usar o protocolo SMTP.
[17:17 - 17:26] Aí, para poder usar a API, você tem que usar um outro tipo de senha lá na Amazon.
[17:26 - 17:28] Você tem que criar um usuário na Amazon
[17:28 - 17:32] e permitir que esse usuário acesse a API do CES.
[17:32 - 17:33] É um pouco mais complicado de fazer.
[17:34 - 17:37] Mas, assim, no seu caso, Rosa, assim, é...
[17:37 - 17:37] É de novo, né?
[17:37 - 17:41] Assim, o meu mouse que tem 10 mil contatos.
[17:41 - 17:42] Não tem 10 mil contatos.
[17:43 - 17:46] Eu consigo mandar e-mail para esses 10 mil contatos em 3, 4 minutos.
[17:47 - 17:49] Então, assim, eu não preciso de mais tempo que isso.
[17:49 - 17:49] Entendeu, não?
[17:50 - 17:55] Você só vai mesmo precisar usar a API na hora que você quer realmente mandar um e-mail muito rápido.
[17:56 - 17:58] E isso tem uma base grande de contato.
[17:58 - 17:59] Então, você tem dois problemas aí.
[17:59 - 18:02] Muita gente e tem que ser rápido.
[18:02 - 18:03] Entendeu?
[18:03 - 18:07] No seu hoje, Rosa, se está funcionando hoje com o SMTP hoje, pode deixar assim.
[18:08 - 18:09] Para você, não vai ter impacto nenhum.
[18:10 - 18:11] É mais mesmo para quem fala assim,
[18:11 - 18:14] Nossa, Luiz, eu fui mandar um e-mail aqui hoje, demorou uma hora para mandar um e-mail.
[18:14 - 18:16] Ah, 50 mil contatos.
[18:16 - 18:20] Aí, a hora eu falo assim, vamos ter um trabalho aqui então de modificar isso aí.
[18:20 - 18:21] Vamos pôr pela API.
[18:21 - 18:23] Porque pelo menos eu sei que vai sair muito mais rápido.
[18:24 - 18:28] Aí, outra coisa que é importante também da questão da API.
[18:29 - 18:34] Lembra que a gente viu ontem, na aula de ontem, que eu posso criar threads nas campanhas?
[18:34 - 18:36] Eu posso pôr processos paralelos?
[18:36 - 18:38] Eu também posso colocar para mandar e-mail.
[18:39 - 18:45] Quando eu uso a API, eu posso criar vários processos, várias crons para mandar e-mail ao mesmo tempo.
[18:46 - 18:50] Então, assim, se eu fosse um SMTP, eu não conseguiria fazer isso.
[18:50 - 18:52] O SMTP não permite que faça isso.
[18:52 - 18:54] Ele permite uma conexão por vez.
[18:55 - 18:57] Já a API, não.
[18:57 - 18:58] A API são requisições, né?
[18:58 - 19:02] Então, aí, enquanto a Amazon aguentar receber lá, eu estou mandando para ele.
[19:02 - 19:07] No caso assim, Rose, até aí 50 mil contatos,
[19:07 - 19:09] dificilmente você vai ter um problema de lentidão para enviar.
[19:10 - 19:12] Porque até aí é rápido, entendeu?
[19:12 - 19:14] Você só vai começar a perceber mesmo,
[19:14 - 19:18] porque está demorando com uma base muito grande, entendeu?
[19:18 - 19:22] Aí compensa gastar tempo, porque senão vai perder um tempão para configurar a API e não dá nada, entendeu?
[19:24 - 19:28] Agora, assim, a não ser que um dia o digital host te bloqueie.
[19:28 - 19:35] Aí, assim, aí mesmo não tendo uma base grande ou não tendo um envio grande, vai ser forçado a usar a API, entendeu?
[19:35 - 19:41] Mas se você está em dia, você não manda spam, não faz nada de errado, não tem porquê eles te bloquearem, entendeu?
[19:44 - 19:51] Eu uso o Linode para alguns clientes, eu vivo recebendo do Linode lá, mensagem de spam do Linode,
[19:52 - 19:53] do pessoal mandando.
[19:53 - 19:57] Então, se eu corro um risco enorme dele me bloquear, daí se ele me bloquear, eu vou ter que pôr todo mundo na API, entendeu?
[19:58 - 20:01] Mas, assim, é só nesses casos muito específicos mesmo.
[20:02 - 20:09] O meu está escrito assim, aplique alterações na configuração para enviar o e-mail de teste.
[20:10 - 20:11] O que é isso? O que eu tenho que fazer aqui?
[20:12 - 20:14] Ah, não precisa mexer em nada.
[20:14 - 20:16] É que, assim, essa mensagem fica aqui mesmo, ó.
[20:16 - 20:20] É para você poder testar uma conexão, no meu caso, que eu não tenho conexão, né?
[20:21 - 20:22] E ele mandar o teste.
[20:22 - 20:28] Ele vai mandar um e-mail teste123 para você, para ver se o usuário sem, se você colocou, está certo, tudo isso aí, entendeu?
[20:28 - 20:30] Se é possível se comunicar.
[20:31 - 20:34] Se der alguma falha, aqui no meu aqui, por exemplo, o meu está tudo errado aqui, né?
[20:35 - 20:36] Esse mount que o meu não tem é CMTP.
[20:37 - 20:40] Ele deu erro aqui, ó, ele fica vermelhinho aqui, assim, ó.
[20:40 - 20:45] Se ele ficar assim, ó, se você apertar testar, e você apertar enviar e-mail de teste,
[20:46 - 20:48] e der essa mensagem aqui, ó, é que tem configuração errada.
[20:48 - 20:51] Aí tem que olhar que problema que pode ser, entendeu?
[20:52 - 20:56] Não, meu, deu sucesso, mas aí deu esse erro embaixo aqui.
[20:56 - 21:00] Não, não, mas essa mensagem aqui, ela aparece mesmo, ela é padrãozinho para aparecer mesmo.
[21:00 - 21:01] Essa última aqui, né, ó.
[21:01 - 21:05] Aplica alterações na configuração para enviar um e-mail de teste.
[21:06 - 21:09] Ela aparece mesmo, não tem nada de mais, não.
[21:09 - 21:10] Ela é fixa ali.
[21:11 - 21:13] É essa que não pode aparecer, que nem apareceu na minha aqui, ó.
[21:13 - 21:15] É uma mensagem aqui em cima.
[21:17 - 21:18] Ah, tá.
[21:19 - 21:25] Aí, pessoal, tem uma outra opção também aqui, ó, que é como que o e-mail vai ser processado.
[21:25 - 21:28] O Maltico tem o envio imediato e tem a tal fila.
[21:30 - 21:36] O e-mail, o envio imediato, ele só é recomendado caso você tenha uma base muito pequena.
[21:37 - 21:39] Então, ah, Luiz, eu vou mandar 200 e-mails.
[21:40 - 21:40] Por quê?
[21:40 - 21:41] Porque eu uso muito a memória.
[21:42 - 21:47] Então, assim, geralmente dá problema quando você usa o envio imediato.
[21:47 - 21:52] A não ser que você tenha uma máquina muito bem configurada mesmo para aguentar um volume grande de dados, né.
[21:52 - 21:56] Por exemplo, na PowerTik, por exemplo, os nossos Maltics, eles rodam com 2 GB no PHP.
[21:57 - 22:00] Porque eu tenho um monte de cliente que vem aqui e muda para o imediato.
[22:00 - 22:03] Então, eu já deixei configurado lá para usar bastante memória.
[22:04 - 22:06] Mas, mesmo assim, ainda pode acontecer de dar erro.
[22:07 - 22:13] Porque, assim, aqui no modo imediato, ele vai fazer um buffer e vai disparando.
[22:13 - 22:15] Então, assim, a chance de dar erro ali é enorme.
[22:16 - 22:18] O que o Maltic fez para resolver esse problema?
[22:19 - 22:20] Ele colocou em fila.
[22:20 - 22:23] Então, ao invés do Maltic estar usando a minha memória para poder mandar um e-mail,
[22:24 - 22:28] ele vai pegar um e-mail para o Vinicius, vai criar um arquivinho na pastinha do Spoo.
[22:28 - 22:30] Ele chama essa pasta de Spoo.
[22:30 - 22:33] Ele pega a Rose, cria uma pastinha para a Rose.
[22:33 - 22:35] pega o Tiago, cria uma pastinha para o Tiago.
[22:36 - 22:39] Tem uma outra Chrome que vai lá e pega esses cards e fica enviando.
[22:40 - 22:42] Então, eu diminuo o recurso da minha máquina
[22:42 - 22:47] e eu corro muito menos risco de dar um pau, dar um bug ali na hora de fazer esse envio.
[22:48 - 22:50] Porque eu estou criando um passo a passo,
[22:51 - 22:55] vamos dizer assim, um passo a passo, um procedimento em etapas
[22:55 - 22:57] para evitar problemas.
[22:57 - 23:01] Se eu fizesse numa vez só, correria muito risco de dar um problema.
[23:02 - 23:03] Então, por exemplo, assim,
[23:03 - 23:07] eu fui mandar um e-mail e por algum motivo a Amazon reclamou.
[23:07 - 23:10] Sei lá, o servidor dela caiu, dando um exemplo absurdo assim.
[23:11 - 23:16] Se eu for no modo imediato, esse aí não tem tentativa de novo.
[23:16 - 23:18] Tentou mandar, não conseguiu, ele parou.
[23:19 - 23:20] Se estiver no modo imediato.
[23:20 - 23:24] Se estiver no modo em fila, ele fica ali tentando mandar e-mail.
[23:24 - 23:28] Tipo, da campanha que eu falei pra você, da campanha, fica tentando reexecutar.
[23:28 - 23:30] Na fila, ele também fica tentando executar.
[23:31 - 23:35] Então, assim, é muito mais seguro, em termos técnicos,
[23:35 - 23:40] você usar a fila pra mandar e-mail, do que usar o modo imediato.
[23:40 - 23:43] Por questão de erro de memória, erro do PHP.
[23:44 - 23:45] Vamos supor, desligou o servidor na hora.
[23:45 - 23:48] Se ele estivesse em fila, beleza, os arquivos continuam lá.
[23:49 - 23:52] Assim que você ligar de novo ele, ele continua mandando.
[23:52 - 23:54] Se está no modo imediato, se você falar, desligar o servidor,
[23:55 - 23:56] aquele envio só perdeu.
[23:57 - 23:58] Ele não tem recuperação, entendeu?
[23:59 - 24:05] Então, assim, o Mautico tende a tirar o modo imediato em algum momento.
[24:05 - 24:07] Ficar só ali o modo fila mesmo, né?
[24:07 - 24:11] Por questão também de segurança, de você ter a segurança
[24:11 - 24:15] que ele vai usar a melhor opção possível pra mandar o e-mail, né?
[24:16 - 24:17] Caso aconteça algum problema.
[24:18 - 24:21] Caiu aqui, caiu lá, caiu o meu mais que ele, sei lá.
[24:21 - 24:22] Travou tudo.
[24:22 - 24:25] No modo fila, você não perde nada.
[24:26 - 24:27] Na hora que você ligar o servidor de novo,
[24:27 - 24:31] ele continua gerando os arquivos e continua disparando esses e-mails.
[24:31 - 24:33] No modo imediato, acabou.
[24:33 - 24:36] Ele não sabe, você não sabe se mandou ou se não mandou.
[24:37 - 24:39] Pelo modo fila, é só olhar na pastinha.
[24:39 - 24:41] A pastinha está cheia, então não mandou.
[24:41 - 24:44] No modo fila, não tem nem como descobrir se ele mandou ou não.
[24:45 - 24:47] Porque roda uma memória ali, não faz log, não faz nada.
[24:47 - 24:52] Então, assim, por padrão, gente, tentar o máximo possível configurar o seu Maltic,
[24:52 - 24:53] é só marcar aqui, ó, fila.
[24:54 - 24:55] É só fazer isso, né?
[24:55 - 24:58] O modo imediato, eu realmente não recomendo, assim.
[24:59 - 25:02] Eu tive muito pouco sucesso com ele ao longo do tempo eu utilizando.
[25:03 - 25:06] A não ser que fosse realmente o Maltic muito pequeno.
[25:07 - 25:10] Então, assim, não recomendo.
[25:11 - 25:14] Aqui, ó, tem algumas opções também que são interessantes, ó.
[25:16 - 25:19] Mas eu também recomendo que vocês deixem o padrão.
[25:20 - 25:22] O padrão do Maltic é muito bom, esse padrão aqui.
[25:22 - 25:26] Mas, como tem gente, eu tenho certeza que o Vinícius é um cara que gosta de customizar tudo.
[25:27 - 25:29] Você pode vir aqui e colocar, ó.
[25:30 - 25:33] Limite de mensagens para o processamento da fila.
[25:33 - 25:40] Defina o número máximo de mensagens a serem enviadas em um momento durante a fila.
[25:40 - 25:42] Por padrão, todas as mensagens são processadas.
[25:43 - 25:44] Imagina o seguinte, pessoal.
[25:44 - 25:46] A Chrome vai rodar.
[25:46 - 25:48] Eu tenho mil arquivos na pastinha que ele tem que mandar.
[25:49 - 25:50] A Chrome vai rodar.
[25:50 - 25:54] Se eu deixar em branco aqui, ó, ele vai pegar todos os mil e vai enviar.
[25:56 - 25:59] Mas vamos supor que eu estou num processo de aquecimento de IP.
[25:59 - 26:00] Então, eu não quero...
[26:00 - 26:03] Eu quero que dispare todos aqueles e-mails ali.
[26:03 - 26:05] Mas eu quero que ele vá a conta gotas.
[26:05 - 26:09] Deixa o Maltic se divertir mandando e-mail o dia inteiro ali.
[26:09 - 26:12] Então, eu posso falar assim, nossa, eu tenho mil e-mails, eu vou pôr 10 aqui.
[26:12 - 26:14] Então, ele pega 10 e-mails e manda.
[26:15 - 26:15] Aí, espera...
[26:15 - 26:18] A próxima vez que eu rodar a Chrome, ele pega mais 10 e manda.
[26:19 - 26:23] A próxima vez que eu rodar a Chrome, ele pega até aquela pasta acabar, até os mil e-mails acabarem.
[26:24 - 26:28] Então, sim, geralmente, quem está trocando de IP, quem troca de provedor,
[26:28 - 26:30] quem está começando um Maltic novo,
[26:30 - 26:34] geralmente vem aqui e você põe ali um valorzinho pequeno mesmo,
[26:34 - 26:36] que é para o Maltic ir aos pouquinhos mandando.
[26:37 - 26:39] Depois de uma semana, duas semanas...
[26:39 - 26:42] Nossa, Luiz, eu mandei aqui cinco newsletters para a galera
[26:42 - 26:45] e foi no conta gota mesmo, assim, ó.
[26:45 - 26:49] Então, a gente pode considerar que você fez um aquecimento de IP.
[26:50 - 26:51] Você foi aos pouquinhos,
[26:51 - 26:54] os provedores foram recebendo seus e-mails aos poucos.
[26:55 - 26:56] Agora, você pode vir aqui e deixar em branco.
[26:56 - 26:58] No próximo envio, ele dispara tudo de uma vez.
[26:59 - 27:04] Então, assim, vai de como você quer configurar, calibrar o seu Maltic, vamos dizer assim.
[27:05 - 27:08] Por padrão, gente, a maioria dos casos fica em branco.
[27:08 - 27:11] Você quer mesmo disparar esse e-mail de uma vez.
[27:12 - 27:13] Mas, de novo, né?
[27:13 - 27:16] Cada caso é um caso, cada Maltic é um Maltic diferente.
[27:16 - 27:17] Vamos supor que você fosse assim,
[27:17 - 27:18] Ah, Luiz, eu vou mandar com uma base muito grande
[27:18 - 27:21] e eu quero realmente que vá aos poucos.
[27:22 - 27:24] Eu quero que esse e-mail vá saindo ao longo do dia.
[27:24 - 27:26] Eu não quero que todo mundo receba de uma vez.
[27:26 - 27:28] Eu não quero que tenha muito tráfego no meu site.
[27:28 - 27:30] Então, eu não quero chamar todo mundo ao mesmo tempo.
[27:31 - 27:33] Eu vou chamar alguém às nomes, eu vou chamar alguém à meia-noite, entendeu?
[27:33 - 27:37] Então, assim, o Maltic vai, toda vez que eu rodar a Chrome,
[27:37 - 27:39] ele vai pegar X e-mails ali e vai disparar.
[27:40 - 27:43] Então, assim, é interessante saber que isso aqui é legal de usar, né?
[27:43 - 27:45] Nesse momento de aquecimento de IP.
[27:46 - 27:49] Você tem lá uma base de 20 mil contatos
[27:49 - 27:52] e você configura um e-mail para esses 20 mil contatos
[27:52 - 27:55] e configura aqui 20, por exemplo.
[27:56 - 27:57] Vai sair de 20 e 20.
[27:57 - 27:59] Vai ter que rodar mil vezes a Chrome
[27:59 - 28:01] para poder disparar todos os e-mails, né?
[28:01 - 28:03] Talvez fique uma semana rodando aí.
[28:03 - 28:05] para poder disparar todos os e-mails aí.
[28:06 - 28:07] Mas é essa a ideia.
[28:07 - 28:09] É realmente sair aos poucos.
[28:09 - 28:11] Então, vai da estratégia de cada um, né?
[28:11 - 28:13] Vai de como que vocês...
[28:13 - 28:14] Tem gente que configura, por exemplo,
[28:15 - 28:17] Chrome para rodar só em horário comercial.
[28:18 - 28:19] Você vai lá na Chrome
[28:19 - 28:22] e modifica lá para rodar das 8 às 18 horas.
[28:23 - 28:24] Por exemplo, está na roda de 10 a 10 minutos,
[28:25 - 28:25] não roda de noite.
[28:26 - 28:27] Então, mesmo esquema.
[28:27 - 28:28] Ele vai mandar e-mail,
[28:28 - 28:30] mas quando for 6 e 1,
[28:30 - 28:31] ele para de mandar e-mail.
[28:32 - 28:33] Amanhã ele vai mandar e-mail de novo.
[28:34 - 28:35] Então, assim, é assim que a gente trabalha
[28:35 - 28:38] para poder fazer o mouse funcionar no modo conta-gutas, né?
[28:38 - 28:40] Uma comunicação permanente.
[28:40 - 28:42] Você está o tempo todo mandando e-mail
[28:42 - 28:45] e você não quer chamar todo mundo de uma vez.
[28:45 - 28:46] Você quer ir realmente...
[28:46 - 28:48] Eu já usei bastante, pessoal, assim,
[28:48 - 28:49] na Power Tic aqui,
[28:49 - 28:50] porque...
[28:50 - 28:51] Para fazer live, por exemplo, né?
[28:52 - 28:54] Às vezes eu não capo todo mundo da live.
[28:55 - 28:58] Então, assim, a gente vai dividindo mesmo o procedimento aí.
[28:58 - 28:59] Quem assistir depois,
[28:59 - 29:01] quem receber depois o e-mail cai na gravação.
[29:02 - 29:02] Entendeu?
[29:03 - 29:05] Então, assim, é comum usar, né?
[29:05 - 29:07] Nesse processo de você fazer o aquecimento.
[29:08 - 29:10] Caso você não queira fazer o aquecimento,
[29:10 - 29:11] então não compensa por isso daqui.
[29:11 - 29:12] Você vai dar um tiro no pé.
[29:13 - 29:14] Ah, Luiz, a Rosa, Luiz,
[29:14 - 29:16] eu tenho aqui mil contatos.
[29:16 - 29:18] Eu quero que os mil recebam agora.
[29:18 - 29:19] Deixe em branco.
[29:20 - 29:21] Agora você pode configurar, Rosa,
[29:21 - 29:23] para poder sair de 10 em 10.
[29:23 - 29:25] Então, a Cron rodou,
[29:25 - 29:26] manda para 10.
[29:26 - 29:27] Daqui a 10 minutinhos,
[29:27 - 29:28] a Cron roda de novo,
[29:28 - 29:29] manda para mais 10.
[29:29 - 29:30] Até a noite,
[29:30 - 29:31] mandou os mil.
[29:32 - 29:34] Aí você vai sempre em fatias.
[29:35 - 29:36] Depende aí da sua estratégia.
[29:37 - 29:38] Aqui, ó,
[29:38 - 29:40] tem uma...
[29:40 - 29:41] Outra opção que é legal,
[29:41 - 29:42] que é assim,
[29:43 - 29:43] o Maltic,
[29:43 - 29:44] quando ele for mandar um e-mail
[29:44 - 29:45] que está na fila,
[29:46 - 29:47] e-mail que está na fila,
[29:47 - 29:48] é assim,
[29:48 - 29:49] ele tentou mandar,
[29:49 - 29:50] não conseguiu.
[29:50 - 29:52] O provedor reclamou.
[29:52 - 29:53] Enfim,
[29:53 - 29:54] algum motivo,
[29:54 - 29:55] não deu para enviar aquele e-mail ali.
[29:56 - 29:57] E-mail que está na fila.
[29:58 - 29:59] Eu posso colocar aqui, ó,
[29:59 - 30:00] um tempo,
[30:00 - 30:01] em segundos,
[30:02 - 30:03] que o Maltic vai esperar
[30:03 - 30:05] para pegar aquele arquivo de novo.
[30:06 - 30:07] Então,
[30:07 - 30:08] ele tentou mandar um e-mail
[30:08 - 30:08] para o Vinicius agora.
[30:09 - 30:10] O servidor do Vinicius falou assim,
[30:10 - 30:11] a Luiz,
[30:11 - 30:12] eu não quero receber e-mail seu agora.
[30:13 - 30:14] Já mandou muito e-mail para mim hoje.
[30:15 - 30:16] ele vai esperar 900 segundos
[30:16 - 30:19] até mandar o e-mail de novo para o Vinicius.
[30:19 - 30:20] Esse e-mail aí.
[30:21 - 30:22] E aqui eu estou falando para ele, ó,
[30:22 - 30:23] que se o e-mail ficar
[30:23 - 30:26] mais de 1.800 segundos na fila,
[30:27 - 30:28] eu quero que ele exclua esse e-mail.
[30:29 - 30:30] Porque daí já não vale mais,
[30:30 - 30:31] eu não quero mais que mande mesmo.
[30:32 - 30:33] Então, sim,
[30:33 - 30:34] isso aqui, pessoal,
[30:34 - 30:36] é menos usado do que o de cima ali, né,
[30:36 - 30:38] na questão do limite de mensagem.
[30:38 - 30:40] Mas entenda que o Maltic tem esse controle.
[30:41 - 30:41] Travou,
[30:42 - 30:44] e você pode configurar
[30:44 - 30:46] quanto tempo ele vai tentando mandar,
[30:47 - 30:48] e de chegar num tempo limite,
[30:49 - 30:50] ele apaga o e-mail
[30:50 - 30:51] e não tenta mais mandar para aquele cara.
[30:52 - 30:54] Isso aqui eu nunca usei, tá?
[30:54 - 30:55] Isso aqui eu deixo padrão ali mesmo,
[30:55 - 30:56] nunca usei na minha vida isso aqui.
[30:57 - 31:00] Mas eu entendo que ele tem uma aplicação, né?
[31:00 - 31:00] Por exemplo, assim,
[31:00 - 31:03] uma pessoa que vai fazer uma promoção hoje.
[31:04 - 31:05] E vou espirrar só um minutinho.
[31:08 - 31:11] Nossa, tô vendo a poeira subir na janela aqui, ó.
[31:12 - 31:16] A pessoa vai ter uma promoção hoje às duas horas.
[31:17 - 31:19] Mandou e-mail às nove.
[31:19 - 31:21] Ó, chegou meio-dia, não deu?
[31:21 - 31:22] Não precisa mandar mais,
[31:22 - 31:24] porque daí quem recebeu, recebeu.
[31:24 - 31:25] Então, assim,
[31:25 - 31:26] tem uma aplicação, né?
[31:26 - 31:27] Eu geralmente não uso.
[31:29 - 31:29] E aí, pessoal,
[31:29 - 31:31] tem uma outra opção aqui, ó.
[31:31 - 31:33] Para a gente finalizar aqui
[31:33 - 31:34] essa tela de configurações aqui,
[31:35 - 31:38] que é a regra de frequência de envio.
[31:38 - 31:41] Isso aqui também é uma pegadinha enorme
[31:41 - 31:42] nos Maltes por aí.
[31:44 - 31:45] Alguém sabe o que funciona isso aqui?
[31:46 - 31:46] Algum de vocês?
[31:46 - 31:48] E, ó, o Custórico já usa há bastante tempo,
[31:48 - 31:49] o Vinícius.
[31:51 - 31:52] Quem sabe o que funciona?
[31:54 - 31:55] A Sarah deve saber.
[31:55 - 31:56] Você sabe, né, Sarah?
[31:57 - 31:59] Olha só a armadilha.
[31:59 - 32:01] Vamos supor que a Rosa fala assim,
[32:01 - 32:03] Luiz, eu tenho cinco departamentos aqui
[32:03 - 32:05] que mandam e-mail.
[32:05 - 32:07] E eu não controlo eles.
[32:07 - 32:09] Eu sei que a hora que a Sarah quiser,
[32:09 - 32:11] a Sarah vai abrir o Maltes e mandar o e-mail.
[32:12 - 32:13] A hora que o Vinícius quiser,
[32:13 - 32:14] ele vai abrir e vai mandar o e-mail.
[32:15 - 32:17] A Sarah manda o e-mail falando de plug-in,
[32:17 - 32:19] o Vinícius manda o e-mail falando do artigo do blog.
[32:19 - 32:21] Então, assim, eu tenho muita gente mexendo
[32:21 - 32:22] no meu Maltes,
[32:22 - 32:23] que eu não consigo controlar isso aí deles.
[32:24 - 32:25] Você pode vir aqui e falar para o Maltes o seguinte,
[32:26 - 32:26] Maltes,
[32:26 - 32:31] não mande mais do que três e-mails por dia
[32:31 - 32:32] para o contato.
[32:33 - 32:34] Então, se o Vinícius entrou,
[32:35 - 32:35] mandou,
[32:35 - 32:36] foi,
[32:37 - 32:38] a Sarah entrou,
[32:38 - 32:39] mandou,
[32:39 - 32:39] foi,
[32:40 - 32:40] o Tiago foi,
[32:41 - 32:41] mandou,
[32:41 - 32:41] foi,
[32:42 - 32:43] a hora que a Rosa logar no Maltes,
[32:43 - 32:45] montar um e-mail e disparar para a base,
[32:45 - 32:46] o Maltes vai falar assim,
[32:46 - 32:46] opa,
[32:47 - 32:49] eu vou segurar isso aqui até amanhã,
[32:50 - 32:52] porque já ultrapassou o limite de hoje.
[32:53 - 32:55] Então, ele reagenda esse e-mail para amanhã.
[32:56 - 32:56] Entendeu?
[32:56 - 32:57] Então, assim,
[32:57 - 32:58] é uma maneira que você tem
[32:58 - 33:01] de fazer com que a sua equipe
[33:01 - 33:03] não sobrecarregue os contatos com o e-mail.
[33:04 - 33:05] Eu não fico o dia inteiro
[33:05 - 33:06] mandando e-mail para os caras ali,
[33:06 - 33:07] que tem gente que, assim,
[33:07 - 33:10] eu tenho até cliente que manda e-mail o dia todo.
[33:10 - 33:11] Assim, eu até dou uns tocos,
[33:11 - 33:13] cara, eu recebi quatro e-mails seus hoje, né?
[33:14 - 33:16] Assim, diferente, é demais, né?
[33:16 - 33:17] Assim, incomoda,
[33:17 - 33:18] entendeu?
[33:18 - 33:19] Eu não vou sair da lista do cara
[33:19 - 33:20] porque pega mal, né?
[33:20 - 33:22] Mas, assim, incomoda.
[33:22 - 33:24] Então, tem gente que fala assim,
[33:24 - 33:24] ah, Luiz,
[33:24 - 33:26] eu na PowerTik mando dois e-mails por semana,
[33:26 - 33:28] então eu não incomodo ninguém.
[33:28 - 33:30] Mas tem gente que manda mesmo.
[33:30 - 33:31] Assim, ainda mais que a Rosa falou,
[33:31 - 33:31] ah, Luiz,
[33:31 - 33:33] então o rapaz tem que mexe com uma parte.
[33:34 - 33:35] Eu tenho outro rapaz ali
[33:35 - 33:35] que mexe com outra parte.
[33:35 - 33:37] Eu tenho outro que mexe com outra parte.
[33:37 - 33:39] Tem agência que tem quatro,
[33:39 - 33:40] cinco campanhas rodando ao mesmo tempo,
[33:41 - 33:42] no mesmo Maltes que ali.
[33:43 - 33:44] Você pode vir aqui
[33:44 - 33:47] e criar um bloqueio global, né?
[33:47 - 33:48] Então, vamos supor que a pessoa
[33:48 - 33:50] entrou em cinco campanhas diferentes.
[33:50 - 33:53] Você não vai mandar os cinco e-mails para ela.
[33:53 - 33:54] Você vai mandar, no máximo,
[33:54 - 33:55] como configurei aqui, né?
[33:55 - 33:57] Três e-mails hoje, né?
[33:57 - 33:58] E a agenda,
[33:58 - 33:59] ele põe mais um dia na frente
[33:59 - 34:02] para os outros e-mails, né?
[34:02 - 34:03] Para poder dar um espaço
[34:03 - 34:04] para não sobrecarregar a pessoa.
[34:05 - 34:08] Que pode ser aqui em semana e mês, né?
[34:08 - 34:09] Então, você pode falar assim,
[34:09 - 34:11] ah, não quero que mande mais
[34:11 - 34:13] do que dez e-mails por mês.
[34:14 - 34:15] Quem fica muito bravo com você
[34:15 - 34:17] é o povo que cria o e-mail.
[34:17 - 34:20] Porque o e-mail dele não sai, né?
[34:20 - 34:22] Mas, assim, é uma maneira que você tem
[34:22 - 34:24] de proteger a sua reputação, né?
[34:25 - 34:25] Você falar assim,
[34:25 - 34:27] nossa, vamos...
[34:27 - 34:29] Será que eu vou permitir
[34:29 - 34:30] que todo mundo mande e-mail o dia todo?
[34:31 - 34:31] Eu não quero.
[34:31 - 34:34] Eu não quero alagar os meus contatos com o e-mail.
[34:34 - 34:37] O Vinícius perguntou se ele entra na fila.
[34:37 - 34:40] Ele fica agendado no mouse.
[34:40 - 34:43] É um broadcast pendente que fica.
[34:43 - 34:45] Então, ele vai ficar com o reloginho nele.
[34:45 - 34:47] Então, o mouse vai pôr 24 horas nesse e-mail
[34:47 - 34:48] e amanhã ele sai,
[34:49 - 34:49] nesse mesmo horário,
[34:49 - 34:50] mas amanhã ele sai.
[34:51 - 34:51] Entendendo?
[34:52 - 34:53] Então, assim, é...
[34:53 - 34:54] Luiz.
[34:54 - 34:54] Oi?
[34:55 - 34:58] E se for um e-mail urgente, por exemplo?
[34:58 - 34:59] Aí já era.
[34:59 - 35:00] Ele vai levar em consideração
[35:00 - 35:04] se já foram enviados os três anteriores?
[35:06 - 35:07] Só vai mandar amanhã.
[35:07 - 35:10] Isso aqui, Thiago, assim,
[35:10 - 35:13] você vai pôr um número aqui um pouco maior, né?
[35:14 - 35:15] Então, assim,
[35:16 - 35:18] é só mesmo para evitar um caos, vamos dizer.
[35:19 - 35:19] Né?
[35:19 - 35:21] Assim, naquele dia ali,
[35:21 - 35:23] cinco equipes diferentes mandaram e-mail.
[35:24 - 35:25] Você vai...
[35:25 - 35:26] Você só vai...
[35:26 - 35:27] É difícil você chegar nesse limite, né?
[35:27 - 35:30] É difícil mandar cinco e-mails por dia para uma pessoa.
[35:31 - 35:32] Mas, assim, é...
[35:32 - 35:33] Se tiver um urgente...
[35:33 - 35:36] O Mautico não entende o que é urgente e não é urgente.
[35:36 - 35:38] Ele entendeu o que é o quarto e-mail,
[35:38 - 35:39] ele só pode mandar três,
[35:39 - 35:40] ele vai mandar só amanhã.
[35:41 - 35:41] Entendeu?
[35:42 - 35:43] Então, assim,
[35:43 - 35:45] é mais um bloqueio mesmo, assim,
[35:45 - 35:47] uma travinha que você põe
[35:47 - 35:48] para evitar um caso absurdo.
[35:48 - 35:49] Entendeu?
[35:50 - 35:52] Mas isso daí também para e-mails de broadcast
[35:52 - 35:54] ou só campanhas?
[35:54 - 35:54] Para tudo.
[35:54 - 35:55] Qualquer e-mail.
[35:55 - 35:57] É global.
[36:00 - 36:00] Então, assim,
[36:00 - 36:01] geralmente você põe...
[36:01 - 36:02] Vai zerar aqui mesmo.
[36:03 - 36:04] Eu gosto de zerar aqui, ó.
[36:05 - 36:06] E vir aqui nesse xizinho aqui, ó.
[36:07 - 36:11] Para ter certeza que o Mautico não quer nada mesmo.
[36:11 - 36:13] Então, eu estou dizendo aqui, ó.
[36:13 - 36:15] Zerei aqui e apertei o xizinho no escolho aqui, ó.
[36:16 - 36:16] Eu falo, ó, Mautico,
[36:16 - 36:18] manda quando já que mandar aí
[36:18 - 36:20] e põe na mão de Deus, né?
[36:20 - 36:22] Só que reclamar, fazer o quê?
[36:24 - 36:26] Mas, assim, o ideal, Thiago,
[36:26 - 36:27] é nunca acontecer isso, né?
[36:27 - 36:29] Assim, o ideal é não acontecer isso.
[36:29 - 36:30] Porque...
[36:30 - 36:31] É seguir as boas práticas, né?
[36:31 - 36:32] É, o problema, assim,
[36:32 - 36:33] o risco que você corre
[36:33 - 36:36] é o cara cancelar a inscrição na lista dele
[36:36 - 36:37] ou, pior, né?
[36:37 - 36:39] Marcar um spam lá em você, entendeu?
[36:40 - 36:42] Então, aqui é mais um bloqueio de segurança
[36:42 - 36:43] que você põe.
[36:43 - 36:46] Então, assim, a ideia é que nunca acione, entendeu?
[36:47 - 36:48] Se um dia acionar,
[36:48 - 36:52] assim, a mensagem maior não é assim,
[36:52 - 36:54] nossa, a mensagem só vai amanhã.
[36:54 - 36:55] A mensagem que é, gente,
[36:56 - 36:57] vão pisar no freio.
[36:57 - 36:58] Tem coisa errada aí, né?
[36:58 - 37:00] Aquele alarme que você põe
[37:00 - 37:01] para que ele nunca toque, entendeu?
[37:01 - 37:02] Se um dia ele tocar,
[37:03 - 37:05] é porque deu uma coisa muito errada mesmo, entendeu?
[37:07 - 37:08] Aí, pessoal,
[37:08 - 37:09] aqui no finalzinho dessa página,
[37:09 - 37:10] dessa tela,
[37:11 - 37:12] antes de a gente fechar aqui,
[37:12 - 37:14] eu tenho as configurações da mensagem,
[37:14 - 37:16] as configurações padrão do e-mail,
[37:16 - 37:18] que também é importante, né?
[37:18 - 37:20] Uma opção que eu tenho aqui, por exemplo,
[37:20 - 37:22] é modificar aquele tokenzinho,
[37:22 - 37:24] ver na web, sabe?
[37:24 - 37:26] Não consegue ver esse e-mail,
[37:26 - 37:27] clica aqui e veja na web.
[37:28 - 37:30] Aí, o Tiago que gosta dos detalhes,
[37:30 - 37:32] aí, Tiago, aqui tem um lance também.
[37:33 - 37:34] Se a pessoa não consegue ver o e-mail,
[37:35 - 37:36] ela tem que ir para a web,
[37:36 - 37:38] é que tem uma coisa muito errada com o seu e-mail.
[37:38 - 37:40] Ela tinha que conseguir ver o e-mail.
[37:41 - 37:42] Entendeu?
[37:42 - 37:43] Então, assim,
[37:43 - 37:44] esse ver na web,
[37:44 - 37:45] ele é uma situação,
[37:47 - 37:47] assim,
[37:47 - 37:48] calamitosa.
[37:49 - 37:50] Como que você vai enxergar
[37:50 - 37:52] o fato do cara clicar no ver na web?
[37:53 - 37:53] Deu tudo errado.
[37:54 - 37:54] Entendeu?
[37:54 - 37:55] Não, alguma coisa está muito errada ali.
[37:56 - 37:58] O cara tem que conseguir ver o e-mail dele
[37:58 - 37:58] sem ser na web.
[37:59 - 37:59] Entendeu?
[37:59 - 38:00] Sem clicar naquele link ali.
[38:01 - 38:02] É mais mesmo...
[38:02 - 38:05] Esse erro seria na formatação do e-mail?
[38:06 - 38:08] É, vamos supor sim, por exemplo.
[38:08 - 38:10] Vou dar um exemplo bem claro para você.
[38:11 - 38:12] Você formatou o e-mail
[38:12 - 38:15] e explicitamente na formatação do e-mail,
[38:16 - 38:18] você colocou as fontes na cor preta.
[38:19 - 38:20] Por padrão,
[38:20 - 38:22] quando a gente quer cor preta,
[38:22 - 38:23] a gente não põe cor nenhuma.
[38:23 - 38:24] O preto já é o padrão.
[38:24 - 38:25] Entendeu?
[38:25 - 38:27] Mas se eu for lá e colocar preto,
[38:27 - 38:27] por exemplo,
[38:28 - 38:30] formatar explicitamente para o preto,
[38:30 - 38:32] eu uso o meu celular no dark mode.
[38:33 - 38:35] A hora que eu abrir o seu e-mail,
[38:35 - 38:36] eu vou ver uma tela preta.
[38:36 - 38:36] Porque assim,
[38:36 - 38:38] o fundo é preto e a letra está preta.
[38:39 - 38:40] Entendi.
[38:40 - 38:41] Entendeu, né?
[38:41 - 38:43] Então, você não põe cor...
[38:43 - 38:45] A cor preta não tem uma cor,
[38:45 - 38:45] ela é padrão,
[38:46 - 38:47] porque quem usa o dark mode,
[38:47 - 38:48] o preto vira branco.
[38:49 - 38:50] Mas no seu caso ali,
[38:50 - 38:50] você fala assim,
[38:50 - 38:51] não, eu não quero que você,
[38:51 - 38:52] o cujo e-mail,
[38:52 - 38:53] mexa na minha cor.
[38:53 - 38:54] Eu estou falando assim,
[38:54 - 38:56] essa cor tem que ser preta.
[38:56 - 38:57] Aí, a hora que eu abrir o seu e-mail,
[38:57 - 38:58] eu não vou ver nada.
[38:59 - 39:00] Entendeu?
[39:00 - 39:01] Não, porque juntou os dois pretos ali.
[39:02 - 39:02] Entendeu?
[39:02 - 39:04] Aí, o cara vai lá e clica no ver na web.
[39:04 - 39:05] Aí, ele vê.
[39:05 - 39:06] Entendeu?
[39:06 - 39:07] Mas assim,
[39:07 - 39:08] dando um exemplo, né?
[39:08 - 39:09] Do que pode dar errado,
[39:09 - 39:10] por exemplo, né?
[39:10 - 39:12] Não carregou imagem.
[39:12 - 39:13] Enfim,
[39:13 - 39:15] ou o seu e-mail quebrou tudo.
[39:15 - 39:15] Sei lá,
[39:15 - 39:16] alguma coisa deu errado ali.
[39:18 - 39:18] Então, sim,
[39:19 - 39:20] eu mal acho que tem isso daqui,
[39:21 - 39:22] porque é uma boa prática ter.
[39:23 - 39:24] Mas, se o cara precisou vir aqui,
[39:25 - 39:27] você tem que fazer uma reflexão.
[39:27 - 39:28] Entendeu?
[39:28 - 39:28] Não.
[39:28 - 39:28] O que está acontecendo?
[39:29 - 39:30] O que que gerou?
[39:30 - 39:31] O que que fez o cara vir aqui?
[39:31 - 39:33] Não era para ele vir aqui.
[39:33 - 39:33] Entendeu?
[39:35 - 39:35] Aqui,
[39:35 - 39:37] o Maltic também tem uma opção,
[39:37 - 39:37] pessoal,
[39:37 - 39:38] que muita gente fala assim,
[39:38 - 39:38] ah, Luiz,
[39:38 - 39:40] não faz sentido nenhum isso aí.
[39:40 - 39:41] Faz muito sentido.
[39:42 - 39:44] Anexar o código de rastreamento
[39:44 - 39:45] no corpo do e-mail.
[39:45 - 39:47] Como que o Maltic
[39:47 - 39:48] rastrei uma abertura?
[39:48 - 39:50] Ele põe uma imagenzinha
[39:50 - 39:52] de um pixelzinho transparente
[39:52 - 39:53] lá no seu e-mail,
[39:53 - 39:54] um gifzinho.
[39:55 - 39:56] A hora que essa imagem é carregada,
[39:57 - 39:57] o Maltic fala assim,
[39:57 - 39:58] opa,
[39:58 - 39:59] o Vinicius abriu.
[40:00 - 40:02] Enquanto essa imagem não for carregada,
[40:02 - 40:04] significa que o e-mail não foi aberto.
[40:05 - 40:06] Esse é o modo como
[40:06 - 40:07] praticamente todos os sistemas
[40:07 - 40:08] de tracking de e-mail
[40:08 - 40:09] funcionam.
[40:09 - 40:10] Ele põe uma imagenzinha lá,
[40:11 - 40:12] carregou a imagem,
[40:12 - 40:14] significa que o e-mail foi aberto.
[40:15 - 40:16] Mas o Maltic permite
[40:16 - 40:16] que você venha aqui
[40:16 - 40:17] e põe como não.
[40:18 - 40:19] Ou seja,
[40:19 - 40:20] eu não quero
[40:20 - 40:22] monitorar a abertura de e-mail.
[40:23 - 40:23] Por que, pessoal?
[40:24 - 40:25] Por questão de lei.
[40:26 - 40:27] Depende do seu público,
[40:27 - 40:29] ou atendo um banco aqui,
[40:29 - 40:31] um banco no Nordeste,
[40:31 - 40:32] que ele não pode
[40:32 - 40:33] monitorar a abertura de e-mail.
[40:33 - 40:34] Ele pode monitorar clique.
[40:35 - 40:36] Ele não pode monitorar a abertura.
[40:36 - 40:39] Por questão de contrato mesmo,
[40:40 - 40:40] ele não pode fazer isso daí.
[40:41 - 40:43] Ele não pode rastrear
[40:43 - 40:44] nesse sentido, entendeu?
[40:44 - 40:45] Porque assim,
[40:45 - 40:47] quando a pessoa clica,
[40:47 - 40:49] ela explicitamente fez
[40:49 - 40:50] uma coisa, né?
[40:50 - 40:51] Ela quis abrir uma página.
[40:52 - 40:53] Agora, quando a pessoa
[40:53 - 40:54] só abre o e-mail,
[40:54 - 40:56] é muito implícito
[40:56 - 40:56] o que ela fez ali.
[40:57 - 40:57] Ela leu o e-mail
[40:57 - 40:58] na inocência, né?
[40:58 - 40:58] Assim,
[40:59 - 41:00] eu não posso rastrear
[41:00 - 41:01] nesse sentido, entendeu?
[41:01 - 41:02] Então, assim,
[41:03 - 41:05] também foi um dos poucos casos
[41:05 - 41:06] que eu vi usar esse daqui.
[41:06 - 41:07] Mas o Maltic,
[41:07 - 41:08] você pode configurar o Maltic
[41:08 - 41:09] para ele não monitorar a abertura.
[41:09 - 41:10] Ele não põe essa imagem lá.
[41:11 - 41:12] Você fica 100%.
[41:12 - 41:14] Você pode colocar um banner
[41:14 - 41:15] no seu site, assim, ó.
[41:16 - 41:17] GDPR Compliance.
[41:17 - 41:17] Não,
[41:18 - 41:19] estou dentro de acordo.
[41:20 - 41:20] Essa emprega
[41:20 - 41:22] segue as normas da GDPR,
[41:23 - 41:24] porque você não monitora
[41:24 - 41:26] a abertura de e-mail,
[41:26 - 41:26] entendeu?
[41:26 - 41:27] Mas assim,
[41:27 - 41:28] aqui no Brasil,
[41:28 - 41:29] a gente vive no Brasil,
[41:29 - 41:30] então o limite não existe,
[41:30 - 41:31] não é verdade?
[41:31 - 41:33] Então, a gente vai marcar,
[41:33 - 41:34] eu vou rastrear mesmo,
[41:34 - 41:34] entendeu?
[41:35 - 41:36] Isso aí, reclamar,
[41:36 - 41:37] eu rastreio de novo, né?
[41:39 - 41:40] E outra coisa também, né?
[41:40 - 41:41] Assim, que...
[41:42 - 41:43] Você pode desabilitar aqui, né?
[41:44 - 41:45] Só que aqui teve um probleminha
[41:45 - 41:46] deles marcar, né?
[41:46 - 41:48] Eu acho que eles inverteram aqui, né?
[41:48 - 41:49] Aqui eu ponho sim,
[41:49 - 41:49] eu ponho não.
[41:50 - 41:51] Eu devia pôr sim e não nos dois, né?
[41:53 - 41:54] Desabilitar o monitoramento
[41:54 - 41:55] das URLs.
[41:55 - 41:58] Eu não só posso desabilitar
[41:58 - 41:59] o fato de registrar a abertura,
[42:00 - 42:01] como também posso desabilitar
[42:01 - 42:04] o fato de não registrar o clique, né?
[42:04 - 42:06] Que assim, aí você vai mandar
[42:06 - 42:07] o e-mail no escuro.
[42:07 - 42:08] Você não sabe se o cara abriu,
[42:08 - 42:09] não sabe se o cara leu,
[42:09 - 42:11] não sabe se o cara clicou, né?
[42:11 - 42:12] Mas assim,
[42:12 - 42:12] de novo, né?
[42:12 - 42:13] Depende das suas regras.
[42:14 - 42:15] Tem uma moda, pessoal,
[42:15 - 42:16] na Europa,
[42:17 - 42:19] até mesmo no Motcom que teve ali,
[42:20 - 42:22] teve uma conversa lá
[42:22 - 42:22] sobre isso daí, né?
[42:22 - 42:23] Lá eles estão usando
[42:23 - 42:24] muitas opções
[42:24 - 42:25] de não monitorar nada.
[42:25 - 42:26] Não monitorar nada.
[42:27 - 42:28] Eles se comunicam
[42:28 - 42:28] sem saber,
[42:28 - 42:29] porque é por causa
[42:29 - 42:30] de leis locais ali.
[42:31 - 42:32] Lá a GDPR
[42:32 - 42:33] pega pesado com eles, né?
[42:33 - 42:34] Aqui com a gente,
[42:34 - 42:35] é, aqui,
[42:35 - 42:36] aqui enquanto ninguém reclamar,
[42:36 - 42:37] não aconteceu.
[42:38 - 42:39] Se você derrubou o cara na área,
[42:39 - 42:40] o juiz não viu,
[42:40 - 42:41] não foi pênalti,
[42:41 - 42:41] não é verdade?
[42:42 - 42:43] Lá não tem isso daí,
[42:43 - 42:44] entendeu?
[42:44 - 42:46] Lá é diferente.
[42:46 - 42:47] Mas assim,
[42:47 - 42:48] entenda que o Malte
[42:48 - 42:49] tem essa opção, tá?
[42:49 - 42:50] Então, se você pegar um cliente,
[42:50 - 42:51] um banco,
[42:51 - 42:51] alguma empresa,
[42:51 - 42:51] fala assim,
[42:51 - 42:52] ó, Luiz,
[42:52 - 42:53] eu não posso monitorar.
[42:53 - 42:54] Eu preciso me comunicar,
[42:54 - 42:55] mas sem monitoramento.
[42:56 - 42:56] Né?
[42:56 - 42:58] Você entenda que o Malte
[42:58 - 42:58] tem a opção aqui.
[42:59 - 43:00] E esse último aqui,
[43:00 - 43:00] que é um,
[43:01 - 43:01] um,
[43:01 - 43:02] quase um,
[43:02 - 43:03] um,
[43:03 - 43:04] um tiro no pé, né?
[43:05 - 43:05] Que é você pegar
[43:05 - 43:06] todas as imagens
[43:06 - 43:07] que tem no corpo do e-mail
[43:07 - 43:09] e converter ela
[43:09 - 43:10] para a base 64
[43:10 - 43:11] e embedar
[43:11 - 43:12] no corpo do e-mail.
[43:12 - 43:13] Por que que não,
[43:13 - 43:13] por que que não pode
[43:13 - 43:14] acontecer isso daí, gente?
[43:14 - 43:16] Porque a pessoa pode optar
[43:16 - 43:17] por não querer ver as imagens.
[43:18 - 43:20] Quem configura o Outlook,
[43:20 - 43:20] algum sistema de e-mail,
[43:21 - 43:21] pode marcar lá,
[43:21 - 43:21] olha,
[43:21 - 43:22] eu não quero que carregue
[43:22 - 43:23] nenhuma imagem.
[43:23 - 43:23] Não quero,
[43:23 - 43:24] não quero que carregue a imagem.
[43:25 - 43:25] Né?
[43:26 - 43:27] Eu conheço uma pessoa
[43:27 - 43:28] que usa meu pai,
[43:28 - 43:29] meu pai usa e-mail
[43:29 - 43:29] sem carregar a imagem.
[43:31 - 43:31] E-mail que ele conhece,
[43:32 - 43:32] ele vai lá
[43:32 - 43:33] e põe para carregar a imagem.
[43:34 - 43:34] Assim,
[43:35 - 43:36] eu tenho que,
[43:36 - 43:37] eu tenho que respeitar isso.
[43:37 - 43:38] A hora que eu marcar
[43:38 - 43:39] isso daqui, ó,
[43:39 - 43:40] a imagem vai fazer
[43:40 - 43:42] parte do corpo do e-mail.
[43:42 - 43:43] É como se ela fosse
[43:43 - 43:44] anexada, né?
[43:44 - 43:45] Ela fosse anexada
[43:45 - 43:46] em line, né?
[43:46 - 43:47] A imagem não é mais
[43:47 - 43:48] num arquivo externo
[43:48 - 43:50] que eu posso bloquear.
[43:50 - 43:51] Ela faz parte do e-mail.
[43:51 - 43:51] Então,
[43:51 - 43:52] não tem como não ver
[43:52 - 43:53] aquela imagem ali.
[43:54 - 43:54] Então,
[43:54 - 43:54] assim,
[43:54 - 43:55] no mundo do e-mail,
[43:56 - 43:58] não é legal fazer isso.
[43:58 - 43:58] Não,
[43:58 - 43:58] assim,
[43:59 - 44:00] não é uma boa prática.
[44:00 - 44:01] Tem provedor
[44:01 - 44:01] que vai reclamar.
[44:02 - 44:02] Né?
[44:02 - 44:02] Então,
[44:02 - 44:03] se eu malte que tem,
[44:03 - 44:04] porque com certeza
[44:04 - 44:05] vai ter alguém
[44:05 - 44:05] que vai querer usar isso daí,
[44:06 - 44:06] né?
[44:06 - 44:07] Ele vai abrir as opções.
[44:07 - 44:08] Mas,
[44:08 - 44:09] assim,
[44:09 - 44:10] pelo amor de Deus,
[44:10 - 44:11] marque não nessa opção.
[44:12 - 44:13] porque pode atrapalhar muito
[44:13 - 44:14] em a sua taxa de entrega,
[44:14 - 44:15] taxa de abertura,
[44:15 - 44:16] reclamação de espanto,
[44:16 - 44:17] isso daí, né?
[44:18 - 44:19] E aqui embaixo,
[44:19 - 44:19] ó,
[44:19 - 44:20] a gente tem as opções
[44:20 - 44:21] do unsubscribe, né?
[44:22 - 44:23] Essa parte aqui, ó,
[44:23 - 44:24] essa parte aqui
[44:24 - 44:25] e essa parte aqui,
[44:25 - 44:26] elas funcionam bem,
[44:26 - 44:27] essas três aqui, ó.
[44:27 - 44:29] Em todas as versões do Maltic,
[44:29 - 44:29] no três,
[44:29 - 44:30] no quatro,
[44:30 - 44:30] no dois,
[44:31 - 44:31] tanto faz.
[44:32 - 44:34] Esses de baixo aqui, ó,
[44:34 - 44:34] no quatro,
[44:35 - 44:36] começou a funcionar melhor.
[44:37 - 44:38] que é quando a pessoa
[44:38 - 44:39] clicar no subscribe,
[44:39 - 44:40] ela poder escolher
[44:40 - 44:41] algumas coisas.
[44:42 - 44:43] Ou ela cancela totalmente
[44:43 - 44:45] o cadastro no seu Maltic,
[44:45 - 44:46] ou ela pode escolher
[44:46 - 44:47] alguns itens
[44:47 - 44:48] que ela não quer receber.
[44:49 - 44:51] O problema, pessoal,
[44:51 - 44:52] de usar essa opção aqui,
[44:53 - 44:54] é que, assim,
[44:54 - 44:55] depende de como que você
[44:55 - 44:56] configura o seu Maltic.
[44:57 - 44:58] Então, imagina que o Vinícius
[44:58 - 44:59] criou um, aqui, ó,
[44:59 - 45:00] se eu vier aqui, ó,
[45:00 - 45:00] cadê?
[45:01 - 45:02] Aqui, ó,
[45:02 - 45:03] mostrar preferências
[45:03 - 45:04] de segmento.
[45:04 - 45:06] Eu vim aqui e marquei sim.
[45:06 - 45:07] Na hora que eu clicar lá
[45:07 - 45:08] em cancelamento,
[45:09 - 45:10] no e-mail,
[45:10 - 45:11] para poder cancelar a inscrição,
[45:11 - 45:12] o Maltic vai abrir a matéria
[45:12 - 45:12] e vai perguntar assim,
[45:12 - 45:13] ó, Luiz,
[45:13 - 45:14] você quer cancelar tudo
[45:14 - 45:16] ou você só quer sair
[45:16 - 45:17] desses segmentos aqui?
[45:18 - 45:19] O Vinícius foi lá
[45:19 - 45:20] e criou um segmento
[45:20 - 45:20] chamado assim, ó,
[45:20 - 45:21] clientes mala.
[45:23 - 45:24] E, putz,
[45:24 - 45:25] a hora que eu olhei lá,
[45:25 - 45:26] eu falei,
[45:26 - 45:26] nossa,
[45:26 - 45:27] eu acho que eu quero sair
[45:27 - 45:28] do clientes mala.
[45:29 - 45:29] Entendeu?
[45:29 - 45:30] Não, vai aparecer lá
[45:30 - 45:30] clientes mala.
[45:31 - 45:31] Entendeu?
[45:32 - 45:32] Então, assim,
[45:33 - 45:34] eu tenho que ficar esperto
[45:34 - 45:34] quando eu obter
[45:34 - 45:35] essas opções aqui,
[45:36 - 45:36] porque ele vai mostrar
[45:36 - 45:38] as coisas para o cliente,
[45:38 - 45:38] né?
[45:39 - 45:39] Então, assim,
[45:39 - 45:41] clientes problema,
[45:41 - 45:42] clientes bomba,
[45:43 - 45:43] entendeu?
[45:43 - 45:44] As vezes segmentos aí
[45:44 - 45:45] vai aparecer para o cara,
[45:46 - 45:47] para o cara optar por ele
[45:47 - 45:48] entrar ou não
[45:48 - 45:48] nesse segmento aí.
[45:49 - 45:50] Então, assim,
[45:50 - 45:50] ficar atento
[45:50 - 45:51] só com essa coisa.
[45:51 - 45:52] Isso aqui, pessoal,
[45:52 - 45:53] é um recurso legal.
[45:54 - 45:54] É legal.
[45:55 - 45:56] Só que, assim,
[45:58 - 46:00] tem gente que usa isso aqui,
[46:00 - 46:00] mas, assim,
[46:01 - 46:01] geralmente,
[46:01 - 46:02] quando o cara não quer,
[46:02 - 46:03] mas quando o cara
[46:03 - 46:04] aperta o cancelar,
[46:04 - 46:06] a mensagem que ele deu
[46:06 - 46:06] é que, assim,
[46:06 - 46:07] ele não quer mesmo.
[46:08 - 46:08] Então,
[46:09 - 46:10] é até bom ter
[46:10 - 46:11] esse cara apertar
[46:11 - 46:11] o cancelar
[46:11 - 46:12] e você não mandar
[46:12 - 46:13] mais e-mail para ele,
[46:13 - 46:14] porque é menos dinheiro
[46:14 - 46:15] que você gasta
[46:15 - 46:16] mandando e-mail para ele,
[46:16 - 46:17] é menos um cara
[46:17 - 46:18] na estatística
[46:18 - 46:18] para atrapalhar
[46:18 - 46:20] a sua taxa de abertura,
[46:20 - 46:20] né?
[46:20 - 46:21] Porque você vai mandar e-mail
[46:21 - 46:21] para ele,
[46:21 - 46:22] ele não vai abrir.
[46:22 - 46:23] E você já percebeu
[46:23 - 46:24] que a relação
[46:24 - 46:25] não está boa mais.
[46:25 - 46:26] Ele já foi para uma tela
[46:26 - 46:27] de cancelar a inscrição.
[46:28 - 46:28] Então, assim,
[46:28 - 46:29] até onde compensa
[46:29 - 46:30] investir tempo ali
[46:30 - 46:31] naquilo ali?
[46:31 - 46:32] Investir,
[46:32 - 46:33] tem que eu digo assim,
[46:33 - 46:35] investir o envio do e-mail.
[46:35 - 46:36] Então, assim,
[46:36 - 46:37] geralmente,
[46:37 - 46:38] geralmente,
[46:39 - 46:40] a gente não usa isso daqui.
[46:40 - 46:41] Mas quem quiser
[46:41 - 46:43] customizar a experiência
[46:43 - 46:43] do contato,
[46:44 - 46:44] dá para você habilitar
[46:44 - 46:45] essas opções aqui, né?
[46:46 - 46:48] Você quer mudar
[46:48 - 46:49] aqui a...
[46:49 - 46:49] Cadê?
[46:49 - 46:52] aqui a frequência.
[46:53 - 46:54] Frequência e segmento.
[46:54 - 46:54] Então,
[46:55 - 46:55] quando o cara apertar
[46:55 - 46:56] lá uma subscribe,
[46:56 - 46:57] o Maus vai mostrar para ele.
[46:58 - 46:58] Você quer receber e-mail
[46:58 - 46:59] de quanto e quantos dias?
[47:00 - 47:00] Ah,
[47:00 - 47:00] eu quero receber
[47:00 - 47:02] dois e-mails por dia
[47:02 - 47:03] ou um por semana.
[47:03 - 47:03] Aquela opção
[47:03 - 47:04] que a gente viu lá.
[47:05 - 47:05] Por contato.
[47:06 - 47:07] Você quer receber e-mail
[47:07 - 47:08] de qual segmento aqui?
[47:08 - 47:08] Ah,
[47:08 - 47:09] eu não quero receber
[47:09 - 47:10] do segmento cliente mala.
[47:11 - 47:12] O de você configurar
[47:12 - 47:13] um broadcast
[47:13 - 47:14] para o cliente mala,
[47:14 - 47:15] esse cara não recebe.
[47:16 - 47:16] Mas se você
[47:16 - 47:18] for mandar um e-mail
[47:18 - 47:18] ou um broadcast
[47:18 - 47:19] para o newsletter,
[47:20 - 47:20] ele recebe.
[47:21 - 47:21] Então,
[47:21 - 47:21] assim,
[47:21 - 47:22] vai de acordo
[47:22 - 47:23] com o que você quer
[47:23 - 47:24] configurar ali,
[47:25 - 47:27] dar de opção
[47:27 - 47:28] de customização
[47:28 - 47:29] para os seus contatos.
[47:30 - 47:31] Beleza?
[47:32 - 47:33] Pegaram bem
[47:33 - 47:33] essa parte aqui
[47:33 - 47:35] da...
[47:35 - 47:37] se o cliente quiser
[47:37 - 47:39] trocar o e-mail,
[47:39 - 47:39] por exemplo,
[47:40 - 47:41] tem como fazer isso?
[47:41 - 47:42] Por exemplo,
[47:42 - 47:43] ele está com o e-mail lá,
[47:43 - 47:44] mas naquela caixa
[47:44 - 47:46] ele não quer mais ficar
[47:46 - 47:47] ou, sei lá,
[47:48 - 47:49] está muito contato,
[47:49 - 47:49] ele quer passar
[47:49 - 47:50] para uma outra,
[47:50 - 47:52] tem como ele editar isso?
[47:53 - 47:54] Por aqui não,
[47:54 - 47:54] Rose.
[47:55 - 47:55] Mas assim,
[47:57 - 47:57] deixa eu pensar
[47:57 - 47:59] na maneira de fazer isso.
[47:59 - 47:59] Poderia fazer isso
[47:59 - 48:00] por API,
[48:00 - 48:01] por exemplo,
[48:02 - 48:02] dar uma tela
[48:02 - 48:03] para ele
[48:03 - 48:04] pôr o e-mail
[48:04 - 48:04] antigo,
[48:04 - 48:05] novo e
[48:05 - 48:07] processava isso
[48:07 - 48:08] pelo N2N,
[48:08 - 48:08] por exemplo,
[48:08 - 48:08] sabe?
[48:09 - 48:09] Mas assim,
[48:10 - 48:10] é legal,
[48:10 - 48:11] uma coisa que é interessante,
[48:11 - 48:11] né?
[48:11 - 48:13] Eu, por exemplo,
[48:13 - 48:14] eu tenho muita newsletter,
[48:14 - 48:14] Rosa,
[48:14 - 48:15] que eu uso da PowerTik,
[48:16 - 48:18] mas o meu Gmail pessoal,
[48:18 - 48:20] eu uso ele como arquivo,
[48:20 - 48:20] assim,
[48:20 - 48:21] eu gosto de guardar lá,
[48:21 - 48:22] sabe?
[48:22 - 48:22] Você falou,
[48:22 - 48:23] eu poderia transferir,
[48:23 - 48:24] né?
[48:24 - 48:25] Essas news que eu recebo
[48:25 - 48:26] de uma,
[48:26 - 48:27] eu poderia pôr na outra,
[48:27 - 48:27] né?
[48:28 - 48:32] Por padrão,
[48:32 - 48:32] ele não tem,
[48:32 - 48:34] mas teria como criar
[48:34 - 48:35] uma solução para isso,
[48:35 - 48:35] entendeu?
[48:36 - 48:36] Nesse sentido.
[48:36 - 48:36] Entendi.
[48:37 - 48:38] Uma outra coisa
[48:38 - 48:39] que o Maltic não tem,
[48:39 - 48:40] e também, assim,
[48:40 - 48:41] é muito discutido
[48:41 - 48:41] na indústria,
[48:42 - 48:43] como uma prática
[48:43 - 48:44] não muito boa,
[48:45 - 48:46] é você poder cadastrar
[48:46 - 48:46] uma outra pessoa
[48:46 - 48:47] para ela receber
[48:47 - 48:48] o e-mail que você recebeu.
[48:49 - 48:50] Encaminhe esse e-mail
[48:50 - 48:51] para um amigo,
[48:51 - 48:52] sabe aquelas opçõezinhas,
[48:53 - 48:53] assim?
[48:53 - 48:54] O Maltic, assim,
[48:54 - 48:55] sempre surgiu lá
[48:55 - 48:56] a opção de ter isso aí,
[48:56 - 48:57] eles sempre negaram.
[48:58 - 48:59] Eles falam que eu estou
[48:59 - 49:00] fazendo um opt-in
[49:00 - 49:01] no nome de terceiro.
[49:02 - 49:03] Então, eu recebi
[49:03 - 49:04] um e-mail
[49:04 - 49:05] e eu vou cadastrar
[49:05 - 49:05] o Vinicius
[49:05 - 49:06] no Maltic do cara também
[49:06 - 49:07] para mandar um e-mail
[49:07 - 49:07] para o Vinicius.
[49:08 - 49:08] E o, assim,
[49:08 - 49:10] o certo é o Vinicius
[49:10 - 49:10] entrar lá e colocar.
[49:11 - 49:12] Então, o seu Maltic
[49:12 - 49:13] não tem por essa questão
[49:13 - 49:15] de dados mesmo,
[49:15 - 49:17] de respeitar os dados aí, né?
[49:17 - 49:18] Aqui no Brasil,
[49:18 - 49:19] a gente vai tudo, né?
[49:19 - 49:20] Aqui a gente manda,
[49:20 - 49:21] sobe arquivo CSV
[49:21 - 49:22] do contato,
[49:22 - 49:23] da permissão
[49:23 - 49:23] para o cara ler
[49:23 - 49:24] todos os meus contatos
[49:24 - 49:26] e manda bala.
[49:26 - 49:27] Não, o Custódio gosta,
[49:27 - 49:27] não é Custódio?
[49:27 - 49:28] Aqui é assim.
[49:28 - 49:29] Aqui é assim que funciona.
[49:30 - 49:30] Mas, assim,
[49:31 - 49:32] no padrão...
[49:32 - 49:38] Aqui é complicado, né?
[49:38 - 49:39] Mas é isso, gente.
[49:39 - 49:40] Amanhã a gente
[49:40 - 49:41] continua com mais uma aula.
[49:41 - 49:42] Alguém tem alguma pergunta?
[49:47 - 49:48] Eu não lembro de ter visto
[49:48 - 49:50] em nenhuma ferramenta
[49:50 - 49:51] essa possibilidade
[49:51 - 49:52] de você mudar o e-mail.
[49:53 - 49:53] Não lembro.
[49:53 - 49:54] Mudar, né?
[49:54 - 49:55] É.
[49:55 - 49:56] Mas é legal, né, cara?
[49:56 - 49:57] Isso é uma coisa legal, né?
[49:58 - 49:58] É.
[49:59 - 50:00] Eu acho que eu já vi, sim.
[50:01 - 50:03] Não sei se é no...
[50:04 - 50:06] Ah, não me lembro qual que foi,
[50:06 - 50:07] mas eu acho que eu já vi, sim.
[50:07 - 50:09] Se quer editar o contato.
[50:10 - 50:11] Mas eu não me lembro...
[50:11 - 50:13] Não lembro também de ter visto.
[50:14 - 50:16] Às vezes também tem ferramenta
[50:16 - 50:17] que pode dar a possibilidade
[50:17 - 50:18] do cara fazer esse tipo
[50:18 - 50:20] de personalização na configuração.
[50:21 - 50:22] É, eu acho que sim, né?
[50:23 - 50:24] Pode ser, porque acho que
[50:24 - 50:26] por padrão, acho que nenhuma.
[50:28 - 50:30] Porque, assim, no fim das contas,
[50:30 - 50:30] é uma opção legal
[50:30 - 50:32] para a gente, dono do marketing.
[50:33 - 50:34] Porque eu vou continuar
[50:34 - 50:36] com a Rose, com outro e-mail,
[50:36 - 50:37] e não vou perder o histórico dela.
[50:39 - 50:39] Né?
[50:40 - 50:40] Então, assim, mas
[50:40 - 50:42] para o usuário final,
[50:43 - 50:44] se ele cancelar
[50:44 - 50:45] e fizer de novo,
[50:45 - 50:46] dá na mesma, né?
[50:46 - 50:46] Assim,
[50:47 - 50:48] é mais uma opção
[50:48 - 50:50] boa para a gente, né?
[50:51 - 50:51] É.
[50:51 - 50:53] E às vezes ele não consegue
[50:53 - 50:54] fazer de novo, né?
[50:54 - 50:55] Ele não sabe como entrar
[50:55 - 50:57] no formulário.
[50:58 - 50:59] Porque quem é de marketing
[50:59 - 51:00] pode saber,
[51:00 - 51:02] mas uma pessoa, por exemplo,
[51:02 - 51:02] no meu caso,
[51:02 - 51:03] que é de ansiedade,
[51:03 - 51:05] não sabe, muitas vezes,
[51:05 - 51:06] o que fazer.
[51:06 - 51:07] Ela quer mudar,
[51:07 - 51:09] mas ela quer continuar recebendo,
[51:09 - 51:10] mas não quer naquele meio, né?
[51:10 - 51:11] Sim.
[51:12 - 51:12] Ele não sabe.
[51:13 - 51:13] É o público, né?
[51:13 - 51:15] Tem público que é mais adepto
[51:15 - 51:16] para a tecnologia.
[51:16 - 51:16] Tem uns que não são.
[51:17 - 51:18] E aí a gente tem que facilitar
[51:18 - 51:20] ao máximo a vida deles, né?
[51:20 - 51:21] Em todos os sentidos, né?
[51:22 - 51:23] de fazer isso daí, né?
[51:24 - 51:24] É.
[51:26 - 51:26] É, mas legal.
[51:27 - 51:27] Pessoal,
[51:27 - 51:28] Luísa.
[51:28 - 51:29] Pode falar.
[51:29 - 51:30] Pode falar.
[51:30 - 51:30] Luísa,
[51:30 - 51:32] um exemplo aí,
[51:32 - 51:33] não sei se eu
[51:33 - 51:34] não entendi muito bem,
[51:35 - 51:35] mas, por exemplo,
[51:36 - 51:37] se colocar um link
[51:37 - 51:38] em todos os e-mails,
[51:38 - 51:38] ó,
[51:38 - 51:40] atualizar meus dados,
[51:40 - 51:40] por exemplo,
[51:40 - 51:41] a pessoa pode clicar,
[51:41 - 51:42] leva para um formulário
[51:42 - 51:43] no Malti
[51:43 - 51:44] que via JavaScript,
[51:44 - 51:45] aquele um que é,
[51:45 - 51:46] ele já traz preenchido,
[51:46 - 51:47] então ele vai trackear,
[51:47 - 51:48] vai mostrar quem é a pessoa.
[51:48 - 51:50] E aí ele pode preencher os dados
[51:50 - 51:51] e dar um submit,
[51:51 - 51:52] atualizar meus dados.
[51:52 - 51:53] Até nem precisaria levar
[51:53 - 51:54] para um formulário
[51:54 - 51:55] fora do Malti,
[51:55 - 51:56] que até era o próprio Malti mesmo.
[51:56 - 51:57] Como não rolaria.
[51:57 - 51:58] Eu não sei se ele mudaria
[51:58 - 51:59] o e-mail,
[52:00 - 52:00] entendeu não?
[52:01 - 52:02] Tem que testar
[52:02 - 52:03] com o campo e-mail,
[52:03 - 52:05] ou o preference center,
[52:05 - 52:06] a gente vai ver ele.
[52:06 - 52:08] Mas eu não tenho certeza
[52:08 - 52:09] se o campo e-mail
[52:09 - 52:10] entra na jogada,
[52:10 - 52:10] entendeu?
[52:10 - 52:13] Uma estratégia que eu fiz,
[52:13 - 52:14] eu acredito que talvez
[52:14 - 52:15] ele permita então,
[52:15 - 52:16] porque assim,
[52:16 - 52:17] eu fiz uma landing page
[52:17 - 52:18] de um webinar
[52:18 - 52:19] que nós fizemos ontem,
[52:20 - 52:20] e eu,
[52:20 - 52:21] para aumentar a conversão,
[52:22 - 52:22] eu mandei um e-mail
[52:22 - 52:23] para todo mundo,
[52:23 - 52:24] e eu coloquei no final,
[52:25 - 52:25] traço e-mail
[52:25 - 52:26] no meu WordPress lá,
[52:27 - 52:27] e eu coloquei
[52:27 - 52:28] o formulário do Malti,
[52:29 - 52:30] exatamente o que ele
[52:30 - 52:31] embeda o do Malti
[52:31 - 52:32] via JavaScript.
[52:32 - 52:33] E aí vem o e-mail.
[52:34 - 52:35] Aí ele já trouxe
[52:35 - 52:35] tudo preenchido,
[52:36 - 52:37] até eu fiz um teste,
[52:37 - 52:39] eu tenho vários
[52:39 - 52:40] apelidos de e-mail aqui,
[52:40 - 52:41] aliás lá,
[52:42 - 52:43] e aí eu troquei
[52:43 - 52:44] até o e-mail,
[52:44 - 52:45] ele aceitou numa boa,
[52:45 - 52:45] mas aí assim,
[52:45 - 52:46] eu não sei como fica
[52:46 - 52:47] a questão de traqueamento
[52:47 - 52:47] e tudo mais,
[52:47 - 52:48] isso aí talvez
[52:48 - 52:49] é um nível mais complexo.
[52:51 - 52:52] É porque assim,
[52:52 - 52:53] no Malti,
[52:53 - 52:55] se for um form kiosque,
[52:56 - 52:58] toda vez que você preencher,
[52:58 - 52:59] a gente vai ver o kiosque também,
[52:59 - 53:00] toda vez que você preencher ele,
[53:00 - 53:02] ele vai criar um novo lead,
[53:02 - 53:04] ele não traqueia o contato,
[53:04 - 53:05] ele só vai criar lead.
[53:05 - 53:06] Se não for kiosque,
[53:07 - 53:09] ele atualiza o cara
[53:09 - 53:10] que ele já tem o cookie.
[53:11 - 53:12] Eu só não sei
[53:12 - 53:13] se o campo do tipo e-mail,
[53:13 - 53:14] ele faz isso,
[53:14 - 53:15] porque o nome ele faz,
[53:16 - 53:16] entendeu, Rosa?
[53:16 - 53:17] Às vezes faz, Rosa,
[53:17 - 53:17] assim,
[53:18 - 53:19] por padrão faria.
[53:20 - 53:20] Você manda ele
[53:20 - 53:21] para uma página
[53:21 - 53:22] e vai ter um formulário
[53:22 - 53:23] normal do Malti lá.
[53:24 - 53:24] E aí assim,
[53:24 - 53:25] se o cara modificar,
[53:25 - 53:26] você marca lá
[53:26 - 53:27] para o campo vir preenchido,
[53:27 - 53:28] pelo track
[53:28 - 53:29] ele consegue preencher esse campo.
[53:30 - 53:31] Se ele mudar lá
[53:31 - 53:31] o nome e-mail,
[53:31 - 53:32] salvar e atualizar,
[53:33 - 53:33] aí matou o seu problema,
[53:34 - 53:35] o cara consegue trocar
[53:35 - 53:35] o e-mail dele.
[53:36 - 53:37] Para você,
[53:37 - 53:38] vai ser o mesmo contato,
[53:38 - 53:38] porém,
[53:38 - 53:39] com e-mail diferente.
[53:40 - 53:42] Mas ele não vai duplicar
[53:42 - 53:43] esse contato
[53:43 - 53:45] por ser um campo
[53:45 - 53:46] chave?
[53:47 - 53:48] Então,
[53:48 - 53:48] é que assim,
[53:49 - 53:51] se ele não tem o cookie,
[53:51 - 53:51] ele cria.
[53:52 - 53:53] Se ele já tem o cookie,
[53:53 - 53:54] ele vai sempre manter o cookie.
[53:55 - 53:55] Entendeu?
[53:56 - 53:57] Aí seria o cookie
[53:57 - 53:58] que é a chave,
[53:58 - 53:59] não o e-mail.
[54:00 - 54:00] Entendeu?
[54:02 - 54:04] Mesmo estando setado lá no Malti,
[54:04 - 54:06] o e-mail também como chave,
[54:06 - 54:08] ele vai fazer isso?
[54:08 - 54:08] Então,
[54:09 - 54:09] essa que é a minha dúvida,
[54:09 - 54:10] se o campo e-mail
[54:10 - 54:12] entra nessa daí.
[54:13 - 54:13] Exatamente.
[54:14 - 54:15] Porque a informação
[54:15 - 54:16] que a gente tem
[54:16 - 54:16] é que o cookie
[54:16 - 54:18] que controla,
[54:18 - 54:19] quem que é o lead,
[54:19 - 54:20] não os dados
[54:20 - 54:21] que estão ali.
[54:21 - 54:21] Entendeu?
[54:22 - 54:23] Se for realmente
[54:23 - 54:24] o cookie que controla,
[54:24 - 54:25] então eu posso modificar
[54:25 - 54:26] o e-mail que ele deixa.
[54:27 - 54:27] Agora,
[54:28 - 54:30] se ele vai considerar o...
[54:30 - 54:31] Se ele vai criar
[54:31 - 54:32] um outro contato,
[54:32 - 54:33] eu nunca testei isso daí,
[54:33 - 54:34] mas é uma coisa legal
[54:34 - 54:34] de testar, né?
[54:35 - 54:36] De fazer esse teste aí,
[54:36 - 54:37] para ver.
[54:38 - 54:38] Porque realmente
[54:38 - 54:39] é uma coisa interessante, né?
[54:40 - 54:41] Uma coisa que a gente faz,
[54:41 - 54:41] Rosi,
[54:41 - 54:43] até na aula de entregabilidade,
[54:43 - 54:44] a gente vai falar disso,
[54:45 - 54:46] é de tempos em tempos
[54:46 - 54:47] você pedir informação
[54:47 - 54:47] para o cara
[54:47 - 54:48] se ele quer continuar
[54:48 - 54:49] recebendo seus e-mails, né?
[54:50 - 54:50] E se ele quer
[54:50 - 54:51] modificar alguma coisa,
[54:51 - 54:53] modificar os assuntos dele,
[54:53 - 54:54] a gente monta
[54:54 - 54:54] uma landing pagezinha
[54:54 - 54:55] bonita pra isso daí, sabe?
[54:56 - 54:56] Então eu falo assim,
[54:56 - 54:58] ô, Rosi, tudo bem, Rosi?
[54:58 - 54:58] Olha,
[54:59 - 54:59] vamos filtrar lá
[54:59 - 55:00] todo mundo
[55:00 - 55:00] há mais de um ano
[55:00 - 55:01] na sua base.
[55:01 - 55:02] Ô, Rosi, tudo bem?
[55:02 - 55:03] Olha, Rosi,
[55:03 - 55:04] você quer...
[55:04 - 55:05] Está gostando do conteúdo?
[55:05 - 55:06] Está achando legal o conteúdo?
[55:06 - 55:07] Quer continuar recebendo
[55:07 - 55:08] esse e-mail, né?
[55:09 - 55:10] Acessa aqui, ó,
[55:10 - 55:11] essa página
[55:11 - 55:12] e você pode
[55:12 - 55:14] atualizar os seus dados, né?
[55:14 - 55:15] Para poder receber,
[55:16 - 55:17] escolher novos conteúdos.
[55:17 - 55:18] Dá um...
[55:18 - 55:18] Dá um caô lá,
[55:19 - 55:20] dá um...
[55:20 - 55:21] Lá embaixo,
[55:21 - 55:21] no finalzinho,
[55:21 - 55:22] você põe...
[55:22 - 55:24] Caso você não queira mais...
[55:24 - 55:25] Caso você não tenha mais interesse,
[55:25 - 55:26] você pode cancelar
[55:26 - 55:27] a sua inscrição.
[55:27 - 55:28] A gente faz isso, Rosi,
[55:28 - 55:30] para poder tirar mesmo ali
[55:30 - 55:30] aquele cara
[55:30 - 55:31] que já não quer mais,
[55:31 - 55:32] entendeu?
[55:32 - 55:33] Então, assim, a ideia
[55:33 - 55:34] o que é que é?
[55:34 - 55:35] É esse cara que não quer mais,
[55:35 - 55:36] ele sair por ali,
[55:37 - 55:38] ele não atrapalha.
[55:38 - 55:40] O que pode atrapalhar
[55:40 - 55:42] é no momento de lançamento,
[55:42 - 55:43] que você vai mandar um e-mail por dia,
[55:43 - 55:44] talvez dois e-mails por dia,
[55:45 - 55:46] esse cara ficar meio assim,
[55:46 - 55:47] putz, de novo
[55:47 - 55:48] o da Power Ticket aqui,
[55:48 - 55:49] ele vai lá e marca
[55:49 - 55:50] o botão Spam.
[55:50 - 55:51] E isso aí atrapalha você.
[55:52 - 55:54] Então, a gente faz essa limpeza,
[55:54 - 55:54] fala assim, ó,
[55:54 - 55:55] já que esse cara
[55:55 - 55:56] já não está mais gostando mesmo,
[55:57 - 55:58] vamos sair,
[55:59 - 56:00] eu prefiro que ele saia,
[56:00 - 56:00] entendeu?
[56:00 - 56:01] Vai com Deus.
[56:02 - 56:02] Hã?
[56:03 - 56:04] Vai com Deus.
[56:04 - 56:05] Vai com Deus, sabe?
[56:05 - 56:06] Você está querendo terminar
[56:06 - 56:07] com a namorada,
[56:07 - 56:07] ela chega e fala assim,
[56:07 - 56:08] ó, vamos conversar.
[56:08 - 56:09] Putz, vamos conversar.
[56:10 - 56:10] Entendeu?
[56:11 - 56:12] Eu estava querendo conversar também,
[56:13 - 56:13] sabe?
[56:13 - 56:14] É mais ou menos isso.
[56:15 - 56:16] Aí, assim,
[56:16 - 56:18] é uma prática
[56:18 - 56:19] que o pessoal usa,
[56:19 - 56:19] entendeu?
[56:19 - 56:20] E essa de mudar o e-mail
[56:20 - 56:21] também é legal, né?
[56:21 - 56:22] Porque, às vezes, assim,
[56:22 - 56:24] o cara quer continuar recebendo ali
[56:24 - 56:26] e ele usa um outro e-mail,
[56:26 - 56:27] configurou um e-mail,
[56:28 - 56:28] pega meu pai,
[56:29 - 56:29] meu pai, minha mãe,
[56:29 - 56:29] por exemplo,
[56:29 - 56:30] eles usam o e-mail,
[56:31 - 56:32] mas eles são idosos já,
[56:32 - 56:33] então, se eles usam o e-mail,
[56:33 - 56:34] mas, assim,
[56:34 - 56:35] nada avançado,
[56:35 - 56:35] entendeu?
[56:36 - 56:37] A gente tem que fazer
[56:37 - 56:38] muita coisa lá para ele.
[56:38 - 56:39] Então, aquele ali é um
[56:39 - 56:40] que se tivesse que trocar o e-mail,
[56:40 - 56:41] eu ia perder o contato,
[56:42 - 56:42] né?
[56:42 - 56:43] Ele ia configurar o e-mail
[56:43 - 56:45] no celular novo lá
[56:45 - 56:46] e nunca mais ia abrir um antigo.
[56:46 - 56:48] É o pessoal que descarta o e-mail.
[56:49 - 56:51] Ali seria um caso de trocar, né?
[56:51 - 56:52] De fazer essa campanha aí
[56:52 - 56:54] de ter um nome,
[56:54 - 56:55] eu não estou lembrando o nome,
[56:55 - 56:56] ter um nome para isso daí,
[56:56 - 56:57] ter um nome técnico, né?
[56:57 - 56:57] Para você poder
[56:57 - 57:01] refrescar a lista, sabe?
[57:01 - 57:02] Para poder o cara
[57:02 - 57:03] pôr um cargo novo
[57:03 - 57:04] que ele tem,
[57:04 - 57:05] o telefone novo
[57:05 - 57:05] que ele tem,
[57:06 - 57:07] ele poder marcar
[57:07 - 57:08] outros assuntos
[57:08 - 57:09] que ele queria receber.
[57:11 - 57:11] Sim.
[57:12 - 57:13] Atualização, né?
[57:14 - 57:14] Atualização.
[57:15 - 57:15] Porque, às vezes, assim,
[57:15 - 57:16] no meu caso,
[57:16 - 57:16] Rosa, assim,
[57:17 - 57:18] eu tenho gente
[57:18 - 57:19] que eu tenho seis anos
[57:19 - 57:19] de empresa
[57:19 - 57:21] e eu tenho gente
[57:21 - 57:22] que está há seis anos comigo
[57:22 - 57:23] e eu tenho,
[57:24 - 57:24] eu tenho, assim,
[57:24 - 57:25] o dono da empresa,
[57:26 - 57:26] por exemplo,
[57:26 - 57:27] mas eu tenho gente
[57:27 - 57:28] que trabalhava com ele
[57:28 - 57:29] que já está na terceira empresa
[57:29 - 57:30] e continua comigo.
[57:31 - 57:32] Então, assim,
[57:32 - 57:32] esse cara já teve
[57:32 - 57:34] três e-mails comigo,
[57:34 - 57:34] entendeu?
[57:35 - 57:37] Seria o caso de trocar, né?
[57:37 - 57:38] Eu poderia manter
[57:38 - 57:38] o mesmo contato
[57:38 - 57:40] e ele...
[57:40 - 57:40] Ah, Luiz,
[57:40 - 57:41] não estou mais na cortica,
[57:41 - 57:42] estou na outra empresa agora.
[57:43 - 57:43] Então, aí,
[57:43 - 57:44] daí ele vai...
[57:44 - 57:45] Entendeu?
[57:45 - 57:45] Vamos supor,
[57:45 - 57:46] eu subi de cargo,
[57:46 - 57:47] eu fui para The Network
[57:47 - 57:48] lá do Vinícius lá.
[57:49 - 57:49] Aí eu vou lá
[57:49 - 57:50] e eu altero,
[57:50 - 57:51] eu continuo
[57:51 - 57:53] com a minha mesma regra,
[57:53 - 57:54] as minhas mesmas sequências
[57:54 - 57:54] tudo aí, né?
[57:55 - 57:56] É assim,
[57:56 - 57:57] é legal isso daí.
[57:59 - 58:00] Pessoal,
[58:00 - 58:01] tem um problema
[58:01 - 58:03] bem recorrente mesmo.
[58:04 - 58:05] De mudar o endereço,
[58:05 - 58:05] ou, Pepe?
[58:06 - 58:07] Acontece, né?
[58:07 - 58:07] Sim, sim.
[58:08 - 58:10] As pessoas que colocam
[58:10 - 58:11] o e-mail empresarial,
[58:11 - 58:12] o corporativo,
[58:13 - 58:14] elas apresentam muito
[58:14 - 58:15] esse tipo de problema aí.
[58:15 - 58:16] Eu tenho tido
[58:16 - 58:17] muito esse problema.
[58:17 - 58:19] Então, eu já acho melhor
[58:19 - 58:21] ser até um Gmail da vida,
[58:21 - 58:22] aquele que não entra,
[58:22 - 58:23] mas pelo menos
[58:23 - 58:24] o cara não muda.
[58:24 - 58:25] E outra, né?
[58:25 - 58:25] Assim,
[58:26 - 58:26] pior, né?
[58:27 - 58:28] Também não vai dar bounce.
[58:28 - 58:29] Porque a hora que o dono
[58:29 - 58:30] da empresa vai cortar
[58:30 - 58:32] o e-mail do cara,
[58:32 - 58:33] ele gera bounce para você.
[58:34 - 58:34] Então, o Gmail,
[58:34 - 58:35] Hotmail,
[58:35 - 58:35] geralmente,
[58:35 - 58:36] ele vai demorar muito tempo
[58:36 - 58:37] para poder começar
[58:37 - 58:38] gerar um bounce daquilo ali, né?
[58:38 - 58:40] O cara abandona o e-mail,
[58:40 - 58:40] mas não apaga, né?
[58:40 - 58:41] Vamos dizer assim.
[58:42 - 58:42] No caso de e-mail
[58:42 - 58:44] corporativo,
[58:44 - 58:44] ele vai lá e apaga,
[58:44 - 58:45] mas gera bounce.
[58:46 - 58:47] Então, é...
[58:47 - 58:48] Exatamente.
[58:48 - 58:52] Eu só não consegui enviar o formulário
[58:52 - 58:53] preenchido.
[58:53 - 58:55] Já tentei de diversas formas
[58:55 - 58:57] e nos meus testes,
[58:57 - 58:58] ele não chega lá preenchido.
[58:59 - 59:00] Na landing page, por exemplo.
[59:01 - 59:01] Ali, assim,
[59:01 - 59:03] você tem que estar com
[59:03 - 59:04] um tracking do mal,
[59:04 - 59:05] aqui na página.
[59:06 - 59:08] Você tem que usar o formulário
[59:08 - 59:09] naquele modo automático.
[59:10 - 59:11] Tem que pôr ele no modo automático.
[59:11 - 59:13] Se você pôr no modo manual,
[59:13 - 59:13] ele não preenche.
[59:14 - 59:16] E lá nos campos
[59:16 - 59:17] do formulário,
[59:17 - 59:19] na minha comportamento,
[59:19 - 59:20] behavior,
[59:20 - 59:21] você tem que marcar lá
[59:21 - 59:22] autofill
[59:22 - 59:24] para ele poder preencher os campos.
[59:24 - 59:26] Tem que ter esses três,
[59:26 - 59:26] essa trinca aí.
[59:28 - 59:28] A gente vai ver também, né?
[59:28 - 59:30] Na aula do formulário,
[59:30 - 59:30] isso daí.
[59:30 - 59:32] Ah, e se você tiver logado,
[59:32 - 59:33] às vezes não aparece também.
[59:33 - 59:34] Você tem que usar
[59:34 - 59:35] um outro navegador aí
[59:35 - 59:36] para poder ele manter o cookie,
[59:36 - 59:36] entendeu?
[59:38 - 59:42] Luiz, só um comentário.
[59:42 - 59:44] Algo que eu fiz de estratégia
[59:44 - 59:46] aqui para ter uma conversão
[59:46 - 59:47] bem alta, cara.
[59:48 - 59:48] Via e-mail,
[59:48 - 59:49] eu percebi que o pessoal
[59:49 - 59:50] estava assim,
[59:50 - 59:50] poxa,
[59:51 - 59:52] o ADT Network
[59:52 - 59:53] já tem o e-mail dele.
[59:53 - 59:54] Eu vou mandar um e-mail
[59:54 - 59:55] para o Luiz.
[59:55 - 59:56] O Luiz vai receber e-mail,
[59:56 - 59:56] vai clicar,
[59:57 - 59:58] vai aparecer uma landing page
[59:58 - 59:59] para colocar o e-mail de novo.
[59:59 - 01:00:00] Cara, quanto mais campo,
[01:00:01 - 01:00:04] é mais a maior probabilidade
[01:00:04 - 01:00:05] de realmente não ter
[01:00:05 - 01:00:06] a conversão.
[01:00:06 - 01:00:06] Não preenche.
[01:00:06 - 01:00:08] Exato, aí a gente colocou
[01:00:08 - 01:00:11] esse formulário já automático,
[01:00:11 - 01:00:12] ele já preenchendo
[01:00:12 - 01:00:13] com o cookie e tudo.
[01:00:13 - 01:00:14] E embaixo eu coloquei
[01:00:14 - 01:00:15] uma informação assim,
[01:00:15 - 01:00:18] olha, usando o campo dinâmico.
[01:00:20 - 01:00:21] Campo dinâmico,
[01:00:21 - 01:00:22] acredito,
[01:00:22 - 01:00:22] tem um outro nome.
[01:00:22 - 01:00:23] Na verdade,
[01:00:23 - 01:00:24] é o componente dinâmico
[01:00:24 - 01:00:24] do Maltic.
[01:00:25 - 01:00:26] E eu coloquei uma informação
[01:00:26 - 01:00:27] até o nome da pessoa.
[01:00:28 - 01:00:28] Olha, Vinícius,
[01:00:28 - 01:00:29] como é simples.
[01:00:29 - 01:00:30] É só você,
[01:00:30 - 01:00:31] já está tudo preenchido,
[01:00:31 - 01:00:31] algo assim.
[01:00:31 - 01:00:32] É só você clicar
[01:00:32 - 01:00:33] no botão verde acima.
[01:00:34 - 01:00:35] Poxa, isso aumentou demais.
[01:00:35 - 01:00:36] A gente disparou aqui
[01:00:36 - 01:00:37] para a nossa base,
[01:00:37 - 01:00:38] tem 13 mil contatos.
[01:00:38 - 01:00:40] A gente disparou para eles,
[01:00:40 - 01:00:42] a conversão foi bem alta.
[01:00:42 - 01:00:43] Quando disparou,
[01:00:43 - 01:00:45] que eu recebo um alerta
[01:00:45 - 01:00:45] no meu e-mail,
[01:00:46 - 01:00:46] todo mundo,
[01:00:47 - 01:00:47] assim,
[01:00:47 - 01:00:48] uma boa parte,
[01:00:48 - 01:00:50] que eu ainda não medi isso,
[01:00:50 - 01:00:50] mas uma boa parte
[01:00:50 - 01:00:52] teve os cadastros ali,
[01:00:52 - 01:00:54] porque eu facilitei
[01:00:54 - 01:00:54] para o usuário.
[01:00:54 - 01:00:55] Eles só davam um clique
[01:00:55 - 01:00:56] e já realmente
[01:00:56 - 01:00:57] ele se cadastrava
[01:00:57 - 01:00:58] para o Webinar.
[01:00:58 - 01:00:59] Foi bem legal, cara.
[01:00:59 - 01:01:00] Até tem a opção também
[01:01:00 - 01:01:01] de você ocultar
[01:01:01 - 01:01:02] alguns campos
[01:01:02 - 01:01:03] que você já tem, né?
[01:01:03 - 01:01:05] Também ajuda bastante.
[01:01:05 - 01:01:05] eu já consegui
[01:01:05 - 01:01:06] ter vindo o meu
[01:01:06 - 01:01:07] que quanto menor
[01:01:07 - 01:01:08] for o formulário,
[01:01:08 - 01:01:08] melhor.
[01:01:09 - 01:01:11] Mas, assim,
[01:01:11 - 01:01:11] é legal, né?
[01:01:11 - 01:01:11] Assim,
[01:01:12 - 01:01:12] essas estratégias, né?
[01:01:12 - 01:01:13] Que você vai vendo.
[01:01:13 - 01:01:14] Tem que testar a galera.
[01:01:15 - 01:01:16] Cada público
[01:01:16 - 01:01:17] de um jeito, né?
[01:01:17 - 01:01:17] Assim,
[01:01:17 - 01:01:19] de fornecer informação, né?
[01:01:19 - 01:01:20] Tem gente
[01:01:20 - 01:01:20] que não gosta
[01:01:20 - 01:01:20] de informação
[01:01:20 - 01:01:21] muito pessoal,
[01:01:22 - 01:01:22] data,
[01:01:23 - 01:01:24] a empresa.
[01:01:24 - 01:01:25] Eu já comentei
[01:01:25 - 01:01:26] em outras lives
[01:01:26 - 01:01:27] uma vez que a gente
[01:01:27 - 01:01:28] perguntou o nome
[01:01:28 - 01:01:28] da empresa
[01:01:28 - 01:01:29] e o cara estava
[01:01:29 - 01:01:30] desempregado
[01:01:30 - 01:01:31] e, putz,
[01:01:31 - 01:01:32] encheu meu saco
[01:01:32 - 01:01:32] por causa disso aí, sabe?
[01:01:33 - 01:01:33] Aí, assim,
[01:01:34 - 01:01:36] é sensível ao público, né?
[01:01:36 - 01:01:37] Tem uma série
[01:01:37 - 01:01:37] de informações
[01:01:37 - 01:01:38] que são sensíveis
[01:01:38 - 01:01:38] para a pessoa.
[01:01:39 - 01:01:39] E, às vezes,
[01:01:39 - 01:01:40] você pergunta
[01:01:40 - 01:01:40] uma informação para o cara
[01:01:40 - 01:01:41] e você não sabe
[01:01:41 - 01:01:41] como é que está
[01:01:41 - 01:01:42] o dia do cara lá.
[01:01:42 - 01:01:43] Daí, assim,
[01:01:43 - 01:01:44] o cara foi bem mal educado
[01:01:44 - 01:01:45] se não respondeu
[01:01:45 - 01:01:46] o e-mail lá, sabe?
[01:01:46 - 01:01:47] Mas, assim,
[01:01:47 - 01:01:47] acontece, né?
[01:01:47 - 01:01:48] A gente tem que entender.
[01:01:49 - 01:01:50] Eu fiquei mais esperto
[01:01:50 - 01:01:50] com isso aí.
[01:01:50 - 01:01:51] Eu gosto de receber.
[01:01:51 - 01:01:52] Cara, eu recebo xingamento
[01:01:52 - 01:01:54] todo e-mail que eu mando.
[01:01:54 - 01:01:54] Todo e-mail que eu mando
[01:01:54 - 01:01:55] alguém me xinga.
[01:01:56 - 01:01:57] Então, assim,
[01:01:57 - 01:01:58] é bom
[01:01:58 - 01:01:59] porque ali eu percebo
[01:01:59 - 01:02:00] como é que está a galera,
[01:02:00 - 01:02:01] entendeu?
[01:02:01 - 01:02:01] Na pandemia,
[01:02:02 - 01:02:02] piorou, cara.
[01:02:02 - 01:02:03] A pandemia,
[01:02:03 - 01:02:03] eu não sei se o pessoal
[01:02:03 - 01:02:05] ficou muito cheio,
[01:02:05 - 01:02:06] assim, sabe?
[01:02:06 - 01:02:07] Muito zaurido
[01:02:07 - 01:02:07] com as coisas.
[01:02:08 - 01:02:08] Na pandemia,
[01:02:08 - 01:02:09] aumentou o número
[01:02:09 - 01:02:10] de respostas mal educadas.
[01:02:12 - 01:02:13] Gente que está
[01:02:13 - 01:02:14] há anos comigo na base
[01:02:14 - 01:02:15] e me respondeu mal educado.
[01:02:15 - 01:02:15] Pô, cara,
[01:02:15 - 01:02:16] de novo, cara?
[01:02:16 - 01:02:16] Pô,
[01:02:17 - 01:02:18] se já foram melhores,
[01:02:18 - 01:02:19] porque eu convidei o cara
[01:02:19 - 01:02:19] para o webinar,
[01:02:19 - 01:02:20] tá ligado?
[01:02:20 - 01:02:21] Aí, assim,
[01:02:21 - 01:02:22] não tirar demais ali,
[01:02:22 - 01:02:22] sabe?
[01:02:23 - 01:02:23] Aí, assim,
[01:02:24 - 01:02:25] é um negócio
[01:02:25 - 01:02:26] mais complicado, né?
[01:02:27 - 01:02:28] Gente,
[01:02:28 - 01:02:28] tem que ir,
[01:02:28 - 01:02:29] tem que pegar o menino
[01:02:29 - 01:02:31] na escola e...
[01:02:31 - 01:02:32] Mas amanhã
[01:02:32 - 01:02:33] a gente continua
[01:02:33 - 01:02:33] com o nosso papo.
[01:02:36 - 01:02:36] Falou.
[01:02:36 - 01:02:36] Obrigada.

---

## 📄 Transcrição Integral Contínua

10 mil e-mails, de hora em hora ele vai ficar nesse um mês inteirinho tentando mandar esses 10 mil e-mails aí, até o Vinícius chegar e falar assim, nossa, acabou o crédito, ou então completou lá o ciclo do cartão dele e passou, entendeu? Então assim, eu particularmente não, eu prefiro que isso dê erro, ele não faça mais nada, porque pra mim é melhor, assim, na minha visão é uma opção boa, entendeu?
Mas tem casos que você quer realmente que aconteça, entendeu?
Não, não, Luiz, pra mim, assim, eu quero que o cara receba e-mail a qualquer custo, mesmo que demore uma semana pra poder corrigir o problema, entendeu?
Então vai lá e marca uma hora ali, marca um dia, entendeu?
No meu caso, eu optei por, prefiro que não envie mesmo, sabe?
Assim, pra não...
Ah.
Mas vai dar urgência também, né? Assim, eu não mando no mal de nenhum e-mail urgente, entendeu?
Tanto é que eu vou supor, assim, o link da aula, por exemplo.
Eu preferi colocar no Telegram, porque eu tenho alguns problemas com o e-mail.
Tem provedor que segura o e-mail, você viu no grupo lá, a gente, ah, eu recebi o e-mail às quatro, eu olhei, todo mundo saiu às dez.
Tem gente que recebeu o e-mail meio dia, uma hora, eu vi lá a hora da abertura, entendeu?
Então, assim, porque o provedor segura.
Então, assim, eu preferi criar o Telegram pra uma coisa muito urgente, porque o Telegram eu sei que não segura.
Eu publiquei a mensagem, todo mundo recebe.
Não tem bounce no Telegram, não tem spam no Telegram, não tem nada ali, entendeu?
Se eu publiquei, todo mundo recebe.
Mas, assim, o e-mail, esses e-mails que são de marketing, né?
Porque daí, se vai chegar ou não, não depende 100% de mim.
Depende do Hotmail, do Gmail, tudo isso aí, né?
Então, assim, eu, no meu caso, como eu não mando nada muito crítico pelo Maltic, né?
Eu mando informação, eu mando convite, mas se o cara não recebeu também, ele não vai morrer por causa disso, entendeu?
Mas vamos, pô, tem clientes que falam, não, Luiz, se o Vinícius não receber o e-mail do meu convite, eu quero que ele receba.
Aí eu tenho que vir aqui e marcar o Maltic, continuar tentando mandar, entendeu?
Vai, Rosa, muito do como que você quer que as coisas funcionem, entendeu?
Luiz, mas só pra confirmar meu entendimento aqui.
Entendi.
Pra o Maltic ficar continuando, né, essas tentativas infinitas vezes, só se for uma campanha que não tenha limite de término, né?
Isso.
De data.
Se tiver data, não cai aqui, entendeu?
É que tem campanha que manda um e depois já manda outro, por exemplo, só.
Esse mandar um, esse daí, ele vai ficar internamente ali, se falhar logo no primeiro, entendeu?
Entendi.
Então, se a campanha tem data, aí beleza, assim, a própria campanha, fala assim, ó, não executa mais esse cara aqui, porque já passou o dia dele, um dia depois, né, dois dias depois, né?
Então não vai acontecer.
Mas, por exemplo, me veio a ideia na cabeça aqui, se for uma própria, se você faz um formulário, onde o envio de confirmação do formulário é uma campanha, por exemplo, ele continua enviando esse, tentando enviar esse e-mail infinito às vezes, né?
Até conseguir.
Entendi.
Show de bolso.
Aí foi o que eu falei, vamos supor assim, ó, se tiver mil pessoas, dez mil pessoas ali, ele vai ficar processando isso daí de hora em hora e aí pode ser que o seu molde fique lento, porque é uma coisa que você não tá prevendo, né?
É uma carga que você não tá prevendo, entendeu?
A ideia era ele enviar o e-mail e acabou.
Mano, ele vai ficar tentando, tentando, tentando, fica o tempo todo rodando aquilo ali.
Mas aí nesse caso que eu citei agora, de um formulário, né, uma campanha pra formulário, se o cara se cadastrou e dá esse problema aí, o cara nunca vai receber um e-mail de confirmação do formulário, né?
Não.
Não recebe.
Se você marcar aqui como nunca, aí ele não recebe mais.
Mas se você pôr uma hora aqui, o mouse vai ficar de hora em hora tentando mandar esse e-mail pra ele.
Mas uma hora ele consegue de fato ou ele vai ficar tentando, tentando, tentando, tentando várias vezes?
É que assim, é que depende do que que é o erro.
Vamos supor assim, ó, se for um erro, na hora que você foi mandar a campanha, o seu servidor caiu, depois que você subir de novo ele vai conseguir rodar.
Se foi um erro que ele foi mandar e-mail e não tinha crédito, a hora que você pôr o crédito ele vai conseguir mandar.
Entendeu?
É difícil ter um erro eterno ali, entendeu?
Geralmente os erros eles se corrigem, né?
Mas assim, a questão é quanto tempo vai demorar pra acontecer isso daí, entendeu?
Sim.
Porque eu falei, vamos supor, o Vinícius vai viajar lá, então vai ficar um mês inteiro dando esse erro aí, até ele vir e pagar.
Acontece isso aí, entendeu?
Mas, geralmente, assim, é difícil dar um erro ali, né?
O caso mais comum que eu acho que é de dar erro, que eu vejo assim, de dar erro, é isso aí de faltar crédito e integração, né?
Vamos supor assim, você configurou lá um HubSpot, por exemplo, pro Malte que mandar.
Tem gente que vai no HubSpot e muda o token.
Tem gente que tem esse hábito de ficar mudando o token.
E aí, o token que tá no Malte que é antigo, entendeu?
Então, na hora que ele fosse comunicar, ele vai falar, opa, não consegui autenticar lá no HubSpot, o token não é válido.
E aí, ele tá dando esse erro, entendeu?
Então, geralmente é isso, assim, é senha que mudou ou é crédito de algum sistema que acabou, entendeu?
Então, vamos supor assim, você não usa o HubSpot, usa o Pipe Drive.
O Pipe Drive, você paga um limite de leads.
Aí, vamos supor que você tá mandando, mandando, mandando, até que você extrapolou o limite de leads.
Aí, o Pipe Drive fala assim, opa, você tem 10 mil leads comigo aqui, você tá mandando 11, eu já não tô mais aceitando.
Aí, ele vai ficar tentando, entendeu?
Ele continua tentando mandar, e o Pipe Drive continua negando, porque ele já ultrapassou o plano.
Então, a solução seria você fazer um upgrade, entendeu?
Só que se você não fizer o upgrade, vai ficar ali, eternamente, mandando.
Entendeu, né?
Aí, pessoal, aqui tem essas duas opções, que são do Maltic 4,
que você pode vir em campanhas, acho que não tem campanha nesse Maltic aqui.
Você pode não usar os gráficos, tá vendo aqui, ó?
Não usar os gráficos de campanha.
Lembra que eu comentei com vocês que o maior problema do Maltic são os gráficos, né, de desempenho,
pra ele poder montar esse gráfico aqui, ó?
Isso aqui é treta pra Maltic poder fazer.
Um Maltic grande, no Maltic pequeno, não.
Mas eu posso vir aqui e desabilitar, né?
Então, quer dizer o quê?
Quando eu desabilito, eu tô informando pro Maltic que eu não quero que ele faça essa contagem aqui.
Ele vai fazer uma vez e ele vai respeitar aquele meu cash lá.
Ah, eu coloquei no cash, que é pra fazer de 10 em 10 horas, por exemplo, de uma em uma hora, por exemplo.
Ele vai respeitar aquele cash.
Então, eu posso abrir a campanha agora, fechar, abrir de novo.
Ele não tá indo no banco contar, ele tá usando a informação que ele já tem.
Até que chega uma hora que ela expira.
Então, assim, no Maltic grande, é importante você marcar esse cara como não.
No Maltic pequeno, você pode vir aqui e pôr como sim.
No Maltic grande, né, aí sim, tanto faz esse Maltic grande ou não, né?
Que é você vir aqui, ó, e permitir que tenha um filtro aqui, ó.
Tá vendo esse fio de data aqui, ó?
Esse filtrinho aqui, você pode vir aqui e desabilitar ele, ó.
Se você quer que tenha ou não tenha um filtrinho de data ali.
Mas, assim, esse do Sumare Statistics, ele é específico do Maltic 4.
E ele vai ajudar você nesse sentido de você evitar que toda vez que abrir uma campanha,
ele tenha que contar tudo na campanha.
Ele não vai mais ficar contando na campanha, entendeu?
Então, é uma bobeirinha que tem ali, mas que tem uma boa praticidade aí.
E aí, a gente chega nas configurações de e-mail,
que eu acho que são as configurações mais importantes do Maltic, né?
Essas configurações aqui, ó.
Então, aqui, acho que todo mundo já configurou essa tela, né?
Você vai pôr o seu nome de remetente.
Você vai pôr o endereço de remetente.
Esse e-mail para a resposta é o seguinte.
Às vezes você manda um e-mail, eu mando lá luiz.partic.com
e quem responder, eu quero que caia no meu help aqui, no meu suporte.
Então, você vem aqui e coloca help.partic.com.
Então, você vai mandar o e-mail como Luiz, mas se alguém responder, é o help que vai responder.
É um Frankenstein.
Dificilmente, também, você vai querer fazer isso daí, né?
Quem mandou o que quer receber a resposta, né?
Mas é possível fazer isso aqui, né, gente?
Você mudar o endereço aí que vai receber a resposta.
Sei lá, alguém que fala assim, ah, um político, por exemplo.
O e-mail vai com o nome dele, mas responde para o assessor.
Beleza.
Entendeu?
Imaginando um caso disso daí, né?
Mas seria mais ou menos isso daí.
Aqui também, ó, é o caminho do bounce.
Esse caminho do bounce aqui, é...
Alguns poucos provedores, quando dá um bounce, ele retorna o e-mail para você.
Ele te manda o e-mail de volta e fala, olha, você tentou mandar o e-mail para o Luiz, mas o Luiz não existe.
Está cada vez mais em desuso isso daí, né?
Esse e-mail de retorno.
Então, assim, geralmente vai vir para o e-mail que mandou.
Aqui você pode vir aqui e falar assim, ó, se der problema, manda para o Vinícius.
Os e-mails que falhar.
Geralmente, pessoal, assim, algum uso também desse cenário aqui é o seguinte, né?
Como eu disse, poucos vão mandar.
Mas você vai poder receber lá, eu fui mandar um e-mail para o Thiago, Thiago Lourenço, arroba GMAO.
Aí ele vai para o GMAO, GMAO fala, opa, não tem Thiago aqui.
O e-mail volta.
Aí eu vou poder olhar para, nossa, tentou mandar para GMAO, é GMAO.
Eu venho aqui no Maltic e arrumo o contato dele e continuo mandando daí, entendeu?
Assim, um dos poucos casos que seria útil isso daqui.
Mas, geralmente, você vai deixar esse cara aqui em branco, esse cara aqui em branco,
para quando tiver uma resposta, venha para quem mandou o e-mail.
Então, é uma configuração que tem aqui, mas que geralmente você não preenche ela.
Aqui, a gente vai configurar os provedores de SMTP do Maltic.
O Maltic 3 e também o Maltic 4 já tem aqui a opção do Amazon SES API.
Então, você tem o Amazon SES SMTP e o Amazon SES API.
O Elastic E-mail também vai por API.
Aqui, o SMTP do SendGrid também tem API do SendGrid.
Qual que é a diferença, pessoal, de você usar um SMTP e usar uma API?
Tem provedor que bloqueia o SMTP.
Ele bloqueia a portinha onde sai o e-mail por SMTP.
Então, eu tenho que usar a API.
A API nunca se bloqueia a porta dela.
É uma requisição HTTP.
Então, quem cria conta no DigitalOcean, por exemplo,
no DigitalOcean é isso aí, ele bloqueia a conexão de entrada.
Então, você não recebe.
No Vultor, eu já vi no Vultor algumas VPs,
que eu não sei por que, se é por política do Vultor
ou se por alguma regrinha que a pessoa sofreu lá,
bloqueou até o envio pela porta SMTP.
Então, quem estava usando o Amazon SES pela SMTP
teve que ir lá e configurar um novo token para poder usar pela API.
Senão, o e-mail não saía.
Hoje em dia, nos tempos modernos, 2022, que a gente está aqui hoje,
eu aconselho você a usar um provedor que te oferece a API.
Nem questão de problema com porta, mas é questão de desempenho.
O e-mail sai bem mais rápido quando ele sai por API.
Por SMTP, pessoal, o SMTP, assim,
ele vai abrir uma conexão por vez por IP.
Então, como eu tenho um servidor mandando e-mail,
eu vou mandar um e-mail de um por um.
Então, se eu tenho 100 mil e-mails, vai sair um por um do Maltic.
E aí, sai devagar.
Porque é assim que o SMTP funciona.
Uma máquina abre uma porta de uma outra máquina,
manda o e-mail, fecha a porta.
A hora que fecha a porta, eu posso ir lá e abrir de novo.
E fica nessa, o dia todo, mandando e-mail.
Por API, eu consigo mandar uma pancada de e-mail por vez,
50 e-mails por vez, 100 e-mails por vez.
Então, ao invés de eu ficar mandando um por um por segundo,
eu poderia mandar 30 por segundo, 40 por segundo, 50 por segundo,
só pelo fato de eu usar a API.
Porque ela foi feita para ser mais rápida mesmo.
Então, assim, eu aconselho, quem usa SendGrid, Elastic E-mail, Amazon,
conecta por API.
Você vai ver que os seus e-mails vão sair mais rápido do Maltic.
Vai ter uma entrega mais rápida.
Por SMTP, não é errado, não é ruim.
Mas é um protocolo que já é antigo.
Já é uma tecnologia que hoje...
Hoje em dia eu tenho API que me resolve ela.
Então, eu prefiro usar uma tecnologia mais nova nesse sentido.
Se você está usando aqui, por exemplo, o Mailjet é por API,
o Mandril é por API,
esse daqui, o Momento é por API.
Agora, você fala assim,
Ah, Luiz, eu estou usando aqui um...
O SparkPost também é por API.
Ah, Luiz, eu estou usando aqui um provedor que não tem API.
Beleza, se você vem aqui,
Outro servidor SMTP.
E aí você vai preencher aqui o endereço do servidor,
usuários, a senha do servidor, normal.
Só que entenda que quando for por SMTP,
vai um por vez.
Seu e-mail, ele tem 100 mil e-mails para mandar.
Literalmente, ele vai mandar 100 mil,
um por vez, esses 100 mil aí.
Quando você vai usar por API, por exemplo,
o padrão do Malti, que acho que são 25,
acho que é 25, 35,
é que cada provedor tem um ali.
Eu sei que no Amazon 6, o padrão é 14,
que é o limite mínimo que a Amazon te dá.
Então, assim que você cria uma conta no Amazon 6,
ele te dá por padrão 14 e-mails por segundo.
Que é o limite mínimo deles.
Então, o Malti já é ajustado.
Mas assim, você sai de um e-mail por segundo
para 14 e-mails por segundo.
Para poder ir lá e disparar o seu e-mail mais rápido.
Então, assim, a diferença é essa, gente.
Um dia eu vou me perguntar,
qual é a diferença do SMTP para API?
SMTP.
Qual é o risco de ter onde está rodando o seu Malti?
A sua VPS esteja bloqueada?
Quem vai definir isso?
Não sou eu, não é o Malti, não é vocês.
É o provedor que vocês usam.
Então, um belo dia, o DigitalOsh pode falar assim,
ó, Rose, cortei aqui o seu SMTP.
Ou seja, você não vai mais poder se comunicar
com nenhum outro provedor por SMTP.
Você vai ter que se comunicar por API.
Lógico que o DigitalOsh não vai fazer isso assim do dia para a noite, né?
Mas, dando um exemplo, né?
Pode ser que um dia aconteça isso.
Então, lembre-se que o SMTP, você corre o risco de um bloqueio,
por qualquer motivo, e ele é mais lento.
A API, você não corre risco de bloqueio, e ela é mais rápida, né?
Então, assim, é um...
Acredito que com um tempo, o Malti vai deixar um tempo aqui o SMTP, né?
Por questão de compatibilidade, né?
Mas, assim, a tendência mesmo é que vocês sempre usem a API.
Beleza?
Ela é mais...
Ela é mais...
É, mais moderna, né?
É uma tecnologia mais abrangente, né?
Pessoal, alguns provedores...
Luiz, o que significa?
Pode falar.
O que significa a API?
Oi?
Não ouviu.
O que significa a API?
API, o que significa?
API, Rosi, é um endereço que um sistema te dá
para que um outro sistema possa se comunicar com ele.
Entendendo?
Então, vamos supor assim, o Malti que tem um endereço,
um endereço de API,
que ele permite que outros sistemas venham,
se autentiquem, né?
Eles forneçam lá um usuário, uma senha para autenticar,
e cadastra um novo contato, por exemplo.
Então, os programadores, eles criam...
Eles vão criar um sisteminha para poder ir lá e injetar um novo lead no Malti pela API.
A API de e-mail é a mesma coisa.
É um endereço que a Amazon me dá e fala assim,
Luiz, você vai pôr o seu usuário e senha
e você vai desenvolver um sistema que vai se conectar nesse endereço aqui
para poder enviar e-mail.
Então, são pontos de entrada que os sistemas têm para que outros sistemas comuniquem com ele.
Entendeu?
Um sistema que não tem uma API, por exemplo,
não tem como automatizar ele, por exemplo.
Pode falar.
Então, o meu está com uma API da Amazon.
Isso.
Eu coloco no API, eu tenho que fazer alguma coisa lá?
Ou não, já vai direto?
O seu já está com uma API?
Para trocar.
Não, o meu está com só o CES.
Só esse daqui, né?
Amazon CES.
Aqui, ó.
Amazon CES.
Tem o API.
Só com o Amazon CES, ele vai usar o protocolo SMTP.
Aí, para poder usar a API, você tem que usar um outro tipo de senha lá na Amazon.
Você tem que criar um usuário na Amazon
e permitir que esse usuário acesse a API do CES.
É um pouco mais complicado de fazer.
Mas, assim, no seu caso, Rosa, assim, é...
É de novo, né?
Assim, o meu mouse que tem 10 mil contatos.
Não tem 10 mil contatos.
Eu consigo mandar e-mail para esses 10 mil contatos em 3, 4 minutos.
Então, assim, eu não preciso de mais tempo que isso.
Entendeu, não?
Você só vai mesmo precisar usar a API na hora que você quer realmente mandar um e-mail muito rápido.
E isso tem uma base grande de contato.
Então, você tem dois problemas aí.
Muita gente e tem que ser rápido.
Entendeu?
No seu hoje, Rosa, se está funcionando hoje com o SMTP hoje, pode deixar assim.
Para você, não vai ter impacto nenhum.
É mais mesmo para quem fala assim,
Nossa, Luiz, eu fui mandar um e-mail aqui hoje, demorou uma hora para mandar um e-mail.
Ah, 50 mil contatos.
Aí, a hora eu falo assim, vamos ter um trabalho aqui então de modificar isso aí.
Vamos pôr pela API.
Porque pelo menos eu sei que vai sair muito mais rápido.
Aí, outra coisa que é importante também da questão da API.
Lembra que a gente viu ontem, na aula de ontem, que eu posso criar threads nas campanhas?
Eu posso pôr processos paralelos?
Eu também posso colocar para mandar e-mail.
Quando eu uso a API, eu posso criar vários processos, várias crons para mandar e-mail ao mesmo tempo.
Então, assim, se eu fosse um SMTP, eu não conseguiria fazer isso.
O SMTP não permite que faça isso.
Ele permite uma conexão por vez.
Já a API, não.
A API são requisições, né?
Então, aí, enquanto a Amazon aguentar receber lá, eu estou mandando para ele.
No caso assim, Rose, até aí 50 mil contatos,
dificilmente você vai ter um problema de lentidão para enviar.
Porque até aí é rápido, entendeu?
Você só vai começar a perceber mesmo,
porque está demorando com uma base muito grande, entendeu?
Aí compensa gastar tempo, porque senão vai perder um tempão para configurar a API e não dá nada, entendeu?
Agora, assim, a não ser que um dia o digital host te bloqueie.
Aí, assim, aí mesmo não tendo uma base grande ou não tendo um envio grande, vai ser forçado a usar a API, entendeu?
Mas se você está em dia, você não manda spam, não faz nada de errado, não tem porquê eles te bloquearem, entendeu?
Eu uso o Linode para alguns clientes, eu vivo recebendo do Linode lá, mensagem de spam do Linode,
do pessoal mandando.
Então, se eu corro um risco enorme dele me bloquear, daí se ele me bloquear, eu vou ter que pôr todo mundo na API, entendeu?
Mas, assim, é só nesses casos muito específicos mesmo.
O meu está escrito assim, aplique alterações na configuração para enviar o e-mail de teste.
O que é isso? O que eu tenho que fazer aqui?
Ah, não precisa mexer em nada.
É que, assim, essa mensagem fica aqui mesmo, ó.
É para você poder testar uma conexão, no meu caso, que eu não tenho conexão, né?
E ele mandar o teste.
Ele vai mandar um e-mail teste123 para você, para ver se o usuário sem, se você colocou, está certo, tudo isso aí, entendeu?
Se é possível se comunicar.
Se der alguma falha, aqui no meu aqui, por exemplo, o meu está tudo errado aqui, né?
Esse mount que o meu não tem é CMTP.
Ele deu erro aqui, ó, ele fica vermelhinho aqui, assim, ó.
Se ele ficar assim, ó, se você apertar testar, e você apertar enviar e-mail de teste,
e der essa mensagem aqui, ó, é que tem configuração errada.
Aí tem que olhar que problema que pode ser, entendeu?
Não, meu, deu sucesso, mas aí deu esse erro embaixo aqui.
Não, não, mas essa mensagem aqui, ela aparece mesmo, ela é padrãozinho para aparecer mesmo.
Essa última aqui, né, ó.
Aplica alterações na configuração para enviar um e-mail de teste.
Ela aparece mesmo, não tem nada de mais, não.
Ela é fixa ali.
É essa que não pode aparecer, que nem apareceu na minha aqui, ó.
É uma mensagem aqui em cima.
Ah, tá.
Aí, pessoal, tem uma outra opção também aqui, ó, que é como que o e-mail vai ser processado.
O Maltico tem o envio imediato e tem a tal fila.
O e-mail, o envio imediato, ele só é recomendado caso você tenha uma base muito pequena.
Então, ah, Luiz, eu vou mandar 200 e-mails.
Por quê?
Porque eu uso muito a memória.
Então, assim, geralmente dá problema quando você usa o envio imediato.
A não ser que você tenha uma máquina muito bem configurada mesmo para aguentar um volume grande de dados, né.
Por exemplo, na PowerTik, por exemplo, os nossos Maltics, eles rodam com 2 GB no PHP.
Porque eu tenho um monte de cliente que vem aqui e muda para o imediato.
Então, eu já deixei configurado lá para usar bastante memória.
Mas, mesmo assim, ainda pode acontecer de dar erro.
Porque, assim, aqui no modo imediato, ele vai fazer um buffer e vai disparando.
Então, assim, a chance de dar erro ali é enorme.
O que o Maltic fez para resolver esse problema?
Ele colocou em fila.
Então, ao invés do Maltic estar usando a minha memória para poder mandar um e-mail,
ele vai pegar um e-mail para o Vinicius, vai criar um arquivinho na pastinha do Spoo.
Ele chama essa pasta de Spoo.
Ele pega a Rose, cria uma pastinha para a Rose.
pega o Tiago, cria uma pastinha para o Tiago.
Tem uma outra Chrome que vai lá e pega esses cards e fica enviando.
Então, eu diminuo o recurso da minha máquina
e eu corro muito menos risco de dar um pau, dar um bug ali na hora de fazer esse envio.
Porque eu estou criando um passo a passo,
vamos dizer assim, um passo a passo, um procedimento em etapas
para evitar problemas.
Se eu fizesse numa vez só, correria muito risco de dar um problema.
Então, por exemplo, assim,
eu fui mandar um e-mail e por algum motivo a Amazon reclamou.
Sei lá, o servidor dela caiu, dando um exemplo absurdo assim.
Se eu for no modo imediato, esse aí não tem tentativa de novo.
Tentou mandar, não conseguiu, ele parou.
Se estiver no modo imediato.
Se estiver no modo em fila, ele fica ali tentando mandar e-mail.
Tipo, da campanha que eu falei pra você, da campanha, fica tentando reexecutar.
Na fila, ele também fica tentando executar.
Então, assim, é muito mais seguro, em termos técnicos,
você usar a fila pra mandar e-mail, do que usar o modo imediato.
Por questão de erro de memória, erro do PHP.
Vamos supor, desligou o servidor na hora.
Se ele estivesse em fila, beleza, os arquivos continuam lá.
Assim que você ligar de novo ele, ele continua mandando.
Se está no modo imediato, se você falar, desligar o servidor,
aquele envio só perdeu.
Ele não tem recuperação, entendeu?
Então, assim, o Mautico tende a tirar o modo imediato em algum momento.
Ficar só ali o modo fila mesmo, né?
Por questão também de segurança, de você ter a segurança
que ele vai usar a melhor opção possível pra mandar o e-mail, né?
Caso aconteça algum problema.
Caiu aqui, caiu lá, caiu o meu mais que ele, sei lá.
Travou tudo.
No modo fila, você não perde nada.
Na hora que você ligar o servidor de novo,
ele continua gerando os arquivos e continua disparando esses e-mails.
No modo imediato, acabou.
Ele não sabe, você não sabe se mandou ou se não mandou.
Pelo modo fila, é só olhar na pastinha.
A pastinha está cheia, então não mandou.
No modo fila, não tem nem como descobrir se ele mandou ou não.
Porque roda uma memória ali, não faz log, não faz nada.
Então, assim, por padrão, gente, tentar o máximo possível configurar o seu Maltic,
é só marcar aqui, ó, fila.
É só fazer isso, né?
O modo imediato, eu realmente não recomendo, assim.
Eu tive muito pouco sucesso com ele ao longo do tempo eu utilizando.
A não ser que fosse realmente o Maltic muito pequeno.
Então, assim, não recomendo.
Aqui, ó, tem algumas opções também que são interessantes, ó.
Mas eu também recomendo que vocês deixem o padrão.
O padrão do Maltic é muito bom, esse padrão aqui.
Mas, como tem gente, eu tenho certeza que o Vinícius é um cara que gosta de customizar tudo.
Você pode vir aqui e colocar, ó.
Limite de mensagens para o processamento da fila.
Defina o número máximo de mensagens a serem enviadas em um momento durante a fila.
Por padrão, todas as mensagens são processadas.
Imagina o seguinte, pessoal.
A Chrome vai rodar.
Eu tenho mil arquivos na pastinha que ele tem que mandar.
A Chrome vai rodar.
Se eu deixar em branco aqui, ó, ele vai pegar todos os mil e vai enviar.
Mas vamos supor que eu estou num processo de aquecimento de IP.
Então, eu não quero...
Eu quero que dispare todos aqueles e-mails ali.
Mas eu quero que ele vá a conta gotas.
Deixa o Maltic se divertir mandando e-mail o dia inteiro ali.
Então, eu posso falar assim, nossa, eu tenho mil e-mails, eu vou pôr 10 aqui.
Então, ele pega 10 e-mails e manda.
Aí, espera...
A próxima vez que eu rodar a Chrome, ele pega mais 10 e manda.
A próxima vez que eu rodar a Chrome, ele pega até aquela pasta acabar, até os mil e-mails acabarem.
Então, sim, geralmente, quem está trocando de IP, quem troca de provedor,
quem está começando um Maltic novo,
geralmente vem aqui e você põe ali um valorzinho pequeno mesmo,
que é para o Maltic ir aos pouquinhos mandando.
Depois de uma semana, duas semanas...
Nossa, Luiz, eu mandei aqui cinco newsletters para a galera
e foi no conta gota mesmo, assim, ó.
Então, a gente pode considerar que você fez um aquecimento de IP.
Você foi aos pouquinhos,
os provedores foram recebendo seus e-mails aos poucos.
Agora, você pode vir aqui e deixar em branco.
No próximo envio, ele dispara tudo de uma vez.
Então, assim, vai de como você quer configurar, calibrar o seu Maltic, vamos dizer assim.
Por padrão, gente, a maioria dos casos fica em branco.
Você quer mesmo disparar esse e-mail de uma vez.
Mas, de novo, né?
Cada caso é um caso, cada Maltic é um Maltic diferente.
Vamos supor que você fosse assim,
Ah, Luiz, eu vou mandar com uma base muito grande
e eu quero realmente que vá aos poucos.
Eu quero que esse e-mail vá saindo ao longo do dia.
Eu não quero que todo mundo receba de uma vez.
Eu não quero que tenha muito tráfego no meu site.
Então, eu não quero chamar todo mundo ao mesmo tempo.
Eu vou chamar alguém às nomes, eu vou chamar alguém à meia-noite, entendeu?
Então, assim, o Maltic vai, toda vez que eu rodar a Chrome,
ele vai pegar X e-mails ali e vai disparar.
Então, assim, é interessante saber que isso aqui é legal de usar, né?
Nesse momento de aquecimento de IP.
Você tem lá uma base de 20 mil contatos
e você configura um e-mail para esses 20 mil contatos
e configura aqui 20, por exemplo.
Vai sair de 20 e 20.
Vai ter que rodar mil vezes a Chrome
para poder disparar todos os e-mails, né?
Talvez fique uma semana rodando aí.
para poder disparar todos os e-mails aí.
Mas é essa a ideia.
É realmente sair aos poucos.
Então, vai da estratégia de cada um, né?
Vai de como que vocês...
Tem gente que configura, por exemplo,
Chrome para rodar só em horário comercial.
Você vai lá na Chrome
e modifica lá para rodar das 8 às 18 horas.
Por exemplo, está na roda de 10 a 10 minutos,
não roda de noite.
Então, mesmo esquema.
Ele vai mandar e-mail,
mas quando for 6 e 1,
ele para de mandar e-mail.
Amanhã ele vai mandar e-mail de novo.
Então, assim, é assim que a gente trabalha
para poder fazer o mouse funcionar no modo conta-gutas, né?
Uma comunicação permanente.
Você está o tempo todo mandando e-mail
e você não quer chamar todo mundo de uma vez.
Você quer ir realmente...
Eu já usei bastante, pessoal, assim,
na Power Tic aqui,
porque...
Para fazer live, por exemplo, né?
Às vezes eu não capo todo mundo da live.
Então, assim, a gente vai dividindo mesmo o procedimento aí.
Quem assistir depois,
quem receber depois o e-mail cai na gravação.
Entendeu?
Então, assim, é comum usar, né?
Nesse processo de você fazer o aquecimento.
Caso você não queira fazer o aquecimento,
então não compensa por isso daqui.
Você vai dar um tiro no pé.
Ah, Luiz, a Rosa, Luiz,
eu tenho aqui mil contatos.
Eu quero que os mil recebam agora.
Deixe em branco.
Agora você pode configurar, Rosa,
para poder sair de 10 em 10.
Então, a Cron rodou,
manda para 10.
Daqui a 10 minutinhos,
a Cron roda de novo,
manda para mais 10.
Até a noite,
mandou os mil.
Aí você vai sempre em fatias.
Depende aí da sua estratégia.
Aqui, ó,
tem uma...
Outra opção que é legal,
que é assim,
o Maltic,
quando ele for mandar um e-mail
que está na fila,
e-mail que está na fila,
é assim,
ele tentou mandar,
não conseguiu.
O provedor reclamou.
Enfim,
algum motivo,
não deu para enviar aquele e-mail ali.
E-mail que está na fila.
Eu posso colocar aqui, ó,
um tempo,
em segundos,
que o Maltic vai esperar
para pegar aquele arquivo de novo.
Então,
ele tentou mandar um e-mail
para o Vinicius agora.
O servidor do Vinicius falou assim,
a Luiz,
eu não quero receber e-mail seu agora.
Já mandou muito e-mail para mim hoje.
ele vai esperar 900 segundos
até mandar o e-mail de novo para o Vinicius.
Esse e-mail aí.
E aqui eu estou falando para ele, ó,
que se o e-mail ficar
mais de 1.800 segundos na fila,
eu quero que ele exclua esse e-mail.
Porque daí já não vale mais,
eu não quero mais que mande mesmo.
Então, sim,
isso aqui, pessoal,
é menos usado do que o de cima ali, né,
na questão do limite de mensagem.
Mas entenda que o Maltic tem esse controle.
Travou,
e você pode configurar
quanto tempo ele vai tentando mandar,
e de chegar num tempo limite,
ele apaga o e-mail
e não tenta mais mandar para aquele cara.
Isso aqui eu nunca usei, tá?
Isso aqui eu deixo padrão ali mesmo,
nunca usei na minha vida isso aqui.
Mas eu entendo que ele tem uma aplicação, né?
Por exemplo, assim,
uma pessoa que vai fazer uma promoção hoje.
E vou espirrar só um minutinho.
Nossa, tô vendo a poeira subir na janela aqui, ó.
A pessoa vai ter uma promoção hoje às duas horas.
Mandou e-mail às nove.
Ó, chegou meio-dia, não deu?
Não precisa mandar mais,
porque daí quem recebeu, recebeu.
Então, assim,
tem uma aplicação, né?
Eu geralmente não uso.
E aí, pessoal,
tem uma outra opção aqui, ó.
Para a gente finalizar aqui
essa tela de configurações aqui,
que é a regra de frequência de envio.
Isso aqui também é uma pegadinha enorme
nos Maltes por aí.
Alguém sabe o que funciona isso aqui?
Algum de vocês?
E, ó, o Custórico já usa há bastante tempo,
o Vinícius.
Quem sabe o que funciona?
A Sarah deve saber.
Você sabe, né, Sarah?
Olha só a armadilha.
Vamos supor que a Rosa fala assim,
Luiz, eu tenho cinco departamentos aqui
que mandam e-mail.
E eu não controlo eles.
Eu sei que a hora que a Sarah quiser,
a Sarah vai abrir o Maltes e mandar o e-mail.
A hora que o Vinícius quiser,
ele vai abrir e vai mandar o e-mail.
A Sarah manda o e-mail falando de plug-in,
o Vinícius manda o e-mail falando do artigo do blog.
Então, assim, eu tenho muita gente mexendo
no meu Maltes,
que eu não consigo controlar isso aí deles.
Você pode vir aqui e falar para o Maltes o seguinte,
Maltes,
não mande mais do que três e-mails por dia
para o contato.
Então, se o Vinícius entrou,
mandou,
foi,
a Sarah entrou,
mandou,
foi,
o Tiago foi,
mandou,
foi,
a hora que a Rosa logar no Maltes,
montar um e-mail e disparar para a base,
o Maltes vai falar assim,
opa,
eu vou segurar isso aqui até amanhã,
porque já ultrapassou o limite de hoje.
Então, ele reagenda esse e-mail para amanhã.
Entendeu?
Então, assim,
é uma maneira que você tem
de fazer com que a sua equipe
não sobrecarregue os contatos com o e-mail.
Eu não fico o dia inteiro
mandando e-mail para os caras ali,
que tem gente que, assim,
eu tenho até cliente que manda e-mail o dia todo.
Assim, eu até dou uns tocos,
cara, eu recebi quatro e-mails seus hoje, né?
Assim, diferente, é demais, né?
Assim, incomoda,
entendeu?
Eu não vou sair da lista do cara
porque pega mal, né?
Mas, assim, incomoda.
Então, tem gente que fala assim,
ah, Luiz,
eu na PowerTik mando dois e-mails por semana,
então eu não incomodo ninguém.
Mas tem gente que manda mesmo.
Assim, ainda mais que a Rosa falou,
ah, Luiz,
então o rapaz tem que mexe com uma parte.
Eu tenho outro rapaz ali
que mexe com outra parte.
Eu tenho outro que mexe com outra parte.
Tem agência que tem quatro,
cinco campanhas rodando ao mesmo tempo,
no mesmo Maltes que ali.
Você pode vir aqui
e criar um bloqueio global, né?
Então, vamos supor que a pessoa
entrou em cinco campanhas diferentes.
Você não vai mandar os cinco e-mails para ela.
Você vai mandar, no máximo,
como configurei aqui, né?
Três e-mails hoje, né?
E a agenda,
ele põe mais um dia na frente
para os outros e-mails, né?
Para poder dar um espaço
para não sobrecarregar a pessoa.
Que pode ser aqui em semana e mês, né?
Então, você pode falar assim,
ah, não quero que mande mais
do que dez e-mails por mês.
Quem fica muito bravo com você
é o povo que cria o e-mail.
Porque o e-mail dele não sai, né?
Mas, assim, é uma maneira que você tem
de proteger a sua reputação, né?
Você falar assim,
nossa, vamos...
Será que eu vou permitir
que todo mundo mande e-mail o dia todo?
Eu não quero.
Eu não quero alagar os meus contatos com o e-mail.
O Vinícius perguntou se ele entra na fila.
Ele fica agendado no mouse.
É um broadcast pendente que fica.
Então, ele vai ficar com o reloginho nele.
Então, o mouse vai pôr 24 horas nesse e-mail
e amanhã ele sai,
nesse mesmo horário,
mas amanhã ele sai.
Entendendo?
Então, assim, é...
Luiz.
Oi?
E se for um e-mail urgente, por exemplo?
Aí já era.
Ele vai levar em consideração
se já foram enviados os três anteriores?
Só vai mandar amanhã.
Isso aqui, Thiago, assim,
você vai pôr um número aqui um pouco maior, né?
Então, assim,
é só mesmo para evitar um caos, vamos dizer.
Né?
Assim, naquele dia ali,
cinco equipes diferentes mandaram e-mail.
Você vai...
Você só vai...
É difícil você chegar nesse limite, né?
É difícil mandar cinco e-mails por dia para uma pessoa.
Mas, assim, é...
Se tiver um urgente...
O Mautico não entende o que é urgente e não é urgente.
Ele entendeu o que é o quarto e-mail,
ele só pode mandar três,
ele vai mandar só amanhã.
Entendeu?
Então, assim,
é mais um bloqueio mesmo, assim,
uma travinha que você põe
para evitar um caso absurdo.
Entendeu?
Mas isso daí também para e-mails de broadcast
ou só campanhas?
Para tudo.
Qualquer e-mail.
É global.
Então, assim,
geralmente você põe...
Vai zerar aqui mesmo.
Eu gosto de zerar aqui, ó.
E vir aqui nesse xizinho aqui, ó.
Para ter certeza que o Mautico não quer nada mesmo.
Então, eu estou dizendo aqui, ó.
Zerei aqui e apertei o xizinho no escolho aqui, ó.
Eu falo, ó, Mautico,
manda quando já que mandar aí
e põe na mão de Deus, né?
Só que reclamar, fazer o quê?
Mas, assim, o ideal, Thiago,
é nunca acontecer isso, né?
Assim, o ideal é não acontecer isso.
Porque...
É seguir as boas práticas, né?
É, o problema, assim,
o risco que você corre
é o cara cancelar a inscrição na lista dele
ou, pior, né?
Marcar um spam lá em você, entendeu?
Então, aqui é mais um bloqueio de segurança
que você põe.
Então, assim, a ideia é que nunca acione, entendeu?
Se um dia acionar,
assim, a mensagem maior não é assim,
nossa, a mensagem só vai amanhã.
A mensagem que é, gente,
vão pisar no freio.
Tem coisa errada aí, né?
Aquele alarme que você põe
para que ele nunca toque, entendeu?
Se um dia ele tocar,
é porque deu uma coisa muito errada mesmo, entendeu?
Aí, pessoal,
aqui no finalzinho dessa página,
dessa tela,
antes de a gente fechar aqui,
eu tenho as configurações da mensagem,
as configurações padrão do e-mail,
que também é importante, né?
Uma opção que eu tenho aqui, por exemplo,
é modificar aquele tokenzinho,
ver na web, sabe?
Não consegue ver esse e-mail,
clica aqui e veja na web.
Aí, o Tiago que gosta dos detalhes,
aí, Tiago, aqui tem um lance também.
Se a pessoa não consegue ver o e-mail,
ela tem que ir para a web,
é que tem uma coisa muito errada com o seu e-mail.
Ela tinha que conseguir ver o e-mail.
Entendeu?
Então, assim,
esse ver na web,
ele é uma situação,
assim,
calamitosa.
Como que você vai enxergar
o fato do cara clicar no ver na web?
Deu tudo errado.
Entendeu?
Não, alguma coisa está muito errada ali.
O cara tem que conseguir ver o e-mail dele
sem ser na web.
Entendeu?
Sem clicar naquele link ali.
É mais mesmo...
Esse erro seria na formatação do e-mail?
É, vamos supor sim, por exemplo.
Vou dar um exemplo bem claro para você.
Você formatou o e-mail
e explicitamente na formatação do e-mail,
você colocou as fontes na cor preta.
Por padrão,
quando a gente quer cor preta,
a gente não põe cor nenhuma.
O preto já é o padrão.
Entendeu?
Mas se eu for lá e colocar preto,
por exemplo,
formatar explicitamente para o preto,
eu uso o meu celular no dark mode.
A hora que eu abrir o seu e-mail,
eu vou ver uma tela preta.
Porque assim,
o fundo é preto e a letra está preta.
Entendi.
Entendeu, né?
Então, você não põe cor...
A cor preta não tem uma cor,
ela é padrão,
porque quem usa o dark mode,
o preto vira branco.
Mas no seu caso ali,
você fala assim,
não, eu não quero que você,
o cujo e-mail,
mexa na minha cor.
Eu estou falando assim,
essa cor tem que ser preta.
Aí, a hora que eu abrir o seu e-mail,
eu não vou ver nada.
Entendeu?
Não, porque juntou os dois pretos ali.
Entendeu?
Aí, o cara vai lá e clica no ver na web.
Aí, ele vê.
Entendeu?
Mas assim,
dando um exemplo, né?
Do que pode dar errado,
por exemplo, né?
Não carregou imagem.
Enfim,
ou o seu e-mail quebrou tudo.
Sei lá,
alguma coisa deu errado ali.
Então, sim,
eu mal acho que tem isso daqui,
porque é uma boa prática ter.
Mas, se o cara precisou vir aqui,
você tem que fazer uma reflexão.
Entendeu?
Não.
O que está acontecendo?
O que que gerou?
O que que fez o cara vir aqui?
Não era para ele vir aqui.
Entendeu?
Aqui,
o Maltic também tem uma opção,
pessoal,
que muita gente fala assim,
ah, Luiz,
não faz sentido nenhum isso aí.
Faz muito sentido.
Anexar o código de rastreamento
no corpo do e-mail.
Como que o Maltic
rastrei uma abertura?
Ele põe uma imagenzinha
de um pixelzinho transparente
lá no seu e-mail,
um gifzinho.
A hora que essa imagem é carregada,
o Maltic fala assim,
opa,
o Vinicius abriu.
Enquanto essa imagem não for carregada,
significa que o e-mail não foi aberto.
Esse é o modo como
praticamente todos os sistemas
de tracking de e-mail
funcionam.
Ele põe uma imagenzinha lá,
carregou a imagem,
significa que o e-mail foi aberto.
Mas o Maltic permite
que você venha aqui
e põe como não.
Ou seja,
eu não quero
monitorar a abertura de e-mail.
Por que, pessoal?
Por questão de lei.
Depende do seu público,
ou atendo um banco aqui,
um banco no Nordeste,
que ele não pode
monitorar a abertura de e-mail.
Ele pode monitorar clique.
Ele não pode monitorar a abertura.
Por questão de contrato mesmo,
ele não pode fazer isso daí.
Ele não pode rastrear
nesse sentido, entendeu?
Porque assim,
quando a pessoa clica,
ela explicitamente fez
uma coisa, né?
Ela quis abrir uma página.
Agora, quando a pessoa
só abre o e-mail,
é muito implícito
o que ela fez ali.
Ela leu o e-mail
na inocência, né?
Assim,
eu não posso rastrear
nesse sentido, entendeu?
Então, assim,
também foi um dos poucos casos
que eu vi usar esse daqui.
Mas o Maltic,
você pode configurar o Maltic
para ele não monitorar a abertura.
Ele não põe essa imagem lá.
Você fica 100%.
Você pode colocar um banner
no seu site, assim, ó.
GDPR Compliance.
Não,
estou dentro de acordo.
Essa emprega
segue as normas da GDPR,
porque você não monitora
a abertura de e-mail,
entendeu?
Mas assim,
aqui no Brasil,
a gente vive no Brasil,
então o limite não existe,
não é verdade?
Então, a gente vai marcar,
eu vou rastrear mesmo,
entendeu?
Isso aí, reclamar,
eu rastreio de novo, né?
E outra coisa também, né?
Assim, que...
Você pode desabilitar aqui, né?
Só que aqui teve um probleminha
deles marcar, né?
Eu acho que eles inverteram aqui, né?
Aqui eu ponho sim,
eu ponho não.
Eu devia pôr sim e não nos dois, né?
Desabilitar o monitoramento
das URLs.
Eu não só posso desabilitar
o fato de registrar a abertura,
como também posso desabilitar
o fato de não registrar o clique, né?
Que assim, aí você vai mandar
o e-mail no escuro.
Você não sabe se o cara abriu,
não sabe se o cara leu,
não sabe se o cara clicou, né?
Mas assim,
de novo, né?
Depende das suas regras.
Tem uma moda, pessoal,
na Europa,
até mesmo no Motcom que teve ali,
teve uma conversa lá
sobre isso daí, né?
Lá eles estão usando
muitas opções
de não monitorar nada.
Não monitorar nada.
Eles se comunicam
sem saber,
porque é por causa
de leis locais ali.
Lá a GDPR
pega pesado com eles, né?
Aqui com a gente,
é, aqui,
aqui enquanto ninguém reclamar,
não aconteceu.
Se você derrubou o cara na área,
o juiz não viu,
não foi pênalti,
não é verdade?
Lá não tem isso daí,
entendeu?
Lá é diferente.
Mas assim,
entenda que o Malte
tem essa opção, tá?
Então, se você pegar um cliente,
um banco,
alguma empresa,
fala assim,
ó, Luiz,
eu não posso monitorar.
Eu preciso me comunicar,
mas sem monitoramento.
Né?
Você entenda que o Malte
tem a opção aqui.
E esse último aqui,
que é um,
um,
quase um,
um,
um tiro no pé, né?
Que é você pegar
todas as imagens
que tem no corpo do e-mail
e converter ela
para a base 64
e embedar
no corpo do e-mail.
Por que que não,
por que que não pode
acontecer isso daí, gente?
Porque a pessoa pode optar
por não querer ver as imagens.
Quem configura o Outlook,
algum sistema de e-mail,
pode marcar lá,
olha,
eu não quero que carregue
nenhuma imagem.
Não quero,
não quero que carregue a imagem.
Né?
Eu conheço uma pessoa
que usa meu pai,
meu pai usa e-mail
sem carregar a imagem.
E-mail que ele conhece,
ele vai lá
e põe para carregar a imagem.
Assim,
eu tenho que,
eu tenho que respeitar isso.
A hora que eu marcar
isso daqui, ó,
a imagem vai fazer
parte do corpo do e-mail.
É como se ela fosse
anexada, né?
Ela fosse anexada
em line, né?
A imagem não é mais
num arquivo externo
que eu posso bloquear.
Ela faz parte do e-mail.
Então,
não tem como não ver
aquela imagem ali.
Então,
assim,
no mundo do e-mail,
não é legal fazer isso.
Não,
assim,
não é uma boa prática.
Tem provedor
que vai reclamar.
Né?
Então,
se eu malte que tem,
porque com certeza
vai ter alguém
que vai querer usar isso daí,
né?
Ele vai abrir as opções.
Mas,
assim,
pelo amor de Deus,
marque não nessa opção.
porque pode atrapalhar muito
em a sua taxa de entrega,
taxa de abertura,
reclamação de espanto,
isso daí, né?
E aqui embaixo,
ó,
a gente tem as opções
do unsubscribe, né?
Essa parte aqui, ó,
essa parte aqui
e essa parte aqui,
elas funcionam bem,
essas três aqui, ó.
Em todas as versões do Maltic,
no três,
no quatro,
no dois,
tanto faz.
Esses de baixo aqui, ó,
no quatro,
começou a funcionar melhor.
que é quando a pessoa
clicar no subscribe,
ela poder escolher
algumas coisas.
Ou ela cancela totalmente
o cadastro no seu Maltic,
ou ela pode escolher
alguns itens
que ela não quer receber.
O problema, pessoal,
de usar essa opção aqui,
é que, assim,
depende de como que você
configura o seu Maltic.
Então, imagina que o Vinícius
criou um, aqui, ó,
se eu vier aqui, ó,
cadê?
Aqui, ó,
mostrar preferências
de segmento.
Eu vim aqui e marquei sim.
Na hora que eu clicar lá
em cancelamento,
no e-mail,
para poder cancelar a inscrição,
o Maltic vai abrir a matéria
e vai perguntar assim,
ó, Luiz,
você quer cancelar tudo
ou você só quer sair
desses segmentos aqui?
O Vinícius foi lá
e criou um segmento
chamado assim, ó,
clientes mala.
E, putz,
a hora que eu olhei lá,
eu falei,
nossa,
eu acho que eu quero sair
do clientes mala.
Entendeu?
Não, vai aparecer lá
clientes mala.
Entendeu?
Então, assim,
eu tenho que ficar esperto
quando eu obter
essas opções aqui,
porque ele vai mostrar
as coisas para o cliente,
né?
Então, assim,
clientes problema,
clientes bomba,
entendeu?
As vezes segmentos aí
vai aparecer para o cara,
para o cara optar por ele
entrar ou não
nesse segmento aí.
Então, assim,
ficar atento
só com essa coisa.
Isso aqui, pessoal,
é um recurso legal.
É legal.
Só que, assim,
tem gente que usa isso aqui,
mas, assim,
geralmente,
quando o cara não quer,
mas quando o cara
aperta o cancelar,
a mensagem que ele deu
é que, assim,
ele não quer mesmo.
Então,
é até bom ter
esse cara apertar
o cancelar
e você não mandar
mais e-mail para ele,
porque é menos dinheiro
que você gasta
mandando e-mail para ele,
é menos um cara
na estatística
para atrapalhar
a sua taxa de abertura,
né?
Porque você vai mandar e-mail
para ele,
ele não vai abrir.
E você já percebeu
que a relação
não está boa mais.
Ele já foi para uma tela
de cancelar a inscrição.
Então, assim,
até onde compensa
investir tempo ali
naquilo ali?
Investir,
tem que eu digo assim,
investir o envio do e-mail.
Então, assim,
geralmente,
geralmente,
a gente não usa isso daqui.
Mas quem quiser
customizar a experiência
do contato,
dá para você habilitar
essas opções aqui, né?
Você quer mudar
aqui a...
Cadê?
aqui a frequência.
Frequência e segmento.
Então,
quando o cara apertar
lá uma subscribe,
o Maus vai mostrar para ele.
Você quer receber e-mail
de quanto e quantos dias?
Ah,
eu quero receber
dois e-mails por dia
ou um por semana.
Aquela opção
que a gente viu lá.
Por contato.
Você quer receber e-mail
de qual segmento aqui?
Ah,
eu não quero receber
do segmento cliente mala.
O de você configurar
um broadcast
para o cliente mala,
esse cara não recebe.
Mas se você
for mandar um e-mail
ou um broadcast
para o newsletter,
ele recebe.
Então,
assim,
vai de acordo
com o que você quer
configurar ali,
dar de opção
de customização
para os seus contatos.
Beleza?
Pegaram bem
essa parte aqui
da...
se o cliente quiser
trocar o e-mail,
por exemplo,
tem como fazer isso?
Por exemplo,
ele está com o e-mail lá,
mas naquela caixa
ele não quer mais ficar
ou, sei lá,
está muito contato,
ele quer passar
para uma outra,
tem como ele editar isso?
Por aqui não,
Rose.
Mas assim,
deixa eu pensar
na maneira de fazer isso.
Poderia fazer isso
por API,
por exemplo,
dar uma tela
para ele
pôr o e-mail
antigo,
novo e
processava isso
pelo N2N,
por exemplo,
sabe?
Mas assim,
é legal,
uma coisa que é interessante,
né?
Eu, por exemplo,
eu tenho muita newsletter,
Rosa,
que eu uso da PowerTik,
mas o meu Gmail pessoal,
eu uso ele como arquivo,
assim,
eu gosto de guardar lá,
sabe?
Você falou,
eu poderia transferir,
né?
Essas news que eu recebo
de uma,
eu poderia pôr na outra,
né?
Por padrão,
ele não tem,
mas teria como criar
uma solução para isso,
entendeu?
Nesse sentido.
Entendi.
Uma outra coisa
que o Maltic não tem,
e também, assim,
é muito discutido
na indústria,
como uma prática
não muito boa,
é você poder cadastrar
uma outra pessoa
para ela receber
o e-mail que você recebeu.
Encaminhe esse e-mail
para um amigo,
sabe aquelas opçõezinhas,
assim?
O Maltic, assim,
sempre surgiu lá
a opção de ter isso aí,
eles sempre negaram.
Eles falam que eu estou
fazendo um opt-in
no nome de terceiro.
Então, eu recebi
um e-mail
e eu vou cadastrar
o Vinicius
no Maltic do cara também
para mandar um e-mail
para o Vinicius.
E o, assim,
o certo é o Vinicius
entrar lá e colocar.
Então, o seu Maltic
não tem por essa questão
de dados mesmo,
de respeitar os dados aí, né?
Aqui no Brasil,
a gente vai tudo, né?
Aqui a gente manda,
sobe arquivo CSV
do contato,
da permissão
para o cara ler
todos os meus contatos
e manda bala.
Não, o Custódio gosta,
não é Custódio?
Aqui é assim.
Aqui é assim que funciona.
Mas, assim,
no padrão...
Aqui é complicado, né?
Mas é isso, gente.
Amanhã a gente
continua com mais uma aula.
Alguém tem alguma pergunta?
Eu não lembro de ter visto
em nenhuma ferramenta
essa possibilidade
de você mudar o e-mail.
Não lembro.
Mudar, né?
É.
Mas é legal, né, cara?
Isso é uma coisa legal, né?
É.
Eu acho que eu já vi, sim.
Não sei se é no...
Ah, não me lembro qual que foi,
mas eu acho que eu já vi, sim.
Se quer editar o contato.
Mas eu não me lembro...
Não lembro também de ter visto.
Às vezes também tem ferramenta
que pode dar a possibilidade
do cara fazer esse tipo
de personalização na configuração.
É, eu acho que sim, né?
Pode ser, porque acho que
por padrão, acho que nenhuma.
Porque, assim, no fim das contas,
é uma opção legal
para a gente, dono do marketing.
Porque eu vou continuar
com a Rose, com outro e-mail,
e não vou perder o histórico dela.
Né?
Então, assim, mas
para o usuário final,
se ele cancelar
e fizer de novo,
dá na mesma, né?
Assim,
é mais uma opção
boa para a gente, né?
É.
E às vezes ele não consegue
fazer de novo, né?
Ele não sabe como entrar
no formulário.
Porque quem é de marketing
pode saber,
mas uma pessoa, por exemplo,
no meu caso,
que é de ansiedade,
não sabe, muitas vezes,
o que fazer.
Ela quer mudar,
mas ela quer continuar recebendo,
mas não quer naquele meio, né?
Sim.
Ele não sabe.
É o público, né?
Tem público que é mais adepto
para a tecnologia.
Tem uns que não são.
E aí a gente tem que facilitar
ao máximo a vida deles, né?
Em todos os sentidos, né?
de fazer isso daí, né?
É.
É, mas legal.
Pessoal,
Luísa.
Pode falar.
Pode falar.
Luísa,
um exemplo aí,
não sei se eu
não entendi muito bem,
mas, por exemplo,
se colocar um link
em todos os e-mails,
ó,
atualizar meus dados,
por exemplo,
a pessoa pode clicar,
leva para um formulário
no Malti
que via JavaScript,
aquele um que é,
ele já traz preenchido,
então ele vai trackear,
vai mostrar quem é a pessoa.
E aí ele pode preencher os dados
e dar um submit,
atualizar meus dados.
Até nem precisaria levar
para um formulário
fora do Malti,
que até era o próprio Malti mesmo.
Como não rolaria.
Eu não sei se ele mudaria
o e-mail,
entendeu não?
Tem que testar
com o campo e-mail,
ou o preference center,
a gente vai ver ele.
Mas eu não tenho certeza
se o campo e-mail
entra na jogada,
entendeu?
Uma estratégia que eu fiz,
eu acredito que talvez
ele permita então,
porque assim,
eu fiz uma landing page
de um webinar
que nós fizemos ontem,
e eu,
para aumentar a conversão,
eu mandei um e-mail
para todo mundo,
e eu coloquei no final,
traço e-mail
no meu WordPress lá,
e eu coloquei
o formulário do Malti,
exatamente o que ele
embeda o do Malti
via JavaScript.
E aí vem o e-mail.
Aí ele já trouxe
tudo preenchido,
até eu fiz um teste,
eu tenho vários
apelidos de e-mail aqui,
aliás lá,
e aí eu troquei
até o e-mail,
ele aceitou numa boa,
mas aí assim,
eu não sei como fica
a questão de traqueamento
e tudo mais,
isso aí talvez
é um nível mais complexo.
É porque assim,
no Malti,
se for um form kiosque,
toda vez que você preencher,
a gente vai ver o kiosque também,
toda vez que você preencher ele,
ele vai criar um novo lead,
ele não traqueia o contato,
ele só vai criar lead.
Se não for kiosque,
ele atualiza o cara
que ele já tem o cookie.
Eu só não sei
se o campo do tipo e-mail,
ele faz isso,
porque o nome ele faz,
entendeu, Rosa?
Às vezes faz, Rosa,
assim,
por padrão faria.
Você manda ele
para uma página
e vai ter um formulário
normal do Malti lá.
E aí assim,
se o cara modificar,
você marca lá
para o campo vir preenchido,
pelo track
ele consegue preencher esse campo.
Se ele mudar lá
o nome e-mail,
salvar e atualizar,
aí matou o seu problema,
o cara consegue trocar
o e-mail dele.
Para você,
vai ser o mesmo contato,
porém,
com e-mail diferente.
Mas ele não vai duplicar
esse contato
por ser um campo
chave?
Então,
é que assim,
se ele não tem o cookie,
ele cria.
Se ele já tem o cookie,
ele vai sempre manter o cookie.
Entendeu?
Aí seria o cookie
que é a chave,
não o e-mail.
Entendeu?
Mesmo estando setado lá no Malti,
o e-mail também como chave,
ele vai fazer isso?
Então,
essa que é a minha dúvida,
se o campo e-mail
entra nessa daí.
Exatamente.
Porque a informação
que a gente tem
é que o cookie
que controla,
quem que é o lead,
não os dados
que estão ali.
Entendeu?
Se for realmente
o cookie que controla,
então eu posso modificar
o e-mail que ele deixa.
Agora,
se ele vai considerar o...
Se ele vai criar
um outro contato,
eu nunca testei isso daí,
mas é uma coisa legal
de testar, né?
De fazer esse teste aí,
para ver.
Porque realmente
é uma coisa interessante, né?
Uma coisa que a gente faz,
Rosi,
até na aula de entregabilidade,
a gente vai falar disso,
é de tempos em tempos
você pedir informação
para o cara
se ele quer continuar
recebendo seus e-mails, né?
E se ele quer
modificar alguma coisa,
modificar os assuntos dele,
a gente monta
uma landing pagezinha
bonita pra isso daí, sabe?
Então eu falo assim,
ô, Rosi, tudo bem, Rosi?
Olha,
vamos filtrar lá
todo mundo
há mais de um ano
na sua base.
Ô, Rosi, tudo bem?
Olha, Rosi,
você quer...
Está gostando do conteúdo?
Está achando legal o conteúdo?
Quer continuar recebendo
esse e-mail, né?
Acessa aqui, ó,
essa página
e você pode
atualizar os seus dados, né?
Para poder receber,
escolher novos conteúdos.
Dá um...
Dá um caô lá,
dá um...
Lá embaixo,
no finalzinho,
você põe...
Caso você não queira mais...
Caso você não tenha mais interesse,
você pode cancelar
a sua inscrição.
A gente faz isso, Rosi,
para poder tirar mesmo ali
aquele cara
que já não quer mais,
entendeu?
Então, assim, a ideia
o que é que é?
É esse cara que não quer mais,
ele sair por ali,
ele não atrapalha.
O que pode atrapalhar
é no momento de lançamento,
que você vai mandar um e-mail por dia,
talvez dois e-mails por dia,
esse cara ficar meio assim,
putz, de novo
o da Power Ticket aqui,
ele vai lá e marca
o botão Spam.
E isso aí atrapalha você.
Então, a gente faz essa limpeza,
fala assim, ó,
já que esse cara
já não está mais gostando mesmo,
vamos sair,
eu prefiro que ele saia,
entendeu?
Vai com Deus.
Hã?
Vai com Deus.
Vai com Deus, sabe?
Você está querendo terminar
com a namorada,
ela chega e fala assim,
ó, vamos conversar.
Putz, vamos conversar.
Entendeu?
Eu estava querendo conversar também,
sabe?
É mais ou menos isso.
Aí, assim,
é uma prática
que o pessoal usa,
entendeu?
E essa de mudar o e-mail
também é legal, né?
Porque, às vezes, assim,
o cara quer continuar recebendo ali
e ele usa um outro e-mail,
configurou um e-mail,
pega meu pai,
meu pai, minha mãe,
por exemplo,
eles usam o e-mail,
mas eles são idosos já,
então, se eles usam o e-mail,
mas, assim,
nada avançado,
entendeu?
A gente tem que fazer
muita coisa lá para ele.
Então, aquele ali é um
que se tivesse que trocar o e-mail,
eu ia perder o contato,
né?
Ele ia configurar o e-mail
no celular novo lá
e nunca mais ia abrir um antigo.
É o pessoal que descarta o e-mail.
Ali seria um caso de trocar, né?
De fazer essa campanha aí
de ter um nome,
eu não estou lembrando o nome,
ter um nome para isso daí,
ter um nome técnico, né?
Para você poder
refrescar a lista, sabe?
Para poder o cara
pôr um cargo novo
que ele tem,
o telefone novo
que ele tem,
ele poder marcar
outros assuntos
que ele queria receber.
Sim.
Atualização, né?
Atualização.
Porque, às vezes, assim,
no meu caso,
Rosa, assim,
eu tenho gente
que eu tenho seis anos
de empresa
e eu tenho gente
que está há seis anos comigo
e eu tenho,
eu tenho, assim,
o dono da empresa,
por exemplo,
mas eu tenho gente
que trabalhava com ele
que já está na terceira empresa
e continua comigo.
Então, assim,
esse cara já teve
três e-mails comigo,
entendeu?
Seria o caso de trocar, né?
Eu poderia manter
o mesmo contato
e ele...
Ah, Luiz,
não estou mais na cortica,
estou na outra empresa agora.
Então, aí,
daí ele vai...
Entendeu?
Vamos supor,
eu subi de cargo,
eu fui para The Network
lá do Vinícius lá.
Aí eu vou lá
e eu altero,
eu continuo
com a minha mesma regra,
as minhas mesmas sequências
tudo aí, né?
É assim,
é legal isso daí.
Pessoal,
tem um problema
bem recorrente mesmo.
De mudar o endereço,
ou, Pepe?
Acontece, né?
Sim, sim.
As pessoas que colocam
o e-mail empresarial,
o corporativo,
elas apresentam muito
esse tipo de problema aí.
Eu tenho tido
muito esse problema.
Então, eu já acho melhor
ser até um Gmail da vida,
aquele que não entra,
mas pelo menos
o cara não muda.
E outra, né?
Assim,
pior, né?
Também não vai dar bounce.
Porque a hora que o dono
da empresa vai cortar
o e-mail do cara,
ele gera bounce para você.
Então, o Gmail,
Hotmail,
geralmente,
ele vai demorar muito tempo
para poder começar
gerar um bounce daquilo ali, né?
O cara abandona o e-mail,
mas não apaga, né?
Vamos dizer assim.
No caso de e-mail
corporativo,
ele vai lá e apaga,
mas gera bounce.
Então, é...
Exatamente.
Eu só não consegui enviar o formulário
preenchido.
Já tentei de diversas formas
e nos meus testes,
ele não chega lá preenchido.
Na landing page, por exemplo.
Ali, assim,
você tem que estar com
um tracking do mal,
aqui na página.
Você tem que usar o formulário
naquele modo automático.
Tem que pôr ele no modo automático.
Se você pôr no modo manual,
ele não preenche.
E lá nos campos
do formulário,
na minha comportamento,
behavior,
você tem que marcar lá
autofill
para ele poder preencher os campos.
Tem que ter esses três,
essa trinca aí.
A gente vai ver também, né?
Na aula do formulário,
isso daí.
Ah, e se você tiver logado,
às vezes não aparece também.
Você tem que usar
um outro navegador aí
para poder ele manter o cookie,
entendeu?
Luiz, só um comentário.
Algo que eu fiz de estratégia
aqui para ter uma conversão
bem alta, cara.
Via e-mail,
eu percebi que o pessoal
estava assim,
poxa,
o ADT Network
já tem o e-mail dele.
Eu vou mandar um e-mail
para o Luiz.
O Luiz vai receber e-mail,
vai clicar,
vai aparecer uma landing page
para colocar o e-mail de novo.
Cara, quanto mais campo,
é mais a maior probabilidade
de realmente não ter
a conversão.
Não preenche.
Exato, aí a gente colocou
esse formulário já automático,
ele já preenchendo
com o cookie e tudo.
E embaixo eu coloquei
uma informação assim,
olha, usando o campo dinâmico.
Campo dinâmico,
acredito,
tem um outro nome.
Na verdade,
é o componente dinâmico
do Maltic.
E eu coloquei uma informação
até o nome da pessoa.
Olha, Vinícius,
como é simples.
É só você,
já está tudo preenchido,
algo assim.
É só você clicar
no botão verde acima.
Poxa, isso aumentou demais.
A gente disparou aqui
para a nossa base,
tem 13 mil contatos.
A gente disparou para eles,
a conversão foi bem alta.
Quando disparou,
que eu recebo um alerta
no meu e-mail,
todo mundo,
assim,
uma boa parte,
que eu ainda não medi isso,
mas uma boa parte
teve os cadastros ali,
porque eu facilitei
para o usuário.
Eles só davam um clique
e já realmente
ele se cadastrava
para o Webinar.
Foi bem legal, cara.
Até tem a opção também
de você ocultar
alguns campos
que você já tem, né?
Também ajuda bastante.
eu já consegui
ter vindo o meu
que quanto menor
for o formulário,
melhor.
Mas, assim,
é legal, né?
Assim,
essas estratégias, né?
Que você vai vendo.
Tem que testar a galera.
Cada público
de um jeito, né?
Assim,
de fornecer informação, né?
Tem gente
que não gosta
de informação
muito pessoal,
data,
a empresa.
Eu já comentei
em outras lives
uma vez que a gente
perguntou o nome
da empresa
e o cara estava
desempregado
e, putz,
encheu meu saco
por causa disso aí, sabe?
Aí, assim,
é sensível ao público, né?
Tem uma série
de informações
que são sensíveis
para a pessoa.
E, às vezes,
você pergunta
uma informação para o cara
e você não sabe
como é que está
o dia do cara lá.
Daí, assim,
o cara foi bem mal educado
se não respondeu
o e-mail lá, sabe?
Mas, assim,
acontece, né?
A gente tem que entender.
Eu fiquei mais esperto
com isso aí.
Eu gosto de receber.
Cara, eu recebo xingamento
todo e-mail que eu mando.
Todo e-mail que eu mando
alguém me xinga.
Então, assim,
é bom
porque ali eu percebo
como é que está a galera,
entendeu?
Na pandemia,
piorou, cara.
A pandemia,
eu não sei se o pessoal
ficou muito cheio,
assim, sabe?
Muito zaurido
com as coisas.
Na pandemia,
aumentou o número
de respostas mal educadas.
Gente que está
há anos comigo na base
e me respondeu mal educado.
Pô, cara,
de novo, cara?
Pô,
se já foram melhores,
porque eu convidei o cara
para o webinar,
tá ligado?
Aí, assim,
não tirar demais ali,
sabe?
Aí, assim,
é um negócio
mais complicado, né?
Gente,
tem que ir,
tem que pegar o menino
na escola e...
Mas amanhã
a gente continua
com o nosso papo.
Falou.
Obrigada.
