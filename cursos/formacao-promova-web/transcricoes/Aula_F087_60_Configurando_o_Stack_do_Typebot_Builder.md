---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F087"
message_id: 89
tamanho_mb: 209.57
atualizado: 2026-10-19
---

# #F087 60. Configurando o Stack do Typebot Builder

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `209.57 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Pessoal, então com o stack em mãos aqui, tá? Eu vou abrir então o stack do builder. Primeiro vamos mexer aqui no builder, tá? Eu vou passar com vocês aqui pelas configurações do stack e também pelas variáveis de ambiente aqui nesse vídeo, tá bom?
[00:17 - 00:27] Pessoal, o Typebot, então eu vou chamar esse serviço de Typebot Builder, tá? Então aqui na minha rede vai ter esse Typebot Builder, o outro serviço vai ser o Typebot Viewer, tá?
[00:28 - 00:34] Lembrando que você pode customizar esse nome aqui, tá bom? E aí pessoal, eu vou usar uma imagem que é o Typebot 2.
[00:35 - 00:48] Atualmente, na gravação dessa aula, a versão major do Typebot é a versão 2. Inclusive, aqui ó, você vai ter acesso ao Docker Hub do Typebot pra você poder acompanhar as versões.
[00:48 - 00:54] Então, olha só, da gravação aqui dessa aula, tem 22 dias que saiu uma versão latest dele, tá bom?
[00:54 - 00:58] A versão atual, né? Quando eu tô gravando aqui esse vídeo é a 2.26.
[00:59 - 01:10] O Typebot, pessoal, ele faz um termo interessante aqui em relação às imagens, que é o seguinte, eu vou ter o next, geralmente no next eu vou ter a versão beta do Typebot.
[01:10 - 01:14] A latest é sempre a versão, a última versão estável.
[01:14 - 01:19] E de novo, pessoal, não vou recomendar vocês usarem a versão latest, tá bom?
[01:19 - 01:22] A gente vai usar uma versão específica.
[01:22 - 01:27] No caso aqui, pessoal, eu tenho tanto a versão 2 quanto a 2.26.
[01:28 - 01:36] E basicamente é o seguinte, se eu for na 2.26, por exemplo, ou quando você estiver assistindo esse vídeo aí, a versão atual que tiver,
[01:37 - 01:38] eu posso vir aqui e fixar.
[01:38 - 01:41] Eu quero a versão 2.26, por exemplo.
[01:42 - 01:48] Sempre que eu atualizar o meu Typebot, sempre que eu reiniciar o serviço, mudar alguma configuração, ele vai manter essa versão pra mim.
[01:49 - 01:57] Se eu venho aqui e uso só a versão 2, cada novo release que sair dentro da versão 2, ele vai manter pra mim também.
[01:58 - 02:03] Então aqui eu evito de ir pra versão 3, quando sair a versão 3.
[02:03 - 02:09] Lembrar sempre, pessoal, quando sai algum release, alguma versão, a gente vai ter o famoso breaking changes, né?
[02:09 - 02:13] São mudanças que tem e que quebram compatibilidade.
[02:13 - 02:19] Então provavelmente a versão 3 não vai ser compatível com a versão 2 se um dia no futuro sair a versão 3.
[02:20 - 02:26] Então aqui eu informo pra eles no Typebot, eu quero usar qualquer versão da versão 2.
[02:27 - 02:30] Isso aqui, pessoal, tá ok de funcionar.
[02:30 - 02:34] Eu prefiro que você venha aqui e especifique diretamente o número.
[02:35 - 02:37] No caso aqui, é a 2.26.
[02:38 - 02:42] Então eu vou vir aqui e eu vou colocar 2.26 na minha imagem.
[02:42 - 02:45] Então eu vou usar o Builder na versão 2.26.
[02:46 - 02:49] Isso aqui, pessoal, não é obrigado a fazer isso, tá?
[02:49 - 02:50] Você pode usar a latest.
[02:50 - 02:58] Eu particularmente gosto de utilizar aqui uma versão específica, porque eu vou ficar amarrado nela.
[02:58 - 03:04] Conforme for saindo o update, eu vou testando os updates antes de vir aqui e pôr em produção para os meus clientes, tá?
[03:05 - 03:08] Então é uma segurança que você tem em relação ao controle de versão, tá?
[03:09 - 03:10] Aqui, pessoal, eu vou ter a rede.
[03:11 - 03:14] Então nesse curso, a rede se chama Network Swarm Public.
[03:14 - 03:21] Se você tem um servidor configurado em versos anteriores, nos nossos cursos anteriores, a rede é só Network Public.
[03:21 - 03:23] É só você ver o nome da sua rede.
[03:24 - 03:26] Luiz, como que eu vejo o nome da rede?
[03:26 - 03:29] Pessoal, abriu o Portainer, Networks.
[03:29 - 03:32] Vocês vão ver aqui a listinha de redes do seu Portainer.
[03:32 - 03:34] Você vai ter aqui a rede Overlay.
[03:34 - 03:36] A rede Ingress é uma rede padrão do Docker.
[03:37 - 03:38] Então é a outra rede Overlay que você vai ter.
[03:39 - 03:41] No nosso caso aqui, é a Network Swarm Public.
[03:41 - 03:46] Com certeza a sua rede se chama Network Public ou Network Swarm Public.
[03:46 - 03:49] É esse nome que você vai vir e vai colocar aqui, tá bom?
[03:50 - 03:51] Nessa rede.
[03:52 - 03:54] Luiz, customizei o nome da rede.
[03:54 - 03:55] Beleza, pessoal?
[03:55 - 04:03] Só lembra, tem que mudar aqui e tem que vir aqui embaixo no stack e também colocar aqui embaixo o nome da rede que você customizou, tá bom?
[04:04 - 04:07] E aí, pessoal, a gente cai aqui nas variáveis de ambiente.
[04:07 - 04:10] O Typebot, como vocês podem ver aqui, ele não é complexo.
[04:10 - 04:13] Ele é relativamente simples de configurar.
[04:14 - 04:18] Basicamente, pessoal, eu tenho que dar uma atenção maior aqui nesse database URL.
[04:19 - 04:29] Como eu vou usar o PostGris como banco de dados, então é uma string de conexão do PostGris que vocês vão ficar muito acostumados a utilizar porque vários sistemas usam esse padrão aqui.
[04:30 - 04:33] Alguns sistemas, como no caso do NHN, ele quebrou, né?
[04:33 - 04:35] Cada parâmetro ali é uma variável diferente.
[04:36 - 04:43] Outros sistemas, e é cada vez mais comum acontecer isso, de usarem aqui diretamente a string de conexão.
[04:43 - 04:45] Então, você não vai preencher cada item em uma variável diferente.
[04:46 - 04:48] No fim, pessoal, dá na mesma, tá?
[04:48 - 04:50] É o desenvolvedor lá que optou por fazer assim.
[04:50 - 04:55] Esse modelo aqui, ó, é cada vez mais comum de vocês verem ele funcionar.
[04:55 - 04:56] Basicamente é o seguinte.
[04:57 - 04:59] PostGris SQL é o driver.
[04:59 - 05:01] Informa qual que é o banco que eu vou utilizar.
[05:01 - 05:04] O Typebot, pessoal, só tem suporte ao PostGris.
[05:04 - 05:07] Aqui vem o usuário e aqui vem a senha.
[05:08 - 05:14] O usuário PostGris, pessoal, já é um usuário padrão do seu servidor, do seu PostGris.
[05:14 - 05:18] E a senha é a senha que você definiu lá quando você criou o PostGris.
[05:18 - 05:23] Aqui no Curso do que a gente teve uma aula de configurar o PostGris, então essa senha aqui é a que você colocou lá.
[05:24 - 05:27] Então, PostGris é o usuário, dois pontos, a senha.
[05:28 - 05:30] Arroba o nome do PostGris na sua rede.
[05:30 - 05:33] Na nossa rede aqui, pessoal, o PostGris se chama PostGris mesmo.
[05:33 - 05:35] É o mesmo nome do serviço.
[05:35 - 05:38] Então, eu vou abrir aqui meu Swarm, por exemplo, ó.
[05:38 - 05:40] Eu venho aqui, eu vou ter os stacks.
[05:41 - 05:42] Eu vou ter aqui o PostGris.
[05:43 - 05:44] Aquele nome lá é esse nome aqui, ó.
[05:45 - 05:48] Então, esse nome que é o nome do meu serviço, PostGris.
[05:48 - 05:54] Então, caso você tenha customizado aquele nome do banco de dados lá, vai ter que pôr esse mesmo nome aqui, tá?
[05:54 - 05:58] Mas se você seguir o padrão do curso, pessoal, não precisa mexer nada aqui, tá?
[05:58 - 06:01] Só tem que colocar a senha que você optou aqui.
[06:01 - 06:08] A porta é a 5A32, a porta padrão do PostGris, barra o nome do banco de dados.
[06:08 - 06:10] Então, a gente vai ter que criar um banco de dados chamado TypeBot.
[06:11 - 06:16] Caso você venha ter várias instalações TypeBot no mesmo servidor, você vai ter que ter um banco para cada um.
[06:17 - 06:20] Aí você põe o nome do banco, o nome do cliente, enfim.
[06:20 - 06:26] Nosso caso aqui, como é um servidor só, um TypeBot só, então eu vou chamar o banco de TypeBot mesmo, tá?
[06:26 - 06:35] Então, bem simples, usuário, dois pontos senha, arroba o nome do hostname, dois pontos porta, barra TypeBot.
[06:35 - 06:40] Super simples o funcionamento aqui dessa string de conexão.
[06:40 - 06:50] E aqui, pessoal, veio um ponto importante e eu sempre falo com vocês o seguinte, pessoal, tem que ter a stack na máquina, tem que ter a stack com vocês aqui, tá?
[06:50 - 06:53] Por que, pessoal, que eu falo insistentemente isso com vocês, né?
[06:54 - 07:04] Porque nesse caso aqui, por exemplo, esse Encryption Secret, ele vai criptografar e descriptografar todas as credenciais que eu configurar no TypeBot.
[07:05 - 07:12] Se eu tiver um backup do TypeBot, vamos imaginar uma situação que perdi, travou o servidor, mas eu tenho lá um backup do banco.
[07:13 - 07:19] Mesmo com o backup do banco, sem essa chave aqui, eu não consigo fazer muita coisa, né?
[07:19 - 07:24] Eu vou ter que recriar todas as minhas credenciais, um bate no transtorno para a gente poder fazer isso daí.
[07:24 - 07:33] Então, pessoal, por isso que eu falo para vocês que tem que manter um stack com vocês, tem que deixar uma cópia dele com vocês aí, porque vocês não podem perder.
[07:33 - 07:40] O NHN também tem uma variável dessa, o TypeBot tem, a maioria dos sistemas vão ter uma variável dessa, tá?
[07:40 - 07:43] Então, por favor, salvem com cuidado aí a sua stack.
[07:44 - 07:46] Aqui, pessoal, tem algumas observações importantes para vocês, tá?
[07:47 - 07:52] Tem que ter exatamente 32 caracteres, não pode ter nem mais e nem menos.
[07:52 - 08:02] E aqui tem esse link para você poder acessar esse site do Avast e gerar uma senha grande aqui, tá?
[08:03 - 08:05] Coloca maiúsculo, coloca minúsculo e número.
[08:06 - 08:07] Pessoal, não precisa colocar caráter especial.
[08:08 - 08:10] O stack ali, ele é meio chatinho com isso daí.
[08:10 - 08:13] Mas você tem que vir aqui e colocar 32, ó.
[08:13 - 08:13] 32.
[08:16 - 08:16] 32.
[08:17 - 08:19] Toda vez que você apertar aqui, ó, ele vai gerar um novo para você.
[08:20 - 08:22] Chegou no valor aqui, ó, copia.
[08:23 - 08:24] Ele vai dar um alertinho que ele copiou para você.
[08:25 - 08:27] Você vem aqui e cola esse valor aqui, ó.
[08:29 - 08:31] Então, você vai poder vir aqui e colar esse valor.
[08:32 - 08:35] Colou esse valor, nunca mais vai poder mexer nisso daqui.
[08:36 - 08:39] Esse valor vai ficar aqui nesse stack e no stack do viewer também.
[08:39 - 08:41] Você nunca vai poder editar esse valor aqui.
[08:41 - 08:43] É um valor fixo, salvo.
[08:43 - 08:45] A sua instalação depende desse valor aqui.
[08:45 - 08:48] Depende desse Encryption Secret.
[08:48 - 08:50] Então, guarde o seu stack em cuidado.
[08:50 - 08:52] Não salva esse Tecno Portainer.
[08:53 - 08:55] Salva na sua máquina e copia ele.
[08:55 - 08:57] Faz uma cópia para o Portainer.
[08:57 - 08:59] Mas diretamente, pessoal, não façam isso, tá?
[09:00 - 09:03] Aqui, pessoal, o Typebot tem uma opção
[09:03 - 09:06] de você poder configurar um tipo de plano para ele, né?
[09:07 - 09:08] Então, no nosso caso aqui, pessoal,
[09:08 - 09:09] vamos configurar o plano Unlimited.
[09:09 - 09:12] Então, assim que você criar um usuário nele,
[09:12 - 09:15] ele vai vir ilimitado com todos os recursos disponíveis, tá bom?
[09:16 - 09:19] Aqui eu vou ter esse Next Out URL, pessoal.
[09:19 - 09:22] Aqui vem o primeiro item, né?
[09:22 - 09:29] Eu configurei o DNS com vocês, que é o bot editor agenciacinca.com.br
[09:29 - 09:35] Então, esse daqui é o endereço do meu editor, tá?
[09:35 - 09:39] Aqui nesse Next Out URL vai ficar o endereço do seu editor.
[09:40 - 09:46] Aqui no Next Public Viewer URL vai ficar o nosso endereço, que é o atendimento, né?
[09:46 - 09:55] atendimento, arroba, atendimento.agenciacinca.com.br
[09:55 - 10:01] Então, aqui, pessoal, ó, Next Out URL, o endereço do editor.
[10:03 - 10:07] Next Public Viewer URL, o endereço público.
[10:07 - 10:12] Os dois endereços que vocês configuraram lá no Cloudflare ou no seu DNS aí.
[10:12 - 10:16] O Next Out internal URL vai ser sempre localhost 3000, tá?
[10:17 - 10:19] Aqui, pessoal, tem uma variável que é importante vocês conhecerem,
[10:20 - 10:22] que é a disable signup, que está como true, tá?
[10:23 - 10:27] Que é o seguinte, eu acho que seria mais fácil se chamar enable signup, né?
[10:27 - 10:28] Mas é disable.
[10:29 - 10:35] Nesse caso, eu estou desabilitando que as pessoas se inscrevam no meu tapbot.
[10:35 - 10:38] Na grande maioria dos casos, é isso que você quer.
[10:38 - 10:41] Você não quer deixar livre ali para qualquer um entrar e se cadastrar.
[10:42 - 10:48] Lembrando, pessoal, que qualquer um vai poder entrar e se cadastrar e já vai receber logo de cara aqui o Unlimited, tá?
[10:48 - 10:54] Então, se você vai rodar para você, para o seu cliente, você não vai montar um SAS, com isso daí,
[10:54 - 10:57] essa opção tem que estar como true aqui, ó.
[10:57 - 11:01] Como true, eu estou desabilitando esse cadastro.
[11:01 - 11:06] Se eu colocar falso, eu estou habilitando esse cadastro das pessoas, tá?
[11:06 - 11:09] Aqui, pessoal, vai ter o endereço do admin e-mail.
[11:10 - 11:15] E aqui vai ser agenciacinca.com, que é o meu endereço.
[11:16 - 11:17] Aqui, tá, pessoal?
[11:18 - 11:19] Aqui é o seguinte, pessoal.
[11:21 - 11:23] Nesse caso, como eu desabilitei o signup,
[11:23 - 11:26] esse daqui vai ser o usuário raiz.
[11:26 - 11:31] Ou seja, esse daqui vai ser o usuário que efetivamente vai conseguir logar no Typebot.
[11:31 - 11:34] Ele vai ser o primeiro usuário do Typebot.
[11:34 - 11:37] Então, tem que colocar aqui um e-mail válido.
[11:37 - 11:41] E quando você for fazer login, tem que fazer login com esse e-mail aqui.
[11:42 - 11:45] Depois que você criou esse e-mail, logou nesse e-mail,
[11:45 - 11:51] você até pode criar mais workspace lá dentro e convidar pessoas de fora.
[11:51 - 11:53] Mas entenda, esse daqui é o admin.
[11:54 - 11:55] Esse daqui é o primeiro usuário.
[11:56 - 11:58] É o usuário mais importante, tá?
[11:58 - 12:02] Então, eu não posso perder esse e-mail aqui.
[12:02 - 12:03] No meu caso, né?
[12:03 - 12:07] Eu estou usando aqui uma conta, agenciacinca.gmail.com
[12:07 - 12:10] Você coloca aí o seu e-mail, o e-mail principal da sua empresa,
[12:11 - 12:12] o que você achar mais fácil, tá?
[12:13 - 12:16] E aí, pessoal, a gente chega na partezinha mais chata
[12:16 - 12:18] que eu conversei com vocês no vídeo anterior
[12:18 - 12:21] para a gente configurar aqui o SMTP.
[12:21 - 12:24] Então, aqui, o que está padrão para vocês aqui
[12:24 - 12:29] é utilizar o SMTP de HTP.
[12:29 - 12:30] Então, se você rodou aquele stack
[12:30 - 12:33] e você não mexer aqui, está funcionando.
[12:34 - 12:37] Você vai receber o login do Typebot com o meu remetente, tá?
[12:38 - 12:39] E aqui, pessoal, é o seguinte.
[12:39 - 12:43] Luiz, eu quero configurar o SendGrid
[12:43 - 12:46] ou eu quero configurar um outro SMTP
[12:46 - 12:48] que eu tenho liberdade aqui de configurar.
[12:48 - 12:54] É só você preencher o usuário, a senha, o host, a porta
[12:54 - 12:55] e se ele tem SSL ou não.
[12:56 - 12:59] No caso do SMTP de HTP,
[12:59 - 13:02] ele não tem segurança porque ele roda na porta 25.
[13:03 - 13:06] O hostname dele vai ser SMTP de HTP.
[13:06 - 13:09] Usuário é user, a senha é senha, tá?
[13:09 - 13:10] E aqui, pessoal, ó,
[13:11 - 13:14] deixei também o padrão do meu remetente, tá bom?
[13:14 - 13:16] Nesse caso aqui, ó, está como contato
[13:16 - 13:17] arroba promovoe.com
[13:17 - 13:20] Se você for utilizar o meu endereço lá
[13:20 - 13:22] do SMTP de HTP,
[13:23 - 13:23] mantenha aqui.
[13:24 - 13:26] Se você for utilizar o seu, você pode vir
[13:26 - 13:27] e pode customizar.
[13:28 - 13:30] Luiz, eu vou usar o SendGrid, cara.
[13:30 - 13:30] Beleza, pessoal.
[13:31 - 13:32] Eu vou deixar aqui pra vocês, ó,
[13:33 - 13:36] essa página aqui, a documentação do SendGrid
[13:36 - 13:38] pra que você possa configurar.
[13:38 - 13:39] Então, olha só.
[13:40 - 13:41] Você vai utilizar aqui, ó,
[13:42 - 13:44] smtp.sendgrid.net
[13:44 - 13:46] Esse aqui é o host, tá?
[13:46 - 13:48] O hostname aqui, ó.
[13:48 - 13:49] O SMTP host.
[13:50 - 13:52] Você vai colocar o usuário.
[13:52 - 13:55] O usuário vai se chamar API Key.
[13:55 - 13:57] Então, esse usuário aqui vai ser API Key.
[13:58 - 14:01] A senha, você vai gerar uma senha
[14:01 - 14:02] lá no painel do SendGrid
[14:02 - 14:04] e vai utilizar aqui,
[14:04 - 14:05] lá no nosso curso de mouse,
[14:05 - 14:06] que eu fiz isso, né?
[14:06 - 14:07] Eu configurei o mouse.
[14:07 - 14:08] Dá uma olhadinha lá
[14:08 - 14:09] pra você poder ver como é que é
[14:09 - 14:11] essa configuração.
[14:12 - 14:13] A porta, pessoal,
[14:13 - 14:14] que ele sugere aqui, ó,
[14:14 - 14:16] é a porta 587.
[14:17 - 14:19] Inclusive, se você for pedir
[14:19 - 14:20] em algum provedor,
[14:21 - 14:23] a Retner, o DigitalOcean,
[14:23 - 14:24] você vai ter que pedir pra ele,
[14:24 - 14:26] olha, eu quero mandar e-mail
[14:26 - 14:28] nesse servidor de SMTP
[14:28 - 14:30] nessa porta aqui.
[14:31 - 14:32] É isso que você tem que mandar pra ele, tá?
[14:33 - 14:34] Bem simples, pessoal.
[14:34 - 14:35] No caso do SendGrid,
[14:35 - 14:36] tem que vir aqui, ó,
[14:36 - 14:37] e marcar como true
[14:37 - 14:38] essa opção aqui, tá?
[14:38 - 14:40] No caso do SMTP e do HTP,
[14:40 - 14:42] você vai marcar como false, tá?
[14:43 - 14:45] E aqui vem a parte do Minio.
[14:45 - 14:46] Então, a gente já configurou
[14:46 - 14:48] o Minio no nosso servidor, né?
[14:48 - 14:50] Eu tenho aqui o meu Minio
[14:50 - 14:52] aqui no meu sistema.
[14:52 - 14:53] Deixa eu passar pra vocês verem aqui, ó.
[14:53 - 14:55] Lá no nosso curso de gestão de VPS,
[14:55 - 14:56] a gente configurou ele, né?
[14:57 - 14:58] Então, cadê aqui o Minio?
[14:59 - 15:01] Eu tenho aqui o Minio rodando.
[15:03 - 15:05] O endereço dele é o MinioConsole,
[15:05 - 15:06] arroba agência sinca.
[15:06 - 15:08] Eu vou abrir esse endereço, tá, pessoal?
[15:08 - 15:10] Eu vou abrir aqui esse MinioConsole.
[15:10 - 15:12] O endereço público dele,
[15:13 - 15:14] do meu Minio,
[15:14 - 15:15] vai ser
[15:15 - 15:18] s3.agência sinca.
[15:19 - 15:20] No caso, ó,
[15:20 - 15:21] o usuário é esse daqui.
[15:21 - 15:22] Então, eu vou copiar esse usuário
[15:22 - 15:24] e eu vou copiar essa senha
[15:24 - 15:27] pra poder fazer o login aqui no meu Minio.
[15:29 - 15:29] Vim aqui, ó.
[15:30 - 15:31] Fiz login e senha.
[15:31 - 15:33] Pessoal, você pode vir aqui no Typebot
[15:33 - 15:35] e eu usar também
[15:35 - 15:37] esse usuário e senha, tá?
[15:37 - 15:39] Então, aqui no Secret Key,
[15:39 - 15:41] você pode pôr sua senha.
[15:41 - 15:43] No Access Key, você pode pôr o usuário, tá?
[15:44 - 15:45] Então, vamos fazer isso?
[15:45 - 15:45] Vamos vir aqui.
[15:46 - 15:47] Eu vou copiar o meu User.
[15:49 - 15:50] O meu User,
[15:50 - 15:51] ele vai vir aqui, ó,
[15:51 - 15:52] como Access Key
[15:52 - 15:54] e o meu...
[15:54 - 15:55] a minha senha
[15:55 - 15:58] vai virar aqui um Secret Key.
[15:59 - 16:00] Eu vou ter que criar um Bucket
[16:00 - 16:02] e especificar o nome
[16:02 - 16:04] do endereço do meu Minio.
[16:04 - 16:06] O meu Minio, pessoal, ó,
[16:06 - 16:07] é esse daqui, ó.
[16:07 - 16:08] O Minio Server URL.
[16:09 - 16:10] Eu vou copiar esse endereço
[16:10 - 16:11] e vou colocar aqui, ó.
[16:12 - 16:13] E o Bucket
[16:13 - 16:15] eu vou chamar de Typebot mesmo, tá?
[16:15 - 16:17] Então, eu vou vir aqui no meu Minio agora
[16:17 - 16:18] e eu vou criar aqui, ó.
[16:18 - 16:19] Aqui em Buckets.
[16:21 - 16:22] Create Bucket.
[16:22 - 16:24] Eu vou chamar de Typebot
[16:24 - 16:27] pra ficar tudo alinhadinho, né?
[16:27 - 16:28] Ó, vou vir aqui e vou criar esse...
[16:28 - 16:30] esse Bucket Typebot.
[16:30 - 16:31] Ele tá aqui, ó.
[16:31 - 16:32] Prontinho e configurado.
[16:33 - 16:34] Você pode vir aqui, pessoal.
[16:35 - 16:36] Aqui no seu...
[16:36 - 16:38] no seu Typebot,
[16:39 - 16:40] no seu Bucket
[16:40 - 16:42] e configurar regras
[16:42 - 16:43] caso você queira.
[16:43 - 16:44] Tá vendo aqui, ó.
[16:44 - 16:45] Regras de...
[16:45 - 16:45] de uso.
[16:46 - 16:47] Se você quer que tenha
[16:47 - 16:47] replicação,
[16:48 - 16:48] versionamento.
[16:49 - 16:51] É igualzinho, é o S3, tá?
[16:51 - 16:52] Você pode vir aqui, ó,
[16:52 - 16:54] e colocar uma...
[16:54 - 16:55] um asterisco
[16:55 - 16:56] aqui em Anonymous.
[16:56 - 16:58] E você vem aqui
[16:58 - 16:59] e põe...
[16:59 - 16:59] Cadê aqui?
[16:59 - 17:00] A opção
[17:00 - 17:01] Rede Only.
[17:01 - 17:02] Qualquer pessoa vai poder
[17:02 - 17:04] vir aqui e acessar
[17:04 - 17:06] esse seu Bucket.
[17:06 - 17:07] Feito isso, pessoal,
[17:07 - 17:08] tá pronto.
[17:08 - 17:09] Tá configurado também
[17:09 - 17:09] aqui o Minio.
[17:10 - 17:10] Tá?
[17:10 - 17:11] Então, você vai colocar
[17:11 - 17:12] usuário e a senha
[17:12 - 17:13] do Minio,
[17:13 - 17:14] o nome do seu Bucket
[17:14 - 17:15] e o endereço
[17:15 - 17:17] do seu Minio público, né?
[17:17 - 17:17] O endereço público
[17:17 - 17:18] do seu Minio.
[17:18 - 17:19] Criou o Bucket, pessoal?
[17:19 - 17:20] Vem aqui em Anonymous
[17:20 - 17:22] e coloca essa regrinha.
[17:22 - 17:23] É um asterisco
[17:23 - 17:24] e a opção
[17:24 - 17:24] Rede Only.
[17:25 - 17:26] Significa que o seu Bucket
[17:26 - 17:28] tá público e tá livre
[17:28 - 17:29] pras pessoas poderem ler.
[17:29 - 17:31] Porém, só você vai poder
[17:31 - 17:32] criar um arquivo ali.
[17:32 - 17:32] No caso,
[17:33 - 17:34] o Typebot vai criar
[17:34 - 17:35] um arquivo ali, tá?
[17:35 - 17:36] Eu vim aqui, pessoal, ó.
[17:36 - 17:37] Eu posso continuar, então.
[17:38 - 17:39] Aqui no Deploy.
[17:40 - 17:41] Eu vou rodar o editor
[17:41 - 17:42] com uma réplica só.
[17:43 - 17:44] Ele não é replicado, tá?
[17:45 - 17:46] Você pode escolher
[17:46 - 17:47] aonde você vai rodar ele.
[17:47 - 17:48] No meu caso aqui,
[17:48 - 17:49] eu vou rodar no meu Manager,
[17:50 - 17:50] tá?
[17:50 - 17:51] Mas você pode ter uma máquina
[17:51 - 17:53] só pra rodar o seu editor
[17:53 - 17:54] do Typebot.
[17:55 - 17:55] E de novo, pessoal,
[17:55 - 17:57] definir aqui um limite, tá?
[17:57 - 17:58] O limite de uma CPU
[17:58 - 18:00] e um giga de memória.
[18:00 - 18:01] Eu recomendo, pessoal,
[18:01 - 18:02] que você defina
[18:02 - 18:03] dessa maneira.
[18:03 - 18:05] Uma CPU e um giga.
[18:05 - 18:06] Luiz, mas é pouco.
[18:06 - 18:07] Sim, mas você vai ter uma base.
[18:08 - 18:09] Se você ver que a CPU
[18:09 - 18:10] bateu 100%,
[18:10 - 18:12] que a memória bateu 100%,
[18:12 - 18:13] aí você vem aqui
[18:13 - 18:15] e aumenta mais um pouquinho, tá?
[18:15 - 18:15] Então, assim,
[18:15 - 18:17] você vai aumentando
[18:17 - 18:17] o recurso
[18:17 - 18:19] conforme necessário, tá?
[18:20 - 18:21] E aqui eu vou ter
[18:21 - 18:23] as regras do Traffic, né?
[18:23 - 18:24] Então, o que vocês vão
[18:24 - 18:25] ter que se atentar aqui
[18:25 - 18:25] é o seguinte.
[18:25 - 18:27] É meu bot editor.
[18:27 - 18:28] No meu caso,
[18:28 - 18:29] que é o agência
[18:29 - 18:34] sinca.com.br
[18:34 - 18:38] e você vai poder
[18:38 - 18:39] colocar aqui, então,
[18:39 - 18:40] o endereço que você quer
[18:40 - 18:42] do seu editor, tá, gente?
[18:42 - 18:43] Então, esse daqui
[18:43 - 18:44] é o endereço do meu.
[18:44 - 18:45] Você vai vir aqui
[18:45 - 18:47] e colocar o endereço do seu.
[18:47 - 18:48] O mesmo endereço
[18:48 - 18:50] que você colocou aqui, ó,
[18:50 - 18:51] nas variáveis de ambiente, tá?
[18:51 - 18:52] Então, eu estou informando
[18:52 - 18:53] para o Traffic
[18:53 - 18:54] que qualquer requisição
[18:54 - 18:55] que chegar aqui
[18:55 - 18:57] é para ele encaminhar
[18:57 - 18:58] para esse serviço
[18:58 - 19:00] do Typebot Builder
[19:00 - 19:01] na porta 3000,
[19:01 - 19:03] que é onde ele funciona, tá?
[19:03 - 19:05] Eu vou redirecionar
[19:05 - 19:06] qualquer requisição
[19:06 - 19:07] para HTTPS
[19:07 - 19:08] e eu vou usar
[19:08 - 19:09] o Let's Encrypt
[19:09 - 19:10] para gerar um SSL
[19:10 - 19:11] para mim.
[19:11 - 19:12] Super simples, pessoal.
[19:13 - 19:13] No caso aqui
[19:13 - 19:14] do Typebot,
[19:14 - 19:15] eu não tenho volume,
[19:15 - 19:16] ele não tem opção
[19:16 - 19:17] de volume, né?
[19:17 - 19:18] E eu vou ter aqui
[19:18 - 19:18] a rede,
[19:18 - 19:19] o network
[19:19 - 19:20] que eu configurei, né?
[19:20 - 19:21] Então, no nosso curso
[19:21 - 19:21] aqui, então,
[19:21 - 19:22] para recapitular, né?
[19:23 - 19:24] É o network
[19:24 - 19:25] swarm public
[19:25 - 19:25] e aqui embaixo
[19:25 - 19:27] também é network
[19:27 - 19:28] swarm public.
[19:28 - 19:28] Pessoal,
[19:29 - 19:30] faz de novo essa aula,
[19:30 - 19:31] presta atenção
[19:31 - 19:31] aqui na hora
[19:31 - 19:32] de configurar o SMTP,
[19:33 - 19:33] presta atenção
[19:33 - 19:35] na hora de configurar
[19:35 - 19:35] aqui o Minion,
[19:35 - 19:36] é super simples,
[19:37 - 19:37] super fácil,
[19:38 - 19:39] está com dúvida,
[19:39 - 19:40] tira um print
[19:40 - 19:40] aqui do stack,
[19:41 - 19:42] posta na comunidade,
[19:42 - 19:42] Luiz,
[19:42 - 19:43] estou com uma dúvida aqui,
[19:44 - 19:44] a gente vai lá
[19:44 - 19:45] e ajuda você, tá?
[19:45 - 19:46] No caso, pessoal,
[19:46 - 19:47] quando você for postar
[19:47 - 19:48] o seu stack,
[19:48 - 19:49] não posta com
[19:49 - 19:50] o usuário e senha
[19:50 - 19:51] e não posta
[19:51 - 19:52] o usuário e senha,
[19:52 - 19:53] vem aqui e dá uma rabiscadinha
[19:53 - 19:54] ou põe um monte
[19:54 - 19:55] de pontinho ali,
[19:56 - 19:56] só para que as pessoas
[19:56 - 19:57] não vejam, né?
[19:57 - 19:58] Essas informações
[19:58 - 20:00] que são sensíveis,
[20:00 - 20:01] mas seguindo
[20:01 - 20:01] esse passo a passo,
[20:01 - 20:02] pessoal,
[20:02 - 20:03] com bastante calma,
[20:03 - 20:05] você consegue rodar
[20:05 - 20:05] o Typebot.

---

## 📄 Transcrição Integral Contínua

Pessoal, então com o stack em mãos aqui, tá? Eu vou abrir então o stack do builder. Primeiro vamos mexer aqui no builder, tá? Eu vou passar com vocês aqui pelas configurações do stack e também pelas variáveis de ambiente aqui nesse vídeo, tá bom?
Pessoal, o Typebot, então eu vou chamar esse serviço de Typebot Builder, tá? Então aqui na minha rede vai ter esse Typebot Builder, o outro serviço vai ser o Typebot Viewer, tá?
Lembrando que você pode customizar esse nome aqui, tá bom? E aí pessoal, eu vou usar uma imagem que é o Typebot 2.
Atualmente, na gravação dessa aula, a versão major do Typebot é a versão 2. Inclusive, aqui ó, você vai ter acesso ao Docker Hub do Typebot pra você poder acompanhar as versões.
Então, olha só, da gravação aqui dessa aula, tem 22 dias que saiu uma versão latest dele, tá bom?
A versão atual, né? Quando eu tô gravando aqui esse vídeo é a 2.26.
O Typebot, pessoal, ele faz um termo interessante aqui em relação às imagens, que é o seguinte, eu vou ter o next, geralmente no next eu vou ter a versão beta do Typebot.
A latest é sempre a versão, a última versão estável.
E de novo, pessoal, não vou recomendar vocês usarem a versão latest, tá bom?
A gente vai usar uma versão específica.
No caso aqui, pessoal, eu tenho tanto a versão 2 quanto a 2.26.
E basicamente é o seguinte, se eu for na 2.26, por exemplo, ou quando você estiver assistindo esse vídeo aí, a versão atual que tiver,
eu posso vir aqui e fixar.
Eu quero a versão 2.26, por exemplo.
Sempre que eu atualizar o meu Typebot, sempre que eu reiniciar o serviço, mudar alguma configuração, ele vai manter essa versão pra mim.
Se eu venho aqui e uso só a versão 2, cada novo release que sair dentro da versão 2, ele vai manter pra mim também.
Então aqui eu evito de ir pra versão 3, quando sair a versão 3.
Lembrar sempre, pessoal, quando sai algum release, alguma versão, a gente vai ter o famoso breaking changes, né?
São mudanças que tem e que quebram compatibilidade.
Então provavelmente a versão 3 não vai ser compatível com a versão 2 se um dia no futuro sair a versão 3.
Então aqui eu informo pra eles no Typebot, eu quero usar qualquer versão da versão 2.
Isso aqui, pessoal, tá ok de funcionar.
Eu prefiro que você venha aqui e especifique diretamente o número.
No caso aqui, é a 2.26.
Então eu vou vir aqui e eu vou colocar 2.26 na minha imagem.
Então eu vou usar o Builder na versão 2.26.
Isso aqui, pessoal, não é obrigado a fazer isso, tá?
Você pode usar a latest.
Eu particularmente gosto de utilizar aqui uma versão específica, porque eu vou ficar amarrado nela.
Conforme for saindo o update, eu vou testando os updates antes de vir aqui e pôr em produção para os meus clientes, tá?
Então é uma segurança que você tem em relação ao controle de versão, tá?
Aqui, pessoal, eu vou ter a rede.
Então nesse curso, a rede se chama Network Swarm Public.
Se você tem um servidor configurado em versos anteriores, nos nossos cursos anteriores, a rede é só Network Public.
É só você ver o nome da sua rede.
Luiz, como que eu vejo o nome da rede?
Pessoal, abriu o Portainer, Networks.
Vocês vão ver aqui a listinha de redes do seu Portainer.
Você vai ter aqui a rede Overlay.
A rede Ingress é uma rede padrão do Docker.
Então é a outra rede Overlay que você vai ter.
No nosso caso aqui, é a Network Swarm Public.
Com certeza a sua rede se chama Network Public ou Network Swarm Public.
É esse nome que você vai vir e vai colocar aqui, tá bom?
Nessa rede.
Luiz, customizei o nome da rede.
Beleza, pessoal?
Só lembra, tem que mudar aqui e tem que vir aqui embaixo no stack e também colocar aqui embaixo o nome da rede que você customizou, tá bom?
E aí, pessoal, a gente cai aqui nas variáveis de ambiente.
O Typebot, como vocês podem ver aqui, ele não é complexo.
Ele é relativamente simples de configurar.
Basicamente, pessoal, eu tenho que dar uma atenção maior aqui nesse database URL.
Como eu vou usar o PostGris como banco de dados, então é uma string de conexão do PostGris que vocês vão ficar muito acostumados a utilizar porque vários sistemas usam esse padrão aqui.
Alguns sistemas, como no caso do NHN, ele quebrou, né?
Cada parâmetro ali é uma variável diferente.
Outros sistemas, e é cada vez mais comum acontecer isso, de usarem aqui diretamente a string de conexão.
Então, você não vai preencher cada item em uma variável diferente.
No fim, pessoal, dá na mesma, tá?
É o desenvolvedor lá que optou por fazer assim.
Esse modelo aqui, ó, é cada vez mais comum de vocês verem ele funcionar.
Basicamente é o seguinte.
PostGris SQL é o driver.
Informa qual que é o banco que eu vou utilizar.
O Typebot, pessoal, só tem suporte ao PostGris.
Aqui vem o usuário e aqui vem a senha.
O usuário PostGris, pessoal, já é um usuário padrão do seu servidor, do seu PostGris.
E a senha é a senha que você definiu lá quando você criou o PostGris.
Aqui no Curso do que a gente teve uma aula de configurar o PostGris, então essa senha aqui é a que você colocou lá.
Então, PostGris é o usuário, dois pontos, a senha.
Arroba o nome do PostGris na sua rede.
Na nossa rede aqui, pessoal, o PostGris se chama PostGris mesmo.
É o mesmo nome do serviço.
Então, eu vou abrir aqui meu Swarm, por exemplo, ó.
Eu venho aqui, eu vou ter os stacks.
Eu vou ter aqui o PostGris.
Aquele nome lá é esse nome aqui, ó.
Então, esse nome que é o nome do meu serviço, PostGris.
Então, caso você tenha customizado aquele nome do banco de dados lá, vai ter que pôr esse mesmo nome aqui, tá?
Mas se você seguir o padrão do curso, pessoal, não precisa mexer nada aqui, tá?
Só tem que colocar a senha que você optou aqui.
A porta é a 5A32, a porta padrão do PostGris, barra o nome do banco de dados.
Então, a gente vai ter que criar um banco de dados chamado TypeBot.
Caso você venha ter várias instalações TypeBot no mesmo servidor, você vai ter que ter um banco para cada um.
Aí você põe o nome do banco, o nome do cliente, enfim.
Nosso caso aqui, como é um servidor só, um TypeBot só, então eu vou chamar o banco de TypeBot mesmo, tá?
Então, bem simples, usuário, dois pontos senha, arroba o nome do hostname, dois pontos porta, barra TypeBot.
Super simples o funcionamento aqui dessa string de conexão.
E aqui, pessoal, veio um ponto importante e eu sempre falo com vocês o seguinte, pessoal, tem que ter a stack na máquina, tem que ter a stack com vocês aqui, tá?
Por que, pessoal, que eu falo insistentemente isso com vocês, né?
Porque nesse caso aqui, por exemplo, esse Encryption Secret, ele vai criptografar e descriptografar todas as credenciais que eu configurar no TypeBot.
Se eu tiver um backup do TypeBot, vamos imaginar uma situação que perdi, travou o servidor, mas eu tenho lá um backup do banco.
Mesmo com o backup do banco, sem essa chave aqui, eu não consigo fazer muita coisa, né?
Eu vou ter que recriar todas as minhas credenciais, um bate no transtorno para a gente poder fazer isso daí.
Então, pessoal, por isso que eu falo para vocês que tem que manter um stack com vocês, tem que deixar uma cópia dele com vocês aí, porque vocês não podem perder.
O NHN também tem uma variável dessa, o TypeBot tem, a maioria dos sistemas vão ter uma variável dessa, tá?
Então, por favor, salvem com cuidado aí a sua stack.
Aqui, pessoal, tem algumas observações importantes para vocês, tá?
Tem que ter exatamente 32 caracteres, não pode ter nem mais e nem menos.
E aqui tem esse link para você poder acessar esse site do Avast e gerar uma senha grande aqui, tá?
Coloca maiúsculo, coloca minúsculo e número.
Pessoal, não precisa colocar caráter especial.
O stack ali, ele é meio chatinho com isso daí.
Mas você tem que vir aqui e colocar 32, ó.
32.
32.
Toda vez que você apertar aqui, ó, ele vai gerar um novo para você.
Chegou no valor aqui, ó, copia.
Ele vai dar um alertinho que ele copiou para você.
Você vem aqui e cola esse valor aqui, ó.
Então, você vai poder vir aqui e colar esse valor.
Colou esse valor, nunca mais vai poder mexer nisso daqui.
Esse valor vai ficar aqui nesse stack e no stack do viewer também.
Você nunca vai poder editar esse valor aqui.
É um valor fixo, salvo.
A sua instalação depende desse valor aqui.
Depende desse Encryption Secret.
Então, guarde o seu stack em cuidado.
Não salva esse Tecno Portainer.
Salva na sua máquina e copia ele.
Faz uma cópia para o Portainer.
Mas diretamente, pessoal, não façam isso, tá?
Aqui, pessoal, o Typebot tem uma opção
de você poder configurar um tipo de plano para ele, né?
Então, no nosso caso aqui, pessoal,
vamos configurar o plano Unlimited.
Então, assim que você criar um usuário nele,
ele vai vir ilimitado com todos os recursos disponíveis, tá bom?
Aqui eu vou ter esse Next Out URL, pessoal.
Aqui vem o primeiro item, né?
Eu configurei o DNS com vocês, que é o bot editor agenciacinca.com.br
Então, esse daqui é o endereço do meu editor, tá?
Aqui nesse Next Out URL vai ficar o endereço do seu editor.
Aqui no Next Public Viewer URL vai ficar o nosso endereço, que é o atendimento, né?
atendimento, arroba, atendimento.agenciacinca.com.br
Então, aqui, pessoal, ó, Next Out URL, o endereço do editor.
Next Public Viewer URL, o endereço público.
Os dois endereços que vocês configuraram lá no Cloudflare ou no seu DNS aí.
O Next Out internal URL vai ser sempre localhost 3000, tá?
Aqui, pessoal, tem uma variável que é importante vocês conhecerem,
que é a disable signup, que está como true, tá?
Que é o seguinte, eu acho que seria mais fácil se chamar enable signup, né?
Mas é disable.
Nesse caso, eu estou desabilitando que as pessoas se inscrevam no meu tapbot.
Na grande maioria dos casos, é isso que você quer.
Você não quer deixar livre ali para qualquer um entrar e se cadastrar.
Lembrando, pessoal, que qualquer um vai poder entrar e se cadastrar e já vai receber logo de cara aqui o Unlimited, tá?
Então, se você vai rodar para você, para o seu cliente, você não vai montar um SAS, com isso daí,
essa opção tem que estar como true aqui, ó.
Como true, eu estou desabilitando esse cadastro.
Se eu colocar falso, eu estou habilitando esse cadastro das pessoas, tá?
Aqui, pessoal, vai ter o endereço do admin e-mail.
E aqui vai ser agenciacinca.com, que é o meu endereço.
Aqui, tá, pessoal?
Aqui é o seguinte, pessoal.
Nesse caso, como eu desabilitei o signup,
esse daqui vai ser o usuário raiz.
Ou seja, esse daqui vai ser o usuário que efetivamente vai conseguir logar no Typebot.
Ele vai ser o primeiro usuário do Typebot.
Então, tem que colocar aqui um e-mail válido.
E quando você for fazer login, tem que fazer login com esse e-mail aqui.
Depois que você criou esse e-mail, logou nesse e-mail,
você até pode criar mais workspace lá dentro e convidar pessoas de fora.
Mas entenda, esse daqui é o admin.
Esse daqui é o primeiro usuário.
É o usuário mais importante, tá?
Então, eu não posso perder esse e-mail aqui.
No meu caso, né?
Eu estou usando aqui uma conta, agenciacinca.gmail.com
Você coloca aí o seu e-mail, o e-mail principal da sua empresa,
o que você achar mais fácil, tá?
E aí, pessoal, a gente chega na partezinha mais chata
que eu conversei com vocês no vídeo anterior
para a gente configurar aqui o SMTP.
Então, aqui, o que está padrão para vocês aqui
é utilizar o SMTP de HTP.
Então, se você rodou aquele stack
e você não mexer aqui, está funcionando.
Você vai receber o login do Typebot com o meu remetente, tá?
E aqui, pessoal, é o seguinte.
Luiz, eu quero configurar o SendGrid
ou eu quero configurar um outro SMTP
que eu tenho liberdade aqui de configurar.
É só você preencher o usuário, a senha, o host, a porta
e se ele tem SSL ou não.
No caso do SMTP de HTP,
ele não tem segurança porque ele roda na porta 25.
O hostname dele vai ser SMTP de HTP.
Usuário é user, a senha é senha, tá?
E aqui, pessoal, ó,
deixei também o padrão do meu remetente, tá bom?
Nesse caso aqui, ó, está como contato
arroba promovoe.com
Se você for utilizar o meu endereço lá
do SMTP de HTP,
mantenha aqui.
Se você for utilizar o seu, você pode vir
e pode customizar.
Luiz, eu vou usar o SendGrid, cara.
Beleza, pessoal.
Eu vou deixar aqui pra vocês, ó,
essa página aqui, a documentação do SendGrid
pra que você possa configurar.
Então, olha só.
Você vai utilizar aqui, ó,
smtp.sendgrid.net
Esse aqui é o host, tá?
O hostname aqui, ó.
O SMTP host.
Você vai colocar o usuário.
O usuário vai se chamar API Key.
Então, esse usuário aqui vai ser API Key.
A senha, você vai gerar uma senha
lá no painel do SendGrid
e vai utilizar aqui,
lá no nosso curso de mouse,
que eu fiz isso, né?
Eu configurei o mouse.
Dá uma olhadinha lá
pra você poder ver como é que é
essa configuração.
A porta, pessoal,
que ele sugere aqui, ó,
é a porta 587.
Inclusive, se você for pedir
em algum provedor,
a Retner, o DigitalOcean,
você vai ter que pedir pra ele,
olha, eu quero mandar e-mail
nesse servidor de SMTP
nessa porta aqui.
É isso que você tem que mandar pra ele, tá?
Bem simples, pessoal.
No caso do SendGrid,
tem que vir aqui, ó,
e marcar como true
essa opção aqui, tá?
No caso do SMTP e do HTP,
você vai marcar como false, tá?
E aqui vem a parte do Minio.
Então, a gente já configurou
o Minio no nosso servidor, né?
Eu tenho aqui o meu Minio
aqui no meu sistema.
Deixa eu passar pra vocês verem aqui, ó.
Lá no nosso curso de gestão de VPS,
a gente configurou ele, né?
Então, cadê aqui o Minio?
Eu tenho aqui o Minio rodando.
O endereço dele é o MinioConsole,
arroba agência sinca.
Eu vou abrir esse endereço, tá, pessoal?
Eu vou abrir aqui esse MinioConsole.
O endereço público dele,
do meu Minio,
vai ser
s3.agência sinca.
No caso, ó,
o usuário é esse daqui.
Então, eu vou copiar esse usuário
e eu vou copiar essa senha
pra poder fazer o login aqui no meu Minio.
Vim aqui, ó.
Fiz login e senha.
Pessoal, você pode vir aqui no Typebot
e eu usar também
esse usuário e senha, tá?
Então, aqui no Secret Key,
você pode pôr sua senha.
No Access Key, você pode pôr o usuário, tá?
Então, vamos fazer isso?
Vamos vir aqui.
Eu vou copiar o meu User.
O meu User,
ele vai vir aqui, ó,
como Access Key
e o meu...
a minha senha
vai virar aqui um Secret Key.
Eu vou ter que criar um Bucket
e especificar o nome
do endereço do meu Minio.
O meu Minio, pessoal, ó,
é esse daqui, ó.
O Minio Server URL.
Eu vou copiar esse endereço
e vou colocar aqui, ó.
E o Bucket
eu vou chamar de Typebot mesmo, tá?
Então, eu vou vir aqui no meu Minio agora
e eu vou criar aqui, ó.
Aqui em Buckets.
Create Bucket.
Eu vou chamar de Typebot
pra ficar tudo alinhadinho, né?
Ó, vou vir aqui e vou criar esse...
esse Bucket Typebot.
Ele tá aqui, ó.
Prontinho e configurado.
Você pode vir aqui, pessoal.
Aqui no seu...
no seu Typebot,
no seu Bucket
e configurar regras
caso você queira.
Tá vendo aqui, ó.
Regras de...
de uso.
Se você quer que tenha
replicação,
versionamento.
É igualzinho, é o S3, tá?
Você pode vir aqui, ó,
e colocar uma...
um asterisco
aqui em Anonymous.
E você vem aqui
e põe...
Cadê aqui?
A opção
Rede Only.
Qualquer pessoa vai poder
vir aqui e acessar
esse seu Bucket.
Feito isso, pessoal,
tá pronto.
Tá configurado também
aqui o Minio.
Tá?
Então, você vai colocar
usuário e a senha
do Minio,
o nome do seu Bucket
e o endereço
do seu Minio público, né?
O endereço público
do seu Minio.
Criou o Bucket, pessoal?
Vem aqui em Anonymous
e coloca essa regrinha.
É um asterisco
e a opção
Rede Only.
Significa que o seu Bucket
tá público e tá livre
pras pessoas poderem ler.
Porém, só você vai poder
criar um arquivo ali.
No caso,
o Typebot vai criar
um arquivo ali, tá?
Eu vim aqui, pessoal, ó.
Eu posso continuar, então.
Aqui no Deploy.
Eu vou rodar o editor
com uma réplica só.
Ele não é replicado, tá?
Você pode escolher
aonde você vai rodar ele.
No meu caso aqui,
eu vou rodar no meu Manager,
tá?
Mas você pode ter uma máquina
só pra rodar o seu editor
do Typebot.
E de novo, pessoal,
definir aqui um limite, tá?
O limite de uma CPU
e um giga de memória.
Eu recomendo, pessoal,
que você defina
dessa maneira.
Uma CPU e um giga.
Luiz, mas é pouco.
Sim, mas você vai ter uma base.
Se você ver que a CPU
bateu 100%,
que a memória bateu 100%,
aí você vem aqui
e aumenta mais um pouquinho, tá?
Então, assim,
você vai aumentando
o recurso
conforme necessário, tá?
E aqui eu vou ter
as regras do Traffic, né?
Então, o que vocês vão
ter que se atentar aqui
é o seguinte.
É meu bot editor.
No meu caso,
que é o agência
sinca.com.br
e você vai poder
colocar aqui, então,
o endereço que você quer
do seu editor, tá, gente?
Então, esse daqui
é o endereço do meu.
Você vai vir aqui
e colocar o endereço do seu.
O mesmo endereço
que você colocou aqui, ó,
nas variáveis de ambiente, tá?
Então, eu estou informando
para o Traffic
que qualquer requisição
que chegar aqui
é para ele encaminhar
para esse serviço
do Typebot Builder
na porta 3000,
que é onde ele funciona, tá?
Eu vou redirecionar
qualquer requisição
para HTTPS
e eu vou usar
o Let's Encrypt
para gerar um SSL
para mim.
Super simples, pessoal.
No caso aqui
do Typebot,
eu não tenho volume,
ele não tem opção
de volume, né?
E eu vou ter aqui
a rede,
o network
que eu configurei, né?
Então, no nosso curso
aqui, então,
para recapitular, né?
É o network
swarm public
e aqui embaixo
também é network
swarm public.
Pessoal,
faz de novo essa aula,
presta atenção
aqui na hora
de configurar o SMTP,
presta atenção
na hora de configurar
aqui o Minion,
é super simples,
super fácil,
está com dúvida,
tira um print
aqui do stack,
posta na comunidade,
Luiz,
estou com uma dúvida aqui,
a gente vai lá
e ajuda você, tá?
No caso, pessoal,
quando você for postar
o seu stack,
não posta com
o usuário e senha
e não posta
o usuário e senha,
vem aqui e dá uma rabiscadinha
ou põe um monte
de pontinho ali,
só para que as pessoas
não vejam, né?
Essas informações
que são sensíveis,
mas seguindo
esse passo a passo,
pessoal,
com bastante calma,
você consegue rodar
o Typebot.
