---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "3. Wordpress"
tag: "#F068"
message_id: 70
tamanho_mb: 64.81
atualizado: 2026-10-19
---

# #F068 29. Visão Geral do Stack do Wordpress

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `3. Wordpress`
- **Tamanho do Arquivo Original:** `64.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:04] E aqui pessoal, tem então aqui o stack do WordPress, tá?
[00:05 - 00:12] Esse stack do WordPress pessoal, ele é bem simples, é um dos stacks mais simples, eu vou comentar para vocês esse stack aqui, tá bom?
[00:12 - 00:25] Mas basicamente, vocês vão alterar aqui algumas variáveis de ambiente, são poucas, mas basicamente é isso, e é bom deixar algumas coisas bem definidas para vocês
[00:25 - 00:34] O primeiro pessoal, o WordPress, ele não é escalável no modelo de réplicas, como vocês vão estar mais habituados aí com os outros sistemas
[00:34 - 00:38] Então você vai rodar um WordPress, uma instância só, tá bom?
[00:38 - 00:41] Então basicamente o que tem de diferente nele é isso
[00:41 - 00:44] Aqui pessoal, a gente vai ter um hostname, né?
[00:44 - 00:48] Então esse hostname aqui, ele vai definir o nome interno do servidor
[00:48 - 00:54] O entry point pessoal, ele vai ser um entry point padrão, que chama entry point SH
[00:54 - 01:00] Cada sistema que vocês forem utilizar, ele deve ter um entry point e também deve ter um command
[01:00 - 01:06] Aqui pelo command, vocês podem ver que nesse caso do WordPress aqui, eu vou usar o Apache, tá?
[01:07 - 01:09] Porque é o servidor web padrão dele
[01:09 - 01:11] Não é o mais rápido, mas é o...
[01:11 - 01:15] De novo pessoal, para você poder começar um site, está muito bom
[01:15 - 01:20] Caso você queira customizar a sua imagem, você pode inclusive trocar o servidor web
[01:20 - 01:25] Ao longo do curso, dos próximos cursos, no curso avançado que a gente vai ter
[01:25 - 01:27] Eu vou ter um módulo só sobre o WordPress
[01:27 - 01:32] A gente vai construir uma imagem do zero, junto, utilizando ali o Open Lightspeed
[01:32 - 01:35] Então, tanto no Apache, quanto no Open Lightspeed
[01:35 - 01:39] Que são os servidores mais populares aí no universo do WordPress
[01:39 - 01:40] A gente vai ter mais para frente esse curso
[01:40 - 01:44] Mas por enquanto pessoal, o Apache vai servir muito bem vocês
[01:44 - 01:47] O Apache tem uma má fama pessoal
[01:47 - 01:50] Ele não é um servidor ruim, ele está aí desde sempre, tá?
[01:50 - 01:54] É que geralmente, provedor de hospedagem compartilhada
[01:54 - 01:56] Configura um Apache mais genérico
[01:56 - 01:59] Esse Apache aqui, que o WordPress fornece
[01:59 - 02:02] E eu coloquei também alguns pequenos ajustes dentro dele
[02:02 - 02:04] Ele está mais performático
[02:04 - 02:06] Então ele é um Apache bem mais rápido para trabalhar
[02:06 - 02:11] De novo pessoal, não considere esse Apache como um Apache de uma hospedagem compartilhada
[02:11 - 02:12] Lá realmente é ruim
[02:12 - 02:14] Porque eles vão limitar tudo no mínimo
[02:14 - 02:17] Aqui não, aqui vocês vão limitar tudo no máximo, tá bom?
[02:17 - 02:19] Então, por mais que seja um Apache
[02:19 - 02:22] Não vamos subestimar o poder dele, tá?
[02:22 - 02:25] Pessoal, o WordPress, ele precisa de um volume
[02:25 - 02:28] Então, a grande maioria dos sistemas que vocês vão utilizar
[02:28 - 02:30] Não precisam armazenar informações do volume
[02:30 - 02:32] Mas o WordPress precisa
[02:32 - 02:35] E tem uma diferença crucial nele que é a seguinte
[02:35 - 02:39] Toda aplicação, o WordPress, fica nesse volume
[02:39 - 02:42] Então, você tem que ter isso aí em mente
[02:42 - 02:44] Porque quando você for atualizar o seu WordPress
[02:44 - 02:47] Não basta atualizar o container
[02:47 - 02:49] Então, quando você vai atualizar o NHN
[02:49 - 02:50] Atualiza o container
[02:50 - 02:53] Quando você vai atualizar o Chatoot
[02:53 - 02:54] O container
[02:54 - 02:55] O WordPress, não
[02:55 - 02:58] A aplicação está desconectada do container
[02:58 - 03:01] A grande maioria das aplicações em PHP são assim
[03:01 - 03:03] Então, no caso do WordPress
[03:03 - 03:05] Você vai atualizar o WordPress
[03:05 - 03:08] Pelo painel, pelo próprio painel dele
[03:08 - 03:10] Então, é importante ter isso em consideração
[03:10 - 03:14] Que você não vai atualizar a imagem do sistema
[03:14 - 03:15] Atualizar o serviço
[03:15 - 03:16] Atualizar o container
[03:16 - 03:17] Para ter um WordPress novo
[03:17 - 03:19] Você vai atualizar ele
[03:19 - 03:21] Pelo próprio painelzinho de atualização dele
[03:21 - 03:24] Então, é um processo diferente
[03:24 - 03:26] Que vocês tem que estar atentos aí
[03:26 - 03:27] Em relação ao WordPress
[03:27 - 03:29] Aqui eu coloquei ele numa rede
[03:29 - 03:30] Então, a nossa rede se chama
[03:30 - 03:32] Network Swarm Public
[03:32 - 03:33] Lembrando sempre, tá gente?
[03:33 - 03:35] Eu estou usando esse novo nome aqui na rede
[03:35 - 03:37] Se você já fez outros cursos da PromovWeb
[03:37 - 03:39] Era um outro nome na sua Network Public
[03:39 - 03:42] Agora vai ser Network Swarm Public
[03:42 - 03:44] Para ficar compatível com o nosso instalador
[03:44 - 03:44] Tá?
[03:45 - 03:45] E aqui, pessoal
[03:45 - 03:47] A gente vai ter as variáveis de ambiente
[03:47 - 03:48] São poucas, tá?
[03:48 - 03:50] O WordPress tem bem poucas configurações
[03:50 - 03:52] A grande maioria das configurações
[03:52 - 03:53] Que você faz no WordPress
[03:53 - 03:56] É no próprio arquivo de configuração dele
[03:56 - 03:57] WP.config
[03:57 - 03:57] Tá?
[03:57 - 03:58] Ou através de algum plugin
[03:58 - 04:00] Então, isso também é um pouco diferente
[04:00 - 04:02] Das aplicações, né?
[04:02 - 04:05] Hoje, o NHN, o Chatwush, o Typebot, Evolution
[04:05 - 04:07] Eles são mais manipuláveis
[04:07 - 04:08] Através das variáveis de ambiente
[04:08 - 04:10] Vocês vão ver isso ao longo do curso
[04:10 - 04:11] O WordPress não
[04:11 - 04:14] O WordPress precisa de um conjunto mínimo
[04:14 - 04:15] De variáveis de ambiente
[04:15 - 04:17] Todo o restante das configurações
[04:17 - 04:20] Você faz direto nos arquivos dele
[04:20 - 04:22] Então, é um pouco diferente
[04:22 - 04:25] Do que vocês vão ver ao longo do tempo
[04:25 - 04:26] E quem já está aqui há bastante tempo
[04:26 - 04:28] Tá cansado de instalar sistema aí
[04:28 - 04:30] Vai estranhar também isso daí
[04:30 - 04:32] O WordPress, ele rodar dessa maneira
[04:32 - 04:34] É bem diferente, na verdade
[04:34 - 04:36] Então, aqui, pessoal
[04:36 - 04:38] Nesse caso meu aqui do WordPress
[04:38 - 04:40] Eu vou ter aqui
[04:40 - 04:42] WordPressDBName
[04:42 - 04:44] Então, você vai dar um nome
[04:44 - 04:45] Para o seu banco de dados
[04:45 - 04:47] Lembrando que ele vai usar o MySQL
[04:47 - 04:49] O WordPress não roda em Postgre
[04:49 - 04:51] Não roda em MongoDB
[04:51 - 04:54] Ele só roda no MySQL
[04:54 - 04:56] A versão mais recente
[04:56 - 04:57] Do WordPress, pessoal
[04:57 - 04:59] Tem suporte para o SQLite
[04:59 - 05:01] Mas eu não preciso nem dizer para vocês
[05:01 - 05:04] Não usem o WordPress com o SQLite
[05:04 - 05:05] Para uma série de questões
[05:05 - 05:07] Principalmente por desempenho
[05:07 - 05:10] A ideia de ter um WordPress com SQLite
[05:10 - 05:13] É para quem quer criar sistemas embarcados
[05:13 - 05:14] Quem vai rodar em sistemas
[05:14 - 05:16] Com pouquíssimo recurso
[05:16 - 05:18] Então, às vezes, não cabe rodar o WordPress
[05:18 - 05:20] E o MySQL junto
[05:20 - 05:21] A máquina tem tão pouco recurso
[05:21 - 05:23] Que os dois não rodam bem ali
[05:23 - 05:25] Então, optaram por ter uma versão
[05:25 - 05:27] Do WordPress para SQLite
[05:27 - 05:28] Mas eu não recomendo, tá, gente?
[05:28 - 05:30] Acho que o MySQL vai ser, de longe
[05:30 - 05:32] A melhor opção para vocês, tá?
[05:32 - 05:32] Aqui no curso
[05:32 - 05:34] A gente já instalou o MySQL
[05:34 - 05:35] Para quem está seguindo o curso
[05:35 - 05:36] Desde o começo
[05:36 - 05:38] Já tem lá o MySQL rodando
[05:38 - 05:42] Ele roda na porta 3306
[05:42 - 05:43] Então, aqui em cima
[05:43 - 05:44] Eu defini o nome do meu servidor
[05:44 - 05:46] Na minha rede local
[05:46 - 05:48] Aqui, no meu Swarm
[05:48 - 05:49] Vou até abrir para vocês verem aqui
[05:49 - 05:51] Eu tenho o stack MySQL
[05:51 - 05:53] Então, eu vou ter o stack MySQL
[05:53 - 05:55] O meu serviço se chama MySQL
[05:55 - 05:57] Por isso que o meu hostname aqui
[05:57 - 05:59] Também se chama MySQL
[05:59 - 06:00] Então, o nome do seu serviço lá
[06:00 - 06:01] Do MySQL
[06:01 - 06:02] Tem que ser o hostname dele
[06:02 - 06:04] Aqui no WordPress
[06:04 - 06:06] A porta é a porta padrão
[06:06 - 06:07] 3306
[06:07 - 06:10] O usuário que eu vou usar no meu MySQL
[06:10 - 06:11] Vai ser o root
[06:11 - 06:12] E a senha, pessoal
[06:12 - 06:13] Eu coloquei aqui
[06:13 - 06:14] Essa senha
[06:14 - 06:15] Eu vou deixar um link
[06:15 - 06:16] Para vocês aqui
[06:16 - 06:17] De um sistema
[06:17 - 06:18] Para você poder gerar
[06:18 - 06:19] Uma senha forte
[06:19 - 06:20] Ou você pode vir aqui
[06:20 - 06:22] E utilizar uma senha forte
[06:22 - 06:22] Tá, gente?
[06:23 - 06:23] Lembrando que é a senha
[06:23 - 06:24] Do seu MySQL
[06:24 - 06:26] Então, tem que configurar
[06:26 - 06:27] A senha lá no MySQL
[06:27 - 06:28] E também vir aqui
[06:28 - 06:29] E configurar a senha
[06:29 - 06:30] No WordPress, tá?
[06:30 - 06:31] Lá no curso de MySQL
[06:31 - 06:33] Eu expliquei para vocês
[06:33 - 06:34] Como é que cria a senha
[06:34 - 06:34] Tudo
[06:34 - 06:35] Então, aquela senha
[06:35 - 06:36] Que vocês criaram lá
[06:36 - 06:37] No curso de MySQL
[06:37 - 06:39] A gente vai ter aqui a senha
[06:39 - 06:40] É a mesma senha
[06:40 - 06:42] Que você tem que colocar aqui
[06:42 - 06:43] O meu banco, pessoal
[06:43 - 06:44] A senha é senha
[06:44 - 06:46] Só para fim didático
[06:46 - 06:47] Jamais usem isso
[06:47 - 06:49] Cria uma senha forte aí
[06:49 - 06:50] Letras, números
[06:50 - 06:51] Uma senha bem grande, tá?
[06:51 - 06:52] A minha sim, pessoal
[06:52 - 06:53] Só que é mais fácil
[06:53 - 06:53] No curso aqui
[06:53 - 06:55] Eu lembrar da senha
[06:55 - 06:56] Para não ter que ficar
[06:56 - 06:57] Tentando lembrar
[06:57 - 06:58] E digitar a senha errada, tá?
[06:58 - 06:59] Então é só para fim didático
[06:59 - 07:01] Nunca usem uma senha assim
[07:01 - 07:03] No ambiente de produção
[07:03 - 07:05] Aqui no curso, pessoal
[07:05 - 07:07] Também a gente instalou o Redis
[07:07 - 07:09] Então vocês vão ter rodando
[07:09 - 07:11] O seu Redis no servidor
[07:11 - 07:13] O NHN vai usar o Redis
[07:13 - 07:14] O Chatwult vai usar o Redis
[07:14 - 07:16] Então vários sistemas
[07:16 - 07:17] Usam o Redis
[07:17 - 07:18] Para fazer cache
[07:18 - 07:19] E o WordPress também usa
[07:19 - 07:22] Para poder fazer cache também
[07:22 - 07:24] Então na minha Redis do Swarm
[07:24 - 07:25] Lá no curso
[07:25 - 07:26] Eu criei um serviço
[07:26 - 07:27] Chamado Redis
[07:27 - 07:29] Então o meu host do Redis
[07:29 - 07:30] Vai ser o nome do serviço
[07:30 - 07:32] Que no caso aqui é Redis mesmo
[07:32 - 07:33] Luiz, eu coloquei lá
[07:33 - 07:35] Como servidor Redis
[07:35 - 07:36] Beleza
[07:36 - 07:36] Então aqui vai ter que ser
[07:36 - 07:37] Servidor Redis
[07:37 - 07:39] O nome que você especificar
[07:39 - 07:41] No seu serviço de Redis
[07:41 - 07:42] Sempre vai ser hostname
[07:42 - 07:43] Internamente
[07:43 - 07:44] Então aqui está meu Redis
[07:44 - 07:45] Meu Redis
[07:45 - 07:46] O nome do serviço
[07:46 - 07:47] Chama Redis
[07:47 - 07:48] Por isso que eu vou colocar
[07:48 - 07:49] Esse nomezinho aqui
[07:49 - 07:51] Então tem que sempre ficar assim
[07:51 - 07:53] O Redis, pessoal
[07:53 - 07:54] Ele trabalha com banco de dados
[07:54 - 07:56] Através de índice
[07:56 - 07:58] Então qual que é a regra, pessoal?
[07:58 - 07:59] Todo sistema que vocês
[07:59 - 08:00] Foram utilizar
[08:00 - 08:02] Que usam o Redis
[08:02 - 08:03] Eu recomendo
[08:03 - 08:04] Que você coloque ele
[08:04 - 08:05] Num índice diferente
[08:05 - 08:06] Eu vou falar isso para vocês
[08:06 - 08:08] Ao longo de todo o curso
[08:08 - 08:09] Então como o WordPress
[08:09 - 08:11] Ele é o primeiro sistema
[08:11 - 08:12] Que a gente está instalando
[08:12 - 08:14] Então eu vou colocar ele
[08:14 - 08:15] O WordPress
[08:15 - 08:16] No banco de dados 1
[08:16 - 08:17] No índice 1
[08:17 - 08:19] Então eu sei que o banco 1
[08:19 - 08:21] É o banco do WordPress
[08:21 - 08:21] Ah, Luiz
[08:21 - 08:23] O banco 2 vai ser o NHN
[08:23 - 08:25] O banco 3 vai ser o TypeBot
[08:25 - 08:27] A regra é, pessoal
[08:27 - 08:29] Sempre coloquem o seu
[08:29 - 08:31] O seu Redis aí
[08:31 - 08:32] O seu
[08:32 - 08:34] Os sistemas
[08:34 - 08:35] Dentro de um banco
[08:35 - 08:36] Separado de outro
[08:36 - 08:37] Para não conflitar
[08:37 - 08:38] Tá bom?
[08:38 - 08:39] Então eu acho que é importante isso daí
[08:39 - 08:40] E aqui, pessoal
[08:40 - 08:41] Também tem
[08:41 - 08:42] O Virtual Host
[08:42 - 08:44] Esse Virtual Host
[08:44 - 08:45] Vai ser o endereço
[08:45 - 08:47] Do seu sistema
[08:47 - 08:48] É nesse endereço
[08:48 - 08:50] Que vocês vão acessar
[08:50 - 08:50] O WordPress
[08:50 - 08:52] E eu preciso colocar
[08:52 - 08:52] Esse Virtual Host
[08:52 - 08:53] Aqui, pessoal
[08:53 - 08:54] Isso aqui é uma variável
[08:54 - 08:55] Dessa minha imagem
[08:55 - 08:57] Porque eu vou ter que configurar
[08:57 - 08:58] Ele lá no arquivinho
[08:58 - 08:59] De configuração
[08:59 - 09:00] Do WordPress
[09:00 - 09:01] Tá?
[09:01 - 09:03] Então toda vez que você for mudar
[09:03 - 09:04] O endereço do seu WordPress
[09:04 - 09:06] Você vai vir aqui no stack
[09:06 - 09:08] E vai alterar o Virtual Host
[09:08 - 09:09] Assim que o WordPress subir
[09:09 - 09:11] Ele já vai rodar
[09:11 - 09:11] Uma série de rotinas
[09:11 - 09:13] Para poder alterar
[09:13 - 09:13] O endereço do WordPress
[09:13 - 09:14] Tá bom?
[09:14 - 09:16] Então é importante entender
[09:16 - 09:16] Que eu tenho que mudar
[09:16 - 09:17] Esse valor também aqui
[09:17 - 09:19] E aqui, pessoal
[09:19 - 09:20] Eu criei para vocês também
[09:20 - 09:21] Um facilitador
[09:21 - 09:21] Que é o seguinte
[09:21 - 09:24] No WordPress padrão
[09:24 - 09:25] Quando você lança ele
[09:25 - 09:27] Ele cai numa tela de setup
[09:27 - 09:29] Então cai lá num setup do WordPress
[09:29 - 09:32] E aí você dá o next, next, next, finish
[09:32 - 09:34] Para poder configurar ele
[09:34 - 09:35] Nesse nosso caso aqui
[09:35 - 09:36] Essa imagem
[09:36 - 09:38] Já vai configurar o WordPress para você
[09:38 - 09:40] Então você vai especificar aqui
[09:40 - 09:41] Um usuário
[09:41 - 09:42] Uma senha
[09:42 - 09:43] E um e-mail
[09:43 - 09:45] Esse usuário e senha, pessoal
[09:45 - 09:47] Ele vai ser do principal usuário do WordPress
[09:47 - 09:48] Do admin do WordPress
[09:48 - 09:50] Então eu recomendo
[09:50 - 09:51] Que vocês venham aqui
[09:51 - 09:52] E coloque
[09:52 - 09:53] Um nome de usuário seguro
[09:53 - 09:55] Uma senha segura
[09:55 - 09:56] E coloque, pessoal
[09:56 - 09:57] Aqui um e-mail válido
[09:57 - 09:58] Através desse e-mail
[09:58 - 09:59] Que vocês vão utilizar
[09:59 - 10:00] Para recuperar a senha
[10:00 - 10:01] É esse e-mail
[10:01 - 10:02] Que vai ficar disponível
[10:02 - 10:03] Ali no WordPress
[10:03 - 10:03] Tá bom?
[10:04 - 10:05] Então imagine que
[10:05 - 10:06] Esse daqui é o usuário root
[10:06 - 10:07] É o usuário principal
[10:07 - 10:09] Com certeza vai ser o nome
[10:09 - 10:10] E-mail de vocês aí
[10:10 - 10:11] Mas tenha em mente, pessoal
[10:11 - 10:13] Uma vez configurou aqui
[10:13 - 10:14] Esse aqui vai ser
[10:14 - 10:15] O primeiro usuário
[10:15 - 10:16] Que ele vai criar no WordPress
[10:16 - 10:18] Luiz, eu posso vir aqui
[10:18 - 10:19] Mudar a senha desse usuário?
[10:20 - 10:20] Não, pessoal
[10:20 - 10:22] Para mudar a senha
[10:22 - 10:23] É lá no painel WordPress
[10:23 - 10:25] Aqui é só para o setup
[10:25 - 10:26] Isso aqui vai servir
[10:26 - 10:27] Só para a primeira vez
[10:27 - 10:28] Que você rodar o WordPress
[10:28 - 10:30] Rodou o WordPress
[10:30 - 10:31] Criou o usuário no banco lá
[10:31 - 10:33] Você não mexe mais por aqui
[10:33 - 10:34] Você vai ter que mexer nesse usuário
[10:34 - 10:36] Lá no banco
[10:36 - 10:36] E aqui pessoal
[10:36 - 10:36] E aqui pessoal
[10:36 - 10:37] Já configurei também
[10:37 - 10:40] Ele para rodar em português
[10:40 - 10:40] O Brasil para vocês
[10:40 - 10:41] Então já vai vir
[10:41 - 10:43] O WordPress instalado
[10:43 - 10:44] Com esse usuário
[10:44 - 10:45] Sem que você especificou ali
[10:45 - 10:47] E já em português no Brasil também
[10:47 - 10:49] Para ficar mais fácil para vocês
[10:49 - 10:50] E aqui pessoal
[10:50 - 10:52] Falando sobre o deploy dele
[10:52 - 10:53] Comentei com vocês
[10:53 - 10:55] Ele não é replicado
[10:55 - 10:56] Vocês vão rodar o WordPress
[10:56 - 10:57] Numa única instância
[10:57 - 10:59] No meu caso aqui
[10:59 - 11:00] Eu vou rodar no manager
[11:00 - 11:02] Mas você pode rodar o WordPress
[11:02 - 11:02] Em qualquer máquina
[11:02 - 11:04] Que você quiser ir
[11:04 - 11:04] Do seu worker
[11:04 - 11:06] Eu vou deixar tudo comentadinho
[11:06 - 11:06] Para vocês aqui
[11:06 - 11:07] Tá bom?
[11:07 - 11:09] E as regras do traffic
[11:09 - 11:11] Que são bem simples também pessoal
[11:11 - 11:11] Então olha só
[11:11 - 11:12] Aqui no traffic
[11:12 - 11:15] Eu vou criar esse WordPress
[11:15 - 11:17] Eu sempre falo para vocês
[11:17 - 11:18] Criarem essa regra
[11:18 - 11:20] O mesmo nome do serviço
[11:20 - 11:21] Então o meu serviço
[11:21 - 11:21] Se chama WordPress
[11:21 - 11:23] O mesmo nome do serviço
[11:23 - 11:24] Eu vou colocar aqui
[11:24 - 11:27] Como nome da rota
[11:27 - 11:27] Então Luiz
[11:27 - 11:28] Eu vim aqui
[11:28 - 11:29] Coloquei o endereço do meu site
[11:29 - 11:30] Beleza
[11:30 - 11:31] Você vai vir aqui embaixo
[11:31 - 11:32] Na rota
[11:32 - 11:32] E vai colocar
[11:32 - 11:33] Pode ver que
[11:33 - 11:34] Onde você selecionar
[11:34 - 11:35] Aqui em cima
[11:35 - 11:36] Ele mostra aqui embaixo
[11:36 - 11:37] Então eu vou ter que trocar
[11:37 - 11:38] Tudinho aqui
[11:38 - 11:39] E aqui também
[11:39 - 11:40] Customizou o nome
[11:40 - 11:41] Lá em cima do serviço
[11:41 - 11:42] Abre o traffic
[11:42 - 11:42] Aqui ó
[11:42 - 11:43] Nos labels
[11:43 - 11:45] Modifica esses valores aqui
[11:45 - 11:47] E esse daqui também
[11:47 - 11:47] Tá?
[11:47 - 11:48] Então aqui ó
[11:48 - 11:49] Eu vou colocar o endereço
[11:49 - 11:49] Do meu site
[11:49 - 11:51] Que vai ser
[11:51 - 11:52] Agência
[11:52 - 11:55] Agência
[11:55 - 11:56] Cinca
[11:56 - 11:57] .com.br
[11:57 - 12:00] Olha lá
[12:00 - 12:00] Agência
[12:00 - 12:00] Agência
[12:00 - 12:01] Cinca
[12:01 - 12:02] .com.br
[12:02 - 12:04] Eu vou vir aqui ó
[12:04 - 12:04] Ele roda na porta
[12:04 - 12:05] 80
[12:05 - 12:06] O serviço se chama
[12:06 - 12:07] Wordpress
[12:07 - 12:08] Não preciso mexer
[12:08 - 12:09] Mais nada aqui
[12:09 - 12:10] Vocês só vão vir aqui ó
[12:10 - 12:11] E especificar o endereço
[12:11 - 12:12] Que você quer
[12:12 - 12:14] Chegou uma requisição
[12:14 - 12:14] No seu servidor
[12:14 - 12:16] Pra esse endereço
[12:16 - 12:16] Pra esse endereço aqui
[12:16 - 12:17] Ele vai encaminhar
[12:17 - 12:18] Pra esse serviço aqui
[12:18 - 12:19] Do Wordpress
[12:19 - 12:19] É assim
[12:19 - 12:20] Que o traffic
[12:20 - 12:21] Trabalha
[12:21 - 12:22] E aqui pessoal
[12:22 - 12:24] É importante a gente entender
[12:24 - 12:25] Deixa eu olhar aqui ó
[12:25 - 12:26] Vocês vão configurar
[12:26 - 12:27] O volume
[12:27 - 12:27] Tá?
[12:27 - 12:28] Deixa eu ajustar
[12:28 - 12:29] Aqui tem uma informação
[12:29 - 12:30] A mais
[12:30 - 12:30] O volume
[12:30 - 12:32] Então eu defini um volume
[12:32 - 12:34] Pra salvar o meu Wordpress
[12:34 - 12:35] Eu vou definir esse volume
[12:35 - 12:36] Aqui embaixo também ó
[12:36 - 12:38] Se você não modificar nada
[12:38 - 12:40] Fica tranquilo pessoal
[12:40 - 12:41] Não precisa mexer nessa parte de volume
[12:41 - 12:42] E a rede também
[12:42 - 12:44] Caso você customizou
[12:44 - 12:45] A sua rede
[12:45 - 12:46] Caso você tenha
[12:46 - 12:47] Modificado aí
[12:47 - 12:48] O nome da rede
[12:48 - 12:49] Você vai ter que vir aqui
[12:49 - 12:51] E modificar o nome da sua rede também
[12:51 - 12:53] Se você usou a rede padrão do curso
[12:53 - 12:54] Tranquilo tá?
[12:55 - 12:56] Lembrando sempre pessoal
[12:56 - 12:56] O nome da rede
[12:56 - 12:57] Que tá aqui em cima
[12:57 - 12:58] É o mesmo nome de rede
[12:58 - 12:59] Que tá aqui embaixo
[12:59 - 13:01] O nome do volume
[13:01 - 13:01] Que tá aqui em cima
[13:01 - 13:03] Tem que ser o mesmo nome de volume
[13:03 - 13:04] Que tá aqui embaixo
[13:04 - 13:05] Então você pode modificar
[13:05 - 13:06] Mas fica ciente
[13:06 - 13:07] Que tem que mudar lá em cima
[13:07 - 13:09] E aqui embaixo
[13:09 - 13:10] Basicamente pessoal
[13:10 - 13:11] É isso que vocês vão fazer
[13:11 - 13:13] Resumindo aqui pessoal
[13:13 - 13:13] Ó
[13:13 - 13:14] Mudar as variáveis de ambiente
[13:14 - 13:17] Informar os dados do MySQL
[13:17 - 13:18] Informar os dados do Redis
[13:18 - 13:20] Informar o endereço que você quer
[13:20 - 13:22] No meu caso aqui ó
[13:22 - 13:22] Vai ser
[13:22 - 13:25] AgênciaSinca.com.br
[13:25 - 13:27] Aí você vai vir aqui ó
[13:27 - 13:28] Vou colocar o meu e-mail ó
[13:28 - 13:30] LuizEUF
[13:30 - 13:33] ArrobaGmail.com
[13:33 - 13:37] Então esse aqui que vai ser o endereço
[13:37 - 13:39] Do admin do meu WordPress
[13:39 - 13:41] A senha eu vou colocar admin
[13:41 - 13:42] E o usuário admin
[13:42 - 13:44] A senha password124
[13:44 - 13:45] Aqui por exemplo
[13:45 - 13:46] Vai ter uma senha bem simples
[13:46 - 13:47] De novo pessoal
[13:47 - 13:49] Cria um admin forte
[13:49 - 13:50] Cria uma senha forte
[13:50 - 13:50] Tá
[13:50 - 13:52] Basicamente pessoal
[13:52 - 13:53] Tem que mudar isso daqui
[13:53 - 13:54] Tem que mudar
[13:54 - 13:55] O hostname aqui
[13:55 - 13:56] E é isso
[13:56 - 13:58] Rodando esse stack
[13:58 - 13:59] Vocês já vão rodar
[13:59 - 14:01] Já vão ter o seu WordPress funcionando

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, tem então aqui o stack do WordPress, tá?
Esse stack do WordPress pessoal, ele é bem simples, é um dos stacks mais simples, eu vou comentar para vocês esse stack aqui, tá bom?
Mas basicamente, vocês vão alterar aqui algumas variáveis de ambiente, são poucas, mas basicamente é isso, e é bom deixar algumas coisas bem definidas para vocês
O primeiro pessoal, o WordPress, ele não é escalável no modelo de réplicas, como vocês vão estar mais habituados aí com os outros sistemas
Então você vai rodar um WordPress, uma instância só, tá bom?
Então basicamente o que tem de diferente nele é isso
Aqui pessoal, a gente vai ter um hostname, né?
Então esse hostname aqui, ele vai definir o nome interno do servidor
O entry point pessoal, ele vai ser um entry point padrão, que chama entry point SH
Cada sistema que vocês forem utilizar, ele deve ter um entry point e também deve ter um command
Aqui pelo command, vocês podem ver que nesse caso do WordPress aqui, eu vou usar o Apache, tá?
Porque é o servidor web padrão dele
Não é o mais rápido, mas é o...
De novo pessoal, para você poder começar um site, está muito bom
Caso você queira customizar a sua imagem, você pode inclusive trocar o servidor web
Ao longo do curso, dos próximos cursos, no curso avançado que a gente vai ter
Eu vou ter um módulo só sobre o WordPress
A gente vai construir uma imagem do zero, junto, utilizando ali o Open Lightspeed
Então, tanto no Apache, quanto no Open Lightspeed
Que são os servidores mais populares aí no universo do WordPress
A gente vai ter mais para frente esse curso
Mas por enquanto pessoal, o Apache vai servir muito bem vocês
O Apache tem uma má fama pessoal
Ele não é um servidor ruim, ele está aí desde sempre, tá?
É que geralmente, provedor de hospedagem compartilhada
Configura um Apache mais genérico
Esse Apache aqui, que o WordPress fornece
E eu coloquei também alguns pequenos ajustes dentro dele
Ele está mais performático
Então ele é um Apache bem mais rápido para trabalhar
De novo pessoal, não considere esse Apache como um Apache de uma hospedagem compartilhada
Lá realmente é ruim
Porque eles vão limitar tudo no mínimo
Aqui não, aqui vocês vão limitar tudo no máximo, tá bom?
Então, por mais que seja um Apache
Não vamos subestimar o poder dele, tá?
Pessoal, o WordPress, ele precisa de um volume
Então, a grande maioria dos sistemas que vocês vão utilizar
Não precisam armazenar informações do volume
Mas o WordPress precisa
E tem uma diferença crucial nele que é a seguinte
Toda aplicação, o WordPress, fica nesse volume
Então, você tem que ter isso aí em mente
Porque quando você for atualizar o seu WordPress
Não basta atualizar o container
Então, quando você vai atualizar o NHN
Atualiza o container
Quando você vai atualizar o Chatoot
O container
O WordPress, não
A aplicação está desconectada do container
A grande maioria das aplicações em PHP são assim
Então, no caso do WordPress
Você vai atualizar o WordPress
Pelo painel, pelo próprio painel dele
Então, é importante ter isso em consideração
Que você não vai atualizar a imagem do sistema
Atualizar o serviço
Atualizar o container
Para ter um WordPress novo
Você vai atualizar ele
Pelo próprio painelzinho de atualização dele
Então, é um processo diferente
Que vocês tem que estar atentos aí
Em relação ao WordPress
Aqui eu coloquei ele numa rede
Então, a nossa rede se chama
Network Swarm Public
Lembrando sempre, tá gente?
Eu estou usando esse novo nome aqui na rede
Se você já fez outros cursos da PromovWeb
Era um outro nome na sua Network Public
Agora vai ser Network Swarm Public
Para ficar compatível com o nosso instalador
Tá?
E aqui, pessoal
A gente vai ter as variáveis de ambiente
São poucas, tá?
O WordPress tem bem poucas configurações
A grande maioria das configurações
Que você faz no WordPress
É no próprio arquivo de configuração dele
WP.config
Tá?
Ou através de algum plugin
Então, isso também é um pouco diferente
Das aplicações, né?
Hoje, o NHN, o Chatwush, o Typebot, Evolution
Eles são mais manipuláveis
Através das variáveis de ambiente
Vocês vão ver isso ao longo do curso
O WordPress não
O WordPress precisa de um conjunto mínimo
De variáveis de ambiente
Todo o restante das configurações
Você faz direto nos arquivos dele
Então, é um pouco diferente
Do que vocês vão ver ao longo do tempo
E quem já está aqui há bastante tempo
Tá cansado de instalar sistema aí
Vai estranhar também isso daí
O WordPress, ele rodar dessa maneira
É bem diferente, na verdade
Então, aqui, pessoal
Nesse caso meu aqui do WordPress
Eu vou ter aqui
WordPressDBName
Então, você vai dar um nome
Para o seu banco de dados
Lembrando que ele vai usar o MySQL
O WordPress não roda em Postgre
Não roda em MongoDB
Ele só roda no MySQL
A versão mais recente
Do WordPress, pessoal
Tem suporte para o SQLite
Mas eu não preciso nem dizer para vocês
Não usem o WordPress com o SQLite
Para uma série de questões
Principalmente por desempenho
A ideia de ter um WordPress com SQLite
É para quem quer criar sistemas embarcados
Quem vai rodar em sistemas
Com pouquíssimo recurso
Então, às vezes, não cabe rodar o WordPress
E o MySQL junto
A máquina tem tão pouco recurso
Que os dois não rodam bem ali
Então, optaram por ter uma versão
Do WordPress para SQLite
Mas eu não recomendo, tá, gente?
Acho que o MySQL vai ser, de longe
A melhor opção para vocês, tá?
Aqui no curso
A gente já instalou o MySQL
Para quem está seguindo o curso
Desde o começo
Já tem lá o MySQL rodando
Ele roda na porta 3306
Então, aqui em cima
Eu defini o nome do meu servidor
Na minha rede local
Aqui, no meu Swarm
Vou até abrir para vocês verem aqui
Eu tenho o stack MySQL
Então, eu vou ter o stack MySQL
O meu serviço se chama MySQL
Por isso que o meu hostname aqui
Também se chama MySQL
Então, o nome do seu serviço lá
Do MySQL
Tem que ser o hostname dele
Aqui no WordPress
A porta é a porta padrão
3306
O usuário que eu vou usar no meu MySQL
Vai ser o root
E a senha, pessoal
Eu coloquei aqui
Essa senha
Eu vou deixar um link
Para vocês aqui
De um sistema
Para você poder gerar
Uma senha forte
Ou você pode vir aqui
E utilizar uma senha forte
Tá, gente?
Lembrando que é a senha
Do seu MySQL
Então, tem que configurar
A senha lá no MySQL
E também vir aqui
E configurar a senha
No WordPress, tá?
Lá no curso de MySQL
Eu expliquei para vocês
Como é que cria a senha
Tudo
Então, aquela senha
Que vocês criaram lá
No curso de MySQL
A gente vai ter aqui a senha
É a mesma senha
Que você tem que colocar aqui
O meu banco, pessoal
A senha é senha
Só para fim didático
Jamais usem isso
Cria uma senha forte aí
Letras, números
Uma senha bem grande, tá?
A minha sim, pessoal
Só que é mais fácil
No curso aqui
Eu lembrar da senha
Para não ter que ficar
Tentando lembrar
E digitar a senha errada, tá?
Então é só para fim didático
Nunca usem uma senha assim
No ambiente de produção
Aqui no curso, pessoal
Também a gente instalou o Redis
Então vocês vão ter rodando
O seu Redis no servidor
O NHN vai usar o Redis
O Chatwult vai usar o Redis
Então vários sistemas
Usam o Redis
Para fazer cache
E o WordPress também usa
Para poder fazer cache também
Então na minha Redis do Swarm
Lá no curso
Eu criei um serviço
Chamado Redis
Então o meu host do Redis
Vai ser o nome do serviço
Que no caso aqui é Redis mesmo
Luiz, eu coloquei lá
Como servidor Redis
Beleza
Então aqui vai ter que ser
Servidor Redis
O nome que você especificar
No seu serviço de Redis
Sempre vai ser hostname
Internamente
Então aqui está meu Redis
Meu Redis
O nome do serviço
Chama Redis
Por isso que eu vou colocar
Esse nomezinho aqui
Então tem que sempre ficar assim
O Redis, pessoal
Ele trabalha com banco de dados
Através de índice
Então qual que é a regra, pessoal?
Todo sistema que vocês
Foram utilizar
Que usam o Redis
Eu recomendo
Que você coloque ele
Num índice diferente
Eu vou falar isso para vocês
Ao longo de todo o curso
Então como o WordPress
Ele é o primeiro sistema
Que a gente está instalando
Então eu vou colocar ele
O WordPress
No banco de dados 1
No índice 1
Então eu sei que o banco 1
É o banco do WordPress
Ah, Luiz
O banco 2 vai ser o NHN
O banco 3 vai ser o TypeBot
A regra é, pessoal
Sempre coloquem o seu
O seu Redis aí
O seu
Os sistemas
Dentro de um banco
Separado de outro
Para não conflitar
Tá bom?
Então eu acho que é importante isso daí
E aqui, pessoal
Também tem
O Virtual Host
Esse Virtual Host
Vai ser o endereço
Do seu sistema
É nesse endereço
Que vocês vão acessar
O WordPress
E eu preciso colocar
Esse Virtual Host
Aqui, pessoal
Isso aqui é uma variável
Dessa minha imagem
Porque eu vou ter que configurar
Ele lá no arquivinho
De configuração
Do WordPress
Tá?
Então toda vez que você for mudar
O endereço do seu WordPress
Você vai vir aqui no stack
E vai alterar o Virtual Host
Assim que o WordPress subir
Ele já vai rodar
Uma série de rotinas
Para poder alterar
O endereço do WordPress
Tá bom?
Então é importante entender
Que eu tenho que mudar
Esse valor também aqui
E aqui, pessoal
Eu criei para vocês também
Um facilitador
Que é o seguinte
No WordPress padrão
Quando você lança ele
Ele cai numa tela de setup
Então cai lá num setup do WordPress
E aí você dá o next, next, next, finish
Para poder configurar ele
Nesse nosso caso aqui
Essa imagem
Já vai configurar o WordPress para você
Então você vai especificar aqui
Um usuário
Uma senha
E um e-mail
Esse usuário e senha, pessoal
Ele vai ser do principal usuário do WordPress
Do admin do WordPress
Então eu recomendo
Que vocês venham aqui
E coloque
Um nome de usuário seguro
Uma senha segura
E coloque, pessoal
Aqui um e-mail válido
Através desse e-mail
Que vocês vão utilizar
Para recuperar a senha
É esse e-mail
Que vai ficar disponível
Ali no WordPress
Tá bom?
Então imagine que
Esse daqui é o usuário root
É o usuário principal
Com certeza vai ser o nome
E-mail de vocês aí
Mas tenha em mente, pessoal
Uma vez configurou aqui
Esse aqui vai ser
O primeiro usuário
Que ele vai criar no WordPress
Luiz, eu posso vir aqui
Mudar a senha desse usuário?
Não, pessoal
Para mudar a senha
É lá no painel WordPress
Aqui é só para o setup
Isso aqui vai servir
Só para a primeira vez
Que você rodar o WordPress
Rodou o WordPress
Criou o usuário no banco lá
Você não mexe mais por aqui
Você vai ter que mexer nesse usuário
Lá no banco
E aqui pessoal
E aqui pessoal
Já configurei também
Ele para rodar em português
O Brasil para vocês
Então já vai vir
O WordPress instalado
Com esse usuário
Sem que você especificou ali
E já em português no Brasil também
Para ficar mais fácil para vocês
E aqui pessoal
Falando sobre o deploy dele
Comentei com vocês
Ele não é replicado
Vocês vão rodar o WordPress
Numa única instância
No meu caso aqui
Eu vou rodar no manager
Mas você pode rodar o WordPress
Em qualquer máquina
Que você quiser ir
Do seu worker
Eu vou deixar tudo comentadinho
Para vocês aqui
Tá bom?
E as regras do traffic
Que são bem simples também pessoal
Então olha só
Aqui no traffic
Eu vou criar esse WordPress
Eu sempre falo para vocês
Criarem essa regra
O mesmo nome do serviço
Então o meu serviço
Se chama WordPress
O mesmo nome do serviço
Eu vou colocar aqui
Como nome da rota
Então Luiz
Eu vim aqui
Coloquei o endereço do meu site
Beleza
Você vai vir aqui embaixo
Na rota
E vai colocar
Pode ver que
Onde você selecionar
Aqui em cima
Ele mostra aqui embaixo
Então eu vou ter que trocar
Tudinho aqui
E aqui também
Customizou o nome
Lá em cima do serviço
Abre o traffic
Aqui ó
Nos labels
Modifica esses valores aqui
E esse daqui também
Tá?
Então aqui ó
Eu vou colocar o endereço
Do meu site
Que vai ser
Agência
Agência
Cinca
.com.br
Olha lá
Agência
Agência
Cinca
.com.br
Eu vou vir aqui ó
Ele roda na porta
80
O serviço se chama
Wordpress
Não preciso mexer
Mais nada aqui
Vocês só vão vir aqui ó
E especificar o endereço
Que você quer
Chegou uma requisição
No seu servidor
Pra esse endereço
Pra esse endereço aqui
Ele vai encaminhar
Pra esse serviço aqui
Do Wordpress
É assim
Que o traffic
Trabalha
E aqui pessoal
É importante a gente entender
Deixa eu olhar aqui ó
Vocês vão configurar
O volume
Tá?
Deixa eu ajustar
Aqui tem uma informação
A mais
O volume
Então eu defini um volume
Pra salvar o meu Wordpress
Eu vou definir esse volume
Aqui embaixo também ó
Se você não modificar nada
Fica tranquilo pessoal
Não precisa mexer nessa parte de volume
E a rede também
Caso você customizou
A sua rede
Caso você tenha
Modificado aí
O nome da rede
Você vai ter que vir aqui
E modificar o nome da sua rede também
Se você usou a rede padrão do curso
Tranquilo tá?
Lembrando sempre pessoal
O nome da rede
Que tá aqui em cima
É o mesmo nome de rede
Que tá aqui embaixo
O nome do volume
Que tá aqui em cima
Tem que ser o mesmo nome de volume
Que tá aqui embaixo
Então você pode modificar
Mas fica ciente
Que tem que mudar lá em cima
E aqui embaixo
Basicamente pessoal
É isso que vocês vão fazer
Resumindo aqui pessoal
Ó
Mudar as variáveis de ambiente
Informar os dados do MySQL
Informar os dados do Redis
Informar o endereço que você quer
No meu caso aqui ó
Vai ser
AgênciaSinca.com.br
Aí você vai vir aqui ó
Vou colocar o meu e-mail ó
LuizEUF
ArrobaGmail.com
Então esse aqui que vai ser o endereço
Do admin do meu WordPress
A senha eu vou colocar admin
E o usuário admin
A senha password124
Aqui por exemplo
Vai ter uma senha bem simples
De novo pessoal
Cria um admin forte
Cria uma senha forte
Tá
Basicamente pessoal
Tem que mudar isso daqui
Tem que mudar
O hostname aqui
E é isso
Rodando esse stack
Vocês já vão rodar
Já vão ter o seu WordPress funcionando
