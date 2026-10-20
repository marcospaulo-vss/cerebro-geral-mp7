---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F267"
message_id: 269
tamanho_mb: 46.24
atualizado: 2026-10-19
---

# #F267 135. Configurando o Servidor VPS com a

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `46.24 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Olá, uma vez que você gerou a sua instalação, agora você precisa fazer a configuração do servidor, então assim que você cai aqui na tela, se você gera uma instalação e cai aqui na tela do seu servidor, uma mensagem aparece ali em cima dizendo que você ainda não configurou o seu servidor, então assim que você clica nessa mensagem, o sistema te dá aqui uma instrução, você tem que rodar esses comandos aqui,
[00:28 - 00:30] essa linha e essa linha
[00:30 - 00:36] e aqui eu tenho algumas perguntas frequentes que é importante também ficar atento antes de colocar para rodar
[00:36 - 00:42] a primeira de todas é que você precisa ter um Debian Linux 11 de preferência
[00:42 - 00:48] então independente do provedor que você for utilizar, você vai ter que escolher um Debian Linux 11
[00:48 - 00:54] a máquina tem que estar zerada, não pode ter nada nessa máquina, a máquina é limpa mesmo
[00:54 - 01:23] e de preferência você fazer um cálculo aí de 1GB de memória para cada aplicativo que você queira colocar, então se o seu objetivo nesse servidor é colocar aí por exemplo o N2N, o Maltic, algum outro sistema, calcular 1GB para cada um, assim você consegue utilizar bem o sistema, porque se você não fizer isso daí, a sua experiência não vai ser boa, tem que ter recurso para poder as coisas funcionarem perfeitamente
[01:23 - 01:36] então o cálculo médio aí é esse, cada sistema que você for colocar, pensa quando for contratar uma máquina, pensa em uma máquina de 1GB para cada aplicativo que você queira utilizar
[01:36 - 01:49] aqui nesse exemplo, eu vou usar o DigitalOcean, eu gosto muito do DigitalOcean, porque para quem está começando agora, para quem não conhece muito dessas questões aqui de sistema, ele é fantástico
[01:49 - 01:55] então ele é um painel simples, ele chama de Droplet, aqui é uma VPS, uma máquina
[01:55 - 02:05] então assim que você entra no seu painel do DigitalOcean, é só você vir aqui em Create Droplet ou clicar nesse botão azul aqui, para você poder criar a sua máquina
[02:05 - 02:13] você escolhe a região que você quer, geralmente a gente coloca nos Estados Unidos, está mais próximo aqui da gente
[02:13 - 02:17] e você pode até escolher o Data Center, também vai muito
[02:17 - 02:22] um gosto, uma opção pessoal sua
[02:22 - 02:25] e aqui que é importante, tem que marcar um Debian
[02:25 - 02:29] vem como Debian 11, isso aqui é importantíssimo
[02:29 - 02:33] não pode passar, independente do provedor que você utiliza
[02:33 - 02:34] tem que ser um Debian 11
[02:34 - 02:36] e uma vez que você escolheu
[02:36 - 02:39] o seu sistema operacional, colocar o tipo de máquina
[02:39 - 02:41] aqui no DigitalOcean, por exemplo
[02:41 - 02:43] ele tem algumas máquinas
[02:43 - 02:45] com Intel, com AMD
[02:45 - 02:49] uma máquina mais simples
[02:49 - 02:50] que ele cobra um pouco menos
[02:50 - 02:52] mas é importante
[02:52 - 02:55] se for possível, utilizar um NVMe
[02:55 - 02:56] que ele é um pouco mais rápido
[02:56 - 02:58] do que um SSD normal
[02:58 - 03:01] então se você gosta de ter um sistema rápido
[03:01 - 03:03] se você percebe
[03:03 - 03:04] lentidão em sistema
[03:04 - 03:07] sempre opte por ter um disco
[03:07 - 03:09] do tipo NVMe
[03:09 - 03:10] e aqui eu falei para vocês
[03:10 - 03:13] cada sistema que vocês forem utilizar
[03:13 - 03:15] aumentar um pouquinho a máquina
[03:15 - 03:16] 1GB
[03:16 - 03:17] para começar
[03:17 - 03:19] para ter um One 20 rodando
[03:19 - 03:20] para ter um Maltic rodando
[03:20 - 03:22] está bom demais essa máquina aqui
[03:22 - 03:24] com 1GB de memória
[03:24 - 03:25] e uma CPU
[03:25 - 03:26] para começar
[03:26 - 03:29] eu não sei se você vai rodar em produção
[03:29 - 03:31] com muita requisição
[03:31 - 03:32] com muito lead
[03:32 - 03:33] com muita coisa
[03:33 - 03:35] porque é a primeira máquina
[03:35 - 03:36] é a mais básica de todas
[03:36 - 03:37] ela é a inicial
[03:37 - 03:39] então entenda isso
[03:39 - 03:41] as máquinas
[03:41 - 03:42] tem que acompanhar
[03:42 - 03:43] o seu uso
[03:43 - 03:44] se o seu uso é um uso excessivo
[03:44 - 03:46] tem que ter uma máquina
[03:46 - 03:46] que aguenta
[03:46 - 03:49] se você usa muito esporadicamente
[03:49 - 03:49] então beleza
[03:49 - 03:50] tem uma máquina dessa daqui
[03:50 - 03:51] tá bom?
[03:51 - 03:52] então vamos ficar atento
[03:52 - 03:53] nisso daí
[03:53 - 03:55] o tipo de máquina
[03:55 - 03:55] o número de CPU
[03:55 - 03:56] o número de memória
[03:56 - 03:58] vai depender muito
[03:58 - 03:58] do uso
[03:58 - 03:59] que você tem
[03:59 - 04:01] tem ali o grupo do Telegram
[04:01 - 04:02] onde você pode entrar
[04:02 - 04:03] e tirar também
[04:03 - 04:04] ali suas dúvidas
[04:04 - 04:04] tá bom?
[04:05 - 04:06] aqui né
[04:06 - 04:07] você vai poder criar
[04:07 - 04:08] a senha da sua máquina
[04:08 - 04:09] eu recomendo
[04:09 - 04:11] que vocês
[04:11 - 04:12] anotem essa senha
[04:12 - 04:13] porque depois
[04:13 - 04:14] não tem mais como
[04:14 - 04:15] visualizar ela
[04:15 - 04:16] né
[04:16 - 04:17] e trocar a senha
[04:17 - 04:18] também é complicado
[04:18 - 04:19] então anota bem aí
[04:19 - 04:20] a senha
[04:20 - 04:20] tá?
[04:20 - 04:21] pra não perder aí
[04:21 - 04:22] a senha
[04:22 - 04:23] e também aqui
[04:23 - 04:24] o que eu recomendo
[04:24 - 04:25] que vocês marquem aqui
[04:25 - 04:26] pra quem for utilizar
[04:26 - 04:27] o DigitalOcean
[04:27 - 04:29] é o monitoramento
[04:29 - 04:29] aqui né
[04:29 - 04:30] aqui pessoal
[04:30 - 04:31] é importante
[04:31 - 04:33] que vocês habilitem
[04:33 - 04:33] o backup
[04:33 - 04:34] né
[04:34 - 04:35] sempre que você for ter
[04:35 - 04:37] custa 1 dólar 40
[04:37 - 04:37] o backup
[04:37 - 04:39] custa 1 dólar 40
[04:39 - 04:40] você não perder
[04:40 - 04:41] as suas informações
[04:41 - 04:42] então
[04:42 - 04:43] correr o risco
[04:43 - 04:44] de por causa
[04:44 - 04:45] de 1 dólar 40
[04:45 - 04:46] você correr o risco
[04:46 - 04:47] de perder informações
[04:47 - 04:47] eu acho que não vale a pena
[04:47 - 04:49] N2N
[04:49 - 04:50] Maltic
[04:50 - 04:51] a maioria dos sistemas
[04:51 - 04:52] que a gente usa
[04:52 - 04:53] no promovo web
[04:53 - 04:54] são sistemas
[04:54 - 04:54] onde você vai
[04:54 - 04:55] armazenar suas informações
[04:55 - 04:57] então você tem que ter
[04:57 - 04:57] uma segurança
[04:57 - 04:58] uma garantia
[04:58 - 05:00] então independente
[05:00 - 05:00] do provedor
[05:00 - 05:01] que você está utilizando
[05:01 - 05:03] habilite o backup
[05:03 - 05:04] é importantíssimo
[05:04 - 05:05] ter o backup
[05:05 - 05:05] tá bom
[05:05 - 05:07] então sempre
[05:07 - 05:08] sempre habilite
[05:08 - 05:08] aqui o seu backup
[05:08 - 05:10] e aí você vai
[05:10 - 05:11] criar
[05:11 - 05:12] então aqui
[05:12 - 05:13] a sua
[05:13 - 05:14] a sua máquina
[05:14 - 05:14] né
[05:14 - 05:15] é um processo
[05:15 - 05:16] rápido
[05:16 - 05:17] o DigitalOcean
[05:17 - 05:17] aqui
[05:17 - 05:18] e a maioria
[05:18 - 05:18] dos provedores
[05:18 - 05:19] eles criam
[05:19 - 05:20] uma máquina ali
[05:20 - 05:21] em um ou dois minutos
[05:21 - 05:23] não passa disso
[05:23 - 05:23] né
[05:23 - 05:25] e você vai poder
[05:25 - 05:25] acompanhar
[05:25 - 05:26] pelo próprio painel
[05:26 - 05:26] aqui
[05:26 - 05:27] o andamento
[05:27 - 05:28] da criação da máquina
[05:28 - 05:30] o que é importante
[05:30 - 05:30] pessoal
[05:30 - 05:31] voltando aí um pouco
[05:31 - 05:32] em relação
[05:32 - 05:33] são as especificações
[05:33 - 05:33] as especificações
[05:33 - 05:34] da máquina
[05:34 - 05:35] deixa anotado
[05:35 - 05:35] isso daí
[05:35 - 05:36] tenha sempre em mente
[05:36 - 05:38] cada aplicativo
[05:38 - 05:39] um giga de memória
[05:39 - 05:40] uma CPU
[05:40 - 05:41] Luiz
[05:41 - 05:42] eu posso pegar uma máquina
[05:42 - 05:43] com quatro giga
[05:43 - 05:44] e duas CPUs
[05:44 - 05:45] beleza
[05:45 - 05:46] você vai colocar
[05:46 - 05:47] quatro aplicativos
[05:47 - 05:48] ali dentro
[05:48 - 05:48] tá
[05:48 - 05:49] não necessariamente
[05:49 - 05:51] você vai ter que ter
[05:51 - 05:51] muita CPU
[05:51 - 05:52] muita memória
[05:52 - 05:54] mas é uma média boa
[05:54 - 05:55] você vai ter
[05:55 - 05:56] uma máquina ainda
[05:56 - 05:57] com um custo
[05:57 - 05:58] muito bom
[05:58 - 05:59] e você vai ter
[05:59 - 06:00] máquina
[06:00 - 06:00] para que o sistema
[06:00 - 06:01] pelo menos
[06:01 - 06:03] possa ser testado
[06:03 - 06:04] de verdade
[06:04 - 06:05] uma máquina
[06:05 - 06:06] muito pequena
[06:06 - 06:06] pessoal
[06:06 - 06:08] é complicado
[06:08 - 06:09] porque fica lento
[06:09 - 06:11] talvez trava
[06:11 - 06:12] talvez fica reiniciando
[06:12 - 06:13] não vale a pena
[06:13 - 06:14] não é uma boa experiência
[06:14 - 06:15] tá bom
[06:15 - 06:16] então aqui
[06:16 - 06:17] a máquina já foi criada
[06:17 - 06:18] então a gente já
[06:18 - 06:19] criei aqui a máquina
[06:19 - 06:20] eu gosto do DigitalOcean
[06:20 - 06:21] porque eu preciso
[06:21 - 06:22] rodar esse comando
[06:22 - 06:22] aqui
[06:22 - 06:24] do nosso painel
[06:24 - 06:25] num terminal
[06:25 - 06:27] num terminal
[06:27 - 06:28] do servidor
[06:28 - 06:30] o DigitalOcean
[06:30 - 06:32] ele já tem um console
[06:32 - 06:32] aqui nele mesmo
[06:32 - 06:33] um console
[06:33 - 06:34] via web
[06:34 - 06:35] então não precisa
[06:35 - 06:36] instalar put
[06:36 - 06:38] configurar SSH
[06:38 - 06:38] nada disso
[06:38 - 06:39] por aqui mesmo
[06:39 - 06:40] pela web
[06:40 - 06:40] você faz
[06:40 - 06:41] então se você
[06:41 - 06:42] tá começando agora
[06:42 - 06:44] procura um sistema
[06:44 - 06:44] que te dê
[06:44 - 06:45] essas facilidades
[06:45 - 06:46] então eu vou rodar
[06:46 - 06:47] primeiro aqui
[06:47 - 06:47] o primeiro comando
[06:47 - 06:49] copiei
[06:49 - 06:50] beleza
[06:50 - 06:51] agora eu vou vir aqui
[06:51 - 06:52] e eu vou rodar
[06:52 - 06:54] o segundo comando
[06:54 - 06:55] esse comando aqui
[06:55 - 06:56] você vai rodar ele
[06:56 - 06:57] ele vai demorar
[06:57 - 06:57] um pouquinho
[06:57 - 06:59] vai demorar um pouquinho
[06:59 - 07:00] de acordo aí
[07:00 - 07:00] com a máquina
[07:00 - 07:01] que você escolheu
[07:01 - 07:03] e esse comando aqui
[07:03 - 07:04] você vai perceber
[07:04 - 07:05] que ele vai
[07:05 - 07:05] colocar uma barra
[07:05 - 07:06] de progresso
[07:06 - 07:07] aqui na tela
[07:07 - 07:09] ele vai
[07:09 - 07:10] instalar e configurar
[07:10 - 07:10] pra você
[07:10 - 07:11] o Docker
[07:11 - 07:13] o Portainer
[07:13 - 07:14] um Prox reverso
[07:14 - 07:15] ele vai fazer
[07:15 - 07:17] todo um ajuste
[07:17 - 07:18] instalar o próprio
[07:18 - 07:19] comando da Promovweb
[07:19 - 07:20] que é o comando
[07:20 - 07:21] que vai ser
[07:21 - 07:22] o responsável
[07:22 - 07:23] por lançar
[07:23 - 07:23] os aplicativos
[07:23 - 07:24] pra você
[07:24 - 07:25] e é uma economia
[07:25 - 07:26] enorme de tempo
[07:26 - 07:27] porque nesse script
[07:27 - 07:28] aí já vem
[07:28 - 07:28] tudo pronto
[07:28 - 07:30] pode ver que já começou
[07:30 - 07:32] o andamento
[07:32 - 07:33] aqui da
[07:33 - 07:34] instalação
[07:34 - 07:35] e assim que terminar
[07:35 - 07:36] tudo
[07:36 - 07:36] ele dá uma mensagem
[07:36 - 07:37] pra você
[07:37 - 07:38] que a instalação
[07:38 - 07:38] foi concluída
[07:38 - 07:39] a barra de progresso
[07:39 - 07:40] chega no final
[07:40 - 07:41] e você
[07:41 - 07:43] já tem a máquina
[07:43 - 07:44] pronta
[07:44 - 07:45] e então é só
[07:45 - 07:46] a gente adicionar
[07:46 - 07:46] o aplicativo
[07:46 - 07:48] então voltando
[07:48 - 07:49] aqui ao assunto
[07:49 - 07:50] da máquina
[07:50 - 07:52] habilita o backup
[07:52 - 07:53] sempre tenha em mente
[07:53 - 07:54] do backup
[07:54 - 07:56] Luiz eu estou testando
[07:56 - 07:57] você está testando
[07:57 - 07:58] só
[07:58 - 07:59] se não tem problema
[07:59 - 08:00] futuramente
[08:00 - 08:01] dar um pau
[08:01 - 08:02] de quebrar tudo
[08:02 - 08:03] beleza
[08:03 - 08:04] não precisa habilitar
[08:04 - 08:06] geralmente você vai habilitar
[08:06 - 08:07] o backup
[08:07 - 08:09] nesse momento
[08:09 - 08:10] quando você for
[08:10 - 08:10] realmente colocar
[08:10 - 08:11] o sistema em produção
[08:11 - 08:13] pessoal
[08:13 - 08:13] agora que a gente
[08:13 - 08:14] começou aqui
[08:14 - 08:16] a rodar
[08:16 - 08:17] enquanto roda
[08:17 - 08:17] aqui na instalação
[08:17 - 08:18] o que eu tenho que fazer
[08:18 - 08:20] eu tenho que criar
[08:20 - 08:21] uma entrada
[08:21 - 08:22] dns
[08:22 - 08:23] de dns
[08:23 - 08:24] pra esse endereço
[08:24 - 08:24] aqui
[08:24 - 08:25] então eu vou
[08:25 - 08:25] acessar aqui
[08:25 - 08:27] o meu cloudflare
[08:27 - 08:29] que é onde
[08:29 - 08:30] fica aqui
[08:30 - 08:31] o meu
[08:31 - 08:32] o meu dns
[08:32 - 08:34] e eu vou adicionar
[08:34 - 08:35] esse painel
[08:35 - 08:36] luizof.dev
[08:36 - 08:36] vai apontando
[08:36 - 08:37] pra esse ip
[08:37 - 08:38] que é o ip
[08:38 - 08:39] do meu servidor
[08:39 - 08:41] então você vai
[08:41 - 08:42] acessar aí
[08:42 - 08:43] o seu sistema
[08:43 - 08:44] o seu sistema
[08:44 - 08:45] de
[08:45 - 08:47] dns
[08:47 - 08:48] e você vai adicionar
[08:48 - 08:49] um registro
[08:49 - 08:49] do tipo
[08:49 - 08:50] a
[08:50 - 08:51] apontando
[08:51 - 08:52] pra esse ip
[08:52 - 08:52] o ip
[08:52 - 08:53] que acabou de ser criado
[08:53 - 08:54] aí
[08:54 - 08:55] na sua vps
[08:55 - 08:56] no seu digital
[08:56 - 08:57] linode
[08:57 - 08:57] enfim
[08:57 - 08:58] qualquer sistema
[08:58 - 08:59] então assim que você
[08:59 - 09:00] ver o que o sistema
[09:00 - 09:01] vai mostrar pra vocês
[09:01 - 09:01] daqui
[09:01 - 09:03] é hora de você ir lá
[09:03 - 09:04] e verificar
[09:04 - 09:04] tá bom
[09:04 - 09:05] de você vir aqui
[09:05 - 09:06] no seu sistema
[09:06 - 09:07] dns
[09:07 - 09:08] e lançar
[09:08 - 09:09] esse ip
[09:09 - 09:11] isso aqui vai ser
[09:11 - 09:12] como eu disse pra vocês
[09:12 - 09:13] o acesso
[09:13 - 09:13] do seu portainer
[09:13 - 09:15] então é importante
[09:15 - 09:16] que vocês lancem
[09:16 - 09:16] isso daqui
[09:16 - 09:17] ou antes de começar
[09:17 - 09:18] a instalação
[09:18 - 09:19] então por exemplo
[09:19 - 09:20] você veio aqui
[09:20 - 09:21] e gerou a máquina
[09:21 - 09:23] você já vai ter
[09:23 - 09:24] o ip dela
[09:24 - 09:24] aqui na frente
[09:24 - 09:25] já vai lá
[09:25 - 09:25] e já lança
[09:25 - 09:26] antes de rodar
[09:26 - 09:28] esse comando aqui
[09:28 - 09:29] é uma opção boa
[09:29 - 09:29] tá bom
[09:29 - 09:31] agora durante o processo
[09:31 - 09:32] de instalação
[09:32 - 09:34] você também pode fazer
[09:34 - 09:34] isso daí
[09:34 - 09:35] o que eu não recomendo
[09:35 - 09:37] é primeiro vocês
[09:37 - 09:38] rodarem o comando
[09:38 - 09:40] e depois lançar
[09:40 - 09:40] o dns
[09:40 - 09:41] tá errado
[09:41 - 09:42] não tá errado
[09:42 - 09:43] mas tem um probleminha
[09:43 - 09:44] aí
[09:44 - 09:46] o let's encrypt
[09:46 - 09:47] que é o sistema
[09:47 - 09:47] que vai gerar
[09:47 - 09:48] o ssl pra você
[09:48 - 09:50] vai te dar uma punição
[09:50 - 09:51] de um tempinho
[09:51 - 09:52] então você vai poder
[09:52 - 09:53] ficar um tempinho
[09:53 - 09:54] sem acessar o portainer
[09:54 - 09:55] não é obrigado
[09:55 - 09:56] acessar o portainer
[09:56 - 09:57] tá gente
[09:57 - 09:57] você pode rodar
[09:57 - 09:59] muito bem o sistema
[09:59 - 09:59] sem fazer
[09:59 - 10:00] acesso nenhum
[10:00 - 10:01] ao portainer
[10:01 - 10:02] tá bom
[10:02 - 10:03] mas se você quer
[10:03 - 10:03] já
[10:03 - 10:04] tá ansioso
[10:04 - 10:05] e já quer
[10:05 - 10:06] acessar o portainer
[10:06 - 10:07] assim que você
[10:07 - 10:08] criar a sua máquina
[10:08 - 10:09] você já tiver
[10:09 - 10:10] aqui o ip
[10:10 - 10:11] da sua máquina
[10:11 - 10:12] já lança o dns
[10:12 - 10:14] aqui do seu endereço
[10:14 - 10:14] do portainer
[10:14 - 10:15] tá
[10:15 - 10:16] apontando lá
[10:16 - 10:16] pro seu
[10:16 - 10:17] pra esse ip
[10:17 - 10:18] aqui da sua
[10:18 - 10:18] da sua máquina
[10:18 - 10:19] e aí sim
[10:19 - 10:20] você começa
[10:20 - 10:21] o processo
[10:21 - 10:22] aqui de instalação
[10:22 - 10:23] aqui já terminou
[10:23 - 10:23] né
[10:23 - 10:24] então ele dá uma mensagem
[10:24 - 10:25] de setup finalizado
[10:25 - 10:26] e aí
[10:26 - 10:27] beleza
[10:27 - 10:27] completou aqui
[10:27 - 10:28] eu posso voltar
[10:28 - 10:29] agora pro meu dashboard
[10:29 - 10:31] já não tem mais a mensagem
[10:31 - 10:32] aqui
[10:32 - 10:34] de que tá pendente
[10:34 - 10:35] a configuração
[10:35 - 10:36] do servidor
[10:36 - 10:37] o próximo passo
[10:37 - 10:38] agora é adicionar
[10:38 - 10:39] o aplicativo
[10:39 - 10:40] tá bom
[10:40 - 10:41] a gente se vê
[10:41 - 10:41] nas telas aí
[10:41 - 10:42] dos aplicativos
[10:42 - 10:43] um abraço
[10:43 - 10:45] tchau

---

## 📄 Transcrição Integral Contínua

Olá, uma vez que você gerou a sua instalação, agora você precisa fazer a configuração do servidor, então assim que você cai aqui na tela, se você gera uma instalação e cai aqui na tela do seu servidor, uma mensagem aparece ali em cima dizendo que você ainda não configurou o seu servidor, então assim que você clica nessa mensagem, o sistema te dá aqui uma instrução, você tem que rodar esses comandos aqui,
essa linha e essa linha
e aqui eu tenho algumas perguntas frequentes que é importante também ficar atento antes de colocar para rodar
a primeira de todas é que você precisa ter um Debian Linux 11 de preferência
então independente do provedor que você for utilizar, você vai ter que escolher um Debian Linux 11
a máquina tem que estar zerada, não pode ter nada nessa máquina, a máquina é limpa mesmo
e de preferência você fazer um cálculo aí de 1GB de memória para cada aplicativo que você queira colocar, então se o seu objetivo nesse servidor é colocar aí por exemplo o N2N, o Maltic, algum outro sistema, calcular 1GB para cada um, assim você consegue utilizar bem o sistema, porque se você não fizer isso daí, a sua experiência não vai ser boa, tem que ter recurso para poder as coisas funcionarem perfeitamente
então o cálculo médio aí é esse, cada sistema que você for colocar, pensa quando for contratar uma máquina, pensa em uma máquina de 1GB para cada aplicativo que você queira utilizar
aqui nesse exemplo, eu vou usar o DigitalOcean, eu gosto muito do DigitalOcean, porque para quem está começando agora, para quem não conhece muito dessas questões aqui de sistema, ele é fantástico
então ele é um painel simples, ele chama de Droplet, aqui é uma VPS, uma máquina
então assim que você entra no seu painel do DigitalOcean, é só você vir aqui em Create Droplet ou clicar nesse botão azul aqui, para você poder criar a sua máquina
você escolhe a região que você quer, geralmente a gente coloca nos Estados Unidos, está mais próximo aqui da gente
e você pode até escolher o Data Center, também vai muito
um gosto, uma opção pessoal sua
e aqui que é importante, tem que marcar um Debian
vem como Debian 11, isso aqui é importantíssimo
não pode passar, independente do provedor que você utiliza
tem que ser um Debian 11
e uma vez que você escolheu
o seu sistema operacional, colocar o tipo de máquina
aqui no DigitalOcean, por exemplo
ele tem algumas máquinas
com Intel, com AMD
uma máquina mais simples
que ele cobra um pouco menos
mas é importante
se for possível, utilizar um NVMe
que ele é um pouco mais rápido
do que um SSD normal
então se você gosta de ter um sistema rápido
se você percebe
lentidão em sistema
sempre opte por ter um disco
do tipo NVMe
e aqui eu falei para vocês
cada sistema que vocês forem utilizar
aumentar um pouquinho a máquina
1GB
para começar
para ter um One 20 rodando
para ter um Maltic rodando
está bom demais essa máquina aqui
com 1GB de memória
e uma CPU
para começar
eu não sei se você vai rodar em produção
com muita requisição
com muito lead
com muita coisa
porque é a primeira máquina
é a mais básica de todas
ela é a inicial
então entenda isso
as máquinas
tem que acompanhar
o seu uso
se o seu uso é um uso excessivo
tem que ter uma máquina
que aguenta
se você usa muito esporadicamente
então beleza
tem uma máquina dessa daqui
tá bom?
então vamos ficar atento
nisso daí
o tipo de máquina
o número de CPU
o número de memória
vai depender muito
do uso
que você tem
tem ali o grupo do Telegram
onde você pode entrar
e tirar também
ali suas dúvidas
tá bom?
aqui né
você vai poder criar
a senha da sua máquina
eu recomendo
que vocês
anotem essa senha
porque depois
não tem mais como
visualizar ela
né
e trocar a senha
também é complicado
então anota bem aí
a senha
tá?
pra não perder aí
a senha
e também aqui
o que eu recomendo
que vocês marquem aqui
pra quem for utilizar
o DigitalOcean
é o monitoramento
aqui né
aqui pessoal
é importante
que vocês habilitem
o backup
né
sempre que você for ter
custa 1 dólar 40
o backup
custa 1 dólar 40
você não perder
as suas informações
então
correr o risco
de por causa
de 1 dólar 40
você correr o risco
de perder informações
eu acho que não vale a pena
N2N
Maltic
a maioria dos sistemas
que a gente usa
no promovo web
são sistemas
onde você vai
armazenar suas informações
então você tem que ter
uma segurança
uma garantia
então independente
do provedor
que você está utilizando
habilite o backup
é importantíssimo
ter o backup
tá bom
então sempre
sempre habilite
aqui o seu backup
e aí você vai
criar
então aqui
a sua
a sua máquina
né
é um processo
rápido
o DigitalOcean
aqui
e a maioria
dos provedores
eles criam
uma máquina ali
em um ou dois minutos
não passa disso
né
e você vai poder
acompanhar
pelo próprio painel
aqui
o andamento
da criação da máquina
o que é importante
pessoal
voltando aí um pouco
em relação
são as especificações
as especificações
da máquina
deixa anotado
isso daí
tenha sempre em mente
cada aplicativo
um giga de memória
uma CPU
Luiz
eu posso pegar uma máquina
com quatro giga
e duas CPUs
beleza
você vai colocar
quatro aplicativos
ali dentro
tá
não necessariamente
você vai ter que ter
muita CPU
muita memória
mas é uma média boa
você vai ter
uma máquina ainda
com um custo
muito bom
e você vai ter
máquina
para que o sistema
pelo menos
possa ser testado
de verdade
uma máquina
muito pequena
pessoal
é complicado
porque fica lento
talvez trava
talvez fica reiniciando
não vale a pena
não é uma boa experiência
tá bom
então aqui
a máquina já foi criada
então a gente já
criei aqui a máquina
eu gosto do DigitalOcean
porque eu preciso
rodar esse comando
aqui
do nosso painel
num terminal
num terminal
do servidor
o DigitalOcean
ele já tem um console
aqui nele mesmo
um console
via web
então não precisa
instalar put
configurar SSH
nada disso
por aqui mesmo
pela web
você faz
então se você
tá começando agora
procura um sistema
que te dê
essas facilidades
então eu vou rodar
primeiro aqui
o primeiro comando
copiei
beleza
agora eu vou vir aqui
e eu vou rodar
o segundo comando
esse comando aqui
você vai rodar ele
ele vai demorar
um pouquinho
vai demorar um pouquinho
de acordo aí
com a máquina
que você escolheu
e esse comando aqui
você vai perceber
que ele vai
colocar uma barra
de progresso
aqui na tela
ele vai
instalar e configurar
pra você
o Docker
o Portainer
um Prox reverso
ele vai fazer
todo um ajuste
instalar o próprio
comando da Promovweb
que é o comando
que vai ser
o responsável
por lançar
os aplicativos
pra você
e é uma economia
enorme de tempo
porque nesse script
aí já vem
tudo pronto
pode ver que já começou
o andamento
aqui da
instalação
e assim que terminar
tudo
ele dá uma mensagem
pra você
que a instalação
foi concluída
a barra de progresso
chega no final
e você
já tem a máquina
pronta
e então é só
a gente adicionar
o aplicativo
então voltando
aqui ao assunto
da máquina
habilita o backup
sempre tenha em mente
do backup
Luiz eu estou testando
você está testando
só
se não tem problema
futuramente
dar um pau
de quebrar tudo
beleza
não precisa habilitar
geralmente você vai habilitar
o backup
nesse momento
quando você for
realmente colocar
o sistema em produção
pessoal
agora que a gente
começou aqui
a rodar
enquanto roda
aqui na instalação
o que eu tenho que fazer
eu tenho que criar
uma entrada
dns
de dns
pra esse endereço
aqui
então eu vou
acessar aqui
o meu cloudflare
que é onde
fica aqui
o meu
o meu dns
e eu vou adicionar
esse painel
luizof.dev
vai apontando
pra esse ip
que é o ip
do meu servidor
então você vai
acessar aí
o seu sistema
o seu sistema
de
dns
e você vai adicionar
um registro
do tipo
a
apontando
pra esse ip
o ip
que acabou de ser criado
aí
na sua vps
no seu digital
linode
enfim
qualquer sistema
então assim que você
ver o que o sistema
vai mostrar pra vocês
daqui
é hora de você ir lá
e verificar
tá bom
de você vir aqui
no seu sistema
dns
e lançar
esse ip
isso aqui vai ser
como eu disse pra vocês
o acesso
do seu portainer
então é importante
que vocês lancem
isso daqui
ou antes de começar
a instalação
então por exemplo
você veio aqui
e gerou a máquina
você já vai ter
o ip dela
aqui na frente
já vai lá
e já lança
antes de rodar
esse comando aqui
é uma opção boa
tá bom
agora durante o processo
de instalação
você também pode fazer
isso daí
o que eu não recomendo
é primeiro vocês
rodarem o comando
e depois lançar
o dns
tá errado
não tá errado
mas tem um probleminha
aí
o let's encrypt
que é o sistema
que vai gerar
o ssl pra você
vai te dar uma punição
de um tempinho
então você vai poder
ficar um tempinho
sem acessar o portainer
não é obrigado
acessar o portainer
tá gente
você pode rodar
muito bem o sistema
sem fazer
acesso nenhum
ao portainer
tá bom
mas se você quer
já
tá ansioso
e já quer
acessar o portainer
assim que você
criar a sua máquina
você já tiver
aqui o ip
da sua máquina
já lança o dns
aqui do seu endereço
do portainer
tá
apontando lá
pro seu
pra esse ip
aqui da sua
da sua máquina
e aí sim
você começa
o processo
aqui de instalação
aqui já terminou
né
então ele dá uma mensagem
de setup finalizado
e aí
beleza
completou aqui
eu posso voltar
agora pro meu dashboard
já não tem mais a mensagem
aqui
de que tá pendente
a configuração
do servidor
o próximo passo
agora é adicionar
o aplicativo
tá bom
a gente se vê
nas telas aí
dos aplicativos
um abraço
tchau
