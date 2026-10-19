---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F002"
message_id: 4
tamanho_mb: 308.98
atualizado: 2026-10-19
---

# #F002 02. Primeiros Passos na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `308.98 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, então eu estou aqui no painel da Hetzner, então falei para vocês, aí pessoal, cria sua conta, você vai passar por uma aprovação, envia os documentos, tudo, configura a autenticação em duas etapas, eu vou deixar aqui na aula para vocês um curso completo de Hetzner, aqui nesse módulo eu vou mostrar para vocês na prática, mas é muito focado aqui para vocês terem uma VPS rodando, nesse vídeo que eu vou deixar aqui pessoal no nosso canal no YouTube, é um curso completo mesmo,
[00:29 - 00:36] eu vou deixar aqui para vocês assistirem, recomendo que vocês façam para você poder conhecer a Hetzner como um todo, tá bom?
[00:37 - 00:59] Pessoal, aqui como todo provedor de VPS, a Hetzner ela é baseada em projeto, então a primeira coisa que você vai fazer é vir aqui criar um projeto, um projeto pessoal pode ser um cliente seu, pode ser um grupo de clientes, se você trabalha para você mesmo, para a sua própria empresa, então pode ser um departamento da sua empresa, então eu vou ter aqui o cliente A, o cliente B, ou é o marketing e o
[00:59 - 01:12] financeiro, então a ideia de projeto é você poder agrupar ali as suas máquinas, agrupar as suas VPS para que não fique bagunçado, então hoje em dia todo grande provedor vai oferecer para vocês conceito de projeto, tá?
[01:13 - 01:23] Então eu vou criar aqui o meu curso Docker, esse meu projeto aqui de curso de Docker, e assim que eu abro o meu projeto pessoal, eu vou ter aqui as opções, né?
[01:23 - 01:34] E pode ver que logo de cara, ele já vem aqui ó, e fala para mim assim, você quer adicionar um serviço, eu tenho aqui snapshot, backup, placement group, IP primário, né?
[01:35 - 01:43] A primeira coisa que você vai fazer pessoal, quando você entrar aqui na Hetzner, quando você começar um novo projeto, é você alocar recurso, tá?
[01:43 - 01:55] Então alocar recurso significa você separar já algumas coisas que você vai utilizar na sua VPS, a Hetzner, a DigitalOcean, elas permitem que vocês aloquem esses recursos, tá?
[01:55 - 02:03] Isso aí é muito bom pessoal, muito bom mesmo, por isso que eu escolhi esses dois provedores aqui para o nosso curso, tanto a Hetzner quanto o DigitalOcean,
[02:03 - 02:14] porque em termos, não estou nem falando pessoal, em termos de serviço, porque os dois são iguais, são provedores que não precisam de apresentação, são empresas de ponta na área de tecnologia.
[02:15 - 02:20] A questão é pessoal, o que elas oferecem para você, para que você possa resolver os seus problemas?
[02:20 - 02:28] Que a empresa lá é boa, eu sei, eu quero saber o que eu posso fazer com ela, até onde a minha pode ir utilizando ela, essa é a pergunta que você tem que fazer pessoal,
[02:28 - 02:37] isso que é o mais importante aqui para vocês, então até onde vocês conseguem chegar? Com a DigitalOcean, com a Hetzner, e vocês vão muito longe com essas duas empresas, tá?
[02:38 - 02:46] Então aqui na Hetzner pessoal, o primeiro ponto que eu acho interessante vocês fazerem, aqui ainda nessa aba de servidores, é você criar um IP primário.
[02:47 - 02:53] Então eu vou clicar aqui, ele pergunta a localização, eu vou usar Ashburn, que é nos Estados Unidos.
[02:53 - 02:58] Pessoal, a Hetzner, ela fica na Europa, e ela também fica nos Estados Unidos.
[02:59 - 03:04] Para nós aqui do Brasil, é muito melhor eu acessar ela através do Brasil, para os Estados Unidos, do que eu ir até a Europa.
[03:04 - 03:07] Eu tenho um oceano a menos para passar por aí, tá?
[03:07 - 03:14] Então, todo o curso aqui eu vou basear, tanto no DigitalOcean, quanto na Hetzner, nos Estados Unidos, tá pessoal?
[03:14 - 03:16] Então para a gente aqui fica muito mais prático, tá?
[03:16 - 03:20] Então eu vou vir aqui, eu vou escolher Ashburn, tá?
[03:20 - 03:26] Eu vou criar um IPv4, e pessoal, toda vez que vocês forem criar um IP, tem que ser IPv4.
[03:27 - 03:29] Nós não vamos utilizar IPv6, tá?
[03:29 - 03:31] É muito bom ficar claro para vocês isso, tá bom?
[03:32 - 03:34] Então eu vou vir aqui pessoal, vou criar meu IPv4.
[03:35 - 03:36] Você pode nomear ele, tá?
[03:36 - 03:38] Você pode dar um nome para você.
[03:38 - 03:40] Para ele, eu vou chamar de Manager01,
[03:41 - 03:43] Porque vai ser o IP do meu Manager.
[03:44 - 03:45] E beleza, eu vou vir aqui, ó.
[03:46 - 03:49] E a Hetzner, ela alocou para mim esse IP.
[03:49 - 03:52] Ou seja, agora esse IP, pessoal, está disponível na minha conta.
[03:53 - 03:56] Então eu vou poder utilizar esse IP numa VPS.
[03:57 - 04:00] Isso aqui é bom, pessoal, porque você vai fazer uma espécie de quarentena com esse IP.
[04:00 - 04:05] Então por mais que você troque de cliente, por exemplo, você pode utilizar os mesmos IPs.
[04:05 - 04:07] IP, pessoal, ele carrega histórico.
[04:07 - 04:11] Então, às vezes, esse IP foi utilizado para enviar e-mail e está numa blacklist.
[04:12 - 04:17] Às vezes, esse IP, ele foi utilizado para fazer requisição para o Cloudflare e está num firewall do Cloudflare.
[04:18 - 04:19] Então, IP tem histórico.
[04:20 - 04:24] Por isso que é importante você usar um provedor que te permita pegar uns IPs.
[04:24 - 04:26] Você vai ficar com aqueles IPs.
[04:27 - 04:31] Então, eu particularmente uso essa estratégia porque eu tenho a consciência tranquila
[04:31 - 04:36] que eu vou oferecer um IP para um cliente que não é um IP, entre aspas, pessoal, sujo.
[04:36 - 04:40] Sujo no sentido de estar com um histórico abalado ali, de ter um histórico de spam,
[04:40 - 04:46] de ter um histórico de ter sido um bot e ele navegou pela web aí, adoidado aí,
[04:47 - 04:52] começou a raspar site e foram lá e bloquearam aquele IP, denunciaram aquele IP.
[04:52 - 04:55] Então é uma maneira que você tem, pessoal, de se resguardar também, tá?
[04:56 - 04:59] Isso aqui, ó, maravilhoso da Hetzner, tá bom?
[04:59 - 05:02] E você só precisa fazer isso, pessoal, para o seu manager.
[05:02 - 05:08] Então, no Docker, a gente vai ter a máquina manager, que é a máquina principal ali do nosso Docker.
[05:08 - 05:14] Se você utilizar uma máquina só no seu Docker, essa máquina vai ser sempre o manager.
[05:14 - 05:16] Ela é a principal, ela é a primeira.
[05:16 - 05:19] Você pode adicionar mais máquinas, que nós chamamos de workers.
[05:20 - 05:22] Mas o manager, pessoal, ele é obrigatório.
[05:22 - 05:23] O worker, ele é opcional.
[05:24 - 05:28] Então, se você usa o instalador da Promovweb, ou se você usa qualquer outro instalador,
[05:28 - 05:30] você vai sempre ter um manager.
[05:30 - 05:32] Aqui no nosso curso de Docker, você vai ter um manager.
[05:33 - 05:37] E esse IP que eu vou alocar é para eu poder colocar nesse manager específico, tá?
[05:38 - 05:42] Então, esse daqui é o primeiro ponto que eu acho interessante.
[05:42 - 05:43] Alocar o IP.
[05:44 - 05:47] Pessoal, depois você vai vir aqui, ó, em Networks,
[05:47 - 05:49] e a gente vai criar uma rede para o nosso projeto.
[05:50 - 05:51] Pessoal, é assim.
[05:51 - 05:55] Na Hetzner, eu vou poder configurar uma rede privada.
[05:56 - 05:57] Isso aqui é fantástico, pessoal.
[05:57 - 06:00] Isso aqui é muito bom para o desempenho da sua aplicação,
[06:00 - 06:03] e também é excelente para a segurança dos dados.
[06:03 - 06:05] Então, o que é uma rede privada?
[06:05 - 06:07] Existe a rede da internet,
[06:07 - 06:11] existe a rede da Hetzner, lá dos servidores da Hetzner,
[06:11 - 06:14] igual na sua casa aí, que você tem o seu celular, o seu notebook,
[06:14 - 06:16] eles estão dentro da mesma rede Wi-Fi.
[06:17 - 06:20] E dentro dessa rede, pessoal, vai ter uma subrede que é a sua.
[06:20 - 06:22] É a sua rede privada.
[06:22 - 06:25] Então, as suas aplicações, elas só vão se comunicar
[06:25 - 06:28] com quem está dentro dessa rede privada.
[06:29 - 06:31] Isso aqui, pessoal, é maravilhoso do ponto de vista de segurança
[06:31 - 06:33] e também de desempenho.
[06:33 - 06:36] Na Hetzner, você vai vir aqui em Networks, Create Network.
[06:37 - 06:40] Eu vou chamar de SuarM01, né?
[06:40 - 06:43] Ou eu vou chamar de CursoDocker.
[06:44 - 06:46] Rede CursoDocker.
[06:47 - 06:50] Você dá o nome aí do seu projeto, nome do cliente, não sei, né?
[06:51 - 06:55] E aí, pessoal, eu vou vir aqui e eu vou escolher a opção US East, tá?
[06:55 - 06:58] Que é onde está lá o meu Ashburn, né?
[06:59 - 07:01] E eu vou clicar aqui na opção Create Network.
[07:02 - 07:06] Então, agora, pessoal, eu estou aqui com a minha rede criada.
[07:06 - 07:08] Então, assim que eu for criar minha VPS,
[07:09 - 07:13] eu vou criar minha VPS, eu vou atribuir um IP que eu estou com ele agora
[07:13 - 07:15] e eu estou também com a minha rede, tá, pessoal?
[07:16 - 07:18] Isso que eu falo para vocês que é alocar recurso.
[07:18 - 07:22] Você já criou a sua rede, você já criou o seu IP.
[07:23 - 07:25] Pessoal, com dois cliques vocês fazem isso.
[07:26 - 07:30] É um item muito avançado, é um negócio muito interessante de você fazer.
[07:31 - 07:33] Vamos dizer assim, é complexo isso daqui.
[07:33 - 07:37] Olha como é que a Hetzner conseguiu transformar isso daqui em dois botões.
[07:37 - 07:40] Então, você aperta um botão novo, dá um nome e salva.
[07:40 - 07:42] Você aperta um botão novo, dá um nome e salva.
[07:43 - 07:45] E você conseguiu criar uma rede interna para a sua aplicação
[07:45 - 07:50] e conseguiu alocar um IP V4 para você, para esse IP agora ser seu.
[07:50 - 07:51] Isso aqui é maravilhoso, pessoal.
[07:52 - 07:55] Do ponto de vista técnico, é um negócio muito bom, muito bom.
[07:55 - 07:57] Seria muito difícil fazer isso aqui manualmente.
[07:58 - 07:59] Não é difícil, mas é trabalhoso.
[08:00 - 08:02] Então, olha como é que os provedores conseguiram chegar num ponto
[08:02 - 08:07] de trazer recursos avançados de uma maneira extremamente fácil para a gente.
[08:08 - 08:11] A gente tem que tirar o chapéu aqui para a Hetzner.
[08:11 - 08:13] Pessoal, voltando aqui para cima, em servers,
[08:14 - 08:17] a Hetzner, ela é um dos provedores que eu conheço,
[08:17 - 08:19] é a única que faz isso.
[08:20 - 08:22] Ela chama de Placement Group.
[08:23 - 08:23] Então, é assim, pessoal.
[08:24 - 08:27] De novo, você tem o rack lá, você vai ter a máquina
[08:27 - 08:30] onde está rodando a sua aplicação, onde está a sua VPS.
[08:30 - 08:33] É uma máquina física, é um rack, é uma grande placa-mãe
[08:33 - 08:38] onde você anexa memória, anexa CPU e anexa HD nela.
[08:38 - 08:43] Só que, pessoal, no Swarm, eu posso ter mais de uma máquina.
[08:44 - 08:44] Não é para vocês.
[08:44 - 08:46] Vocês vão ter sempre o manager, é obrigatório ter o manager,
[08:47 - 08:50] ela é a máquina principal, mas você vai ter mais máquinas.
[08:50 - 08:53] Com o Placement Group, você vai informar para a Hetzner
[08:53 - 08:58] que você quer que sempre que ela criar uma máquina nova para você,
[08:58 - 09:01] ela vai colocar essa máquina num rack diferente.
[09:02 - 09:02] Para garantir o quê?
[09:03 - 09:04] Para garantir o uptime.
[09:04 - 09:08] Porque caso aconteça daquele de um rack específico
[09:08 - 09:09] entrar em manutenção,
[09:09 - 09:12] imagina, pessoal, que todas as suas VPS
[09:12 - 09:14] estão dentro daquele rack.
[09:14 - 09:16] E aquele rack entrou em manutenção.
[09:16 - 09:18] Todas as suas VPS estão fora do ar.
[09:19 - 09:20] Enquanto tiver a manutenção ali.
[09:21 - 09:22] Então, o que a Hetzner pensou?
[09:22 - 09:25] Não, eu vou criar aqui um negócio que ela chama de Placement Group.
[09:25 - 09:30] Assim como você criar suas VPS e você informar
[09:30 - 09:33] que a sua VPS faz parte de um Placement Group,
[09:33 - 09:35] a Hetzner vai colocar, sempre que tiver uma máquina nova,
[09:36 - 09:38] ela vai colocar num outro rack.
[09:38 - 09:39] Então, se acontecer uma manutenção,
[09:40 - 09:41] vamos supor que eu tenho três máquinas.
[09:41 - 09:43] Aconteceu uma manutenção.
[09:43 - 09:46] Só aquela máquina que está naquele rack fica fora do ar.
[09:46 - 09:48] As outras continuam funcionando.
[09:48 - 09:50] Então, é um recurso muito bom.
[09:50 - 09:53] De novo, pessoal, é um recurso também avançado
[09:53 - 09:55] que os caras conseguiram transformar
[09:55 - 09:57] num botão no painel deles.
[09:57 - 09:59] Então, eu vou vir aqui e eu vou chamar aqui de
[09:59 - 10:02] Curso Docker.
[10:06 - 10:07] Placement, Curso Docker.
[10:08 - 10:11] Pessoal, o nome, vocês podem dar o nome que vocês quiserem, tá?
[10:11 - 10:13] Eu gosto de pôr o nome do recurso na frente
[10:13 - 10:14] e depois o nome do projeto.
[10:15 - 10:18] Então, ficou lá o Rede Curso Docker,
[10:18 - 10:21] Placement Curso Docker, né?
[10:21 - 10:23] Só o IP ali que eu coloquei, Manager 1,
[10:23 - 10:24] que é o nome da máquina.
[10:24 - 10:26] Mas eu poderia colocar também IP Curso Docker,
[10:26 - 10:27] não teria problema, tá?
[10:27 - 10:29] Então, pessoal, aqui eu já consegui
[10:29 - 10:31] alocar todo o recurso que eu preciso.
[10:31 - 10:33] Então, olha só para vocês verem, né?
[10:33 - 10:35] É claro que eu fiz aqui explicando,
[10:35 - 10:36] então demorou mais aqui, tá?
[10:36 - 10:38] Mas em um minuto vocês fazem isso.
[10:38 - 10:40] Um minuto vocês criam uma rede,
[10:40 - 10:41] no outro minuto vocês
[10:41 - 10:43] alocam o IP
[10:43 - 10:45] e criam o Placement Group
[10:45 - 10:47] para você ter recursos avançados
[10:47 - 10:49] na sua infraestrutura.
[10:49 - 10:51] É recurso avançado na sua infra,
[10:52 - 10:53] tá com três cliques de botão.
[10:53 - 10:55] Então, a Retner tá de parabéns nisso daqui.

