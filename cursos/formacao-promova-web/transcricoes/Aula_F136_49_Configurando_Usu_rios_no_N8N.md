---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F136"
message_id: 138
tamanho_mb: 98.59
atualizado: 2026-10-19
---

# #F136 49. Configurando Usuários no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `98.59 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:23] Pessoal, eu vou gravar para vocês aqui esse vídeo separado, que é o seguinte, o N8N, vocês vão poder utilizar ele no modo multi-usuário, só que é importante entender aqui pessoal, duas coisas, na versão self-host dele, você vai poder usar os usuários como silos, então ele vai separar totalmente um usuário de um do outro,
[00:23 - 00:46] então não imaginem que você vai ter uma instalação onde você vai ter dois usuários compartilhando as mesmas coisas, não, cada usuário que entrar vai ter um N8N novinho ali para ele, ele não vê o workflow do outro, ele não vê credencial do outro, então é a maneira que eles encontraram de evitar da galera poder fazer até mesmo ali um SaaS, fazer um sistema mais completo, tá?
[00:47 - 01:01] Na versão SaaS deles, se você for usar o N8N lá com o próprio N8N, lá eles permitem que você compartilhe credencial, compartilhe um workflow de um usuário para o outro, mas na versão self-host, esse recurso, ele é desabilitado.
[01:01 - 01:10] E para você poder habilitar pessoal, múltiplos usuários do N8N, tem que preencher aqui as variáveis de SMTP, é um pré-requisito.
[01:11 - 01:30] E aqui pessoal, eu tenho que lembrar vocês, lá do curso do Malti, que a gente conversou, sobre vocês, os provedores não estarem mais permitindo o uso de SMTP, está cada vez mais comum, lá em 2022 houve um consórcio ali dos provedores que juntaram ali e colocaram,
[01:30 - 01:33] a partir de agora é bloqueado, o DigitalOcean principalmente.
[01:34 - 01:43] Porém pessoal, no curso, eu passei para vocês usarem o SendGrid, não só porque ele é o mais popular e com certeza é um dos melhores serviços que tem de e-mail,
[01:44 - 01:50] mas porque ele tem uma parceria, tanto com o Hatchner, tanto com o DigitalOcean, para que ele por padrão seja desbloqueado.
[01:52 - 01:58] Então o padrão é esse, está todo mundo bloqueado menos o SendGrid, por isso que o SendGrid faz uma validação.
[01:58 - 02:02] Para o cara poder usar o SendGrid, ele já passa para uma validação.
[02:02 - 02:09] Então não tem como o cara estar errado e usar o SendGrid, então o provedor calculou dessa maneira.
[02:09 - 02:12] Se está usando esse serviço aqui, significa que passou por uma validação lá.
[02:12 - 02:19] E passa mesmo pessoal, lá no curso de SMTP eu expliquei para vocês como é que vocês fazem ali para poder configurar o SendGrid.
[02:21 - 02:26] Então pessoal, vocês ficam nesse dilema, para habilitar o recurso eu vou ter que ter um SMTP.
[02:26 - 02:28] O provedor bloqueia SMTP.
[02:29 - 02:38] Se você está na Hatchner ou no DigitalOcean e for usar o SendGrid, ok, a chance disso aqui funcionar com os dados do SendGrid são grandes, tá bom?
[02:38 - 02:42] Mas é sempre bom ficar atento em relação a isso daí, tá?
[02:43 - 02:44] E aí pessoal, o que eu fiz?
[02:44 - 02:53] Eu criei para vocês um serviço que já está desde o curso antigo aqui, que é esse daqui ó, SMTP to HTTP.
[02:54 - 03:05] Então como os provedores bloqueiam o envio de e-mail para fora, esse serviço aqui vai rodar no seu Swarm e o seu NHN vai mandar um e-mail para esse serviço no seu Swarm.
[03:05 - 03:10] Esse serviço vai converter esse e-mail e enviar um webhook dele.
[03:11 - 03:18] Então assim pessoal, fica mais fácil para vocês, porque eu consigo blurlar esse firewall.
[03:19 - 03:25] Então eu consigo pegar um e-mail de dentro do meu Swarm, que não tem firewall nenhum ali dentro do meu Swarm,
[03:25 - 03:32] encaminho do NHN para esse serviço, converto para um webhook e encaminho para um endereço.
[03:32 - 03:40] Eu vou deixar para vocês pessoal esse stackzinho aqui ó, SMTP to HTTP e pode ver que ele é um stack bem simples mesmo, tá?
[03:40 - 03:49] A única coisa que vocês vão mudar aqui é o seguinte pessoal, pode ver que no entry point dele, ele vai ter aqui ó, o comandinho que vai iniciar o servidor.
[03:50 - 04:01] Você pode passar um usuário e uma senha, só se você quiser pessoal, você não vai expor porta nenhuma aqui, não tem como externamente acessar esse sistema aqui, tá bom?
[04:02 - 04:06] Então você poderia até deixar aqui esse user e senha sem problema nenhum, tá?
[04:06 - 04:08] Porque ele não está exposto.
[04:09 - 04:11] E pessoal, vai ter um parâmetro aqui ó, que é o webhook.
[04:11 - 04:16] É esse endereço aqui ó, que vai receber o webhook.
[04:16 - 04:21] É esse endereço aqui que vai receber esse post que esse sistema vai fazer.
[04:21 - 04:27] E aí nesse webhook você cria lá um workflow, eu vou até dar para vocês aqui um workflow de exemplo, tá?
[04:28 - 04:29] Para que vocês possam importar aí.
[04:30 - 04:35] Mas o mais importante pessoal, é o seguinte, esse endereço aqui ó, ele funciona, ele é um webhook válido.
[04:35 - 04:40] Então se você não mexer nada aqui, você vai conseguir habilitar o SMTP.
[04:40 - 04:46] Só que nesse caso pessoal, é uma cortesia da Promovweb e você vai receber o e-mail com o meu remetente.
[04:47 - 04:47] Tá?
[04:47 - 04:51] Então quando você for fazer um login no MyNetChain, quando você apertar uma opção lá de esquecer a senha,
[04:51 - 04:55] ele vai enviar pelo servidor aqui da Promovweb esse e-mail para você, tá bom?
[04:55 - 05:02] Eu sei que muitos de vocês preferem ter o próprio e-mail, por isso que eu vou oferecer para vocês aqui esse workflow,
[05:02 - 05:04] para você poder configurar da sua maneira aí.
[05:04 - 05:08] Configurado da sua maneira, usou o seu serviço, o serviço que você queira utilizar,
[05:08 - 05:13] é só você vir aqui e mudar esse endereço e colocar aí o endereço do seu workflow,
[05:13 - 05:18] o endereço do seu webhook, do seu NHN, para poder fazer isso daí, tá bom?
[05:19 - 05:23] Então o padrão que está aqui, do jeitinho que está aqui, já funciona.
[05:23 - 05:26] Se você está marinheiro de primeira viagem,
[05:26 - 05:29] Luiz, acabei de entrar no curso, eu estou aqui fazendo agora a primeira vez,
[05:30 - 05:32] usa esse pessoal, usa esse que vai ser mais fácil para você.
[05:33 - 05:39] Lá na frente, depois de um tempo, você vai conseguir usar o TapBot, o NHN, o Chatute, beleza.
[05:39 - 05:42] Aí sim você pode vir aqui e configurar o seu, tá bom?
[05:42 - 05:47] Mas eu recomendo para facilitar a sua vida, usa esse que eu ofereci para vocês de cortesia aqui,
[05:47 - 05:50] que pelo menos agora vai funcionar.
[05:50 - 05:53] Vai vir com o meu arremetente? Vai, mas não tem problema, pessoal.
[05:53 - 05:55] Depois vocês gastam um tempinho aí e muda, tá?
[05:56 - 05:59] Eu estou aqui tirando um montão de pedrinha do caminho de vocês, tá?
[06:00 - 06:01] Então pessoal, o que eu vou fazer aqui?
[06:01 - 06:03] Eu vou copiar esse stack do jeitinho que ele está aqui
[06:03 - 06:06] e eu vou colar lá no meu Swarm.
[06:06 - 06:08] Eu vou criar esse serviço no meu Swarm.
[06:09 - 06:12] Eu vou clicar aqui e eu vou colar.
[06:12 - 06:14] SMTP to HTTP.
[06:15 - 06:16] Eu vou copiar o nome dele, né?
[06:16 - 06:17] E eu vou usar esse nome aqui.
[06:18 - 06:21] Então pessoal, agora, todos os sistemas que eu for configurar,
[06:21 - 06:24] fora o Maltic, pessoal, não usem no Maltic isso, tá?
[06:25 - 06:26] Isso aqui é fora o Maltic.
[06:26 - 06:29] No Maltic eu tenho que ir direto mesmo lá para o SMTP.
[06:29 - 06:31] Mas fora o Maltic,
[06:32 - 06:33] Typebot, Chatute,
[06:34 - 06:35] agora aqui o NHN,
[06:35 - 06:39] vocês vão poder utilizar esse serviço aqui para rotear os seus e-mails, tá?
[06:39 - 06:41] Então eu vou lançar ele aqui no meu Swarm.
[06:42 - 06:44] Ele vai baixar lá a imagem.
[06:45 - 06:48] É uma imagem gratuita que eu deixei para vocês lá do meu Docker Hub, tá bom?
[06:49 - 06:51] E eu vou poder vir aqui no meu NHN, pessoal.
[06:51 - 06:52] Agora que eu já estou rodando ele,
[06:53 - 06:54] eu vou poder vir aqui no meu NHN
[06:54 - 06:56] e eu deixei para vocês com padrão aqui,
[06:56 - 06:58] já as informações.
[06:59 - 07:04] Então eu configurei o meu NHN aqui como SMTP.
[07:04 - 07:05] Por enquanto, pessoal,
[07:05 - 07:09] o NHN só vai fazer envio de e-mail por SMTP.
[07:09 - 07:10] Essa é a alimentação.
[07:10 - 07:12] O meu sonho é um dia vir aqui e poder escrever
[07:12 - 07:15] SendGrid, Amazon 6, Elastic e-mail.
[07:16 - 07:17] Ele poder fazer envio por API.
[07:18 - 07:18] Mas por enquanto não.
[07:18 - 07:20] Por enquanto é pelo protocolo SMTP.
[07:21 - 07:22] E é esse aí o problema, né?
[07:23 - 07:25] Já deixei o host para você com o nome do serviço.
[07:26 - 07:26] Então olha lá.
[07:27 - 07:28] O nome do meu serviço aqui,
[07:28 - 07:29] o nome do meu sistema,
[07:29 - 07:30] opa,
[07:30 - 07:32] é o SMTP2HTP, ó.
[07:35 - 07:36] É o nomezinho que está aqui, ó.
[07:36 - 07:38] Então está prontinho para vocês.
[07:38 - 07:41] Caso você tenha customizado lá o usuário e a senha,
[07:41 - 07:43] é só você vir aqui e colocar o usuário e senha
[07:43 - 07:47] que você definiu lá no stack do SMTP2HTP.
[07:47 - 07:49] Se você não mudou nada,
[07:49 - 07:50] é esse user e senha aqui.
[07:51 - 07:51] Está tudo certo.
[07:52 - 07:53] O remetente, pessoal,
[07:53 - 07:54] a mesma coisa, tá?
[07:54 - 07:56] Então como você está usando o meu workflow lá,
[07:57 - 07:58] você tem que pôr o remetente como
[07:58 - 08:00] contato arroba promovoe.com.
[08:01 - 08:03] Assim que você customizar o seu workflow
[08:03 - 08:05] ou se você não for utilizar esse sistema,
[08:05 - 08:07] você vai pôr direto aqui os dados
[08:07 - 08:09] do SendGrid, por exemplo,
[08:09 - 08:11] você põe aí o seu remetente, tá?
[08:11 - 08:14] E no caso do SMTP2HTP, pessoal,
[08:14 - 08:16] o SMTP-SSL é igual a Faust.
[08:16 - 08:18] Eu uso a porta 25 internamente mesmo,
[08:19 - 08:21] não preciso fazer nada demais em relação a isso daí, tá?
[08:21 - 08:23] Eu vou gravar um vídeo mostrando para vocês
[08:23 - 08:27] como utilizar o SendGrid aqui no lugar disso daqui, tá?
[08:27 - 08:29] Mas você que é iniciante,
[08:29 - 08:30] está começando agora,
[08:30 - 08:31] dando seus primeiros passos,
[08:32 - 08:34] eu acho que essa daqui é a melhor opção para você.
[08:35 - 08:37] Pelo menos você vai conseguir usar o NHN
[08:37 - 08:39] com múltiplo usuário
[08:39 - 08:40] para o seu primeiro projeto.
[08:40 - 08:42] Depois que você configurou tudo,
[08:43 - 08:44] você vem e customiza.
[08:44 - 08:46] Pessoal, vamos diminuir a curva de aprendizado,
[08:46 - 08:48] vamos facilitar a vida de vocês, tá?
[08:49 - 08:51] Vamos deixar, usa aquele padrão que eu dei para vocês ali,
[08:52 - 08:53] usa aquele workflow lá meu,
[08:53 - 08:54] vocês vão receber os e-mails,
[08:54 - 08:57] a minha infra que é realmente capaz de mandar um e-mail para vocês, tá?
[08:57 - 08:59] E resolvido.
[08:59 - 09:01] Luiz, eu quero usar isso daqui.
[09:01 - 09:03] Aí, pessoal, vem aqui e dedica um tempo.
[09:04 - 09:06] Vem aqui e dedica um tempo para configurar o seu workflow.
[09:06 - 09:07] Eu vou deixar para vocês aqui,
[09:07 - 09:09] tanto o stack quanto o workflow,
[09:09 - 09:12] para que vocês possam importar um workflow com dois nodezinhos,
[09:12 - 09:13] só é bem simples mesmo,
[09:13 - 09:15] para que vocês possam usar de exemplo.
[09:16 - 09:17] Mas o mais importante é,
[09:17 - 09:19] lançou o stack do serviço lá,
[09:19 - 09:20] colocou as informações aqui,
[09:21 - 09:22] vai funcionar, tá?
[09:22 - 09:24] Eu vou receber esse e-mail seu
[09:24 - 09:26] e eu vou enviar esse e-mail para você
[09:26 - 09:28] e aí você vai conseguir burlar
[09:28 - 09:30] todos esses bloqueios aí de VPS, tá bom, pessoal?
[09:31 - 09:32] Totalmente opcional,
[09:32 - 09:34] só para quem quer utilizar aqui
[09:34 - 09:36] a opção de múltiplos usuários.
[09:36 - 09:39] Se você não quer usar a opção de múltiplos usuários,
[09:39 - 09:40] não precisa fazer nada disso, tá, pessoal?
[09:41 - 09:42] Então, fica a dica para vocês aí.
[09:43 - 09:45] Agora vocês vão poder fazer o deploy da NATIA no seu servidor
[09:45 - 09:48] com a opção de múltiplos usuários habilitado.

