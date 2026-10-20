---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F264"
message_id: 266
tamanho_mb: 110.99
atualizado: 2026-10-19
---

# #F264 132. Consumindo a Fila do RabbitMQ com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `110.99 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Olá, nessa aula vamos consumir a fila do Rabbit, então até então a gente adicionou bastante item na fila, acho que 25 itens aqui na minha fila e agora eu vou consumir, eu vou buscar esses itens para poder processar ele no meu workflow.
[00:22 - 00:42] Então olha só, eu vou vir aqui no meu sistema aqui do meu N2N e eu vou digitar Rabbit, vai aparecer aqui, RabbitMQTrigger, esse aqui é o node que vai buscar a informação no Rabbit, então eu vou utilizar o node Rabbit para adicionar o RabbitMQTrigger para consumir, tá bom?
[00:44 - 00:56] Eu tenho aqui a minha conta configurada, a mesma conta que eu utilizei para poder inserir, a mesma que eu vou utilizar aqui para poder consumir, a minha fila ela se chama Leads, essa fila que a gente criou junto aqui, uma fila chamada Leads
[00:56 - 01:10] E eu tenho que passar o mesmo argumento, eu passei aquela vez que eu adicionei o item, tá? Então para facilitar a vida de vocês, eu já vou deixar esse workflow aqui para vocês poderem baixar, tá?
[01:11 - 01:16] Aí não precisa configurar nada, você só importa o workflow, está tudo configuradinho para vocês já, essas opções aqui, tá bom?
[01:17 - 01:30] Olha só, aqui é importante notar o seguinte, o Rabbit ele salva o seu payload, ele salva o conteúdo da fila como um texto, e eu salvei um JSON lá, eu não salvei um texto
[01:30 - 01:42] Então aqui no seu Rabbit você tem algumas opções, por exemplo, o parseJSONBody, ele vai rodar um JSON parse nessa string para converter ela para JSON de novo para mim
[01:42 - 01:45] E tem uma outra opção que é a seguinte, é a OnlyContent
[01:45 - 01:54] Porque se eu rodar esse cara sem o OnlyContent, ele me devolve o conteúdo que eu inseri mais os cabeçalhos do Rabbit
[01:54 - 02:00] Caso você queira, você precise dos cabeçalhos do Rabbit, você tira o OnlyContent
[02:00 - 02:08] Caso você não for utilizar os cabeçalhos do Rabbit, você vem aqui e deixa o OnlyContent ativado
[02:09 - 02:17] Assim que eu apertar o botão para executar aqui o meu workflow, ele vai remover um item da fila
[02:17 - 02:27] Como o meu workflow não faz nada ainda, ele vai fazer o que? Ele vai remover o item, ele puxa o item e já remove, tá bom?
[02:27 - 02:31] Eu posso controlar isso, eu vou mostrar para vocês aqui como é que eu controlo isso
[02:31 - 02:39] Mas antes disso, olha, deixa eu só colocar aqui um Node-Wait, esse Node-Wait aqui pessoal, eu recomendo que em toda fila que você for fazer, você coloque um Node-Wait
[02:39 - 02:49] Coloque um Node-Wait, por quê? Porque você vai dar um respiro para o seu workflow, então ele busca um item da fila, ele aguarda um pouquinho e aí ele processa
[02:49 - 02:57] Você pode pôr um Node-Wait no começo ou no fim, tanto faz, mas eu recomendo que você coloque pelo menos um wait aí de um segundo
[02:57 - 03:03] Um segundo, né? Que seja, para o seu workflow poder respirar um pouco, porque ele roda muito rápido
[03:03 - 03:07] A gente vai ver aqui que ele roda muito rápido e roda vários ao mesmo tempo
[03:07 - 03:10] Então é importante você ter esse respiro, tá?
[03:10 - 03:18] Então eu vou pôr aqui 30 segundos só para fins didáticos, né? Você não vai pôr 30 segundos no seu workflow para rodar, porque vai demorar muito para executar os seus workflows, né?
[03:18 - 03:21] Mas só para que vocês possam acompanhar aqui
[03:21 - 03:30] E olha só, eu vou vir aqui, eu vou colocar de propósito um Maltic e eu vou configurar aqui esse Maltic para ele travar, tá bom?
[03:30 - 03:33] Então eu vou fazer esse cenário para vocês dessa maneira
[03:33 - 03:33] Então eu tenho aqui, ó
[03:33 - 03:41] .tps.barra.barra.m.luizof.dev.username123.100123
[03:41 - 03:45] Esse Maltic não existe, então ele vai me dizer aqui que não existe
[03:45 - 03:46] É isso que eu quero mesmo, tá gente?
[03:46 - 03:50] Eu vou travar aqui o workflow
[03:50 - 03:51] Então olha só
[03:51 - 03:56] Aqui no seu Trigger, eu vou receber um item da fila aqui
[03:56 - 03:59] A gente já viu nas aulas anteriores, né?
[03:59 - 04:02] Que assim que ele pega esse item da fila, esse item fica de lado
[04:02 - 04:04] Ninguém mais pega esse item
[04:04 - 04:07] Enquanto eu não informar o que fazer com esse item
[04:07 - 04:10] Pode apagar ou põe de volta na fila, né?
[04:10 - 04:14] Então esse item uma vez pego, ele fica ali parado
[04:14 - 04:16] O que eu tenho que fazer?
[04:16 - 04:18] Aqui no meu Habit
[04:18 - 04:23] E olha como é que é fantástica essa implementação que o N2N fez
[04:23 - 04:24] Eu tenho uma opção aqui, ó
[04:24 - 04:25] Que é a seguinte
[04:25 - 04:29] Remover da fila, quando?
[04:29 - 04:32] Quando que eu vou remover o item da fila?
[04:32 - 04:34] O padrão do N2N, pessoal
[04:34 - 04:37] Caso você não coloque essa opção aqui
[04:37 - 04:39] O padrão é imediatamente
[04:39 - 04:43] Ou seja, assim que ele puxou da fila
[04:43 - 04:45] Ele já manda a mensagem pro Habit
[04:45 - 04:47] Que é pro Habit remover
[04:47 - 04:49] Eu não quero esse comportamento
[04:49 - 04:49] Por quê?
[04:49 - 04:52] Porque geralmente você vai utilizar o seguinte
[04:52 - 04:54] Luiz, eu tô pegando um webhook do Hotmart
[04:54 - 04:57] Eu vou enviar pra um sistema que às vezes ele cai
[04:57 - 05:00] Se você utilizar aqui imediatamente
[05:00 - 05:03] Assim que você puxar o cara da fila
[05:03 - 05:04] E travou o seu Workflow
[05:04 - 05:06] Esse cara já foi removido da fila
[05:06 - 05:08] Então não tem mais volta, né?
[05:08 - 05:09] O que eu tenho aqui a opção?
[05:10 - 05:12] Quando o Workflow terminar
[05:12 - 05:14] Só que esse quando o Workflow terminar
[05:14 - 05:16] Tem uma pegadinha aqui, pessoal
[05:16 - 05:17] Com erro ou sem erro
[05:17 - 05:20] Então imagina que eu tenho 5 nodes do meu Workflow
[05:20 - 05:22] Assim que terminar o Workflow
[05:22 - 05:25] Se terminou com um erro no terceiro Node
[05:25 - 05:27] Ou se terminou com sucesso no quinto node
[05:27 - 05:29] Ele vai remover da fila
[05:29 - 05:31] Não quero isso também
[05:31 - 05:32] A melhor opção aqui é
[05:32 - 05:35] Quando a execução finalizar com sucesso
[05:35 - 05:37] E olha que interessante
[05:37 - 05:38] A gente vai ver isso aqui na prática
[05:38 - 05:40] Então eu recomendo sempre
[05:40 - 05:43] Que vocês utilizem esse padrão aqui pra sua fila
[05:43 - 05:46] Então você vai pôr aqui o cabeçalho do argumento
[05:46 - 05:48] Você vai pôr pra fazer o parse no body
[05:48 - 05:51] Você vai pôr pra retornar somente aqui
[05:51 - 05:52] O content
[05:52 - 05:54] Eu vou remover esse content um pouquinho
[05:54 - 05:56] Só pra fim didático
[05:56 - 05:57] Pra te mostrar alguma coisa aqui
[05:57 - 06:00] Mas geralmente a gente pede pra ele devolver
[06:00 - 06:02] Só o content pra gente mesmo, né?
[06:02 - 06:04] Eu vou esperar aqui 30 segundos
[06:04 - 06:07] E vai gerar um erro aqui no meu Maltic
[06:07 - 06:07] Tá bom?
[06:08 - 06:08] Então vamos lá
[06:08 - 06:10] Eu vou apertar aqui pra executar
[06:10 - 06:12] O que vai acontecer?
[06:12 - 06:13] Ele rodou o node
[06:13 - 06:14] Ele vai rodar aqui
[06:14 - 06:15] Olha só
[06:15 - 06:16] Aqui no meu Rabbit
[06:16 - 06:20] Eu tenho 25 itens prontos na fila
[06:20 - 06:22] O meu workflow acabou de puxar um
[06:22 - 06:23] Tá?
[06:23 - 06:27] Ele vai falar que eu tenho 24 itens prontos na fila
[06:27 - 06:28] E eu tenho um
[06:28 - 06:30] Pendente de conhecimento
[06:30 - 06:31] Pendente de resposta
[06:31 - 06:32] A gente já viu na aula anterior
[06:32 - 06:35] Que eu dou um ok ou dou um não ok
[06:35 - 06:37] Um erro ou um sucesso pra ele
[06:37 - 06:38] Então ele fala assim
[06:38 - 06:39] Olha, eu tenho um item aqui
[06:39 - 06:41] Que eu não sei o que aconteceu com ele
[06:41 - 06:44] Eu entreguei ele pra um consumidor ali
[06:44 - 06:45] Pro seu workflow, tá?
[06:46 - 06:46] Olha lá
[06:46 - 06:48] E aí o que vai acontecer, pessoal?
[06:48 - 06:49] Gerou o erro
[06:49 - 06:50] Né?
[06:50 - 06:52] Então ele puxou o item
[06:52 - 06:53] O item ficou lá
[06:53 - 06:55] Como pendente na minha fila
[06:55 - 06:55] Tá?
[06:56 - 06:57] Eu configurei a minha fila
[06:57 - 06:58] Pra que
[06:58 - 07:00] Só apagar o item
[07:00 - 07:00] Quando
[07:00 - 07:02] Terminar com sucesso
[07:02 - 07:03] Mas o meu workflow não terminou com sucesso
[07:03 - 07:04] O Maltic deu um erro
[07:04 - 07:05] Olha lá
[07:05 - 07:07] Ele voltou pra fila
[07:07 - 07:10] Não perdi esse item
[07:10 - 07:11] Se eu venho aqui agora
[07:11 - 07:11] E rodo de novo
[07:11 - 07:14] Ele vai buscar de novo
[07:14 - 07:14] O mesmo item
[07:14 - 07:15] Né?
[07:15 - 07:16] Vai de novo buscar
[07:16 - 07:17] Esse mesmo cara
[07:17 - 07:20] Vai voltar a ter 24 itens
[07:20 - 07:22] Vai voltar a ter um item
[07:22 - 07:25] Em processamento
[07:25 - 07:25] Aqui, né?
[07:26 - 07:28] E assim que esse workflow
[07:28 - 07:29] Travar de novo
[07:29 - 07:31] Esse item aqui
[07:31 - 07:32] Ele volta
[07:32 - 07:33] Tá bom?
[07:34 - 07:35] Deixa ele terminar aqui
[07:35 - 07:36] De processar
[07:36 - 07:37] Pra mostrar pra vocês uma coisa
[07:37 - 07:38] Então vai
[07:38 - 07:39] Demorar ali
[07:39 - 07:40] Os 30 segundos
[07:40 - 07:41] Que eu coloquei de propósito
[07:41 - 07:42] Pra dar tempo
[07:42 - 07:43] Que eu explicar pra vocês
[07:43 - 07:44] Mas pode ver
[07:44 - 07:45] Ele tá aqui
[07:45 - 07:47] Ele tá de lado
[07:47 - 07:49] Gerou o erro
[07:49 - 07:51] Ele volta de novo
[07:51 - 07:51] Pra fila
[07:51 - 07:53] Assim que
[07:53 - 07:55] Ele atualiza aqui
[07:55 - 07:56] De 5 em 5 segundos
[07:56 - 07:57] Então voltou pra fila
[07:57 - 07:59] Por isso que eu falo pra vocês
[07:59 - 08:00] Você não perde informação
[08:00 - 08:01] Se der tudo certo
[08:01 - 08:02] Sua fila vai embora
[08:02 - 08:03] Sua fila roda
[08:03 - 08:03] Que é uma maravilha
[08:03 - 08:05] Se der errado
[08:05 - 08:06] Ele volta
[08:06 - 08:07] Você não perde informação
[08:07 - 08:08] Então olha só
[08:08 - 08:09] Então aqui tá
[08:09 - 08:10] O item
[08:10 - 08:11] Que ele
[08:11 - 08:14] Que ele colocou pra mim aqui
[08:14 - 08:15] E olha que legal isso daqui
[08:15 - 08:16] Pessoal
[08:16 - 08:17] Um item importante
[08:17 - 08:19] Pra vocês observarem
[08:19 - 08:20] Quando eu colocar
[08:20 - 08:22] Eu vou diminuir um pouquinho
[08:22 - 08:22] Aqui o tempo
[08:22 - 08:23] Eu vou pôr agora aqui
[08:23 - 08:25] 15 segundos
[08:25 - 08:27] Quando eu vier aqui
[08:27 - 08:28] E colocar esse workflow
[08:28 - 08:29] Em produção
[08:29 - 08:30] Eu vou ativar o trigger
[08:30 - 08:31] Tá?
[08:32 - 08:32] Então ó
[08:32 - 08:33] Quando eu colocar em produção
[08:33 - 08:35] Ele não vai deixar
[08:35 - 08:35] Pôr em produção
[08:35 - 08:36] Em produção
[08:36 - 08:37] Por causa do Maltic
[08:37 - 08:38] Deixa eu recarregar aqui
[08:38 - 08:41] Assim que o workflow
[08:41 - 08:42] Tiver em produção
[08:42 - 08:45] Ele vai vir aqui
[08:45 - 08:46] Você vai ver
[08:46 - 08:47] Que ele vai ficar rodando
[08:47 - 08:48] Olha lá
[08:48 - 08:49] Ele vai rodar
[08:49 - 08:52] Todos os itens da fila
[08:52 - 08:53] Pode ver que estão todos aqui
[08:53 - 08:54] Se você vir aqui
[08:54 - 08:55] Ele vai acabar
[08:55 - 08:56] Rapidinho
[08:56 - 08:58] Esses caras aqui
[08:58 - 08:59] Olha lá
[08:59 - 09:00] Ele colocou os 25
[09:00 - 09:02] Pra rodar
[09:02 - 09:04] Você corre um grande risco
[09:04 - 09:05] De travar o seu NTN
[09:05 - 09:08] Se você instalou o seu NTN
[09:08 - 09:09] Pela Promovo Web
[09:09 - 09:11] O seu NTN já está em fila também
[09:11 - 09:12] Uma fila interna
[09:12 - 09:14] Do NTN
[09:14 - 09:15] Então beleza
[09:15 - 09:15] Tá?
[09:16 - 09:17] Mas pode ver
[09:17 - 09:18] Que ele vai estar sempre rodando
[09:18 - 09:20] Ele nunca vai parar de rodar
[09:20 - 09:22] Enquanto tiver item na fila
[09:22 - 09:23] E vai ter item na fila
[09:23 - 09:24] Porque ele está dando um erro
[09:24 - 09:26] Então ele pega e volta
[09:26 - 09:26] Pega e devolve
[09:26 - 09:27] Pega e devolve
[09:27 - 09:28] Então sempre tem item na fila
[09:28 - 09:28] Né?
[09:29 - 09:30] A hora que você vier aqui
[09:30 - 09:31] Parar
[09:31 - 09:32] Estopar o seu workflow
[09:32 - 09:34] Aí sim
[09:34 - 09:36] Esses caras vão
[09:36 - 09:37] Voltando aos poucos
[09:37 - 09:38] Pra fila
[09:38 - 09:38] Tá?
[09:39 - 09:39] Então
[09:39 - 09:40] Luiz
[09:40 - 09:41] Isso aí seria mil
[09:41 - 09:42] Ele vai rodar os mil?
[09:43 - 09:44] Se você deixar assim
[09:44 - 09:44] Vai?
[09:45 - 09:45] Tá?
[09:45 - 09:45] Esse
[09:45 - 09:47] Tem que ficar atento
[09:47 - 09:48] Muito atento com isso
[09:48 - 09:49] Tá gente?
[09:49 - 09:50] Muito atento
[09:50 - 09:51] Pode ver que aos pouquinhos
[09:51 - 09:52] Ele vai terminando aqui
[09:52 - 09:53] Os processamentos aqui
[09:53 - 09:54] Que ele espera ali
[09:54 - 09:56] Os 15 segundos
[09:56 - 09:56] Né?
[09:56 - 09:57] Os 30 segundos
[09:57 - 09:57] Não sei
[09:57 - 09:58] Ele vai esperando
[09:58 - 10:00] Aqui já caiu na fila
[10:00 - 10:01] Do próprio NTN
[10:01 - 10:01] Tá?
[10:02 - 10:02] Mas olha só
[10:02 - 10:03] Tem como resolver isso
[10:03 - 10:03] Olha lá
[10:03 - 10:05] Os 25 voltaram pra fila
[10:05 - 10:06] Ele pegou os 25
[10:06 - 10:08] Deu erro nos 25
[10:08 - 10:10] Os 25 voltaram pra fila
[10:10 - 10:12] Mas lembrando de novo
[10:12 - 10:12] Né?
[10:12 - 10:13] A implementação do NTN
[10:13 - 10:14] É fantástica
[10:14 - 10:16] Aqui nas opções
[10:16 - 10:17] Você tem aqui ó
[10:17 - 10:19] Mensagens paralelas
[10:19 - 10:20] Ele até fala
[10:20 - 10:22] Se você colocar menos 1
[10:22 - 10:24] Ele vai pegar tudo
[10:24 - 10:26] E aí você corre o risco de travar
[10:26 - 10:27] Mas não
[10:27 - 10:29] Eu quero pegar de 3 em 3
[10:29 - 10:30] Então eu venho aqui
[10:30 - 10:30] Eu digito 3
[10:30 - 10:32] Tá?
[10:32 - 10:32] Deixa eu ver aqui
[10:32 - 10:33] Se terminou já
[10:33 - 10:34] O processamento da fila
[10:34 - 10:35] Pra não
[10:35 - 10:35] Olha lá
[10:35 - 10:36] Tá rodando alguns ainda
[10:36 - 10:38] Pode ver que já foi acabando
[10:38 - 10:39] Né?
[10:39 - 10:40] Então tem alguns
[10:40 - 10:42] Que já estão processando ainda
[10:42 - 10:44] Acontece
[10:44 - 10:45] Na hora que eu
[10:45 - 10:46] Que eu apertar aqui
[10:46 - 10:48] Pra poder ativar
[10:48 - 10:49] Ele vai colocar
[10:49 - 10:50] Ao mesmo tempo
[10:50 - 10:51] 3 workflows
[10:51 - 10:52] Pra rodar
[10:52 - 10:53] Então ele vai buscar
[10:53 - 10:54] 3 itens
[10:54 - 10:55] Da minha fila
[10:55 - 10:57] Só que não é cron
[10:57 - 10:57] Tá gente?
[10:57 - 10:58] Que é um stream
[10:58 - 10:59] Então ele vai buscar
[10:59 - 10:59] 3
[10:59 - 11:01] Terminou 1
[11:01 - 11:02] No mesmo segundo
[11:02 - 11:03] Ele já vai lá
[11:03 - 11:03] E busca outro
[11:03 - 11:04] Então ele nunca vai ter
[11:04 - 11:05] Menos de 3 rodando
[11:05 - 11:06] Tá?
[11:06 - 11:07] Ele só vai ter
[11:07 - 11:08] Menos de 3 rodando
[11:08 - 11:09] Ou parar de rodar
[11:09 - 11:10] A hora que zerar a fila
[11:10 - 11:11] Então
[11:11 - 11:11] Ah Luiz
[11:11 - 11:12] Eu inseri
[11:12 - 11:13] 10 mil itens
[11:13 - 11:14] Eu vou rodar
[11:14 - 11:15] De 3 em 3
[11:15 - 11:16] Vai ficar o dia
[11:16 - 11:17] Todo rodando
[11:17 - 11:19] E aí você vai calcular
[11:19 - 11:20] Esse limite paralelo
[11:20 - 11:20] Aqui
[11:20 - 11:22] De acordo com os recursos
[11:22 - 11:22] Da sua máquina
[11:22 - 11:23] Né?
[11:23 - 11:24] Se você tem uma máquina
[11:24 - 11:25] Com 1 giga de memória
[11:25 - 11:26] Não dá pra colocar muito
[11:26 - 11:27] Pra rodar gente
[11:27 - 11:27] Ah Luiz
[11:27 - 11:28] Eu tenho uma máquina
[11:28 - 11:28] Boa aqui
[11:28 - 11:28] Uma máquina
[11:28 - 11:30] Um pouco mais potente
[11:30 - 11:31] Beleza daí
[11:31 - 11:31] Pode eu colocar
[11:31 - 11:32] 10 pra rodar
[11:32 - 11:33] 15 pra rodar
[11:33 - 11:34] Ao mesmo tempo
[11:34 - 11:35] É bom que você
[11:35 - 11:36] Dá uma vazão
[11:36 - 11:37] Pra sua fila
[11:37 - 11:38] Mais rápido
[11:38 - 11:38] Né?
[11:38 - 11:39] Então aqui ó
[11:39 - 11:40] Terminou de rodar
[11:40 - 11:41] Todos os meus itens
[11:41 - 11:42] Agora eu vim aqui
[11:42 - 11:43] Eu marquei 3
[11:43 - 11:44] Então olha só
[11:44 - 11:46] A hora que eu ativar
[11:46 - 11:47] Aqui o meu workflow
[11:47 - 11:49] Ele vai colocar
[11:49 - 11:50] Pra rodar pra mim
[11:50 - 11:51] Sempre 3
[11:51 - 11:51] Ao mesmo tempo
[11:51 - 11:52] Então ele vai lá
[11:52 - 11:53] Ele busca 3
[11:53 - 11:55] Dá erro nos 3
[11:55 - 11:56] Ele devolve esses 3
[11:56 - 11:57] Pega os próximos 3
[11:57 - 11:59] Dá erro
[11:59 - 12:00] Mas nunca vai ter mais
[12:00 - 12:01] Do que 3 rodando
[12:01 - 12:01] Ao mesmo tempo
[12:01 - 12:03] Então aqui você controla
[12:03 - 12:04] O paralelismo
[12:04 - 12:05] Da sua fila
[12:05 - 12:06] Tá?
[12:06 - 12:06] Então
[12:06 - 12:07] Luiz
[12:07 - 12:08] Eu tenho 10 mil itens
[12:08 - 12:09] Eu vou mandar um por vez?
[12:09 - 12:09] Não
[12:09 - 12:10] Você pode
[12:10 - 12:12] Você vai sempre processar um por vez
[12:12 - 12:12] Tá?
[12:12 - 12:14] Mas você pode rodar em paralelo
[12:14 - 12:15] Olha que maravilhoso
[12:15 - 12:15] Isso daqui
[12:15 - 12:16] Né?
[12:16 - 12:18] Esse processamento em paralelo
[12:18 - 12:18] Tá?
[12:18 - 12:19] Da fila do
[12:19 - 12:20] Do NTN
[12:20 - 12:21] Então pessoal
[12:21 - 12:22] Assim você controla
[12:22 - 12:23] Essa vazão
[12:23 - 12:24] O Node Wait
[12:24 - 12:25] Aqui dentro
[12:25 - 12:26] Ele vai ser o cara
[12:26 - 12:27] Que vai dizer pra você
[12:27 - 12:28] Quanto tempo
[12:28 - 12:29] Tem que durar
[12:29 - 12:30] Esse workflow aí
[12:30 - 12:31] Então ele pega um cara
[12:31 - 12:32] Ele demora pelo menos
[12:32 - 12:34] Ali uns 10 segundos
[12:34 - 12:34] No wait
[12:34 - 12:36] Além do tempo normal
[12:36 - 12:37] De processamento
[12:37 - 12:37] Né?
[12:37 - 12:38] E aí ele vai lá
[12:38 - 12:39] E pega o próximo
[12:39 - 12:40] Então você não sobrecarrega
[12:40 - 12:41] O seu habit
[12:41 - 12:42] E você não sobrecarrega
[12:42 - 12:43] O seu NTN
[12:43 - 12:44] No mesmo servidor
[12:44 - 12:45] Tá bom?
[12:46 - 12:47] Aqui no seu habit
[12:47 - 12:48] Você vai ver
[12:48 - 12:48] Que hora ele fala
[12:48 - 12:49] Que tem 22
[12:49 - 12:50] A hora ele fala
[12:50 - 12:50] Que tem 25
[12:50 - 12:51] Daqui a pouco
[12:51 - 12:52] Tem 22 de novo
[12:52 - 12:52] Por quê?
[12:52 - 12:53] Porque eu tô pegando
[12:53 - 12:53] Esse link
[12:53 - 12:54] Estou pegando e devolvendo
[12:54 - 12:55] Né?
[12:55 - 12:56] Essa aqui ó
[12:56 - 12:57] Rede livre daqui
[12:57 - 12:57] Né?
[12:58 - 12:58] Olha lá
[12:58 - 13:01] Então é muito legal
[13:01 - 13:01] Essa questão
[13:01 - 13:03] Do NTN
[13:03 - 13:04] De funcionamento
[13:04 - 13:04] Né?
[13:05 - 13:05] Aqui ó
[13:05 - 13:06] Eu vou rodar
[13:06 - 13:06] O meu workflow de novo
[13:06 - 13:07] Só pra fazer um teste
[13:07 - 13:09] Então aqui ele vai
[13:09 - 13:11] Informar que eu puxei
[13:11 - 13:11] Mais um
[13:11 - 13:12] E dentro da fila
[13:12 - 13:12] Né?
[13:12 - 13:14] Mas até agora
[13:14 - 13:14] Como o meu
[13:14 - 13:15] Malt
[13:15 - 13:16] Que tá travando
[13:16 - 13:17] Eu não tô perdendo
[13:17 - 13:18] A minha fila
[13:18 - 13:18] Né?
[13:18 - 13:19] Isso é o mais importante
[13:19 - 13:20] Né?
[13:20 - 13:24] Aí você vem aqui
[13:24 - 13:25] Né?
[13:25 - 13:25] Então beleza
[13:25 - 13:26] De novo
[13:26 - 13:26] Travou
[13:26 - 13:27] Só que olha só
[13:27 - 13:28] Eu removi aqui
[13:28 - 13:29] Aquela opção
[13:29 - 13:31] Do Only Body
[13:31 - 13:32] Only Content
[13:32 - 13:33] Porque o Only Content
[13:33 - 13:34] Ele só me dá
[13:34 - 13:35] O conteúdo
[13:35 - 13:36] Eu removi
[13:36 - 13:37] Pra poder mostrar
[13:37 - 13:37] Pra vocês
[13:37 - 13:38] Um item interessante
[13:38 - 13:39] Se eu for observar
[13:39 - 13:41] Aqui os cabeçalhos
[13:41 - 13:42] Do Habit
[13:42 - 13:43] Olha aqui ó
[13:43 - 13:44] Ele tem aqui ó
[13:44 - 13:45] X Delivery Cont
[13:45 - 13:47] Ele tá me informando
[13:47 - 13:48] Que esse item
[13:48 - 13:49] Ele é uma
[13:49 - 13:50] Reentrega
[13:50 - 13:50] Ou seja
[13:50 - 13:51] Eu já busquei
[13:51 - 13:52] Esse item uma vez
[13:52 - 13:54] Já é mais de uma vez
[13:54 - 13:55] Que eu busquei
[13:55 - 13:55] Esse item
[13:55 - 13:56] E esse cara
[13:56 - 13:57] Especificamente
[13:57 - 13:58] É a segunda vez
[13:58 - 13:59] Que ele me entrega
[13:59 - 14:01] Então pessoal
[14:01 - 14:01] Vou dar um exemplo
[14:01 - 14:02] Pra vocês
[14:02 - 14:02] Tá?
[14:02 - 14:03] Um exemplo simples mesmo
[14:03 - 14:05] Deu aí final de ano
[14:05 - 14:05] Um feriado
[14:05 - 14:07] Travou na sexta-feira
[14:07 - 14:07] O seu sistema
[14:07 - 14:09] O Only Trainer
[14:09 - 14:09] Vai ficar ali ó
[14:09 - 14:10] Rodando
[14:10 - 14:10] Rodando
[14:10 - 14:10] Rodando
[14:10 - 14:11] Sexto
[14:11 - 14:11] Sábado
[14:11 - 14:11] Sábado
[14:11 - 14:11] Sábado
[14:11 - 14:11] Domingo
[14:11 - 14:12] Segundo
[14:12 - 14:13] Que você vai ver
[14:13 - 14:14] Vai tá aqui ó
[14:14 - 14:14] É a
[14:14 - 14:16] Quinquagésima vez
[14:16 - 14:17] Que eu entrego
[14:17 - 14:18] Esse cara pra você
[14:18 - 14:19] Mas você não perdeu
[14:19 - 14:20] Esse item
[14:20 - 14:21] Então olha só
[14:21 - 14:23] Quantas vezes
[14:23 - 14:23] Você tem chance
[14:23 - 14:24] Disso
[14:24 - 14:25] De você não perder
[14:25 - 14:26] Informação
[14:26 - 14:27] Então aqui ele tá mostrando
[14:27 - 14:28] Pra você
[14:28 - 14:28] Olha Luiz
[14:28 - 14:30] Eu sei que
[14:30 - 14:32] Problemas acontecem
[14:32 - 14:32] Tá?
[14:32 - 14:33] Essa aqui é a segunda vez
[14:33 - 14:34] Já que eu busco
[14:34 - 14:35] Esse cara
[14:35 - 14:36] No sistema
[14:36 - 14:36] Tá?
[14:36 - 14:37] Deixa eu desabilitar
[14:37 - 14:38] Aqui o
[14:38 - 14:39] Workflow
[14:39 - 14:39] Pra ele parar
[14:39 - 14:42] De rodar aqui
[14:42 - 14:43] Então é legal
[14:43 - 14:44] Que quando você não usa
[14:44 - 14:44] Aquela opção
[14:44 - 14:45] Only Content
[14:45 - 14:47] Você tem esse
[14:47 - 14:47] Benefício
[14:47 - 14:48] Vamos dizer assim
[14:48 - 14:49] Então eu venho aqui
[14:49 - 14:51] E coloco
[14:51 - 14:52] Only Content de novo
[14:52 - 14:53] Só pra acontecer o que?
[14:53 - 14:54] Pra poder
[14:54 - 14:55] Ele
[14:55 - 14:55] Ele me
[14:55 - 14:56] Não
[14:56 - 14:57] Aí não vem mais
[14:57 - 14:57] Pra mim
[14:57 - 14:58] Essa informação
[14:58 - 14:59] Essa meta informação
[14:59 - 15:00] Só vai vir mesmo
[15:00 - 15:01] A informação
[15:01 - 15:02] Do
[15:02 - 15:05] Dos
[15:05 - 15:05] Os dados
[15:05 - 15:06] Que eu inseri
[15:06 - 15:07] Só os dados
[15:07 - 15:07] Que eu inseri
[15:07 - 15:08] Lá
[15:08 - 15:09] No Node
[15:09 - 15:09] Tá bom?
[15:10 - 15:10] Tranquilo aqui
[15:10 - 15:11] Pessoal
[15:11 - 15:12] Então olha só
[15:12 - 15:13] Eu vou fazer o que agora?
[15:13 - 15:14] Eu vou remover
[15:14 - 15:15] O NodeMount
[15:15 - 15:16] Eu não vou arrumar
[15:16 - 15:17] Aqui
[15:17 - 15:17] Não vou pôr credencial
[15:17 - 15:18] Mas vamos supor
[15:18 - 15:19] Que eu fui lá
[15:19 - 15:20] E corrigi o problema
[15:20 - 15:22] O meu Malte caiu
[15:22 - 15:22] Ou
[15:22 - 15:24] O meu crédito acabou
[15:24 - 15:25] Em algum sistema
[15:25 - 15:26] Estourei lá
[15:26 - 15:27] Minha cota
[15:27 - 15:28] Enfim
[15:28 - 15:29] Aconteceu um problema
[15:29 - 15:30] Eu remo
[15:30 - 15:32] Eu corrigi o problema
[15:32 - 15:32] Ou seja
[15:32 - 15:33] Agora o meu Workflow
[15:33 - 15:34] Vai ter um final
[15:34 - 15:36] Então eu tirei
[15:36 - 15:36] Ali
[15:36 - 15:37] Vou pôr um 7
[15:37 - 15:37] Então não vai ter
[15:37 - 15:38] Mais nenhum erro
[15:38 - 15:39] Acontecendo aqui
[15:39 - 15:40] Tá certo?
[15:40 - 15:41] A hora que eu vier aqui
[15:41 - 15:42] E rodar
[15:42 - 15:44] Olha lá
[15:44 - 15:45] Eu tô com 25 itens lá
[15:45 - 15:47] Dessa vez
[15:47 - 15:49] Ele vai buscar o item
[15:49 - 15:50] Ele vai processar
[15:50 - 15:51] O item
[15:51 - 15:52] Com sucesso
[15:52 - 15:54] Lembra da opçãozinha ali
[15:54 - 15:56] Terminou com sucesso?
[15:56 - 15:57] Terminou
[15:57 - 15:57] Né?
[15:57 - 15:59] Quando terminar com sucesso
[15:59 - 16:00] Esse cara
[16:00 - 16:01] Não volta mais pra fila
[16:01 - 16:03] Ele vai responder
[16:03 - 16:04] Pro
[16:04 - 16:05] Habit
[16:05 - 16:05] Um ACK
[16:05 - 16:06] Vai dizer assim
[16:06 - 16:06] Olha
[16:06 - 16:08] Ok
[16:08 - 16:09] Processei esse cara
[16:09 - 16:10] Com sucesso
[16:10 - 16:12] Ele vai sair daqui
[16:12 - 16:13] E agora eu tenho
[16:13 - 16:14] 24 itens na fila
[16:14 - 16:15] Ele realmente
[16:15 - 16:17] Processou com sucesso
[16:17 - 16:18] A minha
[16:18 - 16:19] O item ali
[16:19 - 16:20] Ele foi lá
[16:20 - 16:21] E removeu o cara da fila
[16:21 - 16:22] Então se eu vier agora aqui
[16:22 - 16:23] E ativar o meu Workflow
[16:23 - 16:25] E olhar aqui
[16:25 - 16:26] Ele puxou 3
[16:26 - 16:27] Olha lá
[16:27 - 16:28] Ele vai puxar 3
[16:28 - 16:30] Opa
[16:30 - 16:31] Tô com 24
[16:31 - 16:32] Vai pra 21
[16:32 - 16:33] E aí ele vai
[16:33 - 16:35] Terminar de processar
[16:35 - 16:35] Esses 3
[16:35 - 16:37] Ele já vai buscar
[16:37 - 16:37] Outro
[16:37 - 16:38] Né?
[16:38 - 16:38] Então assim
[16:38 - 16:40] Lembrando que esse paralelo
[16:40 - 16:40] Pessoal
[16:40 - 16:41] Cada um ali é independente
[16:41 - 16:42] Então vamos supor que um
[16:42 - 16:43] Demora um pouquinho mais
[16:43 - 16:44] Pra rodar
[16:44 - 16:45] Assim que ele terminar
[16:45 - 16:47] Ele vai buscar outro
[16:47 - 16:48] Não quer dizer que ele vai
[16:48 - 16:49] Buscar os 3 ao mesmo tempo
[16:49 - 16:50] Quer dizer que ele vai estar
[16:50 - 16:51] Sempre executando 3
[16:51 - 16:52] Olha lá
[16:52 - 16:53] Tô com 18 agora
[16:53 - 16:55] Rodou com sucesso
[16:55 - 16:57] Rodou mais com sucesso
[16:57 - 16:57] Aqui
[16:57 - 16:58] Rodou 6
[16:58 - 17:00] Então já removeu mais itens
[17:00 - 17:02] E aí você vai dando vazão
[17:02 - 17:03] Pra sua fila
[17:03 - 17:04] Então resolveu o seu problema
[17:04 - 17:06] Agora sua fila anda de novo
[17:06 - 17:07] Sua informação tá quietinha ali
[17:07 - 17:08] Salva ali
[17:08 - 17:11] Terminou de rodar
[17:11 - 17:11] Beleza
[17:11 - 17:13] Ele vai rodando
[17:13 - 17:14] Até ele zerar aqui
[17:14 - 17:16] A sua fila
[17:16 - 17:17] Aqui no
[17:17 - 17:19] Lembrando sempre então
[17:19 - 17:20] De configurar
[17:20 - 17:21] No node do Rabbit Trigger
[17:21 - 17:23] O quanto que você quer
[17:23 - 17:24] Rodar de paralelo
[17:24 - 17:26] Sempre marcar a opção de
[17:26 - 17:27] Parte body
[17:27 - 17:29] Se você quiser né
[17:29 - 17:31] E for útil pra você
[17:31 - 17:33] Você deixa lá os cabeçalhos
[17:33 - 17:33] Se não
[17:33 - 17:35] Você marca aqui o only content
[17:35 - 17:37] E importantíssimo
[17:37 - 17:38] Sempre colocar esse daqui
[17:38 - 17:38] Tá
[17:38 - 17:40] Só vai remover o cara da fila
[17:40 - 17:41] Se o seu workflow
[17:41 - 17:42] Funcionar
[17:42 - 17:43] Sem travamentos
[17:43 - 17:44] Tá bom
[17:44 - 17:45] Então aí ele vai
[17:45 - 17:48] Ter sucesso aqui
[17:48 - 17:49] No seu
[17:49 - 17:51] No seu item né
[17:51 - 17:53] Outro ponto importante pessoal
[17:53 - 17:54] Eu vou desabilitar aqui
[17:54 - 17:55] Só pra
[17:55 - 17:58] Pra exemplificar
[17:58 - 17:58] Ah tô com
[17:58 - 18:00] Tô com três itens né
[18:00 - 18:01] Ele vai rodar aqui
[18:01 - 18:02] Esses três últimos
[18:02 - 18:03] Vai sobrar
[18:03 - 18:03] Acho que só
[18:03 - 18:04] Só três
[18:04 - 18:07] Luiz
[18:07 - 18:09] E se der um problema
[18:09 - 18:11] Vamos supor
[18:11 - 18:12] Não gerou um erro
[18:12 - 18:13] No meu workflow
[18:13 - 18:15] Mas eu fiz aqui um cálculo
[18:15 - 18:17] Eu pesquisei de uma API
[18:17 - 18:19] O retorno da API
[18:19 - 18:20] Me deu uma informação
[18:20 - 18:21] Que não era esperada
[18:21 - 18:23] Mas não gerou erro
[18:23 - 18:24] Como que eu faço
[18:24 - 18:25] Pra não remover
[18:25 - 18:27] Esse cara da fila
[18:27 - 18:28] O N2N pessoal
[18:28 - 18:29] Ele tem aqui né
[18:29 - 18:30] Então você pode fazer aí
[18:30 - 18:31] As suas verificações
[18:31 - 18:32] Usar um IF
[18:32 - 18:33] Por exemplo
[18:33 - 18:34] Usar um switch
[18:34 - 18:35] Enfim
[18:35 - 18:36] Mas o N2N
[18:36 - 18:37] Ele tem aqui
[18:37 - 18:38] Um
[18:38 - 18:39] Um
[18:39 - 18:40] Um node
[18:40 - 18:40] Chamado
[18:40 - 18:41] Stopping and Error
[18:41 - 18:41] Né
[18:41 - 18:44] Ele vai fazer o que
[18:44 - 18:44] Ele vai
[18:44 - 18:45] Ele vai
[18:45 - 18:47] Informar
[18:47 - 18:47] Ele vai parar
[18:47 - 18:48] O seu workflow
[18:48 - 18:49] Né
[18:49 - 18:49] Ó
[18:49 - 18:51] Usei esse
[18:51 - 18:52] Erro
[18:52 - 18:53] Para não
[18:53 - 18:55] Remover
[18:55 - 18:56] Da fila
[18:56 - 18:58] Então
[18:58 - 18:59] Vai acontecer
[18:59 - 19:00] Um funcionamento
[19:00 - 19:00] Normal
[19:00 - 19:01] Do seu workflow
[19:01 - 19:02] Mas
[19:02 - 19:03] Você verificou
[19:03 - 19:04] Uma informação
[19:04 - 19:05] Ou você chamou
[19:05 - 19:05] Uma API
[19:05 - 19:06] E a API
[19:06 - 19:07] Não te deu
[19:07 - 19:08] Um retorno
[19:08 - 19:08] Para você
[19:08 - 19:09] Que não era
[19:09 - 19:09] O que você esperava
[19:09 - 19:11] Não gerou
[19:11 - 19:11] Uma exceção
[19:11 - 19:13] Você vai fazer
[19:13 - 19:14] Sua verificação
[19:14 - 19:15] E você
[19:15 - 19:15] De propósito
[19:15 - 19:17] Vai
[19:17 - 19:18] É
[19:18 - 19:19] Ó
[19:19 - 19:19] Estou com
[19:19 - 19:21] Oito itens aqui
[19:21 - 19:21] Não
[19:21 - 19:22] Você de propósito
[19:22 - 19:23] Você vai
[19:23 - 19:24] Remover
[19:24 - 19:25] Você vai
[19:25 - 19:26] Gerar um erro
[19:26 - 19:27] Para não remover
[19:27 - 19:28] Esse cara da fila
[19:28 - 19:28] Tá
[19:28 - 19:29] Então
[19:29 - 19:30] Mesmo
[19:30 - 19:30] Numa execução
[19:30 - 19:31] De sucesso
[19:31 - 19:32] Você pode
[19:32 - 19:33] Gerar um erro
[19:33 - 19:34] Para que ele
[19:34 - 19:35] Não saia
[19:35 - 19:36] Da fila
[19:36 - 19:37] Fica aí
[19:37 - 19:37] A seu critério
[19:37 - 19:38] As vezes
[19:38 - 19:39] Você chama
[19:39 - 19:39] Uma API
[19:39 - 19:41] Para validar
[19:41 - 19:41] Por exemplo
[19:41 - 19:42] A API
[19:42 - 19:42] Fala assim
[19:42 - 19:43] Acabou
[19:43 - 19:44] O seu crédito
[19:44 - 19:45] Mas ela não retorna
[19:45 - 19:45] Um erro
[19:45 - 19:46] Mas ela retornou
[19:46 - 19:46] Para você
[19:46 - 19:47] A informação
[19:47 - 19:47] Que acabou
[19:47 - 19:48] O seu crédito
[19:48 - 19:48] Você pode
[19:48 - 19:49] Fazer um
[19:49 - 19:49] IF
[19:49 - 19:49] Olha
[19:49 - 19:50] Se o retorno
[19:50 - 19:50] Da API
[19:50 - 19:51] Foi
[19:51 - 19:51] Acabou
[19:51 - 19:52] Crédito
[19:52 - 19:52] Gera
[19:52 - 19:53] Exceção
[19:53 - 19:54] Por quê?
[19:54 - 19:54] Porque em algum momento
[19:54 - 19:55] Eu vou recarregar
[19:55 - 19:56] Esse crédito
[19:56 - 19:56] E aí
[19:56 - 19:57] Minha fila
[19:57 - 19:57] Volta
[19:57 - 19:59] A rodar de novo
[19:59 - 19:59] Tá
[19:59 - 19:59] Então
[19:59 - 20:00] Fica atento
[20:00 - 20:01] Com isso
[20:01 - 20:01] Esse node
[20:01 - 20:02] É bem útil
[20:02 - 20:03] Nessa situação
[20:03 - 20:03] De você poder
[20:03 - 20:04] Utilizar a fila
[20:04 - 20:05] Você vai
[20:05 - 20:06] De propósito
[20:06 - 20:07] Gerar um erro
[20:07 - 20:08] E sempre
[20:08 - 20:08] Tenha em mente
[20:08 - 20:10] Vai processar
[20:10 - 20:11] Informação
[20:11 - 20:12] Seja o que está
[20:12 - 20:13] Vindo de um
[20:13 - 20:13] Webhook
[20:13 - 20:14] Você vai inserir
[20:14 - 20:16] No Habit
[20:16 - 20:16] A informação
[20:16 - 20:17] Do Webhook
[20:17 - 20:18] Ou seja
[20:18 - 20:19] De alguma outra
[20:19 - 20:19] Integração
[20:19 - 20:20] Que você tenha
[20:20 - 20:21] Comece a utilizar
[20:21 - 20:22] A fila
[20:22 - 20:22] Agora
[20:22 - 20:23] Vai ali
[20:23 - 20:23] E cria fila
[20:23 - 20:24] Para tudo
[20:24 - 20:25] Não tem problema
[20:25 - 20:26] O Habit
[20:26 - 20:27] Ele é bem robusto
[20:27 - 20:28] Ele vai fazer
[20:28 - 20:29] Um bom uso
[20:29 - 20:30] Da sua máquina
[20:30 - 20:31] Para poder gerenciar
[20:31 - 20:32] A sua fila
[20:32 - 20:33] O principal
[20:33 - 20:33] Pessoal
[20:33 - 20:34] É você não perder
[20:34 - 20:35] A informação
[20:35 - 20:36] A partir de hoje
[20:36 - 20:37] Tenho certeza
[20:37 - 20:37] Que isso aqui
[20:37 - 20:38] Acrescentou
[20:38 - 20:39] Uma camada
[20:39 - 20:40] Muito grande
[20:40 - 20:41] De segurança
[20:41 - 20:42] E de padronização
[20:42 - 20:44] Nas suas filas
[20:44 - 20:45] No seu processamento
[20:45 - 20:46] Dos seus workflows
[20:46 - 20:47] Para que você
[20:47 - 20:48] Comece a utilizar
[20:48 - 20:48] O Win-to-Win
[20:48 - 20:50] Do modo mais profissional
[20:50 - 20:50] O profissional
[20:50 - 20:51] Que eu digo para vocês
[20:51 - 20:52] Eu sempre comento
[20:52 - 20:52] Nas aulas
[20:52 - 20:54] Vocês serão cobrados
[20:54 - 20:55] Como programadores
[20:55 - 20:55] Isso aqui
[20:55 - 20:56] É o beabá
[20:56 - 20:57] Da programação
[20:57 - 20:58] Programação
[20:58 - 20:58] Você tem lá
[20:58 - 21:00] Editor de texto
[21:00 - 21:00] Você vai fazer
[21:00 - 21:01] Uma linha de código
[21:01 - 21:02] Fila
[21:02 - 21:02] Por que?
[21:03 - 21:03] Porque a gente
[21:03 - 21:04] Não pode perder
[21:04 - 21:04] A informação
[21:04 - 21:06] E eu tenho que processar
[21:06 - 21:07] E eu entendo
[21:07 - 21:08] Que erro acontece
[21:08 - 21:09] O malte cai
[21:09 - 21:10] O crédito acaba
[21:10 - 21:12] O sistema trava
[21:12 - 21:13] Acontece pessoal
[21:13 - 21:14] O imprevisto
[21:14 - 21:15] Acontece
[21:15 - 21:16] Vocês tem que ter
[21:16 - 21:17] Mecanismos
[21:17 - 21:18] Para lidar com isso
[21:18 - 21:18] Então agora
[21:18 - 21:19] Acho que vocês
[21:19 - 21:20] Tem um belo
[21:20 - 21:20] Mecanismo
[21:20 - 21:21] Para trabalhar
[21:21 - 21:22] Bem as suas filas
[21:22 - 21:23] Um abraço
[21:23 - 21:24] Pessoal
[21:24 - 21:25] Até a próxima aula

