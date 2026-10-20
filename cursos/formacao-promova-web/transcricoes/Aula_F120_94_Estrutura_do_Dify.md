---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F120"
message_id: 122
tamanho_mb: 269.36
atualizado: 2026-10-19
---

# #F120 94. Estrutura do Dify

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `269.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, e aqui eu quero falar com vocês sobre a estrutura do DeFi, até porque vocês entendam a complexidade dele.
[00:07 - 00:16] Não é um bicho de sete cabeças, não é um negócio extremamente difícil, mas tem que conhecer ele, tem que entender ele antes de colocar a mão na massa e se instalar.
[00:16 - 00:22] Isso aqui, pessoal, só para reforçar um pouco com vocês, é uma coisa recorrente na comunidade.
[00:22 - 00:25] Você fala, Luiz, me dá o stack, Luiz, me dá o stack.
[00:25 - 00:33] Pessoal, eu parto do princípio que eu tenho que primeiro explicar para vocês como o carro funciona, antes de pedir para vocês dirigirem um carro.
[00:33 - 00:39] Quem aqui já fez a transição do carro manual para o carro automático, vai entender que não é tão simples assim.
[00:40 - 00:43] Você demora para acostumar, demora para acostumar mesmo assim, sabe?
[00:43 - 00:45] Então, aqui eu imagino a mesma coisa.
[00:46 - 00:53] Antes de eu dar para vocês um stack, ainda mais de um DeFi, porque eu não posso colocar todas as ferramentas na mesma caixa.
[00:54 - 00:56] Eu não posso considerar que é tudo igual.
[00:57 - 01:01] Ah, eu instalei já um Evolution, eu vou instalar um NHN, eu vou instalar um DeFi.
[01:01 - 01:03] Pessoal, são diferentes.
[01:04 - 01:12] Arquitetura diferente, componentes diferentes, por isso que é importante a gente conhecer um pouco mais sobre ela antes de ir lá e colocar a mão na massa.
[01:12 - 01:13] É fácil instalar?
[01:13 - 01:15] Eu tenho certeza, pessoal, que é fácil instalar.
[01:15 - 01:20] Mas isso aqui é um pré-requisito, ter esse conhecimento antes de ir lá e instalar.
[01:21 - 01:24] O DeFi, pessoal, ele é composto por três serviços.
[01:24 - 01:26] A aplicação DeFi.
[01:26 - 01:31] Então, eu vou ter a web, que é onde eu acesso a interface gráfica dele.
[01:31 - 01:32] Eu vou ter a API.
[01:33 - 01:36] Essa API, pessoal, ela fornece a API externa.
[01:37 - 01:39] Por exemplo, que a Evolution vai utilizar.
[01:39 - 01:46] Mas o DeFi, ele também oferece, essa mesma API também oferece para a própria aplicação web aqui.
[01:47 - 01:55] Então, eu estou com a minha interface acessando a API o tempo inteiro e eu estou com as integrações acessando a API o tempo inteiro.
[01:55 - 01:59] Então, é importante a gente saber disso daí.
[01:59 - 02:01] E eu vou ter esse Worker aqui.
[02:01 - 02:04] Esse Worker que processa trabalhos no segundo plano.
[02:05 - 02:15] Por exemplo, quando você importar um arquivo lá para a base de conhecimento, é através desse Worker aqui que vai acontecer ali a magia dele processar todo aquele arquivo ali em segundo plano.
[02:16 - 02:21] Você acompanha até uma barrinha de progresso assim que, olha, está realmente sendo importado aqui o meu arquivo.
[02:21 - 02:24] Então, composto por três partes, tá gente?
[02:24 - 02:24] Três partes.
[02:25 - 02:27] Web, API e Worker.
[02:27 - 02:31] A web é praticamente a mesma estrutura da Neytian.
[02:31 - 02:40] Esse web, ele só vai valer para vocês enquanto vocês estão editando ele, editando seus fluxos,
[02:40 - 02:46] ou quando vocês colocarem ele em produção para que uma pessoa possa acessar o chat através da interface web.
[02:47 - 02:52] O API, ele literalmente, pessoal, ele literalmente só vai servir a API.
[02:52 - 02:59] Então, quando vocês estão usando a Evolution, a Evolution está o tempo todo comunicando com esse serviço API aí.
[03:00 - 03:02] Que também pode ser escalável, tá?
[03:03 - 03:08] O web não pode ser escalável, o Worker não pode ser escalável, mas a API pode ser escalável dele, tá bom?
[03:09 - 03:13] E o Worker, por fim das contas, ele não tem uma cara, ele não tem uma interface.
[03:14 - 03:17] Literalmente, ele pega o que o DeFi colocou na fila e fala, lá é processo.
[03:17 - 03:18] Tá bom?
[03:18 - 03:23] Então, é muito importante essa noção que ele tem esses três serviços e o papel de cada um desses serviços aí.
[03:24 - 03:29] Só que o DeFi, pessoal, ele precisa de um banco de dados para ele armazenar as informações dele.
[03:29 - 03:36] E aqui é importante, pessoal, que ele, além de um banco de dados, ele também precisa de um Vector Store.
[03:37 - 03:41] Então, não imaginem que esses dois caras fazem a mesma coisa, tá?
[03:41 - 03:52] Nesse banco, que a gente vai usar um Postgre, nesse banco aqui, ele vai armazenar os usuários do sistema, as configurações do sistema, os seus workflows.
[03:53 - 03:59] Quando uma pessoa executar um workflow, é nesse banco que ele vai salvar lá o log, os históricos.
[04:00 - 04:02] Então, pessoal, ele é um banco normal, tá?
[04:02 - 04:05] É um banco normal para você poder rodar.
[04:06 - 04:16] Porém, quando você for subir uma base de conhecimento, ele vai armazenar essa base de conhecimento num Vector Store, que é um outro banco de dados.
[04:17 - 04:24] O DeFi possui suporte para cinco, mas desses cinco, tem quatro que são os mais importantes.
[04:25 - 04:31] O EVH, PG Vector, o Kidrant, Quadrant, cada um fala esse nome de um jeito.
[04:32 - 04:32] E o Pinecone.
[04:33 - 04:37] O Pinecone já é um conhecidinho aí, da galera que fez lá o curso de Flowise, né?
[04:37 - 04:40] O Flowise, a gente fez o curso de Flowise com o Pinecone.
[04:40 - 04:43] Ele não é Open Source, ele é um serviço SaaS.
[04:45 - 04:49] Esse quadrante, ele também, você vai achar ele aqui.
[04:49 - 04:51] Ele também tem um serviço SaaS.
[04:52 - 04:56] Então, você pode vir aqui e utilizar ele como um SaaS.
[04:56 - 05:00] Então, você não precisaria, por exemplo, hospedar esse banco.
[05:01 - 05:05] Lembrar, pessoal, que o que vai ficar salvo aqui é o seu conhecimento.
[05:05 - 05:06] Então, olha só.
[05:06 - 05:09] Aqui são informações do DeFi.
[05:09 - 05:13] Nesse Postgre, informações do DeFi, os fluxos, tudo.
[05:13 - 05:15] Só interessa para o DeFi isso daqui.
[05:16 - 05:18] Aqui nesse cara, é o seu Vector Store.
[05:18 - 05:20] É a sua base de conhecimento.
[05:20 - 05:25] Todo arquivinho que você subir para treinar o modelo, vai ficar salvo nesse banco aí.
[05:26 - 05:30] Esse banco, pessoal, ele também pode ser compartilhado.
[05:31 - 05:34] Então, eu sei que vocês gostam de ficar mexendo com ferramenta.
[05:35 - 05:40] Por exemplo, nesse mesmo banco, eu posso colocar um NHN para poder consultar ele.
[05:40 - 05:44] Então, eu posso usar o DeFi para treinar o modelo.
[05:44 - 05:46] Eu posso montar um montão de fluxo ali.
[05:46 - 05:49] Eu vou gastar um dinheiro para vetorizar essas informações.
[05:50 - 05:52] Eu vou consumir tokens, tudo isso daí.
[05:52 - 05:58] Porém, eu posso pegar um Workflow Online Chain, me conectar nesse mesmo Vector Store e fazer o meu Langchain lá.
[05:59 - 06:07] Então, eu consigo, esse componente, ele é um coringa ali, que ele pode ser acessado por ferramentas diferentes.
[06:07 - 06:09] A mesma base de conhecimento.
[06:09 - 06:17] Isso aqui é importantíssimo que você leve em consideração na hora que você for escolher qual Vector Store que você quer utilizar.
[06:18 - 06:28] Então, por exemplo, se você for usar o EV8, eu não tenho para o EV8 um Node para o NHN.
[06:28 - 06:29] Ainda não tenho.
[06:29 - 06:32] Pode ser que no futuro venha a ter.
[06:32 - 06:35] Com certeza vai ter, porque é um projeto que cresce cada vez mais.
[06:35 - 06:38] Então, ele também tem uma opção SaaS.
[06:39 - 06:41] Eu também poderia utilizar a versão SaaS dele.
[06:41 - 06:46] Você vem aqui, paga, usa e conecta ele no seu DeFi.
[06:47 - 06:49] O quadrante, o quadrante aqui, é a mesma coisa.
[06:50 - 06:53] Você vem aqui, paga ele, usa ele e beleza.
[06:54 - 06:57] Esse cara aqui, eu já tenho um Node para ele para o NHN.
[06:57 - 07:00] Então, esse cara aqui já compensa um pouco mais,
[07:00 - 07:06] porque eu vou poder, futuramente, utilizar qualquer outro sistema de IA.
[07:06 - 07:10] Ele vai poder usar esses mesmos dados desse banco aqui.
[07:10 - 07:14] Isso aqui, pessoal, esse Vector Store, ele não é uma informação do DeFi.
[07:15 - 07:18] Ele é uma informação genérica do LengChain.
[07:18 - 07:19] Ele é um vetor.
[07:19 - 07:21] Vetor não tem marca, vamos dizer assim.
[07:22 - 07:24] Independente se for o DeFi que criou o vetor,
[07:24 - 07:28] ou se for o FlowEyes que criou o vetor, ele é um vetor do mesmo jeito.
[07:29 - 07:31] Então, esse cara aqui, ele é um coringa.
[07:32 - 07:34] Ele é legal nesse sentido, porque eu consigo, de novo, compartilhar.
[07:35 - 07:38] Então, quando vocês forem projetar, vocês vão ter que fazer esse trabalho.
[07:39 - 07:41] Aqui no curso, eu vou usar o PG Vector,
[07:42 - 07:45] porque ele é o que demonstrou menos manutenção.
[07:46 - 07:48] Praticamente, não tem manutenção.
[07:49 - 07:51] E ele mostrou também o mais rápido.
[07:51 - 07:55] Pessoal, quem depois tiver tempo, tiver com bastante tempo disponível,
[07:55 - 07:56] faz o teste para vocês verem.
[07:57 - 07:59] Importa no EV8, importa usando o quadrant,
[07:59 - 08:04] aqui um quadrante, uma base de conhecimento e testa um bot.
[08:04 - 08:06] Depois, importa usando o PG Vector.
[08:06 - 08:08] É brutal a diferença de velocidade de um para o outro.
[08:09 - 08:13] Só que o PG Vector, no nosso curso, eu vou usar ele local.
[08:13 - 08:16] Eu não vou usar ele como um serviço.
[08:16 - 08:19] Quem oferece o PG Vector como um serviço?
[08:19 - 08:20] O Supabase.
[08:21 - 08:23] Só que daí, de novo, né, gente?
[08:23 - 08:25] Já começa a ficar mais complexa a brincadeira, tá?
[08:26 - 08:32] Então, para facilitar para vocês, eu vou dar os stacks para vocês do EV8, do quadrant e do PG Vector.
[08:32 - 08:34] E no curso, eu vou usar o PG Vector.
[08:34 - 08:39] Mas vocês, fiquem à vontade aí, para usar o EV8 ou para usar o quadrante.
[08:39 - 08:43] Vocês vão ter que tomar a decisão, porque o projeto é seu, tá?
[08:43 - 08:46] O meu objetivo, pessoal, é ajudar vocês, é guiar vocês.
[08:46 - 08:50] Tem a comunidade, tem o fórum, tem o bate-papo, para você poder ir lá e perguntar.
[08:51 - 08:54] E não só aqui a PromovWeb, mas a própria comunidade como um todo,
[08:54 - 08:57] tenho certeza que vai ajudar você a fazer a melhor escolha.
[08:57 - 08:59] Então, não tem uma receitinha, tá, gente?
[08:59 - 09:04] Eu vou usar o PG Vector, por ele ser mais fácil de gerenciar.
[09:04 - 09:06] É uma dor de cabeça mesmo que eu vou ter, tá?
[09:06 - 09:07] E ele é mais rápido.
[09:07 - 09:09] Então, ele compensa mais do que os outros.
[09:09 - 09:11] Mas é você que vai fazer essa escolha.
[09:12 - 09:15] Lembrando que, no caso do EV8 e do quadrante,
[09:15 - 09:18] você pode optar por não usar eles self-hosted,
[09:18 - 09:21] porque eles têm a versão self-hosted gratuita,
[09:21 - 09:23] e você pode optar por usar o SaaS deles.
[09:24 - 09:24] Tá?
[09:24 - 09:28] Então, vai do bolso do cliente, vai da sua estratégia.
[09:28 - 09:30] Luiz, quero usar o DeFi, cara, mas esse cara aqui, ó,
[09:30 - 09:32] não quero ter dor de cabeça de lidar com isso daqui.
[09:33 - 09:34] Então, pega um SaaS.
[09:34 - 09:38] No caso do PG Vector, tem a opção self-hosted,
[09:38 - 09:40] que a gente vai utilizar, e tem o Supabase,
[09:40 - 09:41] que oferece ele.
[09:41 - 09:46] E o Pinecone não tem self-hosted, não é open source.
[09:46 - 09:48] É um serviço maravilhoso também.
[09:48 - 09:49] Muito conhecido.
[09:49 - 09:51] Foi um dos primeiros bancos que surgiu aí.
[09:52 - 09:53] Extremamente recomendado.
[09:53 - 09:55] Só que ele é um pouco mais caro que os outros.
[09:55 - 09:57] Então, pessoal, o importante é que é entender.
[09:58 - 10:00] É um ponto importante e vocês têm opções.
[10:01 - 10:02] É muito bom ter opção.
[10:02 - 10:07] Cada um de vocês está assistindo, que eu tenho certeza que vocês vão se identificar com um banco diferente.
[10:08 - 10:09] Vocês vão ter necessidades diferentes.
[10:10 - 10:12] Entenda que é legal o DeFi ser assim.
[10:12 - 10:12] Não é um...
[10:13 - 10:14] Não está dificultando nada.
[10:15 - 10:17] Ele está deixando flexível para que vocês possam ter opção.
[10:18 - 10:21] Então, só para fixar no curso, vamos usar o PG Vector.
[10:23 - 10:26] Importante, pessoal, no caso do PG Vector, não tem interface.
[10:27 - 10:28] Não tem uma interface para acompanhar ele.
[10:29 - 10:33] O próprio DeFi faz todo o trabalho para mim de gerenciar esse banco,
[10:33 - 10:35] de criar as tabelas, de criar os campos, de fazer tudo.
[10:35 - 10:37] Eu não preciso me preocupar com nada.
[10:37 - 10:40] Então, de novo, quanto menos trabalho tiver, melhor.
[10:41 - 10:42] Lembrando que, nesse caso, é melhor ainda,
[10:42 - 10:44] porque a própria aplicação vai gerenciar ele para mim.
[10:45 - 10:48] Então, é um ponto positivo.
[10:49 - 10:51] O DeFi, pessoal, ele também vai ter um sistema de cache.
[10:52 - 10:54] Então, eu coloquei como cache aqui, tá?
[10:54 - 10:56] Mas ele vai ter um cache no Redis.
[10:56 - 11:00] E o mesmo Redis, além de fazer cache,
[11:00 - 11:02] eu já expliquei para vocês na Evolution o que é cache.
[11:03 - 11:03] Então, vamos lá.
[11:04 - 11:07] O DeFi, você fez uma pergunta.
[11:07 - 11:09] Quanto custa para o Movo Web?
[11:09 - 11:11] O DeFi vai lá e responde.
[11:11 - 11:12] Quanto custa para o Movo Web?
[11:12 - 11:15] Então, isso aí, pessoal, nessa de fazer isso aí, já foi para o cache.
[11:16 - 11:19] Porque ele vai chamar o VectorStore, ele vai chamar Embedding,
[11:19 - 11:20] ele faz um monte de coisa.
[11:21 - 11:23] Aí vem uma segunda pessoa e faz a mesma pergunta.
[11:24 - 11:25] Quanto custa para o Movo Web?
[11:25 - 11:30] Com o cache, esse cache aqui, a ideia dele é reduzir esse consumo.
[11:31 - 11:32] Então, esse cache, eu falo assim,
[11:32 - 11:35] opa, eu já respondi isso aqui, eu já tenho guardadinho aqui a resposta.
[11:35 - 11:37] Ele já responde para mim aquilo ali pronto.
[11:39 - 11:42] Então, pelo menos, aquelas perguntas que são muito repetitivas,
[11:43 - 11:46] em algum momento, o DeFi vai colocá-las em cache para vocês.
[11:47 - 11:48] Automaticamente.
[11:48 - 11:51] Além disso, outros conceitos, como, por exemplo,
[11:51 - 11:52] memória interna de modelo,
[11:53 - 11:55] memória interna ali de workflow,
[11:55 - 11:58] tudo isso também vai vir para esse cache aqui.
[11:59 - 12:01] Só que o DeFi, ele tem o Worker, né?
[12:01 - 12:04] Esse Worker aqui, ele vai fazer o quê?
[12:04 - 12:05] É um trabalho de fila.
[12:05 - 12:09] E a fila que o DeFi faz é em cima do Salary.
[12:10 - 12:14] Esse Salary é como se fosse um mecanismo de Jobs,
[12:14 - 12:15] de trabalho em segundo plano.
[12:15 - 12:18] Então, ele funciona em cima do Redis,
[12:18 - 12:21] mas ele não é um cache, ele é uma fila.
[12:21 - 12:22] Quem usa isso aí, pessoal?
[12:22 - 12:23] O NHN.
[12:23 - 12:25] O NHN usa um que se chama Bull,
[12:25 - 12:28] que faz uma fila em cima do Redis também.
[12:29 - 12:30] Pelo Redis é muito rápido,
[12:31 - 12:33] pelo Redis aguentar uma pancada de conexão,
[12:33 - 12:35] o pessoal adora fazer fila no Redis.
[12:35 - 12:38] Então, pessoal, o mesmo Redis que eu posso usar
[12:38 - 12:39] para fazer cache,
[12:39 - 12:42] eu posso usar para fazer fila, tá bom?
[12:42 - 12:45] Mas entenda que são dois conceitos diferentes.
[12:45 - 12:46] Aqui nessa nação,
[12:46 - 12:48] tem um ponto ali que eu vou alertar a vocês,
[12:48 - 12:50] que eles não podem rodar no mesmo banco,
[12:51 - 12:52] eles têm que rodar em bancos diferentes,
[12:52 - 12:54] mas eu posso usar o mesmo Redis
[12:54 - 12:55] para armazenar isso daqui.
[12:55 - 12:57] Então, uma coisa é o cache,
[12:57 - 12:58] outra coisa é a fila.
[12:58 - 13:00] Eles usam o mesmo sistema,
[13:00 - 13:04] mas são duas operações totalmente diferentes, tá?
[13:05 - 13:07] E por fim, pessoal, eu vou ter o Storage.
[13:08 - 13:10] O Storage do DeFi,
[13:10 - 13:13] ele não é tão problemático pelo seguinte,
[13:13 - 13:16] ele só vai armazenar os arquivos que eu subi.
[13:17 - 13:19] Então, não é uma Evolution
[13:19 - 13:21] que eu vou ficar o dia inteiro recebendo imagem,
[13:21 - 13:22] o dia inteiro recebendo áudio,
[13:23 - 13:25] o dia inteiro grupo enviando vídeo.
[13:25 - 13:26] Não é assim,
[13:26 - 13:28] não é um negócio que só vai estufar,
[13:28 - 13:29] só vai crescer.
[13:30 - 13:32] É só para quando eu for alimentar a base de conhecimento,
[13:32 - 13:33] eu vou subir um PDF lá,
[13:33 - 13:34] eu vou subir um TXT.
[13:34 - 13:36] Então, vamos dizer, pessoal,
[13:36 - 13:37] que é um uso bem simples,
[13:37 - 13:39] mas bem simples mesmo,
[13:40 - 13:43] aqui do Minio ou de qualquer outro Storage
[13:43 - 13:44] que vocês forem utilizar,
[13:44 - 13:45] um Backblaze,
[13:45 - 13:46] o Amazon S3,
[13:47 - 13:48] o Digital Ocean Space.
[13:48 - 13:49] Nesse caso aqui,
[13:49 - 13:51] o Minio dá conta tranquilo
[13:51 - 13:53] desse trabalho para vocês aí,
[13:53 - 13:56] até porque esse arquivo,
[13:57 - 14:01] ele só vai ser usado durante o processo de embedding dele.
[14:01 - 14:03] Depois que já fez esse embedding,
[14:03 - 14:05] você poderia até pagar esse arquivo,
[14:05 - 14:08] você poderia até criar uma opção lá no seu Minio
[14:08 - 14:11] de expirar o arquivo depois de 30 dias
[14:11 - 14:12] para não armazenar esses arquivos em cache.
[14:13 - 14:15] Então, ele faz um uso mais inteligente
[14:15 - 14:17] do VectorStore,
[14:17 - 14:19] não é aquele Store contínuo,
[14:19 - 14:20] crescente,
[14:20 - 14:21] que só vai aumentando,
[14:21 - 14:22] é um uso bem menor,
[14:22 - 14:24] bem mais pontual ali
[14:24 - 14:27] e praticamente não dá problema para a gente.
[14:27 - 14:28] Então, de novo,
[14:28 - 14:29] o mesmo Minio
[14:29 - 14:31] que na Evolution pode ser um problema,
[14:32 - 14:33] o DeFi não é um problema.
[14:33 - 14:34] Vocês têm que entender, pessoal,
[14:35 - 14:36] que de acordo com o contexto,
[14:37 - 14:38] de acordo com a aplicação,
[14:38 - 14:40] o sistema muda.
[14:40 - 14:42] Então, o Redis aqui,
[14:42 - 14:43] super simples,
[14:43 - 14:45] o Redis no NHN,
[14:45 - 14:45] uma dor de cabeça,
[14:46 - 14:47] o Redis na Evolution,
[14:48 - 14:48] tranquilo,
[14:49 - 14:50] o Minio na Evolution,
[14:50 - 14:51] dor de cabeça,
[14:51 - 14:52] o Minio aqui no DeFi,
[14:52 - 14:53] tranquilo.
[14:53 - 14:54] Entenda, pessoal,
[14:54 - 14:55] é assim que funciona.
[14:55 - 14:56] Olhar para o sistema,
[14:57 - 14:57] conhecer o sistema,
[14:58 - 14:59] mas entender o contexto dele.
[15:00 - 15:01] Conhecer o contexto.
[15:01 - 15:02] Por que o Minio aqui não é problema?
[15:02 - 15:04] Porque eu vou subir poucos arquivos.
[15:04 - 15:05] E eu que vou subir os arquivos
[15:05 - 15:06] ainda por cima,
[15:06 - 15:08] eu posso apertar um botãozinho
[15:08 - 15:09] lá e apagar o arquivo.
[15:09 - 15:10] Na Evolution, não.
[15:10 - 15:11] Eu não tenho esse controle.
[15:11 - 15:12] Cada hora vai subir
[15:12 - 15:13] um arquivo diferente ali,
[15:13 - 15:14] o tempo inteiro,
[15:14 - 15:15] 24 horas por dia,
[15:15 - 15:16] dependendo de como é que você usa
[15:16 - 15:18] o seu WhatsApp.
[15:18 - 15:20] Então, a mesma ferramenta
[15:20 - 15:21] pode ser legal um,
[15:21 - 15:22] pode não ser legal no outro.
[15:22 - 15:23] É você que tem
[15:23 - 15:23] que ter essa noção,
[15:24 - 15:25] tem que estudar,
[15:25 - 15:26] tem que conhecer,
[15:26 - 15:27] tem que correr atrás.
[15:27 - 15:27] O OpenSearch,
[15:27 - 15:28] ele pede isso,
[15:28 - 15:29] ele exige isso
[15:29 - 15:30] para que você consiga
[15:30 - 15:32] tomar as melhores decisões
[15:32 - 15:34] na hora de usar a ferramenta
[15:34 - 15:35] e também não carimbar a ferramenta.
[15:35 - 15:37] Muita gente carimba a ferramenta.
[15:38 - 15:38] O que é isso aí, pessoal?
[15:38 - 15:40] É você tomar como ruim.
[15:40 - 15:41] A gente até brinca,
[15:41 - 15:42] eu brinco muito com o Contabo.
[15:43 - 15:44] O Contabo é um exemplo.
[15:45 - 15:46] Eu, particularmente,
[15:46 - 15:47] nunca tive uma experiência boa
[15:47 - 15:49] com o Contabo VPS.
[15:50 - 15:51] O Contabo VPS,
[15:51 - 15:52] não gostei.
[15:52 - 15:54] Eu usei duas, três vezes,
[15:54 - 15:56] já montei projeto em cima dele
[15:56 - 15:58] e me deu muito dor de cabeça.
[15:59 - 16:00] Já o Contabo dedicado,
[16:00 - 16:02] a gente usa cinco anos da PowerTik,
[16:02 - 16:04] é um serviço maravilhoso.
[16:04 - 16:05] Então, assim,
[16:06 - 16:06] para muita gente
[16:06 - 16:07] o Contabo como todo é ruim.
[16:08 - 16:08] Não é.
[16:08 - 16:10] Depende do que você obtém dele.
[16:11 - 16:11] Mesma coisa para o Minion.
[16:12 - 16:13] O Minion é bom?
[16:13 - 16:13] Com certeza,
[16:13 - 16:14] ele é maravilhoso.
[16:15 - 16:16] Mas em algumas situações
[16:16 - 16:17] ele pode virar um problema.
[16:17 - 16:18] Em outras situações,
[16:18 - 16:19] ele é a solução.
[16:19 - 16:21] É sempre bom enxergar, sim,
[16:21 - 16:22] isso com o Redis,
[16:22 - 16:23] isso com o Postgre,
[16:23 - 16:24] com tudo, tá, gente?
[16:24 - 16:24] Então,
[16:25 - 16:27] quando vocês forem usar uma ferramenta,
[16:27 - 16:29] tomem isso como verdade para vocês, tá?
[16:29 - 16:30] Analisam a ferramenta
[16:30 - 16:32] e não ficam carimbando elas, tá?
[16:32 - 16:32] Ah, isso aqui é ruim,
[16:33 - 16:33] isso aqui é sempre ruim.
[16:33 - 16:34] Não, olha o contexto.
[16:35 - 16:37] O que é muito bom em um sistema
[16:37 - 16:39] pode ser uma dor de cabeça no outro, tá?
[16:39 - 16:40] Então,
[16:40 - 16:41] essa daqui, pessoal,
[16:41 - 16:43] é a estrutura básica do DeFi.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui eu quero falar com vocês sobre a estrutura do DeFi, até porque vocês entendam a complexidade dele.
Não é um bicho de sete cabeças, não é um negócio extremamente difícil, mas tem que conhecer ele, tem que entender ele antes de colocar a mão na massa e se instalar.
Isso aqui, pessoal, só para reforçar um pouco com vocês, é uma coisa recorrente na comunidade.
Você fala, Luiz, me dá o stack, Luiz, me dá o stack.
Pessoal, eu parto do princípio que eu tenho que primeiro explicar para vocês como o carro funciona, antes de pedir para vocês dirigirem um carro.
Quem aqui já fez a transição do carro manual para o carro automático, vai entender que não é tão simples assim.
Você demora para acostumar, demora para acostumar mesmo assim, sabe?
Então, aqui eu imagino a mesma coisa.
Antes de eu dar para vocês um stack, ainda mais de um DeFi, porque eu não posso colocar todas as ferramentas na mesma caixa.
Eu não posso considerar que é tudo igual.
Ah, eu instalei já um Evolution, eu vou instalar um NHN, eu vou instalar um DeFi.
Pessoal, são diferentes.
Arquitetura diferente, componentes diferentes, por isso que é importante a gente conhecer um pouco mais sobre ela antes de ir lá e colocar a mão na massa.
É fácil instalar?
Eu tenho certeza, pessoal, que é fácil instalar.
Mas isso aqui é um pré-requisito, ter esse conhecimento antes de ir lá e instalar.
O DeFi, pessoal, ele é composto por três serviços.
A aplicação DeFi.
Então, eu vou ter a web, que é onde eu acesso a interface gráfica dele.
Eu vou ter a API.
Essa API, pessoal, ela fornece a API externa.
Por exemplo, que a Evolution vai utilizar.
Mas o DeFi, ele também oferece, essa mesma API também oferece para a própria aplicação web aqui.
Então, eu estou com a minha interface acessando a API o tempo inteiro e eu estou com as integrações acessando a API o tempo inteiro.
Então, é importante a gente saber disso daí.
E eu vou ter esse Worker aqui.
Esse Worker que processa trabalhos no segundo plano.
Por exemplo, quando você importar um arquivo lá para a base de conhecimento, é através desse Worker aqui que vai acontecer ali a magia dele processar todo aquele arquivo ali em segundo plano.
Você acompanha até uma barrinha de progresso assim que, olha, está realmente sendo importado aqui o meu arquivo.
Então, composto por três partes, tá gente?
Três partes.
Web, API e Worker.
A web é praticamente a mesma estrutura da Neytian.
Esse web, ele só vai valer para vocês enquanto vocês estão editando ele, editando seus fluxos,
ou quando vocês colocarem ele em produção para que uma pessoa possa acessar o chat através da interface web.
O API, ele literalmente, pessoal, ele literalmente só vai servir a API.
Então, quando vocês estão usando a Evolution, a Evolution está o tempo todo comunicando com esse serviço API aí.
Que também pode ser escalável, tá?
O web não pode ser escalável, o Worker não pode ser escalável, mas a API pode ser escalável dele, tá bom?
E o Worker, por fim das contas, ele não tem uma cara, ele não tem uma interface.
Literalmente, ele pega o que o DeFi colocou na fila e fala, lá é processo.
Tá bom?
Então, é muito importante essa noção que ele tem esses três serviços e o papel de cada um desses serviços aí.
Só que o DeFi, pessoal, ele precisa de um banco de dados para ele armazenar as informações dele.
E aqui é importante, pessoal, que ele, além de um banco de dados, ele também precisa de um Vector Store.
Então, não imaginem que esses dois caras fazem a mesma coisa, tá?
Nesse banco, que a gente vai usar um Postgre, nesse banco aqui, ele vai armazenar os usuários do sistema, as configurações do sistema, os seus workflows.
Quando uma pessoa executar um workflow, é nesse banco que ele vai salvar lá o log, os históricos.
Então, pessoal, ele é um banco normal, tá?
É um banco normal para você poder rodar.
Porém, quando você for subir uma base de conhecimento, ele vai armazenar essa base de conhecimento num Vector Store, que é um outro banco de dados.
O DeFi possui suporte para cinco, mas desses cinco, tem quatro que são os mais importantes.
O EVH, PG Vector, o Kidrant, Quadrant, cada um fala esse nome de um jeito.
E o Pinecone.
O Pinecone já é um conhecidinho aí, da galera que fez lá o curso de Flowise, né?
O Flowise, a gente fez o curso de Flowise com o Pinecone.
Ele não é Open Source, ele é um serviço SaaS.
Esse quadrante, ele também, você vai achar ele aqui.
Ele também tem um serviço SaaS.
Então, você pode vir aqui e utilizar ele como um SaaS.
Então, você não precisaria, por exemplo, hospedar esse banco.
Lembrar, pessoal, que o que vai ficar salvo aqui é o seu conhecimento.
Então, olha só.
Aqui são informações do DeFi.
Nesse Postgre, informações do DeFi, os fluxos, tudo.
Só interessa para o DeFi isso daqui.
Aqui nesse cara, é o seu Vector Store.
É a sua base de conhecimento.
Todo arquivinho que você subir para treinar o modelo, vai ficar salvo nesse banco aí.
Esse banco, pessoal, ele também pode ser compartilhado.
Então, eu sei que vocês gostam de ficar mexendo com ferramenta.
Por exemplo, nesse mesmo banco, eu posso colocar um NHN para poder consultar ele.
Então, eu posso usar o DeFi para treinar o modelo.
Eu posso montar um montão de fluxo ali.
Eu vou gastar um dinheiro para vetorizar essas informações.
Eu vou consumir tokens, tudo isso daí.
Porém, eu posso pegar um Workflow Online Chain, me conectar nesse mesmo Vector Store e fazer o meu Langchain lá.
Então, eu consigo, esse componente, ele é um coringa ali, que ele pode ser acessado por ferramentas diferentes.
A mesma base de conhecimento.
Isso aqui é importantíssimo que você leve em consideração na hora que você for escolher qual Vector Store que você quer utilizar.
Então, por exemplo, se você for usar o EV8, eu não tenho para o EV8 um Node para o NHN.
Ainda não tenho.
Pode ser que no futuro venha a ter.
Com certeza vai ter, porque é um projeto que cresce cada vez mais.
Então, ele também tem uma opção SaaS.
Eu também poderia utilizar a versão SaaS dele.
Você vem aqui, paga, usa e conecta ele no seu DeFi.
O quadrante, o quadrante aqui, é a mesma coisa.
Você vem aqui, paga ele, usa ele e beleza.
Esse cara aqui, eu já tenho um Node para ele para o NHN.
Então, esse cara aqui já compensa um pouco mais,
porque eu vou poder, futuramente, utilizar qualquer outro sistema de IA.
Ele vai poder usar esses mesmos dados desse banco aqui.
Isso aqui, pessoal, esse Vector Store, ele não é uma informação do DeFi.
Ele é uma informação genérica do LengChain.
Ele é um vetor.
Vetor não tem marca, vamos dizer assim.
Independente se for o DeFi que criou o vetor,
ou se for o FlowEyes que criou o vetor, ele é um vetor do mesmo jeito.
Então, esse cara aqui, ele é um coringa.
Ele é legal nesse sentido, porque eu consigo, de novo, compartilhar.
Então, quando vocês forem projetar, vocês vão ter que fazer esse trabalho.
Aqui no curso, eu vou usar o PG Vector,
porque ele é o que demonstrou menos manutenção.
Praticamente, não tem manutenção.
E ele mostrou também o mais rápido.
Pessoal, quem depois tiver tempo, tiver com bastante tempo disponível,
faz o teste para vocês verem.
Importa no EV8, importa usando o quadrant,
aqui um quadrante, uma base de conhecimento e testa um bot.
Depois, importa usando o PG Vector.
É brutal a diferença de velocidade de um para o outro.
Só que o PG Vector, no nosso curso, eu vou usar ele local.
Eu não vou usar ele como um serviço.
Quem oferece o PG Vector como um serviço?
O Supabase.
Só que daí, de novo, né, gente?
Já começa a ficar mais complexa a brincadeira, tá?
Então, para facilitar para vocês, eu vou dar os stacks para vocês do EV8, do quadrant e do PG Vector.
E no curso, eu vou usar o PG Vector.
Mas vocês, fiquem à vontade aí, para usar o EV8 ou para usar o quadrante.
Vocês vão ter que tomar a decisão, porque o projeto é seu, tá?
O meu objetivo, pessoal, é ajudar vocês, é guiar vocês.
Tem a comunidade, tem o fórum, tem o bate-papo, para você poder ir lá e perguntar.
E não só aqui a PromovWeb, mas a própria comunidade como um todo,
tenho certeza que vai ajudar você a fazer a melhor escolha.
Então, não tem uma receitinha, tá, gente?
Eu vou usar o PG Vector, por ele ser mais fácil de gerenciar.
É uma dor de cabeça mesmo que eu vou ter, tá?
E ele é mais rápido.
Então, ele compensa mais do que os outros.
Mas é você que vai fazer essa escolha.
Lembrando que, no caso do EV8 e do quadrante,
você pode optar por não usar eles self-hosted,
porque eles têm a versão self-hosted gratuita,
e você pode optar por usar o SaaS deles.
Tá?
Então, vai do bolso do cliente, vai da sua estratégia.
Luiz, quero usar o DeFi, cara, mas esse cara aqui, ó,
não quero ter dor de cabeça de lidar com isso daqui.
Então, pega um SaaS.
No caso do PG Vector, tem a opção self-hosted,
que a gente vai utilizar, e tem o Supabase,
que oferece ele.
E o Pinecone não tem self-hosted, não é open source.
É um serviço maravilhoso também.
Muito conhecido.
Foi um dos primeiros bancos que surgiu aí.
Extremamente recomendado.
Só que ele é um pouco mais caro que os outros.
Então, pessoal, o importante é que é entender.
É um ponto importante e vocês têm opções.
É muito bom ter opção.
Cada um de vocês está assistindo, que eu tenho certeza que vocês vão se identificar com um banco diferente.
Vocês vão ter necessidades diferentes.
Entenda que é legal o DeFi ser assim.
Não é um...
Não está dificultando nada.
Ele está deixando flexível para que vocês possam ter opção.
Então, só para fixar no curso, vamos usar o PG Vector.
Importante, pessoal, no caso do PG Vector, não tem interface.
Não tem uma interface para acompanhar ele.
O próprio DeFi faz todo o trabalho para mim de gerenciar esse banco,
de criar as tabelas, de criar os campos, de fazer tudo.
Eu não preciso me preocupar com nada.
Então, de novo, quanto menos trabalho tiver, melhor.
Lembrando que, nesse caso, é melhor ainda,
porque a própria aplicação vai gerenciar ele para mim.
Então, é um ponto positivo.
O DeFi, pessoal, ele também vai ter um sistema de cache.
Então, eu coloquei como cache aqui, tá?
Mas ele vai ter um cache no Redis.
E o mesmo Redis, além de fazer cache,
eu já expliquei para vocês na Evolution o que é cache.
Então, vamos lá.
O DeFi, você fez uma pergunta.
Quanto custa para o Movo Web?
O DeFi vai lá e responde.
Quanto custa para o Movo Web?
Então, isso aí, pessoal, nessa de fazer isso aí, já foi para o cache.
Porque ele vai chamar o VectorStore, ele vai chamar Embedding,
ele faz um monte de coisa.
Aí vem uma segunda pessoa e faz a mesma pergunta.
Quanto custa para o Movo Web?
Com o cache, esse cache aqui, a ideia dele é reduzir esse consumo.
Então, esse cache, eu falo assim,
opa, eu já respondi isso aqui, eu já tenho guardadinho aqui a resposta.
Ele já responde para mim aquilo ali pronto.
Então, pelo menos, aquelas perguntas que são muito repetitivas,
em algum momento, o DeFi vai colocá-las em cache para vocês.
Automaticamente.
Além disso, outros conceitos, como, por exemplo,
memória interna de modelo,
memória interna ali de workflow,
tudo isso também vai vir para esse cache aqui.
Só que o DeFi, ele tem o Worker, né?
Esse Worker aqui, ele vai fazer o quê?
É um trabalho de fila.
E a fila que o DeFi faz é em cima do Salary.
Esse Salary é como se fosse um mecanismo de Jobs,
de trabalho em segundo plano.
Então, ele funciona em cima do Redis,
mas ele não é um cache, ele é uma fila.
Quem usa isso aí, pessoal?
O NHN.
O NHN usa um que se chama Bull,
que faz uma fila em cima do Redis também.
Pelo Redis é muito rápido,
pelo Redis aguentar uma pancada de conexão,
o pessoal adora fazer fila no Redis.
Então, pessoal, o mesmo Redis que eu posso usar
para fazer cache,
eu posso usar para fazer fila, tá bom?
Mas entenda que são dois conceitos diferentes.
Aqui nessa nação,
tem um ponto ali que eu vou alertar a vocês,
que eles não podem rodar no mesmo banco,
eles têm que rodar em bancos diferentes,
mas eu posso usar o mesmo Redis
para armazenar isso daqui.
Então, uma coisa é o cache,
outra coisa é a fila.
Eles usam o mesmo sistema,
mas são duas operações totalmente diferentes, tá?
E por fim, pessoal, eu vou ter o Storage.
O Storage do DeFi,
ele não é tão problemático pelo seguinte,
ele só vai armazenar os arquivos que eu subi.
Então, não é uma Evolution
que eu vou ficar o dia inteiro recebendo imagem,
o dia inteiro recebendo áudio,
o dia inteiro grupo enviando vídeo.
Não é assim,
não é um negócio que só vai estufar,
só vai crescer.
É só para quando eu for alimentar a base de conhecimento,
eu vou subir um PDF lá,
eu vou subir um TXT.
Então, vamos dizer, pessoal,
que é um uso bem simples,
mas bem simples mesmo,
aqui do Minio ou de qualquer outro Storage
que vocês forem utilizar,
um Backblaze,
o Amazon S3,
o Digital Ocean Space.
Nesse caso aqui,
o Minio dá conta tranquilo
desse trabalho para vocês aí,
até porque esse arquivo,
ele só vai ser usado durante o processo de embedding dele.
Depois que já fez esse embedding,
você poderia até pagar esse arquivo,
você poderia até criar uma opção lá no seu Minio
de expirar o arquivo depois de 30 dias
para não armazenar esses arquivos em cache.
Então, ele faz um uso mais inteligente
do VectorStore,
não é aquele Store contínuo,
crescente,
que só vai aumentando,
é um uso bem menor,
bem mais pontual ali
e praticamente não dá problema para a gente.
Então, de novo,
o mesmo Minio
que na Evolution pode ser um problema,
o DeFi não é um problema.
Vocês têm que entender, pessoal,
que de acordo com o contexto,
de acordo com a aplicação,
o sistema muda.
Então, o Redis aqui,
super simples,
o Redis no NHN,
uma dor de cabeça,
o Redis na Evolution,
tranquilo,
o Minio na Evolution,
dor de cabeça,
o Minio aqui no DeFi,
tranquilo.
Entenda, pessoal,
é assim que funciona.
Olhar para o sistema,
conhecer o sistema,
mas entender o contexto dele.
Conhecer o contexto.
Por que o Minio aqui não é problema?
Porque eu vou subir poucos arquivos.
E eu que vou subir os arquivos
ainda por cima,
eu posso apertar um botãozinho
lá e apagar o arquivo.
Na Evolution, não.
Eu não tenho esse controle.
Cada hora vai subir
um arquivo diferente ali,
o tempo inteiro,
24 horas por dia,
dependendo de como é que você usa
o seu WhatsApp.
Então, a mesma ferramenta
pode ser legal um,
pode não ser legal no outro.
É você que tem
que ter essa noção,
tem que estudar,
tem que conhecer,
tem que correr atrás.
O OpenSearch,
ele pede isso,
ele exige isso
para que você consiga
tomar as melhores decisões
na hora de usar a ferramenta
e também não carimbar a ferramenta.
Muita gente carimba a ferramenta.
O que é isso aí, pessoal?
É você tomar como ruim.
A gente até brinca,
eu brinco muito com o Contabo.
O Contabo é um exemplo.
Eu, particularmente,
nunca tive uma experiência boa
com o Contabo VPS.
O Contabo VPS,
não gostei.
Eu usei duas, três vezes,
já montei projeto em cima dele
e me deu muito dor de cabeça.
Já o Contabo dedicado,
a gente usa cinco anos da PowerTik,
é um serviço maravilhoso.
Então, assim,
para muita gente
o Contabo como todo é ruim.
Não é.
Depende do que você obtém dele.
Mesma coisa para o Minion.
O Minion é bom?
Com certeza,
ele é maravilhoso.
Mas em algumas situações
ele pode virar um problema.
Em outras situações,
ele é a solução.
É sempre bom enxergar, sim,
isso com o Redis,
isso com o Postgre,
com tudo, tá, gente?
Então,
quando vocês forem usar uma ferramenta,
tomem isso como verdade para vocês, tá?
Analisam a ferramenta
e não ficam carimbando elas, tá?
Ah, isso aqui é ruim,
isso aqui é sempre ruim.
Não, olha o contexto.
O que é muito bom em um sistema
pode ser uma dor de cabeça no outro, tá?
Então,
essa daqui, pessoal,
é a estrutura básica do DeFi.