---

## 📄 Transcrição Integral Contínua

Pessoal, então eu estou aqui no painel da Hetzner, então falei para vocês, aí pessoal, cria sua conta, você vai passar por uma aprovação, envia os documentos, tudo, configura a autenticação em duas etapas, eu vou deixar aqui na aula para vocês um curso completo de Hetzner, aqui nesse módulo eu vou mostrar para vocês na prática, mas é muito focado aqui para vocês terem uma VPS rodando, nesse vídeo que eu vou deixar aqui pessoal no nosso canal no YouTube, é um curso completo mesmo,
eu vou deixar aqui para vocês assistirem, recomendo que vocês façam para você poder conhecer a Hetzner como um todo, tá bom?
Pessoal, aqui como todo provedor de VPS, a Hetzner ela é baseada em projeto, então a primeira coisa que você vai fazer é vir aqui criar um projeto, um projeto pessoal pode ser um cliente seu, pode ser um grupo de clientes, se você trabalha para você mesmo, para a sua própria empresa, então pode ser um departamento da sua empresa, então eu vou ter aqui o cliente A, o cliente B, ou é o marketing e o
financeiro, então a ideia de projeto é você poder agrupar ali as suas máquinas, agrupar as suas VPS para que não fique bagunçado, então hoje em dia todo grande provedor vai oferecer para vocês conceito de projeto, tá?
Então eu vou criar aqui o meu curso Docker, esse meu projeto aqui de curso de Docker, e assim que eu abro o meu projeto pessoal, eu vou ter aqui as opções, né?
E pode ver que logo de cara, ele já vem aqui ó, e fala para mim assim, você quer adicionar um serviço, eu tenho aqui snapshot, backup, placement group, IP primário, né?
A primeira coisa que você vai fazer pessoal, quando você entrar aqui na Hetzner, quando você começar um novo projeto, é você alocar recurso, tá?
Então alocar recurso significa você separar já algumas coisas que você vai utilizar na sua VPS, a Hetzner, a DigitalOcean, elas permitem que vocês aloquem esses recursos, tá?
Isso aí é muito bom pessoal, muito bom mesmo, por isso que eu escolhi esses dois provedores aqui para o nosso curso, tanto a Hetzner quanto o DigitalOcean,
porque em termos, não estou nem falando pessoal, em termos de serviço, porque os dois são iguais, são provedores que não precisam de apresentação, são empresas de ponta na área de tecnologia.
A questão é pessoal, o que elas oferecem para você, para que você possa resolver os seus problemas?
Que a empresa lá é boa, eu sei, eu quero saber o que eu posso fazer com ela, até onde a minha pode ir utilizando ela, essa é a pergunta que você tem que fazer pessoal,
isso que é o mais importante aqui para vocês, então até onde vocês conseguem chegar? Com a DigitalOcean, com a Hetzner, e vocês vão muito longe com essas duas empresas, tá?
Então aqui na Hetzner pessoal, o primeiro ponto que eu acho interessante vocês fazerem, aqui ainda nessa aba de servidores, é você criar um IP primário.
Então eu vou clicar aqui, ele pergunta a localização, eu vou usar Ashburn, que é nos Estados Unidos.
Pessoal, a Hetzner, ela fica na Europa, e ela também fica nos Estados Unidos.
Para nós aqui do Brasil, é muito melhor eu acessar ela através do Brasil, para os Estados Unidos, do que eu ir até a Europa.
Eu tenho um oceano a menos para passar por aí, tá?
Então, todo o curso aqui eu vou basear, tanto no DigitalOcean, quanto na Hetzner, nos Estados Unidos, tá pessoal?
Então para a gente aqui fica muito mais prático, tá?
Então eu vou vir aqui, eu vou escolher Ashburn, tá?
Eu vou criar um IPv4, e pessoal, toda vez que vocês forem criar um IP, tem que ser IPv4.
Nós não vamos utilizar IPv6, tá?
É muito bom ficar claro para vocês isso, tá bom?
Então eu vou vir aqui pessoal, vou criar meu IPv4.
Você pode nomear ele, tá?
Você pode dar um nome para você.
Para ele, eu vou chamar de Manager01,
Porque vai ser o IP do meu Manager.
E beleza, eu vou vir aqui, ó.
E a Hetzner, ela alocou para mim esse IP.
Ou seja, agora esse IP, pessoal, está disponível na minha conta.
Então eu vou poder utilizar esse IP numa VPS.
Isso aqui é bom, pessoal, porque você vai fazer uma espécie de quarentena com esse IP.
Então por mais que você troque de cliente, por exemplo, você pode utilizar os mesmos IPs.
IP, pessoal, ele carrega histórico.
Então, às vezes, esse IP foi utilizado para enviar e-mail e está numa blacklist.
Às vezes, esse IP, ele foi utilizado para fazer requisição para o Cloudflare e está num firewall do Cloudflare.
Então, IP tem histórico.
Por isso que é importante você usar um provedor que te permita pegar uns IPs.
Você vai ficar com aqueles IPs.
Então, eu particularmente uso essa estratégia porque eu tenho a consciência tranquila
que eu vou oferecer um IP para um cliente que não é um IP, entre aspas, pessoal, sujo.
Sujo no sentido de estar com um histórico abalado ali, de ter um histórico de spam,
de ter um histórico de ter sido um bot e ele navegou pela web aí, adoidado aí,
começou a raspar site e foram lá e bloquearam aquele IP, denunciaram aquele IP.
Então é uma maneira que você tem, pessoal, de se resguardar também, tá?
Isso aqui, ó, maravilhoso da Hetzner, tá bom?
E você só precisa fazer isso, pessoal, para o seu manager.
Então, no Docker, a gente vai ter a máquina manager, que é a máquina principal ali do nosso Docker.
Se você utilizar uma máquina só no seu Docker, essa máquina vai ser sempre o manager.
Ela é a principal, ela é a primeira.
Você pode adicionar mais máquinas, que nós chamamos de workers.
Mas o manager, pessoal, ele é obrigatório.
O worker, ele é opcional.
Então, se você usa o instalador da Promovweb, ou se você usa qualquer outro instalador,
você vai sempre ter um manager.
Aqui no nosso curso de Docker, você vai ter um manager.
E esse IP que eu vou alocar é para eu poder colocar nesse manager específico, tá?
Então, esse daqui é o primeiro ponto que eu acho interessante.
Alocar o IP.
Pessoal, depois você vai vir aqui, ó, em Networks,
e a gente vai criar uma rede para o nosso projeto.
Pessoal, é assim.
Na Hetzner, eu vou poder configurar uma rede privada.
Isso aqui é fantástico, pessoal.
Isso aqui é muito bom para o desempenho da sua aplicação,
e também é excelente para a segurança dos dados.
Então, o que é uma rede privada?
Existe a rede da internet,
existe a rede da Hetzner, lá dos servidores da Hetzner,
igual na sua casa aí, que você tem o seu celular, o seu notebook,
eles estão dentro da mesma rede Wi-Fi.
E dentro dessa rede, pessoal, vai ter uma subrede que é a sua.
É a sua rede privada.
Então, as suas aplicações, elas só vão se comunicar
com quem está dentro dessa rede privada.
Isso aqui, pessoal, é maravilhoso do ponto de vista de segurança
e também de desempenho.
Na Hetzner, você vai vir aqui em Networks, Create Network.
Eu vou chamar de SuarM01, né?
Ou eu vou chamar de CursoDocker.
Rede CursoDocker.
Você dá o nome aí do seu projeto, nome do cliente, não sei, né?
E aí, pessoal, eu vou vir aqui e eu vou escolher a opção US East, tá?
Que é onde está lá o meu Ashburn, né?
E eu vou clicar aqui na opção Create Network.
Então, agora, pessoal, eu estou aqui com a minha rede criada.
Então, assim que eu for criar minha VPS,
eu vou criar minha VPS, eu vou atribuir um IP que eu estou com ele agora
e eu estou também com a minha rede, tá, pessoal?
Isso que eu falo para vocês que é alocar recurso.
Você já criou a sua rede, você já criou o seu IP.
Pessoal, com dois cliques vocês fazem isso.
É um item muito avançado, é um negócio muito interessante de você fazer.
Vamos dizer assim, é complexo isso daqui.
Olha como é que a Hetzner conseguiu transformar isso daqui em dois botões.
Então, você aperta um botão novo, dá um nome e salva.
Você aperta um botão novo, dá um nome e salva.
E você conseguiu criar uma rede interna para a sua aplicação
e conseguiu alocar um IP V4 para você, para esse IP agora ser seu.
Isso aqui é maravilhoso, pessoal.
Do ponto de vista técnico, é um negócio muito bom, muito bom.
Seria muito difícil fazer isso aqui manualmente.
Não é difícil, mas é trabalhoso.
Então, olha como é que os provedores conseguiram chegar num ponto
de trazer recursos avançados de uma maneira extremamente fácil para a gente.
A gente tem que tirar o chapéu aqui para a Hetzner.
Pessoal, voltando aqui para cima, em servers,
a Hetzner, ela é um dos provedores que eu conheço,
é a única que faz isso.
Ela chama de Placement Group.
Então, é assim, pessoal.
De novo, você tem o rack lá, você vai ter a máquina
onde está rodando a sua aplicação, onde está a sua VPS.
É uma máquina física, é um rack, é uma grande placa-mãe
onde você anexa memória, anexa CPU e anexa HD nela.
Só que, pessoal, no Swarm, eu posso ter mais de uma máquina.
Não é para vocês.
Vocês vão ter sempre o manager, é obrigatório ter o manager,
ela é a máquina principal, mas você vai ter mais máquinas.
Com o Placement Group, você vai informar para a Hetzner
que você quer que sempre que ela criar uma máquina nova para você,
ela vai colocar essa máquina num rack diferente.
Para garantir o quê?
Para garantir o uptime.
Porque caso aconteça daquele de um rack específico
entrar em manutenção,
imagina, pessoal, que todas as suas VPS
estão dentro daquele rack.
E aquele rack entrou em manutenção.
Todas as suas VPS estão fora do ar.
Enquanto tiver a manutenção ali.
Então, o que a Hetzner pensou?
Não, eu vou criar aqui um negócio que ela chama de Placement Group.
Assim como você criar suas VPS e você informar
que a sua VPS faz parte de um Placement Group,
a Hetzner vai colocar, sempre que tiver uma máquina nova,
ela vai colocar num outro rack.
Então, se acontecer uma manutenção,
vamos supor que eu tenho três máquinas.
Aconteceu uma manutenção.
Só aquela máquina que está naquele rack fica fora do ar.
As outras continuam funcionando.
Então, é um recurso muito bom.
De novo, pessoal, é um recurso também avançado
que os caras conseguiram transformar
num botão no painel deles.
Então, eu vou vir aqui e eu vou chamar aqui de
Curso Docker.
Placement, Curso Docker.
Pessoal, o nome, vocês podem dar o nome que vocês quiserem, tá?
Eu gosto de pôr o nome do recurso na frente
e depois o nome do projeto.
Então, ficou lá o Rede Curso Docker,
Placement Curso Docker, né?
Só o IP ali que eu coloquei, Manager 1,
que é o nome da máquina.
Mas eu poderia colocar também IP Curso Docker,
não teria problema, tá?
Então, pessoal, aqui eu já consegui
alocar todo o recurso que eu preciso.
Então, olha só para vocês verem, né?
É claro que eu fiz aqui explicando,
então demorou mais aqui, tá?
Mas em um minuto vocês fazem isso.
Um minuto vocês criam uma rede,
no outro minuto vocês
alocam o IP
e criam o Placement Group
para você ter recursos avançados
na sua infraestrutura.
É recurso avançado na sua infra,
tá com três cliques de botão.
Então, a Retner tá de parabéns nisso daqui.
