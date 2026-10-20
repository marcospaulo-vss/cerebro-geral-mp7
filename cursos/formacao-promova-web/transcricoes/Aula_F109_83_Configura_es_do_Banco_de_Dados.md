---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F109"
message_id: 111
tamanho_mb: 346.56
atualizado: 2026-10-19
---

# #F109 83. Configurações do Banco de Dados

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `346.56 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, e aqui a gente chega num conjunto de variáveis que são também aí das mais importantes, tá?
[00:07 - 00:14] E é a primeira grande mudança da Evolution. Agora, pessoal, na Evolution você vai ter um banco PostGree.
[00:14 - 00:23] Então você que instalou aí o N8N, o Chatwoot, o Typebot, você foi lá e criou um banco no PostGree, você passou ali as informações do PostGree.
[00:23 - 00:36] E aqui na Evolution é o mesmo processo, só que aqui na Evolution eu vou marcar essa variável DatabaseEnable como True, tem que estar essa variável aqui, tá gente?
[00:37 - 00:43] Ela está aqui mais por padronização mesmo, porque ela não precisaria nem ter essa variável Enable como True, ele não roda sem isso daí.
[00:43 - 00:52] O Provider, pessoal, é PostGree. E aqui eu tenho que fazer mais uma ressalva para vocês. A Evolution já é compatível com o MySQL.
[00:53 - 00:59] Então quem tem já um MySQL rodando, pode perfeitamente conectar a Evolution nele, roda normal.
[01:00 - 01:04] Mas eu recomendo para vocês o PostGree, porque a gente vai usar muito mais o PostGree com outros sistemas.
[01:05 - 01:07] Então é um banco a menos para você poder gerenciar, tá?
[01:07 - 01:15] Mas se você vier aqui para o MySQL e na string de conexão você usar a string de conexão do MySQL, roda normal, tá bom?
[01:16 - 01:20] No nosso caso aqui é a string de conexão do PostGree, tá?
[01:20 - 01:32] E aqui na string de conexão, pessoal, você vai ter PostGree SQL, que é o driver, aí eu vou ter o usuário, a senha, a arroba, o nome do PostGree, a porta e o nome do banco.
[01:34 - 01:36] Pessoal, vamos desmembrar melhor isso daqui.
[01:36 - 01:41] Lá no meu servidor, eu já vou ter um PostGree rodando.
[01:41 - 01:45] Aqui no curso a gente instalou um PostGree para rodar o NHA e no chat hoje para rodar tudo.
[01:46 - 01:52] Com certeza esse seu PostGree está rodando talvez num banco de dados à parte, por exemplo, tá?
[01:52 - 02:03] Só que eu comentei com vocês, e aí vai ser uma escolha sua, que você pode rodar outro PostGree só para rodar a Evolution.
[02:04 - 02:09] Então, pessoal, no fim das contas, qual vai ser a minha grande ideia para vocês?
[02:10 - 02:21] Vamos ter um conjunto de ferramentas, um PostGree e um Regis para a Evolution, para o DeFi, tá?
[02:21 - 02:23] E vamos ter outro para o NHN.
[02:24 - 02:25] Por quê?
[02:25 - 02:27] Porque o NHN, pessoal, ele é o que mais consome.
[02:28 - 02:30] O banco do NHN é um banco grande.
[02:31 - 02:36] Por mais que você configure, no curso ele tem, mostrando como é que você configura as variáveis de ambiente de limpeza dele,
[02:37 - 02:39] ele tende a ser um banco expansivo.
[02:39 - 02:43] Ele vai armazenar por um bom tempo um número X de informação.
[02:43 - 02:48] Então, eu acho que é legal, por enquanto, pessoal, para vocês não complicarem muito esse setup de vocês também,
[02:49 - 02:51] e para a gente não ficar aqui inventando moda,
[02:52 - 02:57] se possível, deixa um PostGree e um Regis só para o seu NHN,
[02:57 - 03:02] e um outro PostGree e um outro Regis para o restante das ferramentas.
[03:03 - 03:03] Por quê?
[03:03 - 03:09] Porque de início, pessoal, que a gente tem histórico, o NHN é mais problemático nesse sentido.
[03:09 - 03:13] A gente não tem tanto histórico negativo com o Chatroot, com o Typebot.
[03:14 - 03:18] Agora, pessoal, a Evolution e o DeFi é a mesma coisa.
[03:18 - 03:20] A gente não tem tanto histórico dele assim.
[03:20 - 03:21] A Evolution acabou de sair.
[03:22 - 03:28] Então, nessa aula de início, vou sugerir para vocês separarem só o NHN.
[03:29 - 03:32] Quem puder fazer isso, quem for criar um servidor novo,
[03:32 - 03:35] o que vocês têm, pessoal, deixa rodando como está.
[03:35 - 03:38] Não tem problema, não é assim que a gente lida com essas coisas, tá?
[03:39 - 03:40] Mas, Luiz, eu vou criar um servidor novo amanhã.
[03:41 - 03:42] Eu vou criar um servidor novo hoje à noite.
[03:43 - 03:43] Beleza.
[03:43 - 03:49] Então, roda lá um banquinho para o PostGree, um stack para o PostGree e um outro stack para o restante das aplicações.
[03:49 - 03:52] De início, pessoal, separar só o NHN.
[03:53 - 03:56] Vamos, com o tempo, aqui na comunidade, como comunidade,
[03:57 - 04:02] vamos observar o DeFi e vamos observar a Evolution para ver até onde vai.
[04:03 - 04:03] Por quê, pessoal?
[04:03 - 04:07] Porque a Evolution, vocês vão ver aqui, eu posso salvar bastante coisa nela.
[04:08 - 04:13] Então, dependendo de como é que for o seu WhatsApp, e aí é importante entender isso,
[04:13 - 04:15] depende de como é que é o seu WhatsApp aí.
[04:16 - 04:18] O meu WhatsApp, pessoal, eu estou nos grupos do Cláudio Air,
[04:19 - 04:22] eu devo receber aqui umas 5, 6 mil mensagens por dia.
[04:23 - 04:25] Só de grupo do Cláudio Air, porque é muito grupo.
[04:26 - 04:28] O grupo da Promovor Web, os outros grupos que eu participo também,
[04:29 - 04:31] e fora as pessoas que falam comigo ao longo do dia.
[04:31 - 04:34] Com certeza, ali, umas 4, 5 mil mensagens por dia.
[04:34 - 04:36] Não é um WhatsApp cheio, não.
[04:36 - 04:39] Tem um WhatsApp muito pior que o meu.
[04:39 - 04:43] Então, pessoal, como base, para a gente tomar como parâmetro,
[04:43 - 04:46] vamos separar o NHN e vamos juntar os outros.
[04:46 - 04:48] Mas vamos ficar de olho.
[04:48 - 04:51] Sabe, criança, que meus filhos, eu faço assim, para eles assim,
[04:51 - 04:54] estou de olho no 6, cara, não vou ficar falando, não,
[04:54 - 04:55] não vou ficar atrás, mas estou de olho.
[04:56 - 05:00] Vamos ficar de olho na Evolution e no DeFi,
[05:00 - 05:03] porque são dois novos sistemas que entraram,
[05:03 - 05:05] a gente vai acompanhar eles ao longo do tempo
[05:05 - 05:07] para poder entender a mecânica deles.
[05:08 - 05:09] Como é que o DeFi vai se comportar?
[05:10 - 05:12] Como é que a Evolution vai se comportar?
[05:13 - 05:15] Então, acho que é importante ter esse papo, pessoal,
[05:15 - 05:18] até para a gente poder alinhar as expectativas aqui, tá?
[05:18 - 05:21] Então, nesse caso, pessoal, eu tenho aqui um PostGri rodando,
[05:21 - 05:23] esse PostGri meu não tem o NHN, tá?
[05:23 - 05:26] Ele está só com, está vazio ali para poder rodar a Evolution.
[05:27 - 05:28] Então, nesse meu PostGri, pessoal,
[05:29 - 05:31] vocês vão ter que abrir aqui o seu stack.
[05:31 - 05:34] Sempre bom você vir aqui, abre o seu stack do PostGri,
[05:35 - 05:38] vem aqui e vê qual foi a senha que você colocou.
[05:39 - 05:41] Ah, Luiz, a minha senha, no meu caso aqui, pessoal,
[05:41 - 05:43] por ser uma coisa didática, é senha mesmo, tá?
[05:44 - 05:45] Para que vocês venham aqui e olhem,
[05:46 - 05:49] e para que vocês não lancem stack com as senhas que eu crio aqui,
[05:50 - 05:52] porque senão vai estar todo mundo com senha igual aí, né?
[05:53 - 05:54] Então, eu coloquei essa senha aqui,
[05:54 - 05:56] porque como é um absurdo, vocês vão mudar.
[05:56 - 05:57] Vai incomodar vocês, vocês vão mudar.
[05:58 - 05:59] Se eu venho aqui e põe um hashzinho bonito,
[06:00 - 06:03] ixi, o que vai ter de hashzinho bonito por aí não está escrito, né?
[06:03 - 06:06] Então, a gente já fica esperto já em relação a isso daí.
[06:07 - 06:08] Então, essa aqui é a minha senha.
[06:08 - 06:10] Então, essa senha que eu vou colocar aqui, tá?
[06:11 - 06:13] Por padrão, pessoal, o usuário PostGris,
[06:13 - 06:15] é um usuário padrão do PostGris,
[06:15 - 06:17] dois pontos, a senha.
[06:17 - 06:19] Arroba o nome do PostGris.
[06:19 - 06:22] O nome do PostGris, pessoal, é esse daqui, ó.
[06:23 - 06:24] PostGris.
[06:24 - 06:27] Então, se você criou mais de um PostGris,
[06:27 - 06:30] o PostGris, que é o seu PostGris aí da Evolution,
[06:31 - 06:33] você vai ter que pegar esse nome que você deu para o serviço
[06:33 - 06:36] e colocar aqui, depois do arroba.
[06:37 - 06:37] Tá bom?
[06:37 - 06:39] Então, super simples, pessoal.
[06:39 - 06:40] É só fazer com um pouquinho de atenção.
[06:41 - 06:43] Olha, desde o dia que eu falei para vocês
[06:43 - 06:44] que era bom a gente separar isso aí,
[06:44 - 06:46] o que fizeram de confusão,
[06:46 - 06:47] que isso daqui não está escrito.
[06:47 - 06:48] E é um negócio simples.
[06:49 - 06:51] O nome do serviço, o nome que...
[06:51 - 06:53] Então, eu posso ter esse PostGris aqui,
[06:53 - 06:55] ele pode se chamar PostGris Normal
[06:55 - 06:57] e eu posso ter o PostGris NHN
[06:57 - 07:02] Lá no NHN, eu aponto o meu NHN para o PostGris NHN.
[07:02 - 07:05] Na minha Evolution, eu aponto para o meu PostGris Normal
[07:05 - 07:07] ou para o meu PostGris Evolution.
[07:07 - 07:10] O que você achar mais fácil, tá, gente?
[07:10 - 07:12] Lembrando que não é obrigatório.
[07:12 - 07:14] Não é obrigatório usar assim.
[07:14 - 07:16] Você segue a regra se você quiser.
[07:16 - 07:17] Eu digo para vocês, experiência,
[07:18 - 07:20] que eu prefiro separar só o NHN por enquanto,
[07:20 - 07:22] mas vamos ver com o tempo
[07:22 - 07:23] como que a Evolution vai ficar, né?
[07:24 - 07:26] Pode ser que a gente tenha que separá-la também, tá?
[07:26 - 07:29] Mas de início, vamos dar um crédito para ela.
[07:29 - 07:31] Sacanagem começar com a Evolution negativo, né?
[07:31 - 07:32] Vamos dar um crédito para ela.
[07:32 - 07:34] Vamos fazer ela quebrar.
[07:34 - 07:35] A hora que ela quebrar, a gente fala assim,
[07:35 - 07:36] putz, cara, quebrou mesmo.
[07:36 - 07:37] Aí a gente vem e arruma.
[07:38 - 07:40] Outro ponto, pessoal, é esse barra final aqui.
[07:40 - 07:42] Nessa barra, você vai definir
[07:42 - 07:44] qual que é o banco de dados
[07:44 - 07:48] dentro desse servidor aqui, tá?
[07:48 - 07:51] Então, você pode ter várias Evolutions
[07:51 - 07:54] e cada uma no seu banco de dados.
[07:54 - 07:56] Não precisa ser no mesmo servidor.
[07:56 - 07:58] Não precisa ser servidor separado, pessoal.
[07:58 - 08:00] Então, eu posso ter um servidor PostGris.
[08:00 - 08:02] Eu posso ter um stack desse daqui, ó.
[08:02 - 08:06] Aqui dentro, eu vou ter vários bancos de dados, né?
[08:06 - 08:08] Para poder rodar as minhas Evolutions.
[08:08 - 08:10] Caso você queira rodar várias Evolutions.
[08:10 - 08:12] Só que o David, pessoal, ele não parou aí.
[08:13 - 08:14] O David, ele foi muito legal com a gente.
[08:15 - 08:17] Porque quando você parte para a ideia
[08:17 - 08:18] do modelo SaaS,
[08:19 - 08:20] você quer simplificar as coisas.
[08:21 - 08:22] Então, olha que legal.
[08:23 - 08:25] Eu posso ter um banco Evolutions.
[08:25 - 08:27] Então, eu posso ter um servidor de PostGris
[08:27 - 08:29] e um banco Evolutions lá dentro
[08:29 - 08:30] desse servidor de PostGris.
[08:31 - 08:34] E eu posso configurar várias instâncias da Evolution
[08:34 - 08:36] usando esse mesmo banco.
[08:37 - 08:39] Mas, Luiz, como é que ele vai saber
[08:39 - 08:44] que essa instância é desse Evolution
[08:44 - 08:46] e essa instância é daquela Evolution.
[08:46 - 08:47] Porque ele criou, pessoal,
[08:47 - 08:50] esse Database Connection Client Name aqui, ó.
[08:50 - 08:51] Evolution V2.
[08:52 - 08:54] Então, você pode vir aqui
[08:54 - 08:56] e colocar, por exemplo,
[08:56 - 08:57] servidor A,
[08:57 - 08:58] servidor B,
[08:59 - 09:00] servidor C
[09:00 - 09:02] usando esse mesmo banco.
[09:02 - 09:04] Então, eu vou ter um banco
[09:04 - 09:04] no PostGris,
[09:05 - 09:06] uma tabela só,
[09:06 - 09:08] só uma lista de tabela
[09:08 - 09:09] só no PostGris
[09:09 - 09:10] e ali dentro,
[09:11 - 09:11] logicamente,
[09:12 - 09:13] separado as conexões.
[09:14 - 09:14] Então, isso aqui eu achei
[09:14 - 09:15] que foi um ponto importante.
[09:16 - 09:16] Isso aqui eu acho
[09:16 - 09:17] que é um ponto legal
[09:17 - 09:19] de vocês observarem.
[09:19 - 09:21] Luiz, é para todo mundo isso?
[09:21 - 09:21] Não, pessoal.
[09:22 - 09:23] 99% das pessoas
[09:23 - 09:24] não precisa mexer com isso.
[09:24 - 09:25] Mas, eu expliquei isso
[09:25 - 09:26] só para vocês verem
[09:26 - 09:27] a que ponto chegou.
[09:27 - 09:29] Até onde o Davidson mergulhou
[09:29 - 09:30] para poder permitir
[09:30 - 09:32] quem aqui faz um uso
[09:32 - 09:33] muito mais avançado
[09:33 - 09:34] da ferramenta,
[09:35 - 09:35] como é que ele deixou
[09:35 - 09:37] o negócio muito flexível mesmo
[09:37 - 09:40] para que você possa trabalhar, tá?
[09:40 - 09:41] Isso aqui, pessoal,
[09:41 - 09:42] também é muito legal
[09:42 - 09:44] para quem usa, por exemplo,
[09:44 - 09:45] o Supabase.
[09:46 - 09:47] Então, você pode ter
[09:47 - 09:48] um servidor do Supabase
[09:48 - 09:50] e conectar várias Evolutions
[09:50 - 09:52] nesse mesmo servidor Supabase.
[09:52 - 09:53] O que vai separar
[09:53 - 09:54] uma Evolução da outra
[09:54 - 09:56] nesse banco de dados único
[09:56 - 09:57] é esse nome aqui, ó.
[09:58 - 09:59] Então, você pode ter cliente A,
[09:59 - 10:01] servidor A, servidor B,
[10:01 - 10:02] servidor C.
[10:02 - 10:04] Lá dentro das tabelas
[10:04 - 10:04] do banco de dados
[10:04 - 10:05] vão ter várias instâncias
[10:05 - 10:07] separadas por esse nome aqui, tá?
[10:08 - 10:08] Então,
[10:09 - 10:11] vamos fazer um pix para o Deus, pessoal.
[10:11 - 10:12] Lembrando que na Evolution
[10:12 - 10:14] você tem a opção
[10:14 - 10:16] de fazer sponsor
[10:16 - 10:17] e poder fazer uma doação
[10:17 - 10:17] para o projeto,
[10:18 - 10:18] porque isso aqui, pessoal,
[10:18 - 10:20] ó, tem que doar muito.
[10:20 - 10:21] Muito, muito, muito, muito, muito.
[10:21 - 10:22] Porque, olha,
[10:22 - 10:23] é difícil chegar
[10:23 - 10:24] num sistema, pessoal.
[10:24 - 10:25] Eu trabalho com OpenSearch
[10:25 - 10:26] tem mais de 12 anos.
[10:27 - 10:27] 12 anos
[10:27 - 10:28] que eu trabalho com OpenSearch.
[10:28 - 10:29] Eu nunca vi um sistema
[10:29 - 10:31] chegar nesse nível
[10:31 - 10:32] de configuração aqui.
[10:32 - 10:33] E olha que a gente lida, pessoal,
[10:33 - 10:34] com sistemas gigantes.
[10:34 - 10:35] Empresas grandes.
[10:35 - 10:36] NHN, empresa grande.
[10:37 - 10:38] ChatUlt, empresa grande.
[10:39 - 10:40] TypeBot é uma empresa
[10:40 - 10:41] pequena, média.
[10:42 - 10:43] DeFi, pequena, média.
[10:43 - 10:44] Mas o DeFi vai ser grande.
[10:45 - 10:46] Eles não chegam
[10:46 - 10:47] nesse grau de configuração aqui.
[10:47 - 10:48] Então, realmente, pessoal,
[10:48 - 10:49] o David faz um trabalho
[10:49 - 10:50] maravilhoso aqui.
[10:50 - 10:51] A gente tem que,
[10:51 - 10:52] como entusiasta também,
[10:53 - 10:54] tem que tirar o chapéu
[10:54 - 10:54] para ele, tá?
[10:55 - 10:56] Pessoal,
[10:56 - 10:56] e aqui, então,
[10:57 - 10:58] aqui é relacionado
[10:58 - 10:59] à configuração do banco.
[11:00 - 11:01] Lembrando, pessoal,
[11:01 - 11:02] que quem aqui viu
[11:02 - 11:02] o NHN,
[11:03 - 11:04] eu tinha que abrir
[11:04 - 11:05] o posto de igreja
[11:05 - 11:05] e criar o banco.
[11:06 - 11:06] No ChatUlt,
[11:07 - 11:07] eu tenho que abrir
[11:07 - 11:08] o posto de igreja
[11:08 - 11:08] e criar o banco.
[11:09 - 11:10] O Davidson, não.
[11:10 - 11:11] O Davidson vai verificar
[11:11 - 11:12] se o banco existe.
[11:12 - 11:13] Se o banco não existe,
[11:13 - 11:14] automaticamente,
[11:14 - 11:15] ele cria o banco
[11:15 - 11:16] para a gente.
[11:16 - 11:17] Então,
[11:17 - 11:18] mais um ponto aí,
[11:18 - 11:19] uma etapa a menos
[11:19 - 11:20] que eu vou ter
[11:20 - 11:21] para configurar aqui
[11:21 - 11:22] a minha aplicação.
[11:23 - 11:24] E aí, pessoal,
[11:24 - 11:24] a gente cai
[11:24 - 11:26] nessas variáveis aqui,
[11:26 - 11:28] nesse grupinho
[11:28 - 11:29] de variáveis aqui,
[11:29 - 11:30] que é o seguinte,
[11:30 - 11:31] pessoal.
[11:31 - 11:32] Por padrão,
[11:33 - 11:33] então,
[11:33 - 11:34] presta bem atenção
[11:34 - 11:34] em mim aqui,
[11:34 - 11:35] por padrão,
[11:36 - 11:36] eu coloquei
[11:36 - 11:38] tudo como true ali,
[11:39 - 11:40] considerando
[11:40 - 11:41] que vocês vão
[11:41 - 11:42] utilizar os recursos.
[11:44 - 11:45] Ou seja,
[11:45 - 11:46] vocês vão querer
[11:46 - 11:47] que tenha ali
[11:47 - 11:48] mensagem salva,
[11:48 - 11:49] vocês vão querer ali
[11:49 - 11:51] informações da instância,
[11:52 - 11:52] vocês vão querer
[11:52 - 11:53] salvar ali
[11:53 - 11:54] os contatos
[11:54 - 11:56] no banco da Evolution.
[11:56 - 11:57] Por que, pessoal?
[11:57 - 11:58] Porque no curso
[11:58 - 11:59] eu vou usar o MetaBase
[11:59 - 12:01] para poder vir aqui
[12:01 - 12:02] e puxar a estatística,
[12:02 - 12:02] tá?
[12:03 - 12:04] Mas,
[12:04 - 12:06] é um recurso opcional.
[12:07 - 12:08] Recomendadíssimo
[12:08 - 12:08] de utilizar,
[12:09 - 12:10] mas ele é opcional.
[12:10 - 12:10] Luiz,
[12:11 - 12:12] eu não quero salvar,
[12:12 - 12:12] cara.
[12:12 - 12:13] Beleza, pessoal.
[12:13 - 12:14] Direito sem de não salvar.
[12:15 - 12:15] Então,
[12:15 - 12:16] você vem aqui
[12:16 - 12:17] em algumas variáveis
[12:17 - 12:18] e coloca false,
[12:18 - 12:18] tá?
[12:19 - 12:19] E eu vou explicar
[12:19 - 12:20] um por uma
[12:20 - 12:20] qual que dá
[12:20 - 12:21] e qual que não dá.
[12:22 - 12:22] Pessoal,
[12:22 - 12:24] save data instance.
[12:25 - 12:25] Essa daqui
[12:25 - 12:27] tem que ser true.
[12:27 - 12:28] Vou até marcar aqui,
[12:28 - 12:28] ó,
[12:28 - 12:30] obrigatório.
[12:31 - 12:32] Por que, pessoal?
[12:32 - 12:33] Porque esse cara aqui,
[12:33 - 12:34] é nesse cara
[12:34 - 12:35] que você vai,
[12:35 - 12:36] que a Evolution
[12:36 - 12:37] vai salvar informações
[12:37 - 12:38] da sua instância,
[12:38 - 12:39] dos seus números
[12:39 - 12:39] conectados.
[12:40 - 12:40] Então,
[12:40 - 12:41] não tem como
[12:41 - 12:41] ficar sem ele.
[12:42 - 12:42] Não tem como
[12:42 - 12:43] ficar sem ele,
[12:43 - 12:43] pessoal.
[12:44 - 12:46] Data new message.
[12:46 - 12:47] Esse daqui
[12:47 - 12:50] já é opcional.
[12:52 - 12:52] Mas,
[12:52 - 12:53] é aquela história,
[12:53 - 12:54] é um opcional
[12:54 - 12:54] recomendado.
[12:55 - 12:55] Então,
[12:55 - 12:56] isso aqui é
[12:56 - 12:56] obrigatório,
[12:57 - 12:57] isso aqui é um
[12:57 - 12:58] opcional recomendado.
[12:59 - 12:59] Por que, pessoal?
[12:59 - 13:00] Porque aqui,
[13:00 - 13:01] já entra aquela questão
[13:01 - 13:03] que eu falei para vocês
[13:03 - 13:04] de tudo que for mandar
[13:04 - 13:05] na Evolution,
[13:05 - 13:06] qualquer mensagem
[13:06 - 13:07] que você enviar
[13:07 - 13:08] ou que você receber,
[13:09 - 13:10] seja através de um bot,
[13:10 - 13:11] seja através de um broadcast
[13:11 - 13:12] que você faça,
[13:12 - 13:13] um atendimento
[13:13 - 13:14] no chat útil,
[13:14 - 13:14] o que for,
[13:15 - 13:16] vai ficar salvo
[13:16 - 13:17] no banco de dados.
[13:18 - 13:18] Então,
[13:18 - 13:19] a tendência é o quê?
[13:20 - 13:21] Ele se expandir.
[13:21 - 13:22] Vocês viram naquela
[13:22 - 13:23] primeira aula
[13:23 - 13:24] que a gente fez.
[13:24 - 13:25] A Evolution,
[13:25 - 13:26] ela vai se expandindo.
[13:26 - 13:27] Os sistemas,
[13:28 - 13:28] naturalmente,
[13:28 - 13:29] vão se expandindo.
[13:30 - 13:30] Então,
[13:30 - 13:31] se você salvar
[13:31 - 13:32] isso daqui,
[13:32 - 13:33] o seu banco,
[13:33 - 13:34] ele só vai crescer.
[13:35 - 13:35] A Evolution
[13:35 - 13:36] não tem ainda,
[13:37 - 13:37] mas,
[13:37 - 13:38] pelo que eu sei,
[13:38 - 13:39] será criado
[13:39 - 13:41] um sistema de expurgo.
[13:41 - 13:42] Aqui no curso,
[13:42 - 13:43] eu vou fazer
[13:43 - 13:43] com vocês
[13:43 - 13:44] um expurgo
[13:44 - 13:45] pelo NHN,
[13:46 - 13:46] que vai ser
[13:46 - 13:47] uma solução
[13:47 - 13:48] para poder vir aqui
[13:48 - 13:49] e limpar a sua base
[13:49 - 13:50] de tempos em tempos.
[13:50 - 13:51] Mas,
[13:51 - 13:52] se você não fizer
[13:52 - 13:52] um expurgo,
[13:52 - 13:53] se você não apagar dados,
[13:54 - 13:54] esse banco,
[13:54 - 13:55] pessoal,
[13:55 - 13:56] só vai aumentar.
[13:57 - 13:58] Então,
[13:58 - 13:59] essa variável aqui,
[13:59 - 13:59] pensar,
[14:00 - 14:01] você precisa
[14:01 - 14:03] salvar as mensagens
[14:03 - 14:04] que você recebe
[14:04 - 14:04] da Evolution
[14:04 - 14:05] no banco
[14:05 - 14:06] da Evolution?
[14:07 - 14:07] Pessoal,
[14:08 - 14:09] a maioria não.
[14:09 - 14:10] Então,
[14:10 - 14:10] você poderia
[14:10 - 14:10] muito bem
[14:10 - 14:11] vir aqui
[14:11 - 14:12] e pôr
[14:12 - 14:13] como falso.
[14:13 - 14:15] Outra opção
[14:15 - 14:16] que você pode
[14:16 - 14:16] querer pôr
[14:16 - 14:17] como falso
[14:17 - 14:17] aqui
[14:17 - 14:18] é caso
[14:18 - 14:18] você use
[14:18 - 14:19] o chat
[14:19 - 14:19] UTI.
[14:20 - 14:20] Porque daí
[14:20 - 14:21] você vai salvar
[14:21 - 14:21] aqui
[14:21 - 14:22] e vai salvar
[14:22 - 14:23] de novo
[14:23 - 14:23] no chat
[14:23 - 14:24] UTI.
[14:24 - 14:25] Vai duplicar
[14:25 - 14:25] a mensagem.
[14:26 - 14:26] Então,
[14:27 - 14:27] se você
[14:27 - 14:27] vai usar
[14:27 - 14:28] o chat
[14:28 - 14:28] UTI,
[14:28 - 14:29] e aqui no curso
[14:29 - 14:29] eu vou
[14:29 - 14:30] recomendar
[14:30 - 14:30] sempre
[14:30 - 14:31] que vocês
[14:31 - 14:31] usem
[14:31 - 14:32] o chat
[14:32 - 14:32] UTI,
[14:32 - 14:32] então,
[14:33 - 14:33] isso aqui
[14:33 - 14:33] é falso
[14:33 - 14:34] mesmo
[14:34 - 14:34] na cabeça.
[14:34 - 14:34] Falso
[14:34 - 14:35] sempre.
[14:36 - 14:36] Pessoal,
[14:36 - 14:37] caso você
[14:37 - 14:37] põe
[14:37 - 14:38] a true
[14:38 - 14:38] aqui,
[14:39 - 14:39] caso você
[14:39 - 14:40] realmente
[14:40 - 14:40] queira
[14:40 - 14:41] salvar
[14:41 - 14:41] essas
[14:41 - 14:42] mensagens,
[14:42 - 14:42] também
[14:42 - 14:43] recomendo
[14:43 - 14:43] que você
[14:43 - 14:44] deixe
[14:44 - 14:44] habilitado
[14:44 - 14:44] esse
[14:44 - 14:45] message
[14:45 - 14:45] update.
[14:46 - 14:46] Porque
[14:46 - 14:47] assim que a
[14:47 - 14:47] mensagem
[14:47 - 14:47] chegar,
[14:48 - 14:48] assim que ela
[14:48 - 14:49] for lida,
[14:49 - 14:50] ele vai atualizar
[14:50 - 14:50] o registro
[14:50 - 14:50] para você
[14:50 - 14:51] informando
[14:51 - 14:51] isso daí.
[14:52 - 14:52] tá?
[14:52 - 14:53] Então,
[14:53 - 14:53] é mais uma
[14:53 - 14:54] informação
[14:54 - 14:55] importante.
[14:55 - 14:56] Se você
[14:56 - 14:56] pôr
[14:56 - 14:56] falso
[14:56 - 14:57] aqui
[14:57 - 14:58] e true
[14:58 - 14:58] aqui,
[14:58 - 14:59] não faz
[14:59 - 14:59] sentido,
[15:00 - 15:00] tá?
[15:00 - 15:00] Então,
[15:00 - 15:01] esse aqui
[15:01 - 15:02] é opcional
[15:02 - 15:03] e ele é
[15:03 - 15:04] relacionado
[15:04 - 15:04] com o
[15:04 - 15:04] de cima
[15:04 - 15:05] ali,
[15:05 - 15:05] tá?
[15:05 - 15:05] Então,
[15:06 - 15:07] gravar
[15:07 - 15:07] isso aí,
[15:07 - 15:07] tá,
[15:07 - 15:07] gente?
[15:08 - 15:08] Pessoal,
[15:09 - 15:09] contatos.
[15:10 - 15:11] Esse daqui
[15:11 - 15:12] eu já ponho
[15:12 - 15:14] como recomendado.
[15:16 - 15:16] Não é
[15:16 - 15:17] obrigatório,
[15:17 - 15:17] mas eu
[15:17 - 15:18] acho bom
[15:18 - 15:18] você ter
[15:18 - 15:20] um histórico
[15:20 - 15:20] de contatos,
[15:21 - 15:21] até como
[15:21 - 15:22] uma forma
[15:22 - 15:22] de backup,
[15:22 - 15:23] também,
[15:23 - 15:24] ali no seu
[15:24 - 15:24] banco de dados.
[15:24 - 15:24] Por quê,
[15:25 - 15:25] pessoal?
[15:25 - 15:25] Porque é muito comum.
[15:26 - 15:26] Eu vou contar
[15:26 - 15:27] para vocês um caso
[15:27 - 15:28] da Promovive aqui.
[15:28 - 15:29] Todo mundo que entra
[15:29 - 15:29] de aluno
[15:29 - 15:31] na Promovive,
[15:31 - 15:32] o Hotmart
[15:32 - 15:33] me manda o
[15:33 - 15:33] webhook,
[15:33 - 15:34] vem lá o e-mail
[15:34 - 15:34] da pessoa,
[15:35 - 15:35] o nome da pessoa,
[15:35 - 15:36] o telefone dela,
[15:36 - 15:37] busca e preenche o telefone
[15:37 - 15:39] e eu salvo na minha agenda.
[15:40 - 15:40] Por quê?
[15:40 - 15:41] Porque eu tenho
[15:41 - 15:41] essa informação
[15:41 - 15:42] no Hotmart,
[15:42 - 15:42] mas eu também
[15:42 - 15:43] tenho na minha agenda.
[15:44 - 15:44] Agora,
[15:44 - 15:45] quando eu falar
[15:45 - 15:46] com as pessoas
[15:46 - 15:46] pela Evolution,
[15:47 - 15:47] eu também posso ter
[15:47 - 15:48] esse backupzinho aqui,
[15:48 - 15:48] ó.
[15:49 - 15:49] Eu posso vir aqui
[15:49 - 15:51] e fazer uma exportação
[15:51 - 15:52] num final de semana,
[15:52 - 15:53] eu posso enviar
[15:53 - 15:54] para o cliente
[15:54 - 15:54] uma vez por mês
[15:54 - 15:55] um backup
[15:55 - 15:56] de todas as pessoas
[15:56 - 15:57] que interagiram com ele.
[15:57 - 15:58] Eu posso vir aqui
[15:58 - 15:59] e buscar estatísticas,
[16:00 - 16:01] quantos novos contatos
[16:01 - 16:02] apareceram.
[16:03 - 16:03] Assim que uma pessoa
[16:03 - 16:04] falar num grupo,
[16:04 - 16:05] ela vai ser cadastrada
[16:05 - 16:06] também aqui.
[16:06 - 16:07] Então,
[16:07 - 16:07] essa tabela,
[16:07 - 16:07] pessoal,
[16:08 - 16:08] ela não é uma tabela
[16:08 - 16:09] que vai ficar gigantona,
[16:10 - 16:11] não é que nem
[16:11 - 16:12] o de mensagens,
[16:12 - 16:13] que cada mensagem,
[16:13 - 16:14] imagina,
[16:14 - 16:15] no meu caso aqui,
[16:15 - 16:16] quatro,
[16:16 - 16:17] cinco mil mensagens
[16:17 - 16:17] por dia
[16:17 - 16:19] eu vou adicionar
[16:19 - 16:20] naquela tabelinha ali.
[16:20 - 16:21] Aqui não é assim,
[16:21 - 16:22] eu devo ter aqui
[16:22 - 16:23] uns mil contatos
[16:23 - 16:23] no máximo.
[16:24 - 16:24] Então,
[16:24 - 16:25] não é uma informação
[16:25 - 16:27] que vai atrapalhar,
[16:27 - 16:27] tá?
[16:27 - 16:29] Mas eu acho que seria legal
[16:29 - 16:30] vocês salvarem aqui
[16:30 - 16:32] os contatos,
[16:32 - 16:32] tá?
[16:32 - 16:33] Mas,
[16:33 - 16:33] de novo,
[16:33 - 16:35] fica a seu critério.
[16:35 - 16:35] Luiz,
[16:35 - 16:36] eu uso o chat UTI,
[16:37 - 16:38] eu já salvo lá
[16:38 - 16:39] no chat UTI os contatos.
[16:40 - 16:40] Beleza,
[16:40 - 16:40] pessoal.
[16:41 - 16:41] Mas,
[16:41 - 16:43] como é em teoria,
[16:43 - 16:44] é pouquinha informação,
[16:44 - 16:45] não tem problema
[16:45 - 16:46] duplicar isso daqui,
[16:46 - 16:46] tá?
[16:46 - 16:47] É pouco mesmo,
[16:47 - 16:48] são pequenos megabytes ali
[16:48 - 16:50] que vai ocupar espaço
[16:50 - 16:51] para vocês.
[16:52 - 16:52] Pessoal,
[16:52 - 16:53] aqui no chat,
[16:54 - 16:55] esse daqui também
[16:55 - 16:56] eu acho que ele é opcional,
[16:58 - 16:58] tá?
[16:59 - 16:59] Que é o seguinte,
[17:00 - 17:01] chat é essa conversa
[17:01 - 17:02] que você tem ativa
[17:02 - 17:03] aqui com o contato.
[17:04 - 17:04] Então,
[17:04 - 17:05] ele armazena um status,
[17:05 - 17:06] você está arquivado,
[17:06 - 17:07] não está arquivado,
[17:07 - 17:07] tudo,
[17:08 - 17:09] a data da última mensagem.
[17:10 - 17:10] Então,
[17:10 - 17:11] de novo,
[17:11 - 17:11] tá, pessoal?
[17:11 - 17:12] Eu acho que aqui
[17:12 - 17:13] já entra muito no inútil,
[17:13 - 17:14] vamos dizer assim.
[17:14 - 17:15] Claro que eu tenho certeza
[17:15 - 17:16] que alguém aí
[17:16 - 17:17] vai achar uma finalidade
[17:17 - 17:17] para ele,
[17:18 - 17:19] mas como eu vou usar
[17:19 - 17:19] o chat UTI,
[17:19 - 17:20] eu prefiro ver isso aí lá,
[17:21 - 17:21] tá?
[17:21 - 17:21] Então,
[17:21 - 17:23] eu também não salvaria
[17:23 - 17:24] aqui o meu chat,
[17:24 - 17:24] tá?
[17:25 - 17:25] Então,
[17:25 - 17:26] fica a seu critério
[17:26 - 17:27] se você salvar.
[17:27 - 17:28] Eu vou salvar tudo aqui,
[17:28 - 17:28] pessoal,
[17:28 - 17:29] só para ficar certinho
[17:29 - 17:29] na aula,
[17:30 - 17:30] tá?
[17:30 - 17:30] Mas,
[17:30 - 17:31] vocês pegaram aqui
[17:31 - 17:32] a ideia das variáveis,
[17:32 - 17:33] né?
[17:34 - 17:35] Labels também,
[17:35 - 17:36] opcional.
[17:38 - 17:38] Para quem usa
[17:38 - 17:39] o WhatsApp Business,
[17:39 - 17:39] né?
[17:39 - 17:40] Você pode salvar a label.
[17:41 - 17:42] Se você usa esse recurso,
[17:42 - 17:42] beleza,
[17:43 - 17:43] vem aqui,
[17:43 - 17:44] dá um true,
[17:44 - 17:45] ele vai sincronizar.
[17:45 - 17:46] Também,
[17:46 - 17:46] pessoal,
[17:46 - 17:47] não é tanta informação,
[17:48 - 17:48] assim,
[17:48 - 17:49] não estou falando de milhares
[17:49 - 17:49] e milhares e milhares
[17:49 - 17:50] de registros,
[17:50 - 17:50] não,
[17:50 - 17:51] são poucos.
[17:51 - 17:51] Então,
[17:51 - 17:52] eu acho que isso aqui
[17:52 - 17:53] é opcional
[17:53 - 17:53] e não tem problema nenhum
[17:53 - 17:55] você deixar habilitado,
[17:55 - 17:56] tá?
[17:56 - 17:58] E esse histórico também,
[17:58 - 17:58] né, pessoal?
[17:58 - 17:59] Esse histórico também aqui,
[17:59 - 18:00] eu particularmente
[18:00 - 18:02] não vou deixar habilitado,
[18:02 - 18:03] tá?
[18:03 - 18:04] Também é opcional
[18:04 - 18:06] o histórico ali
[18:06 - 18:07] das mensagens,
[18:08 - 18:08] tá?
[18:08 - 18:08] De novo,
[18:09 - 18:10] eu vou usar o chat UTI,
[18:10 - 18:10] então,
[18:10 - 18:11] eu não preciso ter isso daqui,
[18:12 - 18:12] tá?
[18:12 - 18:12] Então,
[18:13 - 18:14] fica o seu...
[18:14 - 18:16] fica o seu...
[18:16 - 18:17] Como opcional para você,
[18:17 - 18:18] fica a cargo aí
[18:18 - 18:19] da sua necessidade.
[18:20 - 18:20] Então,
[18:20 - 18:21] recapitulando,
[18:21 - 18:21] pessoal,
[18:21 - 18:22] os obrigatórios aqui,
[18:22 - 18:22] ó,
[18:23 - 18:23] esse daqui,
[18:24 - 18:25] eu acho que é importante ter,
[18:25 - 18:25] tá?
[18:25 - 18:26] Os outros,
[18:26 - 18:28] você vai avaliar,
[18:28 - 18:29] você tem ali a comunidade
[18:29 - 18:30] para perguntar,
[18:30 - 18:31] você vai testando
[18:31 - 18:33] e é importante que você teste,
[18:33 - 18:33] pessoal,
[18:34 - 18:34] testa,
[18:34 - 18:35] testa e testa.
[18:36 - 18:36] E aquela regrinha,
[18:36 - 18:37] pessoal,
[18:37 - 18:38] quando a gente vai fazer curso,
[18:39 - 18:40] eu trabalhei alguns anos como
[18:40 - 18:41] na área de teste, né,
[18:42 - 18:43] de qualidade, né,
[18:43 - 18:43] de QA,
[18:43 - 18:44] de software,
[18:44 - 18:45] e a gente aprende uma coisa
[18:45 - 18:46] que é o seguinte,
[18:46 - 18:47] os primeiros,
[18:48 - 18:49] eles não têm que ser bonito,
[18:49 - 18:51] os primeiros têm que funcionar.
[18:51 - 18:52] É aquele servidor que você fala,
[18:52 - 18:53] nossa, cara,
[18:53 - 18:54] você não sabe o que eu fiz lá.
[18:55 - 18:56] Ainda bem que você fez,
[18:56 - 18:56] você aprendeu.
[18:57 - 18:58] Então,
[18:58 - 18:59] as primeiras instalações,
[18:59 - 19:00] você vai instalar
[19:00 - 19:01] e você vai observar,
[19:01 - 19:01] nossa, Luiz,
[19:01 - 19:02] eu instalei aqui para um cliente,
[19:02 - 19:03] cara,
[19:03 - 19:05] e não carregou tanto o banco.
[19:06 - 19:07] Pessoal,
[19:07 - 19:08] isso aí é você que vai dizer.
[19:08 - 19:10] Eu só mostro para você aqui
[19:10 - 19:10] as opções,
[19:11 - 19:12] mas você tem que ver
[19:12 - 19:13] de acordo com quem você atende,
[19:13 - 19:14] de acordo com o ritmo da sua empresa,
[19:14 - 19:17] de acordo com a sua realidade aí,
[19:17 - 19:18] o que você vai habilitar
[19:18 - 19:19] ou desabilitar aqui.
[19:20 - 19:21] Talvez você tenha
[19:21 - 19:22] tudinho que é habilitado
[19:22 - 19:23] e não atrapalhe nada.
[19:24 - 19:25] Talvez você remova alguma coisa
[19:25 - 19:27] e depois, de repente,
[19:27 - 19:27] nossa, cara,
[19:27 - 19:29] queria tanto teu histórico de mensagem
[19:29 - 19:31] porque eu poderia vir agora aqui
[19:31 - 19:32] e mostrar para o cliente
[19:32 - 19:33] que uma campanha que eu fiz para ele
[19:33 - 19:35] trouxe várias pessoas falando
[19:35 - 19:36] no WhatsApp,
[19:36 - 19:38] novas pessoas falando no WhatsApp.
[19:38 - 19:39] Como é que as pessoas
[19:39 - 19:40] descobriram o número dele?
[19:40 - 19:41] Não,
[19:41 - 19:42] são pessoas que vieram das campanhas.
[19:43 - 19:43] Então,
[19:44 - 19:44] de novo, pessoal,
[19:45 - 19:46] é você que vai ter que sentar
[19:46 - 19:46] com o cliente,
[19:47 - 19:48] fazer um briefing com ele,
[19:48 - 19:50] fazer um briefing legal com ele
[19:50 - 19:51] para poder vir aqui
[19:51 - 19:53] e fazer as configurações
[19:53 - 19:54] devidas da Evolution, tá?
[19:55 - 19:55] Então,
[19:55 - 19:56] isso aqui, pessoal,
[19:56 - 19:58] é relacionado ao banco de dados
[19:58 - 19:59] e o que a Evolution vai salvar
[19:59 - 20:01] nesse banco de dados.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui a gente chega num conjunto de variáveis que são também aí das mais importantes, tá?
E é a primeira grande mudança da Evolution. Agora, pessoal, na Evolution você vai ter um banco PostGree.
Então você que instalou aí o N8N, o Chatwoot, o Typebot, você foi lá e criou um banco no PostGree, você passou ali as informações do PostGree.
E aqui na Evolution é o mesmo processo, só que aqui na Evolution eu vou marcar essa variável DatabaseEnable como True, tem que estar essa variável aqui, tá gente?
Ela está aqui mais por padronização mesmo, porque ela não precisaria nem ter essa variável Enable como True, ele não roda sem isso daí.
O Provider, pessoal, é PostGree. E aqui eu tenho que fazer mais uma ressalva para vocês. A Evolution já é compatível com o MySQL.
Então quem tem já um MySQL rodando, pode perfeitamente conectar a Evolution nele, roda normal.
Mas eu recomendo para vocês o PostGree, porque a gente vai usar muito mais o PostGree com outros sistemas.
Então é um banco a menos para você poder gerenciar, tá?
Mas se você vier aqui para o MySQL e na string de conexão você usar a string de conexão do MySQL, roda normal, tá bom?
No nosso caso aqui é a string de conexão do PostGree, tá?
E aqui na string de conexão, pessoal, você vai ter PostGree SQL, que é o driver, aí eu vou ter o usuário, a senha, a arroba, o nome do PostGree, a porta e o nome do banco.
Pessoal, vamos desmembrar melhor isso daqui.
Lá no meu servidor, eu já vou ter um PostGree rodando.
Aqui no curso a gente instalou um PostGree para rodar o NHA e no chat hoje para rodar tudo.
Com certeza esse seu PostGree está rodando talvez num banco de dados à parte, por exemplo, tá?
Só que eu comentei com vocês, e aí vai ser uma escolha sua, que você pode rodar outro PostGree só para rodar a Evolution.
Então, pessoal, no fim das contas, qual vai ser a minha grande ideia para vocês?
Vamos ter um conjunto de ferramentas, um PostGree e um Regis para a Evolution, para o DeFi, tá?
E vamos ter outro para o NHN.
Por quê?
Porque o NHN, pessoal, ele é o que mais consome.
O banco do NHN é um banco grande.
Por mais que você configure, no curso ele tem, mostrando como é que você configura as variáveis de ambiente de limpeza dele,
ele tende a ser um banco expansivo.
Ele vai armazenar por um bom tempo um número X de informação.
Então, eu acho que é legal, por enquanto, pessoal, para vocês não complicarem muito esse setup de vocês também,
e para a gente não ficar aqui inventando moda,
se possível, deixa um PostGree e um Regis só para o seu NHN,
e um outro PostGree e um outro Regis para o restante das ferramentas.
Por quê?
Porque de início, pessoal, que a gente tem histórico, o NHN é mais problemático nesse sentido.
A gente não tem tanto histórico negativo com o Chatroot, com o Typebot.
Agora, pessoal, a Evolution e o DeFi é a mesma coisa.
A gente não tem tanto histórico dele assim.
A Evolution acabou de sair.
Então, nessa aula de início, vou sugerir para vocês separarem só o NHN.
Quem puder fazer isso, quem for criar um servidor novo,
o que vocês têm, pessoal, deixa rodando como está.
Não tem problema, não é assim que a gente lida com essas coisas, tá?
Mas, Luiz, eu vou criar um servidor novo amanhã.
Eu vou criar um servidor novo hoje à noite.
Beleza.
Então, roda lá um banquinho para o PostGree, um stack para o PostGree e um outro stack para o restante das aplicações.
De início, pessoal, separar só o NHN.
Vamos, com o tempo, aqui na comunidade, como comunidade,
vamos observar o DeFi e vamos observar a Evolution para ver até onde vai.
Por quê, pessoal?
Porque a Evolution, vocês vão ver aqui, eu posso salvar bastante coisa nela.
Então, dependendo de como é que for o seu WhatsApp, e aí é importante entender isso,
depende de como é que é o seu WhatsApp aí.
O meu WhatsApp, pessoal, eu estou nos grupos do Cláudio Air,
eu devo receber aqui umas 5, 6 mil mensagens por dia.
Só de grupo do Cláudio Air, porque é muito grupo.
O grupo da Promovor Web, os outros grupos que eu participo também,
e fora as pessoas que falam comigo ao longo do dia.
Com certeza, ali, umas 4, 5 mil mensagens por dia.
Não é um WhatsApp cheio, não.
Tem um WhatsApp muito pior que o meu.
Então, pessoal, como base, para a gente tomar como parâmetro,
vamos separar o NHN e vamos juntar os outros.
Mas vamos ficar de olho.
Sabe, criança, que meus filhos, eu faço assim, para eles assim,
estou de olho no 6, cara, não vou ficar falando, não,
não vou ficar atrás, mas estou de olho.
Vamos ficar de olho na Evolution e no DeFi,
porque são dois novos sistemas que entraram,
a gente vai acompanhar eles ao longo do tempo
para poder entender a mecânica deles.
Como é que o DeFi vai se comportar?
Como é que a Evolution vai se comportar?
Então, acho que é importante ter esse papo, pessoal,
até para a gente poder alinhar as expectativas aqui, tá?
Então, nesse caso, pessoal, eu tenho aqui um PostGri rodando,
esse PostGri meu não tem o NHN, tá?
Ele está só com, está vazio ali para poder rodar a Evolution.
Então, nesse meu PostGri, pessoal,
vocês vão ter que abrir aqui o seu stack.
Sempre bom você vir aqui, abre o seu stack do PostGri,
vem aqui e vê qual foi a senha que você colocou.
Ah, Luiz, a minha senha, no meu caso aqui, pessoal,
por ser uma coisa didática, é senha mesmo, tá?
Para que vocês venham aqui e olhem,
e para que vocês não lancem stack com as senhas que eu crio aqui,
porque senão vai estar todo mundo com senha igual aí, né?
Então, eu coloquei essa senha aqui,
porque como é um absurdo, vocês vão mudar.
Vai incomodar vocês, vocês vão mudar.
Se eu venho aqui e põe um hashzinho bonito,
ixi, o que vai ter de hashzinho bonito por aí não está escrito, né?
Então, a gente já fica esperto já em relação a isso daí.
Então, essa aqui é a minha senha.
Então, essa senha que eu vou colocar aqui, tá?
Por padrão, pessoal, o usuário PostGris,
é um usuário padrão do PostGris,
dois pontos, a senha.
Arroba o nome do PostGris.
O nome do PostGris, pessoal, é esse daqui, ó.
PostGris.
Então, se você criou mais de um PostGris,
o PostGris, que é o seu PostGris aí da Evolution,
você vai ter que pegar esse nome que você deu para o serviço
e colocar aqui, depois do arroba.
Tá bom?
Então, super simples, pessoal.
É só fazer com um pouquinho de atenção.
Olha, desde o dia que eu falei para vocês
que era bom a gente separar isso aí,
o que fizeram de confusão,
que isso daqui não está escrito.
E é um negócio simples.
O nome do serviço, o nome que...
Então, eu posso ter esse PostGris aqui,
ele pode se chamar PostGris Normal
e eu posso ter o PostGris NHN
Lá no NHN, eu aponto o meu NHN para o PostGris NHN.
Na minha Evolution, eu aponto para o meu PostGris Normal
ou para o meu PostGris Evolution.
O que você achar mais fácil, tá, gente?
Lembrando que não é obrigatório.
Não é obrigatório usar assim.
Você segue a regra se você quiser.
Eu digo para vocês, experiência,
que eu prefiro separar só o NHN por enquanto,
mas vamos ver com o tempo
como que a Evolution vai ficar, né?
Pode ser que a gente tenha que separá-la também, tá?
Mas de início, vamos dar um crédito para ela.
Sacanagem começar com a Evolution negativo, né?
Vamos dar um crédito para ela.
Vamos fazer ela quebrar.
A hora que ela quebrar, a gente fala assim,
putz, cara, quebrou mesmo.
Aí a gente vem e arruma.
Outro ponto, pessoal, é esse barra final aqui.
Nessa barra, você vai definir
qual que é o banco de dados
dentro desse servidor aqui, tá?
Então, você pode ter várias Evolutions
e cada uma no seu banco de dados.
Não precisa ser no mesmo servidor.
Não precisa ser servidor separado, pessoal.
Então, eu posso ter um servidor PostGris.
Eu posso ter um stack desse daqui, ó.
Aqui dentro, eu vou ter vários bancos de dados, né?
Para poder rodar as minhas Evolutions.
Caso você queira rodar várias Evolutions.
Só que o David, pessoal, ele não parou aí.
O David, ele foi muito legal com a gente.
Porque quando você parte para a ideia
do modelo SaaS,
você quer simplificar as coisas.
Então, olha que legal.
Eu posso ter um banco Evolutions.
Então, eu posso ter um servidor de PostGris
e um banco Evolutions lá dentro
desse servidor de PostGris.
E eu posso configurar várias instâncias da Evolution
usando esse mesmo banco.
Mas, Luiz, como é que ele vai saber
que essa instância é desse Evolution
e essa instância é daquela Evolution.
Porque ele criou, pessoal,
esse Database Connection Client Name aqui, ó.
Evolution V2.
Então, você pode vir aqui
e colocar, por exemplo,
servidor A,
servidor B,
servidor C
usando esse mesmo banco.
Então, eu vou ter um banco
no PostGris,
uma tabela só,
só uma lista de tabela
só no PostGris
e ali dentro,
logicamente,
separado as conexões.
Então, isso aqui eu achei
que foi um ponto importante.
Isso aqui eu acho
que é um ponto legal
de vocês observarem.
Luiz, é para todo mundo isso?
Não, pessoal.
99% das pessoas
não precisa mexer com isso.
Mas, eu expliquei isso
só para vocês verem
a que ponto chegou.
Até onde o Davidson mergulhou
para poder permitir
quem aqui faz um uso
muito mais avançado
da ferramenta,
como é que ele deixou
o negócio muito flexível mesmo
para que você possa trabalhar, tá?
Isso aqui, pessoal,
também é muito legal
para quem usa, por exemplo,
o Supabase.
Então, você pode ter
um servidor do Supabase
e conectar várias Evolutions
nesse mesmo servidor Supabase.
O que vai separar
uma Evolução da outra
nesse banco de dados único
é esse nome aqui, ó.
Então, você pode ter cliente A,
servidor A, servidor B,
servidor C.
Lá dentro das tabelas
do banco de dados
vão ter várias instâncias
separadas por esse nome aqui, tá?
Então,
vamos fazer um pix para o Deus, pessoal.
Lembrando que na Evolution
você tem a opção
de fazer sponsor
e poder fazer uma doação
para o projeto,
porque isso aqui, pessoal,
ó, tem que doar muito.
Muito, muito, muito, muito, muito.
Porque, olha,
é difícil chegar
num sistema, pessoal.
Eu trabalho com OpenSearch
tem mais de 12 anos.
12 anos
que eu trabalho com OpenSearch.
Eu nunca vi um sistema
chegar nesse nível
de configuração aqui.
E olha que a gente lida, pessoal,
com sistemas gigantes.
Empresas grandes.
NHN, empresa grande.
ChatUlt, empresa grande.
TypeBot é uma empresa
pequena, média.
DeFi, pequena, média.
Mas o DeFi vai ser grande.
Eles não chegam
nesse grau de configuração aqui.
Então, realmente, pessoal,
o David faz um trabalho
maravilhoso aqui.
A gente tem que,
como entusiasta também,
tem que tirar o chapéu
para ele, tá?
Pessoal,
e aqui, então,
aqui é relacionado
à configuração do banco.
Lembrando, pessoal,
que quem aqui viu
o NHN,
eu tinha que abrir
o posto de igreja
e criar o banco.
No ChatUlt,
eu tenho que abrir
o posto de igreja
e criar o banco.
O Davidson, não.
O Davidson vai verificar
se o banco existe.
Se o banco não existe,
automaticamente,
ele cria o banco
para a gente.
Então,
mais um ponto aí,
uma etapa a menos
que eu vou ter
para configurar aqui
a minha aplicação.
E aí, pessoal,
a gente cai
nessas variáveis aqui,
nesse grupinho
de variáveis aqui,
que é o seguinte,
pessoal.
Por padrão,
então,
presta bem atenção
em mim aqui,
por padrão,
eu coloquei
tudo como true ali,
considerando
que vocês vão
utilizar os recursos.
Ou seja,
vocês vão querer
que tenha ali
mensagem salva,
vocês vão querer ali
informações da instância,
vocês vão querer
salvar ali
os contatos
no banco da Evolution.
Por que, pessoal?
Porque no curso
eu vou usar o MetaBase
para poder vir aqui
e puxar a estatística,
tá?
Mas,
é um recurso opcional.
Recomendadíssimo
de utilizar,
mas ele é opcional.
Luiz,
eu não quero salvar,
cara.
Beleza, pessoal.
Direito sem de não salvar.
Então,
você vem aqui
em algumas variáveis
e coloca false,
tá?
E eu vou explicar
um por uma
qual que dá
e qual que não dá.
Pessoal,
save data instance.
Essa daqui
tem que ser true.
Vou até marcar aqui,
ó,
obrigatório.
Por que, pessoal?
Porque esse cara aqui,
é nesse cara
que você vai,
que a Evolution
vai salvar informações
da sua instância,
dos seus números
conectados.
Então,
não tem como
ficar sem ele.
Não tem como
ficar sem ele,
pessoal.
Data new message.
Esse daqui
já é opcional.
Mas,
é aquela história,
é um opcional
recomendado.
Então,
isso aqui é
obrigatório,
isso aqui é um
opcional recomendado.
Por que, pessoal?
Porque aqui,
já entra aquela questão
que eu falei para vocês
de tudo que for mandar
na Evolution,
qualquer mensagem
que você enviar
ou que você receber,
seja através de um bot,
seja através de um broadcast
que você faça,
um atendimento
no chat útil,
o que for,
vai ficar salvo
no banco de dados.
Então,
a tendência é o quê?
Ele se expandir.
Vocês viram naquela
primeira aula
que a gente fez.
A Evolution,
ela vai se expandindo.
Os sistemas,
naturalmente,
vão se expandindo.
Então,
se você salvar
isso daqui,
o seu banco,
ele só vai crescer.
A Evolution
não tem ainda,
mas,
pelo que eu sei,
será criado
um sistema de expurgo.
Aqui no curso,
eu vou fazer
com vocês
um expurgo
pelo NHN,
que vai ser
uma solução
para poder vir aqui
e limpar a sua base
de tempos em tempos.
Mas,
se você não fizer
um expurgo,
se você não apagar dados,
esse banco,
pessoal,
só vai aumentar.
Então,
essa variável aqui,
pensar,
você precisa
salvar as mensagens
que você recebe
da Evolution
no banco
da Evolution?
Pessoal,
a maioria não.
Então,
você poderia
muito bem
vir aqui
e pôr
como falso.
Outra opção
que você pode
querer pôr
como falso
aqui
é caso
você use
o chat
UTI.
Porque daí
você vai salvar
aqui
e vai salvar
de novo
no chat
UTI.
Vai duplicar
a mensagem.
Então,
se você
vai usar
o chat
UTI,
e aqui no curso
eu vou
recomendar
sempre
que vocês
usem
o chat
UTI,
então,
isso aqui
é falso
mesmo
na cabeça.
Falso
sempre.
Pessoal,
caso você
põe
a true
aqui,
caso você
realmente
queira
salvar
essas
mensagens,
também
recomendo
que você
deixe
habilitado
esse
message
update.
Porque
assim que a
mensagem
chegar,
assim que ela
for lida,
ele vai atualizar
o registro
para você
informando
isso daí.
tá?
Então,
é mais uma
informação
importante.
Se você
pôr
falso
aqui
e true
aqui,
não faz
sentido,
tá?
Então,
esse aqui
é opcional
e ele é
relacionado
com o
de cima
ali,
tá?
Então,
gravar
isso aí,
tá,
gente?
Pessoal,
contatos.
Esse daqui
eu já ponho
como recomendado.
Não é
obrigatório,
mas eu
acho bom
você ter
um histórico
de contatos,
até como
uma forma
de backup,
também,
ali no seu
banco de dados.
Por quê,
pessoal?
Porque é muito comum.
Eu vou contar
para vocês um caso
da Promovive aqui.
Todo mundo que entra
de aluno
na Promovive,
o Hotmart
me manda o
webhook,
vem lá o e-mail
da pessoa,
o nome da pessoa,
o telefone dela,
busca e preenche o telefone
e eu salvo na minha agenda.
Por quê?
Porque eu tenho
essa informação
no Hotmart,
mas eu também
tenho na minha agenda.
Agora,
quando eu falar
com as pessoas
pela Evolution,
eu também posso ter
esse backupzinho aqui,
ó.
Eu posso vir aqui
e fazer uma exportação
num final de semana,
eu posso enviar
para o cliente
uma vez por mês
um backup
de todas as pessoas
que interagiram com ele.
Eu posso vir aqui
e buscar estatísticas,
quantos novos contatos
apareceram.
Assim que uma pessoa
falar num grupo,
ela vai ser cadastrada
também aqui.
Então,
essa tabela,
pessoal,
ela não é uma tabela
que vai ficar gigantona,
não é que nem
o de mensagens,
que cada mensagem,
imagina,
no meu caso aqui,
quatro,
cinco mil mensagens
por dia
eu vou adicionar
naquela tabelinha ali.
Aqui não é assim,
eu devo ter aqui
uns mil contatos
no máximo.
Então,
não é uma informação
que vai atrapalhar,
tá?
Mas eu acho que seria legal
vocês salvarem aqui
os contatos,
tá?
Mas,
de novo,
fica a seu critério.
Luiz,
eu uso o chat UTI,
eu já salvo lá
no chat UTI os contatos.
Beleza,
pessoal.
Mas,
como é em teoria,
é pouquinha informação,
não tem problema
duplicar isso daqui,
tá?
É pouco mesmo,
são pequenos megabytes ali
que vai ocupar espaço
para vocês.
Pessoal,
aqui no chat,
esse daqui também
eu acho que ele é opcional,
tá?
Que é o seguinte,
chat é essa conversa
que você tem ativa
aqui com o contato.
Então,
ele armazena um status,
você está arquivado,
não está arquivado,
tudo,
a data da última mensagem.
Então,
de novo,
tá, pessoal?
Eu acho que aqui
já entra muito no inútil,
vamos dizer assim.
Claro que eu tenho certeza
que alguém aí
vai achar uma finalidade
para ele,
mas como eu vou usar
o chat UTI,
eu prefiro ver isso aí lá,
tá?
Então,
eu também não salvaria
aqui o meu chat,
tá?
Então,
fica a seu critério
se você salvar.
Eu vou salvar tudo aqui,
pessoal,
só para ficar certinho
na aula,
tá?
Mas,
vocês pegaram aqui
a ideia das variáveis,
né?
Labels também,
opcional.
Para quem usa
o WhatsApp Business,
né?
Você pode salvar a label.
Se você usa esse recurso,
beleza,
vem aqui,
dá um true,
ele vai sincronizar.
Também,
pessoal,
não é tanta informação,
assim,
não estou falando de milhares
e milhares e milhares
de registros,
não,
são poucos.
Então,
eu acho que isso aqui
é opcional
e não tem problema nenhum
você deixar habilitado,
tá?
E esse histórico também,
né, pessoal?
Esse histórico também aqui,
eu particularmente
não vou deixar habilitado,
tá?
Também é opcional
o histórico ali
das mensagens,
tá?
De novo,
eu vou usar o chat UTI,
então,
eu não preciso ter isso daqui,
tá?
Então,
fica o seu...
fica o seu...
Como opcional para você,
fica a cargo aí
da sua necessidade.
Então,
recapitulando,
pessoal,
os obrigatórios aqui,
ó,
esse daqui,
eu acho que é importante ter,
tá?
Os outros,
você vai avaliar,
você tem ali a comunidade
para perguntar,
você vai testando
e é importante que você teste,
pessoal,
testa,
testa e testa.
E aquela regrinha,
pessoal,
quando a gente vai fazer curso,
eu trabalhei alguns anos como
na área de teste, né,
de qualidade, né,
de QA,
de software,
e a gente aprende uma coisa
que é o seguinte,
os primeiros,
eles não têm que ser bonito,
os primeiros têm que funcionar.
É aquele servidor que você fala,
nossa, cara,
você não sabe o que eu fiz lá.
Ainda bem que você fez,
você aprendeu.
Então,
as primeiras instalações,
você vai instalar
e você vai observar,
nossa, Luiz,
eu instalei aqui para um cliente,
cara,
e não carregou tanto o banco.
Pessoal,
isso aí é você que vai dizer.
Eu só mostro para você aqui
as opções,
mas você tem que ver
de acordo com quem você atende,
de acordo com o ritmo da sua empresa,
de acordo com a sua realidade aí,
o que você vai habilitar
ou desabilitar aqui.
Talvez você tenha
tudinho que é habilitado
e não atrapalhe nada.
Talvez você remova alguma coisa
e depois, de repente,
nossa, cara,
queria tanto teu histórico de mensagem
porque eu poderia vir agora aqui
e mostrar para o cliente
que uma campanha que eu fiz para ele
trouxe várias pessoas falando
no WhatsApp,
novas pessoas falando no WhatsApp.
Como é que as pessoas
descobriram o número dele?
Não,
são pessoas que vieram das campanhas.
Então,
de novo, pessoal,
é você que vai ter que sentar
com o cliente,
fazer um briefing com ele,
fazer um briefing legal com ele
para poder vir aqui
e fazer as configurações
devidas da Evolution, tá?
Então,
isso aqui, pessoal,
é relacionado ao banco de dados
e o que a Evolution vai salvar
nesse banco de dados.
