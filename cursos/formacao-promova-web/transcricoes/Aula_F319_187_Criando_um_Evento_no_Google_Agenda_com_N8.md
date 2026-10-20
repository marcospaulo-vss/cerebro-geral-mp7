---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F319"
message_id: 321
tamanho_mb: 243.97
atualizado: 2026-10-19
---

# #F319 187. Criando um Evento no Google Agenda com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `243.97 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Agora eu vou criar um evento aqui no Google Agenda, eu vou adicionar o item no calendário, eu montei um workflow, ele está disponível para download para vocês, para que vocês possam entender o passo a passo que eu fiz aqui
[00:13 - 00:25] Então olha só, o workflow é bem simples, eu vou ter um node set que vai representar o input de dados, então isso aqui pode vir do seu sistema, pode vir de um webhook, você pode buscar no banco de dados, enfim
[00:25 - 00:30] Eu estou buscando aqui um nome, um e-mail e uma data de início de uma consultoria
[00:30 - 00:35] Primeira etapa pessoal, é a gente formatar a data
[00:35 - 00:42] O Node, o calendário, ainda não tem na gravação dessa aula, estou gravando essa aula aqui em março de 2023
[00:42 - 00:45] Ainda não tem a opção de eu poder escolher um time zone
[00:45 - 00:52] Ou seja, eu não posso ir lá e dizer que eu estou criando um evento no time zone que eu estou, eu estou no time zone de São Paulo
[00:52 - 00:54] Ele vai sempre entender o UTC
[00:54 - 00:59] O problema é que quando, por exemplo, vou até mostrar para vocês aqui na aula
[00:59 - 01:01] Eu cadastrar um evento às 10 horas
[01:01 - 01:05] Ele vai entender que é às 10 horas o UTC
[01:05 - 01:08] Para mim, fica como 7 horas
[01:08 - 01:13] Tem 3 horas de diferença do nosso time zone para o time zone do UTC
[01:13 - 01:18] Então pessoal, eu preciso utilizar aqui dois nodes, date time do NTN
[01:18 - 01:23] Para poder pegar a data que eu quero e somar 3 horas para o início do evento
[01:23 - 01:27] E somar 3 horas ou mais para o final do evento
[01:27 - 01:32] Então eu recomendo que você faça essa gambiarra, vamos dizer assim, no bom sentido
[01:32 - 01:34] Para você poder ajustar
[01:34 - 01:41] É claro que se o NTN estivesse no node, na hora de criar a opção de especificar o time zone, seria fantástico
[01:41 - 01:47] Inclusive, abrir uma issue lá no NTN sobre isso, para poder inserir
[01:47 - 01:52] É só colocar lá uma opçãozinha simples do time zone, já resolveria o nosso problema
[01:52 - 01:54] Então, esse workflow aqui, ele tem isso
[01:54 - 02:00] Então eu tenho aqui no node set, representando a hora que eu quero cadastrar no meu evento, na minha agenda
[02:00 - 02:02] E eu vou fazer o que?
[02:02 - 02:03] Eu vou utilizar o node date time
[02:03 - 02:06] E eu vou calcular a data
[02:06 - 02:09] Eu vou adicionar 3 horas nesse meu campo início aqui
[02:09 - 02:12] E eu vou dar o output no próprio campo início
[02:12 - 02:15] Então ele vai entrar 10 horas
[02:15 - 02:18] Eu vou jogar para 13 e vou devolver para o mesmo campo
[02:18 - 02:20] Para continuar o meu workflow
[02:20 - 02:23] E agora eu vou calcular o final
[02:23 - 02:25] Então eu vou pegar o meu início
[02:25 - 02:28] Que está como 13 horas agora
[02:28 - 02:29] E eu vou jogar uma hora nele
[02:29 - 02:32] Então vai ser das 13 às 14 no UTC
[02:32 - 02:36] Que é o equivalente às 10 às 11 aqui no nosso time zone de São Paulo
[02:36 - 02:41] Então tem que fazer esse ajuste aí no NTN
[02:41 - 02:45] E aí sim eu vou vir aqui e vou utilizar o node do Google Calendar
[02:45 - 02:49] Então a primeira coisa a fazer é você vir aqui e importar esse workflow de exemplo
[02:49 - 02:52] E você colocar aqui a credencial correta
[02:52 - 02:54] A gente acabou de criar essa credencial aqui
[02:54 - 02:57] Eu vou usar o resource event
[02:57 - 02:58] Eu vou usar a opção create
[02:58 - 03:01] Quando você usa a opção create
[03:01 - 03:03] Ele dá a opção para você aqui
[03:03 - 03:07] Poder escolher qual é a agenda que você quer utilizar
[03:07 - 03:09] Se você compartilhar
[03:09 - 03:12] De outras contas do Gmail que você tem
[03:12 - 03:13] As agendas com essa conta aqui
[03:13 - 03:16] E você dá permissão de escrita e leitura
[03:16 - 03:18] Você pode a partir dessa única conta
[03:18 - 03:20] Criar eventos em todas as suas agendas
[03:20 - 03:22] Então ele vai ser listado para você ali
[03:22 - 03:25] A opção de escolher qual agenda você quer
[03:25 - 03:27] Não é assim a agenda padrão do usuário
[03:27 - 03:28] Pode ser qualquer agenda
[03:28 - 03:30] Então eu vou clicar aqui no meu
[03:30 - 03:32] Na minha agenda mesmo
[03:32 - 03:33] Eu vou rodar o node aqui
[03:33 - 03:35] Então começou como 10 horas
[03:35 - 03:41] E agora ele está então como 13 horas de início e 14 horas de fim
[03:41 - 03:44] Então já associei aqui os campos
[03:44 - 03:48] Coloquei aqui o campo início no campo start do evento
[03:48 - 03:51] E coloquei o fim no campo end do evento
[03:51 - 03:55] Marquei a opção de usar os reminders default aqui
[03:55 - 03:56] Lá no seu Google Agenda
[03:56 - 03:59] Com certeza você configurou os seus lembretes padrão
[03:59 - 04:02] Então aqui você está dizendo para ele respeitar essa configuração
[04:02 - 04:05] Ele vai criar o evento já com as configurações que você fez
[04:05 - 04:07] E aí pessoal
[04:07 - 04:09] Muito legal desse node
[04:09 - 04:12] É que eu tenho aqui uma série de opções que eu posso utilizar
[04:12 - 04:15] A primeira é colocar aqui o atendiz
[04:15 - 04:17] Por padrão eu, dono do evento
[04:17 - 04:18] Estou no evento
[04:18 - 04:20] Mas vamos supor que seja uma reunião
[04:20 - 04:21] Seja algum item que você queira fazer
[04:21 - 04:24] E você quer colocar outra pessoa nesse evento também
[04:24 - 04:27] Você pode utilizar ali a opção de atendiz
[04:27 - 04:28] E colocar o e-mail
[04:28 - 04:31] Quando esse evento for criado na sua agenda
[04:31 - 04:34] O próprio Google vai mandar um convite para a pessoa
[04:34 - 04:36] Poder confirmar ou não a presença no evento
[04:36 - 04:38] Isso aí é claro
[04:38 - 04:39] É um recurso padrão do Google Agenda
[04:39 - 04:42] Eu só estou informando para ele que eu vou utilizar isso
[04:42 - 04:45] Então você pode vir aqui e colocar quantos atendiz
[04:45 - 04:46] Você quiser
[04:46 - 04:48] Para esse tipo de agenda
[04:48 - 04:49] Aqui nas opções
[04:49 - 04:51] Tem uma opção que é o Summary
[04:51 - 04:52] Aqui no Summary
[04:52 - 04:53] Ele é o título do evento
[04:53 - 04:55] Eles não chamam de título
[04:55 - 04:56] Eles chamam de Summary
[04:56 - 04:58] Então o que apareceria no Google Agenda
[04:58 - 04:59] Na área de título
[04:59 - 05:01] É o que vai aparecer aqui
[05:01 - 05:03] Então deixa eu abrir meu Google Agenda para vocês verem
[05:03 - 05:06] Eu tenho aqui alguns exemplos de evento
[05:06 - 05:09] Então esse nome que aparece aqui
[05:09 - 05:11] É o campo Summary
[05:11 - 05:11] Lá do evento
[05:11 - 05:14] Então ele vai ficar dessa maneira aqui
[05:14 - 05:18] Aqui eu tenho ainda a opção de vir e colocar uma descrição se eu quiser
[05:18 - 05:22] Então nesse campo descrição você pode colocar a ata do evento
[05:22 - 05:23] Você pode colocar uma checklist
[05:23 - 05:27] A pessoa vai receber isso por e-mail quando você criar esse evento aqui
[05:27 - 05:30] Então você pode customizar um pouquinho mais ali o seu evento
[05:30 - 05:36] Mas obrigatório mesmo é só você utilizar o campo Start e o End
[05:36 - 05:38] O campo Atendias
[05:38 - 05:39] Todos os outros campos aqui
[05:39 - 05:40] Eles não são obrigatórios
[05:40 - 05:42] Aqui tem algumas coisas importantes
[05:42 - 05:44] Principalmente para quem é
[05:44 - 05:46] Utiliza o Google Agenda no dia a dia
[05:46 - 05:49] Eu vou dizer para vocês que eu utilizo o Google Agenda todos os dias
[05:49 - 05:50] De domingo a domingo
[05:50 - 05:52] E é importante
[05:52 - 05:54] Esses pequenos detalhes aqui
[05:54 - 05:56] Porque diz muito respeito
[05:56 - 05:58] Como que a gente tem essa relação com a agenda
[05:58 - 06:00] O tempo é o item mais escasso que a gente tem
[06:00 - 06:01] Ele é inexorável
[06:01 - 06:01] Ele vai acontecer
[06:01 - 06:03] A gente estando aqui ou não
[06:03 - 06:04] O tempo vai passar
[06:04 - 06:07] Então a gente tem que cuidar bem dele
[06:07 - 06:08] Aqui no Google Agenda
[06:08 - 06:09] A gente tem algumas opções
[06:09 - 06:11] Bem interessantes
[06:11 - 06:11] Que é o seguinte
[06:11 - 06:13] Eu posso criar um evento
[06:13 - 06:14] Colocando uma data de início
[06:14 - 06:15] Uma data de fim nele
[06:15 - 06:17] Ou eu posso criar um evento
[06:17 - 06:18] Marcando só uma data
[06:18 - 06:20] E dizendo que ele é um evento para o dia todo
[06:20 - 06:21] Ao day
[06:21 - 06:23] E depois eu vou lá e coloco uma hora específica
[06:23 - 06:24] Customizada
[06:24 - 06:26] Aqui também eu tenho a opção
[06:26 - 06:29] De mostrar como que eu quero
[06:29 - 06:32] Estar nesse evento
[06:32 - 06:35] Para quem usa o conceito chamado time blocking
[06:35 - 06:39] Você vai predefinir alguns eventos na sua agenda
[06:39 - 06:41] E você vai colocar outros eventos por cima
[06:41 - 06:43] Daqueles blocos que você cria
[06:43 - 06:44] Eu uso essa metodologia
[06:44 - 06:47] Então o meu bloco de tempo
[06:47 - 06:49] Ele mostra que eu estou disponível
[06:49 - 06:53] Os meus eventos mostram que eu estou ocupado
[06:53 - 06:55] Então aqui você tem o disponível e o ocupado
[06:55 - 06:56] Quer dizer o que?
[06:56 - 06:58] Quer dizer que se algum outro sistema
[06:58 - 07:00] Quiser colocar um evento
[07:00 - 07:01] Naquela hora ali
[07:01 - 07:01] Ele não deixa
[07:01 - 07:03] Então se você usa o Calendly
[07:03 - 07:04] O Cal
[07:04 - 07:05] Algum outro sistema
[07:05 - 07:07] Que faz gerenciamento de agenda
[07:07 - 07:09] Todo evento que você põe como buzz
[07:09 - 07:10] Ali
[07:10 - 07:11] Como você põe como ocupado
[07:11 - 07:12] Ele não deixa você criar outro por cima
[07:12 - 07:13] Então é legal
[07:13 - 07:15] A API do Google tem isso daqui
[07:15 - 07:16] A API do NetJane tem isso daqui
[07:16 - 07:18] E permitir que eu customize isso
[07:18 - 07:20] Outro ponto importante aqui também
[07:20 - 07:20] Pessoal
[07:20 - 07:21] É
[07:21 - 07:25] Você permitir que os seus atendidos aqui
[07:25 - 07:27] Eles convidem outras pessoas
[07:27 - 07:29] Ou até mesmo você vir aqui
[07:29 - 07:32] E permitir que eles modifiquem o evento
[07:32 - 07:35] É muito comum fazer uma consultoria assim
[07:35 - 07:36] É você deixar livre para o cliente
[07:36 - 07:37] Poder organizar o horário melhor
[07:37 - 07:38] Então eu vou lá
[07:38 - 07:39] Coloco o melhor horário para mim
[07:39 - 07:40] E eu falo para ele
[07:40 - 07:42] Se não dá bom para você esse horário
[07:42 - 07:43] Você tem permissão ali
[07:43 - 07:45] Para poder escolher um outro horário
[07:45 - 07:46] Mais disponível
[07:46 - 07:46] Então
[07:46 - 07:48] Você pode vir aqui pela API
[07:48 - 07:50] E fazer também essa marcação
[07:50 - 07:51] Muito, muito bom
[07:51 - 07:52] E aqui pessoal
[07:52 - 07:53] Tem esse item
[07:53 - 07:55] Que é legal para caramba
[07:55 - 07:55] Do Google Agenda
[07:55 - 07:56] Que é permitir
[07:56 - 07:58] Que os seus
[07:58 - 07:59] Atendidos ali
[07:59 - 08:01] Que as pessoas que estão no seu evento
[08:01 - 08:03] Visualizem outras pessoas
[08:03 - 08:04] Que também estão no evento
[08:04 - 08:06] Só que
[08:06 - 08:07] Eu vejo muito isso
[08:07 - 08:08] Porque eu faço parte
[08:08 - 08:09] De alguns grupos
[08:09 - 08:09] Vamos supor
[08:09 - 08:11] Eu faço parte do grupo do Maltic
[08:11 - 08:12] Fechado
[08:12 - 08:13] Eu faço parte do Elementor
[08:13 - 08:14] Então às vezes
[08:14 - 08:16] Eles mandam alguns eventos
[08:16 - 08:16] De anúncio
[08:16 - 08:18] Uma reunião ali
[08:18 - 08:20] Com a comunidade interna ali
[08:20 - 08:21] E eles colocam
[08:21 - 08:23] Vem para mim esse evento
[08:23 - 08:23] Mas
[08:23 - 08:24] Eu sei que
[08:24 - 08:26] Não é só eu que está ali
[08:26 - 08:27] Tem muita gente ali
[08:27 - 08:28] Naquele evento também
[08:28 - 08:30] Outro ponto legal também
[08:30 - 08:31] Que eu vejo muita utilização hoje
[08:31 - 08:32] Para quem faz
[08:32 - 08:32] Inbound Marketing
[08:32 - 08:34] É utilizar isso daqui
[08:34 - 08:35] Quando você faz um webinar
[08:35 - 08:37] Então você vai no seu webinar
[08:37 - 08:39] E você cria um evento na agenda
[08:39 - 08:42] Todo mundo que se inscrever no webinar
[08:42 - 08:42] Você vem aqui
[08:42 - 08:44] E coloca como um atendi
[08:44 - 08:45] Naquele evento
[08:45 - 08:47] E aí você vem aqui
[08:47 - 08:48] E marca que uma pessoa
[08:48 - 08:49] Não pode ver a outra
[08:49 - 08:50] Por questões de privacidade também
[08:50 - 08:52] Então é um recurso legal
[08:52 - 08:52] De ter no Google Agenda
[08:52 - 08:54] Tem muita aplicabilidade para isso
[08:54 - 08:56] Para quem usa bastante
[08:56 - 08:56] Agenda
[08:56 - 08:58] E quer fazer uma automação
[08:58 - 08:59] É legal ver que eles
[08:59 - 09:00] Se preocuparam
[09:00 - 09:01] Que o pessoal do Antoine
[09:01 - 09:02] Se preocupou com isso daí
[09:02 - 09:03] Você pode pôr o local
[09:03 - 09:04] Da sua reunião
[09:04 - 09:06] Você pode colocar
[09:06 - 09:07] Um limite máximo
[09:07 - 09:08] De atendiz
[09:08 - 09:11] Se você pode até repetir o evento
[09:11 - 09:12] Caso você queira
[09:12 - 09:12] Então se for um evento
[09:12 - 09:15] Você pode marcar uma opção aqui
[09:15 - 09:16] De enviar o update
[09:16 - 09:18] Quando você
[09:18 - 09:19] Fizer a alteração
[09:19 - 09:20] Essa
[09:20 - 09:21] Você pode rodar uma alteração
[09:21 - 09:22] No meu evento
[09:22 - 09:23] Se eu quero mandar um e-mail
[09:23 - 09:24] Para eles ou não
[09:24 - 09:25] Você pode vir aqui
[09:25 - 09:25] Como não
[09:25 - 09:27] Vou criar um evento
[09:27 - 09:28] Eu vou alterar o evento
[09:28 - 09:29] Mas não quero mandar nenhum e-mail
[09:29 - 09:31] De atualização
[09:31 - 09:32] Nenhum alert
[09:32 - 09:32] Para as pessoas
[09:32 - 09:34] Então é legal
[09:34 - 09:35] Tem muita opção aqui
[09:35 - 09:37] Bate o olho aqui
[09:37 - 09:37] Explora
[09:37 - 09:39] Porque esse node aqui
[09:39 - 09:40] Deixa eu rodar para vocês
[09:40 - 09:40] Verem aqui
[09:40 - 09:41] Como é que ele ficou
[09:41 - 09:43] Eu vou rodar esse
[09:43 - 09:44] Esse item
[09:44 - 09:45] Ele vai criar um item
[09:45 - 09:46] Aqui na minha agenda
[09:46 - 09:46] Na minha agenda
[09:46 - 09:48] Então vai criar as 10
[09:48 - 09:48] Olha lá
[09:48 - 09:49] Marcou a consultoria
[09:49 - 09:50] Com a promo web
[09:50 - 09:50] As 10 da manhã
[09:50 - 09:51] Porque eu fiz aquele cálculo
[09:51 - 09:52] De horas ali
[09:52 - 09:53] Então é um node
[09:53 - 09:54] Que compensa muito
[09:54 - 09:55] Você explorar
[09:55 - 09:57] Tem muita aplicabilidade
[09:57 - 09:58] Em cima dele
[09:58 - 09:59] Tanto para você
[09:59 - 09:59] Poder se organizar
[09:59 - 10:00] No seu dia a dia
[10:00 - 10:01] Quanto para você também
[10:01 - 10:03] Repassar isso para cliente
[10:03 - 10:05] Utilizar a agenda
[10:05 - 10:05] É um item
[10:05 - 10:06] Fantástico
[10:06 - 10:07] Um item assim
[10:07 - 10:08] Fora de série
[10:08 - 10:08] Para quem
[10:08 - 10:10] Tem o tempo escasso
[10:10 - 10:10] Lembrando que
[10:10 - 10:12] O nosso maior bem
[10:12 - 10:12] É o tempo
[10:12 - 10:13] A gente tem um tempo aqui
[10:13 - 10:14] A gente tem um tempo vivo
[10:14 - 10:15] A gente tem um tempo
[10:15 - 10:17] A cumprir
[10:17 - 10:18] Ninguém sabe
[10:18 - 10:19] Em qual posão
[10:19 - 10:20] Da fila que a gente está
[10:20 - 10:21] Então a gente tem que aproveitar
[10:21 - 10:22] Muito bem o tempo
[10:22 - 10:23] Que é dado para a gente
[10:23 - 10:24] Então ficar atento
[10:24 - 10:24] A gente
[10:24 - 10:26] Esse node aqui
[10:26 - 10:27] Ajuda bastante
[10:27 - 10:28] Mesmo no dia a dia
[10:28 - 10:29] Para quem quer
[10:29 - 10:30] Gerenciar aqui uma agenda
[10:30 - 10:32] Seja a sua própria
[10:32 - 10:33] Seja um cliente seu
[10:33 - 10:33] Que é dentista
[10:33 - 10:34] Divogado
[10:34 - 10:35] Uma pessoa que precisa
[10:35 - 10:37] Trabalhar com horas marcadas
[10:37 - 10:41] Tem muita opção aqui para você utilizar com o Node Google Agenda.

