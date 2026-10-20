---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F058"
message_id: 60
tamanho_mb: 163.05
atualizado: 2026-10-19
---

# #F058 19. Instalação do MongoDB

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `163.05 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Olá, nesse curso eu vou mostrar para vocês como instalar e configurar o MongoDB. Pessoal, o MongoDB é um banco de dados opcional aqui no nosso curso.
[00:12 - 00:22] Você vai utilizar ele, caso você queira, com a Evolution API e eu recomendo muito que vocês usem a Evolution API com o MongoDB e também, pessoal, no N8N.
[00:23 - 00:29] Mas, Luiz, não vou usar Evolution, não vou usar N8N, então não precisaria do MongoDB, tá, pessoal?
[00:29 - 00:33] A gente vai usar ele com esses dois sistemas, tá? Evolution e N8N.
[00:34 - 00:42] Caso você não queira usar o N8N com o MongoDB ou você não vai usar Evolution, então pode pular aqui a configuração do MongoDB.
[00:43 - 00:47] Pessoal, é um banco de dados bem diferente, né? Ele é um banco de dados no SQL.
[00:48 - 00:56] Então, para o nosso universo no code, ele é perfeito, né? De todos os bancos de dados que a gente vai manipular aqui, a gente vai manipular muito post-gris, né?
[00:56 - 01:04] O MongoDB, eu acho que é o mais amigável para quem está começando, dando os primeiros passos ali, com certeza é um banco de dados mais indicado
[01:04 - 01:10] para você poder montar o seu sistema, salvar informações, até mesmo trabalhar como uma espécie de cache.
[01:11 - 01:15] Então, pessoal, vale muito a pena. Eu recomendo que você faça aqui nossos cursos de MongoDB.
[01:16 - 01:23] Recomendo também que você faça esse curso para aprender a instalar e configurar ele, porque vai ajudar bastante você no seu dia a dia.
[01:24 - 01:29] Pessoal, aqui no MongoDB, o MongoDB, ele tem uma imagem oficial também do Docker.
[01:29 - 01:33] Então, como vocês podem ver aqui, né? Ele está disponível aqui oficialmente.
[01:34 - 01:37] E você vai poder, no nosso curso, que a gente vai utilizar a versão 7.
[01:38 - 01:42] O MongoDB, pessoal, ele está, avisa aí, de lançar a versão 8.
[01:42 - 01:49] Ainda está em beta, tá? Mas, mesmo assim, a gente vai utilizar por um bom tempo a versão 7 ainda, tá bom?
[01:49 - 01:55] Então, Luiz, está saindo 8, mas a gente vai ficar com a 7, porque é a versão mais estável, mais testada,
[01:55 - 02:02] e é a versão que é compatível com os sistemas que nós usamos aqui na promovo app, tá, pessoal?
[02:02 - 02:08] Então, assim que sair a versão 8 e eu fizer os testes, eu volto aqui, atualizo o curso e aviso vocês, tá?
[02:08 - 02:14] De novo, pessoal, no nosso caso aqui do MongoDB, a gente vai usar aquela regrinha de fixar a imagem.
[02:14 - 02:16] Quer ver? Vamos achar aqui a imagem 7 para vocês verem.
[02:17 - 02:23] Então, a imagem 7, a versão aqui, 7.0.9, olha lá.
[02:24 - 02:28] Então, pessoal, a gente vai usar aqui a versão base, a versão 7 do Mongo.
[02:28 - 02:34] Por quê, pessoal? Porque toda mudança que tiver na versão 7, eu aceito receber o update.
[02:34 - 02:37] Eu não vou poder migrar do 7 para o 8 direto, tá?
[02:37 - 02:39] Também não posso mudar do 7 para o 6, tá bom?
[02:39 - 02:46] Então, fixando a versão 7, qualquer versão dentro dessa versão 7, eu aceito, eu topo,
[02:47 - 02:53] que caso eu tenha que fazer um update, caso ele atualize sozinho ali, eu aceito, não vai quebrar nada na minha aplicação.
[02:54 - 02:59] Só não recomendo, pessoal, utilizar a latest, porque em algum momento a latest vai...
[02:59 - 03:02] Hoje é a versão 7, em algum momento a latest vai virar a versão 8.
[03:03 - 03:08] Aí sim pode prejudicar o seu sistema e o andamento do seu sistema, tá?
[03:08 - 03:10] Inclusive prejudicar o seu banco de dados.
[03:10 - 03:13] Então, pessoal, fica bem atento nesses detalhes aí do MongoDB.
[03:15 - 03:23] Pessoal, deixei mastigadinho para vocês aqui, então, o stack do MongoDB, para você poder rodar aí no seu Swarm, tá?
[03:23 - 03:29] Então, está aqui disponível para download, só você baixar esse stack e fazer aqui as modificações necessárias.
[03:30 - 03:32] Pessoal, esse stack aqui, ele é bem simples.
[03:32 - 03:36] O Mongo é um sistema muito simples de configurar, de pouquíssimas configurações.
[03:36 - 03:41] É bom, né? Porque é um banco de dados extremamente poderoso, assim como o Postgre, como o MySQL.
[03:41 - 03:47] E vocês viram também no Postgre, no MySQL, que eles também não são complexos de configuração, né?
[03:47 - 03:49] Eu, particularmente, gosto muito disso, né?
[03:49 - 03:51] Então, aqui, pessoal, o que tem que fazer?
[03:51 - 03:55] No nosso stack, eu vou ter aqui o nosso MongoDB, o nome do nosso serviço.
[03:55 - 03:56] Então, internamente, vai ser assim.
[03:57 - 04:00] Quando você for configurar a Evolution, o hostname vai ser MongoDB.
[04:01 - 04:05] Quando você for conectar ele no NATN, o hostname vai ser MongoDB.
[04:06 - 04:08] Porque dentro do Docker, só para fixar, né, pessoal?
[04:08 - 04:11] Dentro do Docker, o hostname é o nome do serviço, tá?
[04:11 - 04:15] A imagem, então, eu vou usar a versão 7.
[04:15 - 04:16] Já falei com vocês aqui, então, né?
[04:16 - 04:18] Que eu vou forçar aqui a versão 7.
[04:18 - 04:23] Qualquer outra versão que sair dentro desse universo da versão 7,
[04:24 - 04:25] está compatível com o meu sistema.
[04:25 - 04:26] Não tem problema.
[04:26 - 04:28] Vai ter a 7.1, .2, .3, .4.
[04:29 - 04:29] Beleza, pessoal.
[04:30 - 04:32] O que eu não recomendo aqui é que vocês usem o 8 ainda.
[04:32 - 04:36] E também não usem o latest, porque hoje o latest é 7.
[04:36 - 04:40] Amanhã o latest pode virar 8 e atrapalha vocês, tá?
[04:40 - 04:44] Aqui, pessoal, no command, a gente vai rodar aqui, então, o MongoDB,
[04:45 - 04:47] que é o executável do MongoDB.
[04:47 - 04:50] E a gente passa um parâmetro para ele, pessoal, que é a porta.
[04:51 - 04:54] 27017, que é a porta padrão do MongoDB.
[04:55 - 04:57] Luiz, posso rodar o MongoDB em outra porta?
[04:58 - 04:58] Pode, pessoal.
[04:58 - 05:01] É só você vir aqui e trocar esse porte aqui
[05:01 - 05:05] e trocar também a porta que você vai deixar exposta aqui embaixo, tá?
[05:05 - 05:09] Então, assim, você poderia rodar o seu MongoDB em outra porta, tá bom?
[05:09 - 05:13] Pessoal, o nosso MongoDB vai ficar na nossa network Swarm Public.
[05:13 - 05:15] Então, é a nossa rede interna aqui do nosso curso
[05:15 - 05:19] para que todas as aplicações possam enxergar esse MongoDB.
[05:20 - 05:23] E no caso, né, pessoal, ele está com a porta exposta,
[05:23 - 05:25] está com a porta publicada,
[05:25 - 05:27] porque eu vou querer fazer um acesso remoto dele,
[05:28 - 05:31] com certeza vocês vão querer fazer algum tipo de acesso remoto deles.
[05:32 - 05:33] Lembrando sempre, pessoal,
[05:34 - 05:36] por padrão, você não publica a porta.
[05:37 - 05:38] Aí ele está protegido.
[05:38 - 05:40] Caso você publique a porta,
[05:41 - 05:42] tem que criar uma regrinha de firewall.
[05:43 - 05:46] Lá no curso de firewall está lá a porta do MongoDB
[05:46 - 05:49] que vocês têm que deixar configurado aí
[05:49 - 05:53] para as suas máquinas e para o seu IP da sua máquina
[05:53 - 05:57] e qualquer outro IP que venha acessar o seu MongoDB, tá, pessoal?
[05:57 - 06:00] Mas, de novo, está publicado aqui, está exposto,
[06:00 - 06:01] porque eu estou acreditando,
[06:01 - 06:04] estou confiando em vocês que vocês estão configurando um firewall
[06:04 - 06:06] para proteger essa porta aí, tá?
[06:07 - 06:09] Pessoal, o MongoDB tem dois volumes.
[06:09 - 06:10] Olha que legal, né?
[06:10 - 06:12] Então, geralmente tem um volume só para fazer isso, né?
[06:12 - 06:16] Então, aqui, ó, ele vai ter esse MongoDB data.
[06:17 - 06:20] É aqui que ficam efetivamente os dados do MongoDB, tá?
[06:20 - 06:21] E aqui embaixo tem o configDB,
[06:22 - 06:24] que são informações de autenticação, tudo.
[06:24 - 06:27] Então, no universo do MongoDB, isso aí fica separado, né?
[06:27 - 06:30] Então, eu tenho dois volumes nesse meu swarm.
[06:30 - 06:33] Sendo assim, pessoal, aqui embaixo, ó, eu vou ter dois volumes.
[06:34 - 06:39] Aquele padrãozinho, ó, MongoDB data, o name vai ser o mesmo, external true.
[06:39 - 06:45] E o MongoDB configDB, o name vai ser a mesma coisa do volume e o external true também, tá?
[06:45 - 06:51] Luiz, se eu renomear aqui, se você renomear aqui, tem que renomear aqui embaixo também, tá, pessoal?
[06:51 - 06:52] Simples assim.
[06:53 - 06:55] E aí, a gente chega nas variáveis de ambiente.
[06:55 - 06:58] Quatro variáveis de ambiente só, aqui do MongoDB.
[06:59 - 07:02] No caso do MongoDB, pessoal, você pode configurar um usuário padrão.
[07:02 - 07:06] Então, no MySQL, é o root no postgris.
[07:06 - 07:11] É o postgris aqui no MongoDB, você pode especificar um usuário que você queira.
[07:11 - 07:15] Então, você pode chamar de MongoDB, você pode pôr algum outro nome de usuário.
[07:16 - 07:22] Só não recomendo, pessoal, nem no nome do usuário e nem na senha, colocar caracteres especiais, tudo.
[07:22 - 07:26] Faz uma senha longa, faz o nome de usuário longo, vai ser mais seguro para vocês.
[07:26 - 07:34] Eu vou deixar um link para vocês aqui, de um sistema para vocês poderem gerar ali o seu nome de usuário e a sua senha também, tá?
[07:34 - 07:39] Aqui, pessoal, tem duas permissões que tem que configurar, que são específicas para o Docker.
[07:40 - 07:45] Então, o meu PYD e o meu PGID, eu tenho que pôr o número 1000.
[07:45 - 07:51] Então, eu estou fixando ali o número 1000, que é um usuário do Linux, tá?
[07:51 - 07:58] Para que sempre que eu criar e recriar o meu container, eu tenha as mesmas permissões para os arquivos.
[07:58 - 08:02] Porque o MongoDB, pessoal, ele salva tudo em arquivos no seu servidor.
[08:03 - 08:08] Então, é um banco um pouco diferente do Postgre, do MySquery, que fazem outro tipo de gerenciamento desses arquivos.
[08:09 - 08:14] No caso do MongoDB, eu preciso configurar essas duas variáveis aqui, sempre com o valor 1000.
[08:15 - 08:21] Pessoal, nesse stack aqui, o que vocês precisam mesmo mexer é o usuário e a senha, basicamente.
[08:21 - 08:24] Então, cria aí um usuário legal, cria uma senha forte também, tá?
[08:25 - 08:29] Aqui no deploy, pessoal, todo banco de dados vai rodar uma única réplica.
[08:29 - 08:32] Então, ele é replicado com uma réplica.
[08:32 - 08:34] E no nosso caso aqui, eu não vou rodar ele no manager.
[08:35 - 08:39] Eu vou rodar ele no nosso banco de dados 01.
[08:39 - 08:41] Então, eu vou rodar ele nesse banco aqui.
[08:42 - 08:47] Porque é nesse sistema, nesse item do meu swarm, que eu vou rodar o nosso banco de dados.
[08:47 - 08:54] Pessoal, eu vou definir aqui uma CPU e 1 GB de memória de início para o nosso MongoDB.
[08:54 - 09:01] Caso necessário, você vai adequando, você vai fazendo esse update aqui de recursos do nosso MongoDB
[09:01 - 09:03] para você oferecer mais recursos.
[09:03 - 09:07] Mas é um ótimo ponto de partida eu ter aqui 1 GB e uma CPU.
[09:08 - 09:08] Tá bom demais, pessoal.
[09:08 - 09:11] Para o nosso dia a dia aqui, tá bom demais daqui.
[09:11 - 09:15] Caso necessário, aí eu recomendo que vocês façam esse update.
[09:16 - 09:21] Pessoal, agora que eu já configurei aqui o meu stack, defini ali o usuário, senha, tudo
[09:21 - 09:26] aqui do meu MongoDB, eu vou fazer o deploy dele lá no nosso servidor.
[09:26 - 09:27] Então, eu vou copiar esse stack.
[09:28 - 09:32] Lembrando sempre, pessoal, edita na sua máquina e envia uma cópia para o servidor.
[09:32 - 09:34] Eu vou abrir aqui o meu portainer.
[09:34 - 09:36] Eu vou vir em stacks, adicionar stack.
[09:37 - 09:40] Eu vou colar aqui o stack do MongoDB.
[09:42 - 09:43] Eu vou por aqui em cima, MongoDB.
[09:43 - 09:46] E pessoal, basicamente é isso.
[09:46 - 09:49] Para você poder fazer o deploy da aplicação.
[09:49 - 09:53] Então, eu vou vir aqui e eu vou fazer o deploy do stack.
[09:53 - 09:56] Pode ver, stack publicado com sucesso.
[09:57 - 09:59] O MongoDB é bem rapidinho também.
[10:00 - 10:01] Está com o Preparing.
[10:01 - 10:03] Deu tempo de olhar aqui o Preparing com vocês.
[10:04 - 10:07] Ele está baixando a imagem lá no nosso servidor Banco de Dados 01.
[10:08 - 10:09] Então, vai colocar lá a aplicação.
[10:09 - 10:12] Vai ficar nesse servidor aí o meu Banco de Dados.
[10:12 - 10:15] Assim que terminar de rodar, ele vai começar como Running.
[10:16 - 10:16] Está como Running.
[10:17 - 10:21] Significa que está pronto, está rodando o meu MongoDB.
[10:21 - 10:25] Eu posso clicar nele, pessoal, aqui no MongoDB e acessar aqui os logs.
[10:25 - 10:25] Olha lá.
[10:26 - 10:29] Então, eu posso vir aqui, acessar os logs do MongoDB.
[10:30 - 10:32] Vocês vão ver que ele é bem verboso.
[10:32 - 10:34] Ele escreve bastante coisa aqui no log, tá, pessoal?
[10:34 - 10:35] Mas, basicamente, é o seguinte.
[10:35 - 10:37] Está como Running, está rodando.
[10:37 - 10:39] Dificilmente vocês vão ter um problema aí com o MongoDB.
[10:40 - 10:42] A não ser, é claro, um problema de espaço em disco, né?
[10:43 - 10:46] Mas, ele é um sistema bem estável, bem tranquilo de observar.
[10:47 - 10:49] Luiz, como que eu sei que eu tenho que fazer um update nele?
[10:49 - 10:50] Vamos olhar aqui o Stats, pessoal.
[10:50 - 10:56] Aqui em Stats, vocês vão poder acompanhar o consumo de memória e de CPU do MongoDB.
[10:56 - 10:58] Então, eu coloquei 1 GB de memória.
[10:58 - 11:02] Então, a memória chegou aqui a 1024, é hora de fazer um update.
[11:03 - 11:04] Eu coloquei uma CPU.
[11:04 - 11:08] Chegou a 100%, é hora de vir aqui e colocar mais um pouquinho de CPU, tá?
[11:09 - 11:14] Além disso, pessoal, eu venho aqui, ó, no console, você vai poder se conectar no console do MongoDB.
[11:15 - 11:18] Ele tem aqui o Bash, então é só conectar aqui, ó.
[11:18 - 11:25] Você vai ter acesso ao console do MongoDB para poder rodar ali algum comando, fazer alguma manutenção.
[11:26 - 11:29] Bem simples e bem fácil de trabalhar com o MongoDB.
[11:29 - 11:31] E o deploy dele, pessoal, é bem rápido.
[11:32 - 11:37] Pessoal, em algum momento vocês vão precisar fazer algum tipo de update aqui no MongoDB.
[11:38 - 11:40] Então, de novo, né?
[11:40 - 11:48] Geralmente, vocês não vão fazer um update de versão, a não ser que vocês estejam plenamente conscientes dos riscos que vocês correm aqui, né?
[11:48 - 11:56] Então, vamos supor que quando sair a versão 8 e for compatível essa migração, beleza, eu vim aqui e mudar o MongoDB para a versão 8, né?
[11:56 - 11:58] Mas, por enquanto, ainda não é.
[11:58 - 12:00] Então, por enquanto, vamos ficar na 7.
[12:00 - 12:05] Mas vai ser mais comum, pessoal, vocês virem aqui e modificar os limites de recurso.
[12:06 - 12:13] Então, aqui, por exemplo, eu dei uma CPU, eu posso pôr 1.5, eu posso pôr 1.25, eu posso pôr 2, 2.1.
[12:13 - 12:17] Então, você pode pôr 1 número fracionado aqui de CPU, né?
[12:17 - 12:19] Já a memória é um número inteiro.
[12:19 - 12:23] Então, aqui, por exemplo, eu posso pôr 2 GB, né?
[12:23 - 12:25] 2.048 MB de memória.
[12:25 - 12:29] Então, aqui eu fiz, efetivamente, um update aqui no meu stack, né?
[12:29 - 12:34] Vocês vão copiar esse stack e vão colar ele aqui no porteiro.
[12:34 - 12:41] Então, vocês vão achar aqui o stack do MongoDB, editor, vocês vão apagar o stack que está lá e vão colar esse atualizado no lugar, tá?
[12:41 - 12:45] Vamos marcar aqui a opção de pruning para ele poder limpar os itens que estão disponíveis lá.
[12:46 - 12:51] E caso você não queira fazer um update de versão, você não marca a opção repull.
[12:51 - 12:55] Caso você queira fazer um update de versão, lembrando que no nosso caso aqui, né?
[12:55 - 12:59] Ainda dentro da versão 7, então são updates compatíveis.
[13:00 - 13:03] Então, você vai poder apertar aquela opção de repull ali, tá?
[13:03 - 13:04] Ele vai fazer o quê?
[13:04 - 13:10] Ele vai lá, ó, vai matar lá o MongoDB que está rodando o nosso banco de dados 0.1 e vai instanciar outro.
[13:10 - 13:14] Dessa vez, agora, com suporte a duas CPUs e 2 GB de memória.
[13:14 - 13:18] Então, eu tenho muito mais recursos no meu MongoDB.
[13:18 - 13:22] Abri aqui, pessoal, olhei os logs, tudo certinho, tudo em dia.
[13:22 - 13:26] Então, eu posso vir aqui e remover esse que está vermelhinho ali, ó.
[13:26 - 13:29] Esse aqui é a versão anterior aqui do meu MongoDB.
[13:29 - 13:32] E, beleza, as aplicações agora voltam a funcionar.
[13:32 - 13:34] O meu MongoDB, ele está atualizado.
[13:34 - 13:37] Então, pessoal, é muito comum vocês fazerem isso, tá?
[13:37 - 13:41] Sempre lembrando, né, pessoal, de acompanhar aqui esses stats,
[13:42 - 13:46] porque são esses stats que geralmente vão levar você a fazer algum tipo de update.
[13:46 - 13:48] Então, agora, por exemplo, ó, eu estou com 2 GB.
[13:49 - 13:52] Eu estou usando o 180, que é o mínimo que ele vai utilizar ali.
[13:52 - 13:54] Vai poder chegar até 2048.
[13:54 - 13:56] E eu dei duas CPUs.
[13:56 - 13:58] Então, vai de 0 a 200%.
[13:58 - 14:02] Uma CPU é 100%, duas CPU 200% e por aí vai, tá?
[14:03 - 14:04] O cálculo é sempre esse.
[14:04 - 14:08] Então, geralmente é isso daqui que vai fazer você atualizar o seu MongoDB.
[14:08 - 14:11] E vocês viram que é bem facinho de fazer isso.
[14:11 - 14:11] Tá?

---

## 📄 Transcrição Integral Contínua

Olá, nesse curso eu vou mostrar para vocês como instalar e configurar o MongoDB. Pessoal, o MongoDB é um banco de dados opcional aqui no nosso curso.
Você vai utilizar ele, caso você queira, com a Evolution API e eu recomendo muito que vocês usem a Evolution API com o MongoDB e também, pessoal, no N8N.
Mas, Luiz, não vou usar Evolution, não vou usar N8N, então não precisaria do MongoDB, tá, pessoal?
A gente vai usar ele com esses dois sistemas, tá? Evolution e N8N.
Caso você não queira usar o N8N com o MongoDB ou você não vai usar Evolution, então pode pular aqui a configuração do MongoDB.
Pessoal, é um banco de dados bem diferente, né? Ele é um banco de dados no SQL.
Então, para o nosso universo no code, ele é perfeito, né? De todos os bancos de dados que a gente vai manipular aqui, a gente vai manipular muito post-gris, né?
O MongoDB, eu acho que é o mais amigável para quem está começando, dando os primeiros passos ali, com certeza é um banco de dados mais indicado
para você poder montar o seu sistema, salvar informações, até mesmo trabalhar como uma espécie de cache.
Então, pessoal, vale muito a pena. Eu recomendo que você faça aqui nossos cursos de MongoDB.
Recomendo também que você faça esse curso para aprender a instalar e configurar ele, porque vai ajudar bastante você no seu dia a dia.
Pessoal, aqui no MongoDB, o MongoDB, ele tem uma imagem oficial também do Docker.
Então, como vocês podem ver aqui, né? Ele está disponível aqui oficialmente.
E você vai poder, no nosso curso, que a gente vai utilizar a versão 7.
O MongoDB, pessoal, ele está, avisa aí, de lançar a versão 8.
Ainda está em beta, tá? Mas, mesmo assim, a gente vai utilizar por um bom tempo a versão 7 ainda, tá bom?
Então, Luiz, está saindo 8, mas a gente vai ficar com a 7, porque é a versão mais estável, mais testada,
e é a versão que é compatível com os sistemas que nós usamos aqui na promovo app, tá, pessoal?
Então, assim que sair a versão 8 e eu fizer os testes, eu volto aqui, atualizo o curso e aviso vocês, tá?
De novo, pessoal, no nosso caso aqui do MongoDB, a gente vai usar aquela regrinha de fixar a imagem.
Quer ver? Vamos achar aqui a imagem 7 para vocês verem.
Então, a imagem 7, a versão aqui, 7.0.9, olha lá.
Então, pessoal, a gente vai usar aqui a versão base, a versão 7 do Mongo.
Por quê, pessoal? Porque toda mudança que tiver na versão 7, eu aceito receber o update.
Eu não vou poder migrar do 7 para o 8 direto, tá?
Também não posso mudar do 7 para o 6, tá bom?
Então, fixando a versão 7, qualquer versão dentro dessa versão 7, eu aceito, eu topo,
que caso eu tenha que fazer um update, caso ele atualize sozinho ali, eu aceito, não vai quebrar nada na minha aplicação.
Só não recomendo, pessoal, utilizar a latest, porque em algum momento a latest vai...
Hoje é a versão 7, em algum momento a latest vai virar a versão 8.
Aí sim pode prejudicar o seu sistema e o andamento do seu sistema, tá?
Inclusive prejudicar o seu banco de dados.
Então, pessoal, fica bem atento nesses detalhes aí do MongoDB.
Pessoal, deixei mastigadinho para vocês aqui, então, o stack do MongoDB, para você poder rodar aí no seu Swarm, tá?
Então, está aqui disponível para download, só você baixar esse stack e fazer aqui as modificações necessárias.
Pessoal, esse stack aqui, ele é bem simples.
O Mongo é um sistema muito simples de configurar, de pouquíssimas configurações.
É bom, né? Porque é um banco de dados extremamente poderoso, assim como o Postgre, como o MySQL.
E vocês viram também no Postgre, no MySQL, que eles também não são complexos de configuração, né?
Eu, particularmente, gosto muito disso, né?
Então, aqui, pessoal, o que tem que fazer?
No nosso stack, eu vou ter aqui o nosso MongoDB, o nome do nosso serviço.
Então, internamente, vai ser assim.
Quando você for configurar a Evolution, o hostname vai ser MongoDB.
Quando você for conectar ele no NATN, o hostname vai ser MongoDB.
Porque dentro do Docker, só para fixar, né, pessoal?
Dentro do Docker, o hostname é o nome do serviço, tá?
A imagem, então, eu vou usar a versão 7.
Já falei com vocês aqui, então, né?
Que eu vou forçar aqui a versão 7.
Qualquer outra versão que sair dentro desse universo da versão 7,
está compatível com o meu sistema.
Não tem problema.
Vai ter a 7.1, .2, .3, .4.
Beleza, pessoal.
O que eu não recomendo aqui é que vocês usem o 8 ainda.
E também não usem o latest, porque hoje o latest é 7.
Amanhã o latest pode virar 8 e atrapalha vocês, tá?
Aqui, pessoal, no command, a gente vai rodar aqui, então, o MongoDB,
que é o executável do MongoDB.
E a gente passa um parâmetro para ele, pessoal, que é a porta.
27017, que é a porta padrão do MongoDB.
Luiz, posso rodar o MongoDB em outra porta?
Pode, pessoal.
É só você vir aqui e trocar esse porte aqui
e trocar também a porta que você vai deixar exposta aqui embaixo, tá?
Então, assim, você poderia rodar o seu MongoDB em outra porta, tá bom?
Pessoal, o nosso MongoDB vai ficar na nossa network Swarm Public.
Então, é a nossa rede interna aqui do nosso curso
para que todas as aplicações possam enxergar esse MongoDB.
E no caso, né, pessoal, ele está com a porta exposta,
está com a porta publicada,
porque eu vou querer fazer um acesso remoto dele,
com certeza vocês vão querer fazer algum tipo de acesso remoto deles.
Lembrando sempre, pessoal,
por padrão, você não publica a porta.
Aí ele está protegido.
Caso você publique a porta,
tem que criar uma regrinha de firewall.
Lá no curso de firewall está lá a porta do MongoDB
que vocês têm que deixar configurado aí
para as suas máquinas e para o seu IP da sua máquina
e qualquer outro IP que venha acessar o seu MongoDB, tá, pessoal?
Mas, de novo, está publicado aqui, está exposto,
porque eu estou acreditando,
estou confiando em vocês que vocês estão configurando um firewall
para proteger essa porta aí, tá?
Pessoal, o MongoDB tem dois volumes.
Olha que legal, né?
Então, geralmente tem um volume só para fazer isso, né?
Então, aqui, ó, ele vai ter esse MongoDB data.
É aqui que ficam efetivamente os dados do MongoDB, tá?
E aqui embaixo tem o configDB,
que são informações de autenticação, tudo.
Então, no universo do MongoDB, isso aí fica separado, né?
Então, eu tenho dois volumes nesse meu swarm.
Sendo assim, pessoal, aqui embaixo, ó, eu vou ter dois volumes.
Aquele padrãozinho, ó, MongoDB data, o name vai ser o mesmo, external true.
E o MongoDB configDB, o name vai ser a mesma coisa do volume e o external true também, tá?
Luiz, se eu renomear aqui, se você renomear aqui, tem que renomear aqui embaixo também, tá, pessoal?
Simples assim.
E aí, a gente chega nas variáveis de ambiente.
Quatro variáveis de ambiente só, aqui do MongoDB.
No caso do MongoDB, pessoal, você pode configurar um usuário padrão.
Então, no MySQL, é o root no postgris.
É o postgris aqui no MongoDB, você pode especificar um usuário que você queira.
Então, você pode chamar de MongoDB, você pode pôr algum outro nome de usuário.
Só não recomendo, pessoal, nem no nome do usuário e nem na senha, colocar caracteres especiais, tudo.
Faz uma senha longa, faz o nome de usuário longo, vai ser mais seguro para vocês.
Eu vou deixar um link para vocês aqui, de um sistema para vocês poderem gerar ali o seu nome de usuário e a sua senha também, tá?
Aqui, pessoal, tem duas permissões que tem que configurar, que são específicas para o Docker.
Então, o meu PYD e o meu PGID, eu tenho que pôr o número 1000.
Então, eu estou fixando ali o número 1000, que é um usuário do Linux, tá?
Para que sempre que eu criar e recriar o meu container, eu tenha as mesmas permissões para os arquivos.
Porque o MongoDB, pessoal, ele salva tudo em arquivos no seu servidor.
Então, é um banco um pouco diferente do Postgre, do MySquery, que fazem outro tipo de gerenciamento desses arquivos.
No caso do MongoDB, eu preciso configurar essas duas variáveis aqui, sempre com o valor 1000.
Pessoal, nesse stack aqui, o que vocês precisam mesmo mexer é o usuário e a senha, basicamente.
Então, cria aí um usuário legal, cria uma senha forte também, tá?
Aqui no deploy, pessoal, todo banco de dados vai rodar uma única réplica.
Então, ele é replicado com uma réplica.
E no nosso caso aqui, eu não vou rodar ele no manager.
Eu vou rodar ele no nosso banco de dados 01.
Então, eu vou rodar ele nesse banco aqui.
Porque é nesse sistema, nesse item do meu swarm, que eu vou rodar o nosso banco de dados.
Pessoal, eu vou definir aqui uma CPU e 1 GB de memória de início para o nosso MongoDB.
Caso necessário, você vai adequando, você vai fazendo esse update aqui de recursos do nosso MongoDB
para você oferecer mais recursos.
Mas é um ótimo ponto de partida eu ter aqui 1 GB e uma CPU.
Tá bom demais, pessoal.
Para o nosso dia a dia aqui, tá bom demais daqui.
Caso necessário, aí eu recomendo que vocês façam esse update.
Pessoal, agora que eu já configurei aqui o meu stack, defini ali o usuário, senha, tudo
aqui do meu MongoDB, eu vou fazer o deploy dele lá no nosso servidor.
Então, eu vou copiar esse stack.
Lembrando sempre, pessoal, edita na sua máquina e envia uma cópia para o servidor.
Eu vou abrir aqui o meu portainer.
Eu vou vir em stacks, adicionar stack.
Eu vou colar aqui o stack do MongoDB.
Eu vou por aqui em cima, MongoDB.
E pessoal, basicamente é isso.
Para você poder fazer o deploy da aplicação.
Então, eu vou vir aqui e eu vou fazer o deploy do stack.
Pode ver, stack publicado com sucesso.
O MongoDB é bem rapidinho também.
Está com o Preparing.
Deu tempo de olhar aqui o Preparing com vocês.
Ele está baixando a imagem lá no nosso servidor Banco de Dados 01.
Então, vai colocar lá a aplicação.
Vai ficar nesse servidor aí o meu Banco de Dados.
Assim que terminar de rodar, ele vai começar como Running.
Está como Running.
Significa que está pronto, está rodando o meu MongoDB.
Eu posso clicar nele, pessoal, aqui no MongoDB e acessar aqui os logs.
Olha lá.
Então, eu posso vir aqui, acessar os logs do MongoDB.
Vocês vão ver que ele é bem verboso.
Ele escreve bastante coisa aqui no log, tá, pessoal?
Mas, basicamente, é o seguinte.
Está como Running, está rodando.
Dificilmente vocês vão ter um problema aí com o MongoDB.
A não ser, é claro, um problema de espaço em disco, né?
Mas, ele é um sistema bem estável, bem tranquilo de observar.
Luiz, como que eu sei que eu tenho que fazer um update nele?
Vamos olhar aqui o Stats, pessoal.
Aqui em Stats, vocês vão poder acompanhar o consumo de memória e de CPU do MongoDB.
Então, eu coloquei 1 GB de memória.
Então, a memória chegou aqui a 1024, é hora de fazer um update.
Eu coloquei uma CPU.
Chegou a 100%, é hora de vir aqui e colocar mais um pouquinho de CPU, tá?
Além disso, pessoal, eu venho aqui, ó, no console, você vai poder se conectar no console do MongoDB.
Ele tem aqui o Bash, então é só conectar aqui, ó.
Você vai ter acesso ao console do MongoDB para poder rodar ali algum comando, fazer alguma manutenção.
Bem simples e bem fácil de trabalhar com o MongoDB.
E o deploy dele, pessoal, é bem rápido.
Pessoal, em algum momento vocês vão precisar fazer algum tipo de update aqui no MongoDB.
Então, de novo, né?
Geralmente, vocês não vão fazer um update de versão, a não ser que vocês estejam plenamente conscientes dos riscos que vocês correm aqui, né?
Então, vamos supor que quando sair a versão 8 e for compatível essa migração, beleza, eu vim aqui e mudar o MongoDB para a versão 8, né?
Mas, por enquanto, ainda não é.
Então, por enquanto, vamos ficar na 7.
Mas vai ser mais comum, pessoal, vocês virem aqui e modificar os limites de recurso.
Então, aqui, por exemplo, eu dei uma CPU, eu posso pôr 1.5, eu posso pôr 1.25, eu posso pôr 2, 2.1.
Então, você pode pôr 1 número fracionado aqui de CPU, né?
Já a memória é um número inteiro.
Então, aqui, por exemplo, eu posso pôr 2 GB, né?
2.048 MB de memória.
Então, aqui eu fiz, efetivamente, um update aqui no meu stack, né?
Vocês vão copiar esse stack e vão colar ele aqui no porteiro.
Então, vocês vão achar aqui o stack do MongoDB, editor, vocês vão apagar o stack que está lá e vão colar esse atualizado no lugar, tá?
Vamos marcar aqui a opção de pruning para ele poder limpar os itens que estão disponíveis lá.
E caso você não queira fazer um update de versão, você não marca a opção repull.
Caso você queira fazer um update de versão, lembrando que no nosso caso aqui, né?
Ainda dentro da versão 7, então são updates compatíveis.
Então, você vai poder apertar aquela opção de repull ali, tá?
Ele vai fazer o quê?
Ele vai lá, ó, vai matar lá o MongoDB que está rodando o nosso banco de dados 0.1 e vai instanciar outro.
Dessa vez, agora, com suporte a duas CPUs e 2 GB de memória.
Então, eu tenho muito mais recursos no meu MongoDB.
Abri aqui, pessoal, olhei os logs, tudo certinho, tudo em dia.
Então, eu posso vir aqui e remover esse que está vermelhinho ali, ó.
Esse aqui é a versão anterior aqui do meu MongoDB.
E, beleza, as aplicações agora voltam a funcionar.
O meu MongoDB, ele está atualizado.
Então, pessoal, é muito comum vocês fazerem isso, tá?
Sempre lembrando, né, pessoal, de acompanhar aqui esses stats,
porque são esses stats que geralmente vão levar você a fazer algum tipo de update.
Então, agora, por exemplo, ó, eu estou com 2 GB.
Eu estou usando o 180, que é o mínimo que ele vai utilizar ali.
Vai poder chegar até 2048.
E eu dei duas CPUs.
Então, vai de 0 a 200%.
Uma CPU é 100%, duas CPU 200% e por aí vai, tá?
O cálculo é sempre esse.
Então, geralmente é isso daqui que vai fazer você atualizar o seu MongoDB.
E vocês viram que é bem facinho de fazer isso.
Tá?
