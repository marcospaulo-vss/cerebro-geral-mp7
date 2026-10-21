---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F403"
message_id: 405
tamanho_mb: 281.52
atualizado: 2026-10-19
---

# #F403 23. Recebendo Eventos da Evolution no RabbitMQ

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `281.52 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, então eu estou aqui no meu Rabbit, já recebendo aqui alguns eventos da Evolution e eu vou configurar o meu NHN para poder se conectar aqui a esse Rabbit e eu poder carregar esses eventos só para mostrar para vocês como que você recebe isso, como que vem o formato que vem para vocês, tá?
[00:18 - 00:34] Então a primeira etapa aqui pessoal é configurar credencial, isso aqui é importante porque eu vou atualizar o curso, vocês podem ficar tranquilo que teve algumas mudanças, vai ter mais duas mudanças, eu vou atualizar o curso depois dessas duas mudanças, mas eu acho que nesse ano ainda a gente deve fazer algum upgradezinho do NHN aí.
[00:34 - 00:45] A credencial ficava aqui embaixo do Home, aí pessoal ela veio para cá, mas é a mesma credencial, só não está aqui, está aqui agora, então aqui você vai encontrar a credencial.
[00:45 - 01:15] Eu vou digitar aqui do Rabbit, para me conectar aqui ao Rabbit, e aqui pessoal ele pede para mim o Hostname, então se você não fez o curso de Rabbit, eu recomendo que você faça o nosso curso de Rabbit, de NHN, lá você vai aprender a mexer muito melhor aqui com as filas, mas o Hostname pessoal, no Docker é sempre o nome do serviço, então o nome do meu Rabbit, o nome do meu serviço é esse daqui ó, RabbitMQ, então esse cara aqui ó, ele é o Hostname.
[01:15 - 01:36] A porta 5672, o usuário pessoal, você pode vir aqui ó, e usar o usuário que você configurou, o meu como eu sou muito criativo, eu coloquei o nome do usuário como usuário e a senha pus como senha, tá, para fim didático, tá gente, não façam isso pelo amor de Deus, até porque o Rabbit ele é acessível no painel e aí qualquer pessoa vai descobrir.
[01:36 - 02:00] E esse meu que eu reseto ele todo dia, então não tem problema, Virtual Host pessoal, o Virtual Host padrão que nós usamos é o Default, sempre lembrando que esse nome pessoal, foi o que eu coloquei ali, você pode também colocar o seu, o mais importante é, esse não é um padrão do Rabbit, é um padrão que eu coloquei ali, o padrão do Rabbit é uma barra, igual tá aqui ó, o Virtual Host padrão dele é barra.
[02:00 - 02:08] Então, no nosso caso, vamos colocar o Default aqui, tá, feito isso pessoal, você vai clicar aqui e vai salvar, eu vou salvar a conexão.
[02:08 - 02:21] Ele faz um teste real, o NHN cada vez mais, ele faz teste real de conexão, quer dizer o que? Quer dizer que ele foi realmente no Rabbit e conectou lá, por isso que ele deu sucesso.
[02:21 - 02:33] Então quando você apertar o salvar pessoal, se você errou senha, se você errou o nome do Rabbit, se você errou o nome do usuário, se você errou o nome do Virtual Host, vai dar erro aqui, tá, ele não vai marcar que foi com sucesso.
[02:33 - 03:00] E por fim, uma boa prática, né, vamos nomear aqui ó, Rabbit Evolution, dá um nomezinho pessoal, não custa nada, fica muito mais organizada a sua instalação, fica mais fácil pra você, tá, então, estou aqui com o meu Rabbit conectado, o Chrome reclama, como eu coloquei um usuário chamado usuário, uma senha chamado senha, o Chrome vai sempre reclamar que ele vai infernizar eu aqui, mas faz parte do curso, tá gente?
[03:00 - 03:02] Vocês aí não façam isso, tá.
[03:03 - 03:12] Próximo passo aqui pessoal, eu vou criar então um workflow, né, eu vou criar um workflow aqui do zero, qual que vai ser o node que eu vou colocar aqui?
[03:13 - 03:26] Rabbit MQ Trigger, então, olha lá, ele mostra o evento, né, on new Rabbit MQ Event, né, ao acontecer o novo evento no Rabbit MQ, como eu tenho uma credencial só,
[03:26 - 03:49] ele já selecionou pra mim, caso você tenha mais de uma credencial, ele vai pegar a primeira que foi criada, então, por isso que é importante você nomear, porque às vezes você tem mais de um Rabbit, ou você tem mais de um virtual host no seu Rabbit, tem que criar conexão diferente pra ele, por isso que é importante estudar, que é importante organizar, porque assim você não cai em cilada pessoal.
[03:50 - 04:00] Aqui pessoal, ó, eu vou ter que preencher nesse cara aqui o nome da fila, vamos pegar aqui esse chat update, então qual que é o nome da minha fila pessoal?
[04:00 - 04:04] É isso daqui, ó, pessoal.chats.update, tá gente?
[04:05 - 04:21] Lembrando sempre com ressalvas, Luiz, mas não é pra colocar ponto no nome da fila, pessoal, não é obrigatório, não é um problema técnico, é uma escolha que o Davidson fez, e eu particularmente acho que fica muito bom, não vejo problema nenhum isso daí.
[04:21 - 04:27] Se você vier aqui, apertar o test step, tá, o que que vai acontecer, pessoal?
[04:28 - 04:33] Tem uma mudança aqui, importante em relação a versões anteriores do Rabbit.
[04:33 - 04:44] O NHN, ele rodava até ali versão 1, vai, até a última versão que funcionou, né, a 1.20, ele rodava o Rabbit no modo estrito.
[04:45 - 04:48] Esse modo estrito, pessoal, ele é bom e ele é ruim.
[04:49 - 04:52] Ele é bom porque ele força você a fazer a coisa direito.
[04:53 - 05:04] Então, se você não é cuidadoso, se você não é atencioso, se você não liga pra padrão, se você acha que simplesmente eu vou importar um negócio, ainda vivo nesse mundo, que, ah, vou importar, aqui vai funcionar.
[05:04 - 05:06] O Rabbit não rodava legal, não.
[05:07 - 05:12] Agora, pessoal, eles corrigiram, eles fizeram uma série de modificações no Node, tiraram o modo estrito.
[05:13 - 05:19] Então, na gravação dessa aula aqui, pessoal, se futuramente eles voltarem o modo estrito, eu atualizo a aula pra vocês.
[05:19 - 05:21] Mas, na prática, o que que implica?
[05:22 - 05:32] Se você assistiu o nosso outro curso de Rabbit, eu tinha que vir aqui e colocar os cabeçalhos aqui, né, os argumentos falando assim, olha, essa fila aqui, ela é uma fila tal.
[05:32 - 05:34] Eu tinha que colocar que ela é uma fila quorum.
[05:34 - 05:36] Eu tinha que falar que ela era o durável.
[05:37 - 05:43] Eu tinha que vir aqui e replicar no meu consumer, esse cara aqui é um consumer, eu tinha que replicar nele informações da fila.
[05:44 - 05:45] Agora, pessoal, não precisa.
[05:47 - 05:54] Só que tudo que é fácil, pessoal, e eu tenho, eu como, como mentor, eu tenho que jogar a real em vocês, eu não quero que vocês fiquem bravos comigo.
[05:55 - 05:56] Isso aqui, pessoal, vai emburrecer a galera.
[05:57 - 05:58] Por quê?
[05:58 - 06:00] Porque a fila, pessoal, é um negócio que é muito importante.
[06:01 - 06:05] Então, eu não posso operar ela tanto no modo automático.
[06:05 - 06:09] Quem tem que ser automático aqui, pessoal, é o PC, é o robô, não eu.
[06:09 - 06:10] Eu sou humano.
[06:11 - 06:16] Então, eu tenho que, eu gosto de ter essa tensão de vir aqui e falar, estou mexendo nessa fila.
[06:16 - 06:18] Nossa, tem que pegar esse argumento aqui, ó.
[06:18 - 06:20] E eu vou colocar esse argumento também aqui.
[06:20 - 06:26] O tipo de fila, a chave e o valor.
[06:26 - 06:27] Por quê, pessoal?
[06:27 - 06:28] Para que você faça com um pouco mais de cuidado.
[06:29 - 06:32] Para que você não saia simplesmente apertando o botão.
[06:32 - 06:40] Então, agora, pessoal, infelizmente o NHN, ao meu ver, é bom em termos de uso, é bom.
[06:41 - 06:42] Em termos de uso, é bom.
[06:42 - 06:43] Para o NHN, é bom.
[06:44 - 06:47] Para a gente aqui, eu como mentor, para mim é ruim.
[06:47 - 06:48] Por quê, pessoal?
[06:48 - 06:51] Porque ele está indo para um caminho muito fácil.
[06:52 - 06:58] O problema do caminho muito fácil, pessoal, é que essa facilidade, ela vai ajudar o cara que não sabe nada a usar.
[06:58 - 06:59] E eu sou a favor disso.
[07:00 - 07:04] O problema, e eu que não sou a favor, é que o cara que sabe, eu vou nivelar ele por baixo.
[07:05 - 07:06] Eu não vou jogar esse cara para cima.
[07:07 - 07:08] Vou falar, cara, você vai ficar cada vez melhor.
[07:08 - 07:08] Não.
[07:08 - 07:16] Ó, você pode emburrecer, porque se você der um passo para trás aí, você vai ficar igual esse cara aqui, que está lá atrás também.
[07:16 - 07:18] E todos vocês vão conseguir utilizar.
[07:19 - 07:23] Então, pessoal, na prática, é bom, é produtivo, é um monte de coisa boa, pessoal.
[07:23 - 07:26] Mas eu queria muito que vocês guardassem essa mensagem com vocês, pessoal.
[07:26 - 07:30] De assim, não é que você não tem que usar coisa fácil.
[07:31 - 07:33] Mas é que se teste, às vezes.
[07:33 - 07:36] Pega alguma coisa assim e fala, não, eu vou rodar isso aqui, eu vou fazer isso daqui.
[07:37 - 07:37] Por quê?
[07:37 - 07:39] Porque eu preciso fazer a minha cabeça funcionar.
[07:40 - 07:41] Pessoal, é igual andar de bicicleta.
[07:41 - 07:43] Chega uma hora que você sobe na bicicleta, você fica todo torto.
[07:44 - 07:47] Esses dias eu subi numa moto, nossa, eu andei em moto, 10 anos de moto, pessoal.
[07:47 - 07:48] Eu subi na moto esse dia, eu não conseguia.
[07:49 - 07:50] Dirigir carro, vai dar uma ré.
[07:51 - 07:52] Põe a primeira marcha no carro, pessoal.
[07:52 - 07:54] Eu não consigo andar de carro.
[07:54 - 07:56] Eu não consigo pôr a primeira marcha em um carro.
[07:56 - 07:59] Fui tirar o carro do meu pai esses dias, quase quebrei o motor do carro do meu pai lá.
[08:00 - 08:01] Por quê, pessoal?
[08:01 - 08:06] Porque tudo que você deixa de utilizar, vai ficando em desuso e vai ficando para trás.
[08:07 - 08:11] E eu acho que o conhecimento, eu acho que isso daqui é uma coisa importante, tá, gente?
[08:11 - 08:18] Então, é bom, é produtivo, mas vocês que estão aqui e estão fazendo o curso comigo,
[08:18 - 08:22] eu sempre vou brigar com isso com vocês, para que vocês aprendam.
[08:22 - 08:24] Para que vocês não só apertem o botão.
[08:24 - 08:26] O mercado está cheio de pessoas que apertam o botão.
[08:27 - 08:28] Maravilhoso pessoas que apertam o botão.
[08:28 - 08:30] Pessoa que pensa, pessoal, pessoa que sabe o que está fazendo.
[08:31 - 08:33] Cada vez menos, cada vez mais raro e são os que ganham mais, tá?
[08:34 - 08:35] Então, olha só, pessoal.
[08:35 - 08:40] Quando eu vim aqui e apertei esse teste, step, o que foi que aconteceu?
[08:40 - 08:41] Aconteceram várias coisas aqui, tá?
[08:41 - 08:42] Que vocês vão ter que entender.
[08:44 - 08:47] O Revit, ele foi, ele puxou um item da fila.
[08:48 - 08:52] Então, essa minha fila, ela tinha cinco itens, agora ela tem quatro itens.
[08:53 - 08:55] O que eu tenho que vir aqui e configurar, pessoal?
[08:55 - 09:00] Primeira coisa que eu vou configurar no Revit é esse parâmetro aqui, ó.
[09:01 - 09:07] Apesar dele não solicitar mais que eu coloque os parâmetros de argumentos, eu tenho que colocar
[09:07 - 09:08] o restante, tá?
[09:08 - 09:10] E o mais importante é esse daqui, ó.
[09:11 - 09:13] Apagar da fila quando.
[09:14 - 09:15] Quando que eu vou apagar da fila?
[09:16 - 09:17] O padrão é imediatamente.
[09:18 - 09:22] Ou seja, apertei o botão aqui, ele já vai apagar o item da fila.
[09:23 - 09:29] Ou seja, puxou o item, apagou da fila, já registrou ali que ele apagou o item da fila.
[09:30 - 09:36] Só que eu tenho opções mais interessantes aqui, pessoal.
[09:36 - 09:37] Uma delas é essa daqui, ó.
[09:38 - 09:41] Eu só vou apagar quando terminar a execução.
[09:44 - 09:46] Independente, ó lá, no matter, né?
[09:46 - 09:48] Independente se deu certo ou se deu errado.
[09:50 - 09:52] Tem sistema, pessoal, que é ok trabalhar assim.
[09:52 - 09:54] Tem sistema que eu acho que não tem problema trabalhar assim.
[09:55 - 09:55] Não é, Luiz?
[09:55 - 09:56] Se eu mando, se eu não mando...
[09:56 - 09:58] O que é uma listrinha mais na zebra, né, pessoal?
[10:00 - 10:01] Agora, tem sistema que não fala.
[10:01 - 10:05] Luiz, cara, se eu não conseguir pegar que a pessoa me ligou
[10:05 - 10:08] e eu não conseguir salvar no meu CRM
[10:08 - 10:11] que esse cara me ligou, cara, eu tenho que salvar.
[10:11 - 10:12] Eu não posso perder isso daí.
[10:13 - 10:14] Porque o Vênus depende disso.
[10:14 - 10:16] Talvez uma campanha que vai disparar depende disso.
[10:17 - 10:19] Eu preciso salvar lá que a pessoa falou comigo.
[10:19 - 10:23] Tem um campo no meu CRM que é o data da última interação no WhatsApp.
[10:23 - 10:25] Eu preciso preencher isso daí lá.
[10:25 - 10:27] Por quê? Porque é valioso para o cara de marketing,
[10:28 - 10:29] é valioso para o cara de vendas
[10:29 - 10:32] ele saber que aquela pessoa falou com ele nessa semana,
[10:32 - 10:33] falou ontem com a gente.
[10:34 - 10:36] Então, ou não, né?
[10:36 - 10:38] Ou faz dois meses que esse cara não fala comigo.
[10:39 - 10:40] Lembrando, né, pessoal?
[10:40 - 10:42] O marketing gira em torno de copy.
[10:42 - 10:44] O marketing gira em torno de persuasão.
[10:44 - 10:46] E quanto mais você souber da pessoa,
[10:46 - 10:48] melhor você faz a sua copy.
[10:48 - 10:50] Melhor você consegue convencer essa pessoa
[10:50 - 10:53] ou trabalhar melhor os argumentos de venda,
[10:53 - 10:55] os argumentos, seja lá do que for, né?
[10:56 - 10:58] Então, pessoal, esse cara aqui, ó,
[10:58 - 11:04] eu só vou remover da fila quando a execução finalizar com sucesso.
[11:04 - 11:06] Se eu tiver aqui três nodes,
[11:07 - 11:09] qualquer um desses três deu erro,
[11:09 - 11:11] o item inteiro volta para a fila.
[11:12 - 11:13] Volta para o fim da fila.
[11:13 - 11:15] Daqui a pouquinho o Rabbit vai lá e pega ele de novo.
[11:16 - 11:17] Então, ele vai ficar nesse loop.
[11:18 - 11:20] Enquanto o problema não for resolvido,
[11:20 - 11:23] enquanto esse workflow não executar inteiro,
[11:24 - 11:26] esse cara não vai ser apagado.
[11:26 - 11:27] Eu não vou perder a informação.
[11:28 - 11:30] Isso daqui, pessoal, é justamente isso
[11:30 - 11:32] que é a maior diferença em relação ao Webhook.
[11:33 - 11:34] No Webhook, pessoal,
[11:34 - 11:36] se deu um problema para receber,
[11:37 - 11:38] eu não recebo, eu não recebi.
[11:38 - 11:41] Se eu recebi e deu um problema no workflow,
[11:42 - 11:43] eu perdi também.
[11:43 - 11:45] Então, eu tenho duas chances de perder com o Webhook.
[11:45 - 11:48] No Rabbit, eu não tenho chance de perder com ele.
[11:48 - 11:49] Então, essa que é a diferença.
[11:49 - 11:52] É isso que faz você, geralmente, optar por fila.
[11:52 - 11:54] Sistema pessoal cai toda hora,
[11:55 - 11:57] APIs travam, você cai em rate limit,
[11:57 - 12:00] é cartão que não consegue fazer recarga de sistema.
[12:00 - 12:02] Esses dias mesmo, meu breu ficou fora do ar ali
[12:02 - 12:05] porque o banco Inter simplesmente encrencou com ele.
[12:05 - 12:07] Achou que era alguma coisa errada.
[12:07 - 12:09] Eu falei, Inter, faz um ano e pouco que eu uso a porcaria.
[12:10 - 12:11] Nunca deu problema.
[12:11 - 12:15] Por que agora você resolveu não pagar o breu para mim?
[12:15 - 12:15] Né, pessoal?
[12:16 - 12:17] Coisas acontecem.
[12:17 - 12:18] E como que eu fui descobrir isso daí?
[12:19 - 12:20] Porque de manhãzinha não sincronizou as coisas,
[12:21 - 12:22] gerou um montão de alhar de erro para mim.
[12:23 - 12:25] Então, aqueles itens que não sincronizaram,
[12:26 - 12:27] a hora que eu resolvi o problema,
[12:28 - 12:30] eles voltaram a funcionar.
[12:31 - 12:32] Então, eles estavam na fila,
[12:32 - 12:33] eles continuaram na fila.
[12:34 - 12:36] A diferença é que o Rabbit tentou rodar esse cara um monte de vez.
[12:37 - 12:38] Até conseguir.
[12:38 - 12:39] Conseguiu?
[12:40 - 12:41] Beleza, apaga ele e pega o próximo.
[12:42 - 12:45] Então, pessoal, isso aqui é um baita diferencial para você
[12:45 - 12:48] que precisa salvar isso daqui em torno dos sistemas.
[12:49 - 12:50] Outro ponto aqui, pessoal, tá?
[12:50 - 12:53] Outro ponto importante que eu não posso queimar muito
[12:53 - 12:55] porque eu tenho mais três aqui de exemplo só.
[12:55 - 12:58] Mas, ó, o que eu vou pôr de importante também aqui?
[12:58 - 12:59] Esse cara, ó,
[13:00 - 13:01] JSONParseBody.
[13:02 - 13:05] O Rabbit, pessoal, ele só armazena string.
[13:05 - 13:08] O único tipo de dado dele é string.
[13:08 - 13:10] Na verdade, ele armazena um blob.
[13:10 - 13:12] Um blob é uma string gigantona.
[13:14 - 13:16] Megas e megas e megas de string.
[13:16 - 13:17] A gente chama de blob, né?
[13:18 - 13:21] Então, aqui, se você for ver, se eu for observar aqui, ó,
[13:21 - 13:25] pode ver que esse Fields, ele veio como um objeto para mim, né?
[13:25 - 13:26] Ele veio como JSON, ó.
[13:27 - 13:28] Está aqui o JSONzinho dele, ó.
[13:28 - 13:29] Posso clicar aqui, ó.
[13:30 - 13:30] Está lá.
[13:30 - 13:31] Ele veio o número como número.
[13:31 - 13:32] Veio bonitinho, tá?
[13:33 - 13:38] O problema é que o content, esse content, foi a Evolution que injetou aqui para mim.
[13:39 - 13:40] Esse content veio como o quê?
[13:40 - 13:41] Como string.
[13:41 - 13:45] Se você olhar no esquema aqui do NATN, ó, o asinho lá.
[13:45 - 13:47] Mas ele não é uma string, né, pessoal?
[13:47 - 13:48] Ele é um objeto também, né?
[13:48 - 13:50] Ele é um JSON também, certo?
[13:50 - 13:51] Ele tinha que estar com esse ícone aqui, ó.
[13:52 - 13:53] Da caixinha quadradinha aqui.
[13:54 - 13:55] O que eu tenho que fazer?
[13:55 - 13:56] Eu tenho que clicar aqui, ó.
[13:57 - 13:58] JSONParseBody.
[13:59 - 14:00] Quando eu rodar de novo, ó lá,
[14:00 - 14:04] ele vai converter aquele content que vinha como string,
[14:04 - 14:06] ele converte para mim, para o objeto.
[14:07 - 14:11] Fica maravilhosamente fácil de trabalhar agora aqui pelo NATN,
[14:11 - 14:14] porque eu não tenho mais que ficar, ó, convertendo.
[14:15 - 14:18] Eu poderia usar o NodeCode para poder fazer um parse no NodeCode.
[14:18 - 14:19] Eu poderia usar o Node7.
[14:20 - 14:20] Não precisa, pessoal.
[14:21 - 14:22] O próprio Node do Rabbit faz isso para você.
[14:23 - 14:28] Salvou uma string, salvou um JSON, ele vai virar uma string?
[14:28 - 14:30] Você usa esse parse aqui.
[14:30 - 14:35] O que ele encontrar de JSON ali, ele converte para você nesse JSON também, tá?
[14:36 - 14:38] Isso aqui, pessoal, é importantíssimo.
[14:38 - 14:40] Outro ponto importante aqui, pessoal, é o seguinte.
[14:40 - 14:41] Eu puxei mais um item, né, ó.
[14:41 - 14:42] Agora eu tenho dois.
[14:43 - 14:45] Luiz, o que eu faço para evitar isso daí?
[14:46 - 14:47] Você vem aqui, pessoal, ó, e pina.
[14:48 - 14:49] Clica no pin data, ó lá.
[14:50 - 14:52] Ou seja, quando eu rodar esse workflow agora,
[14:54 - 14:55] ele executou o Node,
[14:56 - 14:57] só que ele não foi buscar lá.
[14:57 - 14:59] Ele não veio aqui no Rabbit e buscou.
[14:59 - 15:00] Com dois que ainda, ó.
[15:00 - 15:04] Ele pegou esses dados que já estavam no Node
[15:04 - 15:06] e ele agora vai ser o meu dado de exemplo
[15:06 - 15:07] para poder montar meu workflow.
[15:08 - 15:09] Simplinho, pessoal.
[15:09 - 15:10] Mamão com açúcar.
[15:10 - 15:11] Rodar esse daqui, né?
[15:12 - 15:14] E um terceiro ponto aqui, pessoal,
[15:14 - 15:16] o último ponto que é importantíssimo também,
[15:16 - 15:17] é esse cara aqui, ó.
[15:18 - 15:20] Paralel Message Processing Limit.
[15:20 - 15:21] Nome grande, né?
[15:22 - 15:23] O padrão ali é menos um,
[15:24 - 15:24] que é o seguinte.
[15:25 - 15:26] Vamos pegar aqui um outro exemplo,
[15:27 - 15:28] para ficar mais fácil para vocês verem.
[15:28 - 15:29] Eu tenho aqui na outra fila, ó.
[15:29 - 15:30] Esse daqui, ó.
[15:30 - 15:31] Contact Update.
[15:31 - 15:32] Tem 14 itens.
[15:33 - 15:35] Se eu deixar esse cara aqui, ó,
[15:35 - 15:35] como menos um,
[15:36 - 15:37] e eu vim aqui, ó,
[15:37 - 15:38] e ativar o meu workflow,
[15:39 - 15:40] ele vai rodar, pessoal,
[15:41 - 15:42] o que tiver na fila,
[15:43 - 15:44] ele vai pegar tudo
[15:44 - 15:46] e jogar tudo ao mesmo tempo no meu workflow.
[15:47 - 15:48] Vai acontecer o quê?
[15:48 - 15:50] Vai travar com certeza o seu NHL.
[15:51 - 15:54] Então, como vocês não são apertadores de botão,
[15:54 - 15:55] com todo respeito, tá, pessoal?
[15:55 - 15:56] Vocês vão vir aqui, ó,
[15:56 - 15:57] e vão definir esse valor.
[15:58 - 15:59] Ô, Luiz, é o seguinte, cara.
[15:59 - 16:01] A minha fila da Evolution,
[16:01 - 16:02] ela é grande.
[16:02 - 16:04] Mas eu não preciso processar em tempo real.
[16:04 - 16:06] Eu só preciso ir lá e salvar no meu Maltic,
[16:06 - 16:07] no meu HubSpot,
[16:07 - 16:09] no CRM que eu uso,
[16:09 - 16:11] numa planilha que eu tenho lá no Base Roll, lá.
[16:12 - 16:13] Preciso salvar lá que tal dia,
[16:13 - 16:14] que tal hora aquela pessoa falou comigo.
[16:15 - 16:17] Então, eu não tenho pressa para fazer isso.
[16:17 - 16:19] Eu não preciso salvar isso aí em tempo real.
[16:19 - 16:21] Eu só preciso que ele salve.
[16:22 - 16:23] Eu preciso ter essa informação aí.
[16:24 - 16:25] Pessoal, eu posso vir aqui, ó,
[16:25 - 16:25] e colocar 5.
[16:26 - 16:30] Ou seja, ele vai pegar 5 itens da fila em paralelo.
[16:30 - 16:32] Ou seja, vai rodar os 5 ao mesmo tempo.
[16:33 - 16:35] Algum desses 5 acabou de rodar,
[16:36 - 16:38] algum desses caras aqui terminou de executar, pessoal,
[16:39 - 16:41] ele já vai lá e já completa esse buraco com outro.
[16:41 - 16:43] Então, esse cara que saiu,
[16:43 - 16:45] opa, já veio em outro lugar dele.
[16:45 - 16:47] Sempre no limite de 5.
[16:47 - 16:49] Sempre no limite de 5.
[16:49 - 16:51] A sua fila vai andar muito mais rápido.
[16:52 - 16:53] Muito mais rápido.
[16:53 - 16:53] Tá?
[16:54 - 16:55] Eu só não recomendo, pessoal,
[16:55 - 16:56] que vocês não marquem,
[16:57 - 16:58] deixem marcado o menos 1 ali.
[16:59 - 17:00] Porque aí você vai correr o risco
[17:00 - 17:02] de afogar o seu NITN mesmo.
[17:02 - 17:03] Tá?
[17:03 - 17:05] Então, esse cara aqui é um cara muito importante.
[17:05 - 17:07] Vocês têm que considerar isso daqui.
[17:07 - 17:09] É uma opção que tem que ser levada em conta.
[17:10 - 17:11] Não é brincadeira.
[17:11 - 17:12] Atrapalha tudo do seu NITN ali.
[17:13 - 17:13] Então, vem aqui, ó,
[17:13 - 17:15] e põe um valorzinho que seja ok para você.
[17:16 - 17:17] Luiz, posso pôr 10?
[17:17 - 17:17] Pode.
[17:17 - 17:18] Pode pôr 15?
[17:18 - 17:19] Pode também, não tem problema.
[17:20 - 17:24] Lembrando que ele não vai processar mais do que isso ao mesmo tempo.
[17:24 - 17:28] Pessoal, 5 itens ao mesmo tempo processa bastante coisa.
[17:29 - 17:29] 10?
[17:29 - 17:31] Nossa, bastante coisa.
[17:31 - 17:32] É em paralelo.
[17:32 - 17:37] Então, você acompanha o uso de memória, o uso de CPU e vai dando fim nas suas filas ali.
[17:38 - 17:40] Qual que é o problema de usar um número muito alto aqui?
[17:40 - 17:45] Eu tenho que ver se o sistema que eu estou enviando, ele aguenta também essa carga aqui, pessoal.
[17:46 - 17:52] Se eu estou enviando para o Maltic uma informação, eu vou colocar uma tag no contato do grupo que ele entrou,
[17:54 - 18:00] imagina eu rodar 10 aqui, ó, eu estou ao mesmo tempo chamando ao mesmo tempo a API do Maltic 10 vezes.
[18:01 - 18:03] Será que o seu Maltic vai aguentar isso daí?
[18:04 - 18:08] Será que o seu HubSpot, você usa o HubSpot também, tenho certeza que eles gostam do HubSpot.
[18:08 - 18:09] Será que ele está feliz com isso?
[18:09 - 18:11] Porque eles vão aplicar em você Rate Limit.
[18:12 - 18:16] Com certeza eles vão aplicar em você um Rate Limit.
[18:16 - 18:17] O que é o Rate Limit?
[18:17 - 18:19] Ó, está usando muito.
[18:19 - 18:20] Pisa no freio aí.
[18:21 - 18:23] Vem aqui, pessoal, põe 1, põe 2.
[18:24 - 18:26] Eu acho que 5 é um número bom para você começar.
[18:26 - 18:28] 5 está ok, tá?
[18:30 - 18:35] Só põe um número maior, pessoal, se você tiver certeza que o sistema no qual você está interagindo
[18:35 - 18:41] vai conseguir receber aquela carga toda de trabalho paralelo e simultâneo, tá, gente?
[18:41 - 18:46] Então é isso, você pode vir agora aqui, ó, e usar qualquer outro node.
[18:46 - 18:49] Você pode usar IA, pode fazer o que você quiser agora, enviar para o Maltic, enviar para o HubSpot.
[18:50 - 18:52] E o que tem de legal aqui, pessoal?
[18:52 - 18:52] Olha só.
[18:53 - 18:56] Eu vou ter aqui, ó, o Data, o Event.
[18:56 - 18:59] Então o Event aqui, ó, é chats.update.
[18:59 - 19:01] Deixa eu dar um zoom aqui para vocês verem, ó.
[19:01 - 19:03] O que eu recebi aqui, né?
[19:03 - 19:03] Então, ó lá.
[19:04 - 19:09] Eu recebi aqui o chats.update na instância pessoal.
[19:09 - 19:11] Então vem até o nome da instância para mim.
[19:11 - 19:13] Acho que no diazor é mais fácil para a gente poder ver.
[19:13 - 19:14] Não, ali mesmo, né?
[19:14 - 19:17] Ó, a instância é o pessoal.
[19:17 - 19:22] O Data, aqui tá, pessoal, marcando para mim, ó, quem que foi o Remote GID.
[19:22 - 19:24] Com quem que falou?
[19:24 - 19:25] Quem que foi que me mandou?
[19:25 - 19:28] Não, então o chat.update com esse contato aqui, ó.
[19:28 - 19:35] A URL, a chave da API dessa minha instância pessoal aqui, ó.
[19:35 - 19:35] Tudinho aqui, ó.
[19:36 - 19:38] Qual foi a data que aconteceu isso?
[19:39 - 19:39] Tá?
[19:39 - 19:42] Então foi hoje mesmo, mas eu poderia ter puxado eventos anteriores aqui.
[19:43 - 19:43] Olha lá.
[19:43 - 19:44] Quem que foi o sender?
[19:44 - 19:49] Quem que é o número do telefone da Evolution?
[19:49 - 19:50] Tudinho aqui, pessoal.
[19:50 - 19:55] Com base nisso, você pode vir e criar uma série de integrações, uma série de workflows aí
[19:55 - 19:59] para poder enviar esses dados para algum lugar, tá, gente?
[19:59 - 20:00] E pensa bem nisso.
[20:00 - 20:03] Você como cara do marketing, você como gestor, né?
[20:03 - 20:04] Um curso de gestores, né?
[20:04 - 20:05] Você como gestor.
[20:06 - 20:07] Não perde informação.
[20:07 - 20:09] O gestor não pode perder informação.
[20:09 - 20:09] Isso aqui, pessoal.
[20:10 - 20:11] Ah, Luiz, não uso.
[20:11 - 20:12] Não uso agora, pessoal.
[20:13 - 20:15] Desde que eu passar um mês, dois meses, vocês vão dar valor pra caramba pra isso daqui.
[20:16 - 20:18] Nossa, Luiz, depois que você falou pra mim, cara,
[20:18 - 20:21] eu consegui pegar aquela galerinha que desengajou do grupo,
[20:21 - 20:24] porque pelo message, pelo message, é, up cert,
[20:25 - 20:29] eu consigo saber quem são as pessoas que estão enviando mensagens nos meus grupos.
[20:30 - 20:33] Então eu posso ter um campinho lá, data da última mensagem no grupo.
[20:33 - 20:35] Eu mapeio só um grupo, eu vou receber só um grupo aqui.
[20:36 - 20:39] Por exemplo, né, eu tenho vários grupos, mas eu poderia fazer um if ali
[20:39 - 20:42] e falar, eu só quero saber desse grupo específico aqui, ó.
[20:42 - 20:45] Pessoal, eu consigo fazer um ranking de quem mandou mais mensagem.
[20:45 - 20:51] Eu consigo fazer um nomáutico, armazenar lá que tal dia o Edson, o Fabrício, o Cássio,
[20:51 - 20:52] eles foram e falaram.
[20:53 - 20:56] Eu posso também segmentar quem não tem esse campo preenchido.
[20:57 - 21:00] Quem não tem o campo preenchido, pessoal, são pessoas que só estão ali olhando.
[21:00 - 21:02] Então eu consigo separar a minha audiência.
[21:03 - 21:04] Quem é o cara que interage?
[21:04 - 21:05] Quem é o cara que responde?
[21:05 - 21:07] Quem é o cara que publica?
[21:07 - 21:08] Quem é o cara que só olha?
[21:09 - 21:11] De novo, a copy é uma copy a cada um.
[21:11 - 21:13] Cada um ali é um universo diferente.
[21:13 - 21:16] Cada grupo desse contato é um universo diferente.
[21:16 - 21:18] E poder trabalhar melhor isso.
[21:18 - 21:22] Aqueles caras que são muito ativos em comunidade, eles têm o valor deles.
[21:23 - 21:25] É um cara legal para você poder montar uma outra comunidade,
[21:26 - 21:27] você já sabe quem que você chama.
[21:28 - 21:30] Ah, Luiz, vou montar aqui uma campanha que eu vou...
[21:30 - 21:32] Eu vou fazer uma campanha aqui, eu vou criar um grupo do WhatsApp.
[21:33 - 21:35] Vai vir um lead para um grupo vazio, pessoal.
[21:36 - 21:38] Vai vir um lead para um grupo com 10 pessoas, 5 pessoas.
[21:38 - 21:39] É até ruim.
[21:40 - 21:41] Dá uma impressão que sua campanha nem é boa.
[21:41 - 21:42] Ninguém quer saber de você.
[21:42 - 21:43] Eu não.
[21:43 - 21:46] Eu vou chamar aqui a turminha que eu sei que interage bastante.
[21:46 - 21:48] Fala, gente, entra no grupo aqui.
[21:48 - 21:49] Entra nesse grupo também aqui.
[21:49 - 21:50] Eu vou mandar uma mensagem para eles.
[21:50 - 21:51] Eles entram no grupo.
[21:51 - 21:54] Quando vier o meu primeiro lead, o grupo já está com mensagem.
[21:54 - 21:55] Já tem gente respondendo.
[21:55 - 21:57] Já tem lá umas 50 pessoas.
[21:57 - 21:59] O cara fala, opa, o negócio é mais sério mesmo.
[22:00 - 22:00] Até nisso, pessoal.
[22:00 - 22:02] Até nisso ajuda, né?
[22:02 - 22:04] Então, acho que fica...
[22:04 - 22:07] Ficou claro para vocês aqui como é que é importante utilizar isso daqui.
[22:08 - 22:10] Só tenham em mente, pessoal, que toda vez que eu rodar esse node
[22:10 - 22:13] e rodar com sucesso, vai remover um item da fila.
[22:13 - 22:15] Ele vai remover o item do habit.
[22:15 - 22:17] Então, fica esperto para vocês aí
[22:17 - 22:20] para que vocês não sejam impactados negativamente, né?
[22:21 - 22:22] Uma vez que apagou a mensagem da fila, pessoal,
[22:22 - 22:24] não tem mais como voltar a mensagem para a fila, tá?
[22:25 - 22:27] Então, por isso que é importante você vir aqui
[22:27 - 22:30] e configurar que você só quer que ele apague da fila
[22:30 - 22:32] se executou com sucesso.
[22:33 - 22:34] Se não executou com sucesso,
[22:34 - 22:37] automaticamente esse cara aqui volta para a fila.
[22:37 - 22:41] Então, super simples e super fácil trabalhar com o Habit.
[22:41 - 22:44] Aqui com o Habit, o NHN e a Evolution API.
[22:45 - 22:47] Eu tenho certeza, a gente vai fazer vários vídeos sobre isso daqui.
[22:47 - 22:50] Tem muita coisa aqui que a gente pode extrair
[22:50 - 22:52] desses eventos da Evolution
[22:52 - 22:55] e que pode ajudar demais o seu marketing.

---

## 📄 Transcrição Integral Contínua

Pessoal, então eu estou aqui no meu Rabbit, já recebendo aqui alguns eventos da Evolution e eu vou configurar o meu NHN para poder se conectar aqui a esse Rabbit e eu poder carregar esses eventos só para mostrar para vocês como que você recebe isso, como que vem o formato que vem para vocês, tá?
Então a primeira etapa aqui pessoal é configurar credencial, isso aqui é importante porque eu vou atualizar o curso, vocês podem ficar tranquilo que teve algumas mudanças, vai ter mais duas mudanças, eu vou atualizar o curso depois dessas duas mudanças, mas eu acho que nesse ano ainda a gente deve fazer algum upgradezinho do NHN aí.
A credencial ficava aqui embaixo do Home, aí pessoal ela veio para cá, mas é a mesma credencial, só não está aqui, está aqui agora, então aqui você vai encontrar a credencial.
Eu vou digitar aqui do Rabbit, para me conectar aqui ao Rabbit, e aqui pessoal ele pede para mim o Hostname, então se você não fez o curso de Rabbit, eu recomendo que você faça o nosso curso de Rabbit, de NHN, lá você vai aprender a mexer muito melhor aqui com as filas, mas o Hostname pessoal, no Docker é sempre o nome do serviço, então o nome do meu Rabbit, o nome do meu serviço é esse daqui ó, RabbitMQ, então esse cara aqui ó, ele é o Hostname.
A porta 5672, o usuário pessoal, você pode vir aqui ó, e usar o usuário que você configurou, o meu como eu sou muito criativo, eu coloquei o nome do usuário como usuário e a senha pus como senha, tá, para fim didático, tá gente, não façam isso pelo amor de Deus, até porque o Rabbit ele é acessível no painel e aí qualquer pessoa vai descobrir.
E esse meu que eu reseto ele todo dia, então não tem problema, Virtual Host pessoal, o Virtual Host padrão que nós usamos é o Default, sempre lembrando que esse nome pessoal, foi o que eu coloquei ali, você pode também colocar o seu, o mais importante é, esse não é um padrão do Rabbit, é um padrão que eu coloquei ali, o padrão do Rabbit é uma barra, igual tá aqui ó, o Virtual Host padrão dele é barra.
Então, no nosso caso, vamos colocar o Default aqui, tá, feito isso pessoal, você vai clicar aqui e vai salvar, eu vou salvar a conexão.
Ele faz um teste real, o NHN cada vez mais, ele faz teste real de conexão, quer dizer o que? Quer dizer que ele foi realmente no Rabbit e conectou lá, por isso que ele deu sucesso.
Então quando você apertar o salvar pessoal, se você errou senha, se você errou o nome do Rabbit, se você errou o nome do usuário, se você errou o nome do Virtual Host, vai dar erro aqui, tá, ele não vai marcar que foi com sucesso.
E por fim, uma boa prática, né, vamos nomear aqui ó, Rabbit Evolution, dá um nomezinho pessoal, não custa nada, fica muito mais organizada a sua instalação, fica mais fácil pra você, tá, então, estou aqui com o meu Rabbit conectado, o Chrome reclama, como eu coloquei um usuário chamado usuário, uma senha chamado senha, o Chrome vai sempre reclamar que ele vai infernizar eu aqui, mas faz parte do curso, tá gente?
Vocês aí não façam isso, tá.
Próximo passo aqui pessoal, eu vou criar então um workflow, né, eu vou criar um workflow aqui do zero, qual que vai ser o node que eu vou colocar aqui?
Rabbit MQ Trigger, então, olha lá, ele mostra o evento, né, on new Rabbit MQ Event, né, ao acontecer o novo evento no Rabbit MQ, como eu tenho uma credencial só,
ele já selecionou pra mim, caso você tenha mais de uma credencial, ele vai pegar a primeira que foi criada, então, por isso que é importante você nomear, porque às vezes você tem mais de um Rabbit, ou você tem mais de um virtual host no seu Rabbit, tem que criar conexão diferente pra ele, por isso que é importante estudar, que é importante organizar, porque assim você não cai em cilada pessoal.
Aqui pessoal, ó, eu vou ter que preencher nesse cara aqui o nome da fila, vamos pegar aqui esse chat update, então qual que é o nome da minha fila pessoal?
É isso daqui, ó, pessoal.chats.update, tá gente?
Lembrando sempre com ressalvas, Luiz, mas não é pra colocar ponto no nome da fila, pessoal, não é obrigatório, não é um problema técnico, é uma escolha que o Davidson fez, e eu particularmente acho que fica muito bom, não vejo problema nenhum isso daí.
Se você vier aqui, apertar o test step, tá, o que que vai acontecer, pessoal?
Tem uma mudança aqui, importante em relação a versões anteriores do Rabbit.
O NHN, ele rodava até ali versão 1, vai, até a última versão que funcionou, né, a 1.20, ele rodava o Rabbit no modo estrito.
Esse modo estrito, pessoal, ele é bom e ele é ruim.
Ele é bom porque ele força você a fazer a coisa direito.
Então, se você não é cuidadoso, se você não é atencioso, se você não liga pra padrão, se você acha que simplesmente eu vou importar um negócio, ainda vivo nesse mundo, que, ah, vou importar, aqui vai funcionar.
O Rabbit não rodava legal, não.
Agora, pessoal, eles corrigiram, eles fizeram uma série de modificações no Node, tiraram o modo estrito.
Então, na gravação dessa aula aqui, pessoal, se futuramente eles voltarem o modo estrito, eu atualizo a aula pra vocês.
Mas, na prática, o que que implica?
Se você assistiu o nosso outro curso de Rabbit, eu tinha que vir aqui e colocar os cabeçalhos aqui, né, os argumentos falando assim, olha, essa fila aqui, ela é uma fila tal.
Eu tinha que colocar que ela é uma fila quorum.
Eu tinha que falar que ela era o durável.
Eu tinha que vir aqui e replicar no meu consumer, esse cara aqui é um consumer, eu tinha que replicar nele informações da fila.
Agora, pessoal, não precisa.
Só que tudo que é fácil, pessoal, e eu tenho, eu como, como mentor, eu tenho que jogar a real em vocês, eu não quero que vocês fiquem bravos comigo.
Isso aqui, pessoal, vai emburrecer a galera.
Por quê?
Porque a fila, pessoal, é um negócio que é muito importante.
Então, eu não posso operar ela tanto no modo automático.
Quem tem que ser automático aqui, pessoal, é o PC, é o robô, não eu.
Eu sou humano.
Então, eu tenho que, eu gosto de ter essa tensão de vir aqui e falar, estou mexendo nessa fila.
Nossa, tem que pegar esse argumento aqui, ó.
E eu vou colocar esse argumento também aqui.
O tipo de fila, a chave e o valor.
Por quê, pessoal?
Para que você faça com um pouco mais de cuidado.
Para que você não saia simplesmente apertando o botão.
Então, agora, pessoal, infelizmente o NHN, ao meu ver, é bom em termos de uso, é bom.
Em termos de uso, é bom.
Para o NHN, é bom.
Para a gente aqui, eu como mentor, para mim é ruim.
Por quê, pessoal?
Porque ele está indo para um caminho muito fácil.
O problema do caminho muito fácil, pessoal, é que essa facilidade, ela vai ajudar o cara que não sabe nada a usar.
E eu sou a favor disso.
O problema, e eu que não sou a favor, é que o cara que sabe, eu vou nivelar ele por baixo.
Eu não vou jogar esse cara para cima.
Vou falar, cara, você vai ficar cada vez melhor.
Não.
Ó, você pode emburrecer, porque se você der um passo para trás aí, você vai ficar igual esse cara aqui, que está lá atrás também.
E todos vocês vão conseguir utilizar.
Então, pessoal, na prática, é bom, é produtivo, é um monte de coisa boa, pessoal.
Mas eu queria muito que vocês guardassem essa mensagem com vocês, pessoal.
De assim, não é que você não tem que usar coisa fácil.
Mas é que se teste, às vezes.
Pega alguma coisa assim e fala, não, eu vou rodar isso aqui, eu vou fazer isso daqui.
Por quê?
Porque eu preciso fazer a minha cabeça funcionar.
Pessoal, é igual andar de bicicleta.
Chega uma hora que você sobe na bicicleta, você fica todo torto.
Esses dias eu subi numa moto, nossa, eu andei em moto, 10 anos de moto, pessoal.
Eu subi na moto esse dia, eu não conseguia.
Dirigir carro, vai dar uma ré.
Põe a primeira marcha no carro, pessoal.
Eu não consigo andar de carro.
Eu não consigo pôr a primeira marcha em um carro.
Fui tirar o carro do meu pai esses dias, quase quebrei o motor do carro do meu pai lá.
Por quê, pessoal?
Porque tudo que você deixa de utilizar, vai ficando em desuso e vai ficando para trás.
E eu acho que o conhecimento, eu acho que isso daqui é uma coisa importante, tá, gente?
Então, é bom, é produtivo, mas vocês que estão aqui e estão fazendo o curso comigo,
eu sempre vou brigar com isso com vocês, para que vocês aprendam.
Para que vocês não só apertem o botão.
O mercado está cheio de pessoas que apertam o botão.
Maravilhoso pessoas que apertam o botão.
Pessoa que pensa, pessoal, pessoa que sabe o que está fazendo.
Cada vez menos, cada vez mais raro e são os que ganham mais, tá?
Então, olha só, pessoal.
Quando eu vim aqui e apertei esse teste, step, o que foi que aconteceu?
Aconteceram várias coisas aqui, tá?
Que vocês vão ter que entender.
O Revit, ele foi, ele puxou um item da fila.
Então, essa minha fila, ela tinha cinco itens, agora ela tem quatro itens.
O que eu tenho que vir aqui e configurar, pessoal?
Primeira coisa que eu vou configurar no Revit é esse parâmetro aqui, ó.
Apesar dele não solicitar mais que eu coloque os parâmetros de argumentos, eu tenho que colocar
o restante, tá?
E o mais importante é esse daqui, ó.
Apagar da fila quando.
Quando que eu vou apagar da fila?
O padrão é imediatamente.
Ou seja, apertei o botão aqui, ele já vai apagar o item da fila.
Ou seja, puxou o item, apagou da fila, já registrou ali que ele apagou o item da fila.
Só que eu tenho opções mais interessantes aqui, pessoal.
Uma delas é essa daqui, ó.
Eu só vou apagar quando terminar a execução.
Independente, ó lá, no matter, né?
Independente se deu certo ou se deu errado.
Tem sistema, pessoal, que é ok trabalhar assim.
Tem sistema que eu acho que não tem problema trabalhar assim.
Não é, Luiz?
Se eu mando, se eu não mando...
O que é uma listrinha mais na zebra, né, pessoal?
Agora, tem sistema que não fala.
Luiz, cara, se eu não conseguir pegar que a pessoa me ligou
e eu não conseguir salvar no meu CRM
que esse cara me ligou, cara, eu tenho que salvar.
Eu não posso perder isso daí.
Porque o Vênus depende disso.
Talvez uma campanha que vai disparar depende disso.
Eu preciso salvar lá que a pessoa falou comigo.
Tem um campo no meu CRM que é o data da última interação no WhatsApp.
Eu preciso preencher isso daí lá.
Por quê? Porque é valioso para o cara de marketing,
é valioso para o cara de vendas
ele saber que aquela pessoa falou com ele nessa semana,
falou ontem com a gente.
Então, ou não, né?
Ou faz dois meses que esse cara não fala comigo.
Lembrando, né, pessoal?
O marketing gira em torno de copy.
O marketing gira em torno de persuasão.
E quanto mais você souber da pessoa,
melhor você faz a sua copy.
Melhor você consegue convencer essa pessoa
ou trabalhar melhor os argumentos de venda,
os argumentos, seja lá do que for, né?
Então, pessoal, esse cara aqui, ó,
eu só vou remover da fila quando a execução finalizar com sucesso.
Se eu tiver aqui três nodes,
qualquer um desses três deu erro,
o item inteiro volta para a fila.
Volta para o fim da fila.
Daqui a pouquinho o Rabbit vai lá e pega ele de novo.
Então, ele vai ficar nesse loop.
Enquanto o problema não for resolvido,
enquanto esse workflow não executar inteiro,
esse cara não vai ser apagado.
Eu não vou perder a informação.
Isso daqui, pessoal, é justamente isso
que é a maior diferença em relação ao Webhook.
No Webhook, pessoal,
se deu um problema para receber,
eu não recebo, eu não recebi.
Se eu recebi e deu um problema no workflow,
eu perdi também.
Então, eu tenho duas chances de perder com o Webhook.
No Rabbit, eu não tenho chance de perder com ele.
Então, essa que é a diferença.
É isso que faz você, geralmente, optar por fila.
Sistema pessoal cai toda hora,
APIs travam, você cai em rate limit,
é cartão que não consegue fazer recarga de sistema.
Esses dias mesmo, meu breu ficou fora do ar ali
porque o banco Inter simplesmente encrencou com ele.
Achou que era alguma coisa errada.
Eu falei, Inter, faz um ano e pouco que eu uso a porcaria.
Nunca deu problema.
Por que agora você resolveu não pagar o breu para mim?
Né, pessoal?
Coisas acontecem.
E como que eu fui descobrir isso daí?
Porque de manhãzinha não sincronizou as coisas,
gerou um montão de alhar de erro para mim.
Então, aqueles itens que não sincronizaram,
a hora que eu resolvi o problema,
eles voltaram a funcionar.
Então, eles estavam na fila,
eles continuaram na fila.
A diferença é que o Rabbit tentou rodar esse cara um monte de vez.
Até conseguir.
Conseguiu?
Beleza, apaga ele e pega o próximo.
Então, pessoal, isso aqui é um baita diferencial para você
que precisa salvar isso daqui em torno dos sistemas.
Outro ponto aqui, pessoal, tá?
Outro ponto importante que eu não posso queimar muito
porque eu tenho mais três aqui de exemplo só.
Mas, ó, o que eu vou pôr de importante também aqui?
Esse cara, ó,
JSONParseBody.
O Rabbit, pessoal, ele só armazena string.
O único tipo de dado dele é string.
Na verdade, ele armazena um blob.
Um blob é uma string gigantona.
Megas e megas e megas de string.
A gente chama de blob, né?
Então, aqui, se você for ver, se eu for observar aqui, ó,
pode ver que esse Fields, ele veio como um objeto para mim, né?
Ele veio como JSON, ó.
Está aqui o JSONzinho dele, ó.
Posso clicar aqui, ó.
Está lá.
Ele veio o número como número.
Veio bonitinho, tá?
O problema é que o content, esse content, foi a Evolution que injetou aqui para mim.
Esse content veio como o quê?
Como string.
Se você olhar no esquema aqui do NATN, ó, o asinho lá.
Mas ele não é uma string, né, pessoal?
Ele é um objeto também, né?
Ele é um JSON também, certo?
Ele tinha que estar com esse ícone aqui, ó.
Da caixinha quadradinha aqui.
O que eu tenho que fazer?
Eu tenho que clicar aqui, ó.
JSONParseBody.
Quando eu rodar de novo, ó lá,
ele vai converter aquele content que vinha como string,
ele converte para mim, para o objeto.
Fica maravilhosamente fácil de trabalhar agora aqui pelo NATN,
porque eu não tenho mais que ficar, ó, convertendo.
Eu poderia usar o NodeCode para poder fazer um parse no NodeCode.
Eu poderia usar o Node7.
Não precisa, pessoal.
O próprio Node do Rabbit faz isso para você.
Salvou uma string, salvou um JSON, ele vai virar uma string?
Você usa esse parse aqui.
O que ele encontrar de JSON ali, ele converte para você nesse JSON também, tá?
Isso aqui, pessoal, é importantíssimo.
Outro ponto importante aqui, pessoal, é o seguinte.
Eu puxei mais um item, né, ó.
Agora eu tenho dois.
Luiz, o que eu faço para evitar isso daí?
Você vem aqui, pessoal, ó, e pina.
Clica no pin data, ó lá.
Ou seja, quando eu rodar esse workflow agora,
ele executou o Node,
só que ele não foi buscar lá.
Ele não veio aqui no Rabbit e buscou.
Com dois que ainda, ó.
Ele pegou esses dados que já estavam no Node
e ele agora vai ser o meu dado de exemplo
para poder montar meu workflow.
Simplinho, pessoal.
Mamão com açúcar.
Rodar esse daqui, né?
E um terceiro ponto aqui, pessoal,
o último ponto que é importantíssimo também,
é esse cara aqui, ó.
Paralel Message Processing Limit.
Nome grande, né?
O padrão ali é menos um,
que é o seguinte.
Vamos pegar aqui um outro exemplo,
para ficar mais fácil para vocês verem.
Eu tenho aqui na outra fila, ó.
Esse daqui, ó.
Contact Update.
Tem 14 itens.
Se eu deixar esse cara aqui, ó,
como menos um,
e eu vim aqui, ó,
e ativar o meu workflow,
ele vai rodar, pessoal,
o que tiver na fila,
ele vai pegar tudo
e jogar tudo ao mesmo tempo no meu workflow.
Vai acontecer o quê?
Vai travar com certeza o seu NHL.
Então, como vocês não são apertadores de botão,
com todo respeito, tá, pessoal?
Vocês vão vir aqui, ó,
e vão definir esse valor.
Ô, Luiz, é o seguinte, cara.
A minha fila da Evolution,
ela é grande.
Mas eu não preciso processar em tempo real.
Eu só preciso ir lá e salvar no meu Maltic,
no meu HubSpot,
no CRM que eu uso,
numa planilha que eu tenho lá no Base Roll, lá.
Preciso salvar lá que tal dia,
que tal hora aquela pessoa falou comigo.
Então, eu não tenho pressa para fazer isso.
Eu não preciso salvar isso aí em tempo real.
Eu só preciso que ele salve.
Eu preciso ter essa informação aí.
Pessoal, eu posso vir aqui, ó,
e colocar 5.
Ou seja, ele vai pegar 5 itens da fila em paralelo.
Ou seja, vai rodar os 5 ao mesmo tempo.
Algum desses 5 acabou de rodar,
algum desses caras aqui terminou de executar, pessoal,
ele já vai lá e já completa esse buraco com outro.
Então, esse cara que saiu,
opa, já veio em outro lugar dele.
Sempre no limite de 5.
Sempre no limite de 5.
A sua fila vai andar muito mais rápido.
Muito mais rápido.
Tá?
Eu só não recomendo, pessoal,
que vocês não marquem,
deixem marcado o menos 1 ali.
Porque aí você vai correr o risco
de afogar o seu NITN mesmo.
Tá?
Então, esse cara aqui é um cara muito importante.
Vocês têm que considerar isso daqui.
É uma opção que tem que ser levada em conta.
Não é brincadeira.
Atrapalha tudo do seu NITN ali.
Então, vem aqui, ó,
e põe um valorzinho que seja ok para você.
Luiz, posso pôr 10?
Pode.
Pode pôr 15?
Pode também, não tem problema.
Lembrando que ele não vai processar mais do que isso ao mesmo tempo.
Pessoal, 5 itens ao mesmo tempo processa bastante coisa.
10?
Nossa, bastante coisa.
É em paralelo.
Então, você acompanha o uso de memória, o uso de CPU e vai dando fim nas suas filas ali.
Qual que é o problema de usar um número muito alto aqui?
Eu tenho que ver se o sistema que eu estou enviando, ele aguenta também essa carga aqui, pessoal.
Se eu estou enviando para o Maltic uma informação, eu vou colocar uma tag no contato do grupo que ele entrou,
imagina eu rodar 10 aqui, ó, eu estou ao mesmo tempo chamando ao mesmo tempo a API do Maltic 10 vezes.
Será que o seu Maltic vai aguentar isso daí?
Será que o seu HubSpot, você usa o HubSpot também, tenho certeza que eles gostam do HubSpot.
Será que ele está feliz com isso?
Porque eles vão aplicar em você Rate Limit.
Com certeza eles vão aplicar em você um Rate Limit.
O que é o Rate Limit?
Ó, está usando muito.
Pisa no freio aí.
Vem aqui, pessoal, põe 1, põe 2.
Eu acho que 5 é um número bom para você começar.
5 está ok, tá?
Só põe um número maior, pessoal, se você tiver certeza que o sistema no qual você está interagindo
vai conseguir receber aquela carga toda de trabalho paralelo e simultâneo, tá, gente?
Então é isso, você pode vir agora aqui, ó, e usar qualquer outro node.
Você pode usar IA, pode fazer o que você quiser agora, enviar para o Maltic, enviar para o HubSpot.
E o que tem de legal aqui, pessoal?
Olha só.
Eu vou ter aqui, ó, o Data, o Event.
Então o Event aqui, ó, é chats.update.
Deixa eu dar um zoom aqui para vocês verem, ó.
O que eu recebi aqui, né?
Então, ó lá.
Eu recebi aqui o chats.update na instância pessoal.
Então vem até o nome da instância para mim.
Acho que no diazor é mais fácil para a gente poder ver.
Não, ali mesmo, né?
Ó, a instância é o pessoal.
O Data, aqui tá, pessoal, marcando para mim, ó, quem que foi o Remote GID.
Com quem que falou?
Quem que foi que me mandou?
Não, então o chat.update com esse contato aqui, ó.
A URL, a chave da API dessa minha instância pessoal aqui, ó.
Tudinho aqui, ó.
Qual foi a data que aconteceu isso?
Tá?
Então foi hoje mesmo, mas eu poderia ter puxado eventos anteriores aqui.
Olha lá.
Quem que foi o sender?
Quem que é o número do telefone da Evolution?
Tudinho aqui, pessoal.
Com base nisso, você pode vir e criar uma série de integrações, uma série de workflows aí
para poder enviar esses dados para algum lugar, tá, gente?
E pensa bem nisso.
Você como cara do marketing, você como gestor, né?
Um curso de gestores, né?
Você como gestor.
Não perde informação.
O gestor não pode perder informação.
Isso aqui, pessoal.
Ah, Luiz, não uso.
Não uso agora, pessoal.
Desde que eu passar um mês, dois meses, vocês vão dar valor pra caramba pra isso daqui.
Nossa, Luiz, depois que você falou pra mim, cara,
eu consegui pegar aquela galerinha que desengajou do grupo,
porque pelo message, pelo message, é, up cert,
eu consigo saber quem são as pessoas que estão enviando mensagens nos meus grupos.
Então eu posso ter um campinho lá, data da última mensagem no grupo.
Eu mapeio só um grupo, eu vou receber só um grupo aqui.
Por exemplo, né, eu tenho vários grupos, mas eu poderia fazer um if ali
e falar, eu só quero saber desse grupo específico aqui, ó.
Pessoal, eu consigo fazer um ranking de quem mandou mais mensagem.
Eu consigo fazer um nomáutico, armazenar lá que tal dia o Edson, o Fabrício, o Cássio,
eles foram e falaram.
Eu posso também segmentar quem não tem esse campo preenchido.
Quem não tem o campo preenchido, pessoal, são pessoas que só estão ali olhando.
Então eu consigo separar a minha audiência.
Quem é o cara que interage?
Quem é o cara que responde?
Quem é o cara que publica?
Quem é o cara que só olha?
De novo, a copy é uma copy a cada um.
Cada um ali é um universo diferente.
Cada grupo desse contato é um universo diferente.
E poder trabalhar melhor isso.
Aqueles caras que são muito ativos em comunidade, eles têm o valor deles.
É um cara legal para você poder montar uma outra comunidade,
você já sabe quem que você chama.
Ah, Luiz, vou montar aqui uma campanha que eu vou...
Eu vou fazer uma campanha aqui, eu vou criar um grupo do WhatsApp.
Vai vir um lead para um grupo vazio, pessoal.
Vai vir um lead para um grupo com 10 pessoas, 5 pessoas.
É até ruim.
Dá uma impressão que sua campanha nem é boa.
Ninguém quer saber de você.
Eu não.
Eu vou chamar aqui a turminha que eu sei que interage bastante.
Fala, gente, entra no grupo aqui.
Entra nesse grupo também aqui.
Eu vou mandar uma mensagem para eles.
Eles entram no grupo.
Quando vier o meu primeiro lead, o grupo já está com mensagem.
Já tem gente respondendo.
Já tem lá umas 50 pessoas.
O cara fala, opa, o negócio é mais sério mesmo.
Até nisso, pessoal.
Até nisso ajuda, né?
Então, acho que fica...
Ficou claro para vocês aqui como é que é importante utilizar isso daqui.
Só tenham em mente, pessoal, que toda vez que eu rodar esse node
e rodar com sucesso, vai remover um item da fila.
Ele vai remover o item do habit.
Então, fica esperto para vocês aí
para que vocês não sejam impactados negativamente, né?
Uma vez que apagou a mensagem da fila, pessoal,
não tem mais como voltar a mensagem para a fila, tá?
Então, por isso que é importante você vir aqui
e configurar que você só quer que ele apague da fila
se executou com sucesso.
Se não executou com sucesso,
automaticamente esse cara aqui volta para a fila.
Então, super simples e super fácil trabalhar com o Habit.
Aqui com o Habit, o NHN e a Evolution API.
Eu tenho certeza, a gente vai fazer vários vídeos sobre isso daqui.
Tem muita coisa aqui que a gente pode extrair
desses eventos da Evolution
e que pode ajudar demais o seu marketing.