---

## 📄 Transcrição Integral Contínua

Pessoal, eu vou gravar para vocês aqui esse vídeo separado, que é o seguinte, o N8N, vocês vão poder utilizar ele no modo multi-usuário, só que é importante entender aqui pessoal, duas coisas, na versão self-host dele, você vai poder usar os usuários como silos, então ele vai separar totalmente um usuário de um do outro,
então não imaginem que você vai ter uma instalação onde você vai ter dois usuários compartilhando as mesmas coisas, não, cada usuário que entrar vai ter um N8N novinho ali para ele, ele não vê o workflow do outro, ele não vê credencial do outro, então é a maneira que eles encontraram de evitar da galera poder fazer até mesmo ali um SaaS, fazer um sistema mais completo, tá?
Na versão SaaS deles, se você for usar o N8N lá com o próprio N8N, lá eles permitem que você compartilhe credencial, compartilhe um workflow de um usuário para o outro, mas na versão self-host, esse recurso, ele é desabilitado.
E para você poder habilitar pessoal, múltiplos usuários do N8N, tem que preencher aqui as variáveis de SMTP, é um pré-requisito.
E aqui pessoal, eu tenho que lembrar vocês, lá do curso do Malti, que a gente conversou, sobre vocês, os provedores não estarem mais permitindo o uso de SMTP, está cada vez mais comum, lá em 2022 houve um consórcio ali dos provedores que juntaram ali e colocaram,
a partir de agora é bloqueado, o DigitalOcean principalmente.
Porém pessoal, no curso, eu passei para vocês usarem o SendGrid, não só porque ele é o mais popular e com certeza é um dos melhores serviços que tem de e-mail,
mas porque ele tem uma parceria, tanto com o Hatchner, tanto com o DigitalOcean, para que ele por padrão seja desbloqueado.
Então o padrão é esse, está todo mundo bloqueado menos o SendGrid, por isso que o SendGrid faz uma validação.
Para o cara poder usar o SendGrid, ele já passa para uma validação.
Então não tem como o cara estar errado e usar o SendGrid, então o provedor calculou dessa maneira.
Se está usando esse serviço aqui, significa que passou por uma validação lá.
E passa mesmo pessoal, lá no curso de SMTP eu expliquei para vocês como é que vocês fazem ali para poder configurar o SendGrid.
Então pessoal, vocês ficam nesse dilema, para habilitar o recurso eu vou ter que ter um SMTP.
O provedor bloqueia SMTP.
Se você está na Hatchner ou no DigitalOcean e for usar o SendGrid, ok, a chance disso aqui funcionar com os dados do SendGrid são grandes, tá bom?
Mas é sempre bom ficar atento em relação a isso daí, tá?
E aí pessoal, o que eu fiz?
Eu criei para vocês um serviço que já está desde o curso antigo aqui, que é esse daqui ó, SMTP to HTTP.
Então como os provedores bloqueiam o envio de e-mail para fora, esse serviço aqui vai rodar no seu Swarm e o seu NHN vai mandar um e-mail para esse serviço no seu Swarm.
Esse serviço vai converter esse e-mail e enviar um webhook dele.
Então assim pessoal, fica mais fácil para vocês, porque eu consigo blurlar esse firewall.
Então eu consigo pegar um e-mail de dentro do meu Swarm, que não tem firewall nenhum ali dentro do meu Swarm,
encaminho do NHN para esse serviço, converto para um webhook e encaminho para um endereço.
Eu vou deixar para vocês pessoal esse stackzinho aqui ó, SMTP to HTTP e pode ver que ele é um stack bem simples mesmo, tá?
A única coisa que vocês vão mudar aqui é o seguinte pessoal, pode ver que no entry point dele, ele vai ter aqui ó, o comandinho que vai iniciar o servidor.
Você pode passar um usuário e uma senha, só se você quiser pessoal, você não vai expor porta nenhuma aqui, não tem como externamente acessar esse sistema aqui, tá bom?
Então você poderia até deixar aqui esse user e senha sem problema nenhum, tá?
Porque ele não está exposto.
E pessoal, vai ter um parâmetro aqui ó, que é o webhook.
É esse endereço aqui ó, que vai receber o webhook.
É esse endereço aqui que vai receber esse post que esse sistema vai fazer.
E aí nesse webhook você cria lá um workflow, eu vou até dar para vocês aqui um workflow de exemplo, tá?
Para que vocês possam importar aí.
Mas o mais importante pessoal, é o seguinte, esse endereço aqui ó, ele funciona, ele é um webhook válido.
Então se você não mexer nada aqui, você vai conseguir habilitar o SMTP.
Só que nesse caso pessoal, é uma cortesia da Promovweb e você vai receber o e-mail com o meu remetente.
Tá?
Então quando você for fazer um login no MyNetChain, quando você apertar uma opção lá de esquecer a senha,
ele vai enviar pelo servidor aqui da Promovweb esse e-mail para você, tá bom?
Eu sei que muitos de vocês preferem ter o próprio e-mail, por isso que eu vou oferecer para vocês aqui esse workflow,
para você poder configurar da sua maneira aí.
Configurado da sua maneira, usou o seu serviço, o serviço que você queira utilizar,
é só você vir aqui e mudar esse endereço e colocar aí o endereço do seu workflow,
o endereço do seu webhook, do seu NHN, para poder fazer isso daí, tá bom?
Então o padrão que está aqui, do jeitinho que está aqui, já funciona.
Se você está marinheiro de primeira viagem,
Luiz, acabei de entrar no curso, eu estou aqui fazendo agora a primeira vez,
usa esse pessoal, usa esse que vai ser mais fácil para você.
Lá na frente, depois de um tempo, você vai conseguir usar o TapBot, o NHN, o Chatute, beleza.
Aí sim você pode vir aqui e configurar o seu, tá bom?
Mas eu recomendo para facilitar a sua vida, usa esse que eu ofereci para vocês de cortesia aqui,
que pelo menos agora vai funcionar.
Vai vir com o meu arremetente? Vai, mas não tem problema, pessoal.
Depois vocês gastam um tempinho aí e muda, tá?
Eu estou aqui tirando um montão de pedrinha do caminho de vocês, tá?
Então pessoal, o que eu vou fazer aqui?
Eu vou copiar esse stack do jeitinho que ele está aqui
e eu vou colar lá no meu Swarm.
Eu vou criar esse serviço no meu Swarm.
Eu vou clicar aqui e eu vou colar.
SMTP to HTTP.
Eu vou copiar o nome dele, né?
E eu vou usar esse nome aqui.
Então pessoal, agora, todos os sistemas que eu for configurar,
fora o Maltic, pessoal, não usem no Maltic isso, tá?
Isso aqui é fora o Maltic.
No Maltic eu tenho que ir direto mesmo lá para o SMTP.
Mas fora o Maltic,
Typebot, Chatute,
agora aqui o NHN,
vocês vão poder utilizar esse serviço aqui para rotear os seus e-mails, tá?
Então eu vou lançar ele aqui no meu Swarm.
Ele vai baixar lá a imagem.
É uma imagem gratuita que eu deixei para vocês lá do meu Docker Hub, tá bom?
E eu vou poder vir aqui no meu NHN, pessoal.
Agora que eu já estou rodando ele,
eu vou poder vir aqui no meu NHN
e eu deixei para vocês com padrão aqui,
já as informações.
Então eu configurei o meu NHN aqui como SMTP.
Por enquanto, pessoal,
o NHN só vai fazer envio de e-mail por SMTP.
Essa é a alimentação.
O meu sonho é um dia vir aqui e poder escrever
SendGrid, Amazon 6, Elastic e-mail.
Ele poder fazer envio por API.
Mas por enquanto não.
Por enquanto é pelo protocolo SMTP.
E é esse aí o problema, né?
Já deixei o host para você com o nome do serviço.
Então olha lá.
O nome do meu serviço aqui,
o nome do meu sistema,
opa,
é o SMTP2HTP, ó.
É o nomezinho que está aqui, ó.
Então está prontinho para vocês.
Caso você tenha customizado lá o usuário e a senha,
é só você vir aqui e colocar o usuário e senha
que você definiu lá no stack do SMTP2HTP.
Se você não mudou nada,
é esse user e senha aqui.
Está tudo certo.
O remetente, pessoal,
a mesma coisa, tá?
Então como você está usando o meu workflow lá,
você tem que pôr o remetente como
contato arroba promovoe.com.
Assim que você customizar o seu workflow
ou se você não for utilizar esse sistema,
você vai pôr direto aqui os dados
do SendGrid, por exemplo,
você põe aí o seu remetente, tá?
E no caso do SMTP2HTP, pessoal,
o SMTP-SSL é igual a Faust.
Eu uso a porta 25 internamente mesmo,
não preciso fazer nada demais em relação a isso daí, tá?
Eu vou gravar um vídeo mostrando para vocês
como utilizar o SendGrid aqui no lugar disso daqui, tá?
Mas você que é iniciante,
está começando agora,
dando seus primeiros passos,
eu acho que essa daqui é a melhor opção para você.
Pelo menos você vai conseguir usar o NHN
com múltiplo usuário
para o seu primeiro projeto.
Depois que você configurou tudo,
você vem e customiza.
Pessoal, vamos diminuir a curva de aprendizado,
vamos facilitar a vida de vocês, tá?
Vamos deixar, usa aquele padrão que eu dei para vocês ali,
usa aquele workflow lá meu,
vocês vão receber os e-mails,
a minha infra que é realmente capaz de mandar um e-mail para vocês, tá?
E resolvido.
Luiz, eu quero usar isso daqui.
Aí, pessoal, vem aqui e dedica um tempo.
Vem aqui e dedica um tempo para configurar o seu workflow.
Eu vou deixar para vocês aqui,
tanto o stack quanto o workflow,
para que vocês possam importar um workflow com dois nodezinhos,
só é bem simples mesmo,
para que vocês possam usar de exemplo.
Mas o mais importante é,
lançou o stack do serviço lá,
colocou as informações aqui,
vai funcionar, tá?
Eu vou receber esse e-mail seu
e eu vou enviar esse e-mail para você
e aí você vai conseguir burlar
todos esses bloqueios aí de VPS, tá bom, pessoal?
Totalmente opcional,
só para quem quer utilizar aqui
a opção de múltiplos usuários.
Se você não quer usar a opção de múltiplos usuários,
não precisa fazer nada disso, tá, pessoal?
Então, fica a dica para vocês aí.
Agora vocês vão poder fazer o deploy da NATIA no seu servidor
com a opção de múltiplos usuários habilitado.
