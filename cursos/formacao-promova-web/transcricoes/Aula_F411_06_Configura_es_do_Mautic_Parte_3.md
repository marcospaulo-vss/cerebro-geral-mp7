---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.01 - Configurações do Mautic"
tag: "#F411"
message_id: 413
tamanho_mb: 375.05
atualizado: 2026-10-19
---

# #F411 06. Configurações do Mautic (Parte 3)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.01 - Configurações do Mautic`
- **Tamanho do Arquivo Original:** `375.05 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:03] Vocês estão vendo a minha tela aí, né?
[00:05 - 00:07] Sim, sim, tá dando pra ver.
[00:07 - 00:13] Então, nessa aula aqui, a gente vai continuar com as opções de configuração do Mautic, né?
[00:13 - 00:23] E ontem a gente parou aqui na parte de e-mail, e ainda tem essas outras opções aqui que também é importante e não pode ficar pra trás sem explicação, né?
[00:24 - 00:29] O Mautic 4, pessoal, ele adicionou algumas opções que faltavam no Mautic.
[00:29 - 00:34] É pouquinha coisa, mas são importantes, né?
[00:35 - 00:37] Aqui na parte de e-mail, por exemplo, não mudou nada.
[00:37 - 00:41] Do Mautic 2 até o Mautic 4, tá a mesma coisa.
[00:41 - 00:50] Mas, por exemplo, ó, um item interessante que entrou no Mautic 3 e que continua aqui no Mautic 4 é esse cara aqui.
[00:50 - 00:55] Isso aqui gera uma polêmica do caramba, assim, é um problemão.
[00:55 - 00:56] Porque o que acontece?
[00:56 - 01:02] Não sei se vocês já viram, eu particularmente odeio, assim, eu tenho raiva.
[01:03 - 01:05] Se tivesse um campo comentário lá, eu ia comentar.
[01:06 - 01:11] Eu uso meu gmail, luizof.gmail.com, pra entrar em newsletter.
[01:11 - 01:15] Porque lá é um e-mail que eu uso justamente pra poder arquivar minhas coisas, né?
[01:15 - 01:17] E o uso da PowerTik pro trabalho.
[01:18 - 01:19] Aí você vai lá, né?
[01:19 - 01:26] O MongoDB, por exemplo, quando você vai se inscrever numa live do MongoDB, eu vou lá e coloco luizof.gmail.com.
[01:26 - 01:31] Ele não, ele vai ali e fala, eu quero o seu e-mail profissional.
[01:31 - 01:33] Eu não quero o seu e-mail.
[01:33 - 01:35] Então, nossa, eu quero morrer com isso aí.
[01:35 - 01:39] Não sei se alguém de vocês já passou essa situação.
[01:39 - 01:41] Eu não passei por uma dessa, não, ainda.
[01:41 - 01:42] Que eu me lembro.
[01:42 - 01:48] Assim, aqui no Brasil, eu também entro em muita landing page de cá, daqui.
[01:48 - 01:50] Eu não vejo mesmo muito, não.
[01:50 - 01:52] Mas pra fora, tem muito.
[01:52 - 01:58] Porque, assim, o cara só quer mesmo contatos corporativos.
[01:58 - 01:59] É o público dele.
[02:00 - 02:04] Só que eu acho que, assim, não é o e-mail que eu tô usando que diz que eu sou corporativo, não.
[02:05 - 02:06] Entendeu?
[02:06 - 02:09] Eu tô entrando lá, corporativo, mas eu queria receber no meu Gmail.
[02:10 - 02:13] Porque o meu Gmail, eu não tenho notificação no celular.
[02:13 - 02:15] Eu tenho notificação da PowerTik, só.
[02:15 - 02:18] Então, assim, eu quero organizar as coisas do meu jeito, né?
[02:18 - 02:20] Ontem mesmo, acho que foi a Rose.
[02:21 - 02:22] A Rose falou que ela não ia poder participar hoje, né?
[02:23 - 02:23] Ela falou, né?
[02:23 - 02:25] Pra gente dar opção pra pessoa, né?
[02:26 - 02:27] A hora que eu venho aqui e falo assim, ó.
[02:27 - 02:38] Eu não quero que ninguém do gmail.com, do live.com, do hotmail.com, se cadastre.
[02:38 - 02:45] Assim que a pessoa for preencher um formulário seu, luizof.live.com, que é o meu e-mail da Microsoft.
[02:45 - 02:48] Ele vai falar, opa, esse e-mail não pode.
[02:48 - 02:51] Isso aí, eu acho que é um tiro no pé.
[02:51 - 02:52] Né?
[02:52 - 02:54] Assim, não sei vocês, mas eu particularmente não gosto.
[02:55 - 02:56] Apesar de entender...
[02:56 - 02:56] Pode falar.
[02:56 - 03:04] Não pode ser também aquela questão do gmail que você falou, que o robô lê e a mesma usa também, a pessoa pode saber sobre isso.
[03:05 - 03:05] Também.
[03:05 - 03:09] A pessoa não aceitar o gmail porque quer saber se a pessoa recebeu, leu ou não leu.
[03:09 - 03:13] É, uma das coisas, assim, eu vou chegar ali, mas é justamente isso.
[03:13 - 03:22] Tem gente que bloqueia esses provedores gratuitos não por questão de negócio, mas por questão de bot mesmo, né?
[03:22 - 03:26] Então, assim, eu particularmente quero que tenha o gmail.
[03:26 - 03:29] O gmail é bom porque dá pouco bounce, né?
[03:29 - 03:31] Muito pouco bounce, o hotmail também.
[03:32 - 03:33] Mas a parte ruim dele é justamente essa.
[03:33 - 03:34] Mas a parte ruim dele é justamente essa.
[03:34 - 03:39] Os spammers vão criar lá Gmail, Hotmail, Yahoo, iCloud, né?
[03:39 - 03:41] Vão tacar endereço desse tipo.
[03:42 - 03:48] Então, assim, se você fala assim, Luiz, o meu público é 100% B2C, por exemplo.
[03:48 - 03:50] Eu vou trabalhar mesmo só com empresa.
[03:51 - 03:52] Eu não quero ninguém.
[03:52 - 03:54] Aí faz sentido você vir aqui e bloquear.
[03:55 - 03:59] Até porque, pessoal, tem gente que, assim, de novo, né?
[03:59 - 04:01] Cai na parte do pró de você usar isso daqui.
[04:02 - 04:03] O contra a gente já viu, né?
[04:03 - 04:05] Assim, eu acho que isso limita muito as pessoas.
[04:06 - 04:12] Mas a parte boa de você vir aqui e bloquear isso daí é que, vamos supor, o custódio.
[04:12 - 04:17] O custódio, ou então o Tiago, eles vão lá e colocam o domínio da empresa que eles trabalham.
[04:18 - 04:20] Tem alguns sistemas, né?
[04:20 - 04:24] Por exemplo, assim, o N2N usa muito esse cara aqui, o Proc.
[04:25 - 04:27] Não sei se você conhece o Proc.
[04:27 - 04:28] Isso aqui é muito legal.
[04:29 - 04:31] Ele vai cobrar um valorzinho seu.
[04:31 - 04:32] Vai tirar umas moedas suas aí.
[04:33 - 04:34] Mas vale o gasto.
[04:34 - 04:35] Vale a pena.
[04:35 - 04:38] Lembra de conversar de economizar o IP stack ontem?
[04:39 - 04:40] Gasta no Proc aqui, ó.
[04:40 - 04:41] O que ele faz?
[04:41 - 04:45] Ele tem uma opção aqui nele, no sistema dele, de enriquecimento de contato.
[04:45 - 04:45] Quer ver?
[04:46 - 04:49] Você passa um e-mail da pessoa.
[04:49 - 04:50] Ixi, cadê aqui, ó.
[04:50 - 04:51] Acho que é o company.
[04:53 - 04:57] Você passa um e-mail, um domínio, ele tenta te devolver uma série de informações da empresa.
[04:58 - 05:01] Eu acho que não vou achar agora aqui, porque ele tem muita opção, muita opção.
[05:01 - 05:06] Mas assim, você passa o e-mail de uma pessoa ou o domínio, ele retorna quando aquela empresa,
[05:06 - 05:13] assim, o domínio da empresa, o dono do domínio, quando que foi registrado, dados da empresa, endereço da empresa.
[05:13 - 05:18] Eles têm um trabalho de vasculhar a web aí e buscar informações pra você.
[05:19 - 05:22] Lógico que o cara da GDPR não pode ver isso aí, né?
[05:23 - 05:25] Gente, você sabe como é que funciona.
[05:25 - 05:26] Custódio aí sabe, né?
[05:26 - 05:28] Custódio, assim, você finge que não tem.
[05:28 - 05:30] Se vocês usam o Proc, não.
[05:30 - 05:31] Não uso, não.
[05:31 - 05:32] Essa cem que tá aí, ó.
[05:32 - 05:32] Essa cem que tá aí, ó.
[05:32 - 05:38] Essa cem que tá aí, alguém que invadiu e injetou esse node aí.
[05:39 - 05:42] Tem gente que ainda acredita em GDPR no Brasil.
[05:42 - 05:43] Tem, tem gente que...
[05:43 - 05:45] Eu falo pra você, assim, ó.
[05:45 - 05:46] É aquela história, né?
[05:46 - 05:49] Você caiu na área e o juiz não viu, não é pênalti, não é verdade?
[05:50 - 05:52] Então, assim, é nessa história.
[05:52 - 05:54] Então, assim, esses ferramentos de enriquecimento de dados,
[05:54 - 05:59] eu até entendo o cara querer forçar você a dar um domínio,
[05:59 - 06:03] porque ele vai passar o seu e-mail por aqui e vai buscar informações que você não deu.
[06:04 - 06:06] Ele vai buscar aqui, vamos ver o company aqui, ó.
[06:08 - 06:09] Get company.
[06:11 - 06:13] Get company by domain, vamos ver.
[06:14 - 06:15] Olha lá, ó.
[06:15 - 06:20] Então, você passa o domínio, ele passa algumas informações que ele retorna,
[06:20 - 06:24] que é o telefone, o website, uma série de informações, né?
[06:24 - 06:28] Então, eu até entendo o cara forçar você a vir aqui e bloquear isso daí
[06:28 - 06:29] pra você poder passar lá.
[06:30 - 06:32] Mas o que eu falei pra vocês, depende da estratégia, gente.
[06:32 - 06:38] Assim, no meu caso aqui, sei lá quantos porcento, 90 e poucos porcento da minha base é Gmail.
[06:38 - 06:41] Se eu bloquear o Gmail, eu não tenho contato, né?
[06:42 - 06:45] Assim, muita gente, muito cliente meu que tem uma áudio,
[06:45 - 06:50] que configureu o domínio dele, ele usa o Gmail dele pra poder entrar no meu sistema aqui.
[06:51 - 06:54] Até porque é muito popular, é fácil de usar, integra bem com o celular, né?
[06:54 - 06:57] Eu que uso Android, nossa, integra 100% ali.
[06:58 - 07:01] Então, assim, não compensa, né?
[07:01 - 07:05] Eu acho que não compensa pra nossa realidade aqui usar isso.
[07:05 - 07:10] A não ser que você queira estritamente trabalhar com o contato do cara empresarial mesmo, né?
[07:10 - 07:13] Até pra você instalar aplicativo, tudo é pelo quê?
[07:14 - 07:15] Pelo Play Store, né?
[07:15 - 07:16] É tudo.
[07:17 - 07:20] Um Gmail o cara vai ter, o cara vai ter um Gmail.
[07:20 - 07:22] Pois é, tem que ter.
[07:22 - 07:23] É o mínimo.
[07:23 - 07:25] A menos que a pessoa seja iPhone, aí não tem, né?
[07:26 - 07:26] Porque não usa.
[07:27 - 07:28] E ainda usa, pode acontecer.
[07:29 - 07:37] E como aquele sistema de login, que você clica e loga pelo Gmail, o Gmail foi um dos primeiros
[07:37 - 07:38] a fazer aquilo, né?
[07:38 - 07:40] E acabou ficando praticamente padrão.
[07:40 - 07:42] Tem sistema que só dá a opção do Gmail.
[07:43 - 07:45] É muito difícil você ver uma opção de Microsoft lá.
[07:45 - 07:47] Agora a Apple também tem, né?
[07:47 - 07:49] Então, alguns também mostram lá a opção da Apple.
[07:50 - 07:54] Mas assim, a grande maioria vai usar o autenticado pelo Google, né?
[07:55 - 07:57] Então, eu particularmente, pessoal, assim, falei pra vocês, né?
[07:58 - 07:59] O Mount dá a opção.
[07:59 - 08:01] Não quer dizer que eu preciso usar ela, né?
[08:01 - 08:04] Pro meu negócio, isso aqui não funciona, né?
[08:05 - 08:07] Seria, assim, um teste a se fazer.
[08:07 - 08:09] Ah, vamos verificar aqui ao Sara.
[08:09 - 08:10] Vamos verificar.
[08:10 - 08:14] Vamos não permitir mais que entrem Gmail na nossa base.
[08:15 - 08:17] E vamos ver o que vai dar.
[08:18 - 08:22] Se vai cair o número de leads, se vai continuar a mesma taxa ali,
[08:22 - 08:26] mas só com e-mails corporativos, né?
[08:27 - 08:29] Então, assim, é questão de testar, tá, gente?
[08:29 - 08:30] O Mount dá a opção.
[08:30 - 08:31] Tem ali.
[08:31 - 08:32] É interessante, tá?
[08:33 - 08:35] Mas vamos testar antes de marcar aqui.
[08:35 - 08:37] Porque pode ser um tiro no pé, tá?
[08:38 - 08:40] Pegaram essa parte aqui, então, pessoal?
[08:40 - 08:40] Da gente...
[08:41 - 08:43] Vocês poderem limitar o formulário aqui.
[08:45 - 08:47] Aí, outra opção legal do Mount,
[08:47 - 08:49] do Mount 3, né?
[08:49 - 08:51] E também aqui do Mount 4.
[08:51 - 08:55] O Mount 3 introduziu essa questão aqui
[08:55 - 08:58] de você poder customizar a listagem de contatos, né?
[08:59 - 09:01] Então, aqui, nesse meu Mount de teste,
[09:01 - 09:02] que é o meu Mount do meu site, né?
[09:02 - 09:06] Eu tenho nome, e-mail, local, estágio, pontos e atividade.
[09:07 - 09:11] No meu Mount da PowerTik, eu já tenho aqui o estágio,
[09:11 - 09:12] o estágio do N2N.
[09:13 - 09:15] Então, eu já pus um campinho a mais aqui, né?
[09:15 - 09:16] Eu não estou com o padrão do Mount.
[09:17 - 09:18] Então, vamos dizer que se você fosse...
[09:18 - 09:20] Ah, Luiz, eu preciso ver na listagem do Mount,
[09:20 - 09:21] que aqui, ó...
[09:21 - 09:24] Nessa listagem aqui, eu quero pôr o telefone também.
[09:24 - 09:26] Então, eu quero bater o olho aqui no contato,
[09:26 - 09:27] quero ver se o cara tem telefone.
[09:27 - 09:29] Você pode vir aqui, ó...
[09:29 - 09:32] E arrastar o campinho mobile, não sei...
[09:32 - 09:34] Qual campo que vocês usam pra pôr o telefone.
[09:35 - 09:37] Põe depois do e-mail, por exemplo.
[09:38 - 09:41] É possível, vamos dizer assim, é uma opção pra se fazer.
[09:42 - 09:43] Então, assim, isso que é legal.
[09:43 - 09:44] Ah, agora descobriu o que é isso.
[09:44 - 09:45] Não sabia o que era, não.
[09:46 - 09:49] É, ele deixa você entrar ali e customizar, né?
[09:49 - 09:51] Essa lista.
[09:51 - 09:52] Vamos ver se ele está salvando.
[09:52 - 09:52] Olha lá, ó.
[09:53 - 09:54] Entrou aqui agora o telefone, está vendo?
[09:55 - 09:57] O campinho na listagem de contatos, né?
[09:57 - 09:59] Ah, Luiz, eu não uso o estágio.
[09:59 - 10:00] Você pode vir aqui e tirar o estágio.
[10:00 - 10:02] Ah, Luiz, eu não uso o ponto.
[10:02 - 10:04] Então, o ponto pra mim aqui não é importante.
[10:05 - 10:08] Como vai afundelando aqui essa tabelinha, né?
[10:08 - 10:12] Você pode vir ali e colocar só os campos de interesse em seção mesmo, né?
[10:12 - 10:17] No meu caso da PowerTik, por exemplo, eu ponho ali o estágio do cara do N2N, né?
[10:17 - 10:22] Então, eu tenho ali quem está começando com o N2N, quem já criou uma instalação.
[10:22 - 10:24] Eu posso ir adicionando recursos ali, né?
[10:25 - 10:26] Informações ali.
[10:27 - 10:27] Pegaram aqui, então, pessoal?
[10:28 - 10:33] Você pode remover campos e adicionar campos na listagem dos contatos ali.
[10:33 - 10:35] Isso aqui é a partir do Maltic 3, tá?
[10:35 - 10:37] Então, o Maltic 3 tem essa opção aqui.
[10:37 - 10:41] O que o Maltic 4 adicionou é esse cara em cima aqui, ó.
[10:42 - 10:45] E isso aqui, pessoal, é uma dor de cabeça que vocês não têm noção.
[10:46 - 10:48] Eu acho que...
[10:48 - 10:49] Deixa eu ver aqui, ó.
[10:49 - 10:49] Alguns de vocês.
[10:50 - 10:52] De vocês aqui, acho que nenhum.
[10:53 - 10:55] Ah, Luiz, eu vou importar contato
[10:55 - 10:58] e eu uso dois campos como chave.
[10:59 - 11:01] A próxima aula de hoje é sobre o contato.
[11:01 - 11:02] A gente vai falar sobre isso daí.
[11:03 - 11:05] Eu uso o campo e-mail e o campo telefone.
[11:06 - 11:11] Quando você tem o padrão do Maltic, é ter um campo chave só, que é o campo e-mail.
[11:11 - 11:15] Então, assim que você for importar uma lista, o que o Maltic vai fazer?
[11:16 - 11:20] Ele vai verificar se aquele contato já existe usando o e-mail.
[11:20 - 11:23] Se já existir, ele só atualiza o contato.
[11:24 - 11:26] Se ele não existir, aí sim ele insere.
[11:26 - 11:29] Quando você vai lá e cria mais um campo chave,
[11:30 - 11:33] ou seja, agora eu vou ter dois campos chave,
[11:33 - 11:36] eu tenho que vir aqui a partir do Maltic 4, tá, gente?
[11:36 - 11:37] E dizer o seguinte para o Maltic.
[11:38 - 11:42] O Maltic, você vai comparar os dois quando for end
[11:42 - 11:44] ou compara só um.
[11:44 - 11:45] Se um dos campos bater,
[11:46 - 11:48] entenda que o contato existe.
[11:49 - 11:50] Então, como é que funciona, pessoal?
[11:51 - 11:54] Se eu usar o end aqui, se eu colocar o e, que é o end,
[11:55 - 12:00] na minha importação, eu tenho que fornecer o e-mail e o telefone.
[12:00 - 12:01] Ele vai procurar.
[12:01 - 12:05] Tem algum contato aí que tenha esse e-mail e esse telefone aqui?
[12:06 - 12:06] Tem.
[12:06 - 12:07] Aí ele atualiza.
[12:07 - 12:11] O problema é que quando eu uso o e e eu informo só o e-mail,
[12:11 - 12:13] ele vai duplicar o contato,
[12:13 - 12:15] porque ele tem um contato com o telefone preenchido.
[12:16 - 12:17] Agora, nessa importação agora,
[12:17 - 12:19] ele vai ter um contato com o mesmo e-mail,
[12:19 - 12:21] porém com o telefone vazio.
[12:22 - 12:24] Então, ele vai entender que são dois contatos diferentes.
[12:25 - 12:28] E aí o que acontece é aquela mágica da duplicação de contatos do Maltic.
[12:28 - 12:30] O Maltic vai falar, opa, vai acontecer.
[12:30 - 12:33] Olha assim, tem uma pancada de contato ali.
[12:34 - 12:35] O mesmo e-mail.
[12:36 - 12:38] Então, no Maltic 3, eu não tenho essa opção.
[12:38 - 12:41] Porque no Maltic 3, quando eu crio mais um campo como chave,
[12:42 - 12:45] toda vez que eu for inserir um contato,
[12:45 - 12:47] atualizar um contato, importar um contato,
[12:48 - 12:51] eu tenho que passar todos os campos chave.
[12:52 - 12:53] Então, a partir do Maltic 4,
[12:53 - 12:55] se eu vier aqui e colocar como ou,
[12:56 - 12:58] a opção do or, que é o ou,
[12:58 - 13:01] tanto faz se eu tenho um campo chave ou dois campos chave,
[13:01 - 13:03] se eu informei pelo menos um,
[13:04 - 13:07] vai ser o suficiente para ele poder localizar o contato
[13:07 - 13:09] e aí ele não vai duplicar.
[13:09 - 13:09] Entendeu?
[13:10 - 13:11] Então, é uma questão assim,
[13:11 - 13:11] nossa, isso aqui, pessoal,
[13:12 - 13:14] vocês têm noção da dor de cabeça que gera.
[13:15 - 13:17] Quando a pessoa instala o Maltic,
[13:17 - 13:18] ela vai importar a base dela.
[13:19 - 13:20] Então, ela vai importando.
[13:20 - 13:22] Geralmente, você importa aos poucos mesmo, né?
[13:22 - 13:24] Você pega ali o contato do seu SRM,
[13:24 - 13:26] você pega de uma plataforma que você usava antiga,
[13:27 - 13:28] você pega lá do gateway de pagamento
[13:28 - 13:30] e vai ter o cara repetido ali, né?
[13:30 - 13:32] Vai ter gente que está nos três.
[13:32 - 13:36] E aí, o cara ia lá e configurava o telefone como chave também
[13:36 - 13:38] e o Maltic duplicava, né?
[13:38 - 13:39] Triplicava às vezes.
[13:40 - 13:41] E aí, fica, né?
[13:41 - 13:42] Fica naquela...
[13:42 - 13:43] Todo mundo fica com aquela cara assim de,
[13:43 - 13:44] e agora?
[13:45 - 13:46] Então, tendo essa opção aqui, ó.
[13:47 - 13:48] Quem for trabalhar com consultoria aí,
[13:48 - 13:51] quem for importar contato para o próprio Maltic,
[13:51 - 13:53] quem vai trabalhar com isso daí,
[13:54 - 13:55] entenda que no Maltic 4
[13:55 - 13:58] vai ser possível você trabalhar com isso daí.
[13:58 - 13:59] Entenda você poder...
[13:59 - 14:01] Ah, eu uso mais de um campo chave?
[14:01 - 14:04] Eu acho que se você usa mais de um campo chave,
[14:04 - 14:05] marca como ou ali.
[14:06 - 14:08] Porque pelo menos um campo chave você vai ter.
[14:08 - 14:10] Ou o e-mail você vai ter na importação, né?
[14:10 - 14:11] Ah, Luiz, eu marquei o telefone,
[14:11 - 14:13] eu marquei o CPF como e-mail,
[14:13 - 14:15] como campo chave também.
[14:15 - 14:17] Mas na hora que você vai importar ali,
[14:17 - 14:18] se você marcar como ou,
[14:18 - 14:21] se tiver só o CPF ou só o e-mail,
[14:21 - 14:22] ele identifica o contato para você.
[14:23 - 14:24] Se você marcar E,
[14:24 - 14:25] vai ter que ter os dois.
[14:26 - 14:27] Pegaram essa parte aí, pessoal?
[14:27 - 14:30] Essa questão aqui de usar o E ou ou
[14:30 - 14:32] na hora de importar o contato
[14:32 - 14:33] para o Maltic poder encontrar
[14:33 - 14:35] e não ficar duplicando o contato?
[14:36 - 14:37] Alguém tem alguma dúvida nisso aqui?
[14:40 - 14:41] Nossa, está todo mundo quieto.
[14:41 - 14:43] Eu vou entender que todo mundo entendeu, hein?
[14:43 - 14:44] Sem dúvida.
[14:45 - 14:46] Manda aí, manda aí.
[14:46 - 14:48] Estou dizendo sem dúvida no momento.
[14:48 - 14:49] Ah, beleza.
[14:51 - 14:53] Na realidade, é uma questão de método, né?
[14:53 - 14:54] Você tem que padronizar,
[14:54 - 14:57] porque se você esquecer a meleca que você fez,
[14:57 - 14:57] danou-se.
[14:58 - 15:00] Eu estava pensando no seguinte,
[15:00 - 15:01] como é de CEO, né?
[15:01 - 15:02] Agora eu entendi.
[15:02 - 15:03] Porque, tipo,
[15:03 - 15:05] se é a primeira vez eu subir uma lista
[15:05 - 15:07] e o cliente está com o e-mail, né?
[15:07 - 15:08] Isso.
[15:08 - 15:08] E não tem o número.
[15:09 - 15:11] Aí, no segundo...
[15:11 - 15:12] Não, tem o número e o e-mail.
[15:12 - 15:13] Aí, depois eu subo de novo
[15:13 - 15:15] e só informou o e-mail.
[15:15 - 15:16] Aí ele atualiza, no caso.
[15:16 - 15:18] E se tiver só o número,
[15:18 - 15:18] ele também atualiza.
[15:19 - 15:19] Isso.
[15:19 - 15:20] Se tiver como o ou ali.
[15:21 - 15:22] É o ou, no caso.
[15:22 - 15:23] Porque é um ou outro.
[15:24 - 15:24] Se tiver como o E,
[15:25 - 15:25] tem que ser os dois.
[15:25 - 15:27] Então, toda vez que você for importar o cara,
[15:28 - 15:30] você tem que passar o e-mail e o número dele.
[15:31 - 15:32] Senão, o mouse duplica.
[15:33 - 15:33] Entendeu ou não?
[15:34 - 15:34] Assim,
[15:35 - 15:38] só o fato de criar uma outra chave
[15:38 - 15:39] já é uma meleca já, tá, gente?
[15:41 - 15:42] Geralmente, não precisa.
[15:43 - 15:45] Mas eu entendo que tem alguns casos
[15:45 - 15:45] que você fala assim,
[15:45 - 15:48] Luiz, às vezes eu vou começar com o cara
[15:48 - 15:49] sem o e-mail.
[15:50 - 15:51] Eu só vou ter o telefone dele.
[15:52 - 15:52] Então, beleza.
[15:52 - 15:54] Marca o telefone como chave
[15:54 - 15:55] para o mouse duplicar, né?
[15:55 - 15:57] Mas, usando o mouse 4,
[15:58 - 15:59] vem aqui e marca como ou.
[16:00 - 16:02] Então, toda vez que você for atualizar um contato,
[16:02 - 16:03] se você passar o telefone,
[16:03 - 16:05] o mouse não duplica mais.
[16:05 - 16:07] A hora que você informar o e-mail,
[16:07 - 16:09] ele também não vai duplicar mais, né?
[16:09 - 16:11] Então, é importante ter isso aí.
[16:11 - 16:13] É questão de método.
[16:13 - 16:16] Tendo uma noção do que está fazendo ali,
[16:17 - 16:17] já ajuda.
[16:18 - 16:20] O problema é quando a gente já pega o mouse
[16:20 - 16:21] que o cara já mexeu.
[16:22 - 16:23] Ele já configurou, né?
[16:23 - 16:26] Então, assim, aí já é outra história, né?
[16:26 - 16:28] Tem que conversar e falar assim,
[16:28 - 16:28] ó, gente, o seguinte,
[16:29 - 16:31] compensa ter esse campo como chave?
[16:32 - 16:33] Não, Luiz, tem que ser.
[16:33 - 16:34] Então, vamos vir aqui e marca como ou.
[16:34 - 16:35] Vou falar, ó,
[16:35 - 16:36] você tem que informar, então,
[16:37 - 16:38] pelo menos um campo chave
[16:38 - 16:41] numa próxima importação aí
[16:41 - 16:41] para atualizar os contatos.
[16:42 - 16:43] que vai bagunçar tudo.
[16:44 - 16:44] E aí, gente,
[16:44 - 16:46] se você importa 10 mil contatos lá
[16:46 - 16:47] e duplica,
[16:47 - 16:47] nossa,
[16:47 - 16:49] e precisa desduplicar isso daí, né?
[16:49 - 16:51] Pra você poder ir lá e remover.
[16:51 - 16:52] É um deus na cuida.
[16:52 - 16:54] Porque você vai ter um contato
[16:54 - 16:55] que já tem um histórico
[16:55 - 16:57] e você vai ter um contato que é novo.
[16:58 - 16:58] Então, assim,
[16:58 - 16:59] qual que você vai apagar?
[16:59 - 17:00] O novo ou o antigo?
[17:01 - 17:02] Às vezes você apaga o antigo,
[17:02 - 17:04] você perde ele de segmento.
[17:04 - 17:06] Nossa, dá um monte de problema.
[17:06 - 17:07] Então, é muito bom
[17:07 - 17:08] ter uma consciência muito grande
[17:08 - 17:09] na hora de fazer isso,
[17:09 - 17:10] montar isso daqui,
[17:11 - 17:12] porque você vai evitar
[17:12 - 17:14] muito problema no futuro, né?
[17:15 - 17:15] Eu sempre falo, né?
[17:16 - 17:17] A maior parte do problema do mal
[17:17 - 17:18] é que a gente mesmo que causa.
[17:18 - 17:19] Assim, a gente mesmo,
[17:19 - 17:20] por não ter,
[17:20 - 17:22] não documentar o que está fazendo,
[17:22 - 17:24] não ter um padrão de fazer,
[17:24 - 17:25] como eu disse,
[17:25 - 17:26] não tem certo ou errado,
[17:27 - 17:28] mas sempre trabalha uma linha.
[17:29 - 17:30] Se você fica cada hora,
[17:30 - 17:30] faz de um jeito,
[17:30 - 17:32] a cabeça da gente bagunça tudo.
[17:33 - 17:34] É, planejamento.
[17:34 - 17:36] Eu tenho um caso,
[17:36 - 17:38] eu tenho um caso bem interessante
[17:38 - 17:40] de um cliente que,
[17:40 - 17:42] pelas automações que eles foram
[17:42 - 17:44] pedindo para mim,
[17:45 - 17:46] eu tive que acabar
[17:46 - 17:48] habilitando
[17:48 - 17:51] o número de celular
[17:51 - 17:52] como identificador único.
[17:52 - 17:53] O chave.
[17:53 - 17:54] Nossa Senhora,
[17:55 - 17:55] que dor de cabeça.
[17:57 - 17:58] Porque ele tinha um legado
[17:58 - 17:59] muito grande
[17:59 - 17:59] do que
[17:59 - 18:01] da maneira
[18:01 - 18:02] só o e-mail.
[18:02 - 18:02] Então,
[18:02 - 18:03] foi um
[18:03 - 18:05] pega pra capar, viu?
[18:06 - 18:07] É, porque assim,
[18:07 - 18:08] é,
[18:08 - 18:09] tem os casos, né,
[18:09 - 18:10] que a gente vai usar, né?
[18:10 - 18:11] Mas é sempre bom,
[18:12 - 18:12] na sua cabeça,
[18:12 - 18:13] tá assim, ó,
[18:13 - 18:14] é um campo-chave,
[18:14 - 18:15] beleza.
[18:15 - 18:17] Tem dois campos-chave,
[18:17 - 18:18] você já fala pro cara,
[18:18 - 18:18] olha,
[18:18 - 18:20] vamos usar o Malte 4,
[18:20 - 18:21] porque ele vai lidar melhor
[18:21 - 18:22] que isso daí, né?
[18:22 - 18:24] E vai ali marcar ou, né?
[18:24 - 18:24] Então,
[18:24 - 18:25] na hora de autorizar o contato,
[18:26 - 18:27] se você passar o e-mail,
[18:27 - 18:28] o Malte que entende.
[18:28 - 18:29] Se você passar o telefone,
[18:29 - 18:30] o Malte que entende também.
[18:30 - 18:31] Se você passar os dois,
[18:31 - 18:32] ele entende também.
[18:32 - 18:33] Agora,
[18:33 - 18:34] quando for o e-mail,
[18:34 - 18:36] tem que passar os dois toda vez,
[18:36 - 18:38] senão ele vai ficar duplicando.
[18:38 - 18:39] Então,
[18:39 - 18:40] é uma questão, assim,
[18:41 - 18:43] não tem muito o que o Malte
[18:43 - 18:43] que fazer.
[18:43 - 18:43] Isso aqui,
[18:43 - 18:44] eu acho que é o melhor
[18:44 - 18:45] que ele pode fazer
[18:45 - 18:46] pra ajudar a gente.
[18:46 - 18:47] É a gente mesmo
[18:47 - 18:48] que tem que se ajudar, né?
[18:48 - 18:49] A gente mesmo tem que pensar,
[18:49 - 18:49] nossa, Luiz,
[18:49 - 18:50] eu vou,
[18:50 - 18:51] o que o pessoal te falou, né?
[18:51 - 18:52] Pegar um cliente aqui
[18:52 - 18:53] que é muito específico,
[18:54 - 18:56] deixar tudo muito bem combinado, né?
[18:56 - 18:56] Falar,
[18:56 - 18:56] olha, vamos,
[18:57 - 18:58] que nem a Sara tá aqui, né?
[18:58 - 18:58] A Sara,
[18:59 - 19:00] a Sara
[19:00 - 19:02] ajuda a gente
[19:02 - 19:03] com o suporte,
[19:03 - 19:03] tudo, né?
[19:03 - 19:05] A Sara tem um ano
[19:05 - 19:06] que a gente vem treinando ela
[19:06 - 19:07] e ela já pegou
[19:07 - 19:08] vários clientes
[19:08 - 19:09] de importação, né, Sara?
[19:09 - 19:09] Assim,
[19:10 - 19:11] de fazer a importação
[19:11 - 19:13] porque não pode falhar,
[19:13 - 19:14] não pode ter erro, né?
[19:14 - 19:15] O cara terceiriza
[19:15 - 19:16] pra gente poder fazer isso
[19:16 - 19:16] pra ele
[19:16 - 19:17] pra não ter problema.
[19:18 - 19:18] E a Sara
[19:18 - 19:20] vê a dor de cabeça que é, né?
[19:20 - 19:20] Você tem que lidar
[19:20 - 19:21] com os campos,
[19:21 - 19:23] não pode duplicar.
[19:23 - 19:23] Às vezes,
[19:23 - 19:24] o cara passa pra você
[19:24 - 19:25] uma parte,
[19:25 - 19:26] amanhã ele passa outra.
[19:27 - 19:27] E aí,
[19:27 - 19:28] você corre, assim,
[19:29 - 19:30] o Malte que vai ajudar
[19:30 - 19:31] a gente nesse sentido aqui, né?
[19:31 - 19:31] De você poder
[19:31 - 19:33] usar ali os campos-chave,
[19:33 - 19:35] mas é uma parte importante
[19:35 - 19:36] porque isso aqui, pessoal,
[19:36 - 19:37] é o começo da relação.
[19:38 - 19:39] Se na hora,
[19:39 - 19:40] imagina assim,
[19:40 - 19:40] ó,
[19:40 - 19:41] o cara caiu o quê?
[19:41 - 19:42] O cara caiu no Malte.
[19:42 - 19:43] Ele descobriu hoje o Malte.
[19:44 - 19:44] Amanhã,
[19:44 - 19:45] ele vai fazer
[19:45 - 19:46] a importação dele
[19:46 - 19:47] e ali já dá errado.
[19:48 - 19:50] A relação dele
[19:50 - 19:51] com a ferramenta
[19:51 - 19:51] fica muito ruim
[19:51 - 19:53] porque na cabeça dele,
[19:53 - 19:55] ele vai configurar
[19:55 - 19:55] na cabeça dele
[19:55 - 19:56] que o Malte
[19:56 - 19:56] que é uma ferramenta
[19:56 - 19:58] não que eu não seja, né?
[19:58 - 19:58] Mas assim,
[19:59 - 20:00] ele vai configurar
[20:00 - 20:01] na cabeça dele
[20:01 - 20:02] que é bugado,
[20:03 - 20:04] que tá ruim,
[20:04 - 20:05] entendeu não?
[20:05 - 20:05] Assim,
[20:05 - 20:06] tem os bugzinhos,
[20:06 - 20:08] mas não desse jeito aqui, né?
[20:09 - 20:10] Então, assim,
[20:10 - 20:11] primeiro tem que estudar
[20:11 - 20:12] a ferramenta, né?
[20:12 - 20:13] Antes de fazer importação,
[20:13 - 20:14] tudo mais,
[20:14 - 20:15] tem que criar a ferramenta.
[20:15 - 20:15] Mas assim,
[20:16 - 20:17] eu vou dizer pra você
[20:17 - 20:18] que, cara,
[20:18 - 20:20] 99%, cara,
[20:20 - 20:21] não lê,
[20:21 - 20:21] não lê,
[20:21 - 20:22] não...
[20:22 - 20:23] Então, assim,
[20:23 - 20:25] esse é um problema,
[20:25 - 20:25] assim,
[20:26 - 20:27] da nossa era, né?
[20:27 - 20:27] Assim,
[20:27 - 20:29] a gente quer fazer
[20:29 - 20:29] e a gente não quer
[20:29 - 20:30] se preparar pra fazer.
[20:31 - 20:32] Então, assim,
[20:32 - 20:33] é um problema
[20:33 - 20:34] generalizado isso daí, né?
[20:35 - 20:35] É,
[20:35 - 20:37] tanto que minha parceira,
[20:37 - 20:37] ela tava,
[20:38 - 20:39] a gente viu, não,
[20:39 - 20:40] bora ver,
[20:40 - 20:41] como é que funciona
[20:41 - 20:41] o contato,
[20:41 - 20:42] como é que funciona
[20:42 - 20:44] a questão de lista aqui?
[20:44 - 20:44] Não tem lista,
[20:44 - 20:45] não sei o quê,
[20:45 - 20:46] é do segmento
[20:46 - 20:47] que ele forma,
[20:47 - 20:48] a lista.
[20:49 - 20:50] E o e-mail,
[20:50 - 20:51] como é que é?
[20:51 - 20:52] Aí, quando ela olhou,
[20:52 - 20:52] viu, assim,
[20:53 - 20:54] é parecido com o Active,
[20:54 - 20:55] na questão de montar,
[20:55 - 20:56] I, ou,
[20:56 - 20:56] não sei o quê,
[20:56 - 20:57] integração,
[20:57 - 20:58] montar,
[20:58 - 20:59] hoje eu acho que,
[20:59 - 20:59] assim,
[21:00 - 21:00] o que eu falei,
[21:00 - 21:00] assim,
[21:01 - 21:02] hoje um grande público
[21:02 - 21:03] que chega na Power T,
[21:03 - 21:05] que hoje vem do Active Campanha,
[21:06 - 21:06] né?
[21:06 - 21:06] Assim,
[21:06 - 21:07] vem do Active Campanha,
[21:08 - 21:09] por ter muita
[21:09 - 21:10] similaridade
[21:10 - 21:11] em algumas coisas,
[21:11 - 21:11] né?
[21:12 - 21:12] Lógico que o visual
[21:12 - 21:13] é tudo diferente,
[21:14 - 21:15] mas o modo
[21:15 - 21:15] como a maquininha
[21:15 - 21:16] funciona ali
[21:16 - 21:18] é bem parecido.
[21:19 - 21:20] Aí ela disse,
[21:20 - 21:21] eu tenho que estudar
[21:21 - 21:21] esse negócio
[21:21 - 21:22] para entender direito.
[21:23 - 21:24] Eu gostei muito,
[21:24 - 21:24] e ainda mais
[21:24 - 21:25] que essa questão
[21:25 - 21:26] que pega o rastreio
[21:26 - 21:26] desde o início,
[21:26 - 21:27] o primeiro contato
[21:27 - 21:28] da pessoa entrou,
[21:29 - 21:30] identifica o que fez,
[21:30 - 21:31] o que não fez,
[21:31 - 21:32] como é que foi criado
[21:32 - 21:32] e tudo mais.
[21:33 - 21:33] É muito bom.
[21:35 - 21:35] Não,
[21:35 - 21:36] é isso aí mesmo.
[21:37 - 21:37] Aí, pessoal,
[21:37 - 21:38] aqui,
[21:38 - 21:39] na última opçãozinha
[21:39 - 21:40] que tem aqui também,
[21:40 - 21:42] também tem no Maltic 3.
[21:45 - 21:46] Lá no Maltic,
[21:47 - 21:49] ele vai fazer assim,
[21:49 - 21:50] importa automaticamente
[21:50 - 21:51] em segundo plano
[21:51 - 21:53] se o arquivo CSV
[21:53 - 21:55] possui mais colunas
[21:55 - 21:55] do que o definido.
[21:56 - 21:57] O que acontece,
[21:57 - 21:58] assim,
[21:59 - 22:00] lá no blog da PowerTik
[22:00 - 22:02] tem um artigo
[22:02 - 22:02] que eu falo
[22:02 - 22:03] sobre importação
[22:03 - 22:04] de contato.
[22:04 - 22:05] Tem uma planilha
[22:05 - 22:06] que eu dou
[22:06 - 22:07] que era de uma época,
[22:07 - 22:08] quem usa Maltic
[22:08 - 22:08] há muito tempo
[22:08 - 22:09] vai lembrar
[22:09 - 22:10] da famosa época
[22:10 - 22:11] do TF8,
[22:11 - 22:12] você subia as coisas,
[22:13 - 22:14] quebrava os assentos.
[22:14 - 22:15] Aí a gente
[22:15 - 22:16] colocava no Google
[22:16 - 22:17] planilhas
[22:17 - 22:18] e ele corrigia
[22:18 - 22:19] e salvava certinho.
[22:20 - 22:21] Teve essa época aí.
[22:22 - 22:22] Mas lá eu falo,
[22:22 - 22:23] eu falo assim,
[22:23 - 22:23] olha gente,
[22:23 - 22:26] se você conseguir importar
[22:26 - 22:27] só o que você vai usar
[22:27 - 22:29] já é um bom caminho.
[22:30 - 22:30] Por exemplo,
[22:30 - 22:31] na PowerTik,
[22:31 - 22:31] por exemplo,
[22:31 - 22:31] que na PowerTik
[22:31 - 22:33] o que eu uso mesmo
[22:33 - 22:34] é o nome da pessoa,
[22:34 - 22:35] o e-mail da pessoa,
[22:37 - 22:39] se ela tem Maltic ou não,
[22:39 - 22:41] se ela é aluno ou não,
[22:41 - 22:42] o que eu uso
[22:42 - 22:42] no meu dia a dia
[22:42 - 22:43] é isso.
[22:43 - 22:44] E no caso do N20
[22:44 - 22:45] e do Maltic também,
[22:46 - 22:46] é assim,
[22:46 - 22:48] como que a gente classifica
[22:48 - 22:48] o uso dela
[22:48 - 22:49] da ferramenta?
[22:50 - 22:50] Então vamos colocar
[22:50 - 22:51] cinco, seis campos aí.
[22:52 - 22:53] Por que eu vou importar
[22:53 - 22:55] trinta campos no Maltic?
[22:55 - 22:55] Eu vou criar lá
[22:55 - 22:57] oitenta campos no Maltic.
[22:58 - 22:59] Então a gente fala assim,
[22:59 - 22:59] olha,
[23:00 - 23:01] só coloca na ferramenta
[23:01 - 23:02] o que você vai usar.
[23:03 - 23:03] Ah, Luiz,
[23:03 - 23:06] mas daqui a seis meses
[23:06 - 23:07] vai entrar um cara novo aqui
[23:07 - 23:08] e ele vai querer mexer.
[23:09 - 23:10] Então joga o problema
[23:10 - 23:11] do futuro
[23:11 - 23:12] e joga para o futuro.
[23:13 - 23:13] Assim,
[23:14 - 23:15] quando ele chegar,
[23:15 - 23:16] aí você importa
[23:16 - 23:17] e atualiza esse campo aí.
[23:18 - 23:19] Mas se você não precisa dele hoje,
[23:19 - 23:20] não coloque ele hoje
[23:20 - 23:21] aqui no Maltic.
[23:21 - 23:22] a gente vai ter
[23:22 - 23:23] as aulas
[23:23 - 23:24] de Data Lake
[23:24 - 23:25] que é justamente
[23:25 - 23:25] essa ideia.
[23:26 - 23:27] Eu vou salvar em outro lugar
[23:27 - 23:28] muito mais apropriado
[23:28 - 23:30] o dia que eu precisar
[23:30 - 23:31] eu consigo lá
[23:31 - 23:32] ler isso aqui
[23:32 - 23:32] e jogar de volta
[23:32 - 23:33] no Maltic.
[23:34 - 23:34] Então assim,
[23:35 - 23:38] e aqui nessa opção,
[23:38 - 23:39] ele fala assim,
[23:39 - 23:39] olha,
[23:39 - 23:41] se tiver muitas colunas
[23:41 - 23:43] no arquivo,
[23:43 - 23:45] importa em segundo plano.
[23:46 - 23:47] o Maltic é assim,
[23:47 - 23:47] gente,
[23:47 - 23:48] eu posso enviar e-mail
[23:48 - 23:49] em primeiro plano,
[23:49 - 23:50] ou seja,
[23:50 - 23:51] pelo navegador
[23:51 - 23:52] acompanhando o progresso
[23:52 - 23:54] e eu posso importar contato
[23:54 - 23:55] em primeiro plano
[23:55 - 23:56] acompanhando ali
[23:56 - 23:56] o progresso
[23:56 - 23:57] pelo navegador.
[23:58 - 23:59] Essa é sempre
[23:59 - 24:00] a opção mais lenta
[24:00 - 24:02] porque o servidor web,
[24:02 - 24:03] ele por natureza,
[24:04 - 24:05] ele é limitado.
[24:05 - 24:06] Ele vai ter limite
[24:06 - 24:07] de CPU,
[24:07 - 24:08] limite de recurso.
[24:09 - 24:09] O Maltic fala assim,
[24:10 - 24:10] olha,
[24:10 - 24:12] se tiver mais de cinco campos
[24:12 - 24:14] que você associou ali,
[24:14 - 24:15] automaticamente
[24:15 - 24:16] coloca a importação
[24:16 - 24:17] em segundo plano.
[24:18 - 24:19] Em segundo plano,
[24:19 - 24:20] ele vai conseguir usar
[24:20 - 24:21] muito mais memória,
[24:21 - 24:22] muito mais CPU
[24:22 - 24:23] e vai executar
[24:23 - 24:24] esse trabalho aqui
[24:24 - 24:25] muito mais rápido.
[24:26 - 24:26] Então,
[24:26 - 24:27] muita gente fala assim,
[24:27 - 24:27] nossa, Luiz,
[24:27 - 24:28] o Maltic é muito lento
[24:28 - 24:29] que vai importar contato.
[24:29 - 24:30] Eu falo assim,
[24:30 - 24:30] ah,
[24:30 - 24:31] depende,
[24:31 - 24:32] você está importando quanto.
[24:32 - 24:32] Ah,
[24:32 - 24:34] eu importei dois mil contatos,
[24:34 - 24:35] não era para ser lento
[24:35 - 24:35] para dois mil contatos.
[24:36 - 24:37] Dois mil contatos
[24:37 - 24:38] em segundo plano,
[24:38 - 24:39] em um minuto,
[24:39 - 24:39] dois minutos,
[24:39 - 24:40] ele importa.
[24:40 - 24:41] Mas no primeiro plano,
[24:42 - 24:42] fica lá,
[24:42 - 24:43] sofrivelmente,
[24:43 - 24:44] um por cento.
[24:45 - 24:45] Aí você fica,
[24:45 - 24:46] você põe uma música,
[24:46 - 24:48] você abre uma aba no YouTube,
[24:48 - 24:49] assiste um vídeo,
[24:49 - 24:51] você volta 3%.
[24:51 - 24:53] Você põe no podcast lá
[24:53 - 24:55] e fica duas horas no podcast
[24:55 - 24:56] quando você volta com 18%.
[24:56 - 24:58] Porque no primeiro plano,
[24:58 - 25:00] ele vai ser sempre mais lento.
[25:00 - 25:01] Então, pessoal,
[25:01 - 25:03] aqui você meio que já força ele.
[25:03 - 25:03] Então,
[25:04 - 25:04] ó,
[25:04 - 25:06] importou mais do que três colunas,
[25:07 - 25:08] está aqui em segundo plano.
[25:08 - 25:09] Para não demorar mesmo,
[25:09 - 25:10] entendeu?
[25:10 - 25:11] porque o mouse
[25:11 - 25:12] vai fazer isso,
[25:12 - 25:13] vai verificar se existe.
[25:14 - 25:15] Se existe,
[25:16 - 25:17] ele vai atualizar.
[25:18 - 25:18] Então, assim,
[25:19 - 25:20] tem uma série de operações
[25:20 - 25:21] que ele executa.
[25:21 - 25:21] Não é só ir lá
[25:21 - 25:22] e jogar o cara lá dentro.
[25:23 - 25:23] Então,
[25:24 - 25:25] é uma opçãozinha a mais
[25:25 - 25:25] que entrou aqui
[25:25 - 25:26] para ajudar a gente
[25:26 - 25:28] em questão de desempenho,
[25:28 - 25:28] entendeu?
[25:29 - 25:29] E fora também
[25:29 - 25:31] que no front,
[25:31 - 25:32] está rodando todo o resto,
[25:32 - 25:32] né?
[25:33 - 25:33] Imagens,
[25:33 - 25:34] dúvidas,
[25:34 - 25:35] outras coisas.
[25:35 - 25:36] Você está amarrando
[25:36 - 25:37] uma coisa ali
[25:37 - 25:38] que está atrapalhando
[25:38 - 25:38] os outros por cima.
[25:39 - 25:39] Exatamente.
[25:39 - 25:40] Perfeito isso aí.
[25:41 - 25:41] Você está jogando
[25:41 - 25:42] um processamento nele
[25:42 - 25:43] que não precisava estar ali,
[25:43 - 25:43] né?
[25:43 - 25:44] E aí, assim,
[25:44 - 25:45] de novo, né?
[25:45 - 25:46] É uma caixinha
[25:46 - 25:48] que cabe processos.
[25:48 - 25:49] Você começa a usar processos
[25:49 - 25:50] para coisas que não precisavam usar,
[25:51 - 25:52] vai faltar
[25:52 - 25:53] para coisas que precisam usar,
[25:53 - 25:53] né?
[25:54 - 25:54] Então,
[25:54 - 25:55] é bom mesmo
[25:55 - 25:56] essa colocação.
[25:56 - 25:57] É bom ficar esperto
[25:57 - 25:58] com isso também.
[26:02 - 26:02] Pegaram então, pessoal,
[26:03 - 26:03] essa parte aqui
[26:03 - 26:04] dos contatos?
[26:05 - 26:07] Como que eu faço o merge ali, né?
[26:07 - 26:08] Na hora que eu vou usar
[26:08 - 26:09] os campos-chave,
[26:09 - 26:10] como que eu organizo
[26:10 - 26:10] as colunias
[26:10 - 26:11] em relação
[26:11 - 26:13] à importação aqui, né?
[26:13 - 26:14] As colunas da importação.
[26:16 - 26:17] O Maltic 4,
[26:18 - 26:19] isso aqui eu achei legal nele.
[26:20 - 26:22] Ele colocou aqui
[26:22 - 26:23] um padrão novo, né?
[26:24 - 26:24] Isso aqui é novo
[26:24 - 26:25] do Maltic 4,
[26:25 - 26:26] que é o seguinte.
[26:28 - 26:29] Eu acho que eles vão
[26:29 - 26:29] colocar isso aqui
[26:29 - 26:30] em outras partes também.
[26:30 - 26:31] Eu estou torcendo
[26:31 - 26:31] para colocar.
[26:32 - 26:33] Olha que legal isso aqui.
[26:33 - 26:34] O custódia,
[26:34 - 26:35] o pessoal que usa
[26:35 - 26:35] Maltic,
[26:35 - 26:36] há mais tempo.
[26:37 - 26:38] Se o segmento
[26:38 - 26:41] não for atualizado
[26:41 - 26:42] depois de X horas,
[26:43 - 26:44] ele vai pôr
[26:44 - 26:45] uma exclamação
[26:45 - 26:45] vermelhinha
[26:45 - 26:46] na frente do segmento.
[26:47 - 26:48] Deixa eu ver
[26:48 - 26:49] se eu vou ter algum
[26:49 - 26:49] aqui no meu
[26:49 - 26:50] da PowerTik.
[26:51 - 26:51] Que nem esse do Luiz
[26:51 - 26:52] aqui eu não tenho.
[26:52 - 26:53] Está tudo certinho.
[26:54 - 26:55] A PowerTik eu tenho.
[26:56 - 26:57] Tem alguns segmentos
[26:57 - 26:58] que eu não atualizo mesmo.
[27:00 - 27:00] Então, assim,
[27:01 - 27:01] o que acontece, pessoal?
[27:01 - 27:03] Isso aqui é a mão na roda, né?
[27:03 - 27:05] Então, isso aqui,
[27:05 - 27:05] o Thiago,
[27:05 - 27:06] lá, o Thiago,
[27:06 - 27:07] se o Maltic
[27:07 - 27:08] deu um pau
[27:08 - 27:09] não está conseguindo
[27:09 - 27:10] rodar o segmento,
[27:10 - 27:12] uma das maneiras
[27:12 - 27:12] que você vai ter
[27:12 - 27:14] de diagnosticar isso daí
[27:14 - 27:15] é a hora que você
[27:15 - 27:16] olhar ali o segmento
[27:16 - 27:17] e tiver todos com,
[27:18 - 27:18] não digo todos,
[27:19 - 27:20] mas tiver alguns ali
[27:20 - 27:21] com uma exclamaçãozinha
[27:21 - 27:21] na frente,
[27:22 - 27:23] significa o seguinte.
[27:23 - 27:23] Como a Chrome
[27:23 - 27:25] roda de 10 em 10 minutos,
[27:25 - 27:26] significa que é
[27:26 - 27:27] para rodar de 10 em 10 minutos.
[27:28 - 27:29] Agora, se faz uma hora
[27:29 - 27:30] que não rodou,
[27:30 - 27:31] tem coisa errada.
[27:31 - 27:32] Quer dizer que está parado.
[27:33 - 27:33] Entendeu?
[27:33 - 27:35] Então, é mais um fator aí
[27:35 - 27:38] para ajudar a gente a...
[27:38 - 27:39] Acho que eu não vou ter...
[27:39 - 27:39] Aqui, olha.
[27:41 - 27:42] Eu parei aqui o segmento,
[27:42 - 27:43] ele mostra uma exclamação aqui, olha.
[27:44 - 27:44] Olha lá,
[27:44 - 27:45] 500 horas, olha,
[27:45 - 27:47] que esse segmento não rodou.
[27:47 - 27:47] Está vendo?
[27:48 - 27:48] Então, sim,
[27:48 - 27:49] isso aqui é uma...
[27:49 - 27:50] Eu vou te avisar ali.
[27:51 - 27:52] Ah, é, pessoal.
[27:52 - 27:53] Esse aqui, olha.
[27:53 - 27:54] Você viu que apareceu aqui
[27:54 - 27:56] o CRF token ali, né?
[27:56 - 27:57] Apareceu ali, não.
[27:58 - 27:58] Isso é o seguinte.
[27:59 - 28:00] Cada itemzinho aqui, olha.
[28:00 - 28:01] Cada contador
[28:01 - 28:01] que o Maltic tem aqui,
[28:03 - 28:03] ele vai fazer
[28:03 - 28:05] uma requisição a JAX, né?
[28:05 - 28:07] Ele vai rodar em segundo plano,
[28:07 - 28:08] cata o número
[28:08 - 28:09] e atualiza só esse número
[28:09 - 28:09] para mim.
[28:10 - 28:12] Do Maltic 3 em diante,
[28:12 - 28:12] é assim.
[28:13 - 28:14] Como eu desloguei,
[28:14 - 28:15] você viu que eu desloguei, né?
[28:15 - 28:15] Eu fui cessar,
[28:15 - 28:16] ele me mandou para o login.
[28:17 - 28:18] A hora que eu mandei
[28:18 - 28:18] para cá de novo,
[28:20 - 28:20] essa tela
[28:20 - 28:21] que vocês estão vendo aqui,
[28:22 - 28:23] ela estava logada.
[28:24 - 28:25] Esse JAX,
[28:25 - 28:26] que estava rodando
[28:26 - 28:26] em segundo plano ali,
[28:27 - 28:28] estava com a sessão antiga
[28:28 - 28:29] deslogado.
[28:29 - 28:30] Então, por isso,
[28:30 - 28:31] o que o Maltic entendeu?
[28:31 - 28:32] Falou assim,
[28:32 - 28:32] opa,
[28:32 - 28:33] eu estou estranhando isso daqui.
[28:34 - 28:34] Você está pedindo
[28:34 - 28:36] uma informação para mim
[28:36 - 28:37] através do JAX,
[28:37 - 28:39] só que você não está logado.
[28:39 - 28:40] Mas eu já estava, né?
[28:40 - 28:41] Então, eu apertei o F5,
[28:41 - 28:42] eu forcei ele
[28:42 - 28:44] a atualizar tudo, né?
[28:44 - 28:45] Só que eu acho
[28:45 - 28:46] que em algum momento
[28:46 - 28:47] eles vão arrumar isso daí.
[28:47 - 28:49] Não é um bug, tá, gente?
[28:49 - 28:50] Mas é uma coisa
[28:50 - 28:51] que pode ser melhorada, né?
[28:51 - 28:52] Assim,
[28:53 - 28:53] essa questão
[28:53 - 28:55] de quando
[28:55 - 28:57] eu logar
[28:57 - 28:58] e voltar,
[28:58 - 28:59] ele considerar
[28:59 - 29:00] nas requisições
[29:00 - 29:00] em paralelo
[29:00 - 29:02] que eu estou logado, né?
[29:03 - 29:04] Então, assim,
[29:04 - 29:05] é uma questão do Maltic,
[29:05 - 29:06] que eles vão ter que melhorar aí.
[29:07 - 29:08] Mas aqui é legal, né?
[29:08 - 29:09] Isso aqui eu acho legal,
[29:09 - 29:10] essa questão, assim,
[29:10 - 29:11] de você poder ver isso daqui.
[29:12 - 29:12] Isso aqui, Tiago,
[29:12 - 29:13] o Tiago que perguntou
[29:13 - 29:14] na aula da
[29:14 - 29:16] como que eu sei
[29:16 - 29:17] que está com problema, né?
[29:18 - 29:19] Nesse caso meu aqui, Tiago,
[29:19 - 29:22] eu desabilitei o segmento.
[29:22 - 29:22] Então, é isso mesmo.
[29:23 - 29:23] Eu desabilitei,
[29:23 - 29:24] ele não vai construir mais.
[29:25 - 29:27] Mas se tivesse habilitado aqui,
[29:28 - 29:28] né,
[29:28 - 29:29] e tivesse aqui na frente,
[29:30 - 29:31] aí já é um sinal
[29:31 - 29:31] para você
[29:31 - 29:32] falar assim,
[29:32 - 29:33] opa, tem
[29:33 - 29:35] aqui no interior,
[29:35 - 29:35] a gente fala,
[29:35 - 29:37] tem cachorro nesse mato, né?
[29:37 - 29:38] É uma questão
[29:38 - 29:38] de você ir lá
[29:38 - 29:39] e ver que
[29:39 - 29:40] tem coisa errada aí.
[29:42 - 29:43] Então, isso aqui é legal,
[29:43 - 29:44] você pode vir aqui
[29:44 - 29:45] e colocar um número de horas
[29:45 - 29:46] que você quer,
[29:46 - 29:47] a partir de um,
[29:48 - 29:48] o número inteiro.
[29:49 - 29:49] Ah, Luiz,
[29:49 - 29:50] uma hora é muito pouco,
[29:51 - 29:51] meu mount
[29:51 - 29:52] que demora muito tempo
[29:52 - 29:53] mesmo para rodar segmento.
[29:53 - 29:55] Então, põe 12 horas,
[29:55 - 29:55] que seja.
[29:56 - 29:56] Então,
[29:56 - 29:57] passou desse período aqui,
[29:58 - 29:59] o segmento não foi atualizado,
[30:00 - 30:01] o mount vai mostrar
[30:01 - 30:02] um vermelhinho lá para vocês.
[30:02 - 30:03] Isso aqui eu achei legal também.
[30:04 - 30:05] Pegaram aqui, pessoal,
[30:05 - 30:06] essa parte também aqui?
[30:07 - 30:08] Peguei.
[30:09 - 30:09] Gostei.
[30:10 - 30:11] É, é uma...
[30:11 - 30:12] Devia ter...
[30:12 - 30:13] Acho que eles vão colocar em mais,
[30:13 - 30:14] porque isso aqui é legal ter, né?
[30:14 - 30:16] A gente saber que não rodou, né?
[30:16 - 30:17] Uma coisa que era para rodar
[30:17 - 30:18] e não rodou.
[30:18 - 30:18] Isso aqui eu acho que é interessante.
[30:18 - 30:20] Até na campanha também,
[30:20 - 30:21] às vezes é bom, né?
[30:21 - 30:22] Na campanha, broadcast, né?
[30:22 - 30:23] Você agendou um e-mail
[30:23 - 30:24] e o e-mail não saiu.
[30:24 - 30:25] Ele marcar lá que,
[30:25 - 30:26] ó, deu algum problema aqui
[30:26 - 30:28] e depois daquela hora
[30:28 - 30:29] que você marcou,
[30:29 - 30:31] não tem nenhum e-mail enviado ainda,
[30:31 - 30:32] ele poder marcar lá
[30:32 - 30:33] para a gente que der o erro, né?
[30:33 - 30:34] Isso aqui eu acho que é...
[30:34 - 30:36] Vai ter futuro
[30:36 - 30:36] na ferramenta isso daí.
[30:38 - 30:40] O ideal é futuro, Luiz.
[30:41 - 30:41] Aqui?
[30:42 - 30:43] É.
[30:44 - 30:46] Ah, Rose, é...
[30:46 - 30:47] Eu acho que uma hora...
[30:47 - 30:48] Uma hora tá bom, assim.
[30:48 - 30:49] Uma hora...
[30:49 - 30:51] Uma hora?
[30:52 - 30:53] É porque, assim, ó,
[30:53 - 30:53] teoricamente,
[30:54 - 30:56] as crons funcionam ali
[30:56 - 30:57] de 10 minutos,
[30:57 - 30:59] 5 minutos, né?
[30:59 - 31:00] Ninguém tem uma cron...
[31:00 - 31:01] Então, assim,
[31:01 - 31:02] se for de 10 minutos,
[31:02 - 31:05] vai rodar 6 vezes em uma hora.
[31:05 - 31:06] Então, é para rodar
[31:06 - 31:07] pelo menos uma vez,
[31:07 - 31:07] entendeu?
[31:07 - 31:07] Não, não.
[31:08 - 31:09] Agora, se uma hora
[31:09 - 31:10] ela não rodou nenhuma vez,
[31:11 - 31:12] já é um tempo bom
[31:12 - 31:13] para você alertar ali.
[31:13 - 31:14] A não ser que você tenha
[31:14 - 31:16] muitos segmentos.
[31:16 - 31:17] Muitos segmentos, entendeu?
[31:17 - 31:18] Aqui, no meu, por exemplo,
[31:19 - 31:19] aqui, ó,
[31:19 - 31:20] eu tenho no da Power Tick, ó,
[31:21 - 31:22] eu tenho 113 segmentos
[31:22 - 31:24] no da Power Tick.
[31:24 - 31:24] Nossa.
[31:24 - 31:25] Então, assim,
[31:25 - 31:26] o meu vai demorar ali
[31:26 - 31:27] uma hora mesmo
[31:27 - 31:27] para rodar tudo,
[31:28 - 31:28] entendeu?
[31:29 - 31:30] Então, aí eu posso ir ali
[31:30 - 31:31] e colocar duas horas,
[31:31 - 31:31] que seja, né?
[31:32 - 31:32] Mas, assim, acho que,
[31:33 - 31:33] no geral,
[31:33 - 31:34] uma hora tá bom.
[31:34 - 31:35] Assim, uma hora já é
[31:35 - 31:36] um bom tempo
[31:36 - 31:36] para saber que
[31:36 - 31:38] as coisas pararam
[31:38 - 31:39] de funcionar, entendeu?
[31:40 - 31:41] Tá.
[31:41 - 31:43] Já é um bom tempo
[31:43 - 31:43] para, pelo menos,
[31:43 - 31:44] aquela história, né?
[31:44 - 31:45] Pelo menos,
[31:45 - 31:47] já liga um alerta na gente, né?
[31:47 - 31:48] Opa, tem coisa errada aí.
[31:48 - 31:49] Lembrando que campanha
[31:49 - 31:51] precisa de segmento,
[31:51 - 31:52] os e-mails de broadcast
[31:52 - 31:53] precisam de segmento.
[31:54 - 31:55] Se parou o segmento,
[31:55 - 31:56] parou o resto também.
[31:57 - 31:58] Então, como ele é a base
[31:58 - 31:59] de tudo ali, né?
[31:59 - 31:59] No Maltic.
[32:00 - 32:01] Então, se parou o segmento.
[32:03 - 32:05] Pessoal, aqui no Company,
[32:05 - 32:07] mesma coisa lá do contato, né?
[32:07 - 32:09] Quando você for importar ali
[32:09 - 32:10] empresa, né?
[32:10 - 32:11] Você vai poder falar
[32:11 - 32:12] se você quer usar o End
[32:12 - 32:14] ou War, né?
[32:14 - 32:16] Nos campos-chave da empresa.
[32:17 - 32:20] Esse ABM, né?
[32:20 - 32:21] Que é você usar o Maltic
[32:21 - 32:22] para lidar com a empresa,
[32:22 - 32:24] eu não cheguei a usar muito, não.
[32:25 - 32:25] Tá?
[32:25 - 32:26] Essa aqui é uma coisa assim,
[32:26 - 32:26] a gente lida mais
[32:26 - 32:28] com o contato mesmo.
[32:28 - 32:30] Mas qual que é o conceito?
[32:31 - 32:32] Imagina que a Rose
[32:32 - 32:33] tenha três funcionários, né?
[32:33 - 32:34] Ela tem uma empresa,
[32:34 - 32:35] ela tem três funcionários.
[32:36 - 32:37] E eu estou lá
[32:37 - 32:37] me relacionando
[32:37 - 32:39] com um desses funcionários
[32:39 - 32:39] para poder vender
[32:39 - 32:40] o Maltic para o cara.
[32:41 - 32:41] Então, eu estou
[32:41 - 32:42] numa troca de e-mail
[32:42 - 32:43] há um mês com ele.
[32:44 - 32:45] Então, esse cara
[32:45 - 32:46] ganhou pontuação,
[32:46 - 32:46] enfim,
[32:46 - 32:47] eu mandei um monte
[32:47 - 32:49] pôr os tags nele,
[32:49 - 32:49] fiz tudo isso aí com ele.
[32:50 - 32:51] Aí, a Rose pega
[32:51 - 32:53] e dispensa esse cara.
[32:53 - 32:54] Esse cara não faz mais
[32:54 - 32:55] parte da equipe.
[32:57 - 32:58] Esse contato
[32:58 - 32:59] não vai mais receber e-mail,
[32:59 - 33:00] não vai mais conversar comigo.
[33:00 - 33:01] Então, todo aquele histórico
[33:01 - 33:03] que eu tive com ele
[33:03 - 33:04] de pontuação de tudo
[33:04 - 33:05] se perdeu.
[33:06 - 33:06] Porque eu vou ter
[33:06 - 33:08] que ir de novo
[33:08 - 33:08] do zero
[33:08 - 33:09] com uma outra pessoa.
[33:10 - 33:10] Entendeu?
[33:10 - 33:12] Então, quando você passa
[33:12 - 33:13] a usar o ABM,
[33:13 - 33:14] que é o marketing
[33:14 - 33:15] voltado para contas,
[33:15 - 33:16] o account,
[33:17 - 33:18] account, marketing,
[33:18 - 33:18] mais assim,
[33:19 - 33:19] você está lidando
[33:19 - 33:20] com a empresa.
[33:20 - 33:21] Você manda e-mail
[33:21 - 33:22] para todo mundo,
[33:22 - 33:23] para todo mundo da empresa.
[33:24 - 33:25] Alguém vai te responder.
[33:26 - 33:26] E na hora que você
[33:26 - 33:27] for dar uma pontuação,
[33:27 - 33:29] você pontua a empresa
[33:29 - 33:30] e não os contatos.
[33:31 - 33:32] Então, se eu troco
[33:32 - 33:33] as pessoas da empresa,
[33:34 - 33:35] eu continuo mantendo
[33:35 - 33:36] assim o meu,
[33:36 - 33:37] vamos dizer assim,
[33:37 - 33:38] a minha jornada
[33:38 - 33:39] da empresa.
[33:39 - 33:40] Independente
[33:40 - 33:41] de quem são os contatos.
[33:42 - 33:42] Entendeu?
[33:43 - 33:43] Então, assim,
[33:44 - 33:45] para quem trabalha
[33:45 - 33:46] com esse tipo de negócio,
[33:46 - 33:48] Luiz, eu me relaciono
[33:48 - 33:48] com a empresa.
[33:49 - 33:51] E eu vou falar lá,
[33:51 - 33:52] eu não tenho
[33:52 - 33:52] uma pessoa fixa
[33:52 - 33:53] para falar.
[33:53 - 33:54] Então, assim,
[33:54 - 33:55] eu vou ter que pontuar
[33:55 - 33:56] essa pessoa.
[33:56 - 33:57] A hora que tiver
[33:57 - 33:58] com 50 pontos,
[33:58 - 33:59] eu vou ter que mandar
[33:59 - 34:00] para o meu CRM,
[34:01 - 34:02] para o meu vendedor.
[34:03 - 34:04] Então, esse é um problema.
[34:04 - 34:04] Como é que você vai
[34:04 - 34:05] trabalhar individualmente
[34:05 - 34:06] com isso daí?
[34:06 - 34:07] Então, você pontua
[34:07 - 34:08] a empresa.
[34:08 - 34:08] Entendeu?
[34:08 - 34:09] Você marca
[34:09 - 34:11] e você pode criar
[34:11 - 34:12] campos customizados
[34:12 - 34:13] para a empresa, né?
[34:13 - 34:14] É um tipo de marketing
[34:14 - 34:15] que existe, né?
[34:15 - 34:16] Assim, com certeza
[34:16 - 34:17] tem aí as suas
[34:17 - 34:18] aplicabilidades.
[34:18 - 34:18] Eu, particularmente,
[34:19 - 34:20] nunca mexi muito com ele.
[34:20 - 34:21] Não sei se algum de vocês
[34:21 - 34:22] aqui já trabalhou também
[34:22 - 34:23] assim, mas é legal
[34:23 - 34:24] de saber que o Malte
[34:24 - 34:24] tem isso.
[34:25 - 34:26] Quando você quer vender
[34:26 - 34:27] um produto,
[34:27 - 34:29] imagina um processo aí,
[34:29 - 34:31] ainda mais no nosso país,
[34:31 - 34:32] que é tudo muito burocrático,
[34:33 - 34:34] um contrato
[34:34 - 34:35] que demora seis meses
[34:35 - 34:35] para você poder fechar.
[34:36 - 34:38] A gente tem um cliente aqui
[34:38 - 34:40] que é no mínimo
[34:40 - 34:40] três meses
[34:40 - 34:41] para qualquer coisa
[34:41 - 34:42] com ele.
[34:42 - 34:43] Assim, se ele pedir
[34:43 - 34:43] um suporte,
[34:44 - 34:45] eu mando o orçamento
[34:45 - 34:46] no mínimo três meses
[34:46 - 34:48] para o cara poder me dizer
[34:48 - 34:49] se aprovar ou não, né?
[34:50 - 34:51] Nesses órgãos
[34:51 - 34:52] de governo,
[34:52 - 34:53] assim, é tudo mais difícil,
[34:53 - 34:54] né?
[34:54 - 34:55] Então, assim,
[34:55 - 34:57] nesse caso aí,
[34:57 - 34:58] nesses três meses,
[34:58 - 34:59] trocou todo mundo já.
[35:00 - 35:01] Da hora que for mandar
[35:01 - 35:01] um e-mail,
[35:02 - 35:02] não tem mais ninguém
[35:02 - 35:03] que eu conversei
[35:03 - 35:03] da última vez
[35:03 - 35:04] que eu conversei,
[35:04 - 35:04] entendeu?
[35:04 - 35:05] São outras pessoas.
[35:06 - 35:07] Mas a empresa
[35:07 - 35:09] continua com a sua pontuação,
[35:09 - 35:11] continua com os dados lá, né?
[35:12 - 35:12] Então, assim,
[35:12 - 35:13] é uma maneira que o Malti
[35:13 - 35:13] tem de trabalhar
[35:13 - 35:14] com esse conceito.
[35:15 - 35:15] Eu não sei, assim,
[35:16 - 35:17] com certeza vai ter alguém aí
[35:17 - 35:18] que vai usar
[35:18 - 35:21] essa opção de empresa, né?
[35:22 - 35:22] Pegaram aqui,
[35:22 - 35:23] então, pessoal,
[35:23 - 35:24] a mesma coisa do contato.
[35:24 - 35:24] Na hora que você for importar,
[35:25 - 35:26] vai verificar os campos-chave
[35:26 - 35:27] e vai atualizar
[35:27 - 35:29] para evitar de duplicar, né?
[35:30 - 35:31] Hein, Luiz?
[35:32 - 35:33] Nesse caso aí
[35:33 - 35:35] de controle por empresa
[35:35 - 35:36] está muito ligado
[35:36 - 35:38] a cursos,
[35:38 - 35:38] por exemplo,
[35:39 - 35:40] que as companhias
[35:40 - 35:42] contratam
[35:42 - 35:43] e é gerenciado
[35:43 - 35:44] por um líder de grupo
[35:44 - 35:45] que vai fornecendo
[35:45 - 35:46] o acesso.
[35:47 - 35:47] Sim.
[35:49 - 35:49] É isso mesmo.
[35:49 - 35:50] Aí lá você pode
[35:50 - 35:51] colocar todos os dados
[35:51 - 35:52] da jornada
[35:52 - 35:53] da venda desse curso, né?
[35:54 - 35:54] Qual é o plano
[35:54 - 35:55] que ele assinou,
[35:55 - 35:56] quantos contatos
[35:56 - 35:56] que ele pode ter.
[35:57 - 35:59] E você pode segmentar também, né?
[35:59 - 36:00] Na hora que você for segmentar
[36:00 - 36:01] os contatos, né?
[36:02 - 36:03] Você segmenta os contatos
[36:03 - 36:03] usando os dados
[36:03 - 36:04] da empresa.
[36:05 - 36:06] Então, é legal pra caramba.
[36:06 - 36:07] Você falou, né?
[36:07 - 36:09] Você vai conseguir ter essa...
[36:09 - 36:12] Tem aplicabilidade, né?
[36:12 - 36:13] Imagina quem trabalha
[36:13 - 36:13] com um supostinho
[36:13 - 36:14] com material de hospital,
[36:15 - 36:15] por exemplo,
[36:16 - 36:17] que é pra comprar
[36:17 - 36:18] uma máquina de ressonância.
[36:18 - 36:19] Deve ser um valor,
[36:20 - 36:20] assim,
[36:20 - 36:21] uma jornada enorme
[36:21 - 36:22] pra poder vender aquilo ali, né?
[36:23 - 36:24] E nesse meio tempo aí
[36:24 - 36:25] as pessoas rodam, né?
[36:25 - 36:26] Hoje em dia, sim.
[36:26 - 36:27] Hoje em dia não deu resultado,
[36:27 - 36:28] rodou.
[36:28 - 36:30] Então, é...
[36:30 - 36:33] É uma opção interessante
[36:33 - 36:34] que tem na ferramenta aí, né?
[36:36 - 36:36] Pessoal,
[36:36 - 36:38] aqui na parte de notificações
[36:38 - 36:40] também é interessante, né?
[36:42 - 36:43] Lembra que eu falei pra vocês
[36:43 - 36:44] que tem esse sininho aqui, ó?
[36:45 - 36:46] Luiz, só um minutinho.
[36:46 - 36:47] Antes de você começar.
[36:47 - 36:48] Então, o ideal aqui
[36:48 - 36:49] em Company
[36:49 - 36:50] deixa a End?
[36:51 - 36:52] Pode deixar o War também.
[36:53 - 36:54] Ah, tá.
[36:54 - 36:56] O War é mais flexível, né?
[36:56 - 36:57] O End, ele é mais restrito,
[36:57 - 36:57] entendeu?
[36:58 - 36:59] Ah, tá.
[36:59 - 37:00] Tá bom.
[37:00 - 37:00] Obrigada.
[37:01 - 37:01] Nada.
[37:01 - 37:02] Pode perguntar.
[37:02 - 37:03] Fica vontade, gente.
[37:03 - 37:04] Pra perguntar mesmo.
[37:06 - 37:06] Aqui, pessoal,
[37:06 - 37:08] nessa questão de notificações aqui,
[37:08 - 37:10] também é novo no Malte 4,
[37:10 - 37:10] essa questão,
[37:11 - 37:12] esse sininho aqui, né?
[37:12 - 37:12] Então,
[37:12 - 37:13] quando alguma campanha
[37:13 - 37:14] dá errado,
[37:15 - 37:16] é pra enviar uma notificação
[37:16 - 37:17] pro autor?
[37:17 - 37:19] Nesse caso aqui,
[37:19 - 37:21] dessa notificação aqui,
[37:22 - 37:23] eles estão testando até
[37:23 - 37:25] mandar por e-mail pra gente,
[37:25 - 37:26] que seria o ideal ainda,
[37:26 - 37:28] porque eu teria que logar
[37:28 - 37:29] no Maltec
[37:29 - 37:31] pra ver no sininho
[37:31 - 37:31] que deu pau.
[37:32 - 37:33] Eles estão trabalhando
[37:33 - 37:34] pra poder, assim,
[37:34 - 37:35] depois um pouco também
[37:35 - 37:36] segmento,
[37:36 - 37:37] broadcast,
[37:37 - 37:38] um pouco mais opções aqui.
[37:38 - 37:40] quando der algum erro no Maltec
[37:40 - 37:41] ele mandar um e-mail
[37:41 - 37:42] pra gente avisando.
[37:42 - 37:43] Então, assim,
[37:43 - 37:45] esse seria o melhor cenário mesmo, né?
[37:45 - 37:47] Porque eu vou ser notificado
[37:47 - 37:47] que algo deu errado.
[37:48 - 37:48] Hoje,
[37:48 - 37:49] eu falo pra vocês, né?
[37:49 - 37:50] Eu uso a listinha.
[37:50 - 37:51] A gente tava conversando aqui
[37:51 - 37:52] antes da aula, né?
[37:52 - 37:53] Nas minhas listinhas
[37:53 - 37:55] tem uma série de verificações.
[37:55 - 37:56] Eu começo o meu dia
[37:56 - 37:57] fazendo verificações, né?
[37:58 - 37:59] Das nove às dez
[37:59 - 38:00] eu tô verificando coisas.
[38:00 - 38:01] Tá tudo funcionando,
[38:02 - 38:03] tá todo mundo respirando ali,
[38:04 - 38:05] tá tudo certo, entendeu?
[38:06 - 38:06] Então, assim,
[38:06 - 38:07] isso aqui é legal, né?
[38:07 - 38:07] Assim,
[38:07 - 38:09] se ele pudesse me mandar
[38:09 - 38:10] uma mensagem,
[38:10 - 38:12] eu ficaria mais tranquilo, né?
[38:12 - 38:12] Assim, ó,
[38:12 - 38:14] uma campanha 18 travou.
[38:14 - 38:15] Então,
[38:15 - 38:16] isso aqui seria uma maravilha, né?
[38:16 - 38:18] Mas já entrou a campanha
[38:18 - 38:19] e o webhook, né?
[38:19 - 38:19] Então,
[38:20 - 38:22] aqui pra vocês vai aparecer.
[38:23 - 38:24] Sempre que der algum erro aqui
[38:24 - 38:25] ele vai avisar vocês por aqui.
[38:26 - 38:27] Já é uma novidade legal
[38:27 - 38:28] e do Maltec.
[38:28 - 38:29] esperar eles
[38:29 - 38:30] ampliarem, né?
[38:30 - 38:31] Essas opções aqui, né?
[38:33 - 38:34] Pessoal,
[38:34 - 38:35] aqui na landing page
[38:35 - 38:36] é naquela, né?
[38:37 - 38:37] Assim,
[38:37 - 38:38] pra quem usa
[38:38 - 38:39] landing page do Maltec,
[38:39 - 38:40] quem usa lá o Grape
[38:40 - 38:41] pra poder editar
[38:41 - 38:42] landing page,
[38:42 - 38:44] você pode vir aqui, ó,
[38:45 - 38:46] e colocar scripts
[38:46 - 38:47] na página.
[38:48 - 38:49] E é importante
[38:49 - 38:49] saber disso.
[38:50 - 38:51] Os scripts
[38:51 - 38:52] têm que ser inseridos
[38:52 - 38:52] por aqui,
[38:53 - 38:54] não na própria
[38:54 - 38:55] landing page.
[38:56 - 38:56] Ah, Luiz,
[38:56 - 38:57] eu uso clarity, né?
[38:57 - 38:58] a gente vai ver bastante
[38:58 - 38:58] aqui o clarity.
[38:59 - 38:59] Não sei se todos vocês
[38:59 - 39:00] conhecem o clarity.
[39:01 - 39:02] Vai colocar o código
[39:02 - 39:02] por aqui.
[39:03 - 39:03] Ah, Luiz,
[39:03 - 39:04] o Google Analytics,
[39:04 - 39:04] por aqui.
[39:04 - 39:06] Ah, eu quero o Tag Manager,
[39:06 - 39:07] por aqui.
[39:07 - 39:08] Então,
[39:08 - 39:09] é aqui que você vai colocar
[39:09 - 39:11] os scripts
[39:11 - 39:12] que vão ser inseridos
[39:12 - 39:13] em todas as landing pages
[39:13 - 39:14] do Maltec.
[39:15 - 39:15] Ah, Luiz,
[39:15 - 39:16] eu uso o Elementor.
[39:16 - 39:17] Então,
[39:17 - 39:17] aqui não tem nada a ver,
[39:17 - 39:18] tá, gente?
[39:18 - 39:19] Tem que inserir
[39:19 - 39:20] no WordPress daí.
[39:20 - 39:21] Aqui eu tô falando assim,
[39:21 - 39:21] ó,
[39:21 - 39:22] quem for montar
[39:22 - 39:23] a mesma landing page
[39:23 - 39:24] no Maltec, né?
[39:25 - 39:26] É mais simples
[39:26 - 39:27] a landing page,
[39:27 - 39:28] é mais restrito, né?
[39:28 - 39:29] Você não tem
[39:29 - 39:30] muitas opções
[39:30 - 39:31] de layout,
[39:31 - 39:32] mas funciona, né?
[39:32 - 39:33] A landing page
[39:33 - 39:33] do Maltec funciona.
[39:34 - 39:35] Eu, particularmente,
[39:35 - 39:36] prefiro usar o Elementor
[39:36 - 39:37] ou o WordPress
[39:37 - 39:38] ou alguma outra opção
[39:38 - 39:39] externa aí, né?
[39:40 - 39:42] Mas caso vocês queiram utilizar,
[39:42 - 39:43] é importante aqui,
[39:43 - 39:44] por dois motivos, gente.
[39:45 - 39:45] Primeiro,
[39:46 - 39:47] se você salvar o script lá,
[39:48 - 39:48] tem uma grande chance
[39:48 - 39:49] do Maltec
[39:49 - 39:50] remover o seu script,
[39:50 - 39:51] caso você põe
[39:51 - 39:52] na landing page.
[39:53 - 39:54] E um segundo problema
[39:54 - 39:56] é que no Grapes
[39:56 - 39:57] tem uma grande chance
[39:57 - 39:58] de quebrar o Grapes,
[39:59 - 39:59] porque o Malte,
[39:59 - 40:00] como o Maltec
[40:00 - 40:01] vai remover o script,
[40:01 - 40:03] às vezes ele remove errado.
[40:03 - 40:04] Nessa ele remover errado,
[40:05 - 40:06] dá um erro de script
[40:06 - 40:07] e não carrega o Grapes.
[40:08 - 40:09] Então, assim,
[40:09 - 40:10] é importante
[40:10 - 40:11] ter isso aqui, tá, gente?
[40:11 - 40:12] Landing page do Maltec,
[40:13 - 40:14] se for inserir script,
[40:15 - 40:16] só dá para inserir
[40:16 - 40:17] globalmente
[40:17 - 40:18] e por aqui, tá?
[40:18 - 40:19] Você vai pôr um por um
[40:19 - 40:20] aqui os seus scripts,
[40:20 - 40:22] aí eles serão aplicados
[40:22 - 40:23] em todas as suas landing pages.
[40:24 - 40:24] Beleza?
[40:26 - 40:27] E tem também a opção aqui
[40:27 - 40:28] de você poder exibir
[40:28 - 40:30] a categoria na URL, né?
[40:30 - 40:31] Então, imagina que você
[40:31 - 40:32] criou a categoria lá,
[40:32 - 40:34] e-books, por exemplo.
[40:34 - 40:35] Então, ficaria, né?
[40:36 - 40:38] maltec.luizof.dr
[40:38 - 40:39] barra e-books
[40:39 - 40:41] barra a landing page, né?
[40:42 - 40:42] Então, para quem for
[40:42 - 40:43] utilizar assim,
[40:44 - 40:46] eu prefiro usar
[40:46 - 40:47] a landing page externa
[40:47 - 40:48] por dois motivos.
[40:49 - 40:50] O primeiro,
[40:50 - 40:51] eu evito um tráfego
[40:51 - 40:52] no Maltec
[40:52 - 40:53] que o meu WordPress
[40:53 - 40:54] está ocioso,
[40:54 - 40:55] então eu prefiro
[40:55 - 40:56] colocar esse tráfego
[40:56 - 40:56] no meu WordPress.
[40:57 - 40:58] Por quê, né?
[40:58 - 40:59] Porque todo mundo vai,
[40:59 - 41:00] nem todo mundo
[41:00 - 41:00] que vai acessar
[41:00 - 41:01] ele vai preencher.
[41:02 - 41:03] Então, eu consigo
[41:03 - 41:03] tirar do Maltec
[41:03 - 41:04] um tráfego,
[41:04 - 41:05] eu consigo dividir
[41:05 - 41:06] o meu tráfego aí.
[41:07 - 41:08] E um outro motivo
[41:08 - 41:08] é a questão de layout,
[41:08 - 41:09] de design mesmo, né?
[41:09 - 41:10] Você vai ter muito
[41:10 - 41:11] mais possibilidades
[41:11 - 41:13] usando um Elementor,
[41:13 - 41:14] algum outro tipo
[41:14 - 41:15] de um Oxygen,
[41:15 - 41:17] que também é um
[41:17 - 41:18] editor fantástico
[41:18 - 41:19] por depressa,
[41:19 - 41:20] do que utilizando
[41:20 - 41:21] o Grapes, né?
[41:21 - 41:21] O Grapes vai atender
[41:21 - 41:22] você numa coisa
[41:22 - 41:23] mais simples.
[41:23 - 41:24] E atende mesmo,
[41:24 - 41:24] atende bem.
[41:25 - 41:26] Mas a gente gosta
[41:26 - 41:27] de coisas diferentes, né?
[41:27 - 41:29] Então, acaba que
[41:29 - 41:30] a landing page externa
[41:30 - 41:32] roda melhor.
[41:33 - 41:34] Beleza aqui, pessoal?
[41:34 - 41:35] Essa questão aqui?
[41:36 - 41:37] Alguma dúvida aí
[41:37 - 41:38] em relação ao script?
[41:39 - 41:40] Ah, lembrando que
[41:40 - 41:41] o próprio tracking
[41:41 - 41:42] do Maltec
[41:42 - 41:43] já é incluso
[41:43 - 41:44] na landing page
[41:44 - 41:45] do Maltec.
[41:45 - 41:45] Então, você não precisa
[41:45 - 41:46] pôr o tracking
[41:46 - 41:46] do Maltec aqui.
[41:47 - 41:48] Ele já vai entrar
[41:48 - 41:49] no padrão, tá bom?
[41:50 - 41:50] A gente põe
[41:50 - 41:51] esse código aqui,
[41:51 - 41:52] esse código aqui
[41:52 - 41:53] do Maltec,
[41:53 - 41:54] eu só põe
[41:54 - 41:55] em landing pages
[41:55 - 41:56] externas, né?
[41:56 - 41:57] Dentro do próprio Maltec,
[41:57 - 41:58] aqui na landing page
[41:58 - 41:58] do Maltec,
[41:58 - 41:59] não precisa pôr
[41:59 - 42:00] esse código aqui.
[42:00 - 42:01] O Maltec já injeta.
[42:02 - 42:03] E aí, pessoal,
[42:03 - 42:03] a gente cai aqui
[42:03 - 42:04] nas configurações
[42:04 - 42:05] de rastreamento.
[42:06 - 42:07] O que é importante
[42:07 - 42:08] também da gente
[42:08 - 42:09] conversar sobre isso daqui.
[42:10 - 42:11] Como diz o custódio, né?
[42:11 - 42:12] Estamos aí
[42:12 - 42:13] sobre a vigência
[42:13 - 42:14] da LGPD,
[42:15 - 42:15] porém,
[42:15 - 42:17] estamos no Brasil, né?
[42:17 - 42:18] E no Brasil,
[42:18 - 42:19] se caiu na área
[42:19 - 42:20] onde não viu,
[42:20 - 42:21] não é pênalti.
[42:22 - 42:23] Então, assim...
[42:23 - 42:24] Pela GDPR,
[42:24 - 42:25] quem for muito
[42:25 - 42:26] puritano com a lei,
[42:27 - 42:28] lá fala assim,
[42:28 - 42:28] olha,
[42:29 - 42:30] você tem que pedir
[42:30 - 42:31] o consentimento
[42:31 - 42:31] das pessoas
[42:31 - 42:33] pra monitorar ela.
[42:35 - 42:35] Beleza?
[42:35 - 42:36] Tá aí, tudo bem.
[42:36 - 42:37] Todo mundo está
[42:37 - 42:37] no plugzinho
[42:37 - 42:38] no WordPress lá
[42:38 - 42:39] que dá uma mensagenzinha.
[42:40 - 42:40] Só que o que acontece?
[42:42 - 42:42] Quando você coloca
[42:42 - 42:43] o Maltec,
[42:43 - 42:43] o Maltec
[42:43 - 42:45] praticamente trabalha
[42:45 - 42:46] por IP e por CUC.
[42:47 - 42:47] Então, assim,
[42:48 - 42:49] você pode vir aqui
[42:49 - 42:51] e falar pro Maltec,
[42:51 - 42:52] Maltec,
[42:52 - 42:54] eu não quero
[42:54 - 42:55] identificar as pessoas
[42:55 - 42:56] por IP.
[42:56 - 42:57] Não quero.
[42:57 - 42:59] Eu não quero
[42:59 - 43:00] salvar o IP
[43:00 - 43:01] das pessoas.
[43:02 - 43:02] Beleza?
[43:03 - 43:04] Entenda que
[43:04 - 43:05] uma parte do tracking
[43:05 - 43:06] não vai funcionar.
[43:07 - 43:07] Porque você está
[43:07 - 43:09] desabilitando algo
[43:09 - 43:09] que ele precisa
[43:09 - 43:10] pra que funcione.
[43:11 - 43:12] Por que eu disse
[43:12 - 43:12] uma parte?
[43:13 - 43:14] Porque a segunda parte
[43:14 - 43:14] do tracking
[43:14 - 43:16] é o cookie.
[43:16 - 43:17] Então,
[43:17 - 43:18] o que o Maltec faz?
[43:18 - 43:19] Tem o cookie,
[43:19 - 43:20] ele usa o cookie.
[43:20 - 43:21] não tem o cookie,
[43:22 - 43:22] ele usa o IP.
[43:23 - 43:23] Entendeu?
[43:23 - 43:24] Então,
[43:24 - 43:24] ele vai usar
[43:24 - 43:25] essas duas maneiras
[43:25 - 43:26] de rastrear.
[43:27 - 43:27] Então,
[43:27 - 43:28] quando você desabilitar
[43:28 - 43:29] aqui o IP,
[43:30 - 43:31] entenda que você
[43:31 - 43:32] vai diminuir
[43:32 - 43:32] bem ali
[43:32 - 43:33] o seu tracking,
[43:33 - 43:34] o tracking
[43:34 - 43:35] mais apurado
[43:35 - 43:36] dos contatos.
[43:37 - 43:38] Agora,
[43:38 - 43:39] se você vier aqui
[43:39 - 43:40] e desabilitar
[43:40 - 43:41] a URL de rastreamento,
[43:42 - 43:43] que é o que ele fala aqui,
[43:43 - 43:44] o que o Maltec
[43:44 - 43:45] entende
[43:45 - 43:46] como uma URL
[43:46 - 43:47] de rastreamento.
[43:47 - 43:48] Se habilitada,
[43:48 - 43:50] identifique o visitante
[43:50 - 43:50] recorrente
[43:50 - 43:51] pelo URL
[43:51 - 43:52] de campanhas
[43:52 - 43:52] dos canais,
[43:53 - 43:53] especialmente
[43:53 - 43:54] dos e-mails,
[43:55 - 43:56] quando ainda
[43:56 - 43:56] não existir
[43:56 - 43:57] um cookie.
[43:58 - 43:58] Então,
[43:58 - 43:59] o que acontece,
[43:59 - 43:59] pessoal?
[44:01 - 44:02] Deixa eu dar
[44:02 - 44:03] um exemplo clássico.
[44:03 - 44:04] A pessoa
[44:04 - 44:05] preencheu
[44:05 - 44:05] um formulário
[44:05 - 44:06] lá no Hotmart,
[44:07 - 44:08] comprou o seu curso,
[44:08 - 44:08] você veio,
[44:09 - 44:10] colocou o cara
[44:10 - 44:10] no Maltec
[44:10 - 44:11] e mandou
[44:11 - 44:11] um e-mail
[44:11 - 44:12] para ele.
[44:13 - 44:13] Certo?
[44:13 - 44:13] Então,
[44:13 - 44:13] assim,
[44:13 - 44:14] veio do Hotmart
[44:14 - 44:15] e mandou
[44:15 - 44:15] um e-mail
[44:15 - 44:15] para ele.
[44:16 - 44:16] Na hora que ele
[44:16 - 44:17] lê esse e-mail
[44:17 - 44:19] ou na hora
[44:19 - 44:20] que ele clicar
[44:20 - 44:21] numa URL,
[44:22 - 44:22] clicar
[44:22 - 44:23] em algum link
[44:23 - 44:23] desse e-mail,
[44:24 - 44:24] o Maltec
[44:24 - 44:25] vai fazer
[44:25 - 44:25] um cookie.
[44:26 - 44:27] Se ele lê
[44:27 - 44:28] o e-mail,
[44:28 - 44:28] o Maltec
[44:28 - 44:29] vai marcar
[44:29 - 44:29] o leitor,
[44:29 - 44:30] mas se ele clicar,
[44:30 - 44:31] o Maltec
[44:31 - 44:31] vai fazer
[44:31 - 44:32] um cookie
[44:32 - 44:33] na máquina dele
[44:33 - 44:34] e é esse cookie
[44:34 - 44:35] que vai dizer
[44:35 - 44:36] depois que é ele
[44:36 - 44:37] que está navegando
[44:37 - 44:37] no seu site
[44:37 - 44:38] ou no seu sistema.
[44:39 - 44:39] Entendeu?
[44:40 - 44:40] Então,
[44:40 - 44:41] se você vier aqui
[44:41 - 44:41] e desabilitar
[44:41 - 44:42] isso daqui,
[44:42 - 44:43] você vai perder
[44:43 - 44:44] até esse tracamento.
[44:45 - 44:45] Quando a pessoa
[44:45 - 44:46] clicar no link
[44:46 - 44:47] e vier para o seu site,
[44:48 - 44:48] o Maltec
[44:48 - 44:49] já cria o cookie
[44:49 - 44:50] dela automaticamente
[44:50 - 44:51] para você.
[44:51 - 44:52] Aí o que acontece?
[44:52 - 44:53] A única maneira
[44:53 - 44:54] que você vai ter
[44:54 - 44:54] de trackear
[44:54 - 44:55] um contato
[44:55 - 44:56] caso você desabilite
[44:56 - 44:58] essas duas opções
[44:58 - 44:58] aqui,
[44:58 - 45:00] é a pessoa
[45:00 - 45:00] preencher
[45:00 - 45:01] no formulário
[45:01 - 45:02] e criar o cookie
[45:02 - 45:02] na hora.
[45:03 - 45:03] Porque senão
[45:03 - 45:05] a outra maneira
[45:05 - 45:05] de criar o cookie
[45:05 - 45:06] dela
[45:06 - 45:07] vai ser pelo formulário.
[45:08 - 45:09] então você vai
[45:09 - 45:10] restringir muito
[45:10 - 45:10] o tracking.
[45:11 - 45:11] Porém,
[45:11 - 45:12] você fica mais
[45:12 - 45:13] dentro da lei
[45:13 - 45:14] de dados.
[45:14 - 45:15] Você não está
[45:15 - 45:16] identificando as pessoas.
[45:17 - 45:18] Mas para o Maltec
[45:18 - 45:19] operar normalmente
[45:19 - 45:20] e quem quer
[45:20 - 45:21] dar um olé
[45:21 - 45:22] na LGPD,
[45:23 - 45:24] marca os dois
[45:24 - 45:24] aqui
[45:24 - 45:25] que você vai
[45:25 - 45:26] apurar muito
[45:26 - 45:27] mais o seu tracking.
[45:28 - 45:28] Tá, gente?
[45:28 - 45:28] Então, assim,
[45:29 - 45:30] uma outra opção
[45:30 - 45:30] que o Maltec
[45:30 - 45:31] dá para vocês
[45:31 - 45:32] para quem quer
[45:32 - 45:32] usar o IP
[45:32 - 45:33] aqui,
[45:33 - 45:34] quem marca como sim
[45:34 - 45:35] é esse cara
[45:35 - 45:35] aqui,
[45:35 - 45:36] anonimizar o IP.
[45:38 - 45:38] Então,
[45:38 - 45:39] o que ele vai fazer?
[45:39 - 45:40] Ele vai usar o IP,
[45:41 - 45:41] porém,
[45:42 - 45:42] ele vai salvar
[45:42 - 45:44] o IP pela metade.
[45:45 - 45:45] Então,
[45:45 - 45:46] ele deixa o IP
[45:46 - 45:46] anônimo,
[45:46 - 45:47] vamos dizer assim.
[45:48 - 45:48] Então, assim,
[45:48 - 45:49] ah, Luiz,
[45:49 - 45:50] eu vou conseguir
[45:50 - 45:53] monitorar a pessoa
[45:53 - 45:53] pelo IP?
[45:53 - 45:53] Vai.
[45:54 - 45:54] Porém,
[45:54 - 45:55] ele vai só usar
[45:55 - 45:55] esse dado
[45:55 - 45:56] para processar,
[45:56 - 45:57] vai fazer lá
[45:57 - 45:58] uma geolocalização,
[45:59 - 45:59] vai ver
[45:59 - 46:00] quem que é
[46:00 - 46:01] o dispositivo,
[46:01 - 46:01] ah, esse cara
[46:01 - 46:02] está navegando aqui,
[46:02 - 46:03] é o custódio.
[46:03 - 46:04] Aí,
[46:04 - 46:05] ele vai descartar
[46:05 - 46:06] essa informação do IP.
[46:06 - 46:07] Ele não vai salvar
[46:07 - 46:08] nada do IP
[46:08 - 46:08] para vocês.
[46:09 - 46:09] Então,
[46:10 - 46:11] quem quer usar o IP
[46:11 - 46:12] e quer saber o IP,
[46:13 - 46:13] tem que marcar
[46:13 - 46:14] não aqui.
[46:14 - 46:15] Quem quer usar o IP
[46:15 - 46:17] mas não quer salvar o IP,
[46:18 - 46:19] marca sim aqui,
[46:19 - 46:19] anonimizar.
[46:20 - 46:20] Ele até esconde
[46:20 - 46:21] o outro ali,
[46:21 - 46:21] né?
[46:22 - 46:23] E o Maltec 4
[46:23 - 46:25] inseriu mais uma opção
[46:25 - 46:25] que é essa aqui,
[46:26 - 46:28] imagina que você
[46:28 - 46:29] tem um site
[46:29 - 46:31] e o seu site
[46:31 - 46:32] está dando erro
[46:32 - 46:33] 404.
[46:33 - 46:34] É um problema,
[46:34 - 46:35] não é para acontecer isso,
[46:35 - 46:36] mas caso esteja acontecendo,
[46:37 - 46:37] o Maltec
[46:37 - 46:38] não vai registrar
[46:38 - 46:39] esses 404
[46:39 - 46:40] para quem é anônimo.
[46:41 - 46:41] Então,
[46:41 - 46:42] com certeza,
[46:42 - 46:43] isso aqui foi alguém
[46:43 - 46:43] da comunidade
[46:43 - 46:45] que teve um problemão
[46:45 - 46:45] disso aqui,
[46:46 - 46:46] foi lá,
[46:46 - 46:47] desenvolveu
[46:47 - 46:48] e o Maltec aceitou,
[46:48 - 46:49] que é um caso
[46:49 - 46:49] muito, muito,
[46:49 - 46:50] muito específico.
[46:51 - 46:52] você não querer
[46:52 - 46:53] registrar 404
[46:53 - 46:53] para anônimos,
[46:54 - 46:55] mas tem a opção
[46:55 - 46:56] aqui, né?
[46:56 - 46:57] O Maltec
[46:57 - 46:57] está tendo
[46:57 - 46:58] essa abertura mesmo,
[46:58 - 46:58] ele está cada vez
[46:58 - 47:00] mais permitindo
[47:00 - 47:01] que a comunidade
[47:01 - 47:02] ajude ali, né?
[47:03 - 47:03] Então,
[47:03 - 47:04] é uma coisa
[47:04 - 47:04] muito específica,
[47:04 - 47:05] com certeza
[47:05 - 47:06] foi um caso desse,
[47:06 - 47:07] mas é legal
[47:07 - 47:07] ter uma opção
[47:07 - 47:08] dessas também.
[47:09 - 47:09] Alguém tem
[47:09 - 47:10] alguma dúvida
[47:10 - 47:11] em relação
[47:11 - 47:11] aqui ao tracking
[47:11 - 47:13] do Maltec?
[47:16 - 47:17] até o momento não.
[47:18 - 47:19] Luiz,
[47:19 - 47:20] mas nesse caso
[47:20 - 47:21] de identificar
[47:21 - 47:24] o visitante
[47:24 - 47:25] pelo IP,
[47:26 - 47:28] quando esse visitante
[47:28 - 47:31] tem um IP dinâmico,
[47:32 - 47:33] como é que fica
[47:33 - 47:34] essa história?
[47:35 - 47:35] Então,
[47:35 - 47:35] é assim,
[47:36 - 47:37] ele vai sempre
[47:37 - 47:38] preferir o cookie,
[47:39 - 47:39] entendeu?
[47:40 - 47:40] Então,
[47:41 - 47:42] se ele tiver o cookie,
[47:42 - 47:44] ele vai usar o cookie,
[47:44 - 47:45] ele só vai usar o IP
[47:45 - 47:47] se ele não tiver o cookie.
[47:47 - 47:48] Entendeu?
[47:48 - 47:49] Agora,
[47:49 - 47:50] se o cara,
[47:50 - 47:51] vamos supor,
[47:51 - 47:52] o cara tem o IP dinâmico,
[47:53 - 47:54] esse cara vai ser
[47:54 - 47:55] dificilmente rastreável
[47:55 - 47:56] mesmo pelo Maltecense
[47:56 - 47:57] e pelo cookie.
[47:58 - 47:58] Porque o cookie,
[47:59 - 47:59] mudando o IP ou não,
[48:00 - 48:00] o cookie mantém,
[48:01 - 48:01] né?
[48:01 - 48:02] Agora,
[48:02 - 48:03] se o cara não tem o cookie
[48:03 - 48:04] e usa esses IPs,
[48:04 - 48:05] que nem eu brinquei
[48:05 - 48:05] com vocês,
[48:05 - 48:06] Anta,
[48:06 - 48:06] Tionda, né?
[48:06 - 48:07] Que está em São Paulo,
[48:08 - 48:08] está em um túnel,
[48:08 - 48:09] está com o IP,
[48:09 - 48:09] saiu do túnel,
[48:10 - 48:10] está com outro IP, né?
[48:11 - 48:11] Aí,
[48:11 - 48:12] esse cara vai,
[48:12 - 48:13] você vai perdendo
[48:13 - 48:14] esse rastreamento dele.
[48:15 - 48:15] Entendeu?
[48:15 - 48:16] Porque cada hora
[48:16 - 48:17] vai criar um dispositivo
[48:17 - 48:17] novo ali, né?
[48:18 - 48:18] Entendeu?
[48:20 - 48:21] Uma outra situação,
[48:21 - 48:21] custódia,
[48:22 - 48:23] nesse caso aqui do IP,
[48:23 - 48:24] é quem usa um proxy.
[48:25 - 48:25] Não é proxy, né?
[48:26 - 48:26] É proxy mesmo.
[48:26 - 48:27] Sabe dentro de empresa
[48:27 - 48:29] que todas as conexões
[48:29 - 48:31] passam por um filtro,
[48:31 - 48:32] um sistema de filtro
[48:32 - 48:33] e daí saem.
[48:33 - 48:34] Acaba que todo mundo
[48:34 - 48:35] sai com o mesmo IP.
[48:36 - 48:36] Entendeu?
[48:36 - 48:37] Então,
[48:37 - 48:38] dentro de empresa,
[48:39 - 48:39] acaba que também
[48:39 - 48:41] não é tão eficaz assim,
[48:42 - 48:42] né?
[48:42 - 48:43] O rastreamento por IP.
[48:44 - 48:44] Entendeu?
[48:44 - 48:45] Acaba que vai ser
[48:45 - 48:46] sempre o cookie.
[48:46 - 48:47] Por isso tem essa opção aqui,
[48:47 - 48:47] ó,
[48:47 - 48:48] essa opção de identificar
[48:48 - 48:49] o cara pelo cookie.
[48:50 - 48:51] Porque qual que é o truque,
[48:51 - 48:51] pessoal,
[48:52 - 48:53] aqui do tracking do Maltic?
[48:54 - 48:54] É você estar sempre
[48:54 - 48:55] mandando para o cara
[48:55 - 48:56] alguma comunicação
[48:56 - 48:58] com o objetivo
[48:58 - 48:59] de você dar um
[48:59 - 49:00] refresh no cookie.
[49:01 - 49:02] Então,
[49:02 - 49:03] eu mandei um e-mail.
[49:03 - 49:03] Então,
[49:03 - 49:03] assim,
[49:03 - 49:05] aquela velha história, né?
[49:06 - 49:06] Ah,
[49:06 - 49:07] manda um e-mail por semana,
[49:08 - 49:09] manda uma newsletter,
[49:09 - 49:10] manda um vídeo,
[49:10 - 49:11] grava,
[49:11 - 49:12] pega a coisa antiga
[49:12 - 49:12] que você tem
[49:12 - 49:14] e sempre mantenha
[49:14 - 49:14] a comunicação.
[49:15 - 49:16] Por que que a gente fala isso?
[49:16 - 49:17] Para que o cara clique
[49:17 - 49:18] e você vá lá,
[49:18 - 49:19] tem o que o Sérgio falou, né?
[49:19 - 49:20] Eu troquei de máquina,
[49:20 - 49:20] vamos supor.
[49:20 - 49:21] De ontem para hoje
[49:21 - 49:23] eu estou com um notebook novo,
[49:23 - 49:23] por exemplo.
[49:23 - 49:25] Chegou aqui um notebook novo.
[49:25 - 49:25] Quem der, hein?
[49:26 - 49:26] Quem quiser mandar,
[49:27 - 49:27] pode mandar, tá?
[49:29 - 49:29] Cliquei lá
[49:29 - 49:30] e chegou um notebook novo.
[49:31 - 49:31] É essa a chance
[49:31 - 49:32] que eu tenho
[49:32 - 49:33] de começar a rastrear
[49:33 - 49:34] aquele notebook também.
[49:34 - 49:34] Então,
[49:34 - 49:36] colocou o cookie lá.
[49:36 - 49:37] Entendeu o custódio?
[49:37 - 49:38] Assim,
[49:38 - 49:39] é muito melhor
[49:39 - 49:40] do que a do IP, né?
[49:40 - 49:41] O IP vai ter ali
[49:41 - 49:42] alguns casos
[49:42 - 49:43] que ele vai te salvar,
[49:43 - 49:44] mas que você falou,
[49:44 - 49:45] IP dinâmico
[49:45 - 49:46] não vai salvar,
[49:46 - 49:47] quem navega dentro
[49:47 - 49:47] de uma empresa
[49:47 - 49:48] com proxy
[49:48 - 49:50] não vai funcionar, né?
[49:50 - 49:50] Putz, celular,
[49:51 - 49:51] então o celular
[49:51 - 49:53] troca toda hora de IP, né?
[49:53 - 49:54] E também não vai funcionar.
[49:55 - 49:56] Quem usa VPN, né?
[49:56 - 49:56] Também acho que
[49:56 - 49:58] também não vai ajudar muito,
[49:58 - 49:58] entendeu?
[49:59 - 50:00] É sempre focar
[50:00 - 50:01] mais no cookie, né?
[50:02 - 50:02] E se você
[50:02 - 50:04] deixar marcada
[50:04 - 50:04] essa opção aqui
[50:04 - 50:05] de identificar o cara
[50:05 - 50:06] pela URL,
[50:07 - 50:07] é uma maneira
[50:07 - 50:08] que você tende
[50:08 - 50:09] ao longo dos seus e-mails,
[50:09 - 50:10] das suas mensagens aí,
[50:10 - 50:11] você tá reforçando
[50:11 - 50:12] ali aquele cookie, né?
[50:12 - 50:13] Você vai tentar
[50:13 - 50:14] rastrear o cara
[50:14 - 50:16] em todos os dispositivos dele, né?
[50:16 - 50:18] É um truque
[50:18 - 50:18] que você usa
[50:18 - 50:20] pra poder
[50:20 - 50:21] deixar o cookie
[50:21 - 50:22] sempre recente.
[50:24 - 50:24] Ô, Luiz.
[50:24 - 50:25] Oi.
[50:25 - 50:26] E esse script,
[50:26 - 50:27] por exemplo,
[50:27 - 50:27] eu vou colocar ele
[50:27 - 50:28] no final da página
[50:28 - 50:30] da landing page.
[50:30 - 50:31] Isso.
[50:31 - 50:32] Né?
[50:32 - 50:33] E as páginas
[50:33 - 50:34] do site em si?
[50:36 - 50:37] Fica a seu critério.
[50:37 - 50:39] Fica a seu critério.
[50:39 - 50:39] Porque, assim,
[50:40 - 50:41] o que a gente fala,
[50:41 - 50:41] Rosa, assim, ó?
[50:42 - 50:43] Só rastreia
[50:43 - 50:44] o que você
[50:44 - 50:45] precisar rastrear.
[50:45 - 50:46] Então, vou dar
[50:46 - 50:47] um exemplo pra você.
[50:48 - 50:48] O meu site
[50:48 - 50:49] da PowerTik hoje,
[50:50 - 50:51] ele tá
[50:51 - 50:52] pra rastrear tudo.
[50:52 - 50:53] Né?
[50:53 - 50:54] Qualquer item
[50:54 - 50:54] da página.
[50:55 - 50:56] Mas, assim,
[50:57 - 50:57] já teve época
[50:57 - 50:59] que eu rastreava
[50:59 - 51:00] a página de vendas,
[51:00 - 51:02] a página de contato.
[51:02 - 51:03] A gente teve uma época
[51:03 - 51:04] que eu tinha uma agenda
[51:04 - 51:05] no site,
[51:05 - 51:05] eu também rastreava
[51:05 - 51:06] aquela página da agenda
[51:06 - 51:08] e o blog.
[51:08 - 51:08] Então, assim,
[51:08 - 51:10] não era todo o site.
[51:10 - 51:11] Eu ia só em partes
[51:11 - 51:12] específicas, entendeu?
[51:13 - 51:14] Então, assim,
[51:14 - 51:15] fica a seu critério.
[51:15 - 51:15] Vai lá, Luiz,
[51:15 - 51:16] o meu site,
[51:16 - 51:17] eu quero rastrear home,
[51:18 - 51:18] eu quero rastrear
[51:18 - 51:19] uma landing page.
[51:19 - 51:20] Você pode poupar
[51:20 - 51:21] pra rastrear tudo,
[51:21 - 51:21] você pode poupar
[51:21 - 51:22] pra rastrear só algumas partes.
[51:23 - 51:24] É totalmente
[51:24 - 51:24] decoro do seu critério.
[51:25 - 51:26] O problema
[51:26 - 51:27] de você rastrear tudo
[51:27 - 51:28] é que, às vezes,
[51:28 - 51:29] você vai estar injetando
[51:29 - 51:30] o conteúdo no mount,
[51:30 - 51:32] que se for um site
[51:32 - 51:33] com muito tráfego,
[51:33 - 51:35] vai salvar muita coisa lá
[51:35 - 51:36] que talvez você nunca
[51:36 - 51:36] vai usar
[51:36 - 51:38] e tá ocupando espaço.
[51:39 - 51:39] Entendeu?
[51:39 - 51:40] Então, assim,
[51:40 - 51:43] a dica é assim,
[51:43 - 51:44] rastreia o que seja
[51:44 - 51:44] mais importante.
[51:45 - 51:46] A gente vai ter aula
[51:46 - 51:47] aqui do Tag Manager
[51:47 - 51:48] e eu vou mostrar
[51:48 - 51:49] como é que eu faço
[51:49 - 51:49] pra rastrear
[51:49 - 51:51] páginas específicas
[51:51 - 51:52] pelo Tag Manager,
[51:52 - 51:53] que é uma maneira
[51:53 - 51:54] mais inteligente
[51:54 - 51:55] de você inserir
[51:55 - 51:55] esses scripts aí.
[51:56 - 51:58] mas fica a seu critério, né?
[51:58 - 52:00] Eu aconselho você
[52:00 - 52:01] a rastrear o que você precisa.
[52:02 - 52:03] Ah, Luiz, eu vou pôr na...
[52:03 - 52:04] Ah, mas tem no blog, né?
[52:04 - 52:06] Que a pessoa tomou contato
[52:06 - 52:10] com você, com o seu produto,
[52:10 - 52:10] não sei.
[52:10 - 52:11] Uma página de contato.
[52:11 - 52:12] Às vezes, a pessoa
[52:12 - 52:14] acessou contato,
[52:15 - 52:17] uma página sobre a empresa.
[52:18 - 52:19] Tem, assim,
[52:19 - 52:20] cada caso é um caso, né?
[52:20 - 52:23] Assim, eu já tive um cliente
[52:23 - 52:24] que bem no começo
[52:24 - 52:26] ele ficou um tempo
[52:26 - 52:26] com a gente
[52:26 - 52:28] que era um fotógrafo
[52:28 - 52:30] e ele mandava e-mail
[52:30 - 52:30] e rastreava
[52:30 - 52:32] quem abria a página
[52:32 - 52:32] do mapa
[52:32 - 52:33] da onde era
[52:33 - 52:36] a empresa dele.
[52:36 - 52:37] E ele rastreava aquilo.
[52:37 - 52:39] Quem acessava aquilo ali
[52:39 - 52:40] mandava pra ele
[52:40 - 52:41] no HubSpot.
[52:41 - 52:42] Criava no HubSpot
[52:42 - 52:43] uma tarefinha
[52:43 - 52:44] pra poder alguém lá
[52:44 - 52:45] conversar com a pessoa.
[52:45 - 52:46] Ô, Luiz, tudo bom, Luiz?
[52:46 - 52:47] Oi, eu sou aqui do fulano.
[52:48 - 52:49] Se você tiver alguma dúvida
[52:49 - 52:50] de como que você chega aqui
[52:50 - 52:52] ouça onde fica a empresa,
[52:53 - 52:53] era uma maneira
[52:53 - 52:54] que ele tinha de saber
[52:54 - 52:55] quem se interessou
[52:55 - 52:56] em ver onde que é.
[52:56 - 52:58] E ele pegava esse evento,
[52:58 - 52:58] vamos dizer assim,
[52:58 - 53:00] ele pegava esse momento
[53:00 - 53:02] de eu olhar no mapa
[53:02 - 53:02] e ver onde que é
[53:02 - 53:03] e alguém já vinha
[53:03 - 53:04] e já falava comigo, entendeu?
[53:05 - 53:06] Então, assim,
[53:06 - 53:07] ele basicamente
[53:07 - 53:08] rastreava só aquilo.
[53:10 - 53:11] Tá me vigiando?
[53:12 - 53:13] Literalmente, Rosa.
[53:13 - 53:14] Assim, é o que a gente fala, né?
[53:14 - 53:16] Assim, a ideia, Rosa,
[53:16 - 53:17] é a gente tentar
[53:17 - 53:18] ser mais discreto.
[53:19 - 53:19] Entendeu?
[53:19 - 53:19] É, né?
[53:20 - 53:20] Eu acho também.
[53:21 - 53:21] Agora, assim,
[53:21 - 53:22] mas, assim,
[53:22 - 53:24] a ideia é vigiar mesmo.
[53:24 - 53:25] É que tem gente
[53:25 - 53:27] que dá muito na cara ali, né?
[53:27 - 53:28] Assim, demora um minuto.
[53:28 - 53:31] Assim, eu abri agora o mapa.
[53:31 - 53:32] Demora um minuto
[53:32 - 53:33] o WhatsApp.
[53:33 - 53:34] Tô aqui.
[53:34 - 53:35] Ô, Luiz, tudo bom?
[53:35 - 53:36] Tá com dúvida
[53:36 - 53:37] de onde que fica a empresa?
[53:37 - 53:37] Você fala,
[53:37 - 53:38] pô, como assim?
[53:40 - 53:44] A ideia é a gente
[53:44 - 53:46] ser mais discreto ali,
[53:46 - 53:46] entendeu?
[53:46 - 53:47] Vamos supor só,
[53:47 - 53:48] cria uma tarefa
[53:48 - 53:50] pra daqui a um dia,
[53:51 - 53:52] uma hora, não sei,
[53:52 - 53:52] mas tentar evitar
[53:52 - 53:54] ser muito tempo real
[53:54 - 53:55] com as coisas, né?
[53:56 - 53:57] Porque você percebe,
[53:57 - 53:58] é igual o WhatsApp, Rosa.
[53:59 - 54:00] O WhatsApp,
[54:00 - 54:01] o pessoal põe um timerzinho,
[54:01 - 54:02] eu aprendi isso com o Vinícius.
[54:03 - 54:04] Eles põem um timerzinho
[54:04 - 54:05] da mensagem pra outra,
[54:06 - 54:07] que é pro cara achar
[54:07 - 54:09] que tem alguém escrevendo mesmo.
[54:09 - 54:10] porque eu falo, Luiz,
[54:10 - 54:11] ninguém escreve
[54:11 - 54:13] dez palavras em um segundo
[54:13 - 54:14] e manda tudo seguido.
[54:16 - 54:16] Então ele fala assim,
[54:16 - 54:17] ó, você manda uma frase,
[54:18 - 54:19] você espera três segundos,
[54:19 - 54:20] manda outra,
[54:20 - 54:21] você vê o tamanho
[54:21 - 54:22] da frase que você escreveu,
[54:22 - 54:24] você espera seis segundos
[54:24 - 54:25] e manda outra,
[54:25 - 54:26] que é pra parecer
[54:26 - 54:27] que tem alguém
[54:27 - 54:28] realmente falando ali,
[54:28 - 54:29] entendeu?
[54:29 - 54:30] Não, quando você usa o WhatsApp, né?
[54:31 - 54:31] Mas assim,
[54:32 - 54:33] a ideia do tracking, Rosa,
[54:33 - 54:34] é isso daí,
[54:34 - 54:35] é você usar,
[54:35 - 54:37] monitorar uma página específica
[54:37 - 54:38] pra saber
[54:38 - 54:39] quem visitou
[54:39 - 54:40] aquilo
[54:40 - 54:41] e aí você pode
[54:41 - 54:42] casar, né?
[54:42 - 54:42] Então, imagina assim,
[54:42 - 54:43] Rosa,
[54:43 - 54:43] o cara visitou
[54:43 - 54:45] a sua página de contato
[54:45 - 54:46] e ele não é um cliente seu,
[54:46 - 54:47] você pode
[54:47 - 54:48] startar uma campanha
[54:48 - 54:48] pra ele.
[54:49 - 54:49] O cara visitou
[54:49 - 54:51] uma página de contato
[54:51 - 54:52] e ele é cliente seu,
[54:52 - 54:53] você pode startar
[54:53 - 54:53] uma outra campanha
[54:53 - 54:54] pra ele,
[54:54 - 54:54] entendeu?
[54:55 - 54:56] Então a ideia é,
[54:56 - 54:56] mas assim,
[54:57 - 54:58] o máximo possível,
[54:58 - 54:59] monitorar só
[54:59 - 55:00] o que precisa mesmo,
[55:01 - 55:01] tá?
[55:01 - 55:02] Pra evitar de salvar
[55:02 - 55:03] no banco do malte
[55:03 - 55:04] que coisa é necessária,
[55:05 - 55:05] entendeu?
[55:06 - 55:06] Entendi.
[55:07 - 55:08] E aí, pessoal,
[55:08 - 55:09] aqui nessa tela ainda
[55:09 - 55:11] tem mais esses dois gominhos
[55:11 - 55:11] aqui, ó,
[55:12 - 55:14] que são pouco utilizados, né?
[55:14 - 55:15] Porque você acaba usando
[55:15 - 55:16] outros métodos de fazer isso.
[55:16 - 55:18] É pro tracking do malte
[55:18 - 55:19] que injetar os pixels
[55:19 - 55:20] do Facebook,
[55:21 - 55:22] injetar o código
[55:22 - 55:23] Google Analytics, né?
[55:24 - 55:24] Acaba que a gente
[55:24 - 55:25] acaba fazendo isso
[55:25 - 55:26] pelo Tag Manager,
[55:26 - 55:26] acaba fazendo isso
[55:26 - 55:27] por algum outro plugin
[55:27 - 55:27] no WordPress.
[55:28 - 55:30] Então, por aqui ficou,
[55:30 - 55:30] assim,
[55:30 - 55:31] ele tem a opção
[55:31 - 55:32] por comodidade,
[55:33 - 55:33] mas a gente acaba
[55:33 - 55:34] utilizando mesmo
[55:34 - 55:35] outros lugares
[55:35 - 55:36] pra poder fazer isso, né?
[55:37 - 55:38] Eu sei que tem muita gente
[55:38 - 55:38] que usa
[55:38 - 55:40] e duplica, né?
[55:40 - 55:41] Coloca aqui o pixel
[55:41 - 55:43] e coloca no Tag Manager
[55:43 - 55:43] também o pixel.
[55:44 - 55:44] Não,
[55:44 - 55:45] ou você tira lá
[55:45 - 55:46] ou você tira aqui.
[55:46 - 55:47] Você só pode ter um, né?
[55:48 - 55:49] Então é bom
[55:49 - 55:50] entender isso daí, né?
[55:50 - 55:51] Ou se você já usa
[55:51 - 55:52] em algum outro lugar
[55:52 - 55:54] e com certeza usa
[55:54 - 55:55] em algum outro lugar
[55:55 - 55:56] pra inserir o Analytics
[55:56 - 55:56] seu,
[55:57 - 55:58] pra inserir lá
[55:58 - 55:59] o Facebook,
[55:59 - 56:00] não precisa colocar aqui, tá?
[56:01 - 56:01] Porque senão você vai
[56:01 - 56:03] duplicar a informação.
[56:06 - 56:07] Aí aqui tem a parte
[56:07 - 56:08] de relatório, né?
[56:08 - 56:09] Quando você configurar
[56:09 - 56:10] um relatório do Mautic,
[56:11 - 56:12] tem um botãozinho lá
[56:12 - 56:12] que fala assim,
[56:12 - 56:13] você quer mandar por e-mail?
[56:13 - 56:14] Você põe sim.
[56:15 - 56:16] Aí ele pergunta, né?
[56:16 - 56:16] Se você quer
[56:16 - 56:18] colocar aspas
[56:18 - 56:19] na exportação.
[56:19 - 56:20] Também nunca usei.
[56:20 - 56:21] Eu nem uso relatório
[56:21 - 56:22] por exportação do Mautic, né?
[56:23 - 56:23] Mas pra quem usa
[56:23 - 56:24] é interessante isso aqui.
[56:25 - 56:25] Ainda mais pra quem
[56:25 - 56:26] for importar informação
[56:26 - 56:27] em outro sistema.
[56:29 - 56:29] Na mensagem de texto,
[56:30 - 56:30] a gente vai ver
[56:30 - 56:30] mais pra frente
[56:30 - 56:31] que a gente vai
[56:31 - 56:32] instalar o plugin e tudo.
[56:32 - 56:32] Vai ter uma aula
[56:32 - 56:34] só sobre como que usa
[56:34 - 56:35] essa mensagem de texto.
[56:35 - 56:36] Daí vai habilitar
[56:36 - 56:37] uma opçãozinha
[56:37 - 56:37] que a gente vai ver
[56:37 - 56:38] como é que funciona.
[56:39 - 56:40] Isso aqui, pessoal,
[56:40 - 56:40] da autenticação,
[56:41 - 56:43] no ambiente corporativo,
[56:44 - 56:45] você vai ter um caso
[56:45 - 56:46] que você vai utilizar
[56:46 - 56:49] o SAMLSSO,
[56:49 - 56:50] é o Single Sign-On,
[56:51 - 56:52] que é uma situação
[56:52 - 56:52] que a empresa
[56:52 - 56:54] contrata um sistema
[56:54 - 56:55] e lá nesse sistema
[56:55 - 56:56] é o login.
[56:56 - 56:57] A partir de...
[56:57 - 56:58] Quando você loga
[56:58 - 56:59] nesse sistema,
[56:59 - 57:00] você automaticamente
[57:00 - 57:02] loga em diversos outros.
[57:02 - 57:03] Então, imagina
[57:03 - 57:03] que você vai logar
[57:03 - 57:05] num domínio da empresa
[57:05 - 57:06] que você está trabalhando.
[57:06 - 57:07] A hora que você vier
[57:07 - 57:08] para o Mautic,
[57:08 - 57:09] você já vai entrar
[57:09 - 57:09] logado no Mautic.
[57:10 - 57:11] Ele já, pum,
[57:11 - 57:12] já te põe lá dentro.
[57:12 - 57:13] A hora que você for
[57:13 - 57:14] acessar o HubSpot,
[57:14 - 57:15] já cai logado
[57:15 - 57:16] no HubSpot.
[57:16 - 57:17] Então, assim,
[57:17 - 57:18] é um uso
[57:18 - 57:19] muito avançado, né?
[57:20 - 57:20] Esses sistemas
[57:20 - 57:21] são caros,
[57:21 - 57:21] a grande maioria
[57:21 - 57:22] deles são caros
[57:22 - 57:23] para você poder utilizar,
[57:24 - 57:24] mas o Mautic
[57:24 - 57:25] tem suporte.
[57:25 - 57:26] Então, quem precisar aqui,
[57:27 - 57:28] o Mautic é suporte.
[57:28 - 57:29] Eu nunca configurei
[57:29 - 57:30] na minha vida.
[57:30 - 57:32] Apesar de eu ser fã
[57:32 - 57:32] de sistemas
[57:32 - 57:34] desse tipo aqui, né?
[57:35 - 57:35] Mas, assim,
[57:35 - 57:37] é legal o Mautic ter, né?
[57:38 - 57:39] Aqui, pessoal,
[57:39 - 57:40] nas configurações
[57:40 - 57:40] de Webhook,
[57:40 - 57:42] também é interessante
[57:42 - 57:43] isso daqui.
[57:44 - 57:45] Quando você for criar
[57:45 - 57:46] lá o Webhook
[57:46 - 57:46] de campanha,
[57:47 - 57:48] os Webhooks
[57:48 - 57:49] de campanha,
[57:49 - 57:50] eles saem
[57:50 - 57:50] na hora.
[57:51 - 57:52] a própria campanha
[57:52 - 57:54] envia esse Webhook
[57:54 - 57:54] para você.
[57:55 - 57:56] Não é essa fila aqui.
[57:57 - 57:58] Essa fila aqui
[57:58 - 57:58] é para aqueles
[57:58 - 57:59] Webhooks
[57:59 - 58:00] que a gente viu ontem,
[58:00 - 58:00] que são Webhooks
[58:00 - 58:01] globais do Mautic.
[58:02 - 58:02] Lembra que qualquer vez
[58:02 - 58:04] que entrou um novo contato,
[58:04 - 58:05] ele chama.
[58:05 - 58:06] Alguém abrir um e-mail,
[58:06 - 58:07] ele chama.
[58:08 - 58:08] Naqueles Webhooks
[58:08 - 58:09] globais lá,
[58:10 - 58:11] vai acontecer
[58:11 - 58:12] uma situação
[58:12 - 58:12] de você ter
[58:12 - 58:14] muito Webhook
[58:14 - 58:15] rodando ali.
[58:16 - 58:16] E aí,
[58:16 - 58:17] o Mautic pergunta
[58:17 - 58:18] como que você quer
[58:18 - 58:21] processar isso daí.
[58:22 - 58:23] Se você marcar aqui,
[58:23 - 58:25] processar eventos
[58:25 - 58:25] imediatamente,
[58:26 - 58:27] o seu Mautic
[58:27 - 58:29] vai ficar extremamente lento.
[58:29 - 58:29] Pelo seguinte,
[58:30 - 58:31] a pessoa preencheu
[58:31 - 58:32] um formulário.
[58:33 - 58:34] Ela se identificou.
[58:35 - 58:35] Então,
[58:35 - 58:36] o Mautic
[58:36 - 58:37] vai salvar esse cara
[58:37 - 58:39] e aí ele vai acionar
[58:39 - 58:39] o Webhook.
[58:40 - 58:41] Enquanto esse Webhook
[58:41 - 58:41] não terminar,
[58:42 - 58:43] o Mautic
[58:43 - 58:44] não redireciona o cara.
[58:45 - 58:45] Então,
[58:45 - 58:46] geralmente,
[58:46 - 58:47] a gente não usa
[58:47 - 58:48] essa opção
[58:48 - 58:49] aqui de processar
[58:49 - 58:50] eventos imediatamente.
[58:50 - 58:51] A gente vai usar
[58:51 - 58:51] sempre a opção
[58:51 - 58:54] de enviar
[58:54 - 58:55] lá pela Chrome.
[58:55 - 58:55] Entendeu?
[58:56 - 58:56] E aí,
[58:57 - 58:57] você tem a maneira
[58:57 - 58:59] de como que você
[58:59 - 59:00] vai configurar
[59:00 - 59:01] quem que você
[59:01 - 59:02] vai mandar primeiro.
[59:02 - 59:03] É uma fila.
[59:04 - 59:04] Quem que vai
[59:04 - 59:05] sair primeiro
[59:05 - 59:06] da fila?
[59:06 - 59:06] O cara que chegou
[59:06 - 59:07] primeiro
[59:07 - 59:07] ou o cara que chegou
[59:07 - 59:08] por último?
[59:09 - 59:09] Então,
[59:09 - 59:11] se for no cronológico,
[59:12 - 59:13] o primeiro que chegou
[59:13 - 59:14] ele é o primeiro
[59:14 - 59:14] a sair.
[59:15 - 59:15] Então,
[59:15 - 59:16] o primeirinho
[59:16 - 59:16] da fila ali
[59:16 - 59:17] é o primeiro
[59:17 - 59:17] a ser atendido.
[59:18 - 59:19] se você coloca
[59:19 - 59:20] na ordem reversa,
[59:20 - 59:22] o primeiro ali
[59:22 - 59:22] é o trouxa.
[59:22 - 59:23] Ele vai ficar ali.
[59:24 - 59:24] Chegou três pessoas
[59:24 - 59:25] depois dele
[59:25 - 59:26] e essas três
[59:26 - 59:26] serão atendidas.
[59:26 - 59:27] Ele continua ali.
[59:27 - 59:28] Então,
[59:28 - 59:29] ele vai ser o último
[59:29 - 59:29] a ser atendido.
[59:30 - 59:30] Então,
[59:31 - 59:31] você vai ter
[59:31 - 59:32] essas duas maneiras.
[59:32 - 59:33] O padrão
[59:33 - 59:34] do Mautic
[59:34 - 59:34] é o que geralmente
[59:34 - 59:35] a gente deixa mesmo.
[59:35 - 59:36] A gente geralmente
[59:36 - 59:36] não mexe nisso aqui,
[59:37 - 59:38] que é o processamento
[59:38 - 59:39] por Chrome
[59:39 - 59:41] e o modo cronológico.
[59:41 - 59:41] Então,
[59:41 - 59:42] as Chrons
[59:42 - 59:43] vão sendo enviadas
[59:43 - 59:44] na maneira
[59:44 - 59:44] que elas chegam
[59:44 - 59:45] no Mautic.
[59:45 - 59:46] e você vai fazer
[59:46 - 59:47] sempre o processamento
[59:47 - 59:49] por segundo plano.
[59:49 - 59:50] Eu nunca vi
[59:50 - 59:51] alguém usar isso daqui
[59:51 - 59:52] porque traz muito problema
[59:52 - 59:54] você processar
[59:54 - 59:55] de imediato.
[59:56 - 59:56] Porque a gente
[59:56 - 59:57] está falando
[59:57 - 59:58] de muito processamento.
[59:58 - 59:58] Imagina
[59:58 - 01:00:00] se você configurar
[01:00:00 - 01:00:00] por exemplo
[01:00:00 - 01:00:01] a abertura de e-mail.
[01:00:02 - 01:00:03] Você mandou
[01:00:03 - 01:00:03] 10 mil e-mail
[01:00:03 - 01:00:05] e teve 2 mil aberturas.
[01:00:05 - 01:00:06] Tem que rodar
[01:00:06 - 01:00:07] em tempo real
[01:00:07 - 01:00:07] ali
[01:00:07 - 01:00:08] as 2 mil aberturas.
[01:00:09 - 01:00:09] Não dá.
[01:00:09 - 01:00:09] Não vai
[01:00:09 - 01:00:11] afogar tudo.
[01:00:11 - 01:00:12] Então,
[01:00:12 - 01:00:12] você sempre
[01:00:12 - 01:00:13] processa por fila.
[01:00:14 - 01:00:14] Então,
[01:00:14 - 01:00:15] o padrão do Mautic
[01:00:15 - 01:00:17] já é o padrão aceitável.
[01:00:17 - 01:00:18] Você só vai mexer
[01:00:18 - 01:00:18] mesmo aqui
[01:00:18 - 01:00:19] num caso muito extremo.
[01:00:20 - 01:00:20] Beleza?
[01:00:21 - 01:00:21] Pegaram essa parte
[01:00:21 - 01:00:22] do Webhook também?
[01:00:24 - 01:00:24] Quem for utilizar
[01:00:24 - 01:00:25] o Webhook
[01:00:25 - 01:00:26] aqueles globais
[01:00:26 - 01:00:27] é importante
[01:00:27 - 01:00:27] saber disso daqui.
[01:00:27 - 01:00:29] o padrão do Mautic
[01:00:29 - 01:00:29] já está ok.
[01:00:30 - 01:00:31] Já vem assim já.
[01:00:32 - 01:00:33] Mas tentar evitar
[01:00:33 - 01:00:33] de mexer aqui.
[01:00:34 - 01:00:35] Tem a opção ali
[01:00:35 - 01:00:35] mas a gente vai tentar
[01:00:35 - 01:00:36] mexer ali.
[01:00:37 - 01:00:37] Pessoal,
[01:00:37 - 01:00:38] alguém tem alguma dúvida
[01:00:38 - 01:00:38] aqui dessa aula?
[01:00:39 - 01:00:40] Todas as dúvidas
[01:00:40 - 01:00:41] ou nenhuma?
[01:00:41 - 01:00:42] Ou só um pouquinho?
[01:00:45 - 01:00:46] A gente pode
[01:00:46 - 01:00:48] dar nossa pausa
[01:00:48 - 01:00:49] para começar ali
[01:00:49 - 01:00:50] a próxima aula?
[01:00:53 - 01:00:53] Tudo certinho?
[01:00:53 - 01:00:54] Arroz, tudo certinho?
[01:00:55 - 01:00:56] Sim, tudo certinho.
[01:00:57 - 01:00:58] Na próxima aula
[01:00:58 - 01:00:58] a gente vai falar
[01:00:58 - 01:00:59] sobre contato, tá?
[01:00:59 - 01:01:00] Então é importante
[01:01:00 - 01:01:01] que vai ter uma série
[01:01:01 - 01:01:01] de dicas.
[01:01:01 - 01:01:02] A gente já entra
[01:01:02 - 01:01:03] na parte do Mautic mesmo.
[01:01:03 - 01:01:04] Já acabou a parte
[01:01:04 - 01:01:05] de introdução
[01:01:05 - 01:01:06] e configuração dele.
[01:01:06 - 01:01:08] Já vamos para...
[01:01:08 - 01:01:08] Vamos ver.
[01:01:10 - 01:01:11] Tá bom, pessoal?
[01:01:11 - 01:01:11] Faltou o último item
[01:01:11 - 01:01:13] do Fórum Webhook
[01:01:13 - 01:01:14] e faltou um.
[01:01:14 - 01:01:15] Deixa eu ver ali.
[01:01:15 - 01:01:15] Peraí.
[01:01:18 - 01:01:19] Aquele da mensagem
[01:01:19 - 01:01:21] também não configura nada?
[01:01:22 - 01:01:23] Mensagem de texto?
[01:01:23 - 01:01:24] Mensagem é disso
[01:01:24 - 01:01:25] que vai configurar depois.
[01:01:25 - 01:01:27] Que tem uma opção,
[01:01:27 - 01:01:28] vai aparecer uma opção,
[01:01:28 - 01:01:28] não sei o quê.
[01:01:29 - 01:01:29] Vai explicar...
[01:01:29 - 01:01:31] Apareceu a tela
[01:01:31 - 01:01:31] para vocês aí?
[01:01:31 - 01:01:32] Apareceu.
[01:01:32 - 01:01:32] Essa aí,
[01:01:32 - 01:01:33] configuração de redes sociais
[01:01:33 - 01:01:34] não tem, né?
[01:01:34 - 01:01:36] É, que é aquele caso lá, né?
[01:01:36 - 01:01:37] De quando você...
[01:01:37 - 01:01:39] Como dificilmente vai ter, né?
[01:01:39 - 01:01:40] Quando você conseguir
[01:01:40 - 01:01:41] configurar o aplicativo
[01:01:41 - 01:01:42] do Twitter,
[01:01:42 - 01:01:43] ele pergunta para você
[01:01:43 - 01:01:45] o que você quer usar
[01:01:45 - 01:01:46] para identificar
[01:01:46 - 01:01:47] lá no Twitter.
[01:01:48 - 01:01:49] Se você quer usar
[01:01:49 - 01:01:50] o nome do usuário
[01:01:50 - 01:01:51] ou o e-mail da pessoa
[01:01:51 - 01:01:52] aqui, né?
[01:01:53 - 01:01:54] É o e-mail aqui, ó.
[01:01:55 - 01:01:56] Então, como que é?
[01:01:56 - 01:01:56] Mas assim,
[01:01:57 - 01:01:58] o problema é que assim,
[01:01:58 - 01:01:59] no Mautico funciona.
[01:01:59 - 01:02:00] O problema é o Twitter
[01:02:00 - 01:02:01] deixar eu fazer isso daí lá.
[01:02:02 - 01:02:04] Que é o que a gente falou ontem, né?
[01:02:04 - 01:02:04] Que você tem que criar
[01:02:04 - 01:02:05] um aplicativo lá
[01:02:05 - 01:02:06] e pedir autorização.
[01:02:07 - 01:02:08] E, geralmente,
[01:02:08 - 01:02:09] ele não autoriza, né?
[01:02:10 - 01:02:10] Então, assim,
[01:02:10 - 01:02:11] ah, Luiz,
[01:02:11 - 01:02:12] eu tenho aqui
[01:02:12 - 01:02:13] os meus e-mails
[01:02:13 - 01:02:14] das pessoas.
[01:02:14 - 01:02:15] Então, ele vai lá
[01:02:15 - 01:02:15] no banquinho do Twitter
[01:02:15 - 01:02:16] e faz um look-up.
[01:02:17 - 01:02:18] Olha, o e-mail
[01:02:18 - 01:02:19] Luiz, o Apple,
[01:02:19 - 01:02:19] roba de e-mail,
[01:02:19 - 01:02:20] é esse cara aqui.
[01:02:20 - 01:02:21] Ele dá o usuário
[01:02:21 - 01:02:21] para você,
[01:02:21 - 01:02:22] dá informações para você.
[01:02:22 - 01:02:23] É a bio do cara.
[01:02:24 - 01:02:25] Mas o problema
[01:02:25 - 01:02:26] é ter essa comunicação.
[01:02:26 - 01:02:27] Conseguir autorização
[01:02:27 - 01:02:29] para ter essa comunicação aí.
[01:02:30 - 01:02:31] E aí...
[01:02:31 - 01:02:33] Porque o meu
[01:02:33 - 01:02:33] estava escrito aqui
[01:02:33 - 01:02:34] no Twitter.
[01:02:34 - 01:02:35] mas...
[01:02:35 - 01:02:36] É aqui embaixo, né?
[01:02:36 - 01:02:37] Aqui embaixo, né?
[01:02:38 - 01:02:39] É que assim,
[01:02:39 - 01:02:40] o campo,
[01:02:40 - 01:02:41] lá no Mount,
[01:02:41 - 01:02:41] que tem um campo
[01:02:41 - 01:02:42] que é o campo
[01:02:42 - 01:02:42] Twitch,
[01:02:42 - 01:02:44] o endereço do Twitter
[01:02:44 - 01:02:44] da pessoa.
[01:02:45 - 01:02:46] Então, ele usaria
[01:02:46 - 01:02:46] esse campo
[01:02:46 - 01:02:47] para poder buscar
[01:02:47 - 01:02:47] o usuário.
[01:02:48 - 01:02:48] Mas você também
[01:02:48 - 01:02:49] pode buscar
[01:02:49 - 01:02:50] o campo e-mail,
[01:02:50 - 01:02:50] entendeu?
[01:02:50 - 01:02:52] ou algum...
[01:02:52 - 01:02:52] Mas...
[01:02:52 - 01:02:52] Mas...
[01:02:52 - 01:02:53] Pode deixar
[01:02:53 - 01:02:53] o e-mail?
[01:02:54 - 01:02:55] Porque...
[01:02:55 - 01:02:56] Não, pode deixar
[01:02:56 - 01:02:57] o Twitter mesmo,
[01:02:57 - 01:02:57] porque a gente
[01:02:57 - 01:02:58] não vai usar
[01:02:58 - 01:02:59] isso daí, né?
[01:02:59 - 01:03:00] Então, pode deixar
[01:03:00 - 01:03:01] o Twitter mesmo, né?
[01:03:02 - 01:03:04] Para quem conseguir,
[01:03:04 - 01:03:04] quem conseguir
[01:03:04 - 01:03:05] a autorização,
[01:03:06 - 01:03:07] aí pode escolher
[01:03:07 - 01:03:07] se vai usar
[01:03:07 - 01:03:08] o campo Twitch,
[01:03:08 - 01:03:09] vai usar o campo e-mail
[01:03:09 - 01:03:09] para poder encontrar
[01:03:09 - 01:03:10] quem que é o usuário
[01:03:10 - 01:03:11] do Twitter
[01:03:11 - 01:03:12] que tem aquele e-mail ali,
[01:03:12 - 01:03:12] sabe?
[01:03:13 - 01:03:14] o seu contato
[01:03:14 - 01:03:15] social, né?
[01:03:15 - 01:03:15] O seu contato
[01:03:15 - 01:03:16] com o cara no Twitter.
[01:03:16 - 01:03:17] Não está deixando
[01:03:17 - 01:03:17] a fazer nada.
[01:03:18 - 01:03:18] Aliás, eles estão
[01:03:18 - 01:03:19] bloqueando até
[01:03:19 - 01:03:20] algumas coisas que falam,
[01:03:20 - 01:03:22] já bloqueiam a conta,
[01:03:22 - 01:03:24] já bloqueiam no vídeo, né?
[01:03:24 - 01:03:25] A gente fala,
[01:03:25 - 01:03:26] não, o Twitter
[01:03:26 - 01:03:28] é o beco da internet, né?
[01:03:29 - 01:03:30] Nossa, é tudo...
[01:03:30 - 01:03:31] Pior que o Twitter,
[01:03:31 - 01:03:32] é só o Reddit.
[01:03:32 - 01:03:32] O Reddit,
[01:03:32 - 01:03:33] eu me divirto com o Reddit.
[01:03:33 - 01:03:34] Nossa, eu entro no Twitter,
[01:03:34 - 01:03:35] eu só vi que eu vendo.
[01:03:36 - 01:03:36] Assim,
[01:03:36 - 01:03:37] eu sigo muita gente
[01:03:37 - 01:03:39] de programação
[01:03:39 - 01:03:40] que usa muito o Twitter,
[01:03:41 - 01:03:41] muito mesmo o Twitter.
[01:03:43 - 01:03:43] Mas...
[01:03:43 - 01:03:43] assim,
[01:03:44 - 01:03:44] você vira e mexe,
[01:03:44 - 01:03:45] você esbarra lá, né?
[01:03:45 - 01:03:47] Do povo brigando,
[01:03:47 - 01:03:48] do povo discutindo.
[01:03:48 - 01:03:49] Eu abro lá,
[01:03:49 - 01:03:49] eu fico só me divertindo
[01:03:49 - 01:03:50] vendo assim,
[01:03:50 - 01:03:50] falo,
[01:03:50 - 01:03:50] nossa,
[01:03:50 - 01:03:51] como é que pode, né?
[01:03:53 - 01:03:55] Eu até fiz o Twitter,
[01:03:55 - 01:03:58] mas aí eu nem uso.
[01:03:58 - 01:03:59] Não tem paciência
[01:03:59 - 01:04:00] para a rede social, quase.
[01:04:01 - 01:04:02] Quando dava
[01:04:02 - 01:04:04] para manipular mais ele,
[01:04:04 - 01:04:04] era interessante,
[01:04:04 - 01:04:05] nesse sentido mesmo
[01:04:05 - 01:04:06] do mouse também, né?
[01:04:06 - 01:04:06] Você poder mandar
[01:04:06 - 01:04:07] uma mensagem
[01:04:07 - 01:04:08] de alguém por lá,
[01:04:08 - 01:04:08] tudo, né?
[01:04:09 - 01:04:09] Hoje, assim,
[01:04:09 - 01:04:10] hoje você consegue
[01:04:10 - 01:04:11] por ferramentas
[01:04:11 - 01:04:13] que lutaram
[01:04:13 - 01:04:13] muito
[01:04:13 - 01:04:14] para conseguir
[01:04:14 - 01:04:14] esse acesso.
[01:04:14 - 01:04:15] A gente mesmo,
[01:04:15 - 01:04:16] criar uma pergunta
[01:04:16 - 01:04:17] dessas é um caminho
[01:04:17 - 01:04:17] mais difícil.
[01:04:18 - 01:04:19] Por isso que você tem
[01:04:19 - 01:04:20] poucas ferramentas
[01:04:20 - 01:04:21] hoje que manipulam
[01:04:21 - 01:04:22] redes sociais, né?
[01:04:22 - 01:04:23] Porque a própria
[01:04:23 - 01:04:24] rede social
[01:04:24 - 01:04:25] faz uma burocracia enorme
[01:04:25 - 01:04:26] para quem quer
[01:04:26 - 01:04:26] desenvolver
[01:04:26 - 01:04:28] um sistema desse, né?
[01:04:28 - 01:04:28] Então,
[01:04:28 - 01:04:31] acabou que a rede social,
[01:04:31 - 01:04:31] assim,
[01:04:31 - 01:04:33] tem que trabalhar bem
[01:04:33 - 01:04:33] mesmo com ela,
[01:04:34 - 01:04:35] trazendo a pessoa
[01:04:35 - 01:04:36] para o seu mundo aqui,
[01:04:36 - 01:04:36] porque lá,
[01:04:37 - 01:04:37] acabou, né?
[01:04:37 - 01:04:38] Lá você não consegue
[01:04:38 - 01:04:39] manipular mais ela.
[01:04:40 - 01:04:40] É assim,
[01:04:41 - 01:04:42] como a mãe diz, né?
[01:04:44 - 01:04:45] Na rede social,
[01:04:45 - 01:04:46] você está alugado lá, né?
[01:04:46 - 01:04:47] Está alugado.
[01:04:47 - 01:04:48] Um local alugado.
[01:04:48 - 01:04:49] Quando você traz
[01:04:49 - 01:04:50] para o site,
[01:04:50 - 01:04:51] o lead é seu,
[01:04:51 - 01:04:52] preencheu ali,
[01:04:52 - 01:04:52] pronto,
[01:04:53 - 01:04:54] dali para frente,
[01:04:54 - 01:04:55] ninguém tem nada a ver.
[01:04:56 - 01:04:58] Facebook e tudo.
[01:04:59 - 01:04:59] Sim,
[01:04:59 - 01:05:00] em todos, né?
[01:05:01 - 01:05:01] Telegram,
[01:05:01 - 01:05:02] WhatsApp,
[01:05:03 - 01:05:03] tudo isso aí.
[01:05:03 - 01:05:03] A gente fala,
[01:05:04 - 01:05:04] olha lá,
[01:05:04 - 01:05:05] pega o número do telefone,
[01:05:05 - 01:05:06] porque se o WhatsApp
[01:05:06 - 01:05:07] te bloquear,
[01:05:07 - 01:05:08] você pode buscar
[01:05:08 - 01:05:09] um número novo,
[01:05:09 - 01:05:09] você pode usar
[01:05:09 - 01:05:11] a integração oficial dele,
[01:05:11 - 01:05:12] ou no pior dos casos,
[01:05:12 - 01:05:13] manda SMS mesmo, né?
[01:05:14 - 01:05:15] Mas assim,
[01:05:15 - 01:05:16] a gente tende a trazer
[01:05:16 - 01:05:17] o contato
[01:05:17 - 01:05:18] para o nosso mundo,
[01:05:18 - 01:05:18] porque daí
[01:05:18 - 01:05:20] as regras são melhores, né?
[01:05:20 - 01:05:20] Assim,
[01:05:20 - 01:05:21] a gente vai ser,
[01:05:21 - 01:05:23] a gente é menos rigoroso
[01:05:23 - 01:05:23] com a gente mesmo.
[01:05:25 - 01:05:25] Quando eu estou
[01:05:25 - 01:05:26] na rede social,
[01:05:26 - 01:05:27] tem que seguir a regra dele,
[01:05:27 - 01:05:28] vai do humor do cara,
[01:05:28 - 01:05:30] vai da...
[01:05:30 - 01:05:31] Até como eu contei
[01:05:31 - 01:05:31] para vocês, né?
[01:05:31 - 01:05:33] Que a gente teve um...
[01:05:33 - 01:05:34] Contei numa live,
[01:05:34 - 01:05:35] eu acho que teve um cliente nosso
[01:05:35 - 01:05:36] que colocou lá
[01:05:36 - 01:05:37] mensagem da Ucrânia
[01:05:37 - 01:05:38] e, putz,
[01:05:38 - 01:05:39] caiu em tudo
[01:05:39 - 01:05:40] que é tipo de blacklist.
[01:05:40 - 01:05:41] Então, assim,
[01:05:41 - 01:05:42] é complicado, né?
[01:05:42 - 01:05:42] Assim,
[01:05:43 - 01:05:45] você lidar com essas coisas, né?
[01:05:45 - 01:05:46] E no caso do e-mail,
[01:05:46 - 01:05:47] ele falou,
[01:05:47 - 01:05:47] olha, Luiz,
[01:05:47 - 01:05:47] eu fui lá,
[01:05:47 - 01:05:48] tirei e beleza,
[01:05:49 - 01:05:49] entendeu?
[01:05:49 - 01:05:50] Se fosse numa rede social,
[01:05:51 - 01:05:52] ele ia ter um bloqueio,
[01:05:52 - 01:05:53] ia ficar X dias
[01:05:53 - 01:05:54] sem poder mexer
[01:05:54 - 01:05:55] e ia atrapalhar
[01:05:55 - 01:05:56] para caramba ele, né?
[01:05:56 - 01:05:57] No e-mail não,
[01:05:57 - 01:05:58] o e-mail não está bom
[01:05:58 - 01:05:59] se eu troca desse NTP,
[01:05:59 - 01:05:59] não dá nada, né?
[01:06:00 - 01:06:03] É, às vezes o ministro
[01:06:03 - 01:06:04] lá, o careca,
[01:06:04 - 01:06:05] acordou de mau humor,
[01:06:05 - 01:06:06] bloqueia você
[01:06:06 - 01:06:07] porque se falou alguma coisa.
[01:06:08 - 01:06:09] Hoje em dia,
[01:06:10 - 01:06:10] e filtros, né?
[01:06:10 - 01:06:11] Porque, assim,
[01:06:12 - 01:06:13] agora, vamos supor,
[01:06:13 - 01:06:14] a gente está em ano de eleição.
[01:06:15 - 01:06:16] Ano de eleição
[01:06:16 - 01:06:17] é sempre um ano ruim
[01:06:17 - 01:06:18] para e-mail,
[01:06:18 - 01:06:19] porque os filtros
[01:06:19 - 01:06:21] ficam muito mais sensíveis
[01:06:21 - 01:06:22] a palavras,
[01:06:22 - 01:06:22] a tudo,
[01:06:23 - 01:06:23] a tudo,
[01:06:23 - 01:06:23] entendeu?
[01:06:24 - 01:06:25] Então, assim,
[01:06:25 - 01:06:26] a gente sempre sabe, né?
[01:06:26 - 01:06:27] Eu já passei,
[01:06:27 - 01:06:27] a gente já passou
[01:06:27 - 01:06:28] por três aneições
[01:06:28 - 01:06:29] com a Power Tic, né?
[01:06:29 - 01:06:30] Assim, de...
[01:06:30 - 01:06:30] Então, assim,
[01:06:31 - 01:06:31] a gente sabe
[01:06:31 - 01:06:32] que é uma época
[01:06:32 - 01:06:33] que cai muita
[01:06:33 - 01:06:33] abertura,
[01:06:34 - 01:06:34] muita reclamação
[01:06:34 - 01:06:36] de spam, né?
[01:06:36 - 01:06:36] Então,
[01:06:36 - 01:06:37] as pessoas
[01:06:37 - 01:06:38] ficam mais também,
[01:06:38 - 01:06:39] assim,
[01:06:39 - 01:06:41] o filtro das pessoas
[01:06:41 - 01:06:42] ficam pior,
[01:06:42 - 01:06:42] mas os filtros
[01:06:42 - 01:06:43] dos sistemas
[01:06:43 - 01:06:44] ficam piores também.
[01:06:44 - 01:06:45] Então,
[01:06:45 - 01:06:45] é uma época ruim
[01:06:45 - 01:06:46] para quem vende,
[01:06:46 - 01:06:47] para quem depende
[01:06:47 - 01:06:47] de venda,
[01:06:48 - 01:06:48] por exemplo,
[01:06:49 - 01:06:51] as redes sociais também,
[01:06:51 - 01:06:53] não entrega a mesma coisa.
[01:06:53 - 01:06:54] É só vocês olharem
[01:06:54 - 01:06:57] anos anteriores,
[01:06:57 - 01:06:57] assim,
[01:06:57 - 01:06:57] nessa época,
[01:06:58 - 01:06:58] o pessoal que trabalha
[01:06:58 - 01:06:59] com marketing,
[01:06:59 - 01:07:00] eles sempre vão reclamar,
[01:07:00 - 01:07:01] pô,
[01:07:01 - 01:07:02] não está a mesma coisa,
[01:07:02 - 01:07:02] não está a mesma coisa,
[01:07:02 - 01:07:04] sempre na eleição muda.
[01:07:04 - 01:07:05] Então,
[01:07:05 - 01:07:05] é um ano complicado
[01:07:05 - 01:07:06] para a gente poder fazer
[01:07:06 - 01:07:07] qualquer tipo
[01:07:07 - 01:07:07] dessa coisa,
[01:07:07 - 01:07:08] assim, né?
[01:07:08 - 01:07:09] Tentar melhorar
[01:07:09 - 01:07:09] o máximo possível,
[01:07:09 - 01:07:10] mas entender que
[01:07:10 - 01:07:12] esse não é o melhor momento,
[01:07:12 - 01:07:12] né?
[01:07:12 - 01:07:13] Espera passar,
[01:07:14 - 01:07:14] né?
[01:07:14 - 01:07:14] E aí,
[01:07:14 - 01:07:16] aí já é outros,
[01:07:16 - 01:07:17] são outros 500 aí, né?
[01:07:18 - 01:07:18] Mas a gente...
[01:07:18 - 01:07:19] Também com a questão
[01:07:19 - 01:07:20] do aumento dos fake news
[01:07:20 - 01:07:21] também, né?
[01:07:21 - 01:07:21] Aí pronto,
[01:07:21 - 01:07:23] aí que...
[01:07:23 - 01:07:23] Porque assim,
[01:07:23 - 01:07:24] às vezes assim...
[01:07:24 - 01:07:25] O WhatsApp antes
[01:07:25 - 01:07:26] você podia mandar
[01:07:26 - 01:07:26] não sei quantos,
[01:07:26 - 01:07:27] agora diminuiu para cinco,
[01:07:27 - 01:07:28] por quê?
[01:07:28 - 01:07:29] Por causa dos fake news,
[01:07:29 - 01:07:30] que fake e mais...
[01:07:30 - 01:07:31] Por exemplo,
[01:07:31 - 01:07:31] teve um cliente nosso
[01:07:31 - 01:07:33] que ele usava nos links
[01:07:33 - 01:07:35] as palavras...
[01:07:35 - 01:07:37] Ele fazia clipping,
[01:07:37 - 01:07:38] que chama,
[01:07:38 - 01:07:38] então ele pegava
[01:07:38 - 01:07:40] várias notícias,
[01:07:40 - 01:07:40] né?
[01:07:40 - 01:07:41] E encaminhava.
[01:07:42 - 01:07:42] Então,
[01:07:42 - 01:07:43] ao longo do texto dele,
[01:07:43 - 01:07:44] ele pegava notícias
[01:07:44 - 01:07:45] de site A e site B,
[01:07:46 - 01:07:47] sites que são
[01:07:47 - 01:07:48] inimigos,
[01:07:48 - 01:07:49] vamos dizer assim.
[01:07:49 - 01:07:50] Para falar,
[01:07:50 - 01:07:50] ó,
[01:07:50 - 01:07:51] esse aqui falou isso,
[01:07:51 - 01:07:52] esse aqui mostrou dessa maneira,
[01:07:52 - 01:07:53] chegou uma hora
[01:07:53 - 01:07:54] que ele foi bloqueado,
[01:07:54 - 01:07:55] assim,
[01:07:55 - 01:07:55] ele foi bloqueado
[01:07:55 - 01:07:56] só porque ele
[01:07:56 - 01:07:57] referenciou o outro site,
[01:07:58 - 01:07:58] entendeu?
[01:07:58 - 01:07:59] Então, assim,
[01:07:59 - 01:08:01] independente do que
[01:08:01 - 01:08:01] que ele escreveu,
[01:08:01 - 01:08:02] ele só por ter...
[01:08:02 - 01:08:03] Ele podia estar falando assim,
[01:08:03 - 01:08:03] ó,
[01:08:03 - 01:08:04] isso aqui é a maior mentira
[01:08:04 - 01:08:05] do mundo,
[01:08:05 - 01:08:06] ou concordando,
[01:08:06 - 01:08:06] isso aqui é a maior mentira
[01:08:06 - 01:08:07] do mundo.
[01:08:07 - 01:08:08] A questão não era nem essa,
[01:08:08 - 01:08:09] a questão era só
[01:08:09 - 01:08:10] de ter o link ali.
[01:08:11 - 01:08:11] Então, assim,
[01:08:11 - 01:08:12] a gente...
[01:08:12 - 01:08:13] nas consultorias a gente percebe
[01:08:13 - 01:08:13] que, assim,
[01:08:14 - 01:08:15] hoje você tem que ficar
[01:08:15 - 01:08:16] muito esperto
[01:08:16 - 01:08:17] com o que você fala,
[01:08:17 - 01:08:18] com o que você faz,
[01:08:18 - 01:08:20] a época que você faz isso,
[01:08:20 - 01:08:21] tem que olhar mesmo
[01:08:21 - 01:08:23] a parte política,
[01:08:23 - 01:08:25] mesmo quem não gosta,
[01:08:25 - 01:08:26] você tem que...
[01:08:26 - 01:08:26] Porque, assim,
[01:08:26 - 01:08:27] interfere em tudo,
[01:08:27 - 01:08:28] em tudo, né?
[01:08:28 - 01:08:28] Nesse caso, por exemplo,
[01:08:29 - 01:08:30] você é um jornalista
[01:08:30 - 01:08:31] que ele fazia clipping,
[01:08:31 - 01:08:32] né?
[01:08:32 - 01:08:33] E no clipping dele
[01:08:33 - 01:08:35] pegou o cara,
[01:08:35 - 01:08:37] o cara começou a diminuir,
[01:08:37 - 01:08:38] diminuir, diminuir.
[01:08:38 - 01:08:39] Aí você vai olhar, assim,
[01:08:39 - 01:08:41] a gente foi testando,
[01:08:41 - 01:08:44] e alguns provedores,
[01:08:44 - 01:08:45] alguns sistemas
[01:08:45 - 01:08:46] mandam o retorno.
[01:08:46 - 01:08:47] E no retorno
[01:08:47 - 01:08:48] estava marcando lá, né?
[01:08:48 - 01:08:49] Que caiu na parte
[01:08:49 - 01:08:50] de fake news, né?
[01:08:51 - 01:08:51] Ele falou assim,
[01:08:51 - 01:08:53] aonde que está, né?
[01:08:53 - 01:08:54] Assim, o que que ele...
[01:08:54 - 01:08:55] Como que ele fala, então?
[01:08:55 - 01:08:56] Porque a questão não foi
[01:08:56 - 01:08:56] nem ele falando bem
[01:08:56 - 01:08:57] ou falando mal,
[01:08:57 - 01:08:59] foi só o fato de ter falado, né?
[01:08:59 - 01:09:00] E no caso dele
[01:09:00 - 01:09:01] era ruim isso aí, né?
[01:09:02 - 01:09:02] Então, assim,
[01:09:03 - 01:09:04] tem que ficar atento, pessoal.
[01:09:04 - 01:09:04] Hoje em dia,
[01:09:04 - 01:09:05] essa época nossa
[01:09:05 - 01:09:06] está difícil, viu?
[01:09:07 - 01:09:08] Luiz, mas...
[01:09:08 - 01:09:09] Luiz, mas...
[01:09:09 - 01:09:11] Banco, financeira,
[01:09:11 - 01:09:12] esses caras,
[01:09:12 - 01:09:13] eles têm um esquema
[01:09:13 - 01:09:14] muito pesado
[01:09:14 - 01:09:15] ou eles subornam
[01:09:15 - 01:09:16] os provedores?
[01:09:17 - 01:09:18] Porque, porra,
[01:09:18 - 01:09:19] eu fico vendo aqui,
[01:09:19 - 01:09:20] tem a época
[01:09:20 - 01:09:21] que eu começo a receber
[01:09:21 - 01:09:23] e-mail de banco,
[01:09:23 - 01:09:24] pan, pan é o campeão,
[01:09:24 - 01:09:25] um préstimo aí,
[01:09:25 - 01:09:26] eu vou lá,
[01:09:26 - 01:09:26] coloco spam,
[01:09:27 - 01:09:27] coloco tudo
[01:09:27 - 01:09:28] e ele continua vindo
[01:09:28 - 01:09:28] para o mercado.
[01:09:28 - 01:09:29] Continua mandando.
[01:09:30 - 01:09:32] Qual é o segredo
[01:09:32 - 01:09:32] desses caras?
[01:09:32 - 01:09:34] Então,
[01:09:34 - 01:09:36] tem alguns custódios
[01:09:36 - 01:09:37] que eu já trabalhei
[01:09:37 - 01:09:38] que eles fazem
[01:09:38 - 01:09:39] rodízio de SMTP.
[01:09:40 - 01:09:41] Eles ficam,
[01:09:41 - 01:09:41] cada hora,
[01:09:41 - 01:09:42] mandam de um lugar.
[01:09:43 - 01:09:43] Entendeu?
[01:09:43 - 01:09:44] É o que eu imaginei,
[01:09:44 - 01:09:44] IP,
[01:09:44 - 01:09:46] deve ser zilhões
[01:09:46 - 01:09:47] de IPs também, né?
[01:09:47 - 01:09:47] A gente trabalhou
[01:09:47 - 01:09:48] com uma fintech,
[01:09:48 - 01:09:48] cara,
[01:09:48 - 01:09:49] que assim,
[01:09:49 - 01:09:50] tinha uma menina lá,
[01:09:50 - 01:09:51] não esqueça que era menina,
[01:09:51 - 01:09:53] não lembro não dela.
[01:09:55 - 01:09:55] Cara,
[01:09:55 - 01:09:56] aquela menina,
[01:09:56 - 01:09:56] cara,
[01:09:56 - 01:09:57] o que eu admirava
[01:09:57 - 01:09:58] ela pelo trabalho dela,
[01:09:59 - 01:09:59] porque assim,
[01:10:00 - 01:10:00] ela sabia,
[01:10:00 - 01:10:01] ela tinha um controle,
[01:10:02 - 01:10:04] de qual foi a última vez,
[01:10:04 - 01:10:05] qual foi a última SMTP
[01:10:05 - 01:10:06] que ela falou com você.
[01:10:07 - 01:10:07] Então,
[01:10:07 - 01:10:08] ela falava uma ou duas vezes
[01:10:08 - 01:10:09] com você,
[01:10:09 - 01:10:10] depois ela mudava você
[01:10:10 - 01:10:11] de SMTP.
[01:10:12 - 01:10:12] Então,
[01:10:12 - 01:10:12] assim,
[01:10:12 - 01:10:13] eles tinham vários
[01:10:13 - 01:10:13] Maltics,
[01:10:14 - 01:10:14] né?
[01:10:14 - 01:10:16] e ela segmentava os caras
[01:10:16 - 01:10:17] em grupos diferentes,
[01:10:17 - 01:10:18] ela crava tag,
[01:10:18 - 01:10:18] crava campo,
[01:10:19 - 01:10:19] e sabia que,
[01:10:19 - 01:10:20] ó,
[01:10:20 - 01:10:21] essa lista vai sair,
[01:10:21 - 01:10:22] essa lista aqui,
[01:10:22 - 01:10:22] ó,
[01:10:22 - 01:10:23] vai sair desse Maltic aqui
[01:10:23 - 01:10:25] que tá com uma configuração tal.
[01:10:25 - 01:10:25] Então,
[01:10:26 - 01:10:26] cara,
[01:10:26 - 01:10:26] assim,
[01:10:26 - 01:10:27] ali ia falar pra você,
[01:10:27 - 01:10:27] viu,
[01:10:27 - 01:10:28] pra poder conseguir
[01:10:28 - 01:10:30] ter uma taxa boa
[01:10:30 - 01:10:30] de abertura,
[01:10:30 - 01:10:31] porque o povo
[01:10:31 - 01:10:32] marcava spam,
[01:10:32 - 01:10:32] entendeu?
[01:10:33 - 01:10:33] Então,
[01:10:33 - 01:10:33] assim,
[01:10:33 - 01:10:34] eles mudam o domínio,
[01:10:34 - 01:10:35] eles fazem uma,
[01:10:35 - 01:10:36] eles fazem uma série
[01:10:36 - 01:10:39] de truques aí,
[01:10:39 - 01:10:40] né?
[01:10:40 - 01:10:41] Pra conseguir,
[01:10:41 - 01:10:42] pra conseguir burlar,
[01:10:42 - 01:10:42] né?
[01:10:42 - 01:10:42] Porque,
[01:10:43 - 01:10:45] aqui é uma fintech,
[01:10:45 - 01:10:46] mas pro Google
[01:10:46 - 01:10:47] o cara não é nada,
[01:10:47 - 01:10:47] entendeu?
[01:10:48 - 01:10:51] E ele vai bloquear,
[01:10:51 - 01:10:51] entendeu?
[01:10:51 - 01:10:51] Então,
[01:10:51 - 01:10:52] os caras tinham que dar
[01:10:52 - 01:10:52] uma rebolada.
[01:10:52 - 01:10:53] Até as empresas grandes
[01:10:53 - 01:10:54] tem que dar uma reboladinha ali
[01:10:54 - 01:10:56] pra poder conseguir
[01:10:56 - 01:10:57] entregar o conteúdo deles.
[01:10:58 - 01:10:59] Por falar em spam,
[01:10:59 - 01:11:01] uma coisa que não tem nada a ver
[01:11:01 - 01:11:01] com o Maltic,
[01:11:01 - 01:11:03] mas eu tenho lá,
[01:11:03 - 01:11:05] tenho dois Instagram.
[01:11:06 - 01:11:07] um deles é do consultório,
[01:11:07 - 01:11:07] né?
[01:11:07 - 01:11:10] E lá eu deixei o nome do WhatsApp.
[01:11:10 - 01:11:12] Só que eu vivo recebendo
[01:11:12 - 01:11:13] mensagem no WhatsApp,
[01:11:13 - 01:11:13] ah,
[01:11:13 - 01:11:15] eu te achei no Instagram,
[01:11:15 - 01:11:15] não sei o quê,
[01:11:16 - 01:11:16] não sei o quê,
[01:11:17 - 01:11:18] e aí eu não quero
[01:11:18 - 01:11:19] ficar recebendo isso, né?
[01:11:19 - 01:11:20] Aí eu tava pensando
[01:11:20 - 01:11:21] em fazer aquele cartão
[01:11:21 - 01:11:22] interativo
[01:11:22 - 01:11:23] e deixar o link lá.
[01:11:23 - 01:11:24] Será que isso resolve?
[01:11:26 - 01:11:27] Porque eu não sei,
[01:11:27 - 01:11:28] as pessoas devem ter,
[01:11:28 - 01:11:29] devem usar aqueles programinhas,
[01:11:29 - 01:11:30] né?
[01:11:30 - 01:11:31] Que pegam os contatos
[01:11:31 - 01:11:32] do Instagram e tal.
[01:11:34 - 01:11:35] Aí se eu deixar
[01:11:35 - 01:11:36] o link
[01:11:36 - 01:11:38] ajuda, né?
[01:11:38 - 01:11:40] Ou faz o que o pessoal faz,
[01:11:40 - 01:11:41] eu crio um outro número aí
[01:11:41 - 01:11:41] pra deixar lá,
[01:11:42 - 01:11:43] pra dar uma filtrada,
[01:11:43 - 01:11:44] entendeu?
[01:11:44 - 01:11:46] Pra ver o que a pessoa fala, né?
[01:11:46 - 01:11:47] Se o paciente
[01:11:47 - 01:11:48] quer entrar em contato,
[01:11:48 - 01:11:49] ele vai olhar lá, né?
[01:11:50 - 01:11:51] O número que tem e tal,
[01:11:51 - 01:11:53] e...
[01:11:53 - 01:11:53] Aí se eu colocar
[01:11:53 - 01:11:54] qualquer número,
[01:11:54 - 01:11:55] não vai entrar,
[01:11:55 - 01:11:56] não vai entrar em contato
[01:11:56 - 01:11:57] comigo, né?
[01:11:57 - 01:11:58] Mas aí vem um monte
[01:11:58 - 01:11:59] de gente,
[01:11:59 - 01:12:02] principalmente marketing digital, né?
[01:12:02 - 01:12:03] Ai, doutora,
[01:12:03 - 01:12:03] não sei o quê,
[01:12:04 - 01:12:04] não sei o quê,
[01:12:04 - 01:12:04] não sei o quê.
[01:12:05 - 01:12:06] Quase todo dia tem mensagem.
[01:12:06 - 01:12:08] Eu recebo quatro dias
[01:12:08 - 01:12:08] também no Instagram,
[01:12:08 - 01:12:10] eu posto foto de uma menina,
[01:12:10 - 01:12:11] eu posto foto de bobeira,
[01:12:11 - 01:12:11] assim, sabe?
[01:12:12 - 01:12:13] E todo dia,
[01:12:13 - 01:12:14] todo dia tem mensagem lá
[01:12:14 - 01:12:15] de...
[01:12:15 - 01:12:16] Cara, não quero marketing,
[01:12:16 - 01:12:16] não quero,
[01:12:16 - 01:12:17] tô cansado de marketing.
[01:12:18 - 01:12:22] Só que no WhatsApp
[01:12:22 - 01:12:23] do consultório, sim.
[01:12:24 - 01:12:25] Ainda não oferecendo
[01:12:25 - 01:12:26] o malte pra mim,
[01:12:26 - 01:12:26] eu tô esperando o dia
[01:12:26 - 01:12:27] que alguém vai oferecer
[01:12:27 - 01:12:27] o malte pra mim.
[01:12:28 - 01:12:28] Esse dia,
[01:12:28 - 01:12:29] eu vou falar,
[01:12:29 - 01:12:30] esse dia foi louco,
[01:12:30 - 01:12:30] né?
[01:12:34 - 01:12:35] Beleza.
[01:12:35 - 01:12:35] Pessoal,
[01:12:35 - 01:12:37] vou fechar aqui
[01:12:37 - 01:12:38] e a gente continua
[01:12:38 - 01:12:39] na próxima sala
[01:12:39 - 01:12:40] daqui há cinco minutinhos,
[01:12:40 - 01:12:40] tá bom?
[01:12:41 - 01:12:41] Beleza.
[01:12:43 - 01:12:43] Beleza.
[01:12:43 - 01:12:44] Até daqui a pouquinho.
[01:12:45 - 01:12:45] Até.

---

## 📄 Transcrição Integral Contínua

Vocês estão vendo a minha tela aí, né?
Sim, sim, tá dando pra ver.
Então, nessa aula aqui, a gente vai continuar com as opções de configuração do Mautic, né?
E ontem a gente parou aqui na parte de e-mail, e ainda tem essas outras opções aqui que também é importante e não pode ficar pra trás sem explicação, né?
O Mautic 4, pessoal, ele adicionou algumas opções que faltavam no Mautic.
É pouquinha coisa, mas são importantes, né?
Aqui na parte de e-mail, por exemplo, não mudou nada.
Do Mautic 2 até o Mautic 4, tá a mesma coisa.
Mas, por exemplo, ó, um item interessante que entrou no Mautic 3 e que continua aqui no Mautic 4 é esse cara aqui.
Isso aqui gera uma polêmica do caramba, assim, é um problemão.
Porque o que acontece?
Não sei se vocês já viram, eu particularmente odeio, assim, eu tenho raiva.
Se tivesse um campo comentário lá, eu ia comentar.
Eu uso meu gmail, luizof.gmail.com, pra entrar em newsletter.
Porque lá é um e-mail que eu uso justamente pra poder arquivar minhas coisas, né?
E o uso da PowerTik pro trabalho.
Aí você vai lá, né?
O MongoDB, por exemplo, quando você vai se inscrever numa live do MongoDB, eu vou lá e coloco luizof.gmail.com.
Ele não, ele vai ali e fala, eu quero o seu e-mail profissional.
Eu não quero o seu e-mail.
Então, nossa, eu quero morrer com isso aí.
Não sei se alguém de vocês já passou essa situação.
Eu não passei por uma dessa, não, ainda.
Que eu me lembro.
Assim, aqui no Brasil, eu também entro em muita landing page de cá, daqui.
Eu não vejo mesmo muito, não.
Mas pra fora, tem muito.
Porque, assim, o cara só quer mesmo contatos corporativos.
É o público dele.
Só que eu acho que, assim, não é o e-mail que eu tô usando que diz que eu sou corporativo, não.
Entendeu?
Eu tô entrando lá, corporativo, mas eu queria receber no meu Gmail.
Porque o meu Gmail, eu não tenho notificação no celular.
Eu tenho notificação da PowerTik, só.
Então, assim, eu quero organizar as coisas do meu jeito, né?
Ontem mesmo, acho que foi a Rose.
A Rose falou que ela não ia poder participar hoje, né?
Ela falou, né?
Pra gente dar opção pra pessoa, né?
A hora que eu venho aqui e falo assim, ó.
Eu não quero que ninguém do gmail.com, do live.com, do hotmail.com, se cadastre.
Assim que a pessoa for preencher um formulário seu, luizof.live.com, que é o meu e-mail da Microsoft.
Ele vai falar, opa, esse e-mail não pode.
Isso aí, eu acho que é um tiro no pé.
Né?
Assim, não sei vocês, mas eu particularmente não gosto.
Apesar de entender...
Pode falar.
Não pode ser também aquela questão do gmail que você falou, que o robô lê e a mesma usa também, a pessoa pode saber sobre isso.
Também.
A pessoa não aceitar o gmail porque quer saber se a pessoa recebeu, leu ou não leu.
É, uma das coisas, assim, eu vou chegar ali, mas é justamente isso.
Tem gente que bloqueia esses provedores gratuitos não por questão de negócio, mas por questão de bot mesmo, né?
Então, assim, eu particularmente quero que tenha o gmail.
O gmail é bom porque dá pouco bounce, né?
Muito pouco bounce, o hotmail também.
Mas a parte ruim dele é justamente essa.
Mas a parte ruim dele é justamente essa.
Os spammers vão criar lá Gmail, Hotmail, Yahoo, iCloud, né?
Vão tacar endereço desse tipo.
Então, assim, se você fala assim, Luiz, o meu público é 100% B2C, por exemplo.
Eu vou trabalhar mesmo só com empresa.
Eu não quero ninguém.
Aí faz sentido você vir aqui e bloquear.
Até porque, pessoal, tem gente que, assim, de novo, né?
Cai na parte do pró de você usar isso daqui.
O contra a gente já viu, né?
Assim, eu acho que isso limita muito as pessoas.
Mas a parte boa de você vir aqui e bloquear isso daí é que, vamos supor, o custódio.
O custódio, ou então o Tiago, eles vão lá e colocam o domínio da empresa que eles trabalham.
Tem alguns sistemas, né?
Por exemplo, assim, o N2N usa muito esse cara aqui, o Proc.
Não sei se você conhece o Proc.
Isso aqui é muito legal.
Ele vai cobrar um valorzinho seu.
Vai tirar umas moedas suas aí.
Mas vale o gasto.
Vale a pena.
Lembra de conversar de economizar o IP stack ontem?
Gasta no Proc aqui, ó.
O que ele faz?
Ele tem uma opção aqui nele, no sistema dele, de enriquecimento de contato.
Quer ver?
Você passa um e-mail da pessoa.
Ixi, cadê aqui, ó.
Acho que é o company.
Você passa um e-mail, um domínio, ele tenta te devolver uma série de informações da empresa.
Eu acho que não vou achar agora aqui, porque ele tem muita opção, muita opção.
Mas assim, você passa o e-mail de uma pessoa ou o domínio, ele retorna quando aquela empresa,
assim, o domínio da empresa, o dono do domínio, quando que foi registrado, dados da empresa, endereço da empresa.
Eles têm um trabalho de vasculhar a web aí e buscar informações pra você.
Lógico que o cara da GDPR não pode ver isso aí, né?
Gente, você sabe como é que funciona.
Custódio aí sabe, né?
Custódio, assim, você finge que não tem.
Se vocês usam o Proc, não.
Não uso, não.
Essa cem que tá aí, ó.
Essa cem que tá aí, ó.
Essa cem que tá aí, alguém que invadiu e injetou esse node aí.
Tem gente que ainda acredita em GDPR no Brasil.
Tem, tem gente que...
Eu falo pra você, assim, ó.
É aquela história, né?
Você caiu na área e o juiz não viu, não é pênalti, não é verdade?
Então, assim, é nessa história.
Então, assim, esses ferramentos de enriquecimento de dados,
eu até entendo o cara querer forçar você a dar um domínio,
porque ele vai passar o seu e-mail por aqui e vai buscar informações que você não deu.
Ele vai buscar aqui, vamos ver o company aqui, ó.
Get company.
Get company by domain, vamos ver.
Olha lá, ó.
Então, você passa o domínio, ele passa algumas informações que ele retorna,
que é o telefone, o website, uma série de informações, né?
Então, eu até entendo o cara forçar você a vir aqui e bloquear isso daí
pra você poder passar lá.
Mas o que eu falei pra vocês, depende da estratégia, gente.
Assim, no meu caso aqui, sei lá quantos porcento, 90 e poucos porcento da minha base é Gmail.
Se eu bloquear o Gmail, eu não tenho contato, né?
Assim, muita gente, muito cliente meu que tem uma áudio,
que configureu o domínio dele, ele usa o Gmail dele pra poder entrar no meu sistema aqui.
Até porque é muito popular, é fácil de usar, integra bem com o celular, né?
Eu que uso Android, nossa, integra 100% ali.
Então, assim, não compensa, né?
Eu acho que não compensa pra nossa realidade aqui usar isso.
A não ser que você queira estritamente trabalhar com o contato do cara empresarial mesmo, né?
Até pra você instalar aplicativo, tudo é pelo quê?
Pelo Play Store, né?
É tudo.
Um Gmail o cara vai ter, o cara vai ter um Gmail.
Pois é, tem que ter.
É o mínimo.
A menos que a pessoa seja iPhone, aí não tem, né?
Porque não usa.
E ainda usa, pode acontecer.
E como aquele sistema de login, que você clica e loga pelo Gmail, o Gmail foi um dos primeiros
a fazer aquilo, né?
E acabou ficando praticamente padrão.
Tem sistema que só dá a opção do Gmail.
É muito difícil você ver uma opção de Microsoft lá.
Agora a Apple também tem, né?
Então, alguns também mostram lá a opção da Apple.
Mas assim, a grande maioria vai usar o autenticado pelo Google, né?
Então, eu particularmente, pessoal, assim, falei pra vocês, né?
O Mount dá a opção.
Não quer dizer que eu preciso usar ela, né?
Pro meu negócio, isso aqui não funciona, né?
Seria, assim, um teste a se fazer.
Ah, vamos verificar aqui ao Sara.
Vamos verificar.
Vamos não permitir mais que entrem Gmail na nossa base.
E vamos ver o que vai dar.
Se vai cair o número de leads, se vai continuar a mesma taxa ali,
mas só com e-mails corporativos, né?
Então, assim, é questão de testar, tá, gente?
O Mount dá a opção.
Tem ali.
É interessante, tá?
Mas vamos testar antes de marcar aqui.
Porque pode ser um tiro no pé, tá?
Pegaram essa parte aqui, então, pessoal?
Da gente...
Vocês poderem limitar o formulário aqui.
Aí, outra opção legal do Mount,
do Mount 3, né?
E também aqui do Mount 4.
O Mount 3 introduziu essa questão aqui
de você poder customizar a listagem de contatos, né?
Então, aqui, nesse meu Mount de teste,
que é o meu Mount do meu site, né?
Eu tenho nome, e-mail, local, estágio, pontos e atividade.
No meu Mount da PowerTik, eu já tenho aqui o estágio,
o estágio do N2N.
Então, eu já pus um campinho a mais aqui, né?
Eu não estou com o padrão do Mount.
Então, vamos dizer que se você fosse...
Ah, Luiz, eu preciso ver na listagem do Mount,
que aqui, ó...
Nessa listagem aqui, eu quero pôr o telefone também.
Então, eu quero bater o olho aqui no contato,
quero ver se o cara tem telefone.
Você pode vir aqui, ó...
E arrastar o campinho mobile, não sei...
Qual campo que vocês usam pra pôr o telefone.
Põe depois do e-mail, por exemplo.
É possível, vamos dizer assim, é uma opção pra se fazer.
Então, assim, isso que é legal.
Ah, agora descobriu o que é isso.
Não sabia o que era, não.
É, ele deixa você entrar ali e customizar, né?
Essa lista.
Vamos ver se ele está salvando.
Olha lá, ó.
Entrou aqui agora o telefone, está vendo?
O campinho na listagem de contatos, né?
Ah, Luiz, eu não uso o estágio.
Você pode vir aqui e tirar o estágio.
Ah, Luiz, eu não uso o ponto.
Então, o ponto pra mim aqui não é importante.
Como vai afundelando aqui essa tabelinha, né?
Você pode vir ali e colocar só os campos de interesse em seção mesmo, né?
No meu caso da PowerTik, por exemplo, eu ponho ali o estágio do cara do N2N, né?
Então, eu tenho ali quem está começando com o N2N, quem já criou uma instalação.
Eu posso ir adicionando recursos ali, né?
Informações ali.
Pegaram aqui, então, pessoal?
Você pode remover campos e adicionar campos na listagem dos contatos ali.
Isso aqui é a partir do Maltic 3, tá?
Então, o Maltic 3 tem essa opção aqui.
O que o Maltic 4 adicionou é esse cara em cima aqui, ó.
E isso aqui, pessoal, é uma dor de cabeça que vocês não têm noção.
Eu acho que...
Deixa eu ver aqui, ó.
Alguns de vocês.
De vocês aqui, acho que nenhum.
Ah, Luiz, eu vou importar contato
e eu uso dois campos como chave.
A próxima aula de hoje é sobre o contato.
A gente vai falar sobre isso daí.
Eu uso o campo e-mail e o campo telefone.
Quando você tem o padrão do Maltic, é ter um campo chave só, que é o campo e-mail.
Então, assim que você for importar uma lista, o que o Maltic vai fazer?
Ele vai verificar se aquele contato já existe usando o e-mail.
Se já existir, ele só atualiza o contato.
Se ele não existir, aí sim ele insere.
Quando você vai lá e cria mais um campo chave,
ou seja, agora eu vou ter dois campos chave,
eu tenho que vir aqui a partir do Maltic 4, tá, gente?
E dizer o seguinte para o Maltic.
O Maltic, você vai comparar os dois quando for end
ou compara só um.
Se um dos campos bater,
entenda que o contato existe.
Então, como é que funciona, pessoal?
Se eu usar o end aqui, se eu colocar o e, que é o end,
na minha importação, eu tenho que fornecer o e-mail e o telefone.
Ele vai procurar.
Tem algum contato aí que tenha esse e-mail e esse telefone aqui?
Tem.
Aí ele atualiza.
O problema é que quando eu uso o e e eu informo só o e-mail,
ele vai duplicar o contato,
porque ele tem um contato com o telefone preenchido.
Agora, nessa importação agora,
ele vai ter um contato com o mesmo e-mail,
porém com o telefone vazio.
Então, ele vai entender que são dois contatos diferentes.
E aí o que acontece é aquela mágica da duplicação de contatos do Maltic.
O Maltic vai falar, opa, vai acontecer.
Olha assim, tem uma pancada de contato ali.
O mesmo e-mail.
Então, no Maltic 3, eu não tenho essa opção.
Porque no Maltic 3, quando eu crio mais um campo como chave,
toda vez que eu for inserir um contato,
atualizar um contato, importar um contato,
eu tenho que passar todos os campos chave.
Então, a partir do Maltic 4,
se eu vier aqui e colocar como ou,
a opção do or, que é o ou,
tanto faz se eu tenho um campo chave ou dois campos chave,
se eu informei pelo menos um,
vai ser o suficiente para ele poder localizar o contato
e aí ele não vai duplicar.
Entendeu?
Então, é uma questão assim,
nossa, isso aqui, pessoal,
vocês têm noção da dor de cabeça que gera.
Quando a pessoa instala o Maltic,
ela vai importar a base dela.
Então, ela vai importando.
Geralmente, você importa aos poucos mesmo, né?
Você pega ali o contato do seu SRM,
você pega de uma plataforma que você usava antiga,
você pega lá do gateway de pagamento
e vai ter o cara repetido ali, né?
Vai ter gente que está nos três.
E aí, o cara ia lá e configurava o telefone como chave também
e o Maltic duplicava, né?
Triplicava às vezes.
E aí, fica, né?
Fica naquela...
Todo mundo fica com aquela cara assim de,
e agora?
Então, tendo essa opção aqui, ó.
Quem for trabalhar com consultoria aí,
quem for importar contato para o próprio Maltic,
quem vai trabalhar com isso daí,
entenda que no Maltic 4
vai ser possível você trabalhar com isso daí.
Entenda você poder...
Ah, eu uso mais de um campo chave?
Eu acho que se você usa mais de um campo chave,
marca como ou ali.
Porque pelo menos um campo chave você vai ter.
Ou o e-mail você vai ter na importação, né?
Ah, Luiz, eu marquei o telefone,
eu marquei o CPF como e-mail,
como campo chave também.
Mas na hora que você vai importar ali,
se você marcar como ou,
se tiver só o CPF ou só o e-mail,
ele identifica o contato para você.
Se você marcar E,
vai ter que ter os dois.
Pegaram essa parte aí, pessoal?
Essa questão aqui de usar o E ou ou
na hora de importar o contato
para o Maltic poder encontrar
e não ficar duplicando o contato?
Alguém tem alguma dúvida nisso aqui?
Nossa, está todo mundo quieto.
Eu vou entender que todo mundo entendeu, hein?
Sem dúvida.
Manda aí, manda aí.
Estou dizendo sem dúvida no momento.
Ah, beleza.
Na realidade, é uma questão de método, né?
Você tem que padronizar,
porque se você esquecer a meleca que você fez,
danou-se.
Eu estava pensando no seguinte,
como é de CEO, né?
Agora eu entendi.
Porque, tipo,
se é a primeira vez eu subir uma lista
e o cliente está com o e-mail, né?
Isso.
E não tem o número.
Aí, no segundo...
Não, tem o número e o e-mail.
Aí, depois eu subo de novo
e só informou o e-mail.
Aí ele atualiza, no caso.
E se tiver só o número,
ele também atualiza.
Isso.
Se tiver como o ou ali.
É o ou, no caso.
Porque é um ou outro.
Se tiver como o E,
tem que ser os dois.
Então, toda vez que você for importar o cara,
você tem que passar o e-mail e o número dele.
Senão, o mouse duplica.
Entendeu ou não?
Assim,
só o fato de criar uma outra chave
já é uma meleca já, tá, gente?
Geralmente, não precisa.
Mas eu entendo que tem alguns casos
que você fala assim,
Luiz, às vezes eu vou começar com o cara
sem o e-mail.
Eu só vou ter o telefone dele.
Então, beleza.
Marca o telefone como chave
para o mouse duplicar, né?
Mas, usando o mouse 4,
vem aqui e marca como ou.
Então, toda vez que você for atualizar um contato,
se você passar o telefone,
o mouse não duplica mais.
A hora que você informar o e-mail,
ele também não vai duplicar mais, né?
Então, é importante ter isso aí.
É questão de método.
Tendo uma noção do que está fazendo ali,
já ajuda.
O problema é quando a gente já pega o mouse
que o cara já mexeu.
Ele já configurou, né?
Então, assim, aí já é outra história, né?
Tem que conversar e falar assim,
ó, gente, o seguinte,
compensa ter esse campo como chave?
Não, Luiz, tem que ser.
Então, vamos vir aqui e marca como ou.
Vou falar, ó,
você tem que informar, então,
pelo menos um campo chave
numa próxima importação aí
para atualizar os contatos.
que vai bagunçar tudo.
E aí, gente,
se você importa 10 mil contatos lá
e duplica,
nossa,
e precisa desduplicar isso daí, né?
Pra você poder ir lá e remover.
É um deus na cuida.
Porque você vai ter um contato
que já tem um histórico
e você vai ter um contato que é novo.
Então, assim,
qual que você vai apagar?
O novo ou o antigo?
Às vezes você apaga o antigo,
você perde ele de segmento.
Nossa, dá um monte de problema.
Então, é muito bom
ter uma consciência muito grande
na hora de fazer isso,
montar isso daqui,
porque você vai evitar
muito problema no futuro, né?
Eu sempre falo, né?
A maior parte do problema do mal
é que a gente mesmo que causa.
Assim, a gente mesmo,
por não ter,
não documentar o que está fazendo,
não ter um padrão de fazer,
como eu disse,
não tem certo ou errado,
mas sempre trabalha uma linha.
Se você fica cada hora,
faz de um jeito,
a cabeça da gente bagunça tudo.
É, planejamento.
Eu tenho um caso,
eu tenho um caso bem interessante
de um cliente que,
pelas automações que eles foram
pedindo para mim,
eu tive que acabar
habilitando
o número de celular
como identificador único.
O chave.
Nossa Senhora,
que dor de cabeça.
Porque ele tinha um legado
muito grande
do que
da maneira
só o e-mail.
Então,
foi um
pega pra capar, viu?
É, porque assim,
é,
tem os casos, né,
que a gente vai usar, né?
Mas é sempre bom,
na sua cabeça,
tá assim, ó,
é um campo-chave,
beleza.
Tem dois campos-chave,
você já fala pro cara,
olha,
vamos usar o Malte 4,
porque ele vai lidar melhor
que isso daí, né?
E vai ali marcar ou, né?
Então,
na hora de autorizar o contato,
se você passar o e-mail,
o Malte que entende.
Se você passar o telefone,
o Malte que entende também.
Se você passar os dois,
ele entende também.
Agora,
quando for o e-mail,
tem que passar os dois toda vez,
senão ele vai ficar duplicando.
Então,
é uma questão, assim,
não tem muito o que o Malte
que fazer.
Isso aqui,
eu acho que é o melhor
que ele pode fazer
pra ajudar a gente.
É a gente mesmo
que tem que se ajudar, né?
A gente mesmo tem que pensar,
nossa, Luiz,
eu vou,
o que o pessoal te falou, né?
Pegar um cliente aqui
que é muito específico,
deixar tudo muito bem combinado, né?
Falar,
olha, vamos,
que nem a Sara tá aqui, né?
A Sara,
a Sara
ajuda a gente
com o suporte,
tudo, né?
A Sara tem um ano
que a gente vem treinando ela
e ela já pegou
vários clientes
de importação, né, Sara?
Assim,
de fazer a importação
porque não pode falhar,
não pode ter erro, né?
O cara terceiriza
pra gente poder fazer isso
pra ele
pra não ter problema.
E a Sara
vê a dor de cabeça que é, né?
Você tem que lidar
com os campos,
não pode duplicar.
Às vezes,
o cara passa pra você
uma parte,
amanhã ele passa outra.
E aí,
você corre, assim,
o Malte que vai ajudar
a gente nesse sentido aqui, né?
De você poder
usar ali os campos-chave,
mas é uma parte importante
porque isso aqui, pessoal,
é o começo da relação.
Se na hora,
imagina assim,
ó,
o cara caiu o quê?
O cara caiu no Malte.
Ele descobriu hoje o Malte.
Amanhã,
ele vai fazer
a importação dele
e ali já dá errado.
A relação dele
com a ferramenta
fica muito ruim
porque na cabeça dele,
ele vai configurar
na cabeça dele
que o Malte
que é uma ferramenta
não que eu não seja, né?
Mas assim,
ele vai configurar
na cabeça dele
que é bugado,
que tá ruim,
entendeu não?
Assim,
tem os bugzinhos,
mas não desse jeito aqui, né?
Então, assim,
primeiro tem que estudar
a ferramenta, né?
Antes de fazer importação,
tudo mais,
tem que criar a ferramenta.
Mas assim,
eu vou dizer pra você
que, cara,
99%, cara,
não lê,
não lê,
não...
Então, assim,
esse é um problema,
assim,
da nossa era, né?
Assim,
a gente quer fazer
e a gente não quer
se preparar pra fazer.
Então, assim,
é um problema
generalizado isso daí, né?
É,
tanto que minha parceira,
ela tava,
a gente viu, não,
bora ver,
como é que funciona
o contato,
como é que funciona
a questão de lista aqui?
Não tem lista,
não sei o quê,
é do segmento
que ele forma,
a lista.
E o e-mail,
como é que é?
Aí, quando ela olhou,
viu, assim,
é parecido com o Active,
na questão de montar,
I, ou,
não sei o quê,
integração,
montar,
hoje eu acho que,
assim,
o que eu falei,
assim,
hoje um grande público
que chega na Power T,
que hoje vem do Active Campanha,
né?
Assim,
vem do Active Campanha,
por ter muita
similaridade
em algumas coisas,
né?
Lógico que o visual
é tudo diferente,
mas o modo
como a maquininha
funciona ali
é bem parecido.
Aí ela disse,
eu tenho que estudar
esse negócio
para entender direito.
Eu gostei muito,
e ainda mais
que essa questão
que pega o rastreio
desde o início,
o primeiro contato
da pessoa entrou,
identifica o que fez,
o que não fez,
como é que foi criado
e tudo mais.
É muito bom.
Não,
é isso aí mesmo.
Aí, pessoal,
aqui,
na última opçãozinha
que tem aqui também,
também tem no Maltic 3.
Lá no Maltic,
ele vai fazer assim,
importa automaticamente
em segundo plano
se o arquivo CSV
possui mais colunas
do que o definido.
O que acontece,
assim,
lá no blog da PowerTik
tem um artigo
que eu falo
sobre importação
de contato.
Tem uma planilha
que eu dou
que era de uma época,
quem usa Maltic
há muito tempo
vai lembrar
da famosa época
do TF8,
você subia as coisas,
quebrava os assentos.
Aí a gente
colocava no Google
planilhas
e ele corrigia
e salvava certinho.
Teve essa época aí.
Mas lá eu falo,
eu falo assim,
olha gente,
se você conseguir importar
só o que você vai usar
já é um bom caminho.
Por exemplo,
na PowerTik,
por exemplo,
que na PowerTik
o que eu uso mesmo
é o nome da pessoa,
o e-mail da pessoa,
se ela tem Maltic ou não,
se ela é aluno ou não,
o que eu uso
no meu dia a dia
é isso.
E no caso do N20
e do Maltic também,
é assim,
como que a gente classifica
o uso dela
da ferramenta?
Então vamos colocar
cinco, seis campos aí.
Por que eu vou importar
trinta campos no Maltic?
Eu vou criar lá
oitenta campos no Maltic.
Então a gente fala assim,
olha,
só coloca na ferramenta
o que você vai usar.
Ah, Luiz,
mas daqui a seis meses
vai entrar um cara novo aqui
e ele vai querer mexer.
Então joga o problema
do futuro
e joga para o futuro.
Assim,
quando ele chegar,
aí você importa
e atualiza esse campo aí.
Mas se você não precisa dele hoje,
não coloque ele hoje
aqui no Maltic.
a gente vai ter
as aulas
de Data Lake
que é justamente
essa ideia.
Eu vou salvar em outro lugar
muito mais apropriado
o dia que eu precisar
eu consigo lá
ler isso aqui
e jogar de volta
no Maltic.
Então assim,
e aqui nessa opção,
ele fala assim,
olha,
se tiver muitas colunas
no arquivo,
importa em segundo plano.
o Maltic é assim,
gente,
eu posso enviar e-mail
em primeiro plano,
ou seja,
pelo navegador
acompanhando o progresso
e eu posso importar contato
em primeiro plano
acompanhando ali
o progresso
pelo navegador.
Essa é sempre
a opção mais lenta
porque o servidor web,
ele por natureza,
ele é limitado.
Ele vai ter limite
de CPU,
limite de recurso.
O Maltic fala assim,
olha,
se tiver mais de cinco campos
que você associou ali,
automaticamente
coloca a importação
em segundo plano.
Em segundo plano,
ele vai conseguir usar
muito mais memória,
muito mais CPU
e vai executar
esse trabalho aqui
muito mais rápido.
Então,
muita gente fala assim,
nossa, Luiz,
o Maltic é muito lento
que vai importar contato.
Eu falo assim,
ah,
depende,
você está importando quanto.
Ah,
eu importei dois mil contatos,
não era para ser lento
para dois mil contatos.
Dois mil contatos
em segundo plano,
em um minuto,
dois minutos,
ele importa.
Mas no primeiro plano,
fica lá,
sofrivelmente,
um por cento.
Aí você fica,
você põe uma música,
você abre uma aba no YouTube,
assiste um vídeo,
você volta 3%.
Você põe no podcast lá
e fica duas horas no podcast
quando você volta com 18%.
Porque no primeiro plano,
ele vai ser sempre mais lento.
Então, pessoal,
aqui você meio que já força ele.
Então,
ó,
importou mais do que três colunas,
está aqui em segundo plano.
Para não demorar mesmo,
entendeu?
porque o mouse
vai fazer isso,
vai verificar se existe.
Se existe,
ele vai atualizar.
Então, assim,
tem uma série de operações
que ele executa.
Não é só ir lá
e jogar o cara lá dentro.
Então,
é uma opçãozinha a mais
que entrou aqui
para ajudar a gente
em questão de desempenho,
entendeu?
E fora também
que no front,
está rodando todo o resto,
né?
Imagens,
dúvidas,
outras coisas.
Você está amarrando
uma coisa ali
que está atrapalhando
os outros por cima.
Exatamente.
Perfeito isso aí.
Você está jogando
um processamento nele
que não precisava estar ali,
né?
E aí, assim,
de novo, né?
É uma caixinha
que cabe processos.
Você começa a usar processos
para coisas que não precisavam usar,
vai faltar
para coisas que precisam usar,
né?
Então,
é bom mesmo
essa colocação.
É bom ficar esperto
com isso também.
Pegaram então, pessoal,
essa parte aqui
dos contatos?
Como que eu faço o merge ali, né?
Na hora que eu vou usar
os campos-chave,
como que eu organizo
as colunias
em relação
à importação aqui, né?
As colunas da importação.
O Maltic 4,
isso aqui eu achei legal nele.
Ele colocou aqui
um padrão novo, né?
Isso aqui é novo
do Maltic 4,
que é o seguinte.
Eu acho que eles vão
colocar isso aqui
em outras partes também.
Eu estou torcendo
para colocar.
Olha que legal isso aqui.
O custódia,
o pessoal que usa
Maltic,
há mais tempo.
Se o segmento
não for atualizado
depois de X horas,
ele vai pôr
uma exclamação
vermelhinha
na frente do segmento.
Deixa eu ver
se eu vou ter algum
aqui no meu
da PowerTik.
Que nem esse do Luiz
aqui eu não tenho.
Está tudo certinho.
A PowerTik eu tenho.
Tem alguns segmentos
que eu não atualizo mesmo.
Então, assim,
o que acontece, pessoal?
Isso aqui é a mão na roda, né?
Então, isso aqui,
o Thiago,
lá, o Thiago,
se o Maltic
deu um pau
não está conseguindo
rodar o segmento,
uma das maneiras
que você vai ter
de diagnosticar isso daí
é a hora que você
olhar ali o segmento
e tiver todos com,
não digo todos,
mas tiver alguns ali
com uma exclamaçãozinha
na frente,
significa o seguinte.
Como a Chrome
roda de 10 em 10 minutos,
significa que é
para rodar de 10 em 10 minutos.
Agora, se faz uma hora
que não rodou,
tem coisa errada.
Quer dizer que está parado.
Entendeu?
Então, é mais um fator aí
para ajudar a gente a...
Acho que eu não vou ter...
Aqui, olha.
Eu parei aqui o segmento,
ele mostra uma exclamação aqui, olha.
Olha lá,
500 horas, olha,
que esse segmento não rodou.
Está vendo?
Então, sim,
isso aqui é uma...
Eu vou te avisar ali.
Ah, é, pessoal.
Esse aqui, olha.
Você viu que apareceu aqui
o CRF token ali, né?
Apareceu ali, não.
Isso é o seguinte.
Cada itemzinho aqui, olha.
Cada contador
que o Maltic tem aqui,
ele vai fazer
uma requisição a JAX, né?
Ele vai rodar em segundo plano,
cata o número
e atualiza só esse número
para mim.
Do Maltic 3 em diante,
é assim.
Como eu desloguei,
você viu que eu desloguei, né?
Eu fui cessar,
ele me mandou para o login.
A hora que eu mandei
para cá de novo,
essa tela
que vocês estão vendo aqui,
ela estava logada.
Esse JAX,
que estava rodando
em segundo plano ali,
estava com a sessão antiga
deslogado.
Então, por isso,
o que o Maltic entendeu?
Falou assim,
opa,
eu estou estranhando isso daqui.
Você está pedindo
uma informação para mim
através do JAX,
só que você não está logado.
Mas eu já estava, né?
Então, eu apertei o F5,
eu forcei ele
a atualizar tudo, né?
Só que eu acho
que em algum momento
eles vão arrumar isso daí.
Não é um bug, tá, gente?
Mas é uma coisa
que pode ser melhorada, né?
Assim,
essa questão
de quando
eu logar
e voltar,
ele considerar
nas requisições
em paralelo
que eu estou logado, né?
Então, assim,
é uma questão do Maltic,
que eles vão ter que melhorar aí.
Mas aqui é legal, né?
Isso aqui eu acho legal,
essa questão, assim,
de você poder ver isso daqui.
Isso aqui, Tiago,
o Tiago que perguntou
na aula da
como que eu sei
que está com problema, né?
Nesse caso meu aqui, Tiago,
eu desabilitei o segmento.
Então, é isso mesmo.
Eu desabilitei,
ele não vai construir mais.
Mas se tivesse habilitado aqui,
né,
e tivesse aqui na frente,
aí já é um sinal
para você
falar assim,
opa, tem
aqui no interior,
a gente fala,
tem cachorro nesse mato, né?
É uma questão
de você ir lá
e ver que
tem coisa errada aí.
Então, isso aqui é legal,
você pode vir aqui
e colocar um número de horas
que você quer,
a partir de um,
o número inteiro.
Ah, Luiz,
uma hora é muito pouco,
meu mount
que demora muito tempo
mesmo para rodar segmento.
Então, põe 12 horas,
que seja.
Então,
passou desse período aqui,
o segmento não foi atualizado,
o mount vai mostrar
um vermelhinho lá para vocês.
Isso aqui eu achei legal também.
Pegaram aqui, pessoal,
essa parte também aqui?
Peguei.
Gostei.
É, é uma...
Devia ter...
Acho que eles vão colocar em mais,
porque isso aqui é legal ter, né?
A gente saber que não rodou, né?
Uma coisa que era para rodar
e não rodou.
Isso aqui eu acho que é interessante.
Até na campanha também,
às vezes é bom, né?
Na campanha, broadcast, né?
Você agendou um e-mail
e o e-mail não saiu.
Ele marcar lá que,
ó, deu algum problema aqui
e depois daquela hora
que você marcou,
não tem nenhum e-mail enviado ainda,
ele poder marcar lá
para a gente que der o erro, né?
Isso aqui eu acho que é...
Vai ter futuro
na ferramenta isso daí.
O ideal é futuro, Luiz.
Aqui?
É.
Ah, Rose, é...
Eu acho que uma hora...
Uma hora tá bom, assim.
Uma hora...
Uma hora?
É porque, assim, ó,
teoricamente,
as crons funcionam ali
de 10 minutos,
5 minutos, né?
Ninguém tem uma cron...
Então, assim,
se for de 10 minutos,
vai rodar 6 vezes em uma hora.
Então, é para rodar
pelo menos uma vez,
entendeu?
Não, não.
Agora, se uma hora
ela não rodou nenhuma vez,
já é um tempo bom
para você alertar ali.
A não ser que você tenha
muitos segmentos.
Muitos segmentos, entendeu?
Aqui, no meu, por exemplo,
aqui, ó,
eu tenho no da Power Tick, ó,
eu tenho 113 segmentos
no da Power Tick.
Nossa.
Então, assim,
o meu vai demorar ali
uma hora mesmo
para rodar tudo,
entendeu?
Então, aí eu posso ir ali
e colocar duas horas,
que seja, né?
Mas, assim, acho que,
no geral,
uma hora tá bom.
Assim, uma hora já é
um bom tempo
para saber que
as coisas pararam
de funcionar, entendeu?
Tá.
Já é um bom tempo
para, pelo menos,
aquela história, né?
Pelo menos,
já liga um alerta na gente, né?
Opa, tem coisa errada aí.
Lembrando que campanha
precisa de segmento,
os e-mails de broadcast
precisam de segmento.
Se parou o segmento,
parou o resto também.
Então, como ele é a base
de tudo ali, né?
No Maltic.
Então, se parou o segmento.
Pessoal, aqui no Company,
mesma coisa lá do contato, né?
Quando você for importar ali
empresa, né?
Você vai poder falar
se você quer usar o End
ou War, né?
Nos campos-chave da empresa.
Esse ABM, né?
Que é você usar o Maltic
para lidar com a empresa,
eu não cheguei a usar muito, não.
Tá?
Essa aqui é uma coisa assim,
a gente lida mais
com o contato mesmo.
Mas qual que é o conceito?
Imagina que a Rose
tenha três funcionários, né?
Ela tem uma empresa,
ela tem três funcionários.
E eu estou lá
me relacionando
com um desses funcionários
para poder vender
o Maltic para o cara.
Então, eu estou
numa troca de e-mail
há um mês com ele.
Então, esse cara
ganhou pontuação,
enfim,
eu mandei um monte
pôr os tags nele,
fiz tudo isso aí com ele.
Aí, a Rose pega
e dispensa esse cara.
Esse cara não faz mais
parte da equipe.
Esse contato
não vai mais receber e-mail,
não vai mais conversar comigo.
Então, todo aquele histórico
que eu tive com ele
de pontuação de tudo
se perdeu.
Porque eu vou ter
que ir de novo
do zero
com uma outra pessoa.
Entendeu?
Então, quando você passa
a usar o ABM,
que é o marketing
voltado para contas,
o account,
account, marketing,
mais assim,
você está lidando
com a empresa.
Você manda e-mail
para todo mundo,
para todo mundo da empresa.
Alguém vai te responder.
E na hora que você
for dar uma pontuação,
você pontua a empresa
e não os contatos.
Então, se eu troco
as pessoas da empresa,
eu continuo mantendo
assim o meu,
vamos dizer assim,
a minha jornada
da empresa.
Independente
de quem são os contatos.
Entendeu?
Então, assim,
para quem trabalha
com esse tipo de negócio,
Luiz, eu me relaciono
com a empresa.
E eu vou falar lá,
eu não tenho
uma pessoa fixa
para falar.
Então, assim,
eu vou ter que pontuar
essa pessoa.
A hora que tiver
com 50 pontos,
eu vou ter que mandar
para o meu CRM,
para o meu vendedor.
Então, esse é um problema.
Como é que você vai
trabalhar individualmente
com isso daí?
Então, você pontua
a empresa.
Entendeu?
Você marca
e você pode criar
campos customizados
para a empresa, né?
É um tipo de marketing
que existe, né?
Assim, com certeza
tem aí as suas
aplicabilidades.
Eu, particularmente,
nunca mexi muito com ele.
Não sei se algum de vocês
aqui já trabalhou também
assim, mas é legal
de saber que o Malte
tem isso.
Quando você quer vender
um produto,
imagina um processo aí,
ainda mais no nosso país,
que é tudo muito burocrático,
um contrato
que demora seis meses
para você poder fechar.
A gente tem um cliente aqui
que é no mínimo
três meses
para qualquer coisa
com ele.
Assim, se ele pedir
um suporte,
eu mando o orçamento
no mínimo três meses
para o cara poder me dizer
se aprovar ou não, né?
Nesses órgãos
de governo,
assim, é tudo mais difícil,
né?
Então, assim,
nesse caso aí,
nesses três meses,
trocou todo mundo já.
Da hora que for mandar
um e-mail,
não tem mais ninguém
que eu conversei
da última vez
que eu conversei,
entendeu?
São outras pessoas.
Mas a empresa
continua com a sua pontuação,
continua com os dados lá, né?
Então, assim,
é uma maneira que o Malti
tem de trabalhar
com esse conceito.
Eu não sei, assim,
com certeza vai ter alguém aí
que vai usar
essa opção de empresa, né?
Pegaram aqui,
então, pessoal,
a mesma coisa do contato.
Na hora que você for importar,
vai verificar os campos-chave
e vai atualizar
para evitar de duplicar, né?
Hein, Luiz?
Nesse caso aí
de controle por empresa
está muito ligado
a cursos,
por exemplo,
que as companhias
contratam
e é gerenciado
por um líder de grupo
que vai fornecendo
o acesso.
Sim.
É isso mesmo.
Aí lá você pode
colocar todos os dados
da jornada
da venda desse curso, né?
Qual é o plano
que ele assinou,
quantos contatos
que ele pode ter.
E você pode segmentar também, né?
Na hora que você for segmentar
os contatos, né?
Você segmenta os contatos
usando os dados
da empresa.
Então, é legal pra caramba.
Você falou, né?
Você vai conseguir ter essa...
Tem aplicabilidade, né?
Imagina quem trabalha
com um supostinho
com material de hospital,
por exemplo,
que é pra comprar
uma máquina de ressonância.
Deve ser um valor,
assim,
uma jornada enorme
pra poder vender aquilo ali, né?
E nesse meio tempo aí
as pessoas rodam, né?
Hoje em dia, sim.
Hoje em dia não deu resultado,
rodou.
Então, é...
É uma opção interessante
que tem na ferramenta aí, né?
Pessoal,
aqui na parte de notificações
também é interessante, né?
Lembra que eu falei pra vocês
que tem esse sininho aqui, ó?
Luiz, só um minutinho.
Antes de você começar.
Então, o ideal aqui
em Company
deixa a End?
Pode deixar o War também.
Ah, tá.
O War é mais flexível, né?
O End, ele é mais restrito,
entendeu?
Ah, tá.
Tá bom.
Obrigada.
Nada.
Pode perguntar.
Fica vontade, gente.
Pra perguntar mesmo.
Aqui, pessoal,
nessa questão de notificações aqui,
também é novo no Malte 4,
essa questão,
esse sininho aqui, né?
Então,
quando alguma campanha
dá errado,
é pra enviar uma notificação
pro autor?
Nesse caso aqui,
dessa notificação aqui,
eles estão testando até
mandar por e-mail pra gente,
que seria o ideal ainda,
porque eu teria que logar
no Maltec
pra ver no sininho
que deu pau.
Eles estão trabalhando
pra poder, assim,
depois um pouco também
segmento,
broadcast,
um pouco mais opções aqui.
quando der algum erro no Maltec
ele mandar um e-mail
pra gente avisando.
Então, assim,
esse seria o melhor cenário mesmo, né?
Porque eu vou ser notificado
que algo deu errado.
Hoje,
eu falo pra vocês, né?
Eu uso a listinha.
A gente tava conversando aqui
antes da aula, né?
Nas minhas listinhas
tem uma série de verificações.
Eu começo o meu dia
fazendo verificações, né?
Das nove às dez
eu tô verificando coisas.
Tá tudo funcionando,
tá todo mundo respirando ali,
tá tudo certo, entendeu?
Então, assim,
isso aqui é legal, né?
Assim,
se ele pudesse me mandar
uma mensagem,
eu ficaria mais tranquilo, né?
Assim, ó,
uma campanha 18 travou.
Então,
isso aqui seria uma maravilha, né?
Mas já entrou a campanha
e o webhook, né?
Então,
aqui pra vocês vai aparecer.
Sempre que der algum erro aqui
ele vai avisar vocês por aqui.
Já é uma novidade legal
e do Maltec.
esperar eles
ampliarem, né?
Essas opções aqui, né?
Pessoal,
aqui na landing page
é naquela, né?
Assim,
pra quem usa
landing page do Maltec,
quem usa lá o Grape
pra poder editar
landing page,
você pode vir aqui, ó,
e colocar scripts
na página.
E é importante
saber disso.
Os scripts
têm que ser inseridos
por aqui,
não na própria
landing page.
Ah, Luiz,
eu uso clarity, né?
a gente vai ver bastante
aqui o clarity.
Não sei se todos vocês
conhecem o clarity.
Vai colocar o código
por aqui.
Ah, Luiz,
o Google Analytics,
por aqui.
Ah, eu quero o Tag Manager,
por aqui.
Então,
é aqui que você vai colocar
os scripts
que vão ser inseridos
em todas as landing pages
do Maltec.
Ah, Luiz,
eu uso o Elementor.
Então,
aqui não tem nada a ver,
tá, gente?
Tem que inserir
no WordPress daí.
Aqui eu tô falando assim,
ó,
quem for montar
a mesma landing page
no Maltec, né?
É mais simples
a landing page,
é mais restrito, né?
Você não tem
muitas opções
de layout,
mas funciona, né?
A landing page
do Maltec funciona.
Eu, particularmente,
prefiro usar o Elementor
ou o WordPress
ou alguma outra opção
externa aí, né?
Mas caso vocês queiram utilizar,
é importante aqui,
por dois motivos, gente.
Primeiro,
se você salvar o script lá,
tem uma grande chance
do Maltec
remover o seu script,
caso você põe
na landing page.
E um segundo problema
é que no Grapes
tem uma grande chance
de quebrar o Grapes,
porque o Malte,
como o Maltec
vai remover o script,
às vezes ele remove errado.
Nessa ele remover errado,
dá um erro de script
e não carrega o Grapes.
Então, assim,
é importante
ter isso aqui, tá, gente?
Landing page do Maltec,
se for inserir script,
só dá para inserir
globalmente
e por aqui, tá?
Você vai pôr um por um
aqui os seus scripts,
aí eles serão aplicados
em todas as suas landing pages.
Beleza?
E tem também a opção aqui
de você poder exibir
a categoria na URL, né?
Então, imagina que você
criou a categoria lá,
e-books, por exemplo.
Então, ficaria, né?
maltec.luizof.dr
barra e-books
barra a landing page, né?
Então, para quem for
utilizar assim,
eu prefiro usar
a landing page externa
por dois motivos.
O primeiro,
eu evito um tráfego
no Maltec
que o meu WordPress
está ocioso,
então eu prefiro
colocar esse tráfego
no meu WordPress.
Por quê, né?
Porque todo mundo vai,
nem todo mundo
que vai acessar
ele vai preencher.
Então, eu consigo
tirar do Maltec
um tráfego,
eu consigo dividir
o meu tráfego aí.
E um outro motivo
é a questão de layout,
de design mesmo, né?
Você vai ter muito
mais possibilidades
usando um Elementor,
algum outro tipo
de um Oxygen,
que também é um
editor fantástico
por depressa,
do que utilizando
o Grapes, né?
O Grapes vai atender
você numa coisa
mais simples.
E atende mesmo,
atende bem.
Mas a gente gosta
de coisas diferentes, né?
Então, acaba que
a landing page externa
roda melhor.
Beleza aqui, pessoal?
Essa questão aqui?
Alguma dúvida aí
em relação ao script?
Ah, lembrando que
o próprio tracking
do Maltec
já é incluso
na landing page
do Maltec.
Então, você não precisa
pôr o tracking
do Maltec aqui.
Ele já vai entrar
no padrão, tá bom?
A gente põe
esse código aqui,
esse código aqui
do Maltec,
eu só põe
em landing pages
externas, né?
Dentro do próprio Maltec,
aqui na landing page
do Maltec,
não precisa pôr
esse código aqui.
O Maltec já injeta.
E aí, pessoal,
a gente cai aqui
nas configurações
de rastreamento.
O que é importante
também da gente
conversar sobre isso daqui.
Como diz o custódio, né?
Estamos aí
sobre a vigência
da LGPD,
porém,
estamos no Brasil, né?
E no Brasil,
se caiu na área
onde não viu,
não é pênalti.
Então, assim...
Pela GDPR,
quem for muito
puritano com a lei,
lá fala assim,
olha,
você tem que pedir
o consentimento
das pessoas
pra monitorar ela.
Beleza?
Tá aí, tudo bem.
Todo mundo está
no plugzinho
no WordPress lá
que dá uma mensagenzinha.
Só que o que acontece?
Quando você coloca
o Maltec,
o Maltec
praticamente trabalha
por IP e por CUC.
Então, assim,
você pode vir aqui
e falar pro Maltec,
Maltec,
eu não quero
identificar as pessoas
por IP.
Não quero.
Eu não quero
salvar o IP
das pessoas.
Beleza?
Entenda que
uma parte do tracking
não vai funcionar.
Porque você está
desabilitando algo
que ele precisa
pra que funcione.
Por que eu disse
uma parte?
Porque a segunda parte
do tracking
é o cookie.
Então,
o que o Maltec faz?
Tem o cookie,
ele usa o cookie.
não tem o cookie,
ele usa o IP.
Entendeu?
Então,
ele vai usar
essas duas maneiras
de rastrear.
Então,
quando você desabilitar
aqui o IP,
entenda que você
vai diminuir
bem ali
o seu tracking,
o tracking
mais apurado
dos contatos.
Agora,
se você vier aqui
e desabilitar
a URL de rastreamento,
que é o que ele fala aqui,
o que o Maltec
entende
como uma URL
de rastreamento.
Se habilitada,
identifique o visitante
recorrente
pelo URL
de campanhas
dos canais,
especialmente
dos e-mails,
quando ainda
não existir
um cookie.
Então,
o que acontece,
pessoal?
Deixa eu dar
um exemplo clássico.
A pessoa
preencheu
um formulário
lá no Hotmart,
comprou o seu curso,
você veio,
colocou o cara
no Maltec
e mandou
um e-mail
para ele.
Certo?
Então,
assim,
veio do Hotmart
e mandou
um e-mail
para ele.
Na hora que ele
lê esse e-mail
ou na hora
que ele clicar
numa URL,
clicar
em algum link
desse e-mail,
o Maltec
vai fazer
um cookie.
Se ele lê
o e-mail,
o Maltec
vai marcar
o leitor,
mas se ele clicar,
o Maltec
vai fazer
um cookie
na máquina dele
e é esse cookie
que vai dizer
depois que é ele
que está navegando
no seu site
ou no seu sistema.
Entendeu?
Então,
se você vier aqui
e desabilitar
isso daqui,
você vai perder
até esse tracamento.
Quando a pessoa
clicar no link
e vier para o seu site,
o Maltec
já cria o cookie
dela automaticamente
para você.
Aí o que acontece?
A única maneira
que você vai ter
de trackear
um contato
caso você desabilite
essas duas opções
aqui,
é a pessoa
preencher
no formulário
e criar o cookie
na hora.
Porque senão
a outra maneira
de criar o cookie
dela
vai ser pelo formulário.
então você vai
restringir muito
o tracking.
Porém,
você fica mais
dentro da lei
de dados.
Você não está
identificando as pessoas.
Mas para o Maltec
operar normalmente
e quem quer
dar um olé
na LGPD,
marca os dois
aqui
que você vai
apurar muito
mais o seu tracking.
Tá, gente?
Então, assim,
uma outra opção
que o Maltec
dá para vocês
para quem quer
usar o IP
aqui,
quem marca como sim
é esse cara
aqui,
anonimizar o IP.
Então,
o que ele vai fazer?
Ele vai usar o IP,
porém,
ele vai salvar
o IP pela metade.
Então,
ele deixa o IP
anônimo,
vamos dizer assim.
Então, assim,
ah, Luiz,
eu vou conseguir
monitorar a pessoa
pelo IP?
Vai.
Porém,
ele vai só usar
esse dado
para processar,
vai fazer lá
uma geolocalização,
vai ver
quem que é
o dispositivo,
ah, esse cara
está navegando aqui,
é o custódio.
Aí,
ele vai descartar
essa informação do IP.
Ele não vai salvar
nada do IP
para vocês.
Então,
quem quer usar o IP
e quer saber o IP,
tem que marcar
não aqui.
Quem quer usar o IP
mas não quer salvar o IP,
marca sim aqui,
anonimizar.
Ele até esconde
o outro ali,
né?
E o Maltec 4
inseriu mais uma opção
que é essa aqui,
imagina que você
tem um site
e o seu site
está dando erro
404.
É um problema,
não é para acontecer isso,
mas caso esteja acontecendo,
o Maltec
não vai registrar
esses 404
para quem é anônimo.
Então,
com certeza,
isso aqui foi alguém
da comunidade
que teve um problemão
disso aqui,
foi lá,
desenvolveu
e o Maltec aceitou,
que é um caso
muito, muito,
muito específico.
você não querer
registrar 404
para anônimos,
mas tem a opção
aqui, né?
O Maltec
está tendo
essa abertura mesmo,
ele está cada vez
mais permitindo
que a comunidade
ajude ali, né?
Então,
é uma coisa
muito específica,
com certeza
foi um caso desse,
mas é legal
ter uma opção
dessas também.
Alguém tem
alguma dúvida
em relação
aqui ao tracking
do Maltec?
até o momento não.
Luiz,
mas nesse caso
de identificar
o visitante
pelo IP,
quando esse visitante
tem um IP dinâmico,
como é que fica
essa história?
Então,
é assim,
ele vai sempre
preferir o cookie,
entendeu?
Então,
se ele tiver o cookie,
ele vai usar o cookie,
ele só vai usar o IP
se ele não tiver o cookie.
Entendeu?
Agora,
se o cara,
vamos supor,
o cara tem o IP dinâmico,
esse cara vai ser
dificilmente rastreável
mesmo pelo Maltecense
e pelo cookie.
Porque o cookie,
mudando o IP ou não,
o cookie mantém,
né?
Agora,
se o cara não tem o cookie
e usa esses IPs,
que nem eu brinquei
com vocês,
Anta,
Tionda, né?
Que está em São Paulo,
está em um túnel,
está com o IP,
saiu do túnel,
está com outro IP, né?
Aí,
esse cara vai,
você vai perdendo
esse rastreamento dele.
Entendeu?
Porque cada hora
vai criar um dispositivo
novo ali, né?
Entendeu?
Uma outra situação,
custódia,
nesse caso aqui do IP,
é quem usa um proxy.
Não é proxy, né?
É proxy mesmo.
Sabe dentro de empresa
que todas as conexões
passam por um filtro,
um sistema de filtro
e daí saem.
Acaba que todo mundo
sai com o mesmo IP.
Entendeu?
Então,
dentro de empresa,
acaba que também
não é tão eficaz assim,
né?
O rastreamento por IP.
Entendeu?
Acaba que vai ser
sempre o cookie.
Por isso tem essa opção aqui,
ó,
essa opção de identificar
o cara pelo cookie.
Porque qual que é o truque,
pessoal,
aqui do tracking do Maltic?
É você estar sempre
mandando para o cara
alguma comunicação
com o objetivo
de você dar um
refresh no cookie.
Então,
eu mandei um e-mail.
Então,
assim,
aquela velha história, né?
Ah,
manda um e-mail por semana,
manda uma newsletter,
manda um vídeo,
grava,
pega a coisa antiga
que você tem
e sempre mantenha
a comunicação.
Por que que a gente fala isso?
Para que o cara clique
e você vá lá,
tem o que o Sérgio falou, né?
Eu troquei de máquina,
vamos supor.
De ontem para hoje
eu estou com um notebook novo,
por exemplo.
Chegou aqui um notebook novo.
Quem der, hein?
Quem quiser mandar,
pode mandar, tá?
Cliquei lá
e chegou um notebook novo.
É essa a chance
que eu tenho
de começar a rastrear
aquele notebook também.
Então,
colocou o cookie lá.
Entendeu o custódio?
Assim,
é muito melhor
do que a do IP, né?
O IP vai ter ali
alguns casos
que ele vai te salvar,
mas que você falou,
IP dinâmico
não vai salvar,
quem navega dentro
de uma empresa
com proxy
não vai funcionar, né?
Putz, celular,
então o celular
troca toda hora de IP, né?
E também não vai funcionar.
Quem usa VPN, né?
Também acho que
também não vai ajudar muito,
entendeu?
É sempre focar
mais no cookie, né?
E se você
deixar marcada
essa opção aqui
de identificar o cara
pela URL,
é uma maneira
que você tende
ao longo dos seus e-mails,
das suas mensagens aí,
você tá reforçando
ali aquele cookie, né?
Você vai tentar
rastrear o cara
em todos os dispositivos dele, né?
É um truque
que você usa
pra poder
deixar o cookie
sempre recente.
Ô, Luiz.
Oi.
E esse script,
por exemplo,
eu vou colocar ele
no final da página
da landing page.
Isso.
Né?
E as páginas
do site em si?
Fica a seu critério.
Fica a seu critério.
Porque, assim,
o que a gente fala,
Rosa, assim, ó?
Só rastreia
o que você
precisar rastrear.
Então, vou dar
um exemplo pra você.
O meu site
da PowerTik hoje,
ele tá
pra rastrear tudo.
Né?
Qualquer item
da página.
Mas, assim,
já teve época
que eu rastreava
a página de vendas,
a página de contato.
A gente teve uma época
que eu tinha uma agenda
no site,
eu também rastreava
aquela página da agenda
e o blog.
Então, assim,
não era todo o site.
Eu ia só em partes
específicas, entendeu?
Então, assim,
fica a seu critério.
Vai lá, Luiz,
o meu site,
eu quero rastrear home,
eu quero rastrear
uma landing page.
Você pode poupar
pra rastrear tudo,
você pode poupar
pra rastrear só algumas partes.
É totalmente
decoro do seu critério.
O problema
de você rastrear tudo
é que, às vezes,
você vai estar injetando
o conteúdo no mount,
que se for um site
com muito tráfego,
vai salvar muita coisa lá
que talvez você nunca
vai usar
e tá ocupando espaço.
Entendeu?
Então, assim,
a dica é assim,
rastreia o que seja
mais importante.
A gente vai ter aula
aqui do Tag Manager
e eu vou mostrar
como é que eu faço
pra rastrear
páginas específicas
pelo Tag Manager,
que é uma maneira
mais inteligente
de você inserir
esses scripts aí.
mas fica a seu critério, né?
Eu aconselho você
a rastrear o que você precisa.
Ah, Luiz, eu vou pôr na...
Ah, mas tem no blog, né?
Que a pessoa tomou contato
com você, com o seu produto,
não sei.
Uma página de contato.
Às vezes, a pessoa
acessou contato,
uma página sobre a empresa.
Tem, assim,
cada caso é um caso, né?
Assim, eu já tive um cliente
que bem no começo
ele ficou um tempo
com a gente
que era um fotógrafo
e ele mandava e-mail
e rastreava
quem abria a página
do mapa
da onde era
a empresa dele.
E ele rastreava aquilo.
Quem acessava aquilo ali
mandava pra ele
no HubSpot.
Criava no HubSpot
uma tarefinha
pra poder alguém lá
conversar com a pessoa.
Ô, Luiz, tudo bom, Luiz?
Oi, eu sou aqui do fulano.
Se você tiver alguma dúvida
de como que você chega aqui
ouça onde fica a empresa,
era uma maneira
que ele tinha de saber
quem se interessou
em ver onde que é.
E ele pegava esse evento,
vamos dizer assim,
ele pegava esse momento
de eu olhar no mapa
e ver onde que é
e alguém já vinha
e já falava comigo, entendeu?
Então, assim,
ele basicamente
rastreava só aquilo.
Tá me vigiando?
Literalmente, Rosa.
Assim, é o que a gente fala, né?
Assim, a ideia, Rosa,
é a gente tentar
ser mais discreto.
Entendeu?
É, né?
Eu acho também.
Agora, assim,
mas, assim,
a ideia é vigiar mesmo.
É que tem gente
que dá muito na cara ali, né?
Assim, demora um minuto.
Assim, eu abri agora o mapa.
Demora um minuto
o WhatsApp.
Tô aqui.
Ô, Luiz, tudo bom?
Tá com dúvida
de onde que fica a empresa?
Você fala,
pô, como assim?
A ideia é a gente
ser mais discreto ali,
entendeu?
Vamos supor só,
cria uma tarefa
pra daqui a um dia,
uma hora, não sei,
mas tentar evitar
ser muito tempo real
com as coisas, né?
Porque você percebe,
é igual o WhatsApp, Rosa.
O WhatsApp,
o pessoal põe um timerzinho,
eu aprendi isso com o Vinícius.
Eles põem um timerzinho
da mensagem pra outra,
que é pro cara achar
que tem alguém escrevendo mesmo.
porque eu falo, Luiz,
ninguém escreve
dez palavras em um segundo
e manda tudo seguido.
Então ele fala assim,
ó, você manda uma frase,
você espera três segundos,
manda outra,
você vê o tamanho
da frase que você escreveu,
você espera seis segundos
e manda outra,
que é pra parecer
que tem alguém
realmente falando ali,
entendeu?
Não, quando você usa o WhatsApp, né?
Mas assim,
a ideia do tracking, Rosa,
é isso daí,
é você usar,
monitorar uma página específica
pra saber
quem visitou
aquilo
e aí você pode
casar, né?
Então, imagina assim,
Rosa,
o cara visitou
a sua página de contato
e ele não é um cliente seu,
você pode
startar uma campanha
pra ele.
O cara visitou
uma página de contato
e ele é cliente seu,
você pode startar
uma outra campanha
pra ele,
entendeu?
Então a ideia é,
mas assim,
o máximo possível,
monitorar só
o que precisa mesmo,
tá?
Pra evitar de salvar
no banco do malte
que coisa é necessária,
entendeu?
Entendi.
E aí, pessoal,
aqui nessa tela ainda
tem mais esses dois gominhos
aqui, ó,
que são pouco utilizados, né?
Porque você acaba usando
outros métodos de fazer isso.
É pro tracking do malte
que injetar os pixels
do Facebook,
injetar o código
Google Analytics, né?
Acaba que a gente
acaba fazendo isso
pelo Tag Manager,
acaba fazendo isso
por algum outro plugin
no WordPress.
Então, por aqui ficou,
assim,
ele tem a opção
por comodidade,
mas a gente acaba
utilizando mesmo
outros lugares
pra poder fazer isso, né?
Eu sei que tem muita gente
que usa
e duplica, né?
Coloca aqui o pixel
e coloca no Tag Manager
também o pixel.
Não,
ou você tira lá
ou você tira aqui.
Você só pode ter um, né?
Então é bom
entender isso daí, né?
Ou se você já usa
em algum outro lugar
e com certeza usa
em algum outro lugar
pra inserir o Analytics
seu,
pra inserir lá
o Facebook,
não precisa colocar aqui, tá?
Porque senão você vai
duplicar a informação.
Aí aqui tem a parte
de relatório, né?
Quando você configurar
um relatório do Mautic,
tem um botãozinho lá
que fala assim,
você quer mandar por e-mail?
Você põe sim.
Aí ele pergunta, né?
Se você quer
colocar aspas
na exportação.
Também nunca usei.
Eu nem uso relatório
por exportação do Mautic, né?
Mas pra quem usa
é interessante isso aqui.
Ainda mais pra quem
for importar informação
em outro sistema.
Na mensagem de texto,
a gente vai ver
mais pra frente
que a gente vai
instalar o plugin e tudo.
Vai ter uma aula
só sobre como que usa
essa mensagem de texto.
Daí vai habilitar
uma opçãozinha
que a gente vai ver
como é que funciona.
Isso aqui, pessoal,
da autenticação,
no ambiente corporativo,
você vai ter um caso
que você vai utilizar
o SAMLSSO,
é o Single Sign-On,
que é uma situação
que a empresa
contrata um sistema
e lá nesse sistema
é o login.
A partir de...
Quando você loga
nesse sistema,
você automaticamente
loga em diversos outros.
Então, imagina
que você vai logar
num domínio da empresa
que você está trabalhando.
A hora que você vier
para o Mautic,
você já vai entrar
logado no Mautic.
Ele já, pum,
já te põe lá dentro.
A hora que você for
acessar o HubSpot,
já cai logado
no HubSpot.
Então, assim,
é um uso
muito avançado, né?
Esses sistemas
são caros,
a grande maioria
deles são caros
para você poder utilizar,
mas o Mautic
tem suporte.
Então, quem precisar aqui,
o Mautic é suporte.
Eu nunca configurei
na minha vida.
Apesar de eu ser fã
de sistemas
desse tipo aqui, né?
Mas, assim,
é legal o Mautic ter, né?
Aqui, pessoal,
nas configurações
de Webhook,
também é interessante
isso daqui.
Quando você for criar
lá o Webhook
de campanha,
os Webhooks
de campanha,
eles saem
na hora.
a própria campanha
envia esse Webhook
para você.
Não é essa fila aqui.
Essa fila aqui
é para aqueles
Webhooks
que a gente viu ontem,
que são Webhooks
globais do Mautic.
Lembra que qualquer vez
que entrou um novo contato,
ele chama.
Alguém abrir um e-mail,
ele chama.
Naqueles Webhooks
globais lá,
vai acontecer
uma situação
de você ter
muito Webhook
rodando ali.
E aí,
o Mautic pergunta
como que você quer
processar isso daí.
Se você marcar aqui,
processar eventos
imediatamente,
o seu Mautic
vai ficar extremamente lento.
Pelo seguinte,
a pessoa preencheu
um formulário.
Ela se identificou.
Então,
o Mautic
vai salvar esse cara
e aí ele vai acionar
o Webhook.
Enquanto esse Webhook
não terminar,
o Mautic
não redireciona o cara.
Então,
geralmente,
a gente não usa
essa opção
aqui de processar
eventos imediatamente.
A gente vai usar
sempre a opção
de enviar
lá pela Chrome.
Entendeu?
E aí,
você tem a maneira
de como que você
vai configurar
quem que você
vai mandar primeiro.
É uma fila.
Quem que vai
sair primeiro
da fila?
O cara que chegou
primeiro
ou o cara que chegou
por último?
Então,
se for no cronológico,
o primeiro que chegou
ele é o primeiro
a sair.
Então,
o primeirinho
da fila ali
é o primeiro
a ser atendido.
se você coloca
na ordem reversa,
o primeiro ali
é o trouxa.
Ele vai ficar ali.
Chegou três pessoas
depois dele
e essas três
serão atendidas.
Ele continua ali.
Então,
ele vai ser o último
a ser atendido.
Então,
você vai ter
essas duas maneiras.
O padrão
do Mautic
é o que geralmente
a gente deixa mesmo.
A gente geralmente
não mexe nisso aqui,
que é o processamento
por Chrome
e o modo cronológico.
Então,
as Chrons
vão sendo enviadas
na maneira
que elas chegam
no Mautic.
e você vai fazer
sempre o processamento
por segundo plano.
Eu nunca vi
alguém usar isso daqui
porque traz muito problema
você processar
de imediato.
Porque a gente
está falando
de muito processamento.
Imagina
se você configurar
por exemplo
a abertura de e-mail.
Você mandou
10 mil e-mail
e teve 2 mil aberturas.
Tem que rodar
em tempo real
ali
as 2 mil aberturas.
Não dá.
Não vai
afogar tudo.
Então,
você sempre
processa por fila.
Então,
o padrão do Mautic
já é o padrão aceitável.
Você só vai mexer
mesmo aqui
num caso muito extremo.
Beleza?
Pegaram essa parte
do Webhook também?
Quem for utilizar
o Webhook
aqueles globais
é importante
saber disso daqui.
o padrão do Mautic
já está ok.
Já vem assim já.
Mas tentar evitar
de mexer aqui.
Tem a opção ali
mas a gente vai tentar
mexer ali.
Pessoal,
alguém tem alguma dúvida
aqui dessa aula?
Todas as dúvidas
ou nenhuma?
Ou só um pouquinho?
A gente pode
dar nossa pausa
para começar ali
a próxima aula?
Tudo certinho?
Arroz, tudo certinho?
Sim, tudo certinho.
Na próxima aula
a gente vai falar
sobre contato, tá?
Então é importante
que vai ter uma série
de dicas.
A gente já entra
na parte do Mautic mesmo.
Já acabou a parte
de introdução
e configuração dele.
Já vamos para...
Vamos ver.
Tá bom, pessoal?
Faltou o último item
do Fórum Webhook
e faltou um.
Deixa eu ver ali.
Peraí.
Aquele da mensagem
também não configura nada?
Mensagem de texto?
Mensagem é disso
que vai configurar depois.
Que tem uma opção,
vai aparecer uma opção,
não sei o quê.
Vai explicar...
Apareceu a tela
para vocês aí?
Apareceu.
Essa aí,
configuração de redes sociais
não tem, né?
É, que é aquele caso lá, né?
De quando você...
Como dificilmente vai ter, né?
Quando você conseguir
configurar o aplicativo
do Twitter,
ele pergunta para você
o que você quer usar
para identificar
lá no Twitter.
Se você quer usar
o nome do usuário
ou o e-mail da pessoa
aqui, né?
É o e-mail aqui, ó.
Então, como que é?
Mas assim,
o problema é que assim,
no Mautico funciona.
O problema é o Twitter
deixar eu fazer isso daí lá.
Que é o que a gente falou ontem, né?
Que você tem que criar
um aplicativo lá
e pedir autorização.
E, geralmente,
ele não autoriza, né?
Então, assim,
ah, Luiz,
eu tenho aqui
os meus e-mails
das pessoas.
Então, ele vai lá
no banquinho do Twitter
e faz um look-up.
Olha, o e-mail
Luiz, o Apple,
roba de e-mail,
é esse cara aqui.
Ele dá o usuário
para você,
dá informações para você.
É a bio do cara.
Mas o problema
é ter essa comunicação.
Conseguir autorização
para ter essa comunicação aí.
E aí...
Porque o meu
estava escrito aqui
no Twitter.
mas...
É aqui embaixo, né?
Aqui embaixo, né?
É que assim,
o campo,
lá no Mount,
que tem um campo
que é o campo
Twitch,
o endereço do Twitter
da pessoa.
Então, ele usaria
esse campo
para poder buscar
o usuário.
Mas você também
pode buscar
o campo e-mail,
entendeu?
ou algum...
Mas...
Mas...
Pode deixar
o e-mail?
Porque...
Não, pode deixar
o Twitter mesmo,
porque a gente
não vai usar
isso daí, né?
Então, pode deixar
o Twitter mesmo, né?
Para quem conseguir,
quem conseguir
a autorização,
aí pode escolher
se vai usar
o campo Twitch,
vai usar o campo e-mail
para poder encontrar
quem que é o usuário
do Twitter
que tem aquele e-mail ali,
sabe?
o seu contato
social, né?
O seu contato
com o cara no Twitter.
Não está deixando
a fazer nada.
Aliás, eles estão
bloqueando até
algumas coisas que falam,
já bloqueiam a conta,
já bloqueiam no vídeo, né?
A gente fala,
não, o Twitter
é o beco da internet, né?
Nossa, é tudo...
Pior que o Twitter,
é só o Reddit.
O Reddit,
eu me divirto com o Reddit.
Nossa, eu entro no Twitter,
eu só vi que eu vendo.
Assim,
eu sigo muita gente
de programação
que usa muito o Twitter,
muito mesmo o Twitter.
Mas...
assim,
você vira e mexe,
você esbarra lá, né?
Do povo brigando,
do povo discutindo.
Eu abro lá,
eu fico só me divertindo
vendo assim,
falo,
nossa,
como é que pode, né?
Eu até fiz o Twitter,
mas aí eu nem uso.
Não tem paciência
para a rede social, quase.
Quando dava
para manipular mais ele,
era interessante,
nesse sentido mesmo
do mouse também, né?
Você poder mandar
uma mensagem
de alguém por lá,
tudo, né?
Hoje, assim,
hoje você consegue
por ferramentas
que lutaram
muito
para conseguir
esse acesso.
A gente mesmo,
criar uma pergunta
dessas é um caminho
mais difícil.
Por isso que você tem
poucas ferramentas
hoje que manipulam
redes sociais, né?
Porque a própria
rede social
faz uma burocracia enorme
para quem quer
desenvolver
um sistema desse, né?
Então,
acabou que a rede social,
assim,
tem que trabalhar bem
mesmo com ela,
trazendo a pessoa
para o seu mundo aqui,
porque lá,
acabou, né?
Lá você não consegue
manipular mais ela.
É assim,
como a mãe diz, né?
Na rede social,
você está alugado lá, né?
Está alugado.
Um local alugado.
Quando você traz
para o site,
o lead é seu,
preencheu ali,
pronto,
dali para frente,
ninguém tem nada a ver.
Facebook e tudo.
Sim,
em todos, né?
Telegram,
WhatsApp,
tudo isso aí.
A gente fala,
olha lá,
pega o número do telefone,
porque se o WhatsApp
te bloquear,
você pode buscar
um número novo,
você pode usar
a integração oficial dele,
ou no pior dos casos,
manda SMS mesmo, né?
Mas assim,
a gente tende a trazer
o contato
para o nosso mundo,
porque daí
as regras são melhores, né?
Assim,
a gente vai ser,
a gente é menos rigoroso
com a gente mesmo.
Quando eu estou
na rede social,
tem que seguir a regra dele,
vai do humor do cara,
vai da...
Até como eu contei
para vocês, né?
Que a gente teve um...
Contei numa live,
eu acho que teve um cliente nosso
que colocou lá
mensagem da Ucrânia
e, putz,
caiu em tudo
que é tipo de blacklist.
Então, assim,
é complicado, né?
Assim,
você lidar com essas coisas, né?
E no caso do e-mail,
ele falou,
olha, Luiz,
eu fui lá,
tirei e beleza,
entendeu?
Se fosse numa rede social,
ele ia ter um bloqueio,
ia ficar X dias
sem poder mexer
e ia atrapalhar
para caramba ele, né?
No e-mail não,
o e-mail não está bom
se eu troca desse NTP,
não dá nada, né?
É, às vezes o ministro
lá, o careca,
acordou de mau humor,
bloqueia você
porque se falou alguma coisa.
Hoje em dia,
e filtros, né?
Porque, assim,
agora, vamos supor,
a gente está em ano de eleição.
Ano de eleição
é sempre um ano ruim
para e-mail,
porque os filtros
ficam muito mais sensíveis
a palavras,
a tudo,
a tudo,
entendeu?
Então, assim,
a gente sempre sabe, né?
Eu já passei,
a gente já passou
por três aneições
com a Power Tic, né?
Assim, de...
Então, assim,
a gente sabe
que é uma época
que cai muita
abertura,
muita reclamação
de spam, né?
Então,
as pessoas
ficam mais também,
assim,
o filtro das pessoas
ficam pior,
mas os filtros
dos sistemas
ficam piores também.
Então,
é uma época ruim
para quem vende,
para quem depende
de venda,
por exemplo,
as redes sociais também,
não entrega a mesma coisa.
É só vocês olharem
anos anteriores,
assim,
nessa época,
o pessoal que trabalha
com marketing,
eles sempre vão reclamar,
pô,
não está a mesma coisa,
não está a mesma coisa,
sempre na eleição muda.
Então,
é um ano complicado
para a gente poder fazer
qualquer tipo
dessa coisa,
assim, né?
Tentar melhorar
o máximo possível,
mas entender que
esse não é o melhor momento,
né?
Espera passar,
né?
E aí,
aí já é outros,
são outros 500 aí, né?
Mas a gente...
Também com a questão
do aumento dos fake news
também, né?
Aí pronto,
aí que...
Porque assim,
às vezes assim...
O WhatsApp antes
você podia mandar
não sei quantos,
agora diminuiu para cinco,
por quê?
Por causa dos fake news,
que fake e mais...
Por exemplo,
teve um cliente nosso
que ele usava nos links
as palavras...
Ele fazia clipping,
que chama,
então ele pegava
várias notícias,
né?
E encaminhava.
Então,
ao longo do texto dele,
ele pegava notícias
de site A e site B,
sites que são
inimigos,
vamos dizer assim.
Para falar,
ó,
esse aqui falou isso,
esse aqui mostrou dessa maneira,
chegou uma hora
que ele foi bloqueado,
assim,
ele foi bloqueado
só porque ele
referenciou o outro site,
entendeu?
Então, assim,
independente do que
que ele escreveu,
ele só por ter...
Ele podia estar falando assim,
ó,
isso aqui é a maior mentira
do mundo,
ou concordando,
isso aqui é a maior mentira
do mundo.
A questão não era nem essa,
a questão era só
de ter o link ali.
Então, assim,
a gente...
nas consultorias a gente percebe
que, assim,
hoje você tem que ficar
muito esperto
com o que você fala,
com o que você faz,
a época que você faz isso,
tem que olhar mesmo
a parte política,
mesmo quem não gosta,
você tem que...
Porque, assim,
interfere em tudo,
em tudo, né?
Nesse caso, por exemplo,
você é um jornalista
que ele fazia clipping,
né?
E no clipping dele
pegou o cara,
o cara começou a diminuir,
diminuir, diminuir.
Aí você vai olhar, assim,
a gente foi testando,
e alguns provedores,
alguns sistemas
mandam o retorno.
E no retorno
estava marcando lá, né?
Que caiu na parte
de fake news, né?
Ele falou assim,
aonde que está, né?
Assim, o que que ele...
Como que ele fala, então?
Porque a questão não foi
nem ele falando bem
ou falando mal,
foi só o fato de ter falado, né?
E no caso dele
era ruim isso aí, né?
Então, assim,
tem que ficar atento, pessoal.
Hoje em dia,
essa época nossa
está difícil, viu?
Luiz, mas...
Luiz, mas...
Banco, financeira,
esses caras,
eles têm um esquema
muito pesado
ou eles subornam
os provedores?
Porque, porra,
eu fico vendo aqui,
tem a época
que eu começo a receber
e-mail de banco,
pan, pan é o campeão,
um préstimo aí,
eu vou lá,
coloco spam,
coloco tudo
e ele continua vindo
para o mercado.
Continua mandando.
Qual é o segredo
desses caras?
Então,
tem alguns custódios
que eu já trabalhei
que eles fazem
rodízio de SMTP.
Eles ficam,
cada hora,
mandam de um lugar.
Entendeu?
É o que eu imaginei,
IP,
deve ser zilhões
de IPs também, né?
A gente trabalhou
com uma fintech,
cara,
que assim,
tinha uma menina lá,
não esqueça que era menina,
não lembro não dela.
Cara,
aquela menina,
cara,
o que eu admirava
ela pelo trabalho dela,
porque assim,
ela sabia,
ela tinha um controle,
de qual foi a última vez,
qual foi a última SMTP
que ela falou com você.
Então,
ela falava uma ou duas vezes
com você,
depois ela mudava você
de SMTP.
Então,
assim,
eles tinham vários
Maltics,
né?
e ela segmentava os caras
em grupos diferentes,
ela crava tag,
crava campo,
e sabia que,
ó,
essa lista vai sair,
essa lista aqui,
ó,
vai sair desse Maltic aqui
que tá com uma configuração tal.
Então,
cara,
assim,
ali ia falar pra você,
viu,
pra poder conseguir
ter uma taxa boa
de abertura,
porque o povo
marcava spam,
entendeu?
Então,
assim,
eles mudam o domínio,
eles fazem uma,
eles fazem uma série
de truques aí,
né?
Pra conseguir,
pra conseguir burlar,
né?
Porque,
aqui é uma fintech,
mas pro Google
o cara não é nada,
entendeu?
E ele vai bloquear,
entendeu?
Então,
os caras tinham que dar
uma rebolada.
Até as empresas grandes
tem que dar uma reboladinha ali
pra poder conseguir
entregar o conteúdo deles.
Por falar em spam,
uma coisa que não tem nada a ver
com o Maltic,
mas eu tenho lá,
tenho dois Instagram.
um deles é do consultório,
né?
E lá eu deixei o nome do WhatsApp.
Só que eu vivo recebendo
mensagem no WhatsApp,
ah,
eu te achei no Instagram,
não sei o quê,
não sei o quê,
e aí eu não quero
ficar recebendo isso, né?
Aí eu tava pensando
em fazer aquele cartão
interativo
e deixar o link lá.
Será que isso resolve?
Porque eu não sei,
as pessoas devem ter,
devem usar aqueles programinhas,
né?
Que pegam os contatos
do Instagram e tal.
Aí se eu deixar
o link
ajuda, né?
Ou faz o que o pessoal faz,
eu crio um outro número aí
pra deixar lá,
pra dar uma filtrada,
entendeu?
Pra ver o que a pessoa fala, né?
Se o paciente
quer entrar em contato,
ele vai olhar lá, né?
O número que tem e tal,
e...
Aí se eu colocar
qualquer número,
não vai entrar,
não vai entrar em contato
comigo, né?
Mas aí vem um monte
de gente,
principalmente marketing digital, né?
Ai, doutora,
não sei o quê,
não sei o quê,
não sei o quê.
Quase todo dia tem mensagem.
Eu recebo quatro dias
também no Instagram,
eu posto foto de uma menina,
eu posto foto de bobeira,
assim, sabe?
E todo dia,
todo dia tem mensagem lá
de...
Cara, não quero marketing,
não quero,
tô cansado de marketing.
Só que no WhatsApp
do consultório, sim.
Ainda não oferecendo
o malte pra mim,
eu tô esperando o dia
que alguém vai oferecer
o malte pra mim.
Esse dia,
eu vou falar,
esse dia foi louco,
né?
Beleza.
Pessoal,
vou fechar aqui
e a gente continua
na próxima sala
daqui há cinco minutinhos,
tá bom?
Beleza.
Beleza.
Até daqui a pouquinho.
Até.
