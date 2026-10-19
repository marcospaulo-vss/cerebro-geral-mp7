---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F045"
message_id: 47
tamanho_mb: 309.81
atualizado: 2026-10-19
---

# #F045 06. Definição da Imagem do Container

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `309.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, aqui na definição do serviço, então eu estou no meu serviço RMI aqui, o primeiro item indentado, então pode ver que está dentro dessa linhazinha do RMI aqui, é o image.
[00:12 - 00:19] Então ali pessoal, você vai colocar qual que é a imagem do serviço que você quer utilizar nesse serviço.
[00:19 - 00:31] A imagem do Docker pessoal, ela é o que? Ela é um composto de bibliotecas, ambiente e o código fonte geralmente compilado, para que a sua aplicação já possa ser executada.
[00:31 - 00:40] Então para quem não usa Docker, você tem que manualmente executar uma série de ações no servidor, para poder subir uma aplicação, instalar biblioteca, instalar dependência,
[00:40 - 00:45] configurar um monte de coisa no servidor, vários ajustes, arquivos de configuração e tudo mais.
[00:46 - 00:55] O Docker Swarm, o Docker no geral, ele tem essa ideia de imagem, que nada mais é pessoal, do que tudo isso já pronto, já compilado ali naquela imagem.
[00:55 - 01:05] Então quando eu subo uma imagem, essa imagem, ela foi construída rodando uma série de comandos, então ali na imagem pessoal, eu já tenho os comandos todos rodados,
[01:05 - 01:09] eu já tenho o sistema prontinho, configurado, prontinho para ser executado.
[01:09 - 01:16] Então a imagem é como se fosse esse CD, esse item que você coloca, esse disco que você coloca lá e fala assim, ó, eu quero que suba a aplicação,
[01:17 - 01:23] e aqui nessa imagem tem tudo da aplicação, está o código dela, as variáveis que ela usa, as bibliotecas que ela usa,
[01:24 - 01:30] as configurações de servidor web, as configurações, do que mais que for, está tudinho dentro daquela imagem ali, tá bom?
[01:31 - 01:33] Então é importantíssimo entender.
[01:34 - 01:39] Aqui no Docker pessoal, eu vou utilizar esse traffic barra who am I.
[01:39 - 01:42] Traffic pessoal, é a organização.
[01:42 - 01:43] Então significa o quê?
[01:43 - 01:44] Quem que é o dono da imagem?
[01:45 - 01:48] É o traffic barra o nome da imagem.
[01:48 - 01:51] Dois pontos, a versão da imagem.
[01:51 - 01:56] Então eu tenho aqui pessoal, por exemplo, o Docker Hub, que é onde ficam as imagens para Docker.
[01:57 - 02:05] Existem outros registros, né, que são esses sistemas que armazenam as imagens, mas o mais famoso e o original, vamos dizer assim, é o Docker Hub,
[02:05 - 02:09] que ele é o sistema de imagens do próprio Docker, tá bom?
[02:10 - 02:12] Aqui pessoal, vocês vão ter essa opção de tags aqui, ó.
[02:13 - 02:19] Então aqui em tags, vocês vão ter, pode ver, ó, 20 dias atrás, saiu a versão V1.10.
[02:19 - 02:23] Então aqui, ó, eu vou usar traffic barra who am I.
[02:23 - 02:25] Pode ver pessoal, que é esse endereço aqui, né, ó.
[02:26 - 02:34] Traffic barra who am I, dois pontos, V1.10, por exemplo, ó.
[02:35 - 02:41] Então eu estou utilizando a versão 1.10 da aplicação who am I do traffic.
[02:42 - 02:46] Se você for, se a gente pesquisar, por exemplo, aqui ó, vamos pesquisar aqui ó.
[02:48 - 02:50] NHN, vamos abrir o Docker Hub do NHN.
[02:52 - 02:55] Se eu abrir aqui ó, o Docker Hub do NHN, eu venho aqui em tags, tá lá ó.
[02:55 - 03:00] Eu vou ter uma série de tags aqui, vamos pegar uma mais, uma mais interessante aqui ó.
[03:00 - 03:03] Vamos pegar aqui a Next, três dias atrás.
[03:04 - 03:15] Então se eu venho aqui ó, pode ver ó, NHNIO, que é a empresa, barra NHN, que é o software, dois pontos, a versão, a versão Next.
[03:15 - 03:19] Que é o que é o NHN, esse Next pessoal é o beta do NHN.
[03:19 - 03:26] Ou então eu posso vir aqui aí e usar ó, NHNIO barra NHN 2.1.43.1.
[03:27 - 03:31] Eu posso vir aqui e pegar uma versão específica, igual eu fiz aqui.
[03:31 - 03:38] Eu aconselho pessoal, e ao longo todo do curso, eu vou aconselhar vocês a não utilizarem o que a gente chama de latest.
[03:39 - 03:43] Vocês utilizarem o que a gente chama de versão, de tag.
[03:43 - 03:44] Por que pessoal?
[03:44 - 03:47] Porque aqui é importantíssima uma questão para vocês.
[03:48 - 03:53] A versão latest, esse nome latest, significa o último, o mais recente, tá?
[03:53 - 03:56] Então esse latest contém a última versão do sistema.
[03:58 - 04:00] Pode ser pessoal, que você esteja rodando tudo normal aqui.
[04:02 - 04:05] E você fala assim, nossa, eu preciso mudar uma variável de ambiente.
[04:05 - 04:07] Ou eu preciso mudar uma configuração.
[04:08 - 04:12] Como você está usando o latest pessoal, esse latest, ele é sempre atualizado.
[04:13 - 04:18] Então pode ser que quando você instalou a sua aplicação, o latest era a versão 1.40.
[04:18 - 04:23] E pode ser que hoje, que você quer fazer uma manutenção nela, o latest seja a versão 1.50.
[04:24 - 04:25] E você não quer esse update.
[04:26 - 04:29] Você só quer fazer uma alteração na aplicação.
[04:29 - 04:31] Você não quer atualizar a sua aplicação.
[04:32 - 04:39] Então o perigo de utilizar o latest é que toda vez que você atualizar o seu stack, atualizar um serviço,
[04:39 - 04:42] ou até mesmo pessoal, quando você reiniciar o seu servidor,
[04:43 - 04:47] o Docker, ele vai sempre fazer o download da versão mais recente do latest.
[04:48 - 04:51] Então às vezes você está rodando a sua aplicação, você não mudou nada.
[04:52 - 04:59] Só o fato de você reiniciar o servidor, já vai ser o suficiente para que vocês atualizem também as aplicações.
[05:00 - 05:02] E geralmente não é isso que vocês querem.
[05:03 - 05:03] Por que pessoal?
[05:03 - 05:06] Porque versão do sistema, a gente vai falar bastante sobre isso no curso também,
[05:07 - 05:09] você tem que ter muito cuidado com a versão.
[05:10 - 05:13] Não é porque saiu uma versão nova, que ela é a mais estável,
[05:13 - 05:16] que ela é a mais testada, que ela é a mais confiável.
[05:17 - 05:23] Você que está aqui nesse curso, você que vai virar um gestor de servidores, gestor de instalações,
[05:24 - 05:29] você tem que ter responsabilidade sobre as versões e fazer, pessoal, uma homologação.
[05:30 - 05:31] Que é o quê?
[05:31 - 05:33] É você abraçar a versão e falar assim,
[05:33 - 05:38] essa versão aqui eu testei nesse, nesse, nesse e deu certo, está funcionando.
[05:38 - 05:39] Eu vou ficar com ela.
[05:40 - 05:43] Depois de um tempo, pessoal, e aí é natural, é de cada um.
[05:44 - 05:47] Ah, eu já estou duas, três versões já para trás.
[05:47 - 05:49] É hora de eu fazer o teste.
[05:49 - 05:52] Vocês vão testar uma versão nova e vai ver,
[05:52 - 05:55] Ah, Luiz, testei, deu tudo certo, os meus exemplos aqui, os meus workflows todos rodaram.
[05:56 - 05:58] Aí você atualiza as suas aplicações.
[05:59 - 06:01] Evitar, pessoal, de correr atrás da latest.
[06:02 - 06:05] Porque a latest, pessoal, não é que ela é bugada, é que ela é a última.
[06:06 - 06:09] E a última, pessoal, ela não foi testada, não foi provada ainda.
[06:10 - 06:10] Tá?
[06:10 - 06:15] Então, a dica pra vocês é, sempre usem uma imagem, uma versão fixa.
[06:15 - 06:20] Aqui no curso, pessoal, todos os sistemas, a gente vai usar uma versão fixa.
[06:21 - 06:22] Luiz, eu quero atualizar.
[06:22 - 06:28] Então, você vai abrir o stack, você vai mudar a versão e você vai atualizar o seu stack com aquela versão.
[06:28 - 06:30] Pessoal, não usem a latest, tá bom?
[06:32 - 06:35] Isso é engraçado, de novo, é mais uma coisa que mudou ao longo do tempo.
[06:36 - 06:40] Então, olha, pessoal, há 3, 4 anos atrás, vamos pôr aí 3 anos atrás,
[06:41 - 06:44] a gente não tinha o ritmo que a gente tem hoje de atualização.
[06:45 - 06:48] Pessoal, o NHN, praticamente toda semana, tem uma versão nova.
[06:49 - 06:54] O Typebot é sagrado, todo comecinho de mês, ele faz uma versão nova.
[06:54 - 06:56] Geralmente, na sexta-feira, assim, ele lança uma versão nova.
[06:57 - 07:01] O Chatute, um a cada um mês, a cada dois meses, tem uma versão nova.
[07:01 - 07:05] O Davidson, com a Evolution, também, praticamente, mensalmente, tem uma versão nova.
[07:05 - 07:08] Então, os sistemas estão o tempo inteiro mudando.
[07:08 - 07:11] E não tem como você acompanhar tudo.
[07:12 - 07:15] Aqui na Promovive, a gente faz conteúdo sobre isso, você tem a comunidade, beleza.
[07:16 - 07:18] Mas o seu ritmo, pessoal, às vezes não dá para você acompanhar.
[07:19 - 07:21] Então, você tem que ficar parado na versão do sistema, pessoal,
[07:21 - 07:24] para que você entenda que, olha, eu aprendi ele até aqui.
[07:25 - 07:27] Para eu poder atualizar, para poder ver novos recursos,
[07:28 - 07:31] coisas que entraram, coisas que saíram, é outra história, pessoal.
[07:31 - 07:33] Você tem que fazer isso com muita calma.
[07:33 - 07:35] Você, agora, é um prestador de serviço.
[07:35 - 07:38] Você está oferecendo uma curadoria para o seu cliente.
[07:38 - 07:40] Muitas pessoas, hoje, não fazem isso.
[07:40 - 07:43] O mercado está muito mais cheio de pessoas que não fazem isso.
[07:44 - 07:46] São pessoas que entram em várias enrascadas.
[07:47 - 07:49] São clientes insatisfeitos também.
[07:49 - 07:53] É uma oportunidade para você se fixar seriamente, profissionalmente,
[07:54 - 07:59] como uma pessoa que preza muito mais pela estabilidade do que para novos recursos.
[08:00 - 08:00] Tá, pessoal?
[08:00 - 08:04] É coisa que eu falo para vocês, você que é um empreendedor, você que tem uma empresa,
[08:04 - 08:08] você que agora presta serviço, a gente tem que ser menos emocionado com as coisas.
[08:09 - 08:13] Então você vai ter que falar só, Luiz, cara, saiu um recurso novo ali,
[08:13 - 08:16] nossa, estou louco para usar ele, cara, mas eu não vou usar.
[08:16 - 08:16] Por quê?
[08:16 - 08:17] Porque eu não homologuei essa versão.
[08:18 - 08:19] Eu vou instalar aqui, pessoal.
[08:19 - 08:22] A gente vai ter mais para frente no nosso curso também,
[08:22 - 08:26] como que vocês montam aqui um laboratório no seu PC mesmo aí,
[08:26 - 08:27] sem ter que ficar pagando.
[08:27 - 08:29] Ou monta online, você que sabe.
[08:29 - 08:33] Mas vocês vão ter um laboratório aonde vocês vão fazer essa rotina de teste
[08:33 - 08:36] para que vocês possam homologar.
[08:36 - 08:38] Lembrando, pessoal, o nosso curso é um curso para iniciante.
[08:38 - 08:41] Esse nível 1 aqui é para iniciante, pessoal.
[08:41 - 08:45] Mas eu tenho que, já no começo, passar essa informação para vocês,
[08:45 - 08:48] educar vocês nesse ponto que não se usa latest.
[08:49 - 08:49] Tá, pessoal?
[08:49 - 08:51] Usamos por muito tempo a latest, tá, gente?
[08:51 - 08:52] Usamos por muito tempo a latest.
[08:52 - 08:55] Aqui na Promovo Web, nosso primeiro curso do Docker, a gente usou a latest.
[08:56 - 08:57] Mas eu vi que mudou.
[08:57 - 08:58] O mercado mudou, pessoal.
[08:58 - 09:02] As ferramentas estão freneticamente lançando update.
[09:02 - 09:06] E, às vezes, é um update grande, às vezes é um update pequeno.
[09:06 - 09:07] Não tem como acompanhar.
[09:08 - 09:08] Não dá, pessoal.
[09:08 - 09:10] Não dá para acompanhar.
[09:10 - 09:14] Então, fica esperto, fica atento, tá, em relação a isso daí.
[09:15 - 09:17] Porque é enrascada, tá, gente?
[09:17 - 09:18] É enrascada.
[09:18 - 09:22] Então, eu acho que é muito legal vocês terem esse compromisso com vocês mesmos,
[09:22 - 09:25] ter esse compromisso com o seu cliente,
[09:25 - 09:27] para que você fique por dentro do que acontece.
[09:27 - 09:29] Então, pessoal, é simples.
[09:29 - 09:30] É só vir aqui e definir.
[09:31 - 09:37] É só abrir o Docker Hub e ver lá qual versão que está listada aqui que vocês vão utilizar.
[09:37 - 09:39] Luiz, eu não sei como é que escreve a versão lá.
[09:40 - 09:40] Beleza, pessoal.
[09:40 - 09:42] Vocês estão começando agora.
[09:43 - 09:44] Vocês têm que ir devagar mesmo.
[09:44 - 09:46] Então, eu vou clicar aqui nesse cara aqui, ó.
[09:47 - 09:47] Olha que legal.
[09:48 - 09:48] Está aqui em cima.
[09:49 - 09:50] Esse daqui, ó.
[09:50 - 09:54] Esse daqui é o textinho que vocês teriam que copiar.
[09:54 - 09:59] Então, eu vou copiar esse textinho aqui para colar aqui no image, por exemplo.
[09:59 - 10:01] Então, é assim que você faz.
[10:01 - 10:05] É só você abrir o Docker Hub, copiar esse textinho que está aqui em cima.
[10:05 - 10:07] Eu abri uma versão, tá, gente?
[10:07 - 10:10] Então, eu fui na imagem, abri tags e abri uma versão.
[10:10 - 10:12] Tem versão que é difícil de digitar.
[10:13 - 10:15] O nome é muito longo, mas abriu a versão, ó.
[10:15 - 10:16] É só copiar esse texto aqui de cima.
[10:17 - 10:24] Esse texto aí que vai ser o suficiente para que você possa vir aqui e utilizar uma versão específica.
[10:24 - 10:26] Então, que fique bem claro, tá, pessoal?
[10:26 - 10:28] Evitar ao máximo utilizar a letra.
[10:28 - 10:29] É proibido?
[10:29 - 10:29] Não.
[10:30 - 10:31] Mas eu não recomendo, tá, gente?
[10:31 - 10:32] Eu não recomendo, tá?
[10:32 - 10:35] E sempre que eu vejo, eu puxo a orelha também ali, tá bom?
[10:35 - 10:38] Então, vamos trabalhar agora com versões fixadas.
[10:38 - 10:43] Vamos trabalhar com versões que vocês vão homologar de acordo com a realidade de vocês.
[10:43 - 10:48] E eu vou fazer o meu trabalho de passar para vocês os updates, os releases dos sistemas.
[10:49 - 10:53] Mas vocês têm que fazer a par de vocês, de acompanharem o máximo possível isso.
[10:53 - 10:57] E se não está conseguindo acompanhar, não atualiza.
[10:58 - 10:58] Tá, pessoal?
[10:58 - 11:00] Porque tem que prezar pela estabilidade.
[11:01 - 11:08] Como empreendedor, pessoal, a sua empresa vai ter sucesso se você oferecer um serviço estável para os seus clientes.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui na definição do serviço, então eu estou no meu serviço RMI aqui, o primeiro item indentado, então pode ver que está dentro dessa linhazinha do RMI aqui, é o image.
Então ali pessoal, você vai colocar qual que é a imagem do serviço que você quer utilizar nesse serviço.
A imagem do Docker pessoal, ela é o que? Ela é um composto de bibliotecas, ambiente e o código fonte geralmente compilado, para que a sua aplicação já possa ser executada.
Então para quem não usa Docker, você tem que manualmente executar uma série de ações no servidor, para poder subir uma aplicação, instalar biblioteca, instalar dependência,
configurar um monte de coisa no servidor, vários ajustes, arquivos de configuração e tudo mais.
O Docker Swarm, o Docker no geral, ele tem essa ideia de imagem, que nada mais é pessoal, do que tudo isso já pronto, já compilado ali naquela imagem.
Então quando eu subo uma imagem, essa imagem, ela foi construída rodando uma série de comandos, então ali na imagem pessoal, eu já tenho os comandos todos rodados,
eu já tenho o sistema prontinho, configurado, prontinho para ser executado.
Então a imagem é como se fosse esse CD, esse item que você coloca, esse disco que você coloca lá e fala assim, ó, eu quero que suba a aplicação,
e aqui nessa imagem tem tudo da aplicação, está o código dela, as variáveis que ela usa, as bibliotecas que ela usa,
as configurações de servidor web, as configurações, do que mais que for, está tudinho dentro daquela imagem ali, tá bom?
Então é importantíssimo entender.
Aqui no Docker pessoal, eu vou utilizar esse traffic barra who am I.
Traffic pessoal, é a organização.
Então significa o quê?
Quem que é o dono da imagem?
É o traffic barra o nome da imagem.
Dois pontos, a versão da imagem.
Então eu tenho aqui pessoal, por exemplo, o Docker Hub, que é onde ficam as imagens para Docker.
Existem outros registros, né, que são esses sistemas que armazenam as imagens, mas o mais famoso e o original, vamos dizer assim, é o Docker Hub,
que ele é o sistema de imagens do próprio Docker, tá bom?
Aqui pessoal, vocês vão ter essa opção de tags aqui, ó.
Então aqui em tags, vocês vão ter, pode ver, ó, 20 dias atrás, saiu a versão V1.10.
Então aqui, ó, eu vou usar traffic barra who am I.
Pode ver pessoal, que é esse endereço aqui, né, ó.
Traffic barra who am I, dois pontos, V1.10, por exemplo, ó.
Então eu estou utilizando a versão 1.10 da aplicação who am I do traffic.
Se você for, se a gente pesquisar, por exemplo, aqui ó, vamos pesquisar aqui ó.
NHN, vamos abrir o Docker Hub do NHN.
Se eu abrir aqui ó, o Docker Hub do NHN, eu venho aqui em tags, tá lá ó.
Eu vou ter uma série de tags aqui, vamos pegar uma mais, uma mais interessante aqui ó.
Vamos pegar aqui a Next, três dias atrás.
Então se eu venho aqui ó, pode ver ó, NHNIO, que é a empresa, barra NHN, que é o software, dois pontos, a versão, a versão Next.
Que é o que é o NHN, esse Next pessoal é o beta do NHN.
Ou então eu posso vir aqui aí e usar ó, NHNIO barra NHN 2.1.43.1.
Eu posso vir aqui e pegar uma versão específica, igual eu fiz aqui.
Eu aconselho pessoal, e ao longo todo do curso, eu vou aconselhar vocês a não utilizarem o que a gente chama de latest.
Vocês utilizarem o que a gente chama de versão, de tag.
Por que pessoal?
Porque aqui é importantíssima uma questão para vocês.
A versão latest, esse nome latest, significa o último, o mais recente, tá?
Então esse latest contém a última versão do sistema.
Pode ser pessoal, que você esteja rodando tudo normal aqui.
E você fala assim, nossa, eu preciso mudar uma variável de ambiente.
Ou eu preciso mudar uma configuração.
Como você está usando o latest pessoal, esse latest, ele é sempre atualizado.
Então pode ser que quando você instalou a sua aplicação, o latest era a versão 1.40.
E pode ser que hoje, que você quer fazer uma manutenção nela, o latest seja a versão 1.50.
E você não quer esse update.
Você só quer fazer uma alteração na aplicação.
Você não quer atualizar a sua aplicação.
Então o perigo de utilizar o latest é que toda vez que você atualizar o seu stack, atualizar um serviço,
ou até mesmo pessoal, quando você reiniciar o seu servidor,
o Docker, ele vai sempre fazer o download da versão mais recente do latest.
Então às vezes você está rodando a sua aplicação, você não mudou nada.
Só o fato de você reiniciar o servidor, já vai ser o suficiente para que vocês atualizem também as aplicações.
E geralmente não é isso que vocês querem.
Por que pessoal?
Porque versão do sistema, a gente vai falar bastante sobre isso no curso também,
você tem que ter muito cuidado com a versão.
Não é porque saiu uma versão nova, que ela é a mais estável,
que ela é a mais testada, que ela é a mais confiável.
Você que está aqui nesse curso, você que vai virar um gestor de servidores, gestor de instalações,
você tem que ter responsabilidade sobre as versões e fazer, pessoal, uma homologação.
Que é o quê?
É você abraçar a versão e falar assim,
essa versão aqui eu testei nesse, nesse, nesse e deu certo, está funcionando.
Eu vou ficar com ela.
Depois de um tempo, pessoal, e aí é natural, é de cada um.
Ah, eu já estou duas, três versões já para trás.
É hora de eu fazer o teste.
Vocês vão testar uma versão nova e vai ver,
Ah, Luiz, testei, deu tudo certo, os meus exemplos aqui, os meus workflows todos rodaram.
Aí você atualiza as suas aplicações.
Evitar, pessoal, de correr atrás da latest.
Porque a latest, pessoal, não é que ela é bugada, é que ela é a última.
E a última, pessoal, ela não foi testada, não foi provada ainda.
Tá?
Então, a dica pra vocês é, sempre usem uma imagem, uma versão fixa.
Aqui no curso, pessoal, todos os sistemas, a gente vai usar uma versão fixa.
Luiz, eu quero atualizar.
Então, você vai abrir o stack, você vai mudar a versão e você vai atualizar o seu stack com aquela versão.
Pessoal, não usem a latest, tá bom?
Isso é engraçado, de novo, é mais uma coisa que mudou ao longo do tempo.
Então, olha, pessoal, há 3, 4 anos atrás, vamos pôr aí 3 anos atrás,
a gente não tinha o ritmo que a gente tem hoje de atualização.
Pessoal, o NHN, praticamente toda semana, tem uma versão nova.
O Typebot é sagrado, todo comecinho de mês, ele faz uma versão nova.
Geralmente, na sexta-feira, assim, ele lança uma versão nova.
O Chatute, um a cada um mês, a cada dois meses, tem uma versão nova.
O Davidson, com a Evolution, também, praticamente, mensalmente, tem uma versão nova.
Então, os sistemas estão o tempo inteiro mudando.
E não tem como você acompanhar tudo.
Aqui na Promovive, a gente faz conteúdo sobre isso, você tem a comunidade, beleza.
Mas o seu ritmo, pessoal, às vezes não dá para você acompanhar.
Então, você tem que ficar parado na versão do sistema, pessoal,
para que você entenda que, olha, eu aprendi ele até aqui.
Para eu poder atualizar, para poder ver novos recursos,
coisas que entraram, coisas que saíram, é outra história, pessoal.
Você tem que fazer isso com muita calma.
Você, agora, é um prestador de serviço.
Você está oferecendo uma curadoria para o seu cliente.
Muitas pessoas, hoje, não fazem isso.
O mercado está muito mais cheio de pessoas que não fazem isso.
São pessoas que entram em várias enrascadas.
São clientes insatisfeitos também.
É uma oportunidade para você se fixar seriamente, profissionalmente,
como uma pessoa que preza muito mais pela estabilidade do que para novos recursos.
Tá, pessoal?
É coisa que eu falo para vocês, você que é um empreendedor, você que tem uma empresa,
você que agora presta serviço, a gente tem que ser menos emocionado com as coisas.
Então você vai ter que falar só, Luiz, cara, saiu um recurso novo ali,
nossa, estou louco para usar ele, cara, mas eu não vou usar.
Por quê?
Porque eu não homologuei essa versão.
Eu vou instalar aqui, pessoal.
A gente vai ter mais para frente no nosso curso também,
como que vocês montam aqui um laboratório no seu PC mesmo aí,
sem ter que ficar pagando.
Ou monta online, você que sabe.
Mas vocês vão ter um laboratório aonde vocês vão fazer essa rotina de teste
para que vocês possam homologar.
Lembrando, pessoal, o nosso curso é um curso para iniciante.
Esse nível 1 aqui é para iniciante, pessoal.
Mas eu tenho que, já no começo, passar essa informação para vocês,
educar vocês nesse ponto que não se usa latest.
Tá, pessoal?
Usamos por muito tempo a latest, tá, gente?
Usamos por muito tempo a latest.
Aqui na Promovo Web, nosso primeiro curso do Docker, a gente usou a latest.
Mas eu vi que mudou.
O mercado mudou, pessoal.
As ferramentas estão freneticamente lançando update.
E, às vezes, é um update grande, às vezes é um update pequeno.
Não tem como acompanhar.
Não dá, pessoal.
Não dá para acompanhar.
Então, fica esperto, fica atento, tá, em relação a isso daí.
Porque é enrascada, tá, gente?
É enrascada.
Então, eu acho que é muito legal vocês terem esse compromisso com vocês mesmos,
ter esse compromisso com o seu cliente,
para que você fique por dentro do que acontece.
Então, pessoal, é simples.
É só vir aqui e definir.
É só abrir o Docker Hub e ver lá qual versão que está listada aqui que vocês vão utilizar.
Luiz, eu não sei como é que escreve a versão lá.
Beleza, pessoal.
Vocês estão começando agora.
Vocês têm que ir devagar mesmo.
Então, eu vou clicar aqui nesse cara aqui, ó.
Olha que legal.
Está aqui em cima.
Esse daqui, ó.
Esse daqui é o textinho que vocês teriam que copiar.
Então, eu vou copiar esse textinho aqui para colar aqui no image, por exemplo.
Então, é assim que você faz.
É só você abrir o Docker Hub, copiar esse textinho que está aqui em cima.
Eu abri uma versão, tá, gente?
Então, eu fui na imagem, abri tags e abri uma versão.
Tem versão que é difícil de digitar.
O nome é muito longo, mas abriu a versão, ó.
É só copiar esse texto aqui de cima.
Esse texto aí que vai ser o suficiente para que você possa vir aqui e utilizar uma versão específica.
Então, que fique bem claro, tá, pessoal?
Evitar ao máximo utilizar a letra.
É proibido?
Não.
Mas eu não recomendo, tá, gente?
Eu não recomendo, tá?
E sempre que eu vejo, eu puxo a orelha também ali, tá bom?
Então, vamos trabalhar agora com versões fixadas.
Vamos trabalhar com versões que vocês vão homologar de acordo com a realidade de vocês.
E eu vou fazer o meu trabalho de passar para vocês os updates, os releases dos sistemas.
Mas vocês têm que fazer a par de vocês, de acompanharem o máximo possível isso.
E se não está conseguindo acompanhar, não atualiza.
Tá, pessoal?
Porque tem que prezar pela estabilidade.
Como empreendedor, pessoal, a sua empresa vai ter sucesso se você oferecer um serviço estável para os seus clientes.