---

## 📄 Transcrição Integral Contínua

Olá, nessa aula vamos consumir a fila do Rabbit, então até então a gente adicionou bastante item na fila, acho que 25 itens aqui na minha fila e agora eu vou consumir, eu vou buscar esses itens para poder processar ele no meu workflow.
Então olha só, eu vou vir aqui no meu sistema aqui do meu N2N e eu vou digitar Rabbit, vai aparecer aqui, RabbitMQTrigger, esse aqui é o node que vai buscar a informação no Rabbit, então eu vou utilizar o node Rabbit para adicionar o RabbitMQTrigger para consumir, tá bom?
Eu tenho aqui a minha conta configurada, a mesma conta que eu utilizei para poder inserir, a mesma que eu vou utilizar aqui para poder consumir, a minha fila ela se chama Leads, essa fila que a gente criou junto aqui, uma fila chamada Leads
E eu tenho que passar o mesmo argumento, eu passei aquela vez que eu adicionei o item, tá? Então para facilitar a vida de vocês, eu já vou deixar esse workflow aqui para vocês poderem baixar, tá?
Aí não precisa configurar nada, você só importa o workflow, está tudo configuradinho para vocês já, essas opções aqui, tá bom?
Olha só, aqui é importante notar o seguinte, o Rabbit ele salva o seu payload, ele salva o conteúdo da fila como um texto, e eu salvei um JSON lá, eu não salvei um texto
Então aqui no seu Rabbit você tem algumas opções, por exemplo, o parseJSONBody, ele vai rodar um JSON parse nessa string para converter ela para JSON de novo para mim
E tem uma outra opção que é a seguinte, é a OnlyContent
Porque se eu rodar esse cara sem o OnlyContent, ele me devolve o conteúdo que eu inseri mais os cabeçalhos do Rabbit
Caso você queira, você precise dos cabeçalhos do Rabbit, você tira o OnlyContent
Caso você não for utilizar os cabeçalhos do Rabbit, você vem aqui e deixa o OnlyContent ativado
Assim que eu apertar o botão para executar aqui o meu workflow, ele vai remover um item da fila
Como o meu workflow não faz nada ainda, ele vai fazer o que? Ele vai remover o item, ele puxa o item e já remove, tá bom?
Eu posso controlar isso, eu vou mostrar para vocês aqui como é que eu controlo isso
Mas antes disso, olha, deixa eu só colocar aqui um Node-Wait, esse Node-Wait aqui pessoal, eu recomendo que em toda fila que você for fazer, você coloque um Node-Wait
Coloque um Node-Wait, por quê? Porque você vai dar um respiro para o seu workflow, então ele busca um item da fila, ele aguarda um pouquinho e aí ele processa
Você pode pôr um Node-Wait no começo ou no fim, tanto faz, mas eu recomendo que você coloque pelo menos um wait aí de um segundo
Um segundo, né? Que seja, para o seu workflow poder respirar um pouco, porque ele roda muito rápido
A gente vai ver aqui que ele roda muito rápido e roda vários ao mesmo tempo
Então é importante você ter esse respiro, tá?
Então eu vou pôr aqui 30 segundos só para fins didáticos, né? Você não vai pôr 30 segundos no seu workflow para rodar, porque vai demorar muito para executar os seus workflows, né?
Mas só para que vocês possam acompanhar aqui
E olha só, eu vou vir aqui, eu vou colocar de propósito um Maltic e eu vou configurar aqui esse Maltic para ele travar, tá bom?
Então eu vou fazer esse cenário para vocês dessa maneira
Então eu tenho aqui, ó
.tps.barra.barra.m.luizof.dev.username123.100123
Esse Maltic não existe, então ele vai me dizer aqui que não existe
É isso que eu quero mesmo, tá gente?
Eu vou travar aqui o workflow
Então olha só
Aqui no seu Trigger, eu vou receber um item da fila aqui
A gente já viu nas aulas anteriores, né?
Que assim que ele pega esse item da fila, esse item fica de lado
Ninguém mais pega esse item
Enquanto eu não informar o que fazer com esse item
Pode apagar ou põe de volta na fila, né?
Então esse item uma vez pego, ele fica ali parado
O que eu tenho que fazer?
Aqui no meu Habit
E olha como é que é fantástica essa implementação que o N2N fez
Eu tenho uma opção aqui, ó
Que é a seguinte
Remover da fila, quando?
Quando que eu vou remover o item da fila?
O padrão do N2N, pessoal
Caso você não coloque essa opção aqui
O padrão é imediatamente
Ou seja, assim que ele puxou da fila
Ele já manda a mensagem pro Habit
Que é pro Habit remover
Eu não quero esse comportamento
Por quê?
Porque geralmente você vai utilizar o seguinte
Luiz, eu tô pegando um webhook do Hotmart
Eu vou enviar pra um sistema que às vezes ele cai
Se você utilizar aqui imediatamente
Assim que você puxar o cara da fila
E travou o seu Workflow
Esse cara já foi removido da fila
Então não tem mais volta, né?
O que eu tenho aqui a opção?
Quando o Workflow terminar
Só que esse quando o Workflow terminar
Tem uma pegadinha aqui, pessoal
Com erro ou sem erro
Então imagina que eu tenho 5 nodes do meu Workflow
Assim que terminar o Workflow
Se terminou com um erro no terceiro Node
Ou se terminou com sucesso no quinto node
Ele vai remover da fila
Não quero isso também
A melhor opção aqui é
Quando a execução finalizar com sucesso
E olha que interessante
A gente vai ver isso aqui na prática
Então eu recomendo sempre
Que vocês utilizem esse padrão aqui pra sua fila
Então você vai pôr aqui o cabeçalho do argumento
Você vai pôr pra fazer o parse no body
Você vai pôr pra retornar somente aqui
O content
Eu vou remover esse content um pouquinho
Só pra fim didático
Pra te mostrar alguma coisa aqui
Mas geralmente a gente pede pra ele devolver
Só o content pra gente mesmo, né?
Eu vou esperar aqui 30 segundos
E vai gerar um erro aqui no meu Maltic
Tá bom?
Então vamos lá
Eu vou apertar aqui pra executar
O que vai acontecer?
Ele rodou o node
Ele vai rodar aqui
Olha só
Aqui no meu Rabbit
Eu tenho 25 itens prontos na fila
O meu workflow acabou de puxar um
Tá?
Ele vai falar que eu tenho 24 itens prontos na fila
E eu tenho um
Pendente de conhecimento
Pendente de resposta
A gente já viu na aula anterior
Que eu dou um ok ou dou um não ok
Um erro ou um sucesso pra ele
Então ele fala assim
Olha, eu tenho um item aqui
Que eu não sei o que aconteceu com ele
Eu entreguei ele pra um consumidor ali
Pro seu workflow, tá?
Olha lá
E aí o que vai acontecer, pessoal?
Gerou o erro
Né?
Então ele puxou o item
O item ficou lá
Como pendente na minha fila
Tá?
Eu configurei a minha fila
Pra que
Só apagar o item
Quando
Terminar com sucesso
Mas o meu workflow não terminou com sucesso
O Maltic deu um erro
Olha lá
Ele voltou pra fila
Não perdi esse item
Se eu venho aqui agora
E rodo de novo
Ele vai buscar de novo
O mesmo item
Né?
Vai de novo buscar
Esse mesmo cara
Vai voltar a ter 24 itens
Vai voltar a ter um item
Em processamento
Aqui, né?
E assim que esse workflow
Travar de novo
Esse item aqui
Ele volta
Tá bom?
Deixa ele terminar aqui
De processar
Pra mostrar pra vocês uma coisa
Então vai
Demorar ali
Os 30 segundos
Que eu coloquei de propósito
Pra dar tempo
Que eu explicar pra vocês
Mas pode ver
Ele tá aqui
Ele tá de lado
Gerou o erro
Ele volta de novo
Pra fila
Assim que
Ele atualiza aqui
De 5 em 5 segundos
Então voltou pra fila
Por isso que eu falo pra vocês
Você não perde informação
Se der tudo certo
Sua fila vai embora
Sua fila roda
Que é uma maravilha
Se der errado
Ele volta
Você não perde informação
Então olha só
Então aqui tá
O item
Que ele
Que ele colocou pra mim aqui
E olha que legal isso daqui
Pessoal
Um item importante
Pra vocês observarem
Quando eu colocar
Eu vou diminuir um pouquinho
Aqui o tempo
Eu vou pôr agora aqui
15 segundos
Quando eu vier aqui
E colocar esse workflow
Em produção
Eu vou ativar o trigger
Tá?
Então ó
Quando eu colocar em produção
Ele não vai deixar
Pôr em produção
Em produção
Por causa do Maltic
Deixa eu recarregar aqui
Assim que o workflow
Tiver em produção
Ele vai vir aqui
Você vai ver
Que ele vai ficar rodando
Olha lá
Ele vai rodar
Todos os itens da fila
Pode ver que estão todos aqui
Se você vir aqui
Ele vai acabar
Rapidinho
Esses caras aqui
Olha lá
Ele colocou os 25
Pra rodar
Você corre um grande risco
De travar o seu NTN
Se você instalou o seu NTN
Pela Promovo Web
O seu NTN já está em fila também
Uma fila interna
Do NTN
Então beleza
Tá?
Mas pode ver
Que ele vai estar sempre rodando
Ele nunca vai parar de rodar
Enquanto tiver item na fila
E vai ter item na fila
Porque ele está dando um erro
Então ele pega e volta
Pega e devolve
Pega e devolve
Então sempre tem item na fila
Né?
A hora que você vier aqui
Parar
Estopar o seu workflow
Aí sim
Esses caras vão
Voltando aos poucos
Pra fila
Tá?
Então
Luiz
Isso aí seria mil
Ele vai rodar os mil?
Se você deixar assim
Vai?
Tá?
Esse
Tem que ficar atento
Muito atento com isso
Tá gente?
Muito atento
Pode ver que aos pouquinhos
Ele vai terminando aqui
Os processamentos aqui
Que ele espera ali
Os 15 segundos
Né?
Os 30 segundos
Não sei
Ele vai esperando
Aqui já caiu na fila
Do próprio NTN
Tá?
Mas olha só
Tem como resolver isso
Olha lá
Os 25 voltaram pra fila
Ele pegou os 25
Deu erro nos 25
Os 25 voltaram pra fila
Mas lembrando de novo
Né?
A implementação do NTN
É fantástica
Aqui nas opções
Você tem aqui ó
Mensagens paralelas
Ele até fala
Se você colocar menos 1
Ele vai pegar tudo
E aí você corre o risco de travar
Mas não
Eu quero pegar de 3 em 3
Então eu venho aqui
Eu digito 3
Tá?
Deixa eu ver aqui
Se terminou já
O processamento da fila
Pra não
Olha lá
Tá rodando alguns ainda
Pode ver que já foi acabando
Né?
Então tem alguns
Que já estão processando ainda
Acontece
Na hora que eu
Que eu apertar aqui
Pra poder ativar
Ele vai colocar
Ao mesmo tempo
3 workflows
Pra rodar
Então ele vai buscar
3 itens
Da minha fila
Só que não é cron
Tá gente?
Que é um stream
Então ele vai buscar
3
Terminou 1
No mesmo segundo
Ele já vai lá
E busca outro
Então ele nunca vai ter
Menos de 3 rodando
Tá?
Ele só vai ter
Menos de 3 rodando
Ou parar de rodar
A hora que zerar a fila
Então
Ah Luiz
Eu inseri
10 mil itens
Eu vou rodar
De 3 em 3
Vai ficar o dia
Todo rodando
E aí você vai calcular
Esse limite paralelo
Aqui
De acordo com os recursos
Da sua máquina
Né?
Se você tem uma máquina
Com 1 giga de memória
Não dá pra colocar muito
Pra rodar gente
Ah Luiz
Eu tenho uma máquina
Boa aqui
Uma máquina
Um pouco mais potente
Beleza daí
Pode eu colocar
10 pra rodar
15 pra rodar
Ao mesmo tempo
É bom que você
Dá uma vazão
Pra sua fila
Mais rápido
Né?
Então aqui ó
Terminou de rodar
Todos os meus itens
Agora eu vim aqui
Eu marquei 3
Então olha só
A hora que eu ativar
Aqui o meu workflow
Ele vai colocar
Pra rodar pra mim
Sempre 3
Ao mesmo tempo
Então ele vai lá
Ele busca 3
Dá erro nos 3
Ele devolve esses 3
Pega os próximos 3
Dá erro
Mas nunca vai ter mais
Do que 3 rodando
Ao mesmo tempo
Então aqui você controla
O paralelismo
Da sua fila
Tá?
Então
Luiz
Eu tenho 10 mil itens
Eu vou mandar um por vez?
Não
Você pode
Você vai sempre processar um por vez
Tá?
Mas você pode rodar em paralelo
Olha que maravilhoso
Isso daqui
Né?
Esse processamento em paralelo
Tá?
Da fila do
Do NTN
Então pessoal
Assim você controla
Essa vazão
O Node Wait
Aqui dentro
Ele vai ser o cara
Que vai dizer pra você
Quanto tempo
Tem que durar
Esse workflow aí
Então ele pega um cara
Ele demora pelo menos
Ali uns 10 segundos
No wait
Além do tempo normal
De processamento
Né?
E aí ele vai lá
E pega o próximo
Então você não sobrecarrega
O seu habit
E você não sobrecarrega
O seu NTN
No mesmo servidor
Tá bom?
Aqui no seu habit
Você vai ver
Que hora ele fala
Que tem 22
A hora ele fala
Que tem 25
Daqui a pouco
Tem 22 de novo
Por quê?
Porque eu tô pegando
Esse link
Estou pegando e devolvendo
Né?
Essa aqui ó
Rede livre daqui
Né?
Olha lá
Então é muito legal
Essa questão
Do NTN
De funcionamento
Né?
Aqui ó
Eu vou rodar
O meu workflow de novo
Só pra fazer um teste
Então aqui ele vai
Informar que eu puxei
Mais um
E dentro da fila
Né?
Mas até agora
Como o meu
Malt
Que tá travando
Eu não tô perdendo
A minha fila
Né?
Isso é o mais importante
Né?
Aí você vem aqui
Né?
Então beleza
De novo
Travou
Só que olha só
Eu removi aqui
Aquela opção
Do Only Body
Only Content
Porque o Only Content
Ele só me dá
O conteúdo
Eu removi
Pra poder mostrar
Pra vocês
Um item interessante
Se eu for observar
Aqui os cabeçalhos
Do Habit
Olha aqui ó
Ele tem aqui ó
X Delivery Cont
Ele tá me informando
Que esse item
Ele é uma
Reentrega
Ou seja
Eu já busquei
Esse item uma vez
Já é mais de uma vez
Que eu busquei
Esse item
E esse cara
Especificamente
É a segunda vez
Que ele me entrega
Então pessoal
Vou dar um exemplo
Pra vocês
Tá?
Um exemplo simples mesmo
Deu aí final de ano
Um feriado
Travou na sexta-feira
O seu sistema
O Only Trainer
Vai ficar ali ó
Rodando
Rodando
Rodando
Sexto
Sábado
Sábado
Sábado
Domingo
Segundo
Que você vai ver
Vai tá aqui ó
É a
Quinquagésima vez
Que eu entrego
Esse cara pra você
Mas você não perdeu
Esse item
Então olha só
Quantas vezes
Você tem chance
Disso
De você não perder
Informação
Então aqui ele tá mostrando
Pra você
Olha Luiz
Eu sei que
Problemas acontecem
Tá?
Essa aqui é a segunda vez
Já que eu busco
Esse cara
No sistema
Tá?
Deixa eu desabilitar
Aqui o
Workflow
Pra ele parar
De rodar aqui
Então é legal
Que quando você não usa
Aquela opção
Only Content
Você tem esse
Benefício
Vamos dizer assim
Então eu venho aqui
E coloco
Only Content de novo
Só pra acontecer o que?
Pra poder
Ele
Ele me
Não
Aí não vem mais
Pra mim
Essa informação
Essa meta informação
Só vai vir mesmo
A informação
Do
Dos
Os dados
Que eu inseri
Só os dados
Que eu inseri
Lá
No Node
Tá bom?
Tranquilo aqui
Pessoal
Então olha só
Eu vou fazer o que agora?
Eu vou remover
O NodeMount
Eu não vou arrumar
Aqui
Não vou pôr credencial
Mas vamos supor
Que eu fui lá
E corrigi o problema
O meu Malte caiu
Ou
O meu crédito acabou
Em algum sistema
Estourei lá
Minha cota
Enfim
Aconteceu um problema
Eu remo
Eu corrigi o problema
Ou seja
Agora o meu Workflow
Vai ter um final
Então eu tirei
Ali
Vou pôr um 7
Então não vai ter
Mais nenhum erro
Acontecendo aqui
Tá certo?
A hora que eu vier aqui
E rodar
Olha lá
Eu tô com 25 itens lá
Dessa vez
Ele vai buscar o item
Ele vai processar
O item
Com sucesso
Lembra da opçãozinha ali
Terminou com sucesso?
Terminou
Né?
Quando terminar com sucesso
Esse cara
Não volta mais pra fila
Ele vai responder
Pro
Habit
Um ACK
Vai dizer assim
Olha
Ok
Processei esse cara
Com sucesso
Ele vai sair daqui
E agora eu tenho
24 itens na fila
Ele realmente
Processou com sucesso
A minha
O item ali
Ele foi lá
E removeu o cara da fila
Então se eu vier agora aqui
E ativar o meu Workflow
E olhar aqui
Ele puxou 3
Olha lá
Ele vai puxar 3
Opa
Tô com 24
Vai pra 21
E aí ele vai
Terminar de processar
Esses 3
Ele já vai buscar
Outro
Né?
Então assim
Lembrando que esse paralelo
Pessoal
Cada um ali é independente
Então vamos supor que um
Demora um pouquinho mais
Pra rodar
Assim que ele terminar
Ele vai buscar outro
Não quer dizer que ele vai
Buscar os 3 ao mesmo tempo
Quer dizer que ele vai estar
Sempre executando 3
Olha lá
Tô com 18 agora
Rodou com sucesso
Rodou mais com sucesso
Aqui
Rodou 6
Então já removeu mais itens
E aí você vai dando vazão
Pra sua fila
Então resolveu o seu problema
Agora sua fila anda de novo
Sua informação tá quietinha ali
Salva ali
Terminou de rodar
Beleza
Ele vai rodando
Até ele zerar aqui
A sua fila
Aqui no
Lembrando sempre então
De configurar
No node do Rabbit Trigger
O quanto que você quer
Rodar de paralelo
Sempre marcar a opção de
Parte body
Se você quiser né
E for útil pra você
Você deixa lá os cabeçalhos
Se não
Você marca aqui o only content
E importantíssimo
Sempre colocar esse daqui
Tá
Só vai remover o cara da fila
Se o seu workflow
Funcionar
Sem travamentos
Tá bom
Então aí ele vai
Ter sucesso aqui
No seu
No seu item né
Outro ponto importante pessoal
Eu vou desabilitar aqui
Só pra
Pra exemplificar
Ah tô com
Tô com três itens né
Ele vai rodar aqui
Esses três últimos
Vai sobrar
Acho que só
Só três
Luiz
E se der um problema
Vamos supor
Não gerou um erro
No meu workflow
Mas eu fiz aqui um cálculo
Eu pesquisei de uma API
O retorno da API
Me deu uma informação
Que não era esperada
Mas não gerou erro
Como que eu faço
Pra não remover
Esse cara da fila
O N2N pessoal
Ele tem aqui né
Então você pode fazer aí
As suas verificações
Usar um IF
Por exemplo
Usar um switch
Enfim
Mas o N2N
Ele tem aqui
Um
Um
Um node
Chamado
Stopping and Error
Né
Ele vai fazer o que
Ele vai
Ele vai
Informar
Ele vai parar
O seu workflow
Né
Ó
Usei esse
Erro
Para não
Remover
Da fila
Então
Vai acontecer
Um funcionamento
Normal
Do seu workflow
Mas
Você verificou
Uma informação
Ou você chamou
Uma API
E a API
Não te deu
Um retorno
Para você
Que não era
O que você esperava
Não gerou
Uma exceção
Você vai fazer
Sua verificação
E você
De propósito
Vai
É
Ó
Estou com
Oito itens aqui
Não
Você de propósito
Você vai
Remover
Você vai
Gerar um erro
Para não remover
Esse cara da fila
Tá
Então
Mesmo
Numa execução
De sucesso
Você pode
Gerar um erro
Para que ele
Não saia
Da fila
Fica aí
A seu critério
As vezes
Você chama
Uma API
Para validar
Por exemplo
A API
Fala assim
Acabou
O seu crédito
Mas ela não retorna
Um erro
Mas ela retornou
Para você
A informação
Que acabou
O seu crédito
Você pode
Fazer um
IF
Olha
Se o retorno
Da API
Foi
Acabou
Crédito
Gera
Exceção
Por quê?
Porque em algum momento
Eu vou recarregar
Esse crédito
E aí
Minha fila
Volta
A rodar de novo
Tá
Então
Fica atento
Com isso
Esse node
É bem útil
Nessa situação
De você poder
Utilizar a fila
Você vai
De propósito
Gerar um erro
E sempre
Tenha em mente
Vai processar
Informação
Seja o que está
Vindo de um
Webhook
Você vai inserir
No Habit
A informação
Do Webhook
Ou seja
De alguma outra
Integração
Que você tenha
Comece a utilizar
A fila
Agora
Vai ali
E cria fila
Para tudo
Não tem problema
O Habit
Ele é bem robusto
Ele vai fazer
Um bom uso
Da sua máquina
Para poder gerenciar
A sua fila
O principal
Pessoal
É você não perder
A informação
A partir de hoje
Tenho certeza
Que isso aqui
Acrescentou
Uma camada
Muito grande
De segurança
E de padronização
Nas suas filas
No seu processamento
Dos seus workflows
Para que você
Comece a utilizar
O Win-to-Win
Do modo mais profissional
O profissional
Que eu digo para vocês
Eu sempre comento
Nas aulas
Vocês serão cobrados
Como programadores
Isso aqui
É o beabá
Da programação
Programação
Você tem lá
Editor de texto
Você vai fazer
Uma linha de código
Fila
Por que?
Porque a gente
Não pode perder
A informação
E eu tenho que processar
E eu entendo
Que erro acontece
O malte cai
O crédito acaba
O sistema trava
Acontece pessoal
O imprevisto
Acontece
Vocês tem que ter
Mecanismos
Para lidar com isso
Então agora
Acho que vocês
Tem um belo
Mecanismo
Para trabalhar
Bem as suas filas
Um abraço
Pessoal
Até a próxima aula
