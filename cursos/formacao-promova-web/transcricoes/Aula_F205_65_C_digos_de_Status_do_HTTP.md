---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F205"
message_id: 207
tamanho_mb: 146.34
atualizado: 2026-10-19
---

# #F205 65. Códigos de Status do HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `146.34 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] E aqui pessoal, antes de a gente entrar mesmo aqui nesse universo de API, é bom vocês entenderem um ponto aqui, essa comunicação que vocês vão fazer entre sistemas, então aqui o meu N8N vai se comunicar com o Maltic, vocês já viram também isso aí na aula de Webhook, vocês tem que informar para o sistema o que aconteceu ali,
[00:28 - 00:56] então por exemplo, eu vou criar um novo contato no Maltic, o Maltic vai me dar uma resposta, então você chama uma API, nessa chamada de API, ou você está criando algo, ou você está modificando algo, ou você está apagando algo, ou você está buscando algo, o famoso CRUD, você cria, você lê, você atualiza, você apaga, então grande parte do seu uso de API vai ser para fazer isso aí, tá bom?
[00:57 - 01:13] Então, existe um padrão, é um padrão mesmo, que é uma especificação do protocolo HTTP, que é o que utiliza a API, para informar na resposta da requisição, se ela foi feita com sucesso ou não, ou pelo menos informar o que aconteceu ali.
[01:13 - 01:30] Então, vamos supor, eu vou criar um item, ele vai me responder com um código, informando que ele criou esse item, se na hora que eu fizer a requisição, der um problema de autenticação, vamos supor, o meu usuário em CN está errado, ele vai ter um código lá que vai informar para mim, que o meu usuário em CN está errado.
[01:30 - 01:43] Ou então, na hora que eu montei ali os dados, eu fiz o envio desses dados lá para o sistema, e eu montei os dados errados, está errado ali o que eu passei para o sistema, tem um código que fala para mim que essa informação está errada.
[01:44 - 01:48] Eu fui buscar um contato, e não existe esse contato, tem um código que fala isso.
[01:49 - 02:01] Então, é importante, pessoal, para quem vai trabalhar com API, e se você está aqui na PromovWeb, e eu acredito que quem está na PromovWeb está nessa vibe, de querer aprender, de querer se profissionalizar mesmo, ir mais a fundo nisso daqui,
[02:01 - 02:14] eu acho que é muito importante que vocês decorem, não todos, tá gente, eu não sei todos, tá, mas pelo menos os mais comuns, e eu vou passar com vocês aqui todos esses códigos mais comuns, tá.
[02:14 - 02:21] Isso aqui vai ajudar bastante vocês a entender o que o sistema que você está acessando, o que ele está te informando que está acontecendo, tá.
[02:21 - 02:31] Então, aqui, pessoal, temos cinco grupos de código de erro, né, então você pode ver aqui, eu vou deixar, tá, esse link para vocês aqui, tá, esse aqui é o site da Mozilla, né,
[02:31 - 02:40] onde ele tem toda a especificação do HTTP aqui, então você vai ter o primeiro grupo, que é de informação, que é do código 100 até o 199.
[02:41 - 02:49] Então, pessoal, geralmente, nesse caso aqui, é quando você monta, por exemplo, um uptime, é quando você está se comunicando com o sistema,
[02:49 - 02:57] não para trabalhar, não para passar informação para ele, mas para verificar como é que ele está, entendeu, então, vamos dizer, dos cinco aqui, ó,
[02:57 - 03:02] os menos utilizados são esses dos 100 aos 199, tá bom.
[03:03 - 03:10] Então, aqui, se você for ver aqui esses códigos, né, ó, eu vou ter aqui o 100, o código 100, que significa continue, tá,
[03:11 - 03:20] eu vou ter um código 101, que é trocando protocolo, então, por exemplo, assim, ó, quem usa o WebSocket, o ChatUlt usa o WebSocket, o NTN usa o WebSocket,
[03:20 - 03:28] vários sistemas usam o WebSocket, quando você faz uma requisição HTTP e ele muda você para o WebSocket, ele te devolve um código 101,
[03:28 - 03:32] dizendo que ele mudou de protocolo, né, saiu do HTTP e foi para o WebSocket.
[03:33 - 03:39] Tem o 102 Processing, que é muito antigo, não se usa hoje, né, e tem esse 103 aqui, pessoal,
[03:39 - 03:44] que ele ainda não é um código oficial, mas ele é um Early Hittings.
[03:44 - 03:48] Para quem trabalha com Cloudflare, quem trabalha com Wordpress, principalmente,
[03:49 - 03:52] com certeza já ouviu falar no código 103 do Early Hittings,
[03:52 - 03:54] que é o seguinte, pessoal, quando você vai carregar uma página,
[03:55 - 03:58] nessa página tem uma série de cabeçalhos que você informa,
[03:58 - 04:03] informando quais são os itens mais importantes para que ele carregue primeiro esses itens importantes,
[04:04 - 04:07] e isso é feito hoje em dia através de um Early Hittings, tá,
[04:07 - 04:12] é um assunto de otimização de sites, né, não tem muito a ver com o nosso caso aqui de API,
[04:12 - 04:14] mas só de curiosidade para vocês, tá.
[04:15 - 04:19] Então, pessoal, nesse número 1 aqui, ó, vocês não vão ver tanto, tá bom,
[04:19 - 04:21] olha, são os menos comuns de todos.
[04:22 - 04:26] Aí entra na segunda classe aqui, ó, que são os códigos dos 200 ao 289.
[04:27 - 04:28] Aqui a coisa fica mais interessante.
[04:29 - 04:32] Pessoal, o código mais popular que vocês vão ver é o código 200.
[04:33 - 04:35] Ele significa ok, tá.
[04:36 - 04:38] Eu brigo muito aqui em casa, né, quem tem filho, né,
[04:38 - 04:40] às vezes o filho responde sim, não, a gente fala assim,
[04:40 - 04:42] vai, explica direito para mim.
[04:42 - 04:43] O mesmo acontece com ok.
[04:45 - 04:47] Ele fala beleza, mas ele não fala mais nada para você.
[04:48 - 04:50] Então, pessoal, quando eu for buscar um contato no Malte,
[04:50 - 04:53] quando você vai enviar uma mensagem na Evolution,
[04:53 - 04:56] enfim, grande parte das ações que vocês vão fazer,
[04:56 - 04:58] o sistema vai te responder 200.
[04:58 - 05:02] Se responder 200, pessoal, significa que o que a API tinha que fazer, ela fez,
[05:03 - 05:05] e ela te informou que deu certo.
[05:06 - 05:08] Então, quando eu for enviar uma mensagem,
[05:08 - 05:10] se for 200, significa que deu certo.
[05:10 - 05:12] Quando eu for criar um contato e for 200,
[05:12 - 05:13] significa que deu certo.
[05:13 - 05:16] Quando eu buscar um contato e ele existir lá,
[05:16 - 05:17] significa que deu certo.
[05:18 - 05:20] Então, esse código aí, ele serve para isso, tá, gente?
[05:21 - 05:23] Então, é um código mais genérico.
[05:23 - 05:26] Existem outros aqui, que vocês vão ver, tá?
[05:26 - 05:31] Mas, no geral, o código 200 significa que está tudo ok, tá bom?
[05:32 - 05:35] Pessoal, tem o 201, que aí é uma variaçãozinha,
[05:35 - 05:37] e aí depende de quem montou a API.
[05:37 - 05:39] Eu tinha um professor que falava assim,
[05:39 - 05:41] você sabe que a equipe é técnica
[05:41 - 05:44] quando eles não usam 200 para tudo, né?
[05:45 - 05:48] Então, vocês vão utilizar a API que vai sempre responder 200 para vocês,
[05:48 - 05:50] mas tem alguns caras que são mais perfeccionistas.
[05:51 - 05:53] Então, por exemplo, eu busquei um contato,
[05:54 - 05:55] ele me retornou um 200 ok.
[05:55 - 05:57] Então, ó, está aqui o contato.
[05:57 - 05:59] Eu fui criar um contato,
[05:59 - 06:01] ele poderia responder 200.
[06:01 - 06:03] Tá certo, tá?
[06:03 - 06:06] Mas eu tenho um código 201 específico
[06:06 - 06:07] que é para recurso criado.
[06:08 - 06:09] Olha lá, aqui ele até fala, né?
[06:09 - 06:11] É uma requisição com sucesso
[06:11 - 06:13] e o novo recurso foi criado.
[06:14 - 06:15] É tipicamente utilizado
[06:15 - 06:17] num post ou num put.
[06:17 - 06:19] Então, eu criei um contato
[06:19 - 06:20] e me responder 201
[06:20 - 06:22] significa que está certo.
[06:23 - 06:25] Mas é um código 201 um pouco mais criterioso.
[06:25 - 06:27] Tem bastante API que usa.
[06:27 - 06:29] Então, responder 200 ou 201
[06:29 - 06:31] é a mesma coisa praticamente, tá, gente?
[06:31 - 06:33] É que o 201 é um pouquinho mais específico
[06:33 - 06:35] e diz, olha, criei um item lá para você, tá bom?
[06:35 - 06:39] O Accepted, ele é um...
[06:39 - 06:41] Dificilmente você vai utilizar ele, tá?
[06:42 - 06:45] É mais quando você vai fazer informações ali em lote, tá?
[06:45 - 06:47] Então, eu acho que no uso do NITI
[06:47 - 06:49] a gente nem tem essa opção de utilizar o Accepted ali, tá?
[06:49 - 06:51] Mas também é um código de sucesso.
[06:52 - 06:54] Todos os códigos da categoria 200
[06:54 - 06:56] são códigos de sucesso, tá bom?
[06:56 - 06:58] Aqui, pessoal, eu vou ter o 204
[06:58 - 07:00] que é o No Content.
[07:01 - 07:03] Então, ó, não existe nenhum conteúdo
[07:03 - 07:05] para poder responder.
[07:05 - 07:07] Tá, então, às vezes, pessoal,
[07:07 - 07:08] vocês vão utilizar alguma API
[07:08 - 07:09] que por questão de segurança,
[07:10 - 07:10] por questão de LGTB,
[07:11 - 07:14] você envia uma mensagem para ela,
[07:14 - 07:16] ela te responde um 204
[07:16 - 07:17] e não te dá nenhuma resposta.
[07:17 - 07:19] Porque às vezes não tem o que responder ali.
[07:19 - 07:20] Às vezes você chama uma API
[07:20 - 07:21] para pegar a resposta,
[07:22 - 07:23] às vezes você só chama ela
[07:23 - 07:24] para poder enviar dados, tá?
[07:25 - 07:27] Geralmente, quando você vai usar uma API
[07:27 - 07:28] que vai te dar dados,
[07:28 - 07:29] ela te dá um 204,
[07:30 - 07:31] significa que deu tudo certo,
[07:31 - 07:33] mas ela não tem que responder para você nada.
[07:34 - 07:34] Tá, então,
[07:35 - 07:37] esses daqui são os mais comuns
[07:37 - 07:39] da série 200, tá?
[07:39 - 07:41] Então, o 200 e o 201,
[07:41 - 07:44] de longe, são os mais comuns, tá?
[07:44 - 07:46] O 201 é mais específico,
[07:46 - 07:46] ele é um 200,
[07:46 - 07:48] mas ele informa que
[07:48 - 07:49] foi um registro criado,
[07:50 - 07:50] tá?
[07:50 - 07:53] E o 204 tem API que usa hoje em dia também
[07:53 - 07:54] por causa do LGTB,
[07:54 - 07:55] essas coisas aí de dados, né?
[07:55 - 07:57] Então, você envia e ele faz...
[07:57 - 07:58] significa que deu certo,
[07:59 - 08:00] mas ele não te respondeu nada
[08:00 - 08:01] para não gerar nenhum tipo de log ali,
[08:02 - 08:02] tá bom?
[08:03 - 08:04] O terceiro item, pessoal,
[08:04 - 08:06] são os códigos de redirecionamento,
[08:07 - 08:08] do 300 ao 399.
[08:09 - 08:10] Vale lembrar, pessoal,
[08:10 - 08:12] que não são 99 códigos em cada um, tá?
[08:12 - 08:13] É só uma faixa,
[08:13 - 08:14] que às vezes tem pouquinho,
[08:14 - 08:15] tá bom?
[08:15 - 08:16] Então, aqui no 300, pessoal,
[08:16 - 08:19] o que a gente vai ter aqui
[08:19 - 08:21] nele, tá?
[08:21 - 08:23] Então, olha que legal que é isso daqui,
[08:23 - 08:23] pessoal.
[08:24 - 08:26] O 301 também é muito,
[08:26 - 08:27] muito, muito popular.
[08:28 - 08:29] Ele significa que
[08:29 - 08:31] o endereço foi modificado
[08:31 - 08:32] permanentemente.
[08:33 - 08:34] Quem que trabalhou com site,
[08:34 - 08:35] trabalhou com webdesign,
[08:35 - 08:36] trabalhou com WordPress,
[08:36 - 08:37] quando você migra de domínio,
[08:37 - 08:38] quando você muda
[08:38 - 08:39] as URLs de uma página,
[08:40 - 08:42] você cria lá um redirect
[08:42 - 08:45] do tipo 301, né?
[08:45 - 08:46] Informando, olha,
[08:46 - 08:47] você tem aqui o endereço
[08:47 - 08:48] antigo da página,
[08:49 - 08:50] aí você encaminha, né,
[08:50 - 08:51] para uma outra página,
[08:51 - 08:52] esse daqui com o endereço novo.
[08:53 - 08:54] Você não perde arrancamento
[08:54 - 08:54] do Google.
[08:55 - 08:55] Então, é muito comum.
[08:56 - 08:57] E tem o 302.
[08:57 - 08:58] O 302, pessoal,
[08:59 - 09:00] também é muito comum,
[09:00 - 09:01] porque ele informa,
[09:02 - 09:02] ele é um redirect,
[09:03 - 09:04] mas ele é temporário.
[09:04 - 09:05] Então, ele fala para o Google
[09:05 - 09:06] o contrário.
[09:06 - 09:06] Olha, Google,
[09:06 - 09:07] eu estou encaminhando aqui
[09:07 - 09:08] para o endereço novo,
[09:08 - 09:09] mas você desconsidera, tá?
[09:09 - 09:10] Você pode manter
[09:10 - 09:11] esse endereço antigo aqui
[09:11 - 09:12] porque alguma manutenção
[09:12 - 09:12] do site,
[09:13 - 09:13] alguém fez alguma coisa
[09:13 - 09:14] errada aqui,
[09:14 - 09:17] mas não é um 301 ali
[09:17 - 09:18] que moveu permanentemente
[09:18 - 09:19] e definitivamente
[09:19 - 09:20] para um outro endereço.
[09:20 - 09:22] Eu estou te encaminhando
[09:22 - 09:22] para lá,
[09:22 - 09:23] mas considera esse endereço
[09:23 - 09:24] atual aqui ainda, tá bom?
[09:25 - 09:26] E, por fim,
[09:26 - 09:26] tem isso daqui, né, pessoal,
[09:27 - 09:28] que é o 304,
[09:29 - 09:29] que é quando a gente
[09:29 - 09:30] utiliza cache.
[09:30 - 09:33] Então, vocês vão utilizar o 304
[09:33 - 09:34] no mundo da API,
[09:35 - 09:36] praticamente não usa o 304,
[09:36 - 09:38] mas significa que você fez
[09:38 - 09:38] uma requisição
[09:38 - 09:39] e ele te dá uma resposta.
[09:40 - 09:41] Você fez a mesma requisição,
[09:41 - 09:42] essa resposta,
[09:42 - 09:43] ela veio de um cache.
[09:43 - 09:44] Ela não foi de novo
[09:44 - 09:45] processada, tá bom?
[09:46 - 09:47] Então, no mundo da API,
[09:47 - 09:47] é difícil a gente ver
[09:47 - 09:49] uma API que usa o 304,
[09:49 - 09:51] mas o 301,
[09:51 - 09:52] 302 também é mais
[09:52 - 09:54] para o mundo de site, tá?
[09:55 - 09:56] Aqui no 400, pessoal,
[09:56 - 09:57] já fica legal,
[09:57 - 09:59] porque ele separou
[09:59 - 10:00] o 400 do 500.
[10:00 - 10:01] 400 e 500, pessoal,
[10:01 - 10:01] são erros.
[10:02 - 10:03] Só que o 400
[10:03 - 10:04] é erro com a gente aqui.
[10:05 - 10:06] 500 é erro
[10:06 - 10:07] com o sistema lá,
[10:07 - 10:07] tá bom?
[10:08 - 10:08] Então,
[10:09 - 10:09] por exemplo,
[10:09 - 10:10] eu vou ter aqui
[10:10 - 10:11] o 400 bad request.
[10:12 - 10:12] Todo mundo
[10:12 - 10:13] que vai trabalhar
[10:13 - 10:14] com API
[10:14 - 10:15] vai se deparar
[10:15 - 10:16] com esse 400 bad request
[10:16 - 10:17] no comecinho, tá?
[10:18 - 10:19] Significa que a informação
[10:19 - 10:20] que você está enviando
[10:20 - 10:21] está fora de padrão,
[10:22 - 10:23] não é o que ele estava
[10:23 - 10:24] esperando receber lá.
[10:24 - 10:24] Então, ele falou assim,
[10:24 - 10:26] ó, não sei o que você
[10:26 - 10:27] mandou para mim.
[10:27 - 10:28] Então, ele dá um bad request
[10:28 - 10:29] de 400, tá bom?
[10:29 - 10:30] 400 e 1,
[10:30 - 10:31] não autorizado.
[10:32 - 10:33] Esse também é legal.
[10:33 - 10:34] O não autorizado, pessoal,
[10:35 - 10:38] é quando ele não foi autenticado.
[10:39 - 10:40] Então, você chamou uma API
[10:40 - 10:41] que precisa de uma autenticação,
[10:42 - 10:44] mas você não fez a autenticação, tá?
[10:44 - 10:47] Ou a autenticação está errada, tá bom?
[10:47 - 10:48] Então, é importante
[10:48 - 10:49] entender isso daí.
[10:50 - 10:51] Então, entenda, pessoal,
[10:51 - 10:52] que o 401,
[10:53 - 10:56] eu nem cheguei a logar, tá bom?
[10:56 - 10:57] Ele falou assim, ó,
[10:57 - 10:58] está errado a sua credencial,
[10:58 - 11:00] você não vai nem entrar, tá bom?
[11:00 - 11:01] Eu tenho aqui, pessoal,
[11:01 - 11:02] o 403,
[11:02 - 11:03] que é o forbidden.
[11:04 - 11:05] Esse daqui, pessoal,
[11:05 - 11:06] ele já é diferente
[11:06 - 11:07] do 401.
[11:07 - 11:08] O 401,
[11:09 - 11:10] ele fala assim, ó,
[11:10 - 11:11] a sua credencial está errada,
[11:12 - 11:13] acesso bloqueado.
[11:13 - 11:14] O 403,
[11:14 - 11:16] a credencial está certa,
[11:16 - 11:17] mas eu não tenho permissão
[11:17 - 11:18] para fazer aquilo.
[11:19 - 11:20] Então, você tem autenticação
[11:20 - 11:22] e autorização, tá bom?
[11:23 - 11:23] Autenticação, pessoal,
[11:24 - 11:26] é você poder entrar no lugar, tá?
[11:27 - 11:28] Então, no meu caso,
[11:28 - 11:29] eu moro num prédio.
[11:29 - 11:30] A minha autenticação
[11:30 - 11:32] é eu ter a chave da porta
[11:32 - 11:33] do prédio lá embaixo.
[11:33 - 11:33] Então,
[11:34 - 11:35] eu entrei no prédio,
[11:35 - 11:36] eu autentiquei,
[11:36 - 11:38] ele permitiu que eu entrasse no prédio.
[11:38 - 11:38] Agora,
[11:38 - 11:40] a autorização que eu tenho
[11:40 - 11:40] para entrar
[11:40 - 11:41] é só na minha casa.
[11:42 - 11:43] É só aqui no meu apartamento,
[11:43 - 11:43] entendeu?
[11:44 - 11:44] Então,
[11:44 - 11:45] a autenticação
[11:45 - 11:47] é o seu usuário e senha,
[11:47 - 11:48] é o seu token,
[11:48 - 11:49] a autorização
[11:49 - 11:51] é o que você pode fazer
[11:51 - 11:52] com esse usuário e senha
[11:52 - 11:53] e com esse token,
[11:53 - 11:54] tá bom?
[11:54 - 11:54] Então,
[11:54 - 11:55] deu 401,
[11:56 - 11:57] usuário e senha errado.
[11:57 - 11:58] Deu 403,
[11:58 - 11:59] usuário e senha estava certo.
[11:59 - 12:00] Aqui,
[12:00 - 12:01] por algum motivo,
[12:01 - 12:01] você não tem permissão
[12:01 - 12:02] para executar
[12:02 - 12:03] alguma tarefa lá.
[12:04 - 12:05] Tem também,
[12:05 - 12:05] pessoal,
[12:05 - 12:06] o 404,
[12:06 - 12:07] que é muito comum,
[12:07 - 12:08] tá?
[12:08 - 12:10] 404 significa
[12:10 - 12:11] que um recurso
[12:11 - 12:12] não existe.
[12:12 - 12:13] Então,
[12:13 - 12:13] na web,
[12:13 - 12:14] é uma página
[12:14 - 12:14] que não existe.
[12:15 - 12:15] Na API,
[12:15 - 12:16] é um recurso
[12:16 - 12:17] que você foi buscar
[12:17 - 12:18] que não existe.
[12:18 - 12:18] Então,
[12:18 - 12:19] por exemplo,
[12:19 - 12:19] no Malt,
[12:19 - 12:20] que a gente vai ver aqui
[12:20 - 12:21] que os contatos
[12:21 - 12:21] são numerados.
[12:22 - 12:22] Então,
[12:22 - 12:23] eu vou informar
[12:23 - 12:24] um número que não existe,
[12:24 - 12:25] um ID que não existe.
[12:25 - 12:25] Eu fui buscar
[12:25 - 12:26] um contato que não existe.
[12:27 - 12:27] Ele vai me responder
[12:27 - 12:30] com o código 404,
[12:30 - 12:30] tá bom?
[12:30 - 12:31] Então,
[12:31 - 12:32] é importante também
[12:32 - 12:33] vocês terem isso aqui em mente,
[12:33 - 12:33] tá?
[12:34 - 12:35] Tem um outro também aqui,
[12:35 - 12:35] pessoal,
[12:35 - 12:36] que é o timeout,
[12:36 - 12:38] que é o 408,
[12:38 - 12:38] tá?
[12:38 - 12:39] Então,
[12:39 - 12:40] o timeout significa
[12:40 - 12:41] que o servidor demorou
[12:41 - 12:42] muito para responder
[12:42 - 12:43] para mim.
[12:43 - 12:44] Então,
[12:44 - 12:45] é um erro no sistema
[12:45 - 12:46] ou então é um erro
[12:46 - 12:47] do lado de cá.
[12:47 - 12:48] Ou seja,
[12:48 - 12:49] demorou muito
[12:49 - 12:50] para poder
[12:50 - 12:51] responder.
[12:52 - 12:53] O 410,
[12:53 - 12:53] pessoal,
[12:53 - 12:54] ele também não é tão
[12:54 - 12:55] utilizado em API,
[12:56 - 12:56] tá?
[12:56 - 12:56] Mas,
[12:56 - 12:58] ele tem uma diferença
[12:58 - 12:59] do 404.
[12:59 - 13:00] O 404,
[13:00 - 13:00] ele fala assim,
[13:00 - 13:01] ó,
[13:01 - 13:01] não existe,
[13:02 - 13:02] nunca existiu.
[13:03 - 13:04] O 410,
[13:04 - 13:04] fala assim,
[13:04 - 13:05] ó,
[13:05 - 13:06] já existiu um dia,
[13:06 - 13:08] mas não existe mais.
[13:08 - 13:09] Tá bom?
[13:09 - 13:09] Então,
[13:09 - 13:10] algumas APIs,
[13:10 - 13:11] quando você,
[13:11 - 13:11] por exemplo,
[13:12 - 13:12] tem API,
[13:12 - 13:12] pessoal,
[13:13 - 13:14] que mantém informação
[13:14 - 13:15] temporária para você
[13:15 - 13:15] por um dia.
[13:16 - 13:17] Tem algum sistema
[13:17 - 13:17] de validação de e-mail
[13:17 - 13:19] que você vai lá
[13:19 - 13:20] e valida o e-mail.
[13:20 - 13:22] Para economizar o seu crédito,
[13:22 - 13:22] ela permite que,
[13:23 - 13:24] por 24 horas,
[13:24 - 13:24] se você refizer
[13:24 - 13:25] aquela validação
[13:25 - 13:26] com aquele mesmo e-mail,
[13:27 - 13:28] ela te retorna lá um cash.
[13:29 - 13:29] Só que daí,
[13:29 - 13:30] ela vai te retornar um cash.
[13:30 - 13:31] assim que acabou
[13:31 - 13:33] essas 24 horas,
[13:33 - 13:35] ela vai apagar
[13:35 - 13:36] do cash dela,
[13:36 - 13:37] mas ela não me responde
[13:37 - 13:38] um 404.
[13:38 - 13:39] Ela me responde
[13:39 - 13:39] um 410.
[13:40 - 13:40] Ela fala assim,
[13:40 - 13:41] ó,
[13:41 - 13:41] existia,
[13:41 - 13:42] mas não existe mais.
[13:42 - 13:43] Então,
[13:43 - 13:45] os dois não existem,
[13:45 - 13:46] mas um nunca existiu,
[13:46 - 13:47] o outro existiu,
[13:47 - 13:48] mas não existe mais.
[13:48 - 13:49] Também no mundo
[13:49 - 13:50] do WordPress,
[13:50 - 13:51] no mundo de website,
[13:52 - 13:52] quando você quer
[13:52 - 13:53] informar para o Google
[13:53 - 13:54] que você quer que ele
[13:54 - 13:55] desconsidere uma URL
[13:55 - 13:56] que já existe,
[13:56 - 13:57] olha Google,
[13:57 - 13:58] essa página aqui,
[13:58 - 13:59] porque ele vai reclamar
[13:59 - 13:59] para você que ele
[13:59 - 14:00] foi indexar uma página
[14:00 - 14:01] e essa página não existe.
[14:01 - 14:02] Quando você responde
[14:02 - 14:03] o 410,
[14:03 - 14:05] ele considera
[14:05 - 14:05] que aquela página
[14:05 - 14:06] vai ser removida
[14:06 - 14:06] do índice,
[14:07 - 14:08] porque ela não existe
[14:08 - 14:08] mais mesmo.
[14:09 - 14:10] Ela já existiu,
[14:10 - 14:11] mas ela não existe mais,
[14:11 - 14:11] tá bom?
[14:12 - 14:13] Aqui, pessoal,
[14:13 - 14:14] tem um outro ainda.
[14:15 - 14:16] Deixa eu ver aqui
[14:16 - 14:16] para vocês.
[14:17 - 14:18] Deixa eu só achar ele aqui.
[14:20 - 14:21] Acho que é o 429.
[14:22 - 14:22] Aqui, ó,
[14:22 - 14:24] você vai ter o 429 aqui,
[14:25 - 14:26] too many requests,
[14:26 - 14:27] tá?
[14:28 - 14:29] Esse erro 429
[14:29 - 14:30] é o famoso
[14:30 - 14:31] rate limit
[14:31 - 14:32] que eu sempre comento
[14:32 - 14:32] com vocês.
[14:33 - 14:33] Então,
[14:34 - 14:34] muitos sistemas,
[14:34 - 14:35] eles informam.
[14:36 - 14:36] Quando você lida
[14:36 - 14:37] com o sistema open source,
[14:37 - 14:38] você acaba não tendo
[14:38 - 14:38] esse problema,
[14:38 - 14:40] mas tem alguns sistemas
[14:40 - 14:41] que te dão crédito.
[14:41 - 14:41] Vamos supor,
[14:41 - 14:42] o Hotmart,
[14:42 - 14:43] eu posso fazer 100 requisições
[14:43 - 14:44] em um intervalo
[14:44 - 14:45] de um minuto.
[14:46 - 14:46] Então,
[14:47 - 14:49] se eu fizer 101 requisições,
[14:50 - 14:51] essa uma requisição a mais,
[14:51 - 14:52] ele vai me retornar
[14:52 - 14:53] um 429.
[14:53 - 14:54] Significa que eu fiz
[14:54 - 14:55] mais requisições
[14:55 - 14:56] num período
[14:56 - 14:57] que ele aceita.
[14:57 - 14:57] tá?
[14:57 - 14:58] Então,
[14:58 - 14:58] é um código
[14:58 - 14:59] para ser verificado,
[14:59 - 15:00] tá?
[15:00 - 15:02] Nas suas APIs aí.
[15:02 - 15:03] Fica bem atento
[15:03 - 15:03] porque às vezes dá erro
[15:03 - 15:05] e as pessoas não se atentam
[15:05 - 15:06] a olhar o código do erro.
[15:07 - 15:08] Eu vou mostrar aqui no curso
[15:08 - 15:09] como é que vocês fazem isso.
[15:09 - 15:10] Mas é importante entender,
[15:10 - 15:11] pessoal,
[15:11 - 15:12] porque vira e mexe,
[15:12 - 15:14] vocês vão esbarrar,
[15:14 - 15:14] ainda mais o NETN
[15:14 - 15:16] que vocês vão na HATN
[15:16 - 15:16] que vocês vão na HATN
[15:16 - 15:18] em provedores mais em conta,
[15:18 - 15:20] vocês pegam máquinas bem poderosas
[15:20 - 15:21] que vai rodar aquilo ali
[15:21 - 15:22] muito rápido.
[15:23 - 15:23] Então,
[15:23 - 15:24] rapidamente,
[15:24 - 15:25] vocês vão ultrapassar
[15:25 - 15:26] em algum limite
[15:26 - 15:26] de alguma API.
[15:27 - 15:27] Então,
[15:27 - 15:28] é importante entender
[15:28 - 15:29] o que foi o erro.
[15:30 - 15:31] É um VR429?
[15:31 - 15:33] É só pisar um pouco no freio ali
[15:33 - 15:35] na hora de fazer a requisição,
[15:35 - 15:35] tá?
[15:36 - 15:36] Então,
[15:36 - 15:37] é importante
[15:37 - 15:39] entender isso daqui.
[15:39 - 15:40] E por último aqui,
[15:40 - 15:40] pessoal,
[15:40 - 15:41] o que tem aqui,
[15:41 - 15:43] deixa eu só mostrar para vocês.
[15:44 - 15:45] Cadê aqui?
[15:46 - 15:47] Deixa eu achar ali.
[15:47 - 15:48] Aqui,
[15:48 - 15:48] ó.
[15:49 - 15:50] Payload to large,
[15:50 - 15:51] que é o 413.
[15:52 - 15:53] Isso aqui,
[15:53 - 15:53] pessoal,
[15:53 - 15:54] é importante entender também
[15:54 - 15:55] que tem alguns sistemas
[15:55 - 15:58] que você pode enviar informação,
[15:58 - 16:00] mas você não pode enviar informação
[16:00 - 16:01] acima de uma quantidade.
[16:02 - 16:03] Ou de megabytes,
[16:04 - 16:05] ou de caracteres,
[16:05 - 16:06] Então,
[16:06 - 16:06] vamos supor,
[16:06 - 16:07] no WhatsApp,
[16:07 - 16:08] eu não posso enviar vídeos
[16:08 - 16:10] com mais de 16 mega.
[16:10 - 16:10] Então,
[16:10 - 16:11] na API oficial,
[16:11 - 16:12] se você for enviar um vídeo
[16:12 - 16:13] com mais de 16 mega,
[16:14 - 16:15] ele te retorna o 413.
[16:16 - 16:16] Fala assim,
[16:16 - 16:17] a informação que você está enviando
[16:17 - 16:18] é muito grande,
[16:18 - 16:19] eu não vou poder acessar,
[16:20 - 16:21] aceitar essa informação,
[16:21 - 16:22] tá bom?
[16:22 - 16:23] E por fim,
[16:23 - 16:23] pessoal,
[16:23 - 16:25] temos a série 500 aqui,
[16:25 - 16:26] o código 500,
[16:26 - 16:28] do 500 ao 599,
[16:29 - 16:30] que são erros do lado do servidor,
[16:31 - 16:32] não são erros do meu lado
[16:32 - 16:33] aqui do NITN
[16:33 - 16:34] de acessar a informação.
[16:34 - 16:35] É erro lá com o sistema,
[16:35 - 16:35] tá?
[16:36 - 16:36] Então,
[16:36 - 16:37] você vai ter o clássico
[16:37 - 16:39] 500 internal server erro,
[16:39 - 16:41] que é um erro genérico,
[16:41 - 16:41] tá?
[16:42 - 16:43] Significa que,
[16:43 - 16:44] por algum motivo,
[16:44 - 16:45] algo deu errado lá no servidor.
[16:45 - 16:46] Talvez ele reiniciou,
[16:46 - 16:47] travou,
[16:47 - 16:47] faltou memória,
[16:48 - 16:48] faltou CPU,
[16:49 - 16:49] ele caiu.
[16:49 - 16:50] Então,
[16:50 - 16:51] quando você for acessar um sistema,
[16:51 - 16:52] ele te retorna um erro 500,
[16:53 - 16:53] em algum problema,
[16:54 - 16:55] a equipe técnica dos caras
[16:55 - 16:56] vão ter que observar lá,
[16:56 - 16:57] tá bom?
[16:57 - 16:58] Temos o 502,
[16:58 - 16:59] que é o Bad Gateway,
[17:00 - 17:00] tá?
[17:00 - 17:02] Vocês vão ver muito o 502 no Traffic,
[17:03 - 17:04] quando vocês começarem um serviço,
[17:04 - 17:05] instalarem um serviço,
[17:06 - 17:07] ele tentou acessar o serviço,
[17:08 - 17:09] mas o serviço está iniciando ainda.
[17:09 - 17:10] O chat útil é um exemplo,
[17:11 - 17:12] ele demora um pouquinho para iniciar, né?
[17:12 - 17:14] Então, às vezes você vai acessar o chat útil,
[17:14 - 17:17] ele dá um 502 Bad Gateway lá,
[17:17 - 17:18] porque ele ainda está iniciando, tá?
[17:20 - 17:21] Você vai ter o 504,
[17:21 - 17:23] que é o Gateway Time Out,
[17:24 - 17:24] tá?
[17:24 - 17:25] Então, esse Time Out,
[17:25 - 17:27] que ele não é do lado do sistema aqui,
[17:27 - 17:28] ele é do lado do servidor.
[17:28 - 17:29] Então, você foi buscar,
[17:30 - 17:30] por exemplo,
[17:30 - 17:31] um contato,
[17:31 - 17:33] o seu sistema está sobrecarregado,
[17:33 - 17:35] ele demorou um tempo para poder responder.
[17:35 - 17:36] Aqui no Neytren,
[17:36 - 17:38] eu posso definir esse tempo aí, tá?
[17:39 - 17:40] Então, você fala, né?
[17:40 - 17:42] Então, existe essa diferença aí, tá bom?
[17:42 - 17:43] Aqui também, pessoal,
[17:43 - 17:44] tem a...
[17:44 - 17:46] Deixa eu ver aqui, ó.
[17:51 - 17:52] Deixa eu pegar aqui.
[17:52 - 17:53] Ainda em cima do Time Out, pessoal.
[17:54 - 17:55] O do Time Out,
[17:56 - 17:57] é importante entender que
[17:57 - 17:59] ele acontece depois de um tempo.
[18:00 - 18:01] Então, já aconteceu várias vezes
[18:01 - 18:02] que eu for buscar um pedido do Hotmart
[18:02 - 18:04] e dar Time Out.
[18:04 - 18:05] Por algum motivo,
[18:05 - 18:06] lá do lado do Hotmart,
[18:07 - 18:09] ele não foi capaz de me responder a tempo, tá?
[18:09 - 18:10] Então, eu posso vir aqui
[18:10 - 18:11] e aumentar esse tempo
[18:11 - 18:12] para esperar um pouquinho mais, tá bom?
[18:12 - 18:14] E aqui, pessoal,
[18:14 - 18:15] eu tenho o 503,
[18:15 - 18:19] que é o serviço indisponível, tá?
[18:19 - 18:21] Que também tem um pouco a ver aqui
[18:21 - 18:21] com esse 502.
[18:22 - 18:24] O sistema, ele está...
[18:24 - 18:25] está de pé,
[18:25 - 18:26] mas ele não está travado,
[18:26 - 18:28] ele não está recebendo requisição.
[18:28 - 18:31] Geralmente, você vai receber esse 503 aqui, pessoal.
[18:32 - 18:33] Ele é o grande indicador
[18:33 - 18:34] que você precisa escalar
[18:34 - 18:36] os seus webhooks do NETN, por exemplo.
[18:37 - 18:37] Então, imagina um sistema
[18:37 - 18:39] que te envia milhares e milhares
[18:39 - 18:41] de requisições para o seu NETN.
[18:41 - 18:43] A hora que o seu NETNN não estiver mais
[18:43 - 18:45] aguentando receber o webhook,
[18:45 - 18:47] ele vai responder um 503.
[18:47 - 18:48] Ele vai falar assim,
[18:48 - 18:49] ó, eu estou online,
[18:49 - 18:50] eu estou de pé,
[18:50 - 18:52] mas eu já ultrapassei
[18:52 - 18:53] a minha capacidade
[18:53 - 18:54] de processamento, tá?
[18:54 - 18:55] Então, esses erros
[18:55 - 18:56] também são importantes, tá?
[18:56 - 18:57] Então, é importante, pessoal,
[18:57 - 18:58] eu vou deixar esse link
[18:58 - 18:59] para vocês aqui, tá?
[18:59 - 19:00] É muito importante
[19:00 - 19:01] vocês verificarem
[19:01 - 19:02] esses status,
[19:02 - 19:04] verificarem esses códigos,
[19:04 - 19:05] porque vão fazer parte
[19:05 - 19:05] do seu dia a dia aí
[19:05 - 19:07] para vocês entenderem
[19:07 - 19:08] o que os sistemas,
[19:08 - 19:08] o que as APIs
[19:08 - 19:09] que vocês estão consumindo,
[19:10 - 19:11] elas estão respondendo
[19:11 - 19:11] para vocês.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, antes de a gente entrar mesmo aqui nesse universo de API, é bom vocês entenderem um ponto aqui, essa comunicação que vocês vão fazer entre sistemas, então aqui o meu N8N vai se comunicar com o Maltic, vocês já viram também isso aí na aula de Webhook, vocês tem que informar para o sistema o que aconteceu ali,
então por exemplo, eu vou criar um novo contato no Maltic, o Maltic vai me dar uma resposta, então você chama uma API, nessa chamada de API, ou você está criando algo, ou você está modificando algo, ou você está apagando algo, ou você está buscando algo, o famoso CRUD, você cria, você lê, você atualiza, você apaga, então grande parte do seu uso de API vai ser para fazer isso aí, tá bom?
Então, existe um padrão, é um padrão mesmo, que é uma especificação do protocolo HTTP, que é o que utiliza a API, para informar na resposta da requisição, se ela foi feita com sucesso ou não, ou pelo menos informar o que aconteceu ali.
Então, vamos supor, eu vou criar um item, ele vai me responder com um código, informando que ele criou esse item, se na hora que eu fizer a requisição, der um problema de autenticação, vamos supor, o meu usuário em CN está errado, ele vai ter um código lá que vai informar para mim, que o meu usuário em CN está errado.
Ou então, na hora que eu montei ali os dados, eu fiz o envio desses dados lá para o sistema, e eu montei os dados errados, está errado ali o que eu passei para o sistema, tem um código que fala para mim que essa informação está errada.
Eu fui buscar um contato, e não existe esse contato, tem um código que fala isso.
Então, é importante, pessoal, para quem vai trabalhar com API, e se você está aqui na PromovWeb, e eu acredito que quem está na PromovWeb está nessa vibe, de querer aprender, de querer se profissionalizar mesmo, ir mais a fundo nisso daqui,
eu acho que é muito importante que vocês decorem, não todos, tá gente, eu não sei todos, tá, mas pelo menos os mais comuns, e eu vou passar com vocês aqui todos esses códigos mais comuns, tá.
Isso aqui vai ajudar bastante vocês a entender o que o sistema que você está acessando, o que ele está te informando que está acontecendo, tá.
Então, aqui, pessoal, temos cinco grupos de código de erro, né, então você pode ver aqui, eu vou deixar, tá, esse link para vocês aqui, tá, esse aqui é o site da Mozilla, né,
onde ele tem toda a especificação do HTTP aqui, então você vai ter o primeiro grupo, que é de informação, que é do código 100 até o 199.
Então, pessoal, geralmente, nesse caso aqui, é quando você monta, por exemplo, um uptime, é quando você está se comunicando com o sistema,
não para trabalhar, não para passar informação para ele, mas para verificar como é que ele está, entendeu, então, vamos dizer, dos cinco aqui, ó,
os menos utilizados são esses dos 100 aos 199, tá bom.
Então, aqui, se você for ver aqui esses códigos, né, ó, eu vou ter aqui o 100, o código 100, que significa continue, tá,
eu vou ter um código 101, que é trocando protocolo, então, por exemplo, assim, ó, quem usa o WebSocket, o ChatUlt usa o WebSocket, o NTN usa o WebSocket,
vários sistemas usam o WebSocket, quando você faz uma requisição HTTP e ele muda você para o WebSocket, ele te devolve um código 101,
dizendo que ele mudou de protocolo, né, saiu do HTTP e foi para o WebSocket.
Tem o 102 Processing, que é muito antigo, não se usa hoje, né, e tem esse 103 aqui, pessoal,
que ele ainda não é um código oficial, mas ele é um Early Hittings.
Para quem trabalha com Cloudflare, quem trabalha com Wordpress, principalmente,
com certeza já ouviu falar no código 103 do Early Hittings,
que é o seguinte, pessoal, quando você vai carregar uma página,
nessa página tem uma série de cabeçalhos que você informa,
informando quais são os itens mais importantes para que ele carregue primeiro esses itens importantes,
e isso é feito hoje em dia através de um Early Hittings, tá,
é um assunto de otimização de sites, né, não tem muito a ver com o nosso caso aqui de API,
mas só de curiosidade para vocês, tá.
Então, pessoal, nesse número 1 aqui, ó, vocês não vão ver tanto, tá bom,
olha, são os menos comuns de todos.
Aí entra na segunda classe aqui, ó, que são os códigos dos 200 ao 289.
Aqui a coisa fica mais interessante.
Pessoal, o código mais popular que vocês vão ver é o código 200.
Ele significa ok, tá.
Eu brigo muito aqui em casa, né, quem tem filho, né,
às vezes o filho responde sim, não, a gente fala assim,
vai, explica direito para mim.
O mesmo acontece com ok.
Ele fala beleza, mas ele não fala mais nada para você.
Então, pessoal, quando eu for buscar um contato no Malte,
quando você vai enviar uma mensagem na Evolution,
enfim, grande parte das ações que vocês vão fazer,
o sistema vai te responder 200.
Se responder 200, pessoal, significa que o que a API tinha que fazer, ela fez,
e ela te informou que deu certo.
Então, quando eu for enviar uma mensagem,
se for 200, significa que deu certo.
Quando eu for criar um contato e for 200,
significa que deu certo.
Quando eu buscar um contato e ele existir lá,
significa que deu certo.
Então, esse código aí, ele serve para isso, tá, gente?
Então, é um código mais genérico.
Existem outros aqui, que vocês vão ver, tá?
Mas, no geral, o código 200 significa que está tudo ok, tá bom?
Pessoal, tem o 201, que aí é uma variaçãozinha,
e aí depende de quem montou a API.
Eu tinha um professor que falava assim,
você sabe que a equipe é técnica
quando eles não usam 200 para tudo, né?
Então, vocês vão utilizar a API que vai sempre responder 200 para vocês,
mas tem alguns caras que são mais perfeccionistas.
Então, por exemplo, eu busquei um contato,
ele me retornou um 200 ok.
Então, ó, está aqui o contato.
Eu fui criar um contato,
ele poderia responder 200.
Tá certo, tá?
Mas eu tenho um código 201 específico
que é para recurso criado.
Olha lá, aqui ele até fala, né?
É uma requisição com sucesso
e o novo recurso foi criado.
É tipicamente utilizado
num post ou num put.
Então, eu criei um contato
e me responder 201
significa que está certo.
Mas é um código 201 um pouco mais criterioso.
Tem bastante API que usa.
Então, responder 200 ou 201
é a mesma coisa praticamente, tá, gente?
É que o 201 é um pouquinho mais específico
e diz, olha, criei um item lá para você, tá bom?
O Accepted, ele é um...
Dificilmente você vai utilizar ele, tá?
É mais quando você vai fazer informações ali em lote, tá?
Então, eu acho que no uso do NITI
a gente nem tem essa opção de utilizar o Accepted ali, tá?
Mas também é um código de sucesso.
Todos os códigos da categoria 200
são códigos de sucesso, tá bom?
Aqui, pessoal, eu vou ter o 204
que é o No Content.
Então, ó, não existe nenhum conteúdo
para poder responder.
Tá, então, às vezes, pessoal,
vocês vão utilizar alguma API
que por questão de segurança,
por questão de LGTB,
você envia uma mensagem para ela,
ela te responde um 204
e não te dá nenhuma resposta.
Porque às vezes não tem o que responder ali.
Às vezes você chama uma API
para pegar a resposta,
às vezes você só chama ela
para poder enviar dados, tá?
Geralmente, quando você vai usar uma API
que vai te dar dados,
ela te dá um 204,
significa que deu tudo certo,
mas ela não tem que responder para você nada.
Tá, então,
esses daqui são os mais comuns
da série 200, tá?
Então, o 200 e o 201,
de longe, são os mais comuns, tá?
O 201 é mais específico,
ele é um 200,
mas ele informa que
foi um registro criado,
tá?
E o 204 tem API que usa hoje em dia também
por causa do LGTB,
essas coisas aí de dados, né?
Então, você envia e ele faz...
significa que deu certo,
mas ele não te respondeu nada
para não gerar nenhum tipo de log ali,
tá bom?
O terceiro item, pessoal,
são os códigos de redirecionamento,
do 300 ao 399.
Vale lembrar, pessoal,
que não são 99 códigos em cada um, tá?
É só uma faixa,
que às vezes tem pouquinho,
tá bom?
Então, aqui no 300, pessoal,
o que a gente vai ter aqui
nele, tá?
Então, olha que legal que é isso daqui,
pessoal.
O 301 também é muito,
muito, muito popular.
Ele significa que
o endereço foi modificado
permanentemente.
Quem que trabalhou com site,
trabalhou com webdesign,
trabalhou com WordPress,
quando você migra de domínio,
quando você muda
as URLs de uma página,
você cria lá um redirect
do tipo 301, né?
Informando, olha,
você tem aqui o endereço
antigo da página,
aí você encaminha, né,
para uma outra página,
esse daqui com o endereço novo.
Você não perde arrancamento
do Google.
Então, é muito comum.
E tem o 302.
O 302, pessoal,
também é muito comum,
porque ele informa,
ele é um redirect,
mas ele é temporário.
Então, ele fala para o Google
o contrário.
Olha, Google,
eu estou encaminhando aqui
para o endereço novo,
mas você desconsidera, tá?
Você pode manter
esse endereço antigo aqui
porque alguma manutenção
do site,
alguém fez alguma coisa
errada aqui,
mas não é um 301 ali
que moveu permanentemente
e definitivamente
para um outro endereço.
Eu estou te encaminhando
para lá,
mas considera esse endereço
atual aqui ainda, tá bom?
E, por fim,
tem isso daqui, né, pessoal,
que é o 304,
que é quando a gente
utiliza cache.
Então, vocês vão utilizar o 304
no mundo da API,
praticamente não usa o 304,
mas significa que você fez
uma requisição
e ele te dá uma resposta.
Você fez a mesma requisição,
essa resposta,
ela veio de um cache.
Ela não foi de novo
processada, tá bom?
Então, no mundo da API,
é difícil a gente ver
uma API que usa o 304,
mas o 301,
302 também é mais
para o mundo de site, tá?
Aqui no 400, pessoal,
já fica legal,
porque ele separou
o 400 do 500.
400 e 500, pessoal,
são erros.
Só que o 400
é erro com a gente aqui.
500 é erro
com o sistema lá,
tá bom?
Então,
por exemplo,
eu vou ter aqui
o 400 bad request.
Todo mundo
que vai trabalhar
com API
vai se deparar
com esse 400 bad request
no comecinho, tá?
Significa que a informação
que você está enviando
está fora de padrão,
não é o que ele estava
esperando receber lá.
Então, ele falou assim,
ó, não sei o que você
mandou para mim.
Então, ele dá um bad request
de 400, tá bom?
400 e 1,
não autorizado.
Esse também é legal.
O não autorizado, pessoal,
é quando ele não foi autenticado.
Então, você chamou uma API
que precisa de uma autenticação,
mas você não fez a autenticação, tá?
Ou a autenticação está errada, tá bom?
Então, é importante
entender isso daí.
Então, entenda, pessoal,
que o 401,
eu nem cheguei a logar, tá bom?
Ele falou assim, ó,
está errado a sua credencial,
você não vai nem entrar, tá bom?
Eu tenho aqui, pessoal,
o 403,
que é o forbidden.
Esse daqui, pessoal,
ele já é diferente
do 401.
O 401,
ele fala assim, ó,
a sua credencial está errada,
acesso bloqueado.
O 403,
a credencial está certa,
mas eu não tenho permissão
para fazer aquilo.
Então, você tem autenticação
e autorização, tá bom?
Autenticação, pessoal,
é você poder entrar no lugar, tá?
Então, no meu caso,
eu moro num prédio.
A minha autenticação
é eu ter a chave da porta
do prédio lá embaixo.
Então,
eu entrei no prédio,
eu autentiquei,
ele permitiu que eu entrasse no prédio.
Agora,
a autorização que eu tenho
para entrar
é só na minha casa.
É só aqui no meu apartamento,
entendeu?
Então,
a autenticação
é o seu usuário e senha,
é o seu token,
a autorização
é o que você pode fazer
com esse usuário e senha
e com esse token,
tá bom?
Então,
deu 401,
usuário e senha errado.
Deu 403,
usuário e senha estava certo.
Aqui,
por algum motivo,
você não tem permissão
para executar
alguma tarefa lá.
Tem também,
pessoal,
o 404,
que é muito comum,
tá?
404 significa
que um recurso
não existe.
Então,
na web,
é uma página
que não existe.
Na API,
é um recurso
que você foi buscar
que não existe.
Então,
por exemplo,
no Malt,
que a gente vai ver aqui
que os contatos
são numerados.
Então,
eu vou informar
um número que não existe,
um ID que não existe.
Eu fui buscar
um contato que não existe.
Ele vai me responder
com o código 404,
tá bom?
Então,
é importante também
vocês terem isso aqui em mente,
tá?
Tem um outro também aqui,
pessoal,
que é o timeout,
que é o 408,
tá?
Então,
o timeout significa
que o servidor demorou
muito para responder
para mim.
Então,
é um erro no sistema
ou então é um erro
do lado de cá.
Ou seja,
demorou muito
para poder
responder.
O 410,
pessoal,
ele também não é tão
utilizado em API,
tá?
Mas,
ele tem uma diferença
do 404.
O 404,
ele fala assim,
ó,
não existe,
nunca existiu.
O 410,
fala assim,
ó,
já existiu um dia,
mas não existe mais.
Tá bom?
Então,
algumas APIs,
quando você,
por exemplo,
tem API,
pessoal,
que mantém informação
temporária para você
por um dia.
Tem algum sistema
de validação de e-mail
que você vai lá
e valida o e-mail.
Para economizar o seu crédito,
ela permite que,
por 24 horas,
se você refizer
aquela validação
com aquele mesmo e-mail,
ela te retorna lá um cash.
Só que daí,
ela vai te retornar um cash.
assim que acabou
essas 24 horas,
ela vai apagar
do cash dela,
mas ela não me responde
um 404.
Ela me responde
um 410.
Ela fala assim,
ó,
existia,
mas não existe mais.
Então,
os dois não existem,
mas um nunca existiu,
o outro existiu,
mas não existe mais.
Também no mundo
do WordPress,
no mundo de website,
quando você quer
informar para o Google
que você quer que ele
desconsidere uma URL
que já existe,
olha Google,
essa página aqui,
porque ele vai reclamar
para você que ele
foi indexar uma página
e essa página não existe.
Quando você responde
o 410,
ele considera
que aquela página
vai ser removida
do índice,
porque ela não existe
mais mesmo.
Ela já existiu,
mas ela não existe mais,
tá bom?
Aqui, pessoal,
tem um outro ainda.
Deixa eu ver aqui
para vocês.
Deixa eu só achar ele aqui.
Acho que é o 429.
Aqui, ó,
você vai ter o 429 aqui,
too many requests,
tá?
Esse erro 429
é o famoso
rate limit
que eu sempre comento
com vocês.
Então,
muitos sistemas,
eles informam.
Quando você lida
com o sistema open source,
você acaba não tendo
esse problema,
mas tem alguns sistemas
que te dão crédito.
Vamos supor,
o Hotmart,
eu posso fazer 100 requisições
em um intervalo
de um minuto.
Então,
se eu fizer 101 requisições,
essa uma requisição a mais,
ele vai me retornar
um 429.
Significa que eu fiz
mais requisições
num período
que ele aceita.
tá?
Então,
é um código
para ser verificado,
tá?
Nas suas APIs aí.
Fica bem atento
porque às vezes dá erro
e as pessoas não se atentam
a olhar o código do erro.
Eu vou mostrar aqui no curso
como é que vocês fazem isso.
Mas é importante entender,
pessoal,
porque vira e mexe,
vocês vão esbarrar,
ainda mais o NETN
que vocês vão na HATN
que vocês vão na HATN
em provedores mais em conta,
vocês pegam máquinas bem poderosas
que vai rodar aquilo ali
muito rápido.
Então,
rapidamente,
vocês vão ultrapassar
em algum limite
de alguma API.
Então,
é importante entender
o que foi o erro.
É um VR429?
É só pisar um pouco no freio ali
na hora de fazer a requisição,
tá?
Então,
é importante
entender isso daqui.
E por último aqui,
pessoal,
o que tem aqui,
deixa eu só mostrar para vocês.
Cadê aqui?
Deixa eu achar ali.
Aqui,
ó.
Payload to large,
que é o 413.
Isso aqui,
pessoal,
é importante entender também
que tem alguns sistemas
que você pode enviar informação,
mas você não pode enviar informação
acima de uma quantidade.
Ou de megabytes,
ou de caracteres,
Então,
vamos supor,
no WhatsApp,
eu não posso enviar vídeos
com mais de 16 mega.
Então,
na API oficial,
se você for enviar um vídeo
com mais de 16 mega,
ele te retorna o 413.
Fala assim,
a informação que você está enviando
é muito grande,
eu não vou poder acessar,
aceitar essa informação,
tá bom?
E por fim,
pessoal,
temos a série 500 aqui,
o código 500,
do 500 ao 599,
que são erros do lado do servidor,
não são erros do meu lado
aqui do NITN
de acessar a informação.
É erro lá com o sistema,
tá?
Então,
você vai ter o clássico
500 internal server erro,
que é um erro genérico,
tá?
Significa que,
por algum motivo,
algo deu errado lá no servidor.
Talvez ele reiniciou,
travou,
faltou memória,
faltou CPU,
ele caiu.
Então,
quando você for acessar um sistema,
ele te retorna um erro 500,
em algum problema,
a equipe técnica dos caras
vão ter que observar lá,
tá bom?
Temos o 502,
que é o Bad Gateway,
tá?
Vocês vão ver muito o 502 no Traffic,
quando vocês começarem um serviço,
instalarem um serviço,
ele tentou acessar o serviço,
mas o serviço está iniciando ainda.
O chat útil é um exemplo,
ele demora um pouquinho para iniciar, né?
Então, às vezes você vai acessar o chat útil,
ele dá um 502 Bad Gateway lá,
porque ele ainda está iniciando, tá?
Você vai ter o 504,
que é o Gateway Time Out,
tá?
Então, esse Time Out,
que ele não é do lado do sistema aqui,
ele é do lado do servidor.
Então, você foi buscar,
por exemplo,
um contato,
o seu sistema está sobrecarregado,
ele demorou um tempo para poder responder.
Aqui no Neytren,
eu posso definir esse tempo aí, tá?
Então, você fala, né?
Então, existe essa diferença aí, tá bom?
Aqui também, pessoal,
tem a...
Deixa eu ver aqui, ó.
Deixa eu pegar aqui.
Ainda em cima do Time Out, pessoal.
O do Time Out,
é importante entender que
ele acontece depois de um tempo.
Então, já aconteceu várias vezes
que eu for buscar um pedido do Hotmart
e dar Time Out.
Por algum motivo,
lá do lado do Hotmart,
ele não foi capaz de me responder a tempo, tá?
Então, eu posso vir aqui
e aumentar esse tempo
para esperar um pouquinho mais, tá bom?
E aqui, pessoal,
eu tenho o 503,
que é o serviço indisponível, tá?
Que também tem um pouco a ver aqui
com esse 502.
O sistema, ele está...
está de pé,
mas ele não está travado,
ele não está recebendo requisição.
Geralmente, você vai receber esse 503 aqui, pessoal.
Ele é o grande indicador
que você precisa escalar
os seus webhooks do NETN, por exemplo.
Então, imagina um sistema
que te envia milhares e milhares
de requisições para o seu NETN.
A hora que o seu NETNN não estiver mais
aguentando receber o webhook,
ele vai responder um 503.
Ele vai falar assim,
ó, eu estou online,
eu estou de pé,
mas eu já ultrapassei
a minha capacidade
de processamento, tá?
Então, esses erros
também são importantes, tá?
Então, é importante, pessoal,
eu vou deixar esse link
para vocês aqui, tá?
É muito importante
vocês verificarem
esses status,
verificarem esses códigos,
porque vão fazer parte
do seu dia a dia aí
para vocês entenderem
o que os sistemas,
o que as APIs
que vocês estão consumindo,
elas estão respondendo
para vocês.
