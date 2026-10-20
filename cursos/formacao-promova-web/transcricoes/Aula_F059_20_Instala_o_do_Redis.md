---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F059"
message_id: 61
tamanho_mb: 170.36
atualizado: 2026-10-19
---

# #F059 20. Instalação do Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `170.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Pessoal, nesse curso, eu vou mostrar para vocês como instalar e configurar o Redis. O Redis, pessoal, ele é um sistema um pouco diferente. Muita gente chama ele de banco de dados. Em teoria, ele até é um banco de dados, mas ele é um sistema de cache.
[00:16 - 00:30] Então, por exemplo, o NHN usa o Redis para fazer fila, o Chatwoot usa o Redis, o WordPress acaba usando o Redis também. Diversos sistemas, pessoal, acabam utilizando o Redis aí no dia a dia.
[00:31 - 00:41] Então, ele é um sistema para otimizar o desempenho do sistema. Então, você, por exemplo, pessoal, vou fazer uma consulta muito grande no banco de dados e é uma consulta grande, repetitiva.
[00:41 - 00:51] O banco de dados geralmente não faz cache disso. Então, eu coloco o Redis na frente dele para eu poder consultar o Redis. Caso o Redis não tenha resposta, aí sim eu vou no banco de dados e faço uma consulta.
[00:52 - 00:58] Esse é o modelo padrão de utilizar o Redis e é por isso que a gente tem um grande desempenho e escalabilidade nos sistemas.
[00:59 - 01:07] Só que, pessoal, o Redis é um sistema extremamente sensível. Extremamente sensível. Ele trava por muito pouco, porque ele roda na memória.
[01:08 - 01:16] Então, aqui no curso eu vou mostrar para vocês como que a gente vai rodar ele de modo persistente, mas o padrão dele é o seguinte, pessoal, está na memória dele.
[01:17 - 01:21] Reiniciou o servidor, reiniciou o Redis, autorizou o Redis, perdeu tudo. Ele não salva.
[01:22 - 01:26] Aqui no nosso curso a gente vai utilizar ele no modo para salvar, ter uma justificativa para isso.
[01:27 - 01:32] Mas eu quero deixar muito bem claro para vocês, pessoal, e ao longo do curso eu vou mostrar para vocês isso,
[01:32 - 01:39] que eu gostaria que vocês usassem um Redis para cada aplicação e não usar um Redis compartilhado, vamos dizer assim.
[01:39 - 01:44] O seu MySQL vai ser compartilhado, o seu Postgres tudo bem ser compartilhado, mas o Redis não,
[01:45 - 01:51] porque algumas aplicações usam ele de uma maneira, quebram ele de uma maneira que vai ficar enviado para vocês a longo prazo.
[01:51 - 01:55] Então, observando aqui o comportamento dos alunos, observando os servidores de vocês,
[01:55 - 02:02] depois, pessoal, de mais de 5 mil instalações ainda para o meu web, eu entendi, resolvi adaptar nesse curso aqui,
[02:02 - 02:07] essa nova maneira de vocês poderem utilizar o Redis, que ele é fundamental ali,
[02:08 - 02:11] mas ele é um grande calcanhar de Aquiles na nossa aplicação.
[02:12 - 02:15] Então, aqui, pessoal, fica tranquilo que ao longo do curso eu vou explicar para vocês
[02:15 - 02:19] como que vocês vão ter o Redis para o NetChannel, o Redis para o Chatwoot,
[02:19 - 02:22] vai ficar mais fácil para vocês, vocês fiquem tranquilos em relação a isso.
[02:22 - 02:26] Aqui, pessoal, o Redis também é uma imagem oficial do Docker,
[02:26 - 02:29] então ele também não vai ter a barrinha lá no nome dele.
[02:30 - 02:35] E a gente vai utilizar aqui, pessoal, a versão, cadê aqui a versão do Redis?
[02:36 - 02:39] 7.2.5, tá, pessoal?
[02:39 - 02:42] Então, olha só, Redis 7.2.5.
[02:43 - 02:46] Essa daqui, pessoal, é claro que eu vou usar aqui a versão Alpine,
[02:46 - 02:48] porque ela é uma versão bem mais levinha, né?
[02:49 - 02:54] Então, pode ver aqui, pessoal, a versão 7.2.5, baseada no Debian,
[02:54 - 02:56] ela tem 48 MB de tamanho.
[02:56 - 03:00] A versão 7.2.5 do Alpine tem 15 MB de tamanho.
[03:01 - 03:05] Então, é bem mais prático aí, ocupa bem menos espaço em disco, né?
[03:05 - 03:07] Para utilizar essa versão aqui.
[03:07 - 03:13] Então, pessoal, super simples, super fácil para vocês utilizarem aqui o Redis, tá, pessoal?
[03:13 - 03:14] Lembrando aquela regra de versionamento.
[03:15 - 03:19] Eu recomendo que vocês usem uma versão fixa no Redis.
[03:19 - 03:22] Aqui, pessoal, a gente não vai usar, por exemplo, a versão 7.
[03:22 - 03:25] Vamos usar aqui a 7.2.5.
[03:25 - 03:26] Por quê, pessoal?
[03:26 - 03:30] Porque, às vezes, eles lançam aqui alguns updates e realmente quebra a galera.
[03:30 - 03:34] Até que dá para utilizar, pessoal, a versão 7.2, vai.
[03:35 - 03:36] Mas a 7 só não.
[03:37 - 03:39] Então, vamos usar aqui a versão 7.2.
[03:40 - 03:44] Então, qualquer update dentro da versão 7.2 vai ser aceitável.
[03:45 - 03:49] Da 7.2 para a 7.3, vocês que vão decidir aí.
[03:49 - 03:54] Usa ali o nosso Discord, o nosso suporte, para perguntar se está interessante.
[03:54 - 03:56] Porque pode ser que quebre alguma coisa, tá, pessoal?
[03:56 - 03:59] Então, versionar o sistema é muito importante.
[03:59 - 04:04] Então, eu vou sugerir para vocês aqui a versão 7.2 Alpine,
[04:04 - 04:06] que é a menor versão aqui, tá?
[04:06 - 04:11] Para que vocês usem e vocês vão fazendo o upgrade dele conforme necessário.
[04:11 - 04:15] Mas é muito difícil ter um sistema, pessoal, que precisa de uma versão específica do Redis.
[04:16 - 04:17] Aqui na versão 7.
[04:18 - 04:22] Futuramente, vai sair a versão 8 do Redis, que vai mudar algumas coisas.
[04:22 - 04:25] Então, a gente vai ficar um bom tempo aqui compatível com o Redis 7 ainda, tá?
[04:26 - 04:31] Mas lá no futuro, quando for necessário fazer o upgrade para o 8 e os sistemas se adaptarem ao Redis 8,
[04:32 - 04:33] a gente vai fazer esse upgrade também.
[04:34 - 04:39] Mas por enquanto, pessoal, vamos utilizar aqui a versão 7.2 do Redis.
[04:40 - 04:43] Pessoal, deixei o Redis mastigadinho para vocês.
[04:43 - 04:48] Então, aqui no download da aula tem o Redis para vocês poderem fazer o download do stack dele, tá?
[04:48 - 04:50] Então, eu vou abrir aqui o stack para repassar com vocês aqui.
[04:51 - 04:55] Pessoal, aqui no service vai ter essa diferença que eu falei para vocês, né?
[04:55 - 04:59] Então, por exemplo, eu vou configurar aqui o Redis NHN.
[05:00 - 05:04] Quando chegar lá no curso do NHN, eu vou mostrar para vocês como que vocês vão fazer isso daqui.
[05:04 - 05:08] Mas a gente vai ter vários serviços do Redis no nosso Army, tá?
[05:08 - 05:13] Então, eu vou separar um Redis para cada aplicação para ficar mais fácil para vocês
[05:13 - 05:16] e vocês não terem uma aplicação impactando na outra, tá?
[05:16 - 05:21] A gente notou isso aí recentemente, as aplicações estão cada vez mais agressivas no uso do Redis
[05:21 - 05:24] e acabou que compartilhar ele não foi uma boa ideia.
[05:24 - 05:26] Então, vamos ter um Redis por aplicação.
[05:26 - 05:30] Então, quando a gente for instalar o NHN, a gente vai rodar um Redis para ele.
[05:31 - 05:33] Quando a gente for instalar o ChatWoot, a gente vai rodar um Redis para ele
[05:33 - 05:35] e assim fica muito mais seguro para vocês, tá?
[05:36 - 05:41] Então, eu vou usar aqui a imagem Redis 2.7.2 Alpine.
[05:41 - 05:43] A gente viu ali, né? No Docker Hub dele.
[05:44 - 05:47] 7.2 Alpine. É uma margenzinha pequena, 15 MB de tamanho.
[05:47 - 05:49] Então, é um sistema bem compacto, tá, pessoal?
[05:50 - 05:53] Aqui, pessoal, no Command, tem uma opção interessante para vocês, tá?
[05:54 - 05:56] Eu vou rodar o Redis sem senha.
[05:57 - 05:59] Por quê, pessoal? Porque eu não preciso colocar a senha nele
[05:59 - 06:01] porque ele não vai ser exposto para a internet.
[06:02 - 06:04] Luiz, mas não é perigoso?
[06:04 - 06:07] Não, pessoal, porque eu vou ter o Firewall fechado
[06:07 - 06:10] e eu vou ter a rede do Docker fechada também.
[06:10 - 06:12] Eu não vou nem expor a porta dele.
[06:12 - 06:15] Ah, Luiz, mas eu queria rodar ele com senha.
[06:15 - 06:17] Eu queria acessar ele remotamente.
[06:18 - 06:20] Pessoal, eu não vou nem mostrar como é que acessa remotamente
[06:20 - 06:24] porque não tem motivo nenhum para você acessar, por enquanto, o Redis remotamente.
[06:24 - 06:26] Então, não faz nem parte do escopo do nosso curso.
[06:27 - 06:30] Mas caso você queira rodar o Redis com senha,
[06:31 - 06:33] é só você comentar esse comandinho aqui
[06:33 - 06:36] e descomenta esse de baixo.
[06:36 - 06:40] Esse de baixo vai ter aqui o Requiry Pass.
[06:41 - 06:44] Você vai vir aqui e vai digitar a senha que você quer para o seu Redis, tá, pessoal?
[06:44 - 06:47] Mas lembrando, não vou ter acesso externo a ele.
[06:47 - 06:49] Então, eu não precisaria nem colocar uma senha nele, tá?
[06:50 - 06:51] Então, de novo, né?
[06:51 - 06:52] Fica a seu critério.
[06:52 - 06:56] Caso você for expor a porta para acessar um Redis remoto,
[06:57 - 06:57] aí tem que ter senha.
[06:58 - 06:59] Firewall e senha, tá, pessoal?
[07:00 - 07:03] Aqui, né, ele vai rodando dentro da minha rede Network Swarm Public.
[07:03 - 07:04] Tudo ok também por aqui.
[07:05 - 07:05] Nada de novo, né?
[07:06 - 07:08] Para que todas as aplicações possam enxergar esse Redis.
[07:09 - 07:13] Eu vou configurar aqui, pessoal, para não estar com a porta exposta.
[07:13 - 07:15] É o padrão, mas eu vou deixar para vocês.
[07:15 - 07:18] Caso você queira expor a porta do Redis,
[07:19 - 07:22] aplicar o Firewall e usar esse comand aqui, ó,
[07:22 - 07:24] que vai ter a opção de senha.
[07:25 - 07:26] Ah, voltando aqui no comand, pessoal.
[07:26 - 07:29] Então, essa opção aqui, ó, que é o Append Only,
[07:29 - 07:31] que é por isso que eu vou usar um volume aqui, ó.
[07:32 - 07:32] Por quê, pessoal?
[07:33 - 07:35] Porque o Redis, sem essa opção Append Only,
[07:35 - 07:38] ele literalmente salva esse banco de dados na memória RAM.
[07:39 - 07:41] Se você reiniciar o seu servidor,
[07:41 - 07:43] você vai perder esse banco de dados.
[07:43 - 07:45] Você vai perder a memória RAM do Redis.
[07:46 - 07:47] E aí você perde os dados que estão ali.
[07:48 - 07:51] Mas no caso, por exemplo, do NHN, não convém.
[07:51 - 07:54] Porque o NHN vai armazenar a fila dele no Redis.
[07:55 - 07:57] Então, eu não posso perder essa fila do NHN.
[07:58 - 08:00] Por isso que eu vou deixar esse Append Only aqui, tá?
[08:00 - 08:02] O mesmo vale para o ChatUlt.
[08:02 - 08:06] Então, caso você tenha alguma aplicação que não precisa de informações persistentes,
[08:07 - 08:09] você até poderia resolver remover esse Append Only.
[08:09 - 08:12] No nosso caso aqui, ó, para o ChatUlt e para o NHN,
[08:12 - 08:14] eu preciso ter esse Append Only.
[08:14 - 08:18] E eu vou salvar aqui nesse RedisData os dados do meu...
[08:18 - 08:20] Esse banco de dados do Redis.
[08:20 - 08:22] Então, ele fica na memória e também fica no disco.
[08:23 - 08:27] Caso reinicie o servidor, ele vai carregar esse arquivo do disco na memória
[08:27 - 08:29] e continua utilizando na memória.
[08:29 - 08:31] Pessoal, eu declarei um volume aqui.
[08:31 - 08:34] Então, eu tenho que vir aqui embaixo e redeclarar esse volume.
[08:34 - 08:35] RedisData.
[08:35 - 08:36] external true.
[08:37 - 08:38] O name RedisData.
[08:39 - 08:41] O mesmo vale para a minha rede, Network Swarm Public.
[08:42 - 08:43] Então, está lá em cima no stack.
[08:43 - 08:44] Está aqui embaixo também, tá?
[08:45 - 08:49] No deploy dele, pessoal, ele também não é replicado, tá bom?
[08:49 - 08:51] E no caso do Redis, pessoal, vamos rodar ele lá, né?
[08:52 - 08:55] Vamos rodar ele naquele node nosso, que é o nosso banco de dados.
[08:55 - 08:58] Então, o node role, eu vou comentar aqui o node role
[08:58 - 09:02] e eu vou descomentar aqui, então, o node hostname igual banco de dados 01.
[09:03 - 09:06] Então, se eu for no meu Swarm aqui, eu vou ver aqui no meu Swarm
[09:06 - 09:07] que eu tenho esse banco, né?
[09:07 - 09:09] Esse servidor, que é o meu banco de dados 01.
[09:09 - 09:11] Eu vou rodar o meu Redis lá.
[09:11 - 09:12] Por quê?
[09:12 - 09:13] Porque é uma máquina mais estável.
[09:13 - 09:15] Eu vou mexer muito pouco nessa máquina aí
[09:15 - 09:17] e ela tem bastante espaço em disco, a memória para ela
[09:17 - 09:20] só para rodar ali os bancos de dados, né?
[09:20 - 09:22] Então, vai ficar mais fácil ali.
[09:22 - 09:25] Pessoal, o Redis, eu vou liberar um pouquinho mais de recursos.
[09:25 - 09:25] para ele.
[09:25 - 09:27] Então, eu vou dar uma CPU só por enquanto,
[09:28 - 09:30] mas eu vou começar com 2 GB de memória.
[09:31 - 09:32] Por quê, pessoal?
[09:32 - 09:34] Por esse comportamento dele, ele salvar tudo na RAM.
[09:35 - 09:36] Então, 1 GB é pouco para ele.
[09:36 - 09:38] Então, eu vou colocar 2 GB de memória para o Redis
[09:38 - 09:41] para ficar mais equilibrado ali, para ele poder ter bastante espaço.
[09:42 - 09:44] 2 GB, pessoal, é bastante para ele, tá?
[09:44 - 09:46] Então, vai dar para salvar bastante coisa aí
[09:46 - 09:48] e não vai usar esses 2 GB.
[09:48 - 09:51] O problema, pessoal, é se ele tentar salvar alguma coisa
[09:51 - 09:52] e não ter espaço.
[09:52 - 09:54] Aí, pessoal, é um Deus nos acuda.
[09:54 - 09:55] ele corrompe o banco de dados.
[09:55 - 09:57] Nossa, é um transtorno só.
[09:57 - 09:58] Tá bom?
[09:58 - 10:00] Então, vamos começar a brincadeira com o Redis
[10:00 - 10:03] com 2 GB e uma CPU para ficar tudo ok.
[10:03 - 10:05] Então, aqui, pessoal, no seu Redis,
[10:05 - 10:07] basicamente, não precisaria nem mudar nada.
[10:07 - 10:08] Caso você queira rodar esse padrão aqui,
[10:09 - 10:09] tá bom demais.
[10:10 - 10:11] Você só vai mudar aqui mesmo, né?
[10:11 - 10:14] Aonde você vai querer rodar ele, se vai rodar no seu manager,
[10:15 - 10:19] se vai rodar no seu banco de dados e qual que é o nome do seu servidor aí
[10:19 - 10:21] que você quer rodar o Redis, tá, pessoal?
[10:21 - 10:24] Lembrando que ele é uma aplicação muito importante, crucial
[10:24 - 10:26] e ela é chatinha de manter.
[10:26 - 10:30] Então, vamos deixar uma máquina mais quietinha, uma maquinazinha mais forte
[10:30 - 10:34] para que ela não atrapalhe o seu dia a dia aí.
[10:34 - 10:37] E caso você queira, só definir uma senha aqui para o seu Redis.
[10:38 - 10:41] Uma vez que você configurou já o seu stack do Redis,
[10:42 - 10:43] eu vou copiar ele
[10:43 - 10:47] e eu vou vir aqui no meu Portainer, no menu Stacks,
[10:47 - 10:49] adicionar stack
[10:49 - 10:52] e eu vou colar aqui o meu stack do Redis
[10:52 - 10:54] e eu vou criar esse nome, então, tá, pessoal?
[10:54 - 10:55] Lembrando, tá, gente?
[10:56 - 10:57] Estou fazendo aqui só formalmente.
[10:58 - 10:59] Quando eu for instalar o NHN
[10:59 - 11:01] e quando for instalar o ChatUlt,
[11:01 - 11:03] a gente vai criar um Redis só para eles, tá?
[11:03 - 11:06] Aqui é só para conseguir aqui o padrão do curso
[11:06 - 11:08] de mostrar como é que faz um deploy de Redis no servidor.
[11:09 - 11:09] Vim aqui, pessoal,
[11:09 - 11:11] eu nomeei o meu stack para Redis,
[11:11 - 11:13] o meu serviço também se chama Redis.
[11:13 - 11:14] Eu vou desabilitar aqui
[11:14 - 11:16] e vou dar um deploy nele.
[11:16 - 11:19] Ele vai rodar esse Redis lá no meu servidor.
[11:19 - 11:20] Como ele é muito pequeno,
[11:20 - 11:21] às vezes não dá nem tempo de vir aqui, ó.
[11:21 - 11:22] Já está running já,
[11:23 - 11:23] porque como ele é muito pequenininho,
[11:23 - 11:24] é 15 megazinho,
[11:25 - 11:26] ele já baixou e já rodou lá
[11:26 - 11:28] antes de eu abrir aqui a tela de serviço,
[11:28 - 11:30] mas ele fica como um preparing aqui
[11:30 - 11:32] até ele efetivamente ser executado.
[11:33 - 11:35] Luiz, está rodando meu Redis.
[11:35 - 11:36] Você vai clicar aqui no seu Redis.
[11:37 - 11:38] Aqui em Logs,
[11:38 - 11:40] você vai poder acompanhar o log.
[11:40 - 11:41] Então, pessoal,
[11:41 - 11:42] a aplicação não subiu?
[11:42 - 11:44] Primeiro lugar para você olhar o seu Redis.
[11:44 - 11:45] Vem aqui e vê
[11:45 - 11:46] se o seu Redis está bonitinho,
[11:47 - 11:49] não tem nenhum Redis vermelhinho ali.
[11:49 - 11:50] Ah, Luiz,
[11:50 - 11:51] tem um Redis vermelhinho.
[11:51 - 11:53] abre o log dele e verifica.
[11:53 - 11:54] Tem que estar aqui, pessoal.
[11:54 - 11:55] Para o seu Redis estar saudável,
[11:56 - 11:57] tem que estar aqui, ó.
[11:57 - 11:59] Pronto para receber conexões.
[11:59 - 12:00] Fez isso, pessoal.
[12:00 - 12:02] O seu Redis está saudável,
[12:02 - 12:04] está tudo certo ali com o seu Redis.
[12:04 - 12:06] É só você seguir o jogo aí, tá?
[12:06 - 12:08] Então, isso aqui é importante
[12:08 - 12:09] para vocês entenderem.
[12:09 - 12:11] Então, basicamente, pessoal,
[12:11 - 12:11] é isso.
[12:12 - 12:13] Luiz, eu posso vir aqui
[12:13 - 12:14] e acompanhar o log.
[12:14 - 12:16] E eu posso também, pessoal,
[12:16 - 12:17] acompanhar os stats.
[12:17 - 12:19] Então, isso aqui é importantíssimo.
[12:19 - 12:21] conforme as suas aplicações
[12:21 - 12:21] forem funcionando,
[12:22 - 12:23] você vai vir aqui,
[12:23 - 12:23] vai ver
[12:23 - 12:25] quanto está usando de memória
[12:25 - 12:25] do meu Redis.
[12:26 - 12:27] Quanto está usando de CPU
[12:27 - 12:28] do meu Redis.
[12:28 - 12:30] Você viu aqui, pessoal,
[12:30 - 12:30] que está batendo ali.
[12:31 - 12:32] Eu coloquei 2 gigas.
[12:32 - 12:34] Está perto de 2 gigas,
[12:34 - 12:35] já faz um upgrade
[12:35 - 12:36] para mais memória
[12:36 - 12:37] aqui para o seu Redis.
[12:37 - 12:38] CPU,
[12:38 - 12:39] deu uma CPU,
[12:40 - 12:41] está perto de 100%,
[12:41 - 12:42] já faz um update
[12:42 - 12:45] também ali de memória
[12:45 - 12:47] de CPU para o seu Redis,
[12:47 - 12:48] tá, pessoal?
[12:48 - 12:49] Então, é um sisteminha
[12:49 - 12:51] super simples de rodar, tá?
[12:51 - 12:52] Crucial para o sistema,
[12:52 - 12:53] ele é muito importante
[12:53 - 12:55] e tem que ter bastante cuidado
[12:55 - 12:57] no gerenciamento dele.
[12:57 - 12:59] Em algum momento, pessoal,
[12:59 - 13:00] você vai querer fazer
[13:00 - 13:01] um update do seu Redis.
[13:02 - 13:02] Então, eu vou vir aqui
[13:02 - 13:03] no meu stack,
[13:03 - 13:04] vamos supor que saia
[13:04 - 13:05] uma versão nova
[13:05 - 13:06] e você vai querer vir aqui,
[13:06 - 13:07] mas comentei com vocês
[13:07 - 13:08] que é mais difícil
[13:08 - 13:09] acontecer isso, tá?
[13:09 - 13:11] Mas o update mais comum
[13:11 - 13:12] que vocês podem fazer
[13:12 - 13:13] é efetivamente vir aqui
[13:13 - 13:15] e liberar mais recursos
[13:15 - 13:15] para ele.
[13:16 - 13:16] Ou o CPU.
[13:17 - 13:17] CPU, pessoal,
[13:17 - 13:19] pode ser 1.5,
[13:19 - 13:20] pode ser 2.
[13:20 - 13:21] Lembrando, pessoal,
[13:21 - 13:21] quando eu colocar
[13:21 - 13:23] duas CPUs,
[13:23 - 13:23] o meu gráfico
[13:23 - 13:24] no Power Trainer
[13:24 - 13:24] lá de Stats,
[13:25 - 13:26] em vez de ser 100%,
[13:26 - 13:27] vai ser 200%,
[13:27 - 13:28] porque ele vai usar
[13:28 - 13:30] 100% de uma CPU
[13:30 - 13:31] e mais X de outra.
[13:31 - 13:31] Então,
[13:32 - 13:32] quanto mais CPUs
[13:32 - 13:33] você der aqui,
[13:33 - 13:34] você tem que adaptar
[13:34 - 13:35] lá a sua visão de gráfico.
[13:35 - 13:36] Com uma CPU,
[13:36 - 13:37] o máximo é 100%,
[13:37 - 13:39] com duas o máximo é 200%,
[13:39 - 13:41] com três o máximo é 300%,
[13:41 - 13:41] por aí vai.
[13:42 - 13:43] E a memória aqui, pessoal,
[13:43 - 13:44] é um número inteiro
[13:44 - 13:45] em megabytes, tá?
[13:46 - 13:46] Então,
[13:46 - 13:46] eu vim aqui, pessoal,
[13:47 - 13:48] mudei ou a versão,
[13:48 - 13:49] ou então eu mudei aqui
[13:49 - 13:51] o CPU e memória
[13:51 - 13:51] do meu Redis,
[13:52 - 13:52] eu vou vir aqui
[13:52 - 13:53] no meu Portainer,
[13:53 - 13:54] eu vou escolher
[13:54 - 13:55] o meu Redis,
[13:55 - 13:56] eu vou selecionar ele
[13:56 - 13:57] e vou colar.
[13:58 - 13:59] E eu vou vir aqui,
[13:59 - 13:59] então,
[13:59 - 14:00] e apertar o botão
[14:00 - 14:01] Prune Services
[14:01 - 14:02] para ele limpar
[14:02 - 14:03] a sujeira ali
[14:03 - 14:05] e caso você queira
[14:05 - 14:05] fazer um download,
[14:06 - 14:07] então no nosso caso
[14:07 - 14:08] eu estou usando o 7.2 só.
[14:09 - 14:09] Então,
[14:09 - 14:10] vamos supor que saiu
[14:10 - 14:11] o 7.2.4,
[14:12 - 14:13] ele vai fazer o download
[14:13 - 14:15] dessa pequena versão
[14:15 - 14:15] e vai rodar.
[14:16 - 14:17] Dificilmente quebra,
[14:17 - 14:17] pessoal,
[14:17 - 14:18] quando muda
[14:18 - 14:19] essa versão assim, tá?
[14:20 - 14:21] Você não pode
[14:21 - 14:21] correr o risco
[14:21 - 14:23] de ter um upgrade major,
[14:23 - 14:24] de sair do 7 para o 8,
[14:25 - 14:25] aí quebra, tá?
[14:25 - 14:26] Então,
[14:26 - 14:27] tem que ficar bem esperto
[14:27 - 14:28] em relação a isso daí.
[14:28 - 14:29] Daí o update aqui, pessoal,
[14:29 - 14:31] o meu Redis está rodando então,
[14:31 - 14:32] ele vai matar
[14:32 - 14:33] aquele Redis que está rodando,
[14:33 - 14:35] que está com uma CPU
[14:35 - 14:36] e vai rodar agora
[14:36 - 14:37] um Redis novo
[14:37 - 14:39] com duas CPUs.
[14:39 - 14:40] É só vir aqui nos logs
[14:40 - 14:41] acompanhar,
[14:41 - 14:43] pronto para acertar a conexão.
[14:43 - 14:44] Maravilhoso, pessoal.
[14:45 - 14:46] Se tiver alguma palavrinha
[14:46 - 14:46] erro ali,
[14:47 - 14:48] vocês tiram um print
[14:48 - 14:49] ou melhor, pessoal,
[14:50 - 14:50] vem aqui no Redis,
[14:51 - 14:52] vem aqui no log.
[14:52 - 14:53] Luiz,
[14:53 - 14:54] estou com problema no Redis,
[14:54 - 14:54] vou reportar lá
[14:54 - 14:56] na Promovem,
[14:56 - 14:56] no nosso fórum.
[14:57 - 14:57] Vem aqui, pessoal,
[14:57 - 14:58] nesse sistema aqui,
[14:59 - 15:00] puxa aqui umas mil linhas,
[15:01 - 15:03] e clica em Download Logs.
[15:03 - 15:04] Você pega esse arquivinho aqui
[15:04 - 15:05] e anexa lá no nosso suporte,
[15:05 - 15:06] vai facilitar muito
[15:06 - 15:07] a nossa vida
[15:07 - 15:08] para ajudar você
[15:08 - 15:09] a identificar os problemas
[15:09 - 15:10] com o seu servidor.
[15:11 - 15:11] Luiz,
[15:11 - 15:12] está rodando tudo certinho,
[15:12 - 15:13] pode vir aqui
[15:13 - 15:13] nesse vermelhinho,
[15:13 - 15:14] apagar ele
[15:14 - 15:15] para ele não ficar
[15:15 - 15:16] ocupando espaço aqui
[15:16 - 15:17] e beleza,
[15:17 - 15:18] está atualizado
[15:18 - 15:19] o seu Redis.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse curso, eu vou mostrar para vocês como instalar e configurar o Redis. O Redis, pessoal, ele é um sistema um pouco diferente. Muita gente chama ele de banco de dados. Em teoria, ele até é um banco de dados, mas ele é um sistema de cache.
Então, por exemplo, o NHN usa o Redis para fazer fila, o Chatwoot usa o Redis, o WordPress acaba usando o Redis também. Diversos sistemas, pessoal, acabam utilizando o Redis aí no dia a dia.
Então, ele é um sistema para otimizar o desempenho do sistema. Então, você, por exemplo, pessoal, vou fazer uma consulta muito grande no banco de dados e é uma consulta grande, repetitiva.
O banco de dados geralmente não faz cache disso. Então, eu coloco o Redis na frente dele para eu poder consultar o Redis. Caso o Redis não tenha resposta, aí sim eu vou no banco de dados e faço uma consulta.
Esse é o modelo padrão de utilizar o Redis e é por isso que a gente tem um grande desempenho e escalabilidade nos sistemas.
Só que, pessoal, o Redis é um sistema extremamente sensível. Extremamente sensível. Ele trava por muito pouco, porque ele roda na memória.
Então, aqui no curso eu vou mostrar para vocês como que a gente vai rodar ele de modo persistente, mas o padrão dele é o seguinte, pessoal, está na memória dele.
Reiniciou o servidor, reiniciou o Redis, autorizou o Redis, perdeu tudo. Ele não salva.
Aqui no nosso curso a gente vai utilizar ele no modo para salvar, ter uma justificativa para isso.
Mas eu quero deixar muito bem claro para vocês, pessoal, e ao longo do curso eu vou mostrar para vocês isso,
que eu gostaria que vocês usassem um Redis para cada aplicação e não usar um Redis compartilhado, vamos dizer assim.
O seu MySQL vai ser compartilhado, o seu Postgres tudo bem ser compartilhado, mas o Redis não,
porque algumas aplicações usam ele de uma maneira, quebram ele de uma maneira que vai ficar enviado para vocês a longo prazo.
Então, observando aqui o comportamento dos alunos, observando os servidores de vocês,
depois, pessoal, de mais de 5 mil instalações ainda para o meu web, eu entendi, resolvi adaptar nesse curso aqui,
essa nova maneira de vocês poderem utilizar o Redis, que ele é fundamental ali,
mas ele é um grande calcanhar de Aquiles na nossa aplicação.
Então, aqui, pessoal, fica tranquilo que ao longo do curso eu vou explicar para vocês
como que vocês vão ter o Redis para o NetChannel, o Redis para o Chatwoot,
vai ficar mais fácil para vocês, vocês fiquem tranquilos em relação a isso.
Aqui, pessoal, o Redis também é uma imagem oficial do Docker,
então ele também não vai ter a barrinha lá no nome dele.
E a gente vai utilizar aqui, pessoal, a versão, cadê aqui a versão do Redis?
7.2.5, tá, pessoal?
Então, olha só, Redis 7.2.5.
Essa daqui, pessoal, é claro que eu vou usar aqui a versão Alpine,
porque ela é uma versão bem mais levinha, né?
Então, pode ver aqui, pessoal, a versão 7.2.5, baseada no Debian,
ela tem 48 MB de tamanho.
A versão 7.2.5 do Alpine tem 15 MB de tamanho.
Então, é bem mais prático aí, ocupa bem menos espaço em disco, né?
Para utilizar essa versão aqui.
Então, pessoal, super simples, super fácil para vocês utilizarem aqui o Redis, tá, pessoal?
Lembrando aquela regra de versionamento.
Eu recomendo que vocês usem uma versão fixa no Redis.
Aqui, pessoal, a gente não vai usar, por exemplo, a versão 7.
Vamos usar aqui a 7.2.5.
Por quê, pessoal?
Porque, às vezes, eles lançam aqui alguns updates e realmente quebra a galera.
Até que dá para utilizar, pessoal, a versão 7.2, vai.
Mas a 7 só não.
Então, vamos usar aqui a versão 7.2.
Então, qualquer update dentro da versão 7.2 vai ser aceitável.
Da 7.2 para a 7.3, vocês que vão decidir aí.
Usa ali o nosso Discord, o nosso suporte, para perguntar se está interessante.
Porque pode ser que quebre alguma coisa, tá, pessoal?
Então, versionar o sistema é muito importante.
Então, eu vou sugerir para vocês aqui a versão 7.2 Alpine,
que é a menor versão aqui, tá?
Para que vocês usem e vocês vão fazendo o upgrade dele conforme necessário.
Mas é muito difícil ter um sistema, pessoal, que precisa de uma versão específica do Redis.
Aqui na versão 7.
Futuramente, vai sair a versão 8 do Redis, que vai mudar algumas coisas.
Então, a gente vai ficar um bom tempo aqui compatível com o Redis 7 ainda, tá?
Mas lá no futuro, quando for necessário fazer o upgrade para o 8 e os sistemas se adaptarem ao Redis 8,
a gente vai fazer esse upgrade também.
Mas por enquanto, pessoal, vamos utilizar aqui a versão 7.2 do Redis.
Pessoal, deixei o Redis mastigadinho para vocês.
Então, aqui no download da aula tem o Redis para vocês poderem fazer o download do stack dele, tá?
Então, eu vou abrir aqui o stack para repassar com vocês aqui.
Pessoal, aqui no service vai ter essa diferença que eu falei para vocês, né?
Então, por exemplo, eu vou configurar aqui o Redis NHN.
Quando chegar lá no curso do NHN, eu vou mostrar para vocês como que vocês vão fazer isso daqui.
Mas a gente vai ter vários serviços do Redis no nosso Army, tá?
Então, eu vou separar um Redis para cada aplicação para ficar mais fácil para vocês
e vocês não terem uma aplicação impactando na outra, tá?
A gente notou isso aí recentemente, as aplicações estão cada vez mais agressivas no uso do Redis
e acabou que compartilhar ele não foi uma boa ideia.
Então, vamos ter um Redis por aplicação.
Então, quando a gente for instalar o NHN, a gente vai rodar um Redis para ele.
Quando a gente for instalar o ChatWoot, a gente vai rodar um Redis para ele
e assim fica muito mais seguro para vocês, tá?
Então, eu vou usar aqui a imagem Redis 2.7.2 Alpine.
A gente viu ali, né? No Docker Hub dele.
7.2 Alpine. É uma margenzinha pequena, 15 MB de tamanho.
Então, é um sistema bem compacto, tá, pessoal?
Aqui, pessoal, no Command, tem uma opção interessante para vocês, tá?
Eu vou rodar o Redis sem senha.
Por quê, pessoal? Porque eu não preciso colocar a senha nele
porque ele não vai ser exposto para a internet.
Luiz, mas não é perigoso?
Não, pessoal, porque eu vou ter o Firewall fechado
e eu vou ter a rede do Docker fechada também.
Eu não vou nem expor a porta dele.
Ah, Luiz, mas eu queria rodar ele com senha.
Eu queria acessar ele remotamente.
Pessoal, eu não vou nem mostrar como é que acessa remotamente
porque não tem motivo nenhum para você acessar, por enquanto, o Redis remotamente.
Então, não faz nem parte do escopo do nosso curso.
Mas caso você queira rodar o Redis com senha,
é só você comentar esse comandinho aqui
e descomenta esse de baixo.
Esse de baixo vai ter aqui o Requiry Pass.
Você vai vir aqui e vai digitar a senha que você quer para o seu Redis, tá, pessoal?
Mas lembrando, não vou ter acesso externo a ele.
Então, eu não precisaria nem colocar uma senha nele, tá?
Então, de novo, né?
Fica a seu critério.
Caso você for expor a porta para acessar um Redis remoto,
aí tem que ter senha.
Firewall e senha, tá, pessoal?
Aqui, né, ele vai rodando dentro da minha rede Network Swarm Public.
Tudo ok também por aqui.
Nada de novo, né?
Para que todas as aplicações possam enxergar esse Redis.
Eu vou configurar aqui, pessoal, para não estar com a porta exposta.
É o padrão, mas eu vou deixar para vocês.
Caso você queira expor a porta do Redis,
aplicar o Firewall e usar esse comand aqui, ó,
que vai ter a opção de senha.
Ah, voltando aqui no comand, pessoal.
Então, essa opção aqui, ó, que é o Append Only,
que é por isso que eu vou usar um volume aqui, ó.
Por quê, pessoal?
Porque o Redis, sem essa opção Append Only,
ele literalmente salva esse banco de dados na memória RAM.
Se você reiniciar o seu servidor,
você vai perder esse banco de dados.
Você vai perder a memória RAM do Redis.
E aí você perde os dados que estão ali.
Mas no caso, por exemplo, do NHN, não convém.
Porque o NHN vai armazenar a fila dele no Redis.
Então, eu não posso perder essa fila do NHN.
Por isso que eu vou deixar esse Append Only aqui, tá?
O mesmo vale para o ChatUlt.
Então, caso você tenha alguma aplicação que não precisa de informações persistentes,
você até poderia resolver remover esse Append Only.
No nosso caso aqui, ó, para o ChatUlt e para o NHN,
eu preciso ter esse Append Only.
E eu vou salvar aqui nesse RedisData os dados do meu...
Esse banco de dados do Redis.
Então, ele fica na memória e também fica no disco.
Caso reinicie o servidor, ele vai carregar esse arquivo do disco na memória
e continua utilizando na memória.
Pessoal, eu declarei um volume aqui.
Então, eu tenho que vir aqui embaixo e redeclarar esse volume.
RedisData.
external true.
O name RedisData.
O mesmo vale para a minha rede, Network Swarm Public.
Então, está lá em cima no stack.
Está aqui embaixo também, tá?
No deploy dele, pessoal, ele também não é replicado, tá bom?
E no caso do Redis, pessoal, vamos rodar ele lá, né?
Vamos rodar ele naquele node nosso, que é o nosso banco de dados.
Então, o node role, eu vou comentar aqui o node role
e eu vou descomentar aqui, então, o node hostname igual banco de dados 01.
Então, se eu for no meu Swarm aqui, eu vou ver aqui no meu Swarm
que eu tenho esse banco, né?
Esse servidor, que é o meu banco de dados 01.
Eu vou rodar o meu Redis lá.
Por quê?
Porque é uma máquina mais estável.
Eu vou mexer muito pouco nessa máquina aí
e ela tem bastante espaço em disco, a memória para ela
só para rodar ali os bancos de dados, né?
Então, vai ficar mais fácil ali.
Pessoal, o Redis, eu vou liberar um pouquinho mais de recursos.
para ele.
Então, eu vou dar uma CPU só por enquanto,
mas eu vou começar com 2 GB de memória.
Por quê, pessoal?
Por esse comportamento dele, ele salvar tudo na RAM.
Então, 1 GB é pouco para ele.
Então, eu vou colocar 2 GB de memória para o Redis
para ficar mais equilibrado ali, para ele poder ter bastante espaço.
2 GB, pessoal, é bastante para ele, tá?
Então, vai dar para salvar bastante coisa aí
e não vai usar esses 2 GB.
O problema, pessoal, é se ele tentar salvar alguma coisa
e não ter espaço.
Aí, pessoal, é um Deus nos acuda.
ele corrompe o banco de dados.
Nossa, é um transtorno só.
Tá bom?
Então, vamos começar a brincadeira com o Redis
com 2 GB e uma CPU para ficar tudo ok.
Então, aqui, pessoal, no seu Redis,
basicamente, não precisaria nem mudar nada.
Caso você queira rodar esse padrão aqui,
tá bom demais.
Você só vai mudar aqui mesmo, né?
Aonde você vai querer rodar ele, se vai rodar no seu manager,
se vai rodar no seu banco de dados e qual que é o nome do seu servidor aí
que você quer rodar o Redis, tá, pessoal?
Lembrando que ele é uma aplicação muito importante, crucial
e ela é chatinha de manter.
Então, vamos deixar uma máquina mais quietinha, uma maquinazinha mais forte
para que ela não atrapalhe o seu dia a dia aí.
E caso você queira, só definir uma senha aqui para o seu Redis.
Uma vez que você configurou já o seu stack do Redis,
eu vou copiar ele
e eu vou vir aqui no meu Portainer, no menu Stacks,
adicionar stack
e eu vou colar aqui o meu stack do Redis
e eu vou criar esse nome, então, tá, pessoal?
Lembrando, tá, gente?
Estou fazendo aqui só formalmente.
Quando eu for instalar o NHN
e quando for instalar o ChatUlt,
a gente vai criar um Redis só para eles, tá?
Aqui é só para conseguir aqui o padrão do curso
de mostrar como é que faz um deploy de Redis no servidor.
Vim aqui, pessoal,
eu nomeei o meu stack para Redis,
o meu serviço também se chama Redis.
Eu vou desabilitar aqui
e vou dar um deploy nele.
Ele vai rodar esse Redis lá no meu servidor.
Como ele é muito pequeno,
às vezes não dá nem tempo de vir aqui, ó.
Já está running já,
porque como ele é muito pequenininho,
é 15 megazinho,
ele já baixou e já rodou lá
antes de eu abrir aqui a tela de serviço,
mas ele fica como um preparing aqui
até ele efetivamente ser executado.
Luiz, está rodando meu Redis.
Você vai clicar aqui no seu Redis.
Aqui em Logs,
você vai poder acompanhar o log.
Então, pessoal,
a aplicação não subiu?
Primeiro lugar para você olhar o seu Redis.
Vem aqui e vê
se o seu Redis está bonitinho,
não tem nenhum Redis vermelhinho ali.
Ah, Luiz,
tem um Redis vermelhinho.
abre o log dele e verifica.
Tem que estar aqui, pessoal.
Para o seu Redis estar saudável,
tem que estar aqui, ó.
Pronto para receber conexões.
Fez isso, pessoal.
O seu Redis está saudável,
está tudo certo ali com o seu Redis.
É só você seguir o jogo aí, tá?
Então, isso aqui é importante
para vocês entenderem.
Então, basicamente, pessoal,
é isso.
Luiz, eu posso vir aqui
e acompanhar o log.
E eu posso também, pessoal,
acompanhar os stats.
Então, isso aqui é importantíssimo.
conforme as suas aplicações
forem funcionando,
você vai vir aqui,
vai ver
quanto está usando de memória
do meu Redis.
Quanto está usando de CPU
do meu Redis.
Você viu aqui, pessoal,
que está batendo ali.
Eu coloquei 2 gigas.
Está perto de 2 gigas,
já faz um upgrade
para mais memória
aqui para o seu Redis.
CPU,
deu uma CPU,
está perto de 100%,
já faz um update
também ali de memória
de CPU para o seu Redis,
tá, pessoal?
Então, é um sisteminha
super simples de rodar, tá?
Crucial para o sistema,
ele é muito importante
e tem que ter bastante cuidado
no gerenciamento dele.
Em algum momento, pessoal,
você vai querer fazer
um update do seu Redis.
Então, eu vou vir aqui
no meu stack,
vamos supor que saia
uma versão nova
e você vai querer vir aqui,
mas comentei com vocês
que é mais difícil
acontecer isso, tá?
Mas o update mais comum
que vocês podem fazer
é efetivamente vir aqui
e liberar mais recursos
para ele.
Ou o CPU.
CPU, pessoal,
pode ser 1.5,
pode ser 2.
Lembrando, pessoal,
quando eu colocar
duas CPUs,
o meu gráfico
no Power Trainer
lá de Stats,
em vez de ser 100%,
vai ser 200%,
porque ele vai usar
100% de uma CPU
e mais X de outra.
Então,
quanto mais CPUs
você der aqui,
você tem que adaptar
lá a sua visão de gráfico.
Com uma CPU,
o máximo é 100%,
com duas o máximo é 200%,
com três o máximo é 300%,
por aí vai.
E a memória aqui, pessoal,
é um número inteiro
em megabytes, tá?
Então,
eu vim aqui, pessoal,
mudei ou a versão,
ou então eu mudei aqui
o CPU e memória
do meu Redis,
eu vou vir aqui
no meu Portainer,
eu vou escolher
o meu Redis,
eu vou selecionar ele
e vou colar.
E eu vou vir aqui,
então,
e apertar o botão
Prune Services
para ele limpar
a sujeira ali
e caso você queira
fazer um download,
então no nosso caso
eu estou usando o 7.2 só.
Então,
vamos supor que saiu
o 7.2.4,
ele vai fazer o download
dessa pequena versão
e vai rodar.
Dificilmente quebra,
pessoal,
quando muda
essa versão assim, tá?
Você não pode
correr o risco
de ter um upgrade major,
de sair do 7 para o 8,
aí quebra, tá?
Então,
tem que ficar bem esperto
em relação a isso daí.
Daí o update aqui, pessoal,
o meu Redis está rodando então,
ele vai matar
aquele Redis que está rodando,
que está com uma CPU
e vai rodar agora
um Redis novo
com duas CPUs.
É só vir aqui nos logs
acompanhar,
pronto para acertar a conexão.
Maravilhoso, pessoal.
Se tiver alguma palavrinha
erro ali,
vocês tiram um print
ou melhor, pessoal,
vem aqui no Redis,
vem aqui no log.
Luiz,
estou com problema no Redis,
vou reportar lá
na Promovem,
no nosso fórum.
Vem aqui, pessoal,
nesse sistema aqui,
puxa aqui umas mil linhas,
e clica em Download Logs.
Você pega esse arquivinho aqui
e anexa lá no nosso suporte,
vai facilitar muito
a nossa vida
para ajudar você
a identificar os problemas
com o seu servidor.
Luiz,
está rodando tudo certinho,
pode vir aqui
nesse vermelhinho,
apagar ele
para ele não ficar
ocupando espaço aqui
e beleza,
está atualizado
o seu Redis.
