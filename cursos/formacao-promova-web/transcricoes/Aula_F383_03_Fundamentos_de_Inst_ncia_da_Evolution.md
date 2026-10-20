---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F383"
message_id: 385
tamanho_mb: 932.96
atualizado: 2026-10-19
---

# #F383 03. Fundamentos de Instância da Evolution

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `932.96 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, então nesse módulo aqui, eu quero falar com vocês sobre a Evolution API, sobre instâncias, né?
[00:09 - 00:15] Então para quem está começando agora a mexer com a Evolution, é um assunto que gera um pouco de dúvida, né?
[00:15 - 00:20] E ao longo do tempo aí com a Evolution 1, a gente ficou praticamente um ano aí com a Evolution 1, né?
[00:21 - 00:29] Ajudando o Davidson aí com o suporte também, eu percebi que tem alguns pontos que eu acho que tem que ser muito bem explicados aqui,
[00:30 - 00:36] para resolver a dúvida de vez. Então vou fazer um aulão com vocês aqui, para a gente poder tratar dessas questões aqui
[00:36 - 00:45] sobre instâncias da Evolution API, tá? E aqui pessoal, fiz um mapa mental para poder auxiliar nesse processo, né?
[00:45 - 00:53] Que é o seguinte, deixa eu apresentar para vocês aqui ele. Eu separei aqui, ó, quais são os principais pontos que você tem que lidar
[00:53 - 00:58] na hora de você poder gerenciar instâncias da Evolution API?
[00:58 - 01:03] O primeiro ponto, pessoal, que tem que ficar muito, muito, muito bem claro para vocês, é o seguinte,
[01:04 - 01:09] uma instalação da Evolution, ou seja, um setup, um stack que você rodou no servidor,
[01:09 - 01:12] isso aí a gente chama de instalação, tá?
[01:12 - 01:16] Uma instalação, ela comporta várias instâncias.
[01:17 - 01:20] Não tem o limite definido, não existe. Ah, Luiz, qual que é o limite?
[01:21 - 01:22] Não tem, pessoal, não tem esse limite.
[01:23 - 01:27] O limite é sempre a máquina, né? O quanto aguentar a sua máquina.
[01:28 - 01:32] Em média, pessoal, em média, uma instância, ela ocupa...
[01:32 - 01:36] Vou até colocar para vocês aqui, ó, depois eu compartilho com vocês o mapa mental, tá?
[01:36 - 01:39] Em média, ocupa 300 MB.
[01:41 - 01:45] Então, de memória, né? 300 MB de RAM, eu vou colocar aqui, ó.
[01:45 - 01:50] Então, é o seguinte, Luiz, eu tenho um servidor que tem 8 GB de memória.
[01:50 - 01:57] Nossa, vai caber tranquilamente umas 10 Evolutions aí, é claro que juntando com outros sistemas
[01:57 - 01:58] que vocês vão ter, né?
[01:59 - 02:03] Então, uma instância, pessoal, ela representa uma conexão com o WhatsApp.
[02:04 - 02:10] Então, dentro de uma instalação da Evolution, eu vou ter esse número conectado.
[02:10 - 02:15] Esse número conectado, ele gasta esses 300 MB em média de memória aí.
[02:15 - 02:16] Só por existir.
[02:16 - 02:21] É a aplicação carregada, mas a troca que ela fica fazendo o tempo inteiro ali com o WhatsApp.
[02:22 - 02:27] Então, cada número desconectado vai ocupar esses 300 MB, né?
[02:27 - 02:29] E por isso que eu posso ter vários.
[02:30 - 02:34] Eu vou recomendar, pessoal, eu particularmente, eu, Luiz,
[02:34 - 02:39] eu prefiro, numa mesma instalação, ter uma Evolution só.
[02:40 - 02:41] Ter um número conectado só.
[02:42 - 02:44] Esse seria, pessoal, o melhor dos mundos para vocês.
[02:45 - 02:51] Em termos de gestão, em termos de você conseguir organizar melhor a sua instalação, né?
[02:51 - 02:53] E também você ficar mais tranquilo.
[02:53 - 02:56] Então, o ponto aqui, pessoal, que a experiência traz para a gente.
[02:56 - 02:57] Eu tive, falei para vocês, né?
[02:57 - 03:01] A PowerTIC tem 8 anos hospedando o Maltic.
[03:02 - 03:07] O Maltic é muito fora da curva, porque o Maltic é um sistema muito difícil de lidar, muito difícil.
[03:07 - 03:08] Ele é muito trabalhoso, né?
[03:09 - 03:14] Vale muito a pena, vale muito a pena, mas ele é um bebê que tem que ter muito cuidado.
[03:15 - 03:16] Todo dia tem que trocar a fraldinha dele.
[03:17 - 03:18] Duas, três vezes por dia.
[03:18 - 03:18] O Maltic é assim.
[03:20 - 03:23] E acontece, pessoal, uma coisa que eu aprendi ali é o seguinte.
[03:23 - 03:28] Às vezes, o que você faz para um impacta outros.
[03:28 - 03:32] E essa mudança, ela pode ser positiva ou negativa.
[03:32 - 03:37] Se você mexeu em um e a mudança foi positiva para todos, todo mundo está ganhando.
[03:38 - 03:42] O problema é, e quando você altera um e outros saem perdendo?
[03:43 - 03:48] Então, por exemplo, pessoal, eu não gosto de ter vários clientes, vários clientes diferentes
[03:48 - 03:54] na mesma instalação da Evolution, porque pode ser que eu atualize a versão dela
[03:54 - 03:59] e cada um desses clientes, será que eles estão prontos para poder receber essa atualização?
[04:00 - 04:03] Alguma coisa que mudou, alguma coisa nova que foi adicionada,
[04:03 - 04:06] ou até mesmo um novo bug que não estava previsto?
[04:06 - 04:09] Talvez, vem, pessoal, o software está aí para travar mesmo.
[04:09 - 04:11] A função dele é essa.
[04:11 - 04:14] Existem áreas e mais áreas e mais áreas no desenvolvimento
[04:14 - 04:17] só para trabalhar com exceção, só para trabalhar com os problemas
[04:17 - 04:19] que podem e vão acontecer.
[04:20 - 04:24] Então, é uma questão estratégica para vocês sempre pensar nisso.
[04:24 - 04:29] Eu posso pôr diversos, dezenas de números de WhatsApp,
[04:30 - 04:32] dezenas de conexões numa mesma instalação.
[04:32 - 04:36] Só que cada passo, cada modificação que eu faço nessa minha instalação
[04:36 - 04:38] vai impactar todos eles.
[04:38 - 04:40] Luiz, então eu tenho 10 números.
[04:40 - 04:46] Pessoal, vamos colocar assim, o ideal, o perfeito, aquele mundo que não existe,
[04:46 - 04:47] seria cada cliente com o seu.
[04:48 - 04:49] Por quê?
[04:49 - 04:53] Porque eu vou ter aqui um cliente, e a gente passou muito isso na Evolution 1,
[04:53 - 04:55] e acredito que o K2 não vai ser diferente,
[04:55 - 04:58] você vai ter um cliente que está rodando uma versão X.
[04:58 - 05:03] Vamos pegar, por exemplo, a versão 1.7.2 da Evolution 1.
[05:04 - 05:10] Essa versão, ela conversava com o chat-out, até o 3.9.
[05:10 - 05:13] O 3.10 mudou o endpoint de API.
[05:15 - 05:19] Então, imagina que você tem vários clientes usando o chat-out,
[05:19 - 05:22] e muitos deles estão fora do seu controle,
[05:22 - 05:25] talvez você não os pede também o chat-out para eles.
[05:25 - 05:29] Então, aquela instalação, pessoal, quem estava usando a 3.9 funcionava.
[05:30 - 05:32] Quem usava a 3.10 não estava funcionando.
[05:33 - 05:34] E aí você fica naquela.
[05:35 - 05:41] Se eu atualizo, eu não atualizando, eu quebro quem usa a 3.10.
[05:41 - 05:45] Se eu atualizar, eu quebro quem usa a 3.9.
[05:46 - 05:49] Você, como gestor, tem que tomar decisão.
[05:49 - 05:53] Você, como o responsável pela instalação, tem que tomar decisão.
[05:53 - 05:58] Até onde vai, até onde você está disposto a gastar o seu tempo,
[05:58 - 06:03] sua saliva em reunião, em WhatsApp, em grupo de WhatsApp, em Zoom,
[06:03 - 06:06] explicando para o cliente que ele tem que atualizar o chat-out dele às vezes.
[06:07 - 06:09] Porque é difícil, pessoal.
[06:09 - 06:10] Nem tudo está no seu controle.
[06:11 - 06:13] Então, eu particularmente gosto de...
[06:13 - 06:15] A gente brinca que é um para um.
[06:15 - 06:19] Cada cliente com os seus recursos, porque eu consigo segurar.
[06:19 - 06:22] Então, esse cara que usa o chat-out 3.9,
[06:22 - 06:25] Esse cara, se ele tem uma Evolution só dele, eu vou falar assim,
[06:25 - 06:29] Amigão, seguinte então, cara, eu não vou atualizar aqui a sua Evolution.
[06:30 - 06:33] Quando você atualizar o seu chat-out, você me avisa,
[06:33 - 06:34] porque eu vou ter que atualizar a sua Evolution.
[06:35 - 06:37] Você joga, pessoal, o problema para ele.
[06:38 - 06:41] Fala assim, ó, eu avisei você que quando você der um passo aí,
[06:41 - 06:43] tem que avisar aqui, porque a gente tem que andar junto.
[06:43 - 06:46] Mas já que você quis parar, eu vou parar aqui também.
[06:47 - 06:48] Pessoal, ninguém perde.
[06:49 - 06:54] Agora, colocou vários no mesmo recurso, você tem que controlar isso daí.
[06:55 - 06:55] Você vai ter que controlar.
[06:56 - 06:57] Nossa, se eu atualizar, eu quebro esse.
[06:58 - 06:59] Se eu não atualizar, eu quebro aquele.
[07:00 - 07:03] Fora, pessoal, que tem cliente que é mais conservador.
[07:04 - 07:05] O cara quer que a coisa funcione.
[07:06 - 07:11] Eu tive cliente, pessoal, que usou o Maltic 2 e nunca atualizou nem para o Maltic 3.
[07:12 - 07:14] Funcionou para ele, ele não quer dor de cabeça.
[07:14 - 07:16] Ele quer usar o negócio sem dor de cabeça.
[07:17 - 07:19] Nem todo mundo fica correndo atrás de update, atrás de recurso.
[07:20 - 07:22] A grande maioria, ela quer estabilidade.
[07:22 - 07:24] Ela quer que simplesmente funcione.
[07:25 - 07:28] Ah, Luiz, mas essa versão aqui, ó, tem DeFi.
[07:29 - 07:30] Você vai usar o DeFi?
[07:30 - 07:30] Não.
[07:30 - 07:33] Então, por que você quer a versão que tem o DeFi se você não vai usar o DeFi?
[07:34 - 07:36] Vamos ficar, está funcionando para você sem o DeFi?
[07:36 - 07:36] Tá.
[07:37 - 07:37] Você vai usar o DeFi?
[07:38 - 07:38] Não.
[07:38 - 07:39] Então, vamos ficar nessa versão por um bom tempo.
[07:40 - 07:42] Até que realmente precise atualizar.
[07:43 - 07:45] Agora, pessoal, colocou todos num lugar só?
[07:46 - 07:47] É igual o prédio.
[07:47 - 07:48] Acabou a água?
[07:48 - 07:49] Acabou a água de todo mundo.
[07:50 - 07:52] O ideal seria cada um ter a sua caixa d'água.
[07:52 - 07:52] Entendeu?
[07:53 - 07:58] Então, esse é um ponto importante na hora de você escolher
[07:58 - 08:01] como é que você vai gerenciar as suas instâncias, tá, gente?
[08:01 - 08:02] A gente não pode abrir mão disso.
[08:03 - 08:07] Luiz, eu tenho um cliente e esse cliente tem vários números.
[08:07 - 08:08] Aí eu acho ok.
[08:09 - 08:12] Agora, colocar empresas diferentes na mesma instalação,
[08:13 - 08:14] aí eu acho um pouco arriscado.
[08:14 - 08:16] Até porque cada empresa tem uma rotina,
[08:16 - 08:17] cada empresa tem um ritmo,
[08:17 - 08:19] cada empresa enxerga a tecnologia de um jeito.
[08:20 - 08:22] Talvez uma vá atrapalhar a outra.
[08:22 - 08:23] Tem que ficar atento com isso daí, tá?
[08:25 - 08:26] Então, no fundo, pessoal, a instância,
[08:27 - 08:29] uma instância da Evolution vai representar uma conexão com o WhatsApp
[08:29 - 08:32] e a Evolution suporta dois tipos de conexão.
[08:33 - 08:36] Uma conexão com um aparelho físico, né?
[08:36 - 08:38] Então, você vai pegar aqui um celular normal
[08:38 - 08:41] e vai pegar esse celular aqui e vai colocar ele, tá?
[08:41 - 08:45] Nesse modo, pessoal, é uma conexão não oficial, tá?
[08:45 - 08:48] Então, tem que deixar isso claro para o seu cliente também.
[08:48 - 08:50] Olha, tem duas maneiras.
[08:51 - 08:52] Tem a certa e tem a legal.
[08:53 - 08:54] Qual que você quer, né?
[08:54 - 08:57] A certa, pessoal, seria usar isso daqui, ó.
[08:58 - 08:59] O número da Business Cloud API.
[08:59 - 09:01] Então, você vai na meta,
[09:01 - 09:02] a famosa API oficial, né?
[09:02 - 09:05] Você vai na meta, configura lá o número,
[09:05 - 09:06] você vai pagar por mensagem,
[09:07 - 09:09] tem toda uma burocracia por cima,
[09:09 - 09:12] mas você consegue usar a Evolution do mesmo jeito.
[09:12 - 09:14] Tanto pela API oficial,
[09:14 - 09:15] quanto pela API não oficial.
[09:16 - 09:18] Tem dois recursos que a Evolution,
[09:18 - 09:21] que não é oficial, tem
[09:21 - 09:23] em relação à versão oficial,
[09:24 - 09:25] que é a gestão de grupos.
[09:26 - 09:27] Então, na gravação desse vídeo, pessoal,
[09:27 - 09:28] eu estou gravando esse vídeo
[09:28 - 09:31] no dia 26 de agosto de 2024.
[09:32 - 09:33] Então, pelo menos,
[09:33 - 09:35] existe a promessa da meta
[09:35 - 09:37] de incluir o recurso de grupos.
[09:38 - 09:40] Quem sabe a meta não cumpre
[09:40 - 09:42] o que ela está prometendo
[09:42 - 09:44] e você pode gerenciar grupos,
[09:44 - 09:46] até por questão de automação,
[09:46 - 09:47] aí eu acho que a Evolution fica até igual.
[09:48 - 09:50] Aí tanto faz mesmo se você usa
[09:50 - 09:51] o aparelho físico lá,
[09:51 - 09:53] se você usa o não oficial
[09:53 - 09:54] ou se você vai usar o número
[09:54 - 09:56] da API oficial, tá?
[09:56 - 09:59] Mas se você precisa gerenciar grupos,
[09:59 - 10:00] o que é gerenciar grupos?
[10:00 - 10:01] Criar grupos,
[10:02 - 10:03] colocar pessoas em grupos,
[10:03 - 10:05] remover pessoas de grupos,
[10:05 - 10:07] a API oficial não faz isso.
[10:07 - 10:09] Só pela Evolution, tá?
[10:09 - 10:11] Agora, se você só vai enviar
[10:11 - 10:12] e receber mensagens,
[10:12 - 10:13] texto, áudio,
[10:14 - 10:16] funciona normal, tá?
[10:17 - 10:17] Então, pessoal,
[10:17 - 10:19] recapitulando essa primeira parte aqui, tá?
[10:20 - 10:23] Cada instância começa a brincadeira aí,
[10:23 - 10:24] ó, ela sem nada,
[10:24 - 10:25] ela só por existir,
[10:25 - 10:27] você pode pôr 300 MB de memória aí.
[10:28 - 10:29] É uma média, tá, gente?
[10:29 - 10:30] No FR Fogo,
[10:30 - 10:31] ah, Luiz, deu 320.
[10:31 - 10:32] É uma média.
[10:32 - 10:34] Então, 300, tá?
[10:34 - 10:36] 200 é muito pouco,
[10:36 - 10:36] 400 é muito.
[10:37 - 10:37] Vamos pôr 300.
[10:38 - 10:39] Então, quando você for calcular,
[10:40 - 10:40] ah, Luiz,
[10:40 - 10:44] então, 3 instâncias dá 1 GB,
[10:44 - 10:45] um número bom.
[10:45 - 10:46] Pode ser 3 instâncias,
[10:46 - 10:47] 1 GB de memória, tá?
[10:48 - 10:50] Para você poder fazer um cálculo médio aí.
[10:51 - 10:51] Essa instância,
[10:52 - 10:54] ela pode ser um aparelho físico
[10:54 - 10:57] ou ela pode ser a Business Cloud.
[10:57 - 10:57] Isso é importante.
[10:58 - 10:58] E, de novo, pessoal,
[10:58 - 11:00] o mais importante aqui,
[11:00 - 11:01] o mais importante,
[11:02 - 11:03] quando você for colocar
[11:03 - 11:05] uma instância nova na Evolution,
[11:06 - 11:07] evita, se você puder evitar,
[11:07 - 11:10] de colocar clientes diferentes,
[11:10 - 11:11] empresas diferentes
[11:11 - 11:12] na mesma instalação,
[11:13 - 11:14] porque essa instalação
[11:14 - 11:16] vai andar amarrada
[11:16 - 11:17] com outras ferramentas
[11:17 - 11:19] e pode ser que um desses clientes
[11:19 - 11:20] que estão ali
[11:20 - 11:21] queira uma coisa
[11:21 - 11:22] e os outros não querem.
[11:23 - 11:25] Então, você como gestor
[11:25 - 11:25] tem que fazer,
[11:26 - 11:27] tem que tomar essa atitude aí, tá?
[11:29 - 11:29] E aqui, pessoal,
[11:29 - 11:31] para você poder gerenciar
[11:31 - 11:32] a Evolution API,
[11:32 - 11:33] a partir da versão 2,
[11:34 - 11:35] a gente vai ter esse cara
[11:35 - 11:36] que é muito conhecido,
[11:36 - 11:37] é o nome que o pessoal deu,
[11:37 - 11:38] que eu, particularmente,
[11:38 - 11:39] não gosto, né?
[11:39 - 11:40] Eu sempre falo para o Dave,
[11:40 - 11:40] falo, Dave,
[11:40 - 11:41] você tem que renomear isso aqui,
[11:41 - 11:42] cara, é muito feio esse nome.
[11:42 - 11:43] É um manager, né?
[11:44 - 11:45] É um gerenciador para API.
[11:45 - 11:46] Então, como a Evolution
[11:46 - 11:47] ela é só uma API,
[11:48 - 11:49] ela não tem cara,
[11:49 - 11:51] ela não tem uma interface, né?
[11:51 - 11:53] Então, a comunidade,
[11:53 - 11:54] e o legal do Penser-se é isso, né?
[11:55 - 11:56] A comunidade se mexeu
[11:56 - 11:57] e criou lá
[11:57 - 11:58] o que eles chamam de manager,
[11:59 - 12:00] que é uma interface
[12:00 - 12:02] para você poder manipular a API,
[12:02 - 12:02] é uma interface
[12:02 - 12:04] para você poder configurar a API.
[12:04 - 12:06] Então, ficou comum esse termo,
[12:07 - 12:08] existem vários,
[12:08 - 12:09] na versão 1
[12:09 - 12:10] não existia nenhum oficial,
[12:11 - 12:12] agora na versão 2
[12:12 - 12:15] existe a versão oficial.
[12:15 - 12:16] Então, a Evolution
[12:16 - 12:18] já vem com o manager
[12:18 - 12:19] da própria Evolution,
[12:20 - 12:20] tá, gente?
[12:20 - 12:20] Então,
[12:21 - 12:22] isso aqui é um ponto importante
[12:22 - 12:24] de vocês terem em mente
[12:24 - 12:25] em relação à versão 1.
[12:26 - 12:27] Eu, particularmente,
[12:27 - 12:29] no curso da versão 1
[12:29 - 12:29] da Promovweb,
[12:29 - 12:30] não tem manager.
[12:31 - 12:32] Por ele não ser oficial,
[12:33 - 12:33] e o meu problema
[12:33 - 12:34] não é ele não ser oficial,
[12:34 - 12:35] pessoal,
[12:35 - 12:36] o Open Source é assim.
[12:36 - 12:38] O problema é que nem sempre
[12:38 - 12:40] ele acompanhava o andamento,
[12:41 - 12:42] ou tinha um delay muito grande
[12:42 - 12:44] entre sair uma versão da Evolution
[12:44 - 12:45] e sair um manager
[12:45 - 12:47] compatível com aquilo.
[12:47 - 12:49] Então, eu sempre optei,
[12:49 - 12:51] e no curso anterior,
[12:51 - 12:52] eu sempre optei
[12:52 - 12:53] por usar o Postman.
[12:54 - 12:55] Então, o Postman,
[12:55 - 12:56] através da API,
[12:56 - 12:57] diretamente na API,
[12:58 - 12:59] a gente fazia tudo,
[12:59 - 13:00] criava instância,
[13:00 - 13:01] lia QR Code,
[13:01 - 13:03] fazia as configurações,
[13:03 - 13:04] tudo através do Postman.
[13:04 - 13:05] Porque, pelo menos,
[13:05 - 13:06] eu sabia que se sair hoje
[13:06 - 13:07] uma versão nova da Evolution
[13:07 - 13:08] e eu quiser usar
[13:08 - 13:09] essa versão hoje,
[13:10 - 13:11] eu vou pegar o Postman
[13:11 - 13:12] e eu vou jogar o Postman lá
[13:12 - 13:13] e vai funcionar.
[13:13 - 13:14] No manager,
[13:14 - 13:15] eu tinha que esperar
[13:15 - 13:16] alguém lá
[13:16 - 13:18] e fazer a telinha dele.
[13:18 - 13:19] Então, pessoal,
[13:19 - 13:20] na versão 2,
[13:20 - 13:22] já vem com o manager junto.
[13:22 - 13:23] Então, isso aqui é bom
[13:23 - 13:25] porque vai sair uma versão
[13:25 - 13:27] e o manager já é compatível.
[13:27 - 13:29] Então, a gente ganha
[13:29 - 13:31] um pouco mais de tranquilidade
[13:31 - 13:33] de saber que eu não preciso lidar
[13:33 - 13:34] com dois sistemas diferentes.
[13:35 - 13:36] Mas tem um ponto aqui, pessoal,
[13:36 - 13:37] que é importante
[13:37 - 13:40] e que a gente tem que falar para vocês.
[13:40 - 13:42] O manager, ele não roda
[13:42 - 13:43] na VPS.
[13:43 - 13:45] O manager, ele roda externamente.
[13:46 - 13:46] E o manager,
[13:47 - 13:48] ele não vai acessar informações
[13:48 - 13:50] que ele não deveria acessar
[13:50 - 13:51] ali na sua instalação.
[13:52 - 13:53] Então, é importante saber
[13:53 - 13:54] disso daí, tá?
[13:55 - 13:56] Pessoal, o Postman,
[13:56 - 13:57] eu ainda,
[13:57 - 13:59] eu ainda prefiro
[13:59 - 14:00] que se você fala assim,
[14:00 - 14:02] Luiz, eu quero investir, cara.
[14:02 - 14:03] Eu quero entrar nesse mercado.
[14:03 - 14:05] Eu quero ser o Ronaldinho
[14:05 - 14:07] da Evolution API.
[14:08 - 14:09] E eu recomendo que você
[14:09 - 14:11] fique muito fera no Postman.
[14:11 - 14:12] Mais para frente,
[14:12 - 14:12] no curso,
[14:13 - 14:14] a gente vai ter uma aula lá
[14:14 - 14:15] só sobre o Postman, tá?
[14:15 - 14:16] Mas por enquanto eu vou focar
[14:16 - 14:17] os esforços no manager.
[14:18 - 14:19] Mas entenda,
[14:19 - 14:20] o manager faz
[14:20 - 14:22] metade do que faz o Postman.
[14:22 - 14:23] O Postman vai ter
[14:23 - 14:24] muito mais opções para você.
[14:25 - 14:25] Lembrar, né, gente,
[14:25 - 14:26] não é o Postman, tá?
[14:26 - 14:28] O Postman é um sistema genérico
[14:28 - 14:29] que acessa APIs genéricas,
[14:30 - 14:31] mas a Evolution documenta
[14:31 - 14:33] 100% dela através do Postman.
[14:34 - 14:35] Então, de novo, tá, gente?
[14:35 - 14:36] O manager foi feito
[14:36 - 14:37] para ser fácil,
[14:37 - 14:38] porém, mais simples,
[14:39 - 14:39] o Postman,
[14:40 - 14:41] através do Postman,
[14:41 - 14:42] você vai ter 100%
[14:42 - 14:43] de acesso completo
[14:43 - 14:45] de tudo que existir
[14:45 - 14:46] na Evolution.
[14:46 - 14:48] Então, a regra é a seguinte,
[14:48 - 14:48] pessoal,
[14:48 - 14:49] e eu queria muito
[14:49 - 14:50] que vocês entendessem isso.
[14:51 - 14:51] Você vai fazer
[14:51 - 14:52] um uso casual
[14:52 - 14:53] da Evolution,
[14:53 - 14:54] você vai rodar
[14:54 - 14:55] para você mesmo,
[14:55 - 14:55] você fala,
[14:55 - 14:56] Luiz,
[14:56 - 14:57] eu vou fazer o básico.
[14:57 - 14:58] Pessoal,
[14:58 - 14:59] a grande maioria
[14:59 - 14:59] das pessoas
[14:59 - 15:01] vão fazer o básico.
[15:01 - 15:01] O básico
[15:01 - 15:03] simplesmente funciona.
[15:03 - 15:04] O básico
[15:04 - 15:05] resolve os problemas.
[15:05 - 15:06] Eu já iria no manager.
[15:07 - 15:07] Aqui no curso,
[15:07 - 15:08] eu vou passar com vocês
[15:08 - 15:10] primeiro pelo manager.
[15:10 - 15:11] Luiz,
[15:11 - 15:12] eu quero mergulhar
[15:12 - 15:12] nisso daí, cara.
[15:13 - 15:13] Eu enxergo que
[15:13 - 15:15] muitas possibilidades
[15:15 - 15:15] na Evolution,
[15:16 - 15:17] ainda mais agora,
[15:18 - 15:19] que a gente vai ter
[15:19 - 15:20] a integração nativa,
[15:20 - 15:22] totalmente remodelada
[15:22 - 15:22] e completa
[15:22 - 15:23] com a API oficial.
[15:24 - 15:24] Então,
[15:25 - 15:26] eu até tirei
[15:26 - 15:26] da minha cabeça
[15:26 - 15:27] aquela
[15:27 - 15:28] a minha visão
[15:28 - 15:28] de falar assim,
[15:28 - 15:29] nossa, cara,
[15:29 - 15:29] a Evolution
[15:29 - 15:30] é só canal oficial.
[15:31 - 15:31] Não, agora a Evolution
[15:31 - 15:32] é com qualquer tipo
[15:32 - 15:33] de WhatsApp,
[15:33 - 15:34] seja oficial
[15:34 - 15:34] ou não oficial.
[15:35 - 15:35] Pessoal,
[15:36 - 15:36] nossa,
[15:36 - 15:38] mas é muito promissor
[15:38 - 15:38] isso daqui.
[15:39 - 15:40] Porque se você
[15:40 - 15:40] chega num cliente
[15:40 - 15:41] que já existe,
[15:42 - 15:43] você simplesmente
[15:43 - 15:44] conecta a API oficial
[15:44 - 15:44] nele aqui
[15:44 - 15:45] e você tem um novo
[15:45 - 15:46] mundo para você
[15:46 - 15:47] poder mexer aí.
[15:47 - 15:48] Então,
[15:48 - 15:49] como abriu
[15:49 - 15:50] muito mais o horizonte,
[15:51 - 15:52] eu acho que compensa
[15:52 - 15:53] quem quiser,
[15:53 - 15:54] quem quiser
[15:54 - 15:54] se aprofundar,
[15:55 - 15:56] se aprofundar
[15:56 - 15:56] um pouco mais
[15:56 - 15:57] no post,
[15:57 - 15:57] mais para frente
[15:57 - 15:58] a gente vai ter
[15:58 - 15:58] uma aula
[15:58 - 15:59] só sobre ele,
[15:59 - 16:00] tá?
[16:00 - 16:01] Mas por hora,
[16:01 - 16:01] pessoal,
[16:02 - 16:02] hoje,
[16:03 - 16:04] o manager
[16:04 - 16:04] vai fazer
[16:04 - 16:06] praticamente tudo
[16:06 - 16:07] daquele uso básico
[16:07 - 16:08] da ferramenta.
[16:09 - 16:09] Configurações,
[16:10 - 16:11] criar instâncias,
[16:11 - 16:12] gerar QR Code,
[16:13 - 16:13] tudo isso é feito
[16:13 - 16:14] pelo manager
[16:14 - 16:15] nativo
[16:15 - 16:16] que já vem ali
[16:16 - 16:17] na Evolution,
[16:17 - 16:17] tá?
[16:17 - 16:18] Então,
[16:18 - 16:19] vamos dizer assim,
[16:20 - 16:21] está muito mais prático
[16:21 - 16:22] de utilizar agora,
[16:22 - 16:22] tá bom?
[16:23 - 16:24] E aí,
[16:24 - 16:24] pessoal,
[16:25 - 16:26] um ponto importante
[16:26 - 16:27] que vocês têm
[16:27 - 16:27] que ter noção,
[16:28 - 16:28] então,
[16:28 - 16:28] a gente já passou
[16:28 - 16:29] o que é uma instância,
[16:30 - 16:31] a gente já passou
[16:31 - 16:32] o que é o manager,
[16:32 - 16:33] a gente vai cair aqui,
[16:33 - 16:34] que isso aqui também
[16:34 - 16:35] é um ponto
[16:35 - 16:35] que gera
[16:35 - 16:37] muita confusão
[16:37 - 16:38] na cabeça da galera
[16:38 - 16:39] e eu acho
[16:39 - 16:40] que tem que ser
[16:40 - 16:41] muito bem explicado
[16:41 - 16:42] para que vocês entendam
[16:42 - 16:42] perfeitamente
[16:42 - 16:43] como é que funciona
[16:43 - 16:43] isso daqui.
[16:44 - 16:45] A Evolution,
[16:45 - 16:46] ela tem dois níveis
[16:46 - 16:48] de acesso programático,
[16:48 - 16:49] ou seja,
[16:49 - 16:50] tem duas maneiras
[16:50 - 16:51] de você utilizar
[16:51 - 16:52] a API dela.
[16:53 - 16:54] Você vai ter
[16:54 - 16:55] um token global,
[16:56 - 16:56] que é o nome
[16:56 - 16:57] que eles dão,
[16:57 - 16:58] mas é um API
[16:58 - 16:59] que é global
[16:59 - 17:00] e você vai ter
[17:00 - 17:01] o API
[17:01 - 17:02] que é de instâncias.
[17:03 - 17:03] Então,
[17:03 - 17:03] aqui,
[17:03 - 17:03] pessoal,
[17:04 - 17:05] vamos colocar
[17:05 - 17:06] um ponto importante
[17:06 - 17:07] para vocês aqui.
[17:08 - 17:09] já que é uma formação
[17:09 - 17:09] e a formação
[17:09 - 17:10] é um negócio mais sério
[17:10 - 17:11] que é o seguinte,
[17:12 - 17:13] por mais que você
[17:13 - 17:13] seja um cara
[17:13 - 17:14] no code,
[17:15 - 17:15] por mais que seja
[17:15 - 17:16] um cara low code,
[17:16 - 17:17] ou seja,
[17:17 - 17:18] você não é um programador,
[17:19 - 17:19] tudo bem,
[17:20 - 17:21] hoje o mercado
[17:21 - 17:22] é maior
[17:22 - 17:23] do que o da programação.
[17:24 - 17:26] Isso não tira
[17:26 - 17:26] de você
[17:26 - 17:29] as responsabilidades
[17:29 - 17:30] e obrigações
[17:30 - 17:31] que um programador tem.
[17:32 - 17:33] Só muda, pessoal,
[17:33 - 17:34] a interface
[17:34 - 17:35] que vocês usam,
[17:35 - 17:36] mas o conhecimento,
[17:36 - 17:37] o background,
[17:38 - 17:39] a responsabilidade
[17:39 - 17:40] é a mesma,
[17:40 - 17:41] senão é até maior.
[17:43 - 17:43] Então, pessoal,
[17:43 - 17:44] um ponto importante
[17:44 - 17:45] que na programação
[17:45 - 17:46] a gente tem que lidar
[17:46 - 17:47] é com a segurança
[17:47 - 17:48] do sistema.
[17:49 - 17:50] E existem
[17:50 - 17:51] dois tipos,
[17:51 - 17:52] duas camadas,
[17:53 - 17:53] eles não são
[17:53 - 17:55] um ou outro,
[17:55 - 17:56] eles vão funcionar
[17:56 - 17:56] junto.
[17:57 - 17:58] A gente tem
[17:58 - 17:59] autenticação
[17:59 - 18:01] e autorização.
[18:01 - 18:03] São duas coisas
[18:03 - 18:04] completamente diferentes.
[18:05 - 18:07] elas se combinam
[18:07 - 18:08] para fazer
[18:08 - 18:09] o que a gente tem hoje
[18:09 - 18:10] como um mecanismo
[18:10 - 18:11] de acesso
[18:11 - 18:12] aos sistemas.
[18:12 - 18:13] Então,
[18:13 - 18:14] o que é autenticação,
[18:14 - 18:15] pessoal?
[18:15 - 18:16] Imagina que você tem
[18:16 - 18:16] um crachá
[18:16 - 18:17] e você chega
[18:17 - 18:18] em um lugar
[18:18 - 18:19] e nesse crachá
[18:19 - 18:21] vai estar informando
[18:21 - 18:22] que você pode
[18:22 - 18:23] acessar um prédio.
[18:23 - 18:24] Esse crachá aí,
[18:25 - 18:25] você passou
[18:25 - 18:26] na porta,
[18:26 - 18:27] na guarita,
[18:27 - 18:28] ele deixou você
[18:28 - 18:29] entrar no prédio.
[18:29 - 18:29] Então,
[18:29 - 18:30] autenticação,
[18:31 - 18:32] ou ela é válida
[18:32 - 18:33] ou ela é inválida.
[18:34 - 18:35] Se ela for válida,
[18:35 - 18:35] você entra.
[18:36 - 18:37] Se ela for inválida,
[18:37 - 18:38] você fica para fora.
[18:38 - 18:39] Autenticação é isso.
[18:40 - 18:41] Ou passou
[18:41 - 18:41] ou não passou.
[18:42 - 18:42] Ou funciona
[18:42 - 18:43] ou não funciona.
[18:43 - 18:44] Ou é válido
[18:44 - 18:45] ou é inválido.
[18:46 - 18:47] Uma vez que eu entrei
[18:47 - 18:47] no prédio,
[18:49 - 18:50] eu vou passar agora
[18:50 - 18:51] pela autorização.
[18:52 - 18:53] O que é autorização?
[18:53 - 18:54] Então,
[18:54 - 18:54] vamos lá, pessoal,
[18:54 - 18:55] do começo.
[18:56 - 18:56] Autenticação,
[18:56 - 18:57] não passou,
[18:58 - 18:59] nem entra,
[18:59 - 19:00] nem se preocupa.
[19:00 - 19:01] Está para fora do prédio.
[19:01 - 19:02] Ah,
[19:02 - 19:03] passou a autenticação,
[19:03 - 19:04] deu verdadeiro.
[19:04 - 19:05] Eu vou entrar.
[19:05 - 19:06] Aí ele vai falar assim,
[19:06 - 19:07] quem que é você
[19:07 - 19:10] e o que você pode fazer?
[19:12 - 19:12] Então,
[19:12 - 19:13] quando você vai lidar
[19:13 - 19:14] com as APIs
[19:14 - 19:15] Keys da Evolution,
[19:15 - 19:17] eu gosto de entender
[19:17 - 19:20] que a API Key Global,
[19:20 - 19:21] ela junta,
[19:21 - 19:24] ela é uma API Key Root,
[19:24 - 19:25] vamos dizer assim,
[19:25 - 19:25] raiz.
[19:26 - 19:27] Ela faz a autenticação
[19:27 - 19:30] e ela tira qualquer regra,
[19:30 - 19:31] qualquer limitação
[19:31 - 19:33] de autorização.
[19:34 - 19:34] Ou seja,
[19:34 - 19:36] com a API Key Global,
[19:36 - 19:38] você não só loga
[19:38 - 19:39] na Evolution,
[19:39 - 19:40] você entra na Evolution,
[19:40 - 19:41] mas você faz
[19:41 - 19:42] o que você quiser
[19:42 - 19:42] ali dentro.
[19:44 - 19:46] Já com a API Key
[19:46 - 19:47] de instância,
[19:47 - 19:48] você vai conseguir
[19:48 - 19:49] entrar na Evolution,
[19:50 - 19:50] porém,
[19:50 - 19:51] tem uma série
[19:51 - 19:52] de limitações.
[19:53 - 19:53] Por exemplo,
[19:53 - 19:54] você não pode ver
[19:54 - 19:56] instâncias dos amiguinhos.
[19:57 - 19:57] Luiz,
[19:57 - 19:58] tem cinco clientes lá.
[19:59 - 20:00] Se você pede
[20:00 - 20:01] para listar a instância,
[20:01 - 20:02] com a API Key Global,
[20:03 - 20:03] você vai listar
[20:03 - 20:04] todas as instâncias.
[20:04 - 20:05] Você é o dono,
[20:05 - 20:06] você é o chefe ali.
[20:07 - 20:08] Com a API Key de instância,
[20:09 - 20:10] você só vai listar
[20:10 - 20:11] aquela instância
[20:11 - 20:12] associada
[20:12 - 20:13] com aquela API Key.
[20:14 - 20:15] Então,
[20:15 - 20:16] essa que é a autorização.
[20:16 - 20:17] Você só é autorizado
[20:17 - 20:18] a ver o seu.
[20:18 - 20:20] Você não é autorizado
[20:20 - 20:22] a configurar a Evolution.
[20:22 - 20:23] Você não é autorizado
[20:23 - 20:25] a criar instâncias.
[20:25 - 20:26] Você não é autorizado
[20:26 - 20:27] a mexer em nada
[20:27 - 20:28] que não é seu.
[20:29 - 20:30] Já com a API Key Global,
[20:30 - 20:30] pessoal,
[20:31 - 20:32] literalmente faz tudo.
[20:33 - 20:34] Com a API Key Global,
[20:34 - 20:35] eu posso enviar mensagem
[20:35 - 20:37] para qualquer número
[20:37 - 20:37] conectado ali.
[20:38 - 20:38] Vocês têm noção
[20:38 - 20:39] do perigo disso?
[20:40 - 20:41] Não é um exemplo
[20:41 - 20:42] de brincadeira, gente.
[20:42 - 20:42] Vocês não fiquem bravos
[20:42 - 20:43] comigo, tá?
[20:43 - 20:43] É só uma piada,
[20:43 - 20:45] mas eu posso muito bem
[20:45 - 20:46] pegar todos os clientes
[20:46 - 20:47] que estão ali
[20:47 - 20:49] e mandar pornografia,
[20:50 - 20:51] mandar negão do WhatsApp,
[20:51 - 20:52] eu posso fazer o que eu quiser ali.
[20:53 - 20:54] Está permitido.
[20:55 - 20:57] A API Key Global,
[20:57 - 20:58] eu posso enviar uma mensagem
[20:58 - 20:59] para qualquer número ali.
[21:00 - 21:02] Então, tem que ter um...
[21:02 - 21:02] De novo, pessoal,
[21:02 - 21:04] não é porque é no code,
[21:04 - 21:05] não é porque é low code,
[21:05 - 21:06] não é porque eu uso a NATN,
[21:06 - 21:07] não é porque não é programador
[21:07 - 21:09] que vocês estão isentos
[21:09 - 21:11] dessa responsabilidade.
[21:12 - 21:13] Então, é muito importante
[21:13 - 21:14] entender o que é autorização,
[21:14 - 21:15] o que é autenticação.
[21:16 - 21:17] Elas são duas coisas diferentes,
[21:17 - 21:18] mas que se completam.
[21:18 - 21:19] E é importante entender
[21:19 - 21:20] como é que isso
[21:20 - 21:21] na Evolution funciona.
[21:22 - 21:23] Porque a Evolution, pessoal,
[21:23 - 21:24] ela é muito simples
[21:24 - 21:26] na questão de autorização.
[21:28 - 21:29] Então, basicamente é,
[21:29 - 21:31] se você está com a Global,
[21:32 - 21:33] com a PIC Global,
[21:33 - 21:35] com ela em mãos,
[21:36 - 21:38] você consegue criar instâncias,
[21:39 - 21:40] apagar instâncias.
[21:41 - 21:42] Então, eu consigo apagar a instância
[21:42 - 21:43] do outro amiguinho ali.
[21:44 - 21:46] Eu consigo criar uma nova instância.
[21:46 - 21:48] Eu consigo enviar uma mensagem.
[21:48 - 21:50] Eu posso configurar ou desconfigurar
[21:50 - 21:51] o typebot dele,
[21:51 - 21:52] o DeFi dele.
[21:52 - 21:55] Agora, se eu estou só com a minha
[21:55 - 21:56] API Key de instância,
[21:56 - 21:58] eu só consigo fazer isso
[21:58 - 21:59] na minha instância.
[21:59 - 22:01] Eu não vou nem saber
[22:01 - 22:02] que existem outras instâncias ali.
[22:03 - 22:04] A autorização,
[22:04 - 22:06] ela remove até isso.
[22:06 - 22:08] Se eu pedir para listar a instância,
[22:09 - 22:10] vai vir só a minha.
[22:10 - 22:13] Mesmo existir outras 20 instâncias ali.
[22:13 - 22:14] Então, pessoal,
[22:14 - 22:16] isso aqui é um ponto muito importante,
[22:16 - 22:17] muito sério.
[22:17 - 22:18] De novo,
[22:18 - 22:20] não é só um item técnico,
[22:20 - 22:21] tem a ver com lei,
[22:21 - 22:21] com tudo.
[22:22 - 22:23] Então, vocês têm que ficar
[22:23 - 22:24] muito atentos.
[22:24 - 22:24] Então,
[22:25 - 22:26] API Key Global,
[22:27 - 22:29] você vai visualizar tudo.
[22:29 - 22:31] API Key de instâncias,
[22:31 - 22:32] você só vai ver
[22:32 - 22:33] o mundinho da instância.
[22:34 - 22:35] Então, isso aqui, pessoal,
[22:35 - 22:36] tem que estar,
[22:36 - 22:37] escreve no papel,
[22:37 - 22:38] põe no espelho do banheiro lá.
[22:39 - 22:40] Vocês fazem o que vocês quiserem,
[22:40 - 22:41] mas, pelo amor de Deus,
[22:41 - 22:43] nunca dei uma API Key Global
[22:43 - 22:45] na mão de um cliente.
[22:45 - 22:46] Não pode.
[22:46 - 22:47] A não ser,
[22:47 - 22:48] e aí, de novo,
[22:48 - 22:49] com muitas ressalvas,
[22:49 - 22:52] eu nem sei que eu concordo
[22:52 - 22:53] com isso que eu vou falar
[22:53 - 22:53] para vocês agora.
[22:54 - 22:55] Mas assim,
[22:55 - 22:55] Luiz,
[22:55 - 22:56] é do cliente,
[22:56 - 22:57] ele é o dono.
[22:58 - 22:58] Beleza.
[22:59 - 23:00] Mesmo assim, pessoal,
[23:00 - 23:01] mesmo ele sendo dono,
[23:01 - 23:02] eu ainda daria uma API
[23:02 - 23:03] de instância para ele.
[23:03 - 23:04] Eu falo, cara,
[23:04 - 23:05] isso aqui é só para
[23:05 - 23:07] não dar bobeira,
[23:07 - 23:08] só para não acontecer bobeira,
[23:08 - 23:09] só para você não fazer
[23:09 - 23:09] uma coisa
[23:09 - 23:10] numa sexta-feira à noite,
[23:11 - 23:12] que eu estou lá
[23:12 - 23:12] no grupo de oração,
[23:12 - 23:13] eu vou ter que sair de casa
[23:13 - 23:14] e voltar aqui
[23:14 - 23:14] para poder arrumar
[23:14 - 23:15] isso aí que você fez.
[23:16 - 23:16] Então, pessoal,
[23:16 - 23:17] entenda,
[23:18 - 23:19] é uma questão de segurança,
[23:20 - 23:22] principalmente de segurança,
[23:22 - 23:23] de autenticação
[23:23 - 23:24] e de autorização.
[23:24 - 23:24] Então,
[23:25 - 23:27] não brinquem com isso,
[23:27 - 23:27] tá, gente?
[23:27 - 23:28] Não brinquem.
[23:28 - 23:28] Então,
[23:29 - 23:29] API que é global.
[23:30 - 23:31] Se você é o gestor,
[23:31 - 23:32] eu recomendo
[23:32 - 23:33] que você negocie
[23:33 - 23:34] com o cliente,
[23:35 - 23:36] que você apresente
[23:36 - 23:37] para ele a ferramenta,
[23:37 - 23:38] já considerando
[23:38 - 23:39] que isso daqui
[23:39 - 23:40] é seu.
[23:41 - 23:42] Você é gestor.
[23:43 - 23:44] O cliente,
[23:44 - 23:45] ele vai ter,
[23:46 - 23:47] se for necessário
[23:47 - 23:47] da gente,
[23:48 - 23:48] porque às vezes,
[23:49 - 23:50] a gente dá as coisas
[23:50 - 23:50] para o cliente
[23:50 - 23:51] de acesso
[23:51 - 23:52] sem ele precisar.
[23:52 - 23:54] ele vai acessar
[23:54 - 23:55] só de curioso mesmo.
[23:56 - 23:57] Às vezes,
[23:57 - 23:58] você vai pegar uma agência
[23:58 - 24:00] e sempre tem,
[24:00 - 24:00] pessoal,
[24:00 - 24:01] sempre tem.
[24:01 - 24:02] Ah,
[24:02 - 24:02] tem um rapazinho
[24:02 - 24:03] aqui da TI,
[24:03 - 24:04] a menina ali da TI.
[24:05 - 24:05] Nossa,
[24:05 - 24:05] isso aí,
[24:06 - 24:06] pessoal,
[24:06 - 24:07] para dar errado,
[24:07 - 24:08] já deu errado,
[24:08 - 24:09] na verdade, né?
[24:09 - 24:10] O problema é que você
[24:10 - 24:10] entrou no meio
[24:10 - 24:11] do negócio errado ali,
[24:11 - 24:11] entendeu?
[24:12 - 24:12] Então, pessoal,
[24:13 - 24:14] se o cliente insistir,
[24:15 - 24:16] dá acesso para ele.
[24:16 - 24:17] Nunca seja solícito
[24:17 - 24:18] de falar assim,
[24:18 - 24:18] ô cliente,
[24:18 - 24:19] olha aqui,
[24:19 - 24:21] você pode acessar
[24:21 - 24:21] a sua evolução,
[24:22 - 24:22] puxa aqui,
[24:22 - 24:23] ele vai mexer,
[24:24 - 24:24] ele vai estragar
[24:24 - 24:25] alguma coisa,
[24:25 - 24:25] pessoal.
[24:26 - 24:26] Então,
[24:26 - 24:27] fica muito esperto
[24:27 - 24:28] com isso.
[24:29 - 24:29] Se for dar para o cliente
[24:29 - 24:30] algum tipo de acesso,
[24:31 - 24:33] se precisar,
[24:33 - 24:34] dá o da instância,
[24:35 - 24:35] tá gente?
[24:35 - 24:35] Então,
[24:35 - 24:36] já muda a sua cabeça
[24:36 - 24:37] para pensar assim,
[24:38 - 24:38] isso aqui é meu
[24:38 - 24:40] como gestor,
[24:40 - 24:42] enquanto eu for o gestor,
[24:43 - 24:44] isso aqui é meu.
[24:44 - 24:45] Se um dia eu for embora,
[24:45 - 24:46] aí eu pego essa granada aqui
[24:46 - 24:47] e jogo na mão do cliente
[24:47 - 24:47] e falo assim,
[24:47 - 24:48] ah, amigão,
[24:48 - 24:48] agora é seu,
[24:48 - 24:49] segura essa bucha aí.
[24:50 - 24:51] Esse daqui é do cliente.
[24:52 - 24:53] Lembrando,
[24:53 - 24:53] pessoal,
[24:53 - 24:54] que mesmo com isso daqui,
[24:55 - 24:57] ele ainda consegue desconfigurar,
[24:57 - 24:58] ele ainda consegue fazer
[24:58 - 24:59] coisa errada ainda.
[24:59 - 25:00] Mas menos mal,
[25:00 - 25:01] porque ele vai fazendo um só.
[25:01 - 25:02] Aqui ele vai fazer em tudo.
[25:03 - 25:04] Então,
[25:04 - 25:04] pessoal,
[25:04 - 25:05] de novo,
[25:05 - 25:05] tá?
[25:05 - 25:06] Presta muita atenção
[25:06 - 25:07] nisso daqui,
[25:07 - 25:07] porque,
[25:07 - 25:07] olha,
[25:08 - 25:08] eu já peguei o workflow
[25:08 - 25:09] do NateN
[25:09 - 25:10] que tinha a API
[25:10 - 25:11] que global lá.
[25:12 - 25:13] Os caras compartilham
[25:13 - 25:13] em grupos daí,
[25:14 - 25:15] compartilham em loja,
[25:15 - 25:16] compartilham em fórum,
[25:17 - 25:17] a API que global
[25:17 - 25:18] do cara lá.
[25:19 - 25:19] Qualquer um,
[25:19 - 25:20] pessoal,
[25:20 - 25:20] qualquer um de vocês aqui
[25:20 - 25:21] que fizer esse curso
[25:21 - 25:22] vai falar assim,
[25:22 - 25:22] nossa,
[25:22 - 25:22] que legal,
[25:22 - 25:23] vou zoar.
[25:23 - 25:23] Nossa,
[25:23 - 25:24] mas vou zoar,
[25:24 - 25:25] vou zoar bonito.
[25:25 - 25:26] Então,
[25:26 - 25:27] se aqui já é problemático,
[25:27 - 25:28] você imagina isso daqui.
[25:29 - 25:30] Então,
[25:30 - 25:31] vale a regra,
[25:31 - 25:31] pessoal,
[25:31 - 25:32] desculpa eu ser chato
[25:32 - 25:33] de falar pra vocês daí,
[25:33 - 25:34] eu sei que é uma coisa
[25:34 - 25:36] que é chato de falar,
[25:36 - 25:40] mas você sendo um programador
[25:40 - 25:41] da era no code,
[25:42 - 25:45] você vai ter a mesma responsabilidade,
[25:45 - 25:46] vai cair nas suas costas.
[25:47 - 25:48] Se você não for esperto aqui,
[25:48 - 25:50] você está lascado,
[25:50 - 25:50] tá?
[25:50 - 25:50] Então,
[25:51 - 25:52] que fique bem claro
[25:52 - 25:52] essa diferença aqui,
[25:52 - 25:53] tá, pessoal?
[25:54 - 25:55] Outro ponto importante
[25:55 - 25:56] quando a gente fala
[25:56 - 25:57] de instâncias
[25:57 - 25:58] e na Evolution 2
[25:58 - 25:59] ficou muito,
[25:59 - 26:00] mas muito,
[26:01 - 26:02] infinitamente melhor
[26:02 - 26:04] é o uso de proxy.
[26:05 - 26:05] Então,
[26:05 - 26:05] é assim,
[26:05 - 26:05] pessoal,
[26:06 - 26:07] vamos colocar de novo
[26:07 - 26:08] lá os pingos no Z,
[26:08 - 26:09] tá?
[26:10 - 26:12] Evitar usar mais de um,
[26:12 - 26:14] mais de uma instância
[26:14 - 26:15] numa instalação.
[26:15 - 26:16] Mas eu sei que vocês
[26:16 - 26:17] vão ignorar isso daí
[26:17 - 26:20] e vocês vão tacar a instância
[26:20 - 26:21] na instalação.
[26:21 - 26:22] De novo,
[26:22 - 26:22] não está errado.
[26:23 - 26:24] Só usa
[26:24 - 26:25] com o que eu já expliquei
[26:25 - 26:25] de vocês aqui,
[26:25 - 26:26] só fique esperto
[26:26 - 26:28] na hora de gerenciar isso daí,
[26:28 - 26:28] tá?
[26:29 - 26:30] Tecnicamente não está errado.
[26:30 - 26:31] Pode ser
[26:31 - 26:32] em relação a negócio.
[26:33 - 26:34] Só que daí tem
[26:34 - 26:34] um outro problema,
[26:35 - 26:35] pessoal.
[26:36 - 26:37] Lembra
[26:37 - 26:39] que caso você use
[26:39 - 26:40] a versão não oficial,
[26:41 - 26:42] é a Evolution
[26:42 - 26:43] que vai fazer
[26:43 - 26:44] a conexão
[26:44 - 26:44] com o WhatsApp.
[26:45 - 26:45] Então,
[26:45 - 26:46] você vem aqui
[26:46 - 26:47] do seu NATN,
[26:47 - 26:48] do seu chatute,
[26:49 - 26:49] do post,
[26:50 - 26:50] mas do que for,
[26:51 - 26:51] você manda
[26:51 - 26:52] uma mensagem
[26:52 - 26:54] para a Evolution
[26:54 - 26:56] e a Evolution
[26:56 - 26:57] vai chamar
[26:57 - 26:57] a API do WhatsApp.
[26:58 - 26:58] Você não está
[26:58 - 26:59] diretamente
[26:59 - 27:00] chamando a API
[27:00 - 27:00] do WhatsApp.
[27:01 - 27:02] Quando você pega
[27:02 - 27:02] o seu celular,
[27:02 - 27:03] você manda um oi
[27:03 - 27:04] aqui para alguém,
[27:05 - 27:06] você pegou o celular,
[27:06 - 27:06] mandou oi,
[27:08 - 27:08] está saindo
[27:08 - 27:09] do meu IP aqui,
[27:09 - 27:10] está saindo
[27:10 - 27:10] desse aparelho aqui,
[27:11 - 27:11] da minha rede.
[27:12 - 27:13] Então,
[27:13 - 27:13] entenda
[27:13 - 27:15] que isso aí
[27:15 - 27:16] é um ponto importante
[27:16 - 27:16] do seguinte,
[27:17 - 27:17] como será que o WhatsApp
[27:17 - 27:18] enxerga isso?
[27:18 - 27:19] Pô,
[27:19 - 27:19] o Luiz está aqui,
[27:20 - 27:20] pinda a manhã gaba,
[27:20 - 27:21] mandando mensagem.
[27:22 - 27:23] Ao mesmo tempo,
[27:24 - 27:24] né,
[27:24 - 27:25] porque é automação,
[27:25 - 27:26] ao mesmo tempo,
[27:26 - 27:28] o Luiz está em Helsinki,
[27:29 - 27:30] está lá na Finlândia,
[27:30 - 27:31] está lá no sul da Europa,
[27:32 - 27:33] em algum canto da Europa,
[27:34 - 27:34] ao mesmo tempo,
[27:34 - 27:35] mandando mensagem.
[27:35 - 27:35] De forma,
[27:35 - 27:36] como assim,
[27:36 - 27:37] o cara é o flash
[27:37 - 27:38] para estar em dois continentes
[27:38 - 27:39] ao mesmo tempo?
[27:39 - 27:40] Então,
[27:40 - 27:41] entenda pessoal,
[27:41 - 27:42] que isso aí pode gerar
[27:42 - 27:43] um certo problema.
[27:43 - 27:44] Mais para frente,
[27:44 - 27:44] a gente vai ter uma aula
[27:44 - 27:45] falando só sobre teoriza
[27:45 - 27:46] e conspiração
[27:46 - 27:48] do WhatsApp.
[27:49 - 27:49] Então,
[27:49 - 27:49] aqui pessoal,
[27:50 - 27:51] o uso do proxy,
[27:51 - 27:52] ele se faz necessário,
[27:52 - 27:54] porque eu tenho que
[27:54 - 27:55] enganar o WhatsApp,
[27:55 - 27:56] mas eu tenho que enganar
[27:56 - 27:57] muito bem.
[27:58 - 27:58] Não tem aquela frase
[27:58 - 28:00] que fala que não basta
[28:00 - 28:01] a mulher de César ser boa,
[28:01 - 28:03] ela tem que parecer boa.
[28:03 - 28:04] É a mesma coisa pessoal,
[28:04 - 28:06] não basta eu estar na regra.
[28:06 - 28:06] Eu estou,
[28:07 - 28:07] ah Luiz,
[28:07 - 28:08] eu não mando bobeira,
[28:08 - 28:09] só mando mensagem
[28:09 - 28:09] para cliente,
[28:09 - 28:10] beleza cara,
[28:10 - 28:11] mas entenda que você está
[28:11 - 28:13] em dois continentes diferentes.
[28:14 - 28:15] O WhatsApp vai falar assim,
[28:15 - 28:15] ah cara,
[28:16 - 28:16] você está me enganando.
[28:17 - 28:17] Entendeu?
[28:17 - 28:18] Então,
[28:18 - 28:19] o uso do proxy pessoal,
[28:19 - 28:19] o que é?
[28:19 - 28:20] O proxy,
[28:20 - 28:21] ele é um intermediário.
[28:21 - 28:21] Então,
[28:21 - 28:22] olha que legal que é.
[28:23 - 28:24] Da minha casa,
[28:24 - 28:26] eu mando uma mensagem,
[28:26 - 28:27] vai direto
[28:27 - 28:29] para o WhatsApp.
[28:30 - 28:31] Se eu usar um proxy
[28:31 - 28:32] na Evolution,
[28:32 - 28:33] o que ele vai fazer aqui?
[28:33 - 28:34] A hora que eu mandar
[28:34 - 28:35] uma mensagem
[28:35 - 28:36] do chat útil,
[28:36 - 28:36] por exemplo,
[28:37 - 28:38] ele vai mandar
[28:38 - 28:38] para a Evolution,
[28:39 - 28:41] só que não é a Evolution
[28:41 - 28:42] que se conecta
[28:42 - 28:43] diretamente com o WhatsApp.
[28:43 - 28:45] Vai passar por esse proxy.
[28:45 - 28:46] É esse proxy
[28:46 - 28:47] que faz a conexão
[28:47 - 28:48] com o WhatsApp.
[28:49 - 28:49] Então,
[28:49 - 28:50] na prática,
[28:50 - 28:51] tecnicamente,
[28:52 - 28:52] quando o WhatsApp
[28:52 - 28:53] recebe a conexão,
[28:53 - 28:54] o IP
[28:54 - 28:56] que fez a conexão,
[28:56 - 28:57] não é o IP
[28:57 - 28:58] da máquina da Evolution,
[28:58 - 28:59] é o IP do proxy.
[29:00 - 29:01] E você consegue contratar,
[29:02 - 29:02] pessoal,
[29:02 - 29:03] a gente vai ter uma aula
[29:03 - 29:03] disso ainda essa semana,
[29:04 - 29:05] você consegue contratar
[29:05 - 29:07] plataformas de proxy
[29:07 - 29:08] que inclusive
[29:08 - 29:09] ficam mudando
[29:09 - 29:09] de IP para você.
[29:09 - 29:11] É um comportamento,
[29:11 - 29:11] pessoal,
[29:11 - 29:12] aqui no 3G.
[29:12 - 29:13] Eu moro no interior,
[29:13 - 29:14] interior assim,
[29:14 - 29:15] o nosso IP aqui
[29:15 - 29:16] é praticamente fixo
[29:16 - 29:17] de residencial.
[29:18 - 29:19] Mas o celular,
[29:19 - 29:19] pessoal,
[29:19 - 29:20] se você reiniciar ele,
[29:20 - 29:22] se você entra no elevador,
[29:22 - 29:22] se você entra no elevador,
[29:22 - 29:23] já é outro IP.
[29:24 - 29:24] Então,
[29:24 - 29:25] é um comportamento
[29:25 - 29:25] mais humano
[29:25 - 29:27] de ficar mudando de IP
[29:27 - 29:28] de aparelho móvel.
[29:29 - 29:29] Então,
[29:30 - 29:31] é um ponto legal
[29:31 - 29:32] porque o proxy,
[29:32 - 29:34] ele vai ser uma camada a mais
[29:34 - 29:36] para você enganar muito bem
[29:36 - 29:37] a meta
[29:37 - 29:38] na hora de você usar a Evolution.
[29:39 - 29:40] Então,
[29:40 - 29:42] ele vai evitar você
[29:42 - 29:44] de usar o IP da VPS.
[29:45 - 29:45] E qual é o problema
[29:45 - 29:46] de usar o IP da VPS,
[29:46 - 29:46] pessoal?
[29:47 - 29:47] Vamos supor,
[29:47 - 29:49] a situação que vocês vão fazer
[29:49 - 29:49] com certeza
[29:49 - 29:51] de colocar mais de um cliente
[29:51 - 29:52] no mesmo IP.
[29:53 - 29:54] Lá na meta,
[29:55 - 29:56] tem os níveis de banimento.
[29:56 - 29:58] Um dos níveis de banimento
[29:58 - 29:59] é o banimento do IP.
[30:01 - 30:01] Então,
[30:02 - 30:03] eu tenho cinco clientes
[30:03 - 30:04] na mesma VPS.
[30:05 - 30:06] Se eu não uso o proxy,
[30:06 - 30:07] um cliente A,
[30:07 - 30:08] que é o primeiro cliente,
[30:09 - 30:10] ele fez bobeira.
[30:11 - 30:11] Começou a mandar
[30:11 - 30:12] anúncio de política.
[30:12 - 30:13] Por exemplo,
[30:13 - 30:13] um pouco,
[30:13 - 30:14] começou a banir ele.
[30:14 - 30:15] Começou a dar
[30:15 - 30:16] marcação de spam nele.
[30:17 - 30:18] Se ele entrar
[30:18 - 30:20] no Blacklist de IP,
[30:21 - 30:22] todos os outros quatro
[30:22 - 30:23] que estão com ele
[30:23 - 30:23] na mesma máquina
[30:23 - 30:24] não vão conseguir
[30:24 - 30:25] enviar mensagem também.
[30:25 - 30:26] Ou seja,
[30:26 - 30:27] vão rodar junto
[30:27 - 30:27] de bobeira ali.
[30:28 - 30:29] Lembra que a gente
[30:29 - 30:29] foi ouvir da mãe da gente
[30:29 - 30:30] e disse,
[30:30 - 30:30] ah,
[30:30 - 30:30] não ando com uma companhia
[30:30 - 30:32] e você vai rodar junto.
[30:32 - 30:33] É isso.
[30:33 - 30:34] Então, pessoal,
[30:35 - 30:36] o bom do proxy
[30:36 - 30:36] é que eu posso ter
[30:36 - 30:37] uma VPS,
[30:38 - 30:38] uma máquina,
[30:39 - 30:40] na Hatchner,
[30:40 - 30:41] no DigitalOcean,
[30:42 - 30:42] em qualquer lugar daí.
[30:43 - 30:43] Aí não interessa
[30:43 - 30:44] onde que roda.
[30:45 - 30:46] E aí,
[30:46 - 30:47] essa minha máquina,
[30:47 - 30:48] essa minha Evolution,
[30:48 - 30:49] quando ela for enviar
[30:49 - 30:50] a mensagem para o WhatsApp,
[30:50 - 30:51] ela passa pelo proxy
[30:51 - 30:52] e o proxy reenvia.
[30:52 - 30:53] Eu posso,
[30:53 - 30:53] inclusive,
[30:54 - 30:56] através dessa mesma
[30:56 - 30:57] instalação,
[30:57 - 30:59] cada instância minha
[30:59 - 31:00] usar um proxy diferente.
[31:00 - 31:01] Cada cliente
[31:01 - 31:02] contratar um proxy diferente.
[31:03 - 31:04] Então,
[31:04 - 31:06] eu tenho várias instâncias,
[31:06 - 31:07] mas cada um,
[31:07 - 31:08] na prática mesmo,
[31:08 - 31:09] envia de um IP diferente.
[31:10 - 31:10] Então,
[31:10 - 31:11] se um cara desse
[31:11 - 31:12] faz bobeira,
[31:13 - 31:13] os outros,
[31:14 - 31:14] assim,
[31:14 - 31:15] eles não estão
[31:15 - 31:15] no mesmo IP.
[31:16 - 31:16] Então,
[31:16 - 31:17] esse cara sai
[31:17 - 31:18] e os outros continuam.
[31:19 - 31:19] Então,
[31:19 - 31:20] o proxy,
[31:20 - 31:20] pessoal,
[31:20 - 31:21] aqui no curso,
[31:21 - 31:21] eu vou colocar ele
[31:21 - 31:23] como recomendadíssimo.
[31:24 - 31:24] Eu não vou pôr
[31:24 - 31:25] como obrigatório,
[31:25 - 31:26] porque não existe
[31:26 - 31:27] uma maneira de usar ele.
[31:27 - 31:28] Acho que não tem ali
[31:28 - 31:29] um proxy gratuito.
[31:30 - 31:31] E se tiver,
[31:31 - 31:31] pessoal,
[31:31 - 31:32] é o tipo de coisa
[31:32 - 31:32] que é tão baratinho
[31:32 - 31:33] de utilizar,
[31:33 - 31:33] que nem compensa
[31:33 - 31:34] usar o gratuito.
[31:35 - 31:35] Mas,
[31:35 - 31:36] eu não vou pôr
[31:36 - 31:37] como obrigatório,
[31:37 - 31:38] porque eu vou recomendar
[31:38 - 31:38] que vocês assinem
[31:38 - 31:39] um serviço
[31:39 - 31:40] para usar ele.
[31:40 - 31:40] Mas,
[31:41 - 31:43] 2 dólares por mês,
[31:43 - 31:44] vocês vão pagar
[31:44 - 31:44] 3 dólares por mês
[31:44 - 31:45] que vocês vão pagar
[31:45 - 31:46] para poder usar lá
[31:46 - 31:47] mais de 100 números de IP.
[31:49 - 31:49] Então,
[31:49 - 31:50] eu acho que vale a pena,
[31:50 - 31:50] pessoal,
[31:50 - 31:51] investir no proxy
[31:51 - 31:52] se você for usar
[31:52 - 31:53] a não oficial,
[31:54 - 31:55] principalmente
[31:55 - 31:55] para que você não
[31:55 - 31:57] use o IP da VPS.
[31:58 - 31:58] E também,
[31:58 - 31:59] pessoal,
[31:59 - 32:00] acontece com uma certa
[32:00 - 32:01] frequência,
[32:02 - 32:04] principalmente em provedores
[32:04 - 32:05] menores,
[32:06 - 32:08] de você ter problema
[32:08 - 32:09] com um IP
[32:09 - 32:10] com histórico ruim.
[32:11 - 32:12] eu brinco muito,
[32:13 - 32:13] pessoal,
[32:13 - 32:13] aqui no curso
[32:13 - 32:14] em relação a contábil.
[32:16 - 32:17] Brinco bastante mesmo
[32:17 - 32:18] em relação a contábil.
[32:18 - 32:19] Mas,
[32:19 - 32:20] a contábil,
[32:20 - 32:21] ela tem uma característica
[32:21 - 32:22] e a Retner
[32:22 - 32:23] também tem,
[32:24 - 32:25] de quando você apaga
[32:25 - 32:26] uma VPS
[32:26 - 32:27] e cria outra,
[32:27 - 32:28] tem uma grande chance
[32:28 - 32:28] de você receber
[32:28 - 32:29] o mesmo IP.
[32:30 - 32:31] Então,
[32:31 - 32:31] às vezes,
[32:31 - 32:32] você apagou uma VPS
[32:32 - 32:33] e contratou outra,
[32:33 - 32:34] ela vem com o mesmo IP.
[32:35 - 32:35] Então,
[32:35 - 32:36] numa situação
[32:36 - 32:37] que um cliente
[32:37 - 32:38] foi banido lá
[32:38 - 32:38] pelo IP,
[32:39 - 32:40] você quer remover
[32:40 - 32:40] aquele IP
[32:40 - 32:42] até você criar uma VPS
[32:42 - 32:43] que vem com uma IP
[32:43 - 32:43] nova,
[32:43 - 32:44] é mais complicado.
[32:45 - 32:45] Na contábil,
[32:46 - 32:46] eu não tenho controle
[32:46 - 32:48] sobre os IPs.
[32:48 - 32:49] Na Retner,
[32:49 - 32:50] eu já tenho controle
[32:50 - 32:51] sobre os IPs.
[32:51 - 32:52] Inclusive,
[32:52 - 32:53] no nosso curso de Ressner,
[32:53 - 32:53] eu mostro até como
[32:53 - 32:55] você pode alocar IPs
[32:55 - 32:57] para deixar os seus IPs
[32:57 - 32:57] já guardadinho,
[32:58 - 32:58] você paga baratinho
[32:58 - 32:59] para ter o IP ali
[32:59 - 33:00] para falar assim,
[33:00 - 33:01] eu sei que o dia
[33:01 - 33:02] que eu for usar esse IP aqui,
[33:03 - 33:04] ele está limpinho
[33:04 - 33:05] porque ele está aqui
[33:05 - 33:05] três meses,
[33:06 - 33:06] quatro meses,
[33:06 - 33:07] seis meses
[33:07 - 33:08] paradinho aqui comigo.
[33:08 - 33:09] Então,
[33:09 - 33:09] eu sei que ninguém
[33:09 - 33:10] acabou de fazer
[33:10 - 33:11] sacanagem com ele.
[33:12 - 33:12] Então,
[33:13 - 33:14] evita esse problema
[33:14 - 33:15] de ter IP
[33:15 - 33:16] com histórico ruim,
[33:16 - 33:16] tá gente?
[33:17 - 33:17] Até porque,
[33:18 - 33:18] pessoal,
[33:18 - 33:18] às vezes,
[33:18 - 33:19] no dia a dia,
[33:19 - 33:20] na correria aí,
[33:20 - 33:21] tem cliente,
[33:21 - 33:21] pessoal,
[33:21 - 33:22] o que faz mesmo,
[33:22 - 33:22] às vezes,
[33:22 - 33:23] não é nem questão
[33:23 - 33:24] de fazer por maldade,
[33:24 - 33:24] às vezes,
[33:24 - 33:25] a estratégia foi ruim mesmo.
[33:26 - 33:27] Vocês que vão listar,
[33:27 - 33:28] vão trabalhar,
[33:28 - 33:28] às vezes,
[33:28 - 33:30] só com a questão técnica,
[33:30 - 33:31] só com a hospedagem,
[33:32 - 33:33] vocês talvez não tenham
[33:33 - 33:33] nem controle
[33:33 - 33:34] sobre o que o cliente
[33:34 - 33:35] está mandando ali.
[33:36 - 33:36] Tem gente,
[33:36 - 33:36] pessoal,
[33:36 - 33:37] que manda copy ruim,
[33:38 - 33:38] manda,
[33:38 - 33:39] acontece,
[33:39 - 33:39] todo mundo,
[33:39 - 33:40] quem nunca,
[33:40 - 33:40] né,
[33:40 - 33:41] passou por isso daí.
[33:42 - 33:42] Então,
[33:43 - 33:43] o WhatsApp,
[33:43 - 33:44] por ser um mecanismo
[33:44 - 33:45] muito bom,
[33:45 - 33:46] porém,
[33:46 - 33:47] muito sensível,
[33:47 - 33:49] porque vai ter vários filtros ali,
[33:49 - 33:50] tem uma questão também
[33:50 - 33:51] de reputação das pessoas
[33:51 - 33:52] que recebem a mensagem,
[33:53 - 33:54] pode marcar lá que é spam,
[33:55 - 33:55] né,
[33:55 - 33:55] Então,
[33:55 - 33:58] acaba que você pode ter um IP
[33:58 - 33:59] com histórico ruim.
[34:00 - 34:00] E aí,
[34:00 - 34:01] o que acontece?
[34:01 - 34:01] Luiz,
[34:01 - 34:02] eu vou ter que refazer
[34:02 - 34:03] toda a minha máquina?
[34:04 - 34:04] Eu vou ter que,
[34:04 - 34:05] nossa,
[34:05 - 34:06] eu vou ter que pegar todos
[34:06 - 34:06] os meus clientes,
[34:06 - 34:08] reconectar todos os meus clientes?
[34:08 - 34:09] Não.
[34:09 - 34:10] É só você ir lá
[34:10 - 34:11] e trocar o proxy.
[34:11 - 34:12] Você troca o proxy
[34:12 - 34:13] sem reiniciar nada,
[34:14 - 34:14] sem fazer nada,
[34:14 - 34:15] o cliente não vai nem saber
[34:15 - 34:15] o que aconteceu.
[34:16 - 34:17] Por quê?
[34:17 - 34:19] Porque não caiu no IP da VPS.
[34:19 - 34:20] Talvez caia o problema
[34:20 - 34:21] lá no IP do proxy.
[34:22 - 34:22] E aí,
[34:22 - 34:23] é só você trocar o IP do proxy,
[34:23 - 34:24] manda ele rotacionar lá o IP.
[34:26 - 34:26] Então,
[34:27 - 34:28] fica mais fácil para vocês,
[34:28 - 34:29] eu vou mostrar para vocês
[34:29 - 34:30] um serviço
[34:30 - 34:32] que ele faz até de maneira automática
[34:32 - 34:34] esse giro de IPs aí, né?
[34:34 - 34:34] Então,
[34:35 - 34:36] é bom, pessoal,
[34:36 - 34:37] porque ajuda no gerenciamento,
[34:38 - 34:39] vocês como gestores,
[34:40 - 34:40] vocês vão ter que tomar
[34:40 - 34:41] essas decisões,
[34:41 - 34:42] tem que saber esses truques.
[34:43 - 34:43] Luiz,
[34:43 - 34:44] eu preciso apagar tudo?
[34:44 - 34:44] Não, cara,
[34:44 - 34:46] vamos usar proxy, né?
[34:46 - 34:47] O único sistema ali
[34:47 - 34:48] que vai poder ter
[34:48 - 34:49] alguma relação negativa
[34:49 - 34:50] com o IP
[34:50 - 34:51] vai ser a Evolution.
[34:51 - 34:52] O Chatute não tem,
[34:52 - 34:53] o DeFi não tem,
[34:54 - 34:55] o Typebot não tem,
[34:55 - 34:55] o NTN não tem,
[34:56 - 34:58] mas o NTN pode ter.
[34:58 - 34:59] Mas o...
[34:59 - 35:02] a Evolution mais ainda,
[35:02 - 35:02] tá, gente?
[35:03 - 35:05] Se você for usar o oficial,
[35:05 - 35:06] eu vou até colocar para vocês
[35:06 - 35:07] aqui a perninha mais,
[35:07 - 35:13] A API oficial não precisa
[35:13 - 35:16] de proxy.
[35:16 - 35:16] Em teoria,
[35:17 - 35:18] não precisa de proxy.
[35:20 - 35:21] O que que seria legal
[35:21 - 35:23] de vocês fazerem
[35:23 - 35:24] com a API oficial,
[35:24 - 35:26] mas em casos muito,
[35:26 - 35:27] muito remotos,
[35:28 - 35:28] não vale nem a pena
[35:28 - 35:29] colocar aqui,
[35:29 - 35:30] mas só vou comentar,
[35:31 - 35:32] é caso vocês encontrem
[35:32 - 35:33] algum tipo de rate limit,
[35:34 - 35:34] ou seja,
[35:35 - 35:36] você tem ali
[35:36 - 35:37] cinco clientes
[35:37 - 35:38] usando a API oficial
[35:38 - 35:39] e os cinco
[35:39 - 35:41] estão enviando mensagem.
[35:41 - 35:42] O rate limit,
[35:42 - 35:42] pessoal,
[35:42 - 35:44] é a quantidade de mensagens
[35:44 - 35:45] que um servidor
[35:45 - 35:46] aceita de um único IP,
[35:46 - 35:47] de uma origem específica.
[35:48 - 35:48] Então,
[35:48 - 35:48] às vezes,
[35:48 - 35:49] nem é tanta mensagem
[35:49 - 35:51] que eles mandam individualmente,
[35:51 - 35:52] mas somando
[35:52 - 35:53] todos os clientes
[35:53 - 35:53] que estão ali,
[35:54 - 35:55] dá um volume considerável.
[35:56 - 35:56] Então,
[35:56 - 35:57] o uso do proxy
[35:57 - 35:59] seria interessante por isso,
[35:59 - 36:01] porque vocês poderiam
[36:01 - 36:02] utilizar a API oficial,
[36:02 - 36:04] mas cada um envia
[36:04 - 36:05] de um IP diferente.
[36:06 - 36:07] Então,
[36:07 - 36:07] ah, Luiz,
[36:07 - 36:08] eu tenho aqui,
[36:08 - 36:09] de novo,
[36:09 - 36:09] cada um,
[36:09 - 36:10] cada um,
[36:10 - 36:11] eu tenho 30 clientes
[36:11 - 36:13] na mesma instalação,
[36:13 - 36:14] ou seja,
[36:14 - 36:15] o WhatsApp,
[36:15 - 36:15] ele recebe
[36:15 - 36:18] 30 conexões diferentes
[36:18 - 36:18] com o mesmo IP.
[36:20 - 36:21] A chance de ter
[36:21 - 36:22] um rate limit é grande.
[36:22 - 36:23] Já com o uso de proxy,
[36:24 - 36:25] você praticamente elimina,
[36:25 - 36:25] tá?
[36:26 - 36:26] Então,
[36:26 - 36:27] de novo,
[36:27 - 36:28] questão estratégica,
[36:28 - 36:28] pessoal,
[36:28 - 36:29] você como gestor,
[36:29 - 36:30] tá certo que o gestor
[36:30 - 36:31] não é tão estratégico assim,
[36:31 - 36:33] mas na hora da reunião ali,
[36:34 - 36:35] você é o técnico,
[36:35 - 36:37] é você que tem que dar essas...
[36:37 - 36:38] Ah, Luiz,
[36:38 - 36:38] o cliente aqui,
[36:38 - 36:39] vai pôr 20 números,
[36:40 - 36:40] beleza,
[36:40 - 36:41] proxy,
[36:42 - 36:43] sem a menor chance
[36:43 - 36:44] de não usar proxy.
[36:44 - 36:45] Eu usaria proxy
[36:45 - 36:46] até se fosse um número só.
[36:47 - 36:47] Eu acho que,
[36:48 - 36:48] de novo,
[36:48 - 36:49] pessoal,
[36:49 - 36:49] só não vou pôr
[36:49 - 36:50] como obrigatório,
[36:50 - 36:50] que eu tenho que pagar,
[36:50 - 36:53] mas é um semi-obrigatório.
[36:53 - 36:54] Sabe aquele opcional
[36:54 - 36:55] que é irrecusável?
[36:55 - 36:56] Então,
[36:56 - 36:57] o proxy é assim,
[36:57 - 36:57] tá, gente?
[36:57 - 36:57] Então,
[36:58 - 36:59] importante que vocês entendam
[36:59 - 37:00] como é que ele funciona,
[37:00 - 37:01] importante que vocês entendam
[37:01 - 37:02] o papel dele,
[37:03 - 37:03] tá?
[37:04 - 37:05] E por fim,
[37:05 - 37:05] pessoal,
[37:05 - 37:06] a gente vai ter aqui,
[37:06 - 37:06] então,
[37:06 - 37:07] essa questão das instâncias
[37:07 - 37:08] na prática, né?
[37:09 - 37:09] Então,
[37:09 - 37:11] você vai ter dois tipos de instâncias,
[37:11 - 37:13] uma instância através de um aparelho,
[37:14 - 37:15] que é a não oficial,
[37:15 - 37:20] e você vai ter a instância através da versão oficial da Evolution.
[37:20 - 37:23] Na instância não oficial,
[37:23 - 37:25] você vai ter sempre um aparelho,
[37:26 - 37:26] e aqui é importante,
[37:26 - 37:26] pessoal,
[37:26 - 37:28] entender que a Evolution,
[37:28 - 37:30] ela vai se basear no WhatsApp Web.
[37:31 - 37:31] Então,
[37:32 - 37:34] praticamente tudo que tem no WhatsApp Web,
[37:34 - 37:36] está disponível na Evolution.
[37:36 - 37:39] Alguns recursos que não estão disponíveis no Web,
[37:40 - 37:41] não tem como estar na Evolution.
[37:41 - 37:42] A Evolution,
[37:42 - 37:45] ela simula o uso da versão Web, tá?
[37:46 - 37:46] Então,
[37:47 - 37:48] importante entender isso daí.
[37:49 - 37:50] Você vai ter que ter um proxy,
[37:50 - 37:51] tá?
[37:51 - 37:51] Então,
[37:51 - 37:52] de novo, né, gente?
[37:52 - 37:54] Loucura não usar o proxy.
[37:54 - 37:56] Vivemos bem sem o proxy,
[37:56 - 37:58] viveremos melhor com o proxy, tá?
[37:59 - 37:59] A regra é essa.
[38:00 - 38:00] Luiz,
[38:00 - 38:01] posso usar sem o proxy?
[38:02 - 38:02] Pode, pessoal,
[38:02 - 38:03] mas, de novo,
[38:03 - 38:04] pelo preço dele
[38:04 - 38:06] e pelo retorno,
[38:06 - 38:08] não vejo motivo para não usar, tá?
[38:09 - 38:11] Você vai ter a chave da instância,
[38:11 - 38:11] então,
[38:11 - 38:12] cada instância
[38:12 - 38:14] tem a sua própria API key,
[38:15 - 38:15] tá?
[38:15 - 38:16] que é limitada
[38:16 - 38:17] a somente aquela instância.
[38:18 - 38:19] Na versão do aparelho,
[38:19 - 38:19] pessoal,
[38:19 - 38:20] você vai fazer conexão
[38:20 - 38:21] por QR Code,
[38:21 - 38:22] geralmente.
[38:23 - 38:23] Então,
[38:23 - 38:24] tem toda essa logística
[38:24 - 38:25] de como é que você vai
[38:25 - 38:28] sincronizar ali com o cliente.
[38:28 - 38:29] Essa questão
[38:29 - 38:30] dele poder ver esse QR Code,
[38:30 - 38:30] aí,
[38:31 - 38:32] cada um faz de um jeito, né?
[38:33 - 38:34] Uma opção é você dar o acesso
[38:34 - 38:35] ao Manager para ele,
[38:35 - 38:35] mas daí eu morro de medo
[38:35 - 38:37] de apertar um botão vermelho
[38:37 - 38:37] e apagar tudo,
[38:37 - 38:39] mas é uma opção
[38:39 - 38:39] que vocês vão ter.
[38:40 - 38:40] Pessoal,
[38:40 - 38:42] existe a possibilidade
[38:42 - 38:43] de uma reconexão
[38:43 - 38:44] que também é um ponto
[38:44 - 38:45] que vocês têm
[38:45 - 38:46] que levar em conta
[38:46 - 38:47] quando for negociar
[38:47 - 38:48] com o cliente,
[38:48 - 38:49] quando for levar
[38:49 - 38:49] a evolução para o cliente,
[38:49 - 38:49] falar,
[38:49 - 38:50] cliente,
[38:50 - 38:50] seguinte,
[38:50 - 38:50] cara,
[38:51 - 38:54] pode ser que
[38:54 - 38:55] numa segunda-feira
[38:55 - 38:55] à tarde
[38:55 - 38:57] a conexão caia,
[38:58 - 38:59] e aí o seu bot
[38:59 - 39:00] não vai funcionar,
[39:00 - 39:01] o seu chat útil
[39:01 - 39:01] não vai funcionar,
[39:02 - 39:04] o que foi recebido
[39:04 - 39:05] naquele intervalo
[39:05 - 39:05] você perde.
[39:06 - 39:06] Então,
[39:06 - 39:07] pessoal,
[39:07 - 39:08] dependendo do tipo
[39:08 - 39:09] de negócio,
[39:09 - 39:10] dependendo do que
[39:10 - 39:10] o cliente faz,
[39:11 - 39:12] isso aqui pode ser
[39:12 - 39:13] um fator importante
[39:13 - 39:14] entre usar essa versão
[39:14 - 39:14] do aparelho
[39:14 - 39:15] ou usar a versão oficial,
[39:16 - 39:17] porque a versão oficial
[39:17 - 39:18] não cai,
[39:18 - 39:19] não tem desconexão dela,
[39:20 - 39:21] o que pode existir
[39:21 - 39:21] é um banimento,
[39:22 - 39:23] mas aí é um outro problema,
[39:24 - 39:25] é um problema maior,
[39:25 - 39:26] mas entenda,
[39:26 - 39:26] pessoal,
[39:27 - 39:28] pode ser que aconteça,
[39:29 - 39:30] e é muito relativo,
[39:30 - 39:31] tem aluno aqui que fala,
[39:31 - 39:31] Luiz,
[39:31 - 39:32] nunca caiu,
[39:32 - 39:33] o meu pessoal,
[39:33 - 39:34] muito difícil,
[39:34 - 39:35] muito difícil,
[39:35 - 39:36] o meu eu reconectei
[39:36 - 39:36] porque eu migrei
[39:36 - 39:37] da 1 para 2
[39:37 - 39:38] e eu não tinha como migrar,
[39:38 - 39:39] então eu tive que desconectar
[39:39 - 39:40] o meu e reconectar de novo,
[39:40 - 39:41] mas assim,
[39:41 - 39:42] fica semanas,
[39:42 - 39:44] meses sem reconectar,
[39:44 - 39:45] e eu ainda sou chato,
[39:45 - 39:46] sou muito chato,
[39:46 - 39:47] eu ainda gosto
[39:47 - 39:48] de desconectar
[39:48 - 39:48] e reconectar de novo,
[39:48 - 39:49] porque eu tenho
[39:49 - 39:50] as minhas teorias
[39:50 - 39:52] da conspiração também,
[39:52 - 39:53] então eu acho
[39:53 - 39:54] que se eu ficar
[39:54 - 39:54] num ciclo
[39:54 - 39:56] conectando e reconectando,
[39:56 - 39:57] eu acho que é menos pior
[39:57 - 39:57] do que eu ficar,
[39:58 - 39:59] deixar lá e esperar
[39:59 - 40:01] ele reconectar,
[40:01 - 40:01] então vamos pôr,
[40:01 - 40:02] a cada 2, 3 meses
[40:02 - 40:03] você fazer isso daí.
[40:05 - 40:05] Pessoal,
[40:06 - 40:08] as integrações,
[40:08 - 40:09] elas ficam amarradas
[40:09 - 40:10] nas instâncias,
[40:10 - 40:11] tá?
[40:11 - 40:11] E é importante entender,
[40:12 - 40:12] pessoal,
[40:12 - 40:13] que as integrações,
[40:13 - 40:16] elas funcionam igualmente,
[40:16 - 40:18] tanto na versão não oficial,
[40:18 - 40:19] quanto na versão oficial,
[40:20 - 40:21] então isso aqui é um ponto,
[40:21 - 40:21] de novo,
[40:21 - 40:23] para que vocês mudem
[40:23 - 40:24] a cabeça de vocês,
[40:24 - 40:26] como diz os
[40:26 - 40:27] bambam aí,
[40:27 - 40:28] mudar o mindset,
[40:29 - 40:29] né?
[40:30 - 40:30] Pessoal,
[40:30 - 40:30] eu vou,
[40:31 - 40:32] eu sempre fui muito sincero,
[40:32 - 40:33] até nas lives da Evolution mesmo,
[40:33 - 40:34] eu sempre comentei assim,
[40:34 - 40:35] o pessoal estranho,
[40:35 - 40:36] mas o meu papel
[40:36 - 40:38] é contar a realidade,
[40:38 - 40:38] né?
[40:39 - 40:40] Um dos motivos
[40:40 - 40:42] de que eu nunca utilizei,
[40:42 - 40:44] eu uso a Evolution em produção,
[40:45 - 40:45] mas assim,
[40:45 - 40:46] a que eu mais uso
[40:46 - 40:47] é a oficial,
[40:48 - 40:50] por uma questão de branding,
[40:50 - 40:51] nem é uma questão técnica,
[40:52 - 40:52] tá?
[40:53 - 40:53] Às vezes eu mando
[40:53 - 40:54] uma informação mais sensível
[40:54 - 40:55] para alguém,
[40:55 - 40:56] eu prefiro que vá
[40:56 - 40:56] com toda aquela carga
[40:56 - 40:57] da pessoa saber
[40:57 - 40:58] que eu uso,
[40:58 - 40:59] escreve lá, né?
[40:59 - 41:00] o Mobile Web
[41:00 - 41:01] é parceiro da meta,
[41:02 - 41:03] então dá uma,
[41:03 - 41:05] uma carteirada
[41:05 - 41:05] junto ali, né?
[41:06 - 41:07] Mas,
[41:07 - 41:08] só por isso,
[41:08 - 41:09] só por isso.
[41:10 - 41:10] Agora,
[41:12 - 41:13] eu para pensar
[41:13 - 41:14] que eu posso fazer
[41:14 - 41:15] tudo o que a Evolution
[41:15 - 41:15] faz,
[41:16 - 41:17] independente
[41:17 - 41:17] se eu estou
[41:17 - 41:18] ou não na oficial,
[41:19 - 41:20] eu vou ser sincero,
[41:20 - 41:20] pessoal,
[41:20 - 41:21] que até agora
[41:21 - 41:22] eu não assimilei isso,
[41:22 - 41:23] até montando o curso,
[41:23 - 41:23] eu fiquei,
[41:23 - 41:25] tem hora que dá um install,
[41:25 - 41:25] você fala,
[41:25 - 41:26] nossa, cara,
[41:27 - 41:27] acabou, né?
[41:28 - 41:28] Acabou aquela história,
[41:29 - 41:30] acabou aquela história
[41:30 - 41:31] do ter que chegar no cliente,
[41:31 - 41:32] convencer o cliente,
[41:32 - 41:32] ah,
[41:33 - 41:34] eu vou perder meu número,
[41:34 - 41:34] ah,
[41:34 - 41:36] vai quebrar meu celular,
[41:36 - 41:37] vai colocar vírus
[41:37 - 41:38] no meu WhatsApp,
[41:38 - 41:38] pessoal,
[41:39 - 41:39] a gente ouviu tudo,
[41:40 - 41:40] olha,
[41:40 - 41:41] um ano de consultoria
[41:41 - 41:42] da Evolution,
[41:42 - 41:43] já ouvi de tudo,
[41:43 - 41:44] vai pegar vírus
[41:44 - 41:45] no meu celular
[41:45 - 41:46] porque eu estou usando a Evolution,
[41:46 - 41:46] tipo,
[41:47 - 41:48] o cara não tem a menor noção,
[41:48 - 41:49] ele nem sabe
[41:49 - 41:49] que nem passa
[41:49 - 41:50] pelo celular dele
[41:50 - 41:50] aquilo ali,
[41:51 - 41:52] mas na cabeça dele,
[41:52 - 41:53] é assim que funciona,
[41:53 - 41:53] né?
[41:53 - 41:55] A Evolution manipula o aparelho,
[41:55 - 41:56] manipula a conta do WhatsApp,
[41:57 - 41:57] né?
[41:57 - 41:58] E ela nos conecta
[41:58 - 41:59] no seu aparelho,
[41:59 - 42:00] ela nos conecta
[42:00 - 42:01] diretamente na
[42:01 - 42:03] na P oficial,
[42:03 - 42:04] como funciona o WhatsApp web,
[42:04 - 42:05] o WhatsApp descritório
[42:05 - 42:05] que a gente usa aqui
[42:05 - 42:06] no dia a dia,
[42:06 - 42:06] no Mac,
[42:06 - 42:07] no Windows, né?
[42:08 - 42:09] Então, pessoal,
[42:09 - 42:09] isso aqui é uma,
[42:09 - 42:10] eu acho que isso aqui
[42:10 - 42:11] é um ponto importante
[42:11 - 42:12] para que vocês reflitam
[42:12 - 42:14] e quem aí tem slide,
[42:14 - 42:15] quem tem página de vendas,
[42:16 - 42:17] quem tem landing page,
[42:17 - 42:17] eu sei lá o que for
[42:17 - 42:18] que você tenha,
[42:19 - 42:20] refaz,
[42:21 - 42:21] é,
[42:22 - 42:23] pensa na Evolution
[42:23 - 42:24] como se fosse um framework,
[42:25 - 42:25] é um framework
[42:25 - 42:26] que tem dois canais,
[42:27 - 42:27] o canal oficial
[42:27 - 42:28] e o não oficial,
[42:28 - 42:29] mas o framework
[42:29 - 42:29] funciona igual
[42:29 - 42:30] para os dois,
[42:31 - 42:31] com exceção,
[42:31 - 42:31] é claro,
[42:31 - 42:32] de grupos
[42:32 - 42:33] que não tem na oficial,
[42:34 - 42:34] mas de novo,
[42:34 - 42:35] a maioria aí
[42:35 - 42:36] não vai nem ligar
[42:36 - 42:36] para a existência
[42:36 - 42:37] da opção de grupos ali
[42:37 - 42:39] e você pode muito bem
[42:39 - 42:40] usar o oficial
[42:40 - 42:40] para tudo
[42:40 - 42:42] e a gestão de grupos,
[42:42 - 42:43] aí sim você pode pegar
[42:43 - 42:44] um aparelhinho velho aí,
[42:44 - 42:45] colocar um chip nele
[42:45 - 42:46] e gerenciar por ali
[42:46 - 42:47] que não tem problema nenhum,
[42:47 - 42:48] isso aí se cair,
[42:48 - 42:49] se banir,
[42:49 - 42:49] se quebrar,
[42:49 - 42:50] não vai atrapalhar nada,
[42:50 - 42:50] né gente?
[42:51 - 42:54] Mas o uso da versão oficial
[42:54 - 42:56] é um pouco mais simples,
[42:56 - 42:56] né?
[42:56 - 42:57] Porque, de novo,
[42:57 - 42:58] em algumas situações
[42:58 - 42:59] você pode querer proxy,
[42:59 - 43:00] mas geralmente
[43:00 - 43:01] não vai precisar de proxy,
[43:01 - 43:02] não tem reconexão,
[43:02 - 43:03] não tem QR Code,
[43:04 - 43:04] você vai lá,
[43:05 - 43:06] você vai ter que ter
[43:06 - 43:07] um número aprovado
[43:07 - 43:07] pela meta,
[43:08 - 43:08] né?
[43:08 - 43:09] Você também vai ter
[43:09 - 43:10] uma chave aqui,
[43:10 - 43:11] uma API de instância
[43:11 - 43:13] para poder enviar mensagens,
[43:13 - 43:14] só que, de novo, pessoal,
[43:14 - 43:15] aqui é legal pelo seguinte,
[43:16 - 43:18] na Evolution eu vou colocar
[43:18 - 43:20] os dados da minha versão oficial
[43:20 - 43:21] e eu me comunico
[43:21 - 43:21] com a Evolution,
[43:21 - 43:23] não me comunico mais
[43:23 - 43:24] diretamente com o WhatsApp,
[43:25 - 43:25] no final do curso
[43:25 - 43:26] a gente vai colocar
[43:26 - 43:27] a integração
[43:27 - 43:28] com a API não oficial,
[43:29 - 43:29] tá?
[43:29 - 43:30] Você vai apontar
[43:30 - 43:31] os seus webhooks
[43:31 - 43:33] para a Evolution,
[43:33 - 43:34] o que é maravilhoso,
[43:34 - 43:35] porque lá no WhatsApp,
[43:35 - 43:35] pessoal,
[43:35 - 43:36] eu só posso ter um webhook.
[43:36 - 43:37] A meta,
[43:38 - 43:38] ela meio,
[43:39 - 43:40] me parece que ela faz
[43:40 - 43:40] o sistema para a gente
[43:40 - 43:41] não usar,
[43:41 - 43:42] não sei se vocês tiveram
[43:42 - 43:42] a mesma sensação
[43:42 - 43:44] que você,
[43:44 - 43:44] a painel dela,
[43:44 - 43:45] ela não quer você lá,
[43:46 - 43:47] tudo que você faz
[43:47 - 43:48] é limitado,
[43:48 - 43:49] quando você consegue fazer.
[43:50 - 43:50] Então,
[43:52 - 43:52] qualquer problema,
[43:53 - 43:53] eu quero usar
[43:53 - 43:55] o Typebot e o ChatWoot
[43:55 - 43:56] e os dois esperam,
[43:57 - 43:58] o Typebot e o ChatWoot
[43:58 - 43:59] tem integração
[43:59 - 44:00] com a API oficial,
[44:00 - 44:01] mas eu só posso
[44:01 - 44:02] configurar um webhook,
[44:02 - 44:03] mas eu tenho dois sistemas.
[44:03 - 44:04] E agora,
[44:04 - 44:04] o que eu faço?
[44:05 - 44:06] Agora não,
[44:06 - 44:07] com a Evolution não.
[44:07 - 44:07] Maravilhoso,
[44:07 - 44:09] porque vem para a Evolution
[44:09 - 44:10] esse webhook da API oficial
[44:10 - 44:12] e a Evolution distribui
[44:12 - 44:14] nas integrações
[44:14 - 44:15] que eu configurei.
[44:15 - 44:15] Então,
[44:16 - 44:17] matou o problema ali.
[44:17 - 44:18] É o tipo de coisa
[44:18 - 44:19] que a gente não precisa
[44:19 - 44:20] nem pensar mais
[44:20 - 44:21] como é que funciona.
[44:22 - 44:23] E um ponto importante aqui,
[44:23 - 44:24] pessoal,
[44:24 - 44:26] também é a negociação.
[44:27 - 44:28] geralmente,
[44:28 - 44:29] eu acho que seria uma boa
[44:29 - 44:30] quando vocês forem
[44:30 - 44:31] conversar com o cliente,
[44:31 - 44:33] vocês começarem a conversa,
[44:33 - 44:35] começar ali a prospecção
[44:35 - 44:37] usando um aparelho.
[44:38 - 44:39] Vocês vão ver mais para frente,
[44:39 - 44:41] quando a gente for gravar aqui
[44:41 - 44:42] a aula sobre dicas
[44:42 - 44:43] para não ser banido
[44:43 - 44:43] do WhatsApp,
[44:43 - 44:46] que o número novo
[44:46 - 44:47] é um pouco mais problemático
[44:47 - 44:48] do que o número
[44:48 - 44:48] que já está
[44:48 - 44:49] há um bom tempo
[44:49 - 44:49] no mercado.
[44:50 - 44:52] mas existe um outro problema ali.
[44:52 - 44:54] Como sempre vai correr risco,
[44:54 - 44:55] pessoal,
[44:55 - 44:56] aqui na não oficial
[44:56 - 44:57] e na oficial,
[44:58 - 44:59] você tem o risco
[44:59 - 45:01] do banimento.
[45:02 - 45:03] É que é diferente o banimento.
[45:03 - 45:05] Aqui você realmente é banido.
[45:06 - 45:08] Aqui existe uma
[45:08 - 45:10] punição de conta.
[45:11 - 45:12] Você pode pedir lá
[45:12 - 45:13] para reaver
[45:13 - 45:14] e eles voltam para você
[45:14 - 45:15] com outro número talvez.
[45:16 - 45:17] Aqui já não tem
[45:17 - 45:18] inegociável.
[45:19 - 45:20] Mas vocês vão ter que tomar
[45:20 - 45:21] essa decisão como gestor.
[45:22 - 45:22] Luiz,
[45:22 - 45:23] eu vou começar um MVP.
[45:24 - 45:25] Eu vou fazer com o cliente
[45:25 - 45:26] uma estratégia nova.
[45:26 - 45:27] Pessoal,
[45:27 - 45:28] pega um número novo.
[45:28 - 45:29] Não vamos colocar
[45:29 - 45:30] o número que ele já tem
[45:30 - 45:31] um histórico bom em risco.
[45:32 - 45:33] Principalmente
[45:33 - 45:34] no momento de teste.
[45:34 - 45:35] Luiz,
[45:35 - 45:35] testamos.
[45:36 - 45:36] Nossa,
[45:36 - 45:37] ficou legal.
[45:37 - 45:37] A gente viu
[45:37 - 45:38] que não é um volume
[45:38 - 45:39] grande de mensagem.
[45:39 - 45:40] As pessoas gostaram
[45:40 - 45:41] de interagir.
[45:41 - 45:42] Aí eu acho
[45:42 - 45:42] que é hora
[45:42 - 45:43] de você vir
[45:43 - 45:44] transferir
[45:44 - 45:45] esse atendimento
[45:45 - 45:47] aqui do número novo
[45:47 - 45:47] para o número antigo.
[45:48 - 45:50] Mas quando for desenvolver
[45:50 - 45:50] pessoal,
[45:51 - 45:51] quando você tiver
[45:51 - 45:52] a chance de errar,
[45:53 - 45:54] erra num número
[45:54 - 45:55] que não tem problema.
[45:55 - 45:56] Você errar
[45:56 - 45:56] no número oficial
[45:56 - 45:57] do cara,
[45:57 - 45:59] nem sempre consegue
[45:59 - 45:59] recuperar.
[46:00 - 46:01] É bem recuperável
[46:01 - 46:01] aqui,
[46:01 - 46:02] mas nem sempre dá.
[46:03 - 46:03] Aqui também,
[46:04 - 46:04] aqui é diferente.
[46:04 - 46:05] Mas como você está pagando
[46:05 - 46:05] aqui,
[46:06 - 46:07] então o dinheiro
[46:07 - 46:08] ele fala mais alto.
[46:08 - 46:09] Aqui,
[46:09 - 46:10] geralmente
[46:10 - 46:10] não está pagando,
[46:11 - 46:12] porque você tem
[46:12 - 46:13] as versões pagas
[46:13 - 46:14] da versão
[46:14 - 46:15] business,
[46:15 - 46:18] então vai ser
[46:18 - 46:18] um pouco mais
[46:18 - 46:18] difícil.
[46:19 - 46:19] Então eu acho
[46:19 - 46:20] que vai começar
[46:20 - 46:20] pessoal,
[46:20 - 46:21] um cliente novo,
[46:21 - 46:22] pega o número
[46:22 - 46:22] da parte,
[46:23 - 46:23] usa o número
[46:23 - 46:24] da parte,
[46:24 - 46:24] testa o bot,
[46:24 - 46:25] monta tudo ali,
[46:25 - 46:27] faz simulação ali,
[46:27 - 46:28] até faz o MVP,
[46:28 - 46:29] põe para rodar
[46:29 - 46:29] com algum cliente
[46:29 - 46:30] ou outro ali
[46:30 - 46:31] para poder ver
[46:31 - 46:31] como é que vai ser
[46:31 - 46:32] o feedback.
[46:32 - 46:33] Aí depois de pronto
[46:33 - 46:35] você reconecta
[46:35 - 46:35] e põe no celular
[46:35 - 46:36] oficial dele lá,
[46:37 - 46:38] no celular principal.
[46:39 - 46:39] Mas nunca esqueça
[46:39 - 46:40] pessoal,
[46:40 - 46:41] que existe
[46:41 - 46:41] possibilidade
[46:41 - 46:42] de banimento,
[46:42 - 46:43] mesmo você
[46:43 - 46:44] andando na linha,
[46:44 - 46:45] quem decide
[46:45 - 46:46] isso é o WhatsApp.
[46:46 - 46:47] Então,
[46:47 - 46:48] a gente vê
[46:48 - 46:48] algumas situações,
[46:49 - 46:50] vamos lá pessoal,
[46:50 - 46:51] de 0 a 10,
[46:51 - 46:52] 2,
[46:53 - 46:54] mas é que tem
[46:54 - 46:54] gente que vive
[46:54 - 46:55] nesse 2,
[46:55 - 46:56] tem gente que
[46:56 - 46:57] só faz o 2,
[46:57 - 46:58] nicho black,
[46:58 - 46:59] é sempre uns nomes
[46:59 - 46:59] assim,
[47:00 - 47:01] aí não tem mesmo pessoal,
[47:02 - 47:02] aí não tem muito
[47:02 - 47:03] o que fazer,
[47:03 - 47:04] mas se você
[47:04 - 47:05] anda na linha,
[47:05 - 47:06] se você respeitar
[47:06 - 47:06] o WhatsApp,
[47:06 - 47:08] se você entender
[47:08 - 47:09] que não é um negócio
[47:09 - 47:10] de alto volume,
[47:10 - 47:11] não é um negócio
[47:11 - 47:12] para você tacar o terror,
[47:12 - 47:13] se você quiser
[47:13 - 47:14] preservar o número,
[47:14 - 47:15] se você não quiser
[47:15 - 47:16] preservar o número,
[47:16 - 47:17] dá para tacar o terror,
[47:17 - 47:18] mas preservando o número,
[47:19 - 47:20] tem que ir devagar.
[47:21 - 47:21] E de novo,
[47:22 - 47:23] deu certo aqui,
[47:23 - 47:24] aí sim eu iria
[47:24 - 47:25] para um business cloud,
[47:25 - 47:26] lembrando que aqui
[47:26 - 47:27] vai ter um custo maior
[47:27 - 47:27] do que aqui,
[47:28 - 47:28] tá?
[47:28 - 47:28] Então,
[47:29 - 47:30] é um ponto importante
[47:30 - 47:32] para vocês terem em mente
[47:32 - 47:33] quando forem
[47:33 - 47:34] cogitar e apresentar
[47:34 - 47:35] a Evolution
[47:35 - 47:35] para um cliente,
[47:35 - 47:36] tá?
[47:36 - 47:36] Pessoal,
[47:36 - 47:37] tem dúvida?
[47:37 - 47:38] Comenta aqui na aula,
[47:38 - 47:38] tá?
[47:39 - 47:41] Um abraço e até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Pessoal, então nesse módulo aqui, eu quero falar com vocês sobre a Evolution API, sobre instâncias, né?
Então para quem está começando agora a mexer com a Evolution, é um assunto que gera um pouco de dúvida, né?
E ao longo do tempo aí com a Evolution 1, a gente ficou praticamente um ano aí com a Evolution 1, né?
Ajudando o Davidson aí com o suporte também, eu percebi que tem alguns pontos que eu acho que tem que ser muito bem explicados aqui,
para resolver a dúvida de vez. Então vou fazer um aulão com vocês aqui, para a gente poder tratar dessas questões aqui
sobre instâncias da Evolution API, tá? E aqui pessoal, fiz um mapa mental para poder auxiliar nesse processo, né?
Que é o seguinte, deixa eu apresentar para vocês aqui ele. Eu separei aqui, ó, quais são os principais pontos que você tem que lidar
na hora de você poder gerenciar instâncias da Evolution API?
O primeiro ponto, pessoal, que tem que ficar muito, muito, muito bem claro para vocês, é o seguinte,
uma instalação da Evolution, ou seja, um setup, um stack que você rodou no servidor,
isso aí a gente chama de instalação, tá?
Uma instalação, ela comporta várias instâncias.
Não tem o limite definido, não existe. Ah, Luiz, qual que é o limite?
Não tem, pessoal, não tem esse limite.
O limite é sempre a máquina, né? O quanto aguentar a sua máquina.
Em média, pessoal, em média, uma instância, ela ocupa...
Vou até colocar para vocês aqui, ó, depois eu compartilho com vocês o mapa mental, tá?
Em média, ocupa 300 MB.
Então, de memória, né? 300 MB de RAM, eu vou colocar aqui, ó.
Então, é o seguinte, Luiz, eu tenho um servidor que tem 8 GB de memória.
Nossa, vai caber tranquilamente umas 10 Evolutions aí, é claro que juntando com outros sistemas
que vocês vão ter, né?
Então, uma instância, pessoal, ela representa uma conexão com o WhatsApp.
Então, dentro de uma instalação da Evolution, eu vou ter esse número conectado.
Esse número conectado, ele gasta esses 300 MB em média de memória aí.
Só por existir.
É a aplicação carregada, mas a troca que ela fica fazendo o tempo inteiro ali com o WhatsApp.
Então, cada número desconectado vai ocupar esses 300 MB, né?
E por isso que eu posso ter vários.
Eu vou recomendar, pessoal, eu particularmente, eu, Luiz,
eu prefiro, numa mesma instalação, ter uma Evolution só.
Ter um número conectado só.
Esse seria, pessoal, o melhor dos mundos para vocês.
Em termos de gestão, em termos de você conseguir organizar melhor a sua instalação, né?
E também você ficar mais tranquilo.
Então, o ponto aqui, pessoal, que a experiência traz para a gente.
Eu tive, falei para vocês, né?
A PowerTIC tem 8 anos hospedando o Maltic.
O Maltic é muito fora da curva, porque o Maltic é um sistema muito difícil de lidar, muito difícil.
Ele é muito trabalhoso, né?
Vale muito a pena, vale muito a pena, mas ele é um bebê que tem que ter muito cuidado.
Todo dia tem que trocar a fraldinha dele.
Duas, três vezes por dia.
O Maltic é assim.
E acontece, pessoal, uma coisa que eu aprendi ali é o seguinte.
Às vezes, o que você faz para um impacta outros.
E essa mudança, ela pode ser positiva ou negativa.
Se você mexeu em um e a mudança foi positiva para todos, todo mundo está ganhando.
O problema é, e quando você altera um e outros saem perdendo?
Então, por exemplo, pessoal, eu não gosto de ter vários clientes, vários clientes diferentes
na mesma instalação da Evolution, porque pode ser que eu atualize a versão dela
e cada um desses clientes, será que eles estão prontos para poder receber essa atualização?
Alguma coisa que mudou, alguma coisa nova que foi adicionada,
ou até mesmo um novo bug que não estava previsto?
Talvez, vem, pessoal, o software está aí para travar mesmo.
A função dele é essa.
Existem áreas e mais áreas e mais áreas no desenvolvimento
só para trabalhar com exceção, só para trabalhar com os problemas
que podem e vão acontecer.
Então, é uma questão estratégica para vocês sempre pensar nisso.
Eu posso pôr diversos, dezenas de números de WhatsApp,
dezenas de conexões numa mesma instalação.
Só que cada passo, cada modificação que eu faço nessa minha instalação
vai impactar todos eles.
Luiz, então eu tenho 10 números.
Pessoal, vamos colocar assim, o ideal, o perfeito, aquele mundo que não existe,
seria cada cliente com o seu.
Por quê?
Porque eu vou ter aqui um cliente, e a gente passou muito isso na Evolution 1,
e acredito que o K2 não vai ser diferente,
você vai ter um cliente que está rodando uma versão X.
Vamos pegar, por exemplo, a versão 1.7.2 da Evolution 1.
Essa versão, ela conversava com o chat-out, até o 3.9.
O 3.10 mudou o endpoint de API.
Então, imagina que você tem vários clientes usando o chat-out,
e muitos deles estão fora do seu controle,
talvez você não os pede também o chat-out para eles.
Então, aquela instalação, pessoal, quem estava usando a 3.9 funcionava.
Quem usava a 3.10 não estava funcionando.
E aí você fica naquela.
Se eu atualizo, eu não atualizando, eu quebro quem usa a 3.10.
Se eu atualizar, eu quebro quem usa a 3.9.
Você, como gestor, tem que tomar decisão.
Você, como o responsável pela instalação, tem que tomar decisão.
Até onde vai, até onde você está disposto a gastar o seu tempo,
sua saliva em reunião, em WhatsApp, em grupo de WhatsApp, em Zoom,
explicando para o cliente que ele tem que atualizar o chat-out dele às vezes.
Porque é difícil, pessoal.
Nem tudo está no seu controle.
Então, eu particularmente gosto de...
A gente brinca que é um para um.
Cada cliente com os seus recursos, porque eu consigo segurar.
Então, esse cara que usa o chat-out 3.9,
Esse cara, se ele tem uma Evolution só dele, eu vou falar assim,
Amigão, seguinte então, cara, eu não vou atualizar aqui a sua Evolution.
Quando você atualizar o seu chat-out, você me avisa,
porque eu vou ter que atualizar a sua Evolution.
Você joga, pessoal, o problema para ele.
Fala assim, ó, eu avisei você que quando você der um passo aí,
tem que avisar aqui, porque a gente tem que andar junto.
Mas já que você quis parar, eu vou parar aqui também.
Pessoal, ninguém perde.
Agora, colocou vários no mesmo recurso, você tem que controlar isso daí.
Você vai ter que controlar.
Nossa, se eu atualizar, eu quebro esse.
Se eu não atualizar, eu quebro aquele.
Fora, pessoal, que tem cliente que é mais conservador.
O cara quer que a coisa funcione.
Eu tive cliente, pessoal, que usou o Maltic 2 e nunca atualizou nem para o Maltic 3.
Funcionou para ele, ele não quer dor de cabeça.
Ele quer usar o negócio sem dor de cabeça.
Nem todo mundo fica correndo atrás de update, atrás de recurso.
A grande maioria, ela quer estabilidade.
Ela quer que simplesmente funcione.
Ah, Luiz, mas essa versão aqui, ó, tem DeFi.
Você vai usar o DeFi?
Não.
Então, por que você quer a versão que tem o DeFi se você não vai usar o DeFi?
Vamos ficar, está funcionando para você sem o DeFi?
Tá.
Você vai usar o DeFi?
Não.
Então, vamos ficar nessa versão por um bom tempo.
Até que realmente precise atualizar.
Agora, pessoal, colocou todos num lugar só?
É igual o prédio.
Acabou a água?
Acabou a água de todo mundo.
O ideal seria cada um ter a sua caixa d'água.
Entendeu?
Então, esse é um ponto importante na hora de você escolher
como é que você vai gerenciar as suas instâncias, tá, gente?
A gente não pode abrir mão disso.
Luiz, eu tenho um cliente e esse cliente tem vários números.
Aí eu acho ok.
Agora, colocar empresas diferentes na mesma instalação,
aí eu acho um pouco arriscado.
Até porque cada empresa tem uma rotina,
cada empresa tem um ritmo,
cada empresa enxerga a tecnologia de um jeito.
Talvez uma vá atrapalhar a outra.
Tem que ficar atento com isso daí, tá?
Então, no fundo, pessoal, a instância,
uma instância da Evolution vai representar uma conexão com o WhatsApp
e a Evolution suporta dois tipos de conexão.
Uma conexão com um aparelho físico, né?
Então, você vai pegar aqui um celular normal
e vai pegar esse celular aqui e vai colocar ele, tá?
Nesse modo, pessoal, é uma conexão não oficial, tá?
Então, tem que deixar isso claro para o seu cliente também.
Olha, tem duas maneiras.
Tem a certa e tem a legal.
Qual que você quer, né?
A certa, pessoal, seria usar isso daqui, ó.
O número da Business Cloud API.
Então, você vai na meta,
a famosa API oficial, né?
Você vai na meta, configura lá o número,
você vai pagar por mensagem,
tem toda uma burocracia por cima,
mas você consegue usar a Evolution do mesmo jeito.
Tanto pela API oficial,
quanto pela API não oficial.
Tem dois recursos que a Evolution,
que não é oficial, tem
em relação à versão oficial,
que é a gestão de grupos.
Então, na gravação desse vídeo, pessoal,
eu estou gravando esse vídeo
no dia 26 de agosto de 2024.
Então, pelo menos,
existe a promessa da meta
de incluir o recurso de grupos.
Quem sabe a meta não cumpre
o que ela está prometendo
e você pode gerenciar grupos,
até por questão de automação,
aí eu acho que a Evolution fica até igual.
Aí tanto faz mesmo se você usa
o aparelho físico lá,
se você usa o não oficial
ou se você vai usar o número
da API oficial, tá?
Mas se você precisa gerenciar grupos,
o que é gerenciar grupos?
Criar grupos,
colocar pessoas em grupos,
remover pessoas de grupos,
a API oficial não faz isso.
Só pela Evolution, tá?
Agora, se você só vai enviar
e receber mensagens,
texto, áudio,
funciona normal, tá?
Então, pessoal,
recapitulando essa primeira parte aqui, tá?
Cada instância começa a brincadeira aí,
ó, ela sem nada,
ela só por existir,
você pode pôr 300 MB de memória aí.
É uma média, tá, gente?
No FR Fogo,
ah, Luiz, deu 320.
É uma média.
Então, 300, tá?
200 é muito pouco,
400 é muito.
Vamos pôr 300.
Então, quando você for calcular,
ah, Luiz,
então, 3 instâncias dá 1 GB,
um número bom.
Pode ser 3 instâncias,
1 GB de memória, tá?
Para você poder fazer um cálculo médio aí.
Essa instância,
ela pode ser um aparelho físico
ou ela pode ser a Business Cloud.
Isso é importante.
E, de novo, pessoal,
o mais importante aqui,
o mais importante,
quando você for colocar
uma instância nova na Evolution,
evita, se você puder evitar,
de colocar clientes diferentes,
empresas diferentes
na mesma instalação,
porque essa instalação
vai andar amarrada
com outras ferramentas
e pode ser que um desses clientes
que estão ali
queira uma coisa
e os outros não querem.
Então, você como gestor
tem que fazer,
tem que tomar essa atitude aí, tá?
E aqui, pessoal,
para você poder gerenciar
a Evolution API,
a partir da versão 2,
a gente vai ter esse cara
que é muito conhecido,
é o nome que o pessoal deu,
que eu, particularmente,
não gosto, né?
Eu sempre falo para o Dave,
falo, Dave,
você tem que renomear isso aqui,
cara, é muito feio esse nome.
É um manager, né?
É um gerenciador para API.
Então, como a Evolution
ela é só uma API,
ela não tem cara,
ela não tem uma interface, né?
Então, a comunidade,
e o legal do Penser-se é isso, né?
A comunidade se mexeu
e criou lá
o que eles chamam de manager,
que é uma interface
para você poder manipular a API,
é uma interface
para você poder configurar a API.
Então, ficou comum esse termo,
existem vários,
na versão 1
não existia nenhum oficial,
agora na versão 2
existe a versão oficial.
Então, a Evolution
já vem com o manager
da própria Evolution,
tá, gente?
Então,
isso aqui é um ponto importante
de vocês terem em mente
em relação à versão 1.
Eu, particularmente,
no curso da versão 1
da Promovweb,
não tem manager.
Por ele não ser oficial,
e o meu problema
não é ele não ser oficial,
pessoal,
o Open Source é assim.
O problema é que nem sempre
ele acompanhava o andamento,
ou tinha um delay muito grande
entre sair uma versão da Evolution
e sair um manager
compatível com aquilo.
Então, eu sempre optei,
e no curso anterior,
eu sempre optei
por usar o Postman.
Então, o Postman,
através da API,
diretamente na API,
a gente fazia tudo,
criava instância,
lia QR Code,
fazia as configurações,
tudo através do Postman.
Porque, pelo menos,
eu sabia que se sair hoje
uma versão nova da Evolution
e eu quiser usar
essa versão hoje,
eu vou pegar o Postman
e eu vou jogar o Postman lá
e vai funcionar.
No manager,
eu tinha que esperar
alguém lá
e fazer a telinha dele.
Então, pessoal,
na versão 2,
já vem com o manager junto.
Então, isso aqui é bom
porque vai sair uma versão
e o manager já é compatível.
Então, a gente ganha
um pouco mais de tranquilidade
de saber que eu não preciso lidar
com dois sistemas diferentes.
Mas tem um ponto aqui, pessoal,
que é importante
e que a gente tem que falar para vocês.
O manager, ele não roda
na VPS.
O manager, ele roda externamente.
E o manager,
ele não vai acessar informações
que ele não deveria acessar
ali na sua instalação.
Então, é importante saber
disso daí, tá?
Pessoal, o Postman,
eu ainda,
eu ainda prefiro
que se você fala assim,
Luiz, eu quero investir, cara.
Eu quero entrar nesse mercado.
Eu quero ser o Ronaldinho
da Evolution API.
E eu recomendo que você
fique muito fera no Postman.
Mais para frente,
no curso,
a gente vai ter uma aula lá
só sobre o Postman, tá?
Mas por enquanto eu vou focar
os esforços no manager.
Mas entenda,
o manager faz
metade do que faz o Postman.
O Postman vai ter
muito mais opções para você.
Lembrar, né, gente,
não é o Postman, tá?
O Postman é um sistema genérico
que acessa APIs genéricas,
mas a Evolution documenta
100% dela através do Postman.
Então, de novo, tá, gente?
O manager foi feito
para ser fácil,
porém, mais simples,
o Postman,
através do Postman,
você vai ter 100%
de acesso completo
de tudo que existir
na Evolution.
Então, a regra é a seguinte,
pessoal,
e eu queria muito
que vocês entendessem isso.
Você vai fazer
um uso casual
da Evolution,
você vai rodar
para você mesmo,
você fala,
Luiz,
eu vou fazer o básico.
Pessoal,
a grande maioria
das pessoas
vão fazer o básico.
O básico
simplesmente funciona.
O básico
resolve os problemas.
Eu já iria no manager.
Aqui no curso,
eu vou passar com vocês
primeiro pelo manager.
Luiz,
eu quero mergulhar
nisso daí, cara.
Eu enxergo que
muitas possibilidades
na Evolution,
ainda mais agora,
que a gente vai ter
a integração nativa,
totalmente remodelada
e completa
com a API oficial.
Então,
eu até tirei
da minha cabeça
aquela
a minha visão
de falar assim,
nossa, cara,
a Evolution
é só canal oficial.
Não, agora a Evolution
é com qualquer tipo
de WhatsApp,
seja oficial
ou não oficial.
Pessoal,
nossa,
mas é muito promissor
isso daqui.
Porque se você
chega num cliente
que já existe,
você simplesmente
conecta a API oficial
nele aqui
e você tem um novo
mundo para você
poder mexer aí.
Então,
como abriu
muito mais o horizonte,
eu acho que compensa
quem quiser,
quem quiser
se aprofundar,
se aprofundar
um pouco mais
no post,
mais para frente
a gente vai ter
uma aula
só sobre ele,
tá?
Mas por hora,
pessoal,
hoje,
o manager
vai fazer
praticamente tudo
daquele uso básico
da ferramenta.
Configurações,
criar instâncias,
gerar QR Code,
tudo isso é feito
pelo manager
nativo
que já vem ali
na Evolution,
tá?
Então,
vamos dizer assim,
está muito mais prático
de utilizar agora,
tá bom?
E aí,
pessoal,
um ponto importante
que vocês têm
que ter noção,
então,
a gente já passou
o que é uma instância,
a gente já passou
o que é o manager,
a gente vai cair aqui,
que isso aqui também
é um ponto
que gera
muita confusão
na cabeça da galera
e eu acho
que tem que ser
muito bem explicado
para que vocês entendam
perfeitamente
como é que funciona
isso daqui.
A Evolution,
ela tem dois níveis
de acesso programático,
ou seja,
tem duas maneiras
de você utilizar
a API dela.
Você vai ter
um token global,
que é o nome
que eles dão,
mas é um API
que é global
e você vai ter
o API
que é de instâncias.
Então,
aqui,
pessoal,
vamos colocar
um ponto importante
para vocês aqui.
já que é uma formação
e a formação
é um negócio mais sério
que é o seguinte,
por mais que você
seja um cara
no code,
por mais que seja
um cara low code,
ou seja,
você não é um programador,
tudo bem,
hoje o mercado
é maior
do que o da programação.
Isso não tira
de você
as responsabilidades
e obrigações
que um programador tem.
Só muda, pessoal,
a interface
que vocês usam,
mas o conhecimento,
o background,
a responsabilidade
é a mesma,
senão é até maior.
Então, pessoal,
um ponto importante
que na programação
a gente tem que lidar
é com a segurança
do sistema.
E existem
dois tipos,
duas camadas,
eles não são
um ou outro,
eles vão funcionar
junto.
A gente tem
autenticação
e autorização.
São duas coisas
completamente diferentes.
elas se combinam
para fazer
o que a gente tem hoje
como um mecanismo
de acesso
aos sistemas.
Então,
o que é autenticação,
pessoal?
Imagina que você tem
um crachá
e você chega
em um lugar
e nesse crachá
vai estar informando
que você pode
acessar um prédio.
Esse crachá aí,
você passou
na porta,
na guarita,
ele deixou você
entrar no prédio.
Então,
autenticação,
ou ela é válida
ou ela é inválida.
Se ela for válida,
você entra.
Se ela for inválida,
você fica para fora.
Autenticação é isso.
Ou passou
ou não passou.
Ou funciona
ou não funciona.
Ou é válido
ou é inválido.
Uma vez que eu entrei
no prédio,
eu vou passar agora
pela autorização.
O que é autorização?
Então,
vamos lá, pessoal,
do começo.
Autenticação,
não passou,
nem entra,
nem se preocupa.
Está para fora do prédio.
Ah,
passou a autenticação,
deu verdadeiro.
Eu vou entrar.
Aí ele vai falar assim,
quem que é você
e o que você pode fazer?
Então,
quando você vai lidar
com as APIs
Keys da Evolution,
eu gosto de entender
que a API Key Global,
ela junta,
ela é uma API Key Root,
vamos dizer assim,
raiz.
Ela faz a autenticação
e ela tira qualquer regra,
qualquer limitação
de autorização.
Ou seja,
com a API Key Global,
você não só loga
na Evolution,
você entra na Evolution,
mas você faz
o que você quiser
ali dentro.
Já com a API Key
de instância,
você vai conseguir
entrar na Evolution,
porém,
tem uma série
de limitações.
Por exemplo,
você não pode ver
instâncias dos amiguinhos.
Luiz,
tem cinco clientes lá.
Se você pede
para listar a instância,
com a API Key Global,
você vai listar
todas as instâncias.
Você é o dono,
você é o chefe ali.
Com a API Key de instância,
você só vai listar
aquela instância
associada
com aquela API Key.
Então,
essa que é a autorização.
Você só é autorizado
a ver o seu.
Você não é autorizado
a configurar a Evolution.
Você não é autorizado
a criar instâncias.
Você não é autorizado
a mexer em nada
que não é seu.
Já com a API Key Global,
pessoal,
literalmente faz tudo.
Com a API Key Global,
eu posso enviar mensagem
para qualquer número
conectado ali.
Vocês têm noção
do perigo disso?
Não é um exemplo
de brincadeira, gente.
Vocês não fiquem bravos
comigo, tá?
É só uma piada,
mas eu posso muito bem
pegar todos os clientes
que estão ali
e mandar pornografia,
mandar negão do WhatsApp,
eu posso fazer o que eu quiser ali.
Está permitido.
A API Key Global,
eu posso enviar uma mensagem
para qualquer número ali.
Então, tem que ter um...
De novo, pessoal,
não é porque é no code,
não é porque é low code,
não é porque eu uso a NATN,
não é porque não é programador
que vocês estão isentos
dessa responsabilidade.
Então, é muito importante
entender o que é autorização,
o que é autenticação.
Elas são duas coisas diferentes,
mas que se completam.
E é importante entender
como é que isso
na Evolution funciona.
Porque a Evolution, pessoal,
ela é muito simples
na questão de autorização.
Então, basicamente é,
se você está com a Global,
com a PIC Global,
com ela em mãos,
você consegue criar instâncias,
apagar instâncias.
Então, eu consigo apagar a instância
do outro amiguinho ali.
Eu consigo criar uma nova instância.
Eu consigo enviar uma mensagem.
Eu posso configurar ou desconfigurar
o typebot dele,
o DeFi dele.
Agora, se eu estou só com a minha
API Key de instância,
eu só consigo fazer isso
na minha instância.
Eu não vou nem saber
que existem outras instâncias ali.
A autorização,
ela remove até isso.
Se eu pedir para listar a instância,
vai vir só a minha.
Mesmo existir outras 20 instâncias ali.
Então, pessoal,
isso aqui é um ponto muito importante,
muito sério.
De novo,
não é só um item técnico,
tem a ver com lei,
com tudo.
Então, vocês têm que ficar
muito atentos.
Então,
API Key Global,
você vai visualizar tudo.
API Key de instâncias,
você só vai ver
o mundinho da instância.
Então, isso aqui, pessoal,
tem que estar,
escreve no papel,
põe no espelho do banheiro lá.
Vocês fazem o que vocês quiserem,
mas, pelo amor de Deus,
nunca dei uma API Key Global
na mão de um cliente.
Não pode.
A não ser,
e aí, de novo,
com muitas ressalvas,
eu nem sei que eu concordo
com isso que eu vou falar
para vocês agora.
Mas assim,
Luiz,
é do cliente,
ele é o dono.
Beleza.
Mesmo assim, pessoal,
mesmo ele sendo dono,
eu ainda daria uma API
de instância para ele.
Eu falo, cara,
isso aqui é só para
não dar bobeira,
só para não acontecer bobeira,
só para você não fazer
uma coisa
numa sexta-feira à noite,
que eu estou lá
no grupo de oração,
eu vou ter que sair de casa
e voltar aqui
para poder arrumar
isso aí que você fez.
Então, pessoal,
entenda,
é uma questão de segurança,
principalmente de segurança,
de autenticação
e de autorização.
Então,
não brinquem com isso,
tá, gente?
Não brinquem.
Então,
API que é global.
Se você é o gestor,
eu recomendo
que você negocie
com o cliente,
que você apresente
para ele a ferramenta,
já considerando
que isso daqui
é seu.
Você é gestor.
O cliente,
ele vai ter,
se for necessário
da gente,
porque às vezes,
a gente dá as coisas
para o cliente
de acesso
sem ele precisar.
ele vai acessar
só de curioso mesmo.
Às vezes,
você vai pegar uma agência
e sempre tem,
pessoal,
sempre tem.
Ah,
tem um rapazinho
aqui da TI,
a menina ali da TI.
Nossa,
isso aí,
pessoal,
para dar errado,
já deu errado,
na verdade, né?
O problema é que você
entrou no meio
do negócio errado ali,
entendeu?
Então, pessoal,
se o cliente insistir,
dá acesso para ele.
Nunca seja solícito
de falar assim,
ô cliente,
olha aqui,
você pode acessar
a sua evolução,
puxa aqui,
ele vai mexer,
ele vai estragar
alguma coisa,
pessoal.
Então,
fica muito esperto
com isso.
Se for dar para o cliente
algum tipo de acesso,
se precisar,
dá o da instância,
tá gente?
Então,
já muda a sua cabeça
para pensar assim,
isso aqui é meu
como gestor,
enquanto eu for o gestor,
isso aqui é meu.
Se um dia eu for embora,
aí eu pego essa granada aqui
e jogo na mão do cliente
e falo assim,
ah, amigão,
agora é seu,
segura essa bucha aí.
Esse daqui é do cliente.
Lembrando,
pessoal,
que mesmo com isso daqui,
ele ainda consegue desconfigurar,
ele ainda consegue fazer
coisa errada ainda.
Mas menos mal,
porque ele vai fazendo um só.
Aqui ele vai fazer em tudo.
Então,
pessoal,
de novo,
tá?
Presta muita atenção
nisso daqui,
porque,
olha,
eu já peguei o workflow
do NateN
que tinha a API
que global lá.
Os caras compartilham
em grupos daí,
compartilham em loja,
compartilham em fórum,
a API que global
do cara lá.
Qualquer um,
pessoal,
qualquer um de vocês aqui
que fizer esse curso
vai falar assim,
nossa,
que legal,
vou zoar.
Nossa,
mas vou zoar,
vou zoar bonito.
Então,
se aqui já é problemático,
você imagina isso daqui.
Então,
vale a regra,
pessoal,
desculpa eu ser chato
de falar pra vocês daí,
eu sei que é uma coisa
que é chato de falar,
mas você sendo um programador
da era no code,
você vai ter a mesma responsabilidade,
vai cair nas suas costas.
Se você não for esperto aqui,
você está lascado,
tá?
Então,
que fique bem claro
essa diferença aqui,
tá, pessoal?
Outro ponto importante
quando a gente fala
de instâncias
e na Evolution 2
ficou muito,
mas muito,
infinitamente melhor
é o uso de proxy.
Então,
é assim,
pessoal,
vamos colocar de novo
lá os pingos no Z,
tá?
Evitar usar mais de um,
mais de uma instância
numa instalação.
Mas eu sei que vocês
vão ignorar isso daí
e vocês vão tacar a instância
na instalação.
De novo,
não está errado.
Só usa
com o que eu já expliquei
de vocês aqui,
só fique esperto
na hora de gerenciar isso daí,
tá?
Tecnicamente não está errado.
Pode ser
em relação a negócio.
Só que daí tem
um outro problema,
pessoal.
Lembra
que caso você use
a versão não oficial,
é a Evolution
que vai fazer
a conexão
com o WhatsApp.
Então,
você vem aqui
do seu NATN,
do seu chatute,
do post,
mas do que for,
você manda
uma mensagem
para a Evolution
e a Evolution
vai chamar
a API do WhatsApp.
Você não está
diretamente
chamando a API
do WhatsApp.
Quando você pega
o seu celular,
você manda um oi
aqui para alguém,
você pegou o celular,
mandou oi,
está saindo
do meu IP aqui,
está saindo
desse aparelho aqui,
da minha rede.
Então,
entenda
que isso aí
é um ponto importante
do seguinte,
como será que o WhatsApp
enxerga isso?
Pô,
o Luiz está aqui,
pinda a manhã gaba,
mandando mensagem.
Ao mesmo tempo,
né,
porque é automação,
ao mesmo tempo,
o Luiz está em Helsinki,
está lá na Finlândia,
está lá no sul da Europa,
em algum canto da Europa,
ao mesmo tempo,
mandando mensagem.
De forma,
como assim,
o cara é o flash
para estar em dois continentes
ao mesmo tempo?
Então,
entenda pessoal,
que isso aí pode gerar
um certo problema.
Mais para frente,
a gente vai ter uma aula
falando só sobre teoriza
e conspiração
do WhatsApp.
Então,
aqui pessoal,
o uso do proxy,
ele se faz necessário,
porque eu tenho que
enganar o WhatsApp,
mas eu tenho que enganar
muito bem.
Não tem aquela frase
que fala que não basta
a mulher de César ser boa,
ela tem que parecer boa.
É a mesma coisa pessoal,
não basta eu estar na regra.
Eu estou,
ah Luiz,
eu não mando bobeira,
só mando mensagem
para cliente,
beleza cara,
mas entenda que você está
em dois continentes diferentes.
O WhatsApp vai falar assim,
ah cara,
você está me enganando.
Entendeu?
Então,
o uso do proxy pessoal,
o que é?
O proxy,
ele é um intermediário.
Então,
olha que legal que é.
Da minha casa,
eu mando uma mensagem,
vai direto
para o WhatsApp.
Se eu usar um proxy
na Evolution,
o que ele vai fazer aqui?
A hora que eu mandar
uma mensagem
do chat útil,
por exemplo,
ele vai mandar
para a Evolution,
só que não é a Evolution
que se conecta
diretamente com o WhatsApp.
Vai passar por esse proxy.
É esse proxy
que faz a conexão
com o WhatsApp.
Então,
na prática,
tecnicamente,
quando o WhatsApp
recebe a conexão,
o IP
que fez a conexão,
não é o IP
da máquina da Evolution,
é o IP do proxy.
E você consegue contratar,
pessoal,
a gente vai ter uma aula
disso ainda essa semana,
você consegue contratar
plataformas de proxy
que inclusive
ficam mudando
de IP para você.
É um comportamento,
pessoal,
aqui no 3G.
Eu moro no interior,
interior assim,
o nosso IP aqui
é praticamente fixo
de residencial.
Mas o celular,
pessoal,
se você reiniciar ele,
se você entra no elevador,
se você entra no elevador,
já é outro IP.
Então,
é um comportamento
mais humano
de ficar mudando de IP
de aparelho móvel.
Então,
é um ponto legal
porque o proxy,
ele vai ser uma camada a mais
para você enganar muito bem
a meta
na hora de você usar a Evolution.
Então,
ele vai evitar você
de usar o IP da VPS.
E qual é o problema
de usar o IP da VPS,
pessoal?
Vamos supor,
a situação que vocês vão fazer
com certeza
de colocar mais de um cliente
no mesmo IP.
Lá na meta,
tem os níveis de banimento.
Um dos níveis de banimento
é o banimento do IP.
Então,
eu tenho cinco clientes
na mesma VPS.
Se eu não uso o proxy,
um cliente A,
que é o primeiro cliente,
ele fez bobeira.
Começou a mandar
anúncio de política.
Por exemplo,
um pouco,
começou a banir ele.
Começou a dar
marcação de spam nele.
Se ele entrar
no Blacklist de IP,
todos os outros quatro
que estão com ele
na mesma máquina
não vão conseguir
enviar mensagem também.
Ou seja,
vão rodar junto
de bobeira ali.
Lembra que a gente
foi ouvir da mãe da gente
e disse,
ah,
não ando com uma companhia
e você vai rodar junto.
É isso.
Então, pessoal,
o bom do proxy
é que eu posso ter
uma VPS,
uma máquina,
na Hatchner,
no DigitalOcean,
em qualquer lugar daí.
Aí não interessa
onde que roda.
E aí,
essa minha máquina,
essa minha Evolution,
quando ela for enviar
a mensagem para o WhatsApp,
ela passa pelo proxy
e o proxy reenvia.
Eu posso,
inclusive,
através dessa mesma
instalação,
cada instância minha
usar um proxy diferente.
Cada cliente
contratar um proxy diferente.
Então,
eu tenho várias instâncias,
mas cada um,
na prática mesmo,
envia de um IP diferente.
Então,
se um cara desse
faz bobeira,
os outros,
assim,
eles não estão
no mesmo IP.
Então,
esse cara sai
e os outros continuam.
Então,
o proxy,
pessoal,
aqui no curso,
eu vou colocar ele
como recomendadíssimo.
Eu não vou pôr
como obrigatório,
porque não existe
uma maneira de usar ele.
Acho que não tem ali
um proxy gratuito.
E se tiver,
pessoal,
é o tipo de coisa
que é tão baratinho
de utilizar,
que nem compensa
usar o gratuito.
Mas,
eu não vou pôr
como obrigatório,
porque eu vou recomendar
que vocês assinem
um serviço
para usar ele.
Mas,
2 dólares por mês,
vocês vão pagar
3 dólares por mês
que vocês vão pagar
para poder usar lá
mais de 100 números de IP.
Então,
eu acho que vale a pena,
pessoal,
investir no proxy
se você for usar
a não oficial,
principalmente
para que você não
use o IP da VPS.
E também,
pessoal,
acontece com uma certa
frequência,
principalmente em provedores
menores,
de você ter problema
com um IP
com histórico ruim.
eu brinco muito,
pessoal,
aqui no curso
em relação a contábil.
Brinco bastante mesmo
em relação a contábil.
Mas,
a contábil,
ela tem uma característica
e a Retner
também tem,
de quando você apaga
uma VPS
e cria outra,
tem uma grande chance
de você receber
o mesmo IP.
Então,
às vezes,
você apagou uma VPS
e contratou outra,
ela vem com o mesmo IP.
Então,
numa situação
que um cliente
foi banido lá
pelo IP,
você quer remover
aquele IP
até você criar uma VPS
que vem com uma IP
nova,
é mais complicado.
Na contábil,
eu não tenho controle
sobre os IPs.
Na Retner,
eu já tenho controle
sobre os IPs.
Inclusive,
no nosso curso de Ressner,
eu mostro até como
você pode alocar IPs
para deixar os seus IPs
já guardadinho,
você paga baratinho
para ter o IP ali
para falar assim,
eu sei que o dia
que eu for usar esse IP aqui,
ele está limpinho
porque ele está aqui
três meses,
quatro meses,
seis meses
paradinho aqui comigo.
Então,
eu sei que ninguém
acabou de fazer
sacanagem com ele.
Então,
evita esse problema
de ter IP
com histórico ruim,
tá gente?
Até porque,
pessoal,
às vezes,
no dia a dia,
na correria aí,
tem cliente,
pessoal,
o que faz mesmo,
às vezes,
não é nem questão
de fazer por maldade,
às vezes,
a estratégia foi ruim mesmo.
Vocês que vão listar,
vão trabalhar,
às vezes,
só com a questão técnica,
só com a hospedagem,
vocês talvez não tenham
nem controle
sobre o que o cliente
está mandando ali.
Tem gente,
pessoal,
que manda copy ruim,
manda,
acontece,
todo mundo,
quem nunca,
né,
passou por isso daí.
Então,
o WhatsApp,
por ser um mecanismo
muito bom,
porém,
muito sensível,
porque vai ter vários filtros ali,
tem uma questão também
de reputação das pessoas
que recebem a mensagem,
pode marcar lá que é spam,
né,
Então,
acaba que você pode ter um IP
com histórico ruim.
E aí,
o que acontece?
Luiz,
eu vou ter que refazer
toda a minha máquina?
Eu vou ter que,
nossa,
eu vou ter que pegar todos
os meus clientes,
reconectar todos os meus clientes?
Não.
É só você ir lá
e trocar o proxy.
Você troca o proxy
sem reiniciar nada,
sem fazer nada,
o cliente não vai nem saber
o que aconteceu.
Por quê?
Porque não caiu no IP da VPS.
Talvez caia o problema
lá no IP do proxy.
E aí,
é só você trocar o IP do proxy,
manda ele rotacionar lá o IP.
Então,
fica mais fácil para vocês,
eu vou mostrar para vocês
um serviço
que ele faz até de maneira automática
esse giro de IPs aí, né?
Então,
é bom, pessoal,
porque ajuda no gerenciamento,
vocês como gestores,
vocês vão ter que tomar
essas decisões,
tem que saber esses truques.
Luiz,
eu preciso apagar tudo?
Não, cara,
vamos usar proxy, né?
O único sistema ali
que vai poder ter
alguma relação negativa
com o IP
vai ser a Evolution.
O Chatute não tem,
o DeFi não tem,
o Typebot não tem,
o NTN não tem,
mas o NTN pode ter.
Mas o...
a Evolution mais ainda,
tá, gente?
Se você for usar o oficial,
eu vou até colocar para vocês
aqui a perninha mais,
A API oficial não precisa
de proxy.
Em teoria,
não precisa de proxy.
O que que seria legal
de vocês fazerem
com a API oficial,
mas em casos muito,
muito remotos,
não vale nem a pena
colocar aqui,
mas só vou comentar,
é caso vocês encontrem
algum tipo de rate limit,
ou seja,
você tem ali
cinco clientes
usando a API oficial
e os cinco
estão enviando mensagem.
O rate limit,
pessoal,
é a quantidade de mensagens
que um servidor
aceita de um único IP,
de uma origem específica.
Então,
às vezes,
nem é tanta mensagem
que eles mandam individualmente,
mas somando
todos os clientes
que estão ali,
dá um volume considerável.
Então,
o uso do proxy
seria interessante por isso,
porque vocês poderiam
utilizar a API oficial,
mas cada um envia
de um IP diferente.
Então,
ah, Luiz,
eu tenho aqui,
de novo,
cada um,
cada um,
eu tenho 30 clientes
na mesma instalação,
ou seja,
o WhatsApp,
ele recebe
30 conexões diferentes
com o mesmo IP.
A chance de ter
um rate limit é grande.
Já com o uso de proxy,
você praticamente elimina,
tá?
Então,
de novo,
questão estratégica,
pessoal,
você como gestor,
tá certo que o gestor
não é tão estratégico assim,
mas na hora da reunião ali,
você é o técnico,
é você que tem que dar essas...
Ah, Luiz,
o cliente aqui,
vai pôr 20 números,
beleza,
proxy,
sem a menor chance
de não usar proxy.
Eu usaria proxy
até se fosse um número só.
Eu acho que,
de novo,
pessoal,
só não vou pôr
como obrigatório,
que eu tenho que pagar,
mas é um semi-obrigatório.
Sabe aquele opcional
que é irrecusável?
Então,
o proxy é assim,
tá, gente?
Então,
importante que vocês entendam
como é que ele funciona,
importante que vocês entendam
o papel dele,
tá?
E por fim,
pessoal,
a gente vai ter aqui,
então,
essa questão das instâncias
na prática, né?
Então,
você vai ter dois tipos de instâncias,
uma instância através de um aparelho,
que é a não oficial,
e você vai ter a instância através da versão oficial da Evolution.
Na instância não oficial,
você vai ter sempre um aparelho,
e aqui é importante,
pessoal,
entender que a Evolution,
ela vai se basear no WhatsApp Web.
Então,
praticamente tudo que tem no WhatsApp Web,
está disponível na Evolution.
Alguns recursos que não estão disponíveis no Web,
não tem como estar na Evolution.
A Evolution,
ela simula o uso da versão Web, tá?
Então,
importante entender isso daí.
Você vai ter que ter um proxy,
tá?
Então,
de novo, né, gente?
Loucura não usar o proxy.
Vivemos bem sem o proxy,
viveremos melhor com o proxy, tá?
A regra é essa.
Luiz,
posso usar sem o proxy?
Pode, pessoal,
mas, de novo,
pelo preço dele
e pelo retorno,
não vejo motivo para não usar, tá?
Você vai ter a chave da instância,
então,
cada instância
tem a sua própria API key,
tá?
que é limitada
a somente aquela instância.
Na versão do aparelho,
pessoal,
você vai fazer conexão
por QR Code,
geralmente.
Então,
tem toda essa logística
de como é que você vai
sincronizar ali com o cliente.
Essa questão
dele poder ver esse QR Code,
aí,
cada um faz de um jeito, né?
Uma opção é você dar o acesso
ao Manager para ele,
mas daí eu morro de medo
de apertar um botão vermelho
e apagar tudo,
mas é uma opção
que vocês vão ter.
Pessoal,
existe a possibilidade
de uma reconexão
que também é um ponto
que vocês têm
que levar em conta
quando for negociar
com o cliente,
quando for levar
a evolução para o cliente,
falar,
cliente,
seguinte,
cara,
pode ser que
numa segunda-feira
à tarde
a conexão caia,
e aí o seu bot
não vai funcionar,
o seu chat útil
não vai funcionar,
o que foi recebido
naquele intervalo
você perde.
Então,
pessoal,
dependendo do tipo
de negócio,
dependendo do que
o cliente faz,
isso aqui pode ser
um fator importante
entre usar essa versão
do aparelho
ou usar a versão oficial,
porque a versão oficial
não cai,
não tem desconexão dela,
o que pode existir
é um banimento,
mas aí é um outro problema,
é um problema maior,
mas entenda,
pessoal,
pode ser que aconteça,
e é muito relativo,
tem aluno aqui que fala,
Luiz,
nunca caiu,
o meu pessoal,
muito difícil,
muito difícil,
o meu eu reconectei
porque eu migrei
da 1 para 2
e eu não tinha como migrar,
então eu tive que desconectar
o meu e reconectar de novo,
mas assim,
fica semanas,
meses sem reconectar,
e eu ainda sou chato,
sou muito chato,
eu ainda gosto
de desconectar
e reconectar de novo,
porque eu tenho
as minhas teorias
da conspiração também,
então eu acho
que se eu ficar
num ciclo
conectando e reconectando,
eu acho que é menos pior
do que eu ficar,
deixar lá e esperar
ele reconectar,
então vamos pôr,
a cada 2, 3 meses
você fazer isso daí.
Pessoal,
as integrações,
elas ficam amarradas
nas instâncias,
tá?
E é importante entender,
pessoal,
que as integrações,
elas funcionam igualmente,
tanto na versão não oficial,
quanto na versão oficial,
então isso aqui é um ponto,
de novo,
para que vocês mudem
a cabeça de vocês,
como diz os
bambam aí,
mudar o mindset,
né?
Pessoal,
eu vou,
eu sempre fui muito sincero,
até nas lives da Evolution mesmo,
eu sempre comentei assim,
o pessoal estranho,
mas o meu papel
é contar a realidade,
né?
Um dos motivos
de que eu nunca utilizei,
eu uso a Evolution em produção,
mas assim,
a que eu mais uso
é a oficial,
por uma questão de branding,
nem é uma questão técnica,
tá?
Às vezes eu mando
uma informação mais sensível
para alguém,
eu prefiro que vá
com toda aquela carga
da pessoa saber
que eu uso,
escreve lá, né?
o Mobile Web
é parceiro da meta,
então dá uma,
uma carteirada
junto ali, né?
Mas,
só por isso,
só por isso.
Agora,
eu para pensar
que eu posso fazer
tudo o que a Evolution
faz,
independente
se eu estou
ou não na oficial,
eu vou ser sincero,
pessoal,
que até agora
eu não assimilei isso,
até montando o curso,
eu fiquei,
tem hora que dá um install,
você fala,
nossa, cara,
acabou, né?
Acabou aquela história,
acabou aquela história
do ter que chegar no cliente,
convencer o cliente,
ah,
eu vou perder meu número,
ah,
vai quebrar meu celular,
vai colocar vírus
no meu WhatsApp,
pessoal,
a gente ouviu tudo,
olha,
um ano de consultoria
da Evolution,
já ouvi de tudo,
vai pegar vírus
no meu celular
porque eu estou usando a Evolution,
tipo,
o cara não tem a menor noção,
ele nem sabe
que nem passa
pelo celular dele
aquilo ali,
mas na cabeça dele,
é assim que funciona,
né?
A Evolution manipula o aparelho,
manipula a conta do WhatsApp,
né?
E ela nos conecta
no seu aparelho,
ela nos conecta
diretamente na
na P oficial,
como funciona o WhatsApp web,
o WhatsApp descritório
que a gente usa aqui
no dia a dia,
no Mac,
no Windows, né?
Então, pessoal,
isso aqui é uma,
eu acho que isso aqui
é um ponto importante
para que vocês reflitam
e quem aí tem slide,
quem tem página de vendas,
quem tem landing page,
eu sei lá o que for
que você tenha,
refaz,
é,
pensa na Evolution
como se fosse um framework,
é um framework
que tem dois canais,
o canal oficial
e o não oficial,
mas o framework
funciona igual
para os dois,
com exceção,
é claro,
de grupos
que não tem na oficial,
mas de novo,
a maioria aí
não vai nem ligar
para a existência
da opção de grupos ali
e você pode muito bem
usar o oficial
para tudo
e a gestão de grupos,
aí sim você pode pegar
um aparelhinho velho aí,
colocar um chip nele
e gerenciar por ali
que não tem problema nenhum,
isso aí se cair,
se banir,
se quebrar,
não vai atrapalhar nada,
né gente?
Mas o uso da versão oficial
é um pouco mais simples,
né?
Porque, de novo,
em algumas situações
você pode querer proxy,
mas geralmente
não vai precisar de proxy,
não tem reconexão,
não tem QR Code,
você vai lá,
você vai ter que ter
um número aprovado
pela meta,
né?
Você também vai ter
uma chave aqui,
uma API de instância
para poder enviar mensagens,
só que, de novo, pessoal,
aqui é legal pelo seguinte,
na Evolution eu vou colocar
os dados da minha versão oficial
e eu me comunico
com a Evolution,
não me comunico mais
diretamente com o WhatsApp,
no final do curso
a gente vai colocar
a integração
com a API não oficial,
tá?
Você vai apontar
os seus webhooks
para a Evolution,
o que é maravilhoso,
porque lá no WhatsApp,
pessoal,
eu só posso ter um webhook.
A meta,
ela meio,
me parece que ela faz
o sistema para a gente
não usar,
não sei se vocês tiveram
a mesma sensação
que você,
a painel dela,
ela não quer você lá,
tudo que você faz
é limitado,
quando você consegue fazer.
Então,
qualquer problema,
eu quero usar
o Typebot e o ChatWoot
e os dois esperam,
o Typebot e o ChatWoot
tem integração
com a API oficial,
mas eu só posso
configurar um webhook,
mas eu tenho dois sistemas.
E agora,
o que eu faço?
Agora não,
com a Evolution não.
Maravilhoso,
porque vem para a Evolution
esse webhook da API oficial
e a Evolution distribui
nas integrações
que eu configurei.
Então,
matou o problema ali.
É o tipo de coisa
que a gente não precisa
nem pensar mais
como é que funciona.
E um ponto importante aqui,
pessoal,
também é a negociação.
geralmente,
eu acho que seria uma boa
quando vocês forem
conversar com o cliente,
vocês começarem a conversa,
começar ali a prospecção
usando um aparelho.
Vocês vão ver mais para frente,
quando a gente for gravar aqui
a aula sobre dicas
para não ser banido
do WhatsApp,
que o número novo
é um pouco mais problemático
do que o número
que já está
há um bom tempo
no mercado.
mas existe um outro problema ali.
Como sempre vai correr risco,
pessoal,
aqui na não oficial
e na oficial,
você tem o risco
do banimento.
É que é diferente o banimento.
Aqui você realmente é banido.
Aqui existe uma
punição de conta.
Você pode pedir lá
para reaver
e eles voltam para você
com outro número talvez.
Aqui já não tem
inegociável.
Mas vocês vão ter que tomar
essa decisão como gestor.
Luiz,
eu vou começar um MVP.
Eu vou fazer com o cliente
uma estratégia nova.
Pessoal,
pega um número novo.
Não vamos colocar
o número que ele já tem
um histórico bom em risco.
Principalmente
no momento de teste.
Luiz,
testamos.
Nossa,
ficou legal.
A gente viu
que não é um volume
grande de mensagem.
As pessoas gostaram
de interagir.
Aí eu acho
que é hora
de você vir
transferir
esse atendimento
aqui do número novo
para o número antigo.
Mas quando for desenvolver
pessoal,
quando você tiver
a chance de errar,
erra num número
que não tem problema.
Você errar
no número oficial
do cara,
nem sempre consegue
recuperar.
É bem recuperável
aqui,
mas nem sempre dá.
Aqui também,
aqui é diferente.
Mas como você está pagando
aqui,
então o dinheiro
ele fala mais alto.
Aqui,
geralmente
não está pagando,
porque você tem
as versões pagas
da versão
business,
então vai ser
um pouco mais
difícil.
Então eu acho
que vai começar
pessoal,
um cliente novo,
pega o número
da parte,
usa o número
da parte,
testa o bot,
monta tudo ali,
faz simulação ali,
até faz o MVP,
põe para rodar
com algum cliente
ou outro ali
para poder ver
como é que vai ser
o feedback.
Aí depois de pronto
você reconecta
e põe no celular
oficial dele lá,
no celular principal.
Mas nunca esqueça
pessoal,
que existe
possibilidade
de banimento,
mesmo você
andando na linha,
quem decide
isso é o WhatsApp.
Então,
a gente vê
algumas situações,
vamos lá pessoal,
de 0 a 10,
2,
mas é que tem
gente que vive
nesse 2,
tem gente que
só faz o 2,
nicho black,
é sempre uns nomes
assim,
aí não tem mesmo pessoal,
aí não tem muito
o que fazer,
mas se você
anda na linha,
se você respeitar
o WhatsApp,
se você entender
que não é um negócio
de alto volume,
não é um negócio
para você tacar o terror,
se você quiser
preservar o número,
se você não quiser
preservar o número,
dá para tacar o terror,
mas preservando o número,
tem que ir devagar.
E de novo,
deu certo aqui,
aí sim eu iria
para um business cloud,
lembrando que aqui
vai ter um custo maior
do que aqui,
tá?
Então,
é um ponto importante
para vocês terem em mente
quando forem
cogitar e apresentar
a Evolution
para um cliente,
tá?
Pessoal,
tem dúvida?
Comenta aqui na aula,
tá?
Um abraço e até a próxima aula.