---

## 📄 Transcrição Integral Contínua

Agora eu vou criar um evento aqui no Google Agenda, eu vou adicionar o item no calendário, eu montei um workflow, ele está disponível para download para vocês, para que vocês possam entender o passo a passo que eu fiz aqui
Então olha só, o workflow é bem simples, eu vou ter um node set que vai representar o input de dados, então isso aqui pode vir do seu sistema, pode vir de um webhook, você pode buscar no banco de dados, enfim
Eu estou buscando aqui um nome, um e-mail e uma data de início de uma consultoria
Primeira etapa pessoal, é a gente formatar a data
O Node, o calendário, ainda não tem na gravação dessa aula, estou gravando essa aula aqui em março de 2023
Ainda não tem a opção de eu poder escolher um time zone
Ou seja, eu não posso ir lá e dizer que eu estou criando um evento no time zone que eu estou, eu estou no time zone de São Paulo
Ele vai sempre entender o UTC
O problema é que quando, por exemplo, vou até mostrar para vocês aqui na aula
Eu cadastrar um evento às 10 horas
Ele vai entender que é às 10 horas o UTC
Para mim, fica como 7 horas
Tem 3 horas de diferença do nosso time zone para o time zone do UTC
Então pessoal, eu preciso utilizar aqui dois nodes, date time do NTN
Para poder pegar a data que eu quero e somar 3 horas para o início do evento
E somar 3 horas ou mais para o final do evento
Então eu recomendo que você faça essa gambiarra, vamos dizer assim, no bom sentido
Para você poder ajustar
É claro que se o NTN estivesse no node, na hora de criar a opção de especificar o time zone, seria fantástico
Inclusive, abrir uma issue lá no NTN sobre isso, para poder inserir
É só colocar lá uma opçãozinha simples do time zone, já resolveria o nosso problema
Então, esse workflow aqui, ele tem isso
Então eu tenho aqui no node set, representando a hora que eu quero cadastrar no meu evento, na minha agenda
E eu vou fazer o que?
Eu vou utilizar o node date time
E eu vou calcular a data
Eu vou adicionar 3 horas nesse meu campo início aqui
E eu vou dar o output no próprio campo início
Então ele vai entrar 10 horas
Eu vou jogar para 13 e vou devolver para o mesmo campo
Para continuar o meu workflow
E agora eu vou calcular o final
Então eu vou pegar o meu início
Que está como 13 horas agora
E eu vou jogar uma hora nele
Então vai ser das 13 às 14 no UTC
Que é o equivalente às 10 às 11 aqui no nosso time zone de São Paulo
Então tem que fazer esse ajuste aí no NTN
E aí sim eu vou vir aqui e vou utilizar o node do Google Calendar
Então a primeira coisa a fazer é você vir aqui e importar esse workflow de exemplo
E você colocar aqui a credencial correta
A gente acabou de criar essa credencial aqui
Eu vou usar o resource event
Eu vou usar a opção create
Quando você usa a opção create
Ele dá a opção para você aqui
Poder escolher qual é a agenda que você quer utilizar
Se você compartilhar
De outras contas do Gmail que você tem
As agendas com essa conta aqui
E você dá permissão de escrita e leitura
Você pode a partir dessa única conta
Criar eventos em todas as suas agendas
Então ele vai ser listado para você ali
A opção de escolher qual agenda você quer
Não é assim a agenda padrão do usuário
Pode ser qualquer agenda
Então eu vou clicar aqui no meu
Na minha agenda mesmo
Eu vou rodar o node aqui
Então começou como 10 horas
E agora ele está então como 13 horas de início e 14 horas de fim
Então já associei aqui os campos
Coloquei aqui o campo início no campo start do evento
E coloquei o fim no campo end do evento
Marquei a opção de usar os reminders default aqui
Lá no seu Google Agenda
Com certeza você configurou os seus lembretes padrão
Então aqui você está dizendo para ele respeitar essa configuração
Ele vai criar o evento já com as configurações que você fez
E aí pessoal
Muito legal desse node
É que eu tenho aqui uma série de opções que eu posso utilizar
A primeira é colocar aqui o atendiz
Por padrão eu, dono do evento
Estou no evento
Mas vamos supor que seja uma reunião
Seja algum item que você queira fazer
E você quer colocar outra pessoa nesse evento também
Você pode utilizar ali a opção de atendiz
E colocar o e-mail
Quando esse evento for criado na sua agenda
O próprio Google vai mandar um convite para a pessoa
Poder confirmar ou não a presença no evento
Isso aí é claro
É um recurso padrão do Google Agenda
Eu só estou informando para ele que eu vou utilizar isso
Então você pode vir aqui e colocar quantos atendiz
Você quiser
Para esse tipo de agenda
Aqui nas opções
Tem uma opção que é o Summary
Aqui no Summary
Ele é o título do evento
Eles não chamam de título
Eles chamam de Summary
Então o que apareceria no Google Agenda
Na área de título
É o que vai aparecer aqui
Então deixa eu abrir meu Google Agenda para vocês verem
Eu tenho aqui alguns exemplos de evento
Então esse nome que aparece aqui
É o campo Summary
Lá do evento
Então ele vai ficar dessa maneira aqui
Aqui eu tenho ainda a opção de vir e colocar uma descrição se eu quiser
Então nesse campo descrição você pode colocar a ata do evento
Você pode colocar uma checklist
A pessoa vai receber isso por e-mail quando você criar esse evento aqui
Então você pode customizar um pouquinho mais ali o seu evento
Mas obrigatório mesmo é só você utilizar o campo Start e o End
O campo Atendias
Todos os outros campos aqui
Eles não são obrigatórios
Aqui tem algumas coisas importantes
Principalmente para quem é
Utiliza o Google Agenda no dia a dia
Eu vou dizer para vocês que eu utilizo o Google Agenda todos os dias
De domingo a domingo
E é importante
Esses pequenos detalhes aqui
Porque diz muito respeito
Como que a gente tem essa relação com a agenda
O tempo é o item mais escasso que a gente tem
Ele é inexorável
Ele vai acontecer
A gente estando aqui ou não
O tempo vai passar
Então a gente tem que cuidar bem dele
Aqui no Google Agenda
A gente tem algumas opções
Bem interessantes
Que é o seguinte
Eu posso criar um evento
Colocando uma data de início
Uma data de fim nele
Ou eu posso criar um evento
Marcando só uma data
E dizendo que ele é um evento para o dia todo
Ao day
E depois eu vou lá e coloco uma hora específica
Customizada
Aqui também eu tenho a opção
De mostrar como que eu quero
Estar nesse evento
Para quem usa o conceito chamado time blocking
Você vai predefinir alguns eventos na sua agenda
E você vai colocar outros eventos por cima
Daqueles blocos que você cria
Eu uso essa metodologia
Então o meu bloco de tempo
Ele mostra que eu estou disponível
Os meus eventos mostram que eu estou ocupado
Então aqui você tem o disponível e o ocupado
Quer dizer o que?
Quer dizer que se algum outro sistema
Quiser colocar um evento
Naquela hora ali
Ele não deixa
Então se você usa o Calendly
O Cal
Algum outro sistema
Que faz gerenciamento de agenda
Todo evento que você põe como buzz
Ali
Como você põe como ocupado
Ele não deixa você criar outro por cima
Então é legal
A API do Google tem isso daqui
A API do NetJane tem isso daqui
E permitir que eu customize isso
Outro ponto importante aqui também
Pessoal
É
Você permitir que os seus atendidos aqui
Eles convidem outras pessoas
Ou até mesmo você vir aqui
E permitir que eles modifiquem o evento
É muito comum fazer uma consultoria assim
É você deixar livre para o cliente
Poder organizar o horário melhor
Então eu vou lá
Coloco o melhor horário para mim
E eu falo para ele
Se não dá bom para você esse horário
Você tem permissão ali
Para poder escolher um outro horário
Mais disponível
Então
Você pode vir aqui pela API
E fazer também essa marcação
Muito, muito bom
E aqui pessoal
Tem esse item
Que é legal para caramba
Do Google Agenda
Que é permitir
Que os seus
Atendidos ali
Que as pessoas que estão no seu evento
Visualizem outras pessoas
Que também estão no evento
Só que
Eu vejo muito isso
Porque eu faço parte
De alguns grupos
Vamos supor
Eu faço parte do grupo do Maltic
Fechado
Eu faço parte do Elementor
Então às vezes
Eles mandam alguns eventos
De anúncio
Uma reunião ali
Com a comunidade interna ali
E eles colocam
Vem para mim esse evento
Mas
Eu sei que
Não é só eu que está ali
Tem muita gente ali
Naquele evento também
Outro ponto legal também
Que eu vejo muita utilização hoje
Para quem faz
Inbound Marketing
É utilizar isso daqui
Quando você faz um webinar
Então você vai no seu webinar
E você cria um evento na agenda
Todo mundo que se inscrever no webinar
Você vem aqui
E coloca como um atendi
Naquele evento
E aí você vem aqui
E marca que uma pessoa
Não pode ver a outra
Por questões de privacidade também
Então é um recurso legal
De ter no Google Agenda
Tem muita aplicabilidade para isso
Para quem usa bastante
Agenda
E quer fazer uma automação
É legal ver que eles
Se preocuparam
Que o pessoal do Antoine
Se preocupou com isso daí
Você pode pôr o local
Da sua reunião
Você pode colocar
Um limite máximo
De atendiz
Se você pode até repetir o evento
Caso você queira
Então se for um evento
Você pode marcar uma opção aqui
De enviar o update
Quando você
Fizer a alteração
Essa
Você pode rodar uma alteração
No meu evento
Se eu quero mandar um e-mail
Para eles ou não
Você pode vir aqui
Como não
Vou criar um evento
Eu vou alterar o evento
Mas não quero mandar nenhum e-mail
De atualização
Nenhum alert
Para as pessoas
Então é legal
Tem muita opção aqui
Bate o olho aqui
Explora
Porque esse node aqui
Deixa eu rodar para vocês
Verem aqui
Como é que ele ficou
Eu vou rodar esse
Esse item
Ele vai criar um item
Aqui na minha agenda
Na minha agenda
Então vai criar as 10
Olha lá
Marcou a consultoria
Com a promo web
As 10 da manhã
Porque eu fiz aquele cálculo
De horas ali
Então é um node
Que compensa muito
Você explorar
Tem muita aplicabilidade
Em cima dele
Tanto para você
Poder se organizar
No seu dia a dia
Quanto para você também
Repassar isso para cliente
Utilizar a agenda
É um item
Fantástico
Um item assim
Fora de série
Para quem
Tem o tempo escasso
Lembrando que
O nosso maior bem
É o tempo
A gente tem um tempo aqui
A gente tem um tempo vivo
A gente tem um tempo
A cumprir
Ninguém sabe
Em qual posão
Da fila que a gente está
Então a gente tem que aproveitar
Muito bem o tempo
Que é dado para a gente
Então ficar atento
A gente
Esse node aqui
Ajuda bastante
Mesmo no dia a dia
Para quem quer
Gerenciar aqui uma agenda
Seja a sua própria
Seja um cliente seu
Que é dentista
Divogado
Uma pessoa que precisa
Trabalhar com horas marcadas
Tem muita opção aqui para você utilizar com o Node Google Agenda.
