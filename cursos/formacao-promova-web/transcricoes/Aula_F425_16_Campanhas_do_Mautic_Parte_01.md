---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.04 - Automação de Campanhas do Mautic"
tag: "#F425"
message_id: 427
tamanho_mb: 151.16
atualizado: 2026-10-19
---

# #F425 16. Campanhas do Mautic (Parte 01)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.04 - Automação de Campanhas do Mautic`
- **Tamanho do Arquivo Original:** `151.16 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Então pessoal, hoje o assunto da aula hoje é campanha, e aqui hoje nessa aula eu vou mostrar para vocês, dar um overview da campanha, das ações da campanha, a gente vai ter mais aulas de campanha mais para frente, onde a gente vai usar ele na prática mesmo, hoje é só mesmo assim um manual da campanha ali, como é que a campanha do Mautico funciona, que é importantíssimo saber,
[00:27 - 00:37] porque tem muita gente que sabe montar campanha do Mautico, mas não sabe mesmo como é que a campanha funciona, e tem uma série de pegadinhas ali, né, que a gente tem que ter sempre em mente.
[00:39 - 00:53] Então deixa eu criar uma campanha aqui, eu vou deixar nessa tela para vocês verem. Primeira coisa, né pessoal, nomear a campanha, nomear a campanha é o padrão aí, né, que a gente tem que colocar, né, assim na...
[00:53 - 01:12] Então a campanha é envia lead para integração, envia mensagens do WhatsApp, tentar o mais possível usar nomes desse tipo, né, e também deixar a descrição, pessoal, porque ainda mais para quem quiser, quem quiser trabalhar ali, né, vamos dizer assim, a...
[01:12 - 01:23] Ah, Luiz, eu tenho aqui um profissional que faz a campanha para mim, alguém contratou ali o custódio, contratou o Tiago, uma dona, ele fala assim, ah, eu quero que ele trabalhe com as campanhas para mim.
[01:23 - 01:35] É sempre bom vir aqui e colocar, né, é sempre bom vir aqui e descrever, né, é essa campanha, pega todos os contatos do segmento X, espera uma hora, envia para...
[01:35 - 01:46] Descreve, descreve porque às vezes é mais fácil, mesmo você podendo olhar a campanha e ver ali, né, a campanha, aqui você vai ganhar tempo de ter que editar a campanha, ter que abrir campanha.
[01:47 - 01:48] Escreva linhas, linhas gerais.
[01:49 - 01:59] Isso aí, pessoal, é fundamental, né, ainda mais para quem quer trabalhar com consultor, porque você tem que entregar um trabalho bem feito, né, e as pessoas separam esses detalhes aí.
[02:00 - 02:05] Para elas, pode até ser um simples detalhe, mas a gente sabe que isso aqui é uma maneira de documentar e organizar.
[02:06 - 02:12] Então é sempre bom a gente estar trabalhando com essa ideia aí, né, de estar, como é que eu vou dizer assim,
[02:14 - 02:21] Organizando melhor o Maltic, organizando melhor o tempo ali, né, organizando melhor o tempo seu de não ter que abrir e ficar abrindo e-mail para saber que e-mail que é.
[02:22 - 02:24] Vem aqui e descreve, né, isso aqui é importante.
[02:26 - 02:35] E aqui, pessoal, tem algumas coisas aqui, ó, que são pegadinhas e eu acho que a gente tem que saber desde o começo de como que funciona o Maltic.
[02:36 - 02:40] A parte de categoria, a gente já falou, né, é bom você categorizar suas campanhas aí.
[02:40 - 02:47] E tem, aqui vem um itemzinho que é um cara complicado de lidar.
[02:48 - 02:52] Olha só, permite que os contatos reiniciem campanhas.
[02:53 - 03:00] Essa opção aqui, pessoal, ela surgiu aí no Maltic 3 pra frente, ou foi no final do 2, não lembro?
[03:01 - 03:06] E até então, né, o Maltic não deixava que o contato reiniciasse uma campanha.
[03:07 - 03:08] Olha o que ele escreve aqui, ó.
[03:09 - 03:16] Quando ativado, se um contato é removido da campanha, por qualquer razão, e depois adicionado de novo,
[03:17 - 03:19] ele vai passar pela campanha de novo.
[03:20 - 03:23] Passar por onde ele começou, né, desde o comecinho pela campanha.
[03:25 - 03:26] Então, o que acontece?
[03:26 - 03:32] Ah, Luiz, eu vou criar uma campanha aqui que todo mês, se o cara não pagou,
[03:33 - 03:36] eu quero mandar uma campanha aqui pra poder fazer o cara pagar.
[03:36 - 03:38] Eu quero reativar esse contato.
[03:38 - 03:42] Então, acontece, pessoal, que tem mês que o cara vai entrar na campanha,
[03:42 - 03:44] tem mês que ele não vai, daqui a pouco ele vai entrar na campanha de novo.
[03:45 - 03:47] Então, é importante você vir aqui e marcar como sim.
[03:48 - 03:50] E o importante é o que está escrito aqui, ó.
[03:50 - 03:52] Quando o contato for removido.
[03:53 - 03:57] Então, você pode remover um contato da campanha por API,
[03:58 - 04:00] você pode remover um contato através de um segmento,
[04:00 - 04:04] e você pode remover o contato através de outras campanhas também.
[04:05 - 04:07] Luiz, como assim que eu removo através de segmento?
[04:08 - 04:11] O cara entrou no segmento, ele entra na campanha.
[04:12 - 04:14] Ele sai do segmento, ele sai da campanha.
[04:15 - 04:18] Então, é bom ficar atento a isso, né.
[04:18 - 04:22] A pessoa pode passar pela campanha mais de uma vez,
[04:22 - 04:23] se você marcar por aqui,
[04:24 - 04:26] mas é você que controla quando ela entra na campanha
[04:26 - 04:27] e quando ela sai da campanha.
[04:28 - 04:29] Se você não tirá-la da campanha,
[04:30 - 04:31] explicitamente for lá e remover,
[04:32 - 04:34] mesmo que você adicione a cara de novo,
[04:34 - 04:35] ele não vai aceitar.
[04:36 - 04:39] Vai dar um monte de pau na campanha aí, né.
[04:39 - 04:40] O Mautica não trata isso.
[04:40 - 04:42] Então, tem que ficar muito atento, tá, gente?
[04:43 - 04:46] Se a pessoa, se você precisa que a pessoa realmente
[04:46 - 04:48] participe várias vezes da mesma campanha,
[04:49 - 04:51] sempre antes de adicionar,
[04:51 - 04:52] dá o comandinho para remover.
[04:53 - 04:57] Isso aí é fundamental aí para o funcionamento do Mautica.
[04:57 - 05:00] E vocês têm que ter na cabeça isso daí.
[05:01 - 05:02] Beleza, pessoal?
[05:02 - 05:03] Essa parte aqui, então?
[05:04 - 05:07] Luiz, mas em que situação, por exemplo,
[05:07 - 05:11] a gente precisa que a pessoa volte na mesma campanha várias vezes?
[05:13 - 05:15] Ah, eu falei para você, vamos pô,
[05:15 - 05:16] e-mail de cobrança,
[05:17 - 05:20] campanha de produto que você vende mais de uma vez,
[05:21 - 05:21] entendeu?
[05:21 - 05:24] Ou até mesmo, assim, essas campanhas de reativação.
[05:24 - 05:26] Imagina que eu vou vender o curso aqui,
[05:26 - 05:27] o Mautica.
[05:27 - 05:30] Aí você entrou num check-out de carrinho abandonado.
[05:30 - 05:31] Você pegou e entrou aqui.
[05:32 - 05:33] Essa campanha aqui.
[05:33 - 05:34] Essa campanha vai mandar alguns e-mails para você
[05:34 - 05:36] para tentar fazer você comprar.
[05:36 - 05:38] Mas, chegou no fim da campanha,
[05:39 - 05:40] você não comprou.
[05:41 - 05:43] Aí, eu tenho que remover você da campanha.
[05:44 - 05:45] Eu tenho que ir lá e remover você da campanha.
[05:46 - 05:47] Aí o que acontece?
[05:48 - 05:49] A gente vai ver, né?
[05:49 - 05:51] Mas, depois, como é que eu faço
[05:51 - 05:52] para remover uma pessoa de uma campanha.
[05:52 - 05:54] A própria campanha pode remover ele da campanha.
[05:55 - 05:55] Aí acontece.
[05:55 - 05:56] Uma pergunta.
[05:56 - 05:56] Oi?
[05:57 - 05:59] Se alguém terminar a campanha,
[05:59 - 06:00] ele está removido também?
[06:00 - 06:03] Ou tem que remover a mesma se terminou?
[06:03 - 06:04] Isso.
[06:04 - 06:05] Tem que remover.
[06:05 - 06:06] Se só terminar, não vale.
[06:06 - 06:08] Tem que remover da campanha.
[06:10 - 06:10] Aí, assim,
[06:10 - 06:11] aí o Thiago,
[06:11 - 06:12] ele passou um mês,
[06:12 - 06:14] o Thiago vai de novo no Hotmart lá
[06:14 - 06:16] e começa de novo a fazer o check-out do curso.
[06:17 - 06:19] e, de novo, não comprou.
[06:19 - 06:20] Aí, Thiago,
[06:20 - 06:21] de novo eu vou pôr você na campanha.
[06:21 - 06:21] Entendeu?
[06:21 - 06:23] Para mandar as mensagens para você.
[06:23 - 06:23] Entendeu?
[06:24 - 06:27] Então, pode ser que você faça isso todo mês
[06:27 - 06:28] e nunca compre.
[06:28 - 06:30] Ou faça toda semana e nunca compre.
[06:30 - 06:30] Entendeu?
[06:31 - 06:32] E tem outros casos também, né?
[06:33 - 06:34] Download de e-book,
[06:35 - 06:36] vídeo, né?
[06:36 - 06:37] Então, às vezes,
[06:37 - 06:38] a pessoa entra em uma campanha
[06:38 - 06:40] para poder ganhar um e-book
[06:40 - 06:41] e acaba que ela esquece
[06:41 - 06:42] e depois ela vem de novo.
[06:43 - 06:43] Eu mesmo,
[06:43 - 06:44] vira e mexe,
[06:44 - 06:45] eu pego o e-book de novo
[06:45 - 06:46] pela terceira, quarta vez.
[06:47 - 06:47] Aí eu vou no Gmail,
[06:47 - 06:48] lá eu vejo que eu tenho
[06:48 - 06:49] desde 2009
[06:49 - 06:50] baixando o mesmo e-book do cara.
[06:50 - 06:52] Baixei seis vezes o e-book do cara.
[06:53 - 06:54] Então, assim,
[06:54 - 06:56] é comum acontecer isso daí, né?
[06:56 - 06:57] Mas aqui, pessoal,
[06:57 - 06:59] tem um outro truque também.
[07:00 - 07:02] No Maltic 3,
[07:02 - 07:04] na série 3 do Maltic,
[07:04 - 07:06] diminuiu muito o número de bugs, né?
[07:06 - 07:07] Em relacionados a esse daqui.
[07:08 - 07:09] No 4 também, né?
[07:09 - 07:12] Eles estão quase que acertando.
[07:13 - 07:15] Mas é sempre bom,
[07:15 - 07:17] antes de começar uma campanha,
[07:18 - 07:19] você já define isso daqui.
[07:20 - 07:22] Então, antes de rodar a campanha,
[07:22 - 07:24] já define se ele pode passar ou não.
[07:25 - 07:25] Tá bom?
[07:25 - 07:27] Luiz, eu posso mudar isso aqui
[07:27 - 07:28] ao longo da campanha?
[07:29 - 07:29] Poder?
[07:29 - 07:30] Pode,
[07:30 - 07:32] mas tem grande chance de dar errado.
[07:32 - 07:37] Então, é bom a gente configurar tudo mesmo
[07:37 - 07:38] antes de iniciar, né?
[07:40 - 07:41] Alguma dúvida aqui, pessoal,
[07:41 - 07:42] em relação a reiniciar a campanha?
[07:44 - 07:46] Mas nesse caso aí que você deu o exemplo, Luiz,
[07:46 - 07:47] o ideal é que o cara, de fato,
[07:47 - 07:49] consiga retornar ao início da campanha, né?
[07:50 - 07:52] Isso, o ideal é ele poder voltar.
[07:53 - 07:54] Tem campanha, Tiago,
[07:54 - 07:55] que você não quer que nunca volte,
[07:56 - 07:56] vamos supor,
[07:56 - 07:57] uma campanha de boas-vindas.
[07:58 - 07:59] Só vai acontecer uma vez.
[07:59 - 08:00] Então, você pode vir aqui
[08:00 - 08:02] e marcar que você não quer
[08:02 - 08:05] que a pessoa faça a sua campanha de novo,
[08:06 - 08:06] mesmo que eu vou lá
[08:06 - 08:08] e coloque ela na campanha de novo,
[08:08 - 08:08] entendeu?
[08:08 - 08:09] Tô no exemplo, né?
[08:09 - 08:10] Entendi, entendi.
[08:10 - 08:12] Mas tem campanha que você vai precisar
[08:12 - 08:14] que não sei quantas vezes
[08:14 - 08:14] a pessoa vai entrar,
[08:15 - 08:16] mas ela vai passar por aqui
[08:16 - 08:18] continuamente, entendeu?
[08:20 - 08:21] Por isso que o ideal é que tudo
[08:21 - 08:22] seja pensado antes
[08:22 - 08:24] da pessoa partir para a operacional
[08:24 - 08:26] aí na ferramenta, né, Luiz?
[08:26 - 08:27] Isso, e aí que vai entrar
[08:27 - 08:28] esse outro item aqui,
[08:28 - 08:29] que é o publicado.
[08:30 - 08:30] Aqui, pessoal,
[08:31 - 08:32] eu vou ter que fazer um discursinho.
[08:32 - 08:34] que é assim, ó,
[08:34 - 08:35] isso que o Tiago falou.
[08:36 - 08:37] O que eu mais vejo
[08:37 - 08:38] em relação ao Maltic
[08:38 - 08:39] de problemas com campanha,
[08:40 - 08:40] né,
[08:41 - 08:42] o Maltic poderia
[08:42 - 08:44] tratar melhor?
[08:44 - 08:45] Poderia.
[08:46 - 08:47] Ele não faz isso,
[08:47 - 08:48] entendeu?
[08:48 - 08:49] Tem muito bugzinho ali
[08:49 - 08:52] que poderia ser tratado, né,
[08:52 - 08:52] a gente poderia
[08:52 - 08:54] não ter que lidar com ele.
[08:54 - 08:55] Mas não existe
[08:55 - 08:56] ferramenta pessoal
[08:56 - 08:57] perfeita, né,
[08:57 - 08:59] não conheço,
[08:59 - 08:59] mas eu não conheço.
[08:59 - 09:00] Esse aqui você pode usar,
[09:00 - 09:01] ele nunca vai dar um problema.
[09:02 - 09:02] E eu não conheço.
[09:03 - 09:04] Mas como o Maltic
[09:04 - 09:05] é open source,
[09:06 - 09:07] a gente conhece
[09:07 - 09:07] os problemas dele.
[09:08 - 09:09] O legal do open source
[09:09 - 09:09] é isso.
[09:10 - 09:11] Ele é bom
[09:11 - 09:12] e você sabe
[09:12 - 09:13] no que ele é bom
[09:13 - 09:14] e no que ele tem problema,
[09:15 - 09:15] você também consegue
[09:15 - 09:16] descobrir
[09:16 - 09:17] o que ele tem problema.
[09:18 - 09:18] Vocês acham
[09:18 - 09:19] que o MailChimp,
[09:19 - 09:20] o RD,
[09:20 - 09:21] o Lead Lovers
[09:21 - 09:21] não tem bug?
[09:22 - 09:23] Hoje eu descobri
[09:23 - 09:24] um bug no Hotmart
[09:24 - 09:24] aqui de manhã.
[09:25 - 09:26] Mas aonde que eu vou lá ver
[09:26 - 09:27] a galera reclamando
[09:27 - 09:28] do bug?
[09:28 - 09:28] Não tem.
[09:29 - 09:30] É interno deles,
[09:30 - 09:30] entendeu?
[09:31 - 09:31] Então quando a gente
[09:31 - 09:32] trabalha com a ferramenta
[09:32 - 09:33] open source,
[09:33 - 09:34] o pessoal fala assim,
[09:34 - 09:35] ah, eu não gosto
[09:35 - 09:35] de open source
[09:35 - 09:36] porque dá muito erro.
[09:36 - 09:37] Não, cara,
[09:37 - 09:38] é que é transparente.
[09:39 - 09:40] E quando é transparente,
[09:40 - 09:41] ela é transparente
[09:41 - 09:42] para o bem e para o mal.
[09:43 - 09:44] A questão é,
[09:44 - 09:45] você está vendo
[09:45 - 09:46] que tem um problema?
[09:46 - 09:46] Sim.
[09:47 - 09:48] Eles estão resolvendo?
[09:48 - 09:49] Sim.
[09:49 - 09:49] Então, beleza.
[09:49 - 09:50] O problema é ter um problema
[09:50 - 09:52] e ninguém resolver, né?
[09:52 - 09:53] E pode ser que aconteça
[09:53 - 09:54] isso com uma ferramenta
[09:54 - 09:55] proprietária.
[09:55 - 09:56] Você sabe que tem um bug lá,
[09:57 - 09:58] ele sabe que tem um bug lá
[09:58 - 09:59] faz cinco anos
[09:59 - 10:01] e ninguém se importou
[10:01 - 10:01] em arrumar.
[10:02 - 10:02] Entendeu ou não?
[10:02 - 10:03] Então, assim,
[10:04 - 10:05] quando vocês forem
[10:05 - 10:06] pesquisar no Maltic,
[10:06 - 10:07] vocês vão encontrar
[10:07 - 10:08] muitos,
[10:08 - 10:08] muitas issues
[10:08 - 10:09] no GitHub
[10:09 - 10:11] sobre campanha, né?
[10:11 - 10:12] E eles vão,
[10:12 - 10:13] com o tempo,
[10:13 - 10:14] eles vão tratando.
[10:14 - 10:14] É que, sim,
[10:14 - 10:16] é que cada um
[10:16 - 10:16] usa do jeito, né?
[10:16 - 10:18] Mas eles estão, sim,
[10:18 - 10:19] numa jornada
[10:19 - 10:20] para tratar ele
[10:20 - 10:22] mas tem muito erro
[10:22 - 10:23] que não está tratado ainda.
[10:24 - 10:24] Então,
[10:24 - 10:25] isso que o Thiago falou,
[10:25 - 10:26] eu acho que é fundamental.
[10:26 - 10:27] Antes de começar a fazer,
[10:28 - 10:29] põe no papel.
[10:29 - 10:30] Nada é melhor do que o papel.
[10:31 - 10:31] Luiz,
[10:31 - 10:32] o que você recomenda
[10:32 - 10:33] para poder começar
[10:33 - 10:34] a fazer campanha?
[10:34 - 10:35] Eu recomendo um papel,
[10:35 - 10:35] uma caneta.
[10:36 - 10:37] É para você pensar ali,
[10:37 - 10:37] pessoal,
[10:38 - 10:39] como que vai ser
[10:39 - 10:40] meu landing page?
[10:40 - 10:41] Como que vai ser
[10:41 - 10:41] o meu fluxo,
[10:41 - 10:43] a minha campanha?
[10:44 - 10:45] O que eu preciso
[10:45 - 10:46] que o Maltic tem?
[10:47 - 10:47] O que eu preciso
[10:47 - 10:48] buscar externamente?
[10:49 - 10:50] o que eu vou colher
[10:50 - 10:51] do contato?
[10:51 - 10:52] Quais são os e-mails
[10:52 - 10:52] que eu vou mandar?
[10:53 - 10:54] Eu vejo muita gente,
[10:54 - 10:54] pessoal,
[10:55 - 10:57] ao longo da campanha,
[10:57 - 10:58] trocando e-mail,
[11:00 - 11:01] trocando copy de e-mail.
[11:01 - 11:02] Então, você vê
[11:02 - 11:03] que no começo
[11:03 - 11:04] começou errado.
[11:05 - 11:05] O cara já tinha
[11:05 - 11:06] que pelo menos
[11:06 - 11:07] ter a copy do e-mail
[11:07 - 11:08] para começar uma campanha.
[11:09 - 11:10] E aí você começa
[11:10 - 11:10] a ver que começa
[11:10 - 11:11] a tirar uma perninha
[11:11 - 11:12] da campanha aqui,
[11:12 - 11:12] põe uma perninha
[11:12 - 11:13] da campanha ali
[11:13 - 11:14] e aí o negócio desanda.
[11:14 - 11:15] porque o Maltic
[11:15 - 11:16] não foi feito assim.
[11:17 - 11:19] Então, antes de apertar
[11:19 - 11:20] esse botão publicar aqui,
[11:21 - 11:22] eu acho que é importante
[11:22 - 11:24] que vocês tenham
[11:24 - 11:25] noção total
[11:25 - 11:27] do que está acontecendo,
[11:27 - 11:28] como está acontecendo,
[11:29 - 11:30] se os seus e-mails
[11:30 - 11:31] estão todos corretos,
[11:31 - 11:32] se o tempo dos e-mails
[11:32 - 11:33] estão todos acertados.
[11:34 - 11:36] É importantíssimo isso,
[11:36 - 11:37] porque o modo
[11:37 - 11:38] como o Maltic
[11:38 - 11:39] funciona é assim.
[11:40 - 11:41] Assim que o lead
[11:41 - 11:42] entra na campanha,
[11:42 - 11:42] o Maltic
[11:42 - 11:44] faz um snapshot dela.
[11:44 - 11:45] Então, como assim?
[11:45 - 11:47] Ele faz uma cópia,
[11:47 - 11:47] vamos dizer,
[11:47 - 11:48] dessa campanha
[11:48 - 11:49] para esse cara.
[11:50 - 11:51] Então, o custódio
[11:51 - 11:52] entrou na campanha hoje,
[11:52 - 11:52] a campanha mandava
[11:52 - 11:53] dois e-mails.
[11:54 - 11:55] E o custódio pegou
[11:55 - 11:56] e foi até o final.
[11:57 - 11:58] Amanhã,
[11:58 - 11:59] eu ponho mais um e-mail
[11:59 - 12:00] nessa campanha.
[12:00 - 12:01] Eu continuo,
[12:01 - 12:02] ponho mais ações
[12:02 - 12:03] nessa campanha.
[12:04 - 12:05] O custódio
[12:05 - 12:06] que já terminou a campanha,
[12:06 - 12:07] para ele,
[12:07 - 12:08] essas ações a mais
[12:08 - 12:09] não valem.
[12:09 - 12:10] Para ele,
[12:10 - 12:11] a campanha só tinha
[12:11 - 12:12] aquelas duas.
[12:13 - 12:13] Então,
[12:13 - 12:14] depois que o lead
[12:14 - 12:15] entrou,
[12:16 - 12:17] eu tenho que saber
[12:17 - 12:17] lidar com isso.
[12:18 - 12:19] Eu tenho que planejar
[12:19 - 12:19] antes.
[12:20 - 12:20] Luiz,
[12:20 - 12:20] então quer dizer
[12:20 - 12:22] que se eu editar
[12:22 - 12:23] uma campanha,
[12:23 - 12:25] não vai valer
[12:25 - 12:25] edição,
[12:26 - 12:27] vai valer
[12:27 - 12:27] para quem
[12:27 - 12:28] entrar na campanha.
[12:29 - 12:30] Para quem já está
[12:30 - 12:31] na campanha
[12:31 - 12:31] e já chegou
[12:31 - 12:32] até naquele ponto
[12:32 - 12:33] onde você editou,
[12:34 - 12:35] não vale mais.
[12:35 - 12:35] Então,
[12:36 - 12:36] imagina, pessoal,
[12:36 - 12:37] que eu entrei
[12:37 - 12:38] na campanha hoje
[12:38 - 12:39] e amanhã
[12:39 - 12:40] está agendado
[12:40 - 12:41] para vir um e-mail
[12:41 - 12:41] para mim.
[12:42 - 12:43] Então,
[12:43 - 12:43] eu entrei hoje
[12:43 - 12:44] e amanhã
[12:44 - 12:45] eu vou ter uma ação
[12:45 - 12:46] na campanha.
[12:47 - 12:48] Eu terminei a campanha?
[12:48 - 12:48] Não,
[12:48 - 12:49] eu ainda estou na campanha.
[12:50 - 12:50] Amanhã
[12:50 - 12:51] tem um evento
[12:51 - 12:51] para mim.
[12:52 - 12:52] O custódio
[12:52 - 12:53] fala assim,
[12:53 - 12:53] nossa, Luiz,
[12:55 - 12:55] comi bola aqui,
[12:55 - 12:56] cara,
[12:56 - 12:56] eu vou ter que
[12:56 - 12:58] modificar
[12:58 - 12:58] minha campanha.
[13:00 - 13:01] antes daquele evento
[13:01 - 13:01] de amanhã
[13:01 - 13:02] acontecer,
[13:02 - 13:03] se ele modificar
[13:03 - 13:04] um pouquinho
[13:04 - 13:04] mais a campanha,
[13:05 - 13:06] ele vai acontecer
[13:06 - 13:07] aquele evento
[13:07 - 13:07] amanhã para mim
[13:07 - 13:08] e eu posso
[13:08 - 13:09] continuar a campanha
[13:09 - 13:09] com ele.
[13:10 - 13:11] Depois que passou
[13:11 - 13:12] aquele evento,
[13:12 - 13:13] o Luiz passou
[13:13 - 13:14] daquela etapa,
[13:14 - 13:15] eu adicionei
[13:15 - 13:16] mais opções,
[13:16 - 13:17] para mim
[13:17 - 13:18] não vale mais.
[13:18 - 13:18] Para mim,
[13:18 - 13:19] a campanha
[13:19 - 13:20] só tinha até ali.
[13:21 - 13:22] Entendeu, pessoal?
[13:22 - 13:23] Antes de rodar
[13:23 - 13:24] um evento,
[13:24 - 13:25] eu posso modificar
[13:25 - 13:26] para aqueles contatos
[13:26 - 13:27] que não rodaram
[13:27 - 13:28] aquele evento ainda.
[13:29 - 13:29] Mas depois
[13:29 - 13:30] que rodou o evento,
[13:30 - 13:31] não tem mais o que fazer.
[13:32 - 13:33] Vocês entenderam
[13:33 - 13:33] essa parte aqui?
[13:38 - 13:39] Alguém tem alguma dúvida aí?
[13:40 - 13:40] Tranquilo,
[13:40 - 13:41] você não entende, Luiz.
[13:42 - 13:43] Eu entendi também.
[13:43 - 13:44] Isso aí é importante
[13:44 - 13:44] porque assim,
[13:45 - 13:46] mas o ideal mesmo
[13:46 - 13:47] é você não ter
[13:47 - 13:48] que modificar a campanha.
[13:49 - 13:52] E uma outra questão também,
[13:53 - 13:54] às vezes,
[13:54 - 13:55] compensa
[13:55 - 13:56] você quebrar
[13:56 - 13:57] a sua campanha
[13:57 - 13:57] em partes.
[13:59 - 13:59] Justamente
[13:59 - 14:00] para que você tenha
[14:00 - 14:01] essa flexibilidade
[14:01 - 14:03] de poder alterar ela.
[14:03 - 14:04] Às vezes,
[14:04 - 14:05] você não altera
[14:05 - 14:06] porque está errado.
[14:06 - 14:07] Às vezes,
[14:07 - 14:07] você altera
[14:07 - 14:08] porque você percebeu
[14:08 - 14:09] coisas ali
[14:09 - 14:10] que você não tinha
[14:10 - 14:11] anteriormente,
[14:11 - 14:12] você percebeu agora
[14:12 - 14:13] e você fala,
[14:13 - 14:13] nossa, cara,
[14:13 - 14:14] que oportunidade,
[14:14 - 14:15] eu vou editar aqui
[14:15 - 14:16] e vou continuar.
[14:17 - 14:17] Quando eu faço
[14:17 - 14:18] uma campanha
[14:18 - 14:18] muito grande,
[14:19 - 14:19] eu vou perder
[14:19 - 14:21] muita flexibilidade ali.
[14:21 - 14:22] É aquela famosa
[14:22 - 14:23] lei da física,
[14:23 - 14:24] quanto maior o objeto,
[14:24 - 14:25] mais força,
[14:25 - 14:26] mais difícil
[14:26 - 14:27] é para você poder mover ele.
[14:28 - 14:29] quanto menor o objeto,
[14:29 - 14:30] bem mais fácil.
[14:31 - 14:31] Então,
[14:32 - 14:32] assim,
[14:32 - 14:33] é legal
[14:33 - 14:33] a gente trabalhar
[14:33 - 14:34] pensando nisso.
[14:35 - 14:35] Ah, Luiz,
[14:36 - 14:37] e como que eu poderia fazer?
[14:38 - 14:39] Eu vou mostrar
[14:39 - 14:39] para vocês
[14:39 - 14:41] nas próximas aulas
[14:41 - 14:42] de campanhas,
[14:42 - 14:43] mas eu gosto
[14:43 - 14:45] de marcar o contato
[14:45 - 14:46] em cada etapa
[14:46 - 14:46] que ele está.
[14:47 - 14:48] Então,
[14:48 - 14:49] na minha cabeça hoje,
[14:49 - 14:50] quando eu vou pensar
[14:50 - 14:50] numa campanha,
[14:51 - 14:52] eu não penso
[14:52 - 14:52] em uma campanha
[14:52 - 14:53] com quatro,
[14:53 - 14:53] cinco,
[14:53 - 14:54] seis e-mails.
[14:54 - 14:55] Eu penso
[14:55 - 14:56] em três campanhas
[14:56 - 14:57] com dois e-mails.
[14:58 - 14:58] Então,
[14:58 - 14:59] o custódio
[14:59 - 15:00] entrou na campanha
[15:00 - 15:00] hoje,
[15:01 - 15:02] ele recebe
[15:02 - 15:02] o e-mail um,
[15:03 - 15:04] amanhã ele recebe
[15:04 - 15:04] o e-mail dois,
[15:05 - 15:05] eu pego ele
[15:05 - 15:06] e mando ele
[15:06 - 15:07] para outra campanha.
[15:07 - 15:08] Aí lá,
[15:08 - 15:09] continua o e-mail três,
[15:09 - 15:10] o e-mail quatro.
[15:11 - 15:11] Assim, pessoal,
[15:11 - 15:12] enquanto eu estou
[15:12 - 15:13] nessa campanha
[15:13 - 15:14] que eu não entrei
[15:14 - 15:14] na outra,
[15:14 - 15:15] você pode mudar
[15:15 - 15:16] a outra vontade.
[15:17 - 15:17] Então, assim,
[15:18 - 15:19] sempre pensar nisso.
[15:20 - 15:21] vai marcando o contato
[15:21 - 15:22] em etapas,
[15:22 - 15:23] você pode pôr tag,
[15:24 - 15:25] você pode criar campo,
[15:25 - 15:26] cada um faz de um jeito,
[15:26 - 15:26] né?
[15:27 - 15:29] Mas sempre pensa assim,
[15:29 - 15:30] eu vou criar,
[15:30 - 15:31] eu vou pensar na campanha
[15:31 - 15:32] em pequenas partes
[15:32 - 15:34] e eu vou navegando
[15:34 - 15:35] essas pequenas partes
[15:35 - 15:36] até que chega
[15:36 - 15:37] na campanha cinco,
[15:37 - 15:38] lá, por exemplo,
[15:38 - 15:39] ela é o fim
[15:39 - 15:39] da minha campanha,
[15:39 - 15:40] entendeu?
[15:40 - 15:41] Então, assim,
[15:42 - 15:44] modelar a nossa cabeça
[15:44 - 15:45] para já pensar
[15:45 - 15:46] desse jeito.
[15:47 - 15:48] Vocês vão ganhar tempo,
[15:49 - 15:49] vocês vão ganhar
[15:49 - 15:51] flexibilidade,
[15:51 - 15:51] né?
[15:52 - 15:53] É lógico que vocês vão
[15:53 - 15:54] ter um trabalhinho a mais
[15:54 - 15:55] para poder montar
[15:55 - 15:56] tudo isso daí,
[15:56 - 15:58] não tem como negar isso,
[15:58 - 15:59] como fugir disso,
[15:59 - 15:59] né?
[16:00 - 16:02] Mas vai ser melhor
[16:02 - 16:04] para o futuro,
[16:04 - 16:07] para daqui a seis meses,
[16:07 - 16:08] para daqui a três meses
[16:08 - 16:09] que vocês precisarem
[16:09 - 16:10] remodelar a campanha,
[16:10 - 16:12] modificar a campanha,
[16:12 - 16:13] faz todo sentido.
[16:13 - 16:14] Até mesmo, né?
[16:14 - 16:15] A Sara vê.
[16:16 - 16:17] Às vezes entra um,
[16:17 - 16:19] dá um erro
[16:19 - 16:19] numa campanha,
[16:19 - 16:20] por exemplo,
[16:20 - 16:21] você olha,
[16:21 - 16:22] a campanha é gigante
[16:22 - 16:23] para identificar um erro,
[16:23 - 16:23] pessoal,
[16:23 - 16:25] é praticamente impossível.
[16:25 - 16:26] Ou é impossível,
[16:26 - 16:28] ou vai horas e horas
[16:28 - 16:29] e horas e horas ali
[16:29 - 16:31] que às vezes nem vocês têm,
[16:31 - 16:32] nem eu tenho,
[16:32 - 16:33] para poder gastar
[16:33 - 16:34] tudo aquilo de hora ali
[16:34 - 16:34] para poder resolver.
[16:35 - 16:37] se fossem unidades menores,
[16:37 - 16:38] campanhas menores,
[16:39 - 16:40] cada campanha fazendo
[16:40 - 16:40] menos coisas,
[16:41 - 16:43] ficaria muito mais flexível.
[16:43 - 16:44] Até porque, pessoal,
[16:44 - 16:45] acontece muito,
[16:46 - 16:46] e a gente vê isso aqui
[16:46 - 16:47] no dia a dia,
[16:48 - 16:49] de quando você pensa
[16:49 - 16:50] numa campanha,
[16:50 - 16:52] nem sempre a pessoa
[16:52 - 16:53] começa do começo.
[16:54 - 16:54] Às vezes,
[16:54 - 16:55] você já quer colocar
[16:55 - 16:56] o cara no meio
[16:56 - 16:56] da campanha.
[16:57 - 16:58] Tendo uma campanha só,
[16:59 - 16:59] não tem como fazer isso.
[17:00 - 17:01] Então, você tendo
[17:01 - 17:03] subcampanhas,
[17:03 - 17:04] vamos dizer assim,
[17:04 - 17:06] outras campanhas menores,
[17:06 - 17:07] você pode alterar
[17:07 - 17:08] o segmento,
[17:08 - 17:09] você pode pegar uma campanha
[17:09 - 17:10] e colocar o cara lá
[17:10 - 17:11] na etapa 3,
[17:11 - 17:11] por exemplo,
[17:12 - 17:12] já,
[17:12 - 17:14] para evitar a etapa 1 e 2,
[17:14 - 17:14] ele continuar.
[17:15 - 17:16] Então, assim,
[17:17 - 17:17] quando for pensar
[17:17 - 17:18] em campanha,
[17:19 - 17:19] vocês primeiro
[17:19 - 17:21] desenhem a campanha,
[17:21 - 17:22] escrevam ali
[17:22 - 17:23] as etapas da campanha
[17:23 - 17:25] e depois vocês pensam
[17:25 - 17:26] como que eu vou
[17:26 - 17:27] dividir isso aqui agora?
[17:28 - 17:29] Eu vou dividir por dia?
[17:29 - 17:29] Luiz,
[17:29 - 17:30] a minha campanha
[17:30 - 17:32] são sete dias.
[17:33 - 17:34] Então, sete dias,
[17:34 - 17:34] um dia,
[17:34 - 17:35] dois dias,
[17:35 - 17:35] três dias.
[17:36 - 17:37] Todo dia,
[17:37 - 17:38] você vai mandar e-mail.
[17:38 - 17:39] Eu optaria
[17:39 - 17:40] por sete campanhas.
[17:41 - 17:42] Cada dia,
[17:42 - 17:42] isso é uma campanha
[17:42 - 17:43] diferente.
[17:43 - 17:43] Entendeu?
[17:43 - 17:44] Eu falei para vocês,
[17:44 - 17:45] eu vou ter flexibilidade,
[17:46 - 17:47] eu posso pegar o custódio,
[17:47 - 17:47] por exemplo,
[17:47 - 17:48] e falar assim,
[17:48 - 17:48] nossa,
[17:48 - 17:49] eu tenho uma turma aqui,
[17:49 - 17:50] que eu acho que eu não
[17:50 - 17:51] preciso começar eles
[17:51 - 17:52] no primeiro aqui.
[17:53 - 17:54] Eu já posso colocar
[17:54 - 17:55] esses caras no terceiro dia.
[17:56 - 17:57] Porque o primeiro,
[17:57 - 17:57] o segundo,
[17:57 - 17:59] ele já fez com outro curso meu,
[17:59 - 17:59] por exemplo,
[17:59 - 18:00] então eu vou economizar
[18:00 - 18:01] o tempo deles aí,
[18:01 - 18:03] economizar o meu e o deles.
[18:04 - 18:04] Então,
[18:04 - 18:05] eu já monto a segmentação
[18:05 - 18:06] ali do dia três,
[18:07 - 18:08] para pegar quem está no dia três,
[18:08 - 18:09] também para pegar
[18:09 - 18:10] mais uma galera ali.
[18:10 - 18:10] E aí,
[18:10 - 18:12] todo mundo continua
[18:12 - 18:13] do três para frente.
[18:14 - 18:14] Então,
[18:14 - 18:14] assim,
[18:14 - 18:14] pessoal,
[18:14 - 18:17] modelar a sua cabeça,
[18:17 - 18:18] modelar a sua mente,
[18:18 - 18:19] o mindset,
[18:19 - 18:19] que o pessoal fala,
[18:20 - 18:23] para que você possa pensar em campanhas,
[18:24 - 18:26] em partes menores,
[18:26 - 18:29] justamente para ter flexibilidade.
[18:30 - 18:31] Alguém tem alguma dúvida,
[18:31 - 18:31] pergunta,
[18:31 - 18:33] colocação ou comentário?
[18:33 - 18:33] Fala lá.
[18:34 - 18:36] eu achei super interessante isso daí,
[18:36 - 18:37] Luiz,
[18:37 - 18:38] muito interessante mesmo.
[18:39 - 18:39] Se eu não me engano,
[18:40 - 18:42] eu já tinha visto algo parecido,
[18:42 - 18:45] naquela ferramenta lá no Lead Lovers,
[18:45 - 18:49] eles têm um processo lá que eles chamam máquina de alguma coisa,
[18:49 - 18:50] eu não lembro agora qual o nome.
[18:51 - 18:52] Se eu não me engano,
[18:52 - 18:54] eles trabalham parecido com isso daí que você disse.
[18:56 - 18:58] Pequenas automações.
[18:58 - 18:59] Pequenas automações.
[18:59 - 19:02] Você pode utilizar esse esquema de pequenas automações, né?
[19:03 - 19:04] E eu, na verdade,
[19:04 - 19:06] nunca tinha imaginado isso no Maltic, na verdade.
[19:06 - 19:07] Você falando aqui agora,
[19:07 - 19:09] eu casei as informações, as ideias,
[19:10 - 19:12] e vi que faz todo sentido, de fato,
[19:12 - 19:13] trabalhar dessa forma.
[19:14 - 19:15] É porque, assim,
[19:16 - 19:18] é por flexibilidade mesmo.
[19:19 - 19:19] Antigamente, Thiago,
[19:19 - 19:22] a gente montava coisa muito simples.
[19:23 - 19:25] Se você for puxar aí há três anos atrás,
[19:26 - 19:29] dificilmente você ia pôr uma integração no meio, né?
[19:30 - 19:32] Era bem mais amarrada a coisa, né?
[19:33 - 19:34] Então, acabava que, beleza,
[19:34 - 19:36] uma campanha grande, ela tem dia, né?
[19:37 - 19:39] Hoje, você percebe que, cara,
[19:39 - 19:40] muda o tempo todo.
[19:41 - 19:43] Muda porque muita gente não faz a lição de casa,
[19:43 - 19:45] já começa o negócio errado.
[19:45 - 19:47] Então, isso aí,
[19:47 - 19:48] isso eu posso evitar,
[19:48 - 19:50] se eu posso evitar melhor para mim,
[19:50 - 19:52] eu economizo o meu tempo, né?
[19:52 - 19:54] Quando a gente fala em produtividade, né?
[19:54 - 19:56] Uma das coisas da produtividade
[19:56 - 19:59] é você evitar a refação, né?
[19:59 - 20:02] É você evitar ter que refazer as coisas da hora, né?
[20:02 - 20:03] Então, você ganha tempo
[20:03 - 20:05] porque você fez uma vez só, né?
[20:05 - 20:07] E fez direitinho e funcionou.
[20:08 - 20:11] E também tem a questão do dinamismo da coisa, né?
[20:12 - 20:16] Você pensou na estratégia, montou a estratégia,
[20:16 - 20:17] só que na hora que você foi rodar ela,
[20:18 - 20:20] você percebeu que as coisas não...
[20:20 - 20:23] Ou não estavam tão legais assim, acontece, né?
[20:24 - 20:28] Ou então deu super certo e você quer continuar ali a comunicação.
[20:29 - 20:30] Entendeu ou não?
[20:30 - 20:35] Então, assim, é uma questão de você montar as suas automações,
[20:36 - 20:37] montar as suas campanhas,
[20:37 - 20:41] permitindo que elas sejam flexíveis e alteráveis,
[20:41 - 20:43] entendendo esse modo como áudio que funciona.
[20:44 - 20:48] Então, já que eu sei que é difícil eu ficar editando a campanha,
[20:48 - 20:50] então eu vou criar algumas campanhas.
[20:51 - 20:52] Enquanto o cara não entrar nela,
[20:52 - 20:55] eu posso modificar aquela campanha ali à vontade.
[20:55 - 20:56] Então, imagina que hoje,
[20:56 - 20:57] hoje entrou no dia 1,
[20:58 - 21:01] entrou numa campanha que vai mandar um e-mail hoje para o cara,
[21:01 - 21:02] vai marcar uma tag nele,
[21:02 - 21:04] vai mudar o estágio dele,
[21:04 - 21:07] vai esperar ali uma ou duas horas se ele respondeu ou não,
[21:07 - 21:08] vai mandar um WhatsApp para ele.
[21:09 - 21:10] A campanha faz isso.
[21:10 - 21:13] E no finalzinho, a última ação dela, o que que é?
[21:13 - 21:16] é mudar um valor de um campo
[21:16 - 21:19] que vai ser o que vai startar o cara em outra campanha.
[21:19 - 21:21] Ou aplicar uma tag nele.
[21:22 - 21:23] Campanha X, etapa 1.
[21:23 - 21:25] Campanha X, etapa 2, por exemplo.
[21:27 - 21:28] Aí, Tiago, eu vou lá e...
[21:28 - 21:31] E hoje eu penso, nossa, cara,
[21:31 - 21:34] eu acho que o dia amanhã
[21:34 - 21:36] eu vou fazer um pouco diferente.
[21:37 - 21:38] Eu acho que eu vou pôr mais um e-mail.
[21:39 - 21:40] Eu acho que eu vou...
[21:40 - 21:42] Está todo mundo na campanha de hoje ainda.
[21:42 - 21:43] Você está totalmente livre, cara,
[21:43 - 21:44] para você mudar a campanha de amanhã.
[21:45 - 21:47] Porque as pessoas não entraram nela ainda.
[21:47 - 21:48] Elas estão ainda na campanha de hoje.
[21:49 - 21:49] Entendendo?
[21:49 - 21:50] Então, isso aí, cara,
[21:50 - 21:52] é uma flexibilidade tão grande,
[21:52 - 21:53] tão grande,
[21:54 - 21:55] que vale muito a pena
[21:55 - 21:58] você ter ali diversas campanhas.
[21:58 - 21:58] Entendendo?
[21:59 - 22:01] Um tempo atrás, pessoal, a gente tinha
[22:01 - 22:03] uma série chamada
[22:03 - 22:05] 60 dias, Maltic.
[22:05 - 22:07] A gente vai voltar com ela,
[22:07 - 22:08] mas a gente vai voltar com 30.
[22:08 - 22:09] Porque mudou, né?
[22:09 - 22:11] A galera hoje não tem mais paciência
[22:11 - 22:12] de ficar nos 60.
[22:12 - 22:13] Mas assim,
[22:14 - 22:15] são 30 segmentos,
[22:15 - 22:16] 30 campanhas.
[22:17 - 22:17] Por quê?
[22:17 - 22:18] Porque
[22:18 - 22:20] tinha gente que falava assim,
[22:20 - 22:20] Luiz,
[22:21 - 22:22] eu recebi o e-mail 15
[22:22 - 22:24] e eu apaguei.
[22:24 - 22:25] Não tem como você mandar de novo?
[22:26 - 22:26] Eu ia lá,
[22:26 - 22:27] editava o contato,
[22:27 - 22:28] ele voltava para o 15
[22:28 - 22:29] e mandava o e-mail para ele.
[22:30 - 22:32] Tem uma parte de introdução ali
[22:32 - 22:34] que a gente acabava...
[22:35 - 22:36] Como é que eu vou dizer assim?
[22:37 - 22:38] Se o cara já estava
[22:38 - 22:39] algum tempo na minha base,
[22:39 - 22:40] eu mandava um outro e-mail
[22:40 - 22:42] para ele inicial
[22:42 - 22:43] e falava assim,
[22:43 - 22:44] Luiz, olha só,
[22:44 - 22:45] a gente começou um termo aqui,
[22:45 - 22:46] mas como você já tem
[22:46 - 22:47] um conhecimento do Maltic,
[22:47 - 22:49] eu vou começar com você
[22:49 - 22:50] a partir do dia 10.
[22:50 - 22:51] Então amanhã você vai receber
[22:51 - 22:52] o dia 10.
[22:52 - 22:53] Então amanhã o cara recebeu
[22:53 - 22:55] a partir do décimo dia.
[22:55 - 22:56] Por quê?
[22:56 - 22:57] Eu não vou mandar para ele
[22:57 - 22:58] 10 dias de coisa
[22:58 - 22:59] que ele já sabe, né?
[22:59 - 23:00] Ele provavelmente
[23:00 - 23:01] não ia ler ou não ia...
[23:01 - 23:02] Até porque o e-mail
[23:02 - 23:03] era grande, né?
[23:04 - 23:04] Então assim,
[23:05 - 23:07] se eu montasse uma campanha só,
[23:07 - 23:08] era 0% de chance
[23:08 - 23:09] de acontecer isso.
[23:10 - 23:10] Eu ia ter que pôr o cara
[23:10 - 23:11] na campanha
[23:11 - 23:12] e ele ia ter que receber.
[23:12 - 23:13] Não tem como se controlar
[23:13 - 23:13] isso daí,
[23:14 - 23:15] a campanha.
[23:15 - 23:16] Então, Thiago,
[23:16 - 23:18] você vai ter uma flexibilidade grande,
[23:18 - 23:19] as suas campanhas
[23:19 - 23:21] vai ter uma manutenção
[23:21 - 23:22] muito mais fácil,
[23:23 - 23:25] vocês vão ganhar tempo,
[23:26 - 23:28] vai ser mais fácil
[23:28 - 23:28] de debugar,
[23:29 - 23:30] encontrar um buraco ali,
[23:31 - 23:32] ou um problema,
[23:32 - 23:33] ou uma nova oportunidade
[23:33 - 23:34] de incrementar a campanha,
[23:35 - 23:37] e também pode até
[23:37 - 23:37] restartar a campanha
[23:37 - 23:38] com as pessoas, né?
[23:39 - 23:40] Você vai restartar o cara
[23:40 - 23:41] num ponto específico.
[23:42 - 23:43] Numa campanha do Maltic,
[23:43 - 23:43] uma campanha só
[23:43 - 23:44] que você faz tudo,
[23:44 - 23:45] você só pode restartar
[23:45 - 23:47] do começo, né?
[23:47 - 23:47] Então,
[23:47 - 23:48] nem sempre isso aí
[23:48 - 23:49] vai ser aplicável
[23:49 - 23:50] pra você.
[23:50 - 23:52] E é sempre bom
[23:52 - 23:53] ressaltar, né, gente?
[23:53 - 23:53] Luiz,
[23:53 - 23:54] eu quero montar uma só.
[23:54 - 23:55] Beleza,
[23:55 - 23:55] não tem problema.
[23:56 - 23:56] Só que eu acho
[23:56 - 23:57] que quando você for
[23:57 - 23:58] montar uma campanha só,
[23:59 - 23:59] você tem que estar
[23:59 - 24:00] muito certo
[24:00 - 24:00] do que você está fazendo.
[24:01 - 24:03] A chance de você
[24:03 - 24:04] modificar ela,
[24:04 - 24:05] corrigir o rumo ali,
[24:06 - 24:07] ter uma campanha só
[24:07 - 24:08] era um pouco mais complexa.
[24:09 - 24:10] Às vezes nem dá.
[24:10 - 24:12] Então é sempre bom
[24:12 - 24:12] ter essa cabeça,
[24:12 - 24:13] tá, gente?
[24:13 - 24:13] Assim,
[24:13 - 24:14] essa dica, né?
[24:14 - 24:16] Vai pensar em campanha?
[24:16 - 24:17] Pensa nela em partes.
[24:17 - 24:18] Primeiro,
[24:18 - 24:19] pensa na campanha.
[24:19 - 24:19] Pensa,
[24:19 - 24:20] escreve,
[24:20 - 24:20] anota.
[24:21 - 24:21] Ó,
[24:21 - 24:22] dia 1,
[24:22 - 24:22] vou mandar esse e-mail.
[24:23 - 24:24] Se ele não clicar no dia 1,
[24:24 - 24:25] eu vou mandar um SMS
[24:25 - 24:26] pra ele.
[24:26 - 24:28] Faz um organograma.
[24:29 - 24:30] Tem lá o Funeolíticos,
[24:30 - 24:30] que é legal
[24:30 - 24:31] pra você poder mexer.
[24:31 - 24:32] Tem o Miro,
[24:32 - 24:33] que também é legal
[24:33 - 24:34] pra você poder montar isso daí.
[24:35 - 24:36] Monta um mapa mental,
[24:37 - 24:37] qual que seja.
[24:37 - 24:39] Ou faz uma listinha
[24:39 - 24:40] escrita mesmo assim.
[24:40 - 24:42] Mas documenta,
[24:42 - 24:42] projeta.
[24:43 - 24:44] Depois que projetou,
[24:44 - 24:46] aí sim você vai abrir aqui
[24:46 - 24:47] e você vai ter
[24:47 - 24:50] a campanha.
[24:51 - 24:52] E por que eu falo pra você isso daí?
[24:52 - 24:53] Porque a própria campanha do Maltic,
[24:54 - 24:55] ela pede uma organização mínima.
[24:56 - 24:56] Por exemplo,
[24:57 - 24:58] não tem como você mandar um e-mail
[24:58 - 25:00] se você não tiver o e-mail salvo.
[25:01 - 25:03] Não tem como você verificar um segmento,
[25:03 - 25:04] ou fazer alguma coisa com o segmento,
[25:04 - 25:06] se você não tiver criado o segmento antes.
[25:06 - 25:06] Então, assim,
[25:06 - 25:07] a campanha do Maltic,
[25:07 - 25:09] ela já pede alguns pré-requisitos.
[25:10 - 25:12] Mas o principal pré-requisito aí
[25:12 - 25:14] é realmente você fazer
[25:14 - 25:16] o planejamento da sua campanha.
[25:17 - 25:18] Pessoal, beleza até aqui?
[25:20 - 25:21] Beleza.
[25:22 - 25:22] Aí, ó,
[25:22 - 25:23] vamos continuar aqui então.
[25:25 - 25:26] Na próxima aula,
[25:26 - 25:27] a gente vai ver as ações, né?
[25:27 - 25:28] Mas eu tenho mais coisa
[25:28 - 25:29] pra falar pra vocês aqui.
[25:30 - 25:31] Então, pessoal,
[25:31 - 25:33] antes de marcar o publicado,
[25:33 - 25:35] é importante que vocês
[25:35 - 25:36] reflitam sobre a campanha.
[25:36 - 25:38] E pra daí, sim, começar.
[25:39 - 25:41] E depois, né,
[25:41 - 25:43] que vocês pensarem nisso,
[25:43 - 25:44] também avalia.
[25:45 - 25:47] As pessoas vão entrar mais de uma vez.
[25:47 - 25:48] Um exemplo, Thiago,
[25:48 - 25:49] um cupom.
[25:50 - 25:51] Você pode falar assim,
[25:51 - 25:51] ó,
[25:51 - 25:53] eu dou um cupom de 20%
[25:53 - 25:56] pra quem entrar na minha base.
[25:56 - 25:56] Aqui, ó,
[25:56 - 25:58] eu tenho um campinho de data aqui, ó.
[25:58 - 26:02] desse dia 8 até dia 22.
[26:03 - 26:04] Então,
[26:04 - 26:05] eu montei uma campanha
[26:05 - 26:06] pra todo mundo
[26:06 - 26:07] que entrar na minha base,
[26:07 - 26:08] novos leads, né,
[26:08 - 26:09] a partir de agora.
[26:10 - 26:11] Criei um segmento lá
[26:11 - 26:13] pelo data identificado, né,
[26:13 - 26:13] pra poder ver
[26:13 - 26:14] quando que a pessoa,
[26:14 - 26:16] se a pessoa entrou mesmo agora,
[26:16 - 26:16] pra eu mandar isso aqui
[26:16 - 26:17] pra contato antigo.
[26:18 - 26:19] e vou falar assim, ó,
[26:19 - 26:20] não vai reiniciar.
[26:21 - 26:22] Quem passar por aqui,
[26:23 - 26:24] passou, né,
[26:24 - 26:25] vai passar uma vez só.
[26:26 - 26:27] Porque eu vou dar um desconto
[26:27 - 26:27] muito grande
[26:27 - 26:28] e esse desconto
[26:28 - 26:29] eu só vou dar uma vez.
[26:30 - 26:31] Nas próximas vezes,
[26:31 - 26:33] eu vou dar só 5% de desconto.
[26:33 - 26:34] 20% é só agora
[26:34 - 26:35] porque eu quero converter
[26:35 - 26:36] o cara agora.
[26:36 - 26:37] Tô pegando ele
[26:37 - 26:38] no embalo ali, né.
[26:39 - 26:39] Entendeu, Thiago?
[26:39 - 26:40] A opção de você não querer
[26:40 - 26:43] não querer repetir a campanha?
[26:44 - 26:47] Agora, tem aquele caso, né,
[26:47 - 26:47] de você falar assim,
[26:47 - 26:48] não, Luiz,
[26:48 - 26:50] toda vez que eu fizer um webinar,
[26:51 - 26:52] toda vez que eu fizer um webinar,
[26:52 - 26:53] eu quero mandar um e-mail
[26:53 - 26:54] pro cara com uma campanha,
[26:55 - 26:57] com um cupom de desconto.
[26:57 - 26:59] Então, se você faz um webinar
[26:59 - 26:59] por semana,
[26:59 - 27:00] teoricamente o cara vai passar
[27:00 - 27:02] por aqui uma vez por semana.
[27:02 - 27:02] Entendeu?
[27:03 - 27:04] Então, assim,
[27:04 - 27:07] vai da sua criatividade aí, né,
[27:07 - 27:08] vai do seu objetivo
[27:08 - 27:09] com a campanha,
[27:09 - 27:10] E é importante
[27:10 - 27:11] você ter uma noção, pessoal,
[27:11 - 27:13] que quando você publicar
[27:13 - 27:14] que marcar sim,
[27:15 - 27:16] você pode definir
[27:16 - 27:17] um horário
[27:17 - 27:18] pra começar isso daqui
[27:18 - 27:19] e uma hora pra acabar.
[27:21 - 27:21] Isso aqui, Thiago,
[27:22 - 27:23] também é muito usado,
[27:23 - 27:24] muito usado.
[27:24 - 27:25] Luiz, eu posso fazer
[27:25 - 27:26] uma campanha infinita?
[27:26 - 27:27] Pode,
[27:27 - 27:28] mas geralmente não é.
[27:29 - 27:30] Geralmente você define
[27:30 - 27:31] uma janela
[27:31 - 27:31] pra uma campanha.
[27:32 - 27:33] Então, a campanha
[27:33 - 27:34] do dia dos namorados,
[27:34 - 27:36] ela vai ser eficaz
[27:36 - 27:38] alguns dias antes
[27:38 - 27:39] do dia dos namorados
[27:39 - 27:40] até o dia dos namorados.
[27:41 - 27:42] Então, naquele dia
[27:42 - 27:44] passou o dia dos namorados,
[27:44 - 27:45] a campanha tem que parar.
[27:46 - 27:47] Por mais que entre
[27:47 - 27:48] contatos na campanha,
[27:48 - 27:49] por mais que entre
[27:49 - 27:50] pessoas no segmento,
[27:50 - 27:51] você tem que pôr um bloqueio ali.
[27:52 - 27:52] Você tem que falar assim,
[27:52 - 27:53] olha, vai vir até esse dia.
[27:54 - 27:54] Nesse dia acabou.
[27:55 - 27:55] Black Friday,
[27:56 - 27:57] vai vir até o Black Friday.
[27:57 - 27:57] Depois acabou.
[27:58 - 27:59] Então, é importante, pessoal,
[27:59 - 28:01] também no seu planejamento,
[28:02 - 28:03] verificar se a campanha
[28:03 - 28:04] tem uma data,
[28:04 - 28:05] uma hora pra começar,
[28:06 - 28:08] e verificar principalmente
[28:08 - 28:09] se uma campanha
[28:09 - 28:10] tem data e hora
[28:10 - 28:11] pra fechar.
[28:12 - 28:13] Agora que é meio de ano,
[28:13 - 28:14] o pessoal monta
[28:14 - 28:15] e-mail de Fez Junina.
[28:16 - 28:17] E eu sempre recebo
[28:17 - 28:18] em dezembro
[28:18 - 28:19] e-mail de Fez Junina,
[28:20 - 28:20] no meio do ano
[28:20 - 28:22] e-mail de Natal.
[28:22 - 28:22] Por quê?
[28:22 - 28:23] Porque o pessoal
[28:23 - 28:24] não configura uma janela.
[28:25 - 28:26] Luiz, eu vou montar
[28:26 - 28:26] uma campanha
[28:26 - 28:27] que é pro final do ano.
[28:27 - 28:29] Então, põe a janelinha
[28:29 - 28:29] de datas ali.
[28:30 - 28:30] Começa nesse dia
[28:30 - 28:31] e acaba nesse dia.
[28:32 - 28:34] Ah, mas depois
[28:34 - 28:35] vai mudar a data.
[28:35 - 28:37] Beleza, mas nessa rodada aqui,
[28:37 - 28:37] põe aqui.
[28:38 - 28:39] Depois que passou o prazo,
[28:39 - 28:40] você for configurar
[28:40 - 28:42] essa mesma campanha
[28:42 - 28:43] pra uma nova rodada
[28:43 - 28:44] aí de execução,
[28:44 - 28:45] você vem aqui
[28:45 - 28:45] e configura
[28:45 - 28:46] uma nova janela pra ela.
[28:47 - 28:48] Mas é sempre bom, tá, gente?
[28:48 - 28:48] É uma dica
[28:48 - 28:50] que eu sempre dou.
[28:50 - 28:52] Sempre tente trabalhar
[28:52 - 28:53] com a janela.
[28:54 - 28:55] A janela que eu digo assim,
[28:55 - 28:56] a data que ela começa,
[28:56 - 28:57] a data que ela termina.
[28:58 - 28:58] Beleza?
[28:58 - 28:59] Alguma dúvida aqui
[28:59 - 29:00] em relação à janela?
[29:02 - 29:03] Só uma pergunta.
[29:04 - 29:05] Se alguém já entrou
[29:05 - 29:06] na campanha
[29:06 - 29:08] e você para ela
[29:08 - 29:09] daqui.
[29:10 - 29:10] Aí ele para.
[29:11 - 29:12] Para no meio da campanha, né?
[29:12 - 29:13] Para no meio.
[29:14 - 29:15] E o que acontece?
[29:15 - 29:17] É boa pergunta, viu, Márcio?
[29:17 - 29:17] Porque, olha só,
[29:18 - 29:19] vamos supor
[29:19 - 29:21] que hoje,
[29:21 - 29:22] vamos supor,
[29:22 - 29:23] na segunda-feira
[29:23 - 29:24] o Márcio entrou na campanha
[29:24 - 29:26] e eu agendei um e-mail
[29:26 - 29:26] pra segunda,
[29:26 - 29:27] pra quarta e pra sexta.
[29:28 - 29:29] Então, ele entrou
[29:29 - 29:29] na segunda-feira.
[29:31 - 29:31] Aí,
[29:31 - 29:32] na quarta-feira,
[29:33 - 29:34] na terça-feira,
[29:34 - 29:34] eu fui lá
[29:34 - 29:35] e desabilitei a campanha.
[29:36 - 29:37] Então, ele entrou
[29:37 - 29:37] na segunda-feira,
[29:38 - 29:39] recebi um e-mail,
[29:39 - 29:40] na terça,
[29:40 - 29:40] eu cancelei,
[29:40 - 29:41] eu desisti.
[29:41 - 29:42] Fui lá e despublikei
[29:42 - 29:44] a campanha.
[29:44 - 29:45] O Maltic já deixou
[29:45 - 29:46] no esquema
[29:46 - 29:48] o e-mail do quarto
[29:48 - 29:48] e da sexta.
[29:49 - 29:49] Está marcadinho ali
[29:49 - 29:50] no tempo dele lá.
[29:50 - 29:51] Fica agendado.
[29:52 - 29:52] Só que,
[29:52 - 29:53] como eu desabilitei
[29:53 - 29:54] a campanha,
[29:54 - 29:55] ele não vai executar
[29:55 - 29:55] isso daí.
[29:56 - 29:56] Entendeu?
[29:57 - 29:57] Então,
[29:57 - 29:58] ele parou a execução.
[29:59 - 29:59] Aí,
[30:00 - 30:00] eu pergunto,
[30:00 - 30:01] na quinta-feira,
[30:02 - 30:03] eu vou e ligo
[30:03 - 30:04] a campanha de novo.
[30:05 - 30:05] Ele vai mandar
[30:05 - 30:06] o e-mail de quarta
[30:06 - 30:06] ou não?
[30:11 - 30:12] Alguém sabe?
[30:14 - 30:14] Ah,
[30:14 - 30:15] só vai mandar
[30:15 - 30:15] da sexta.
[30:17 - 30:18] Já passou?
[30:19 - 30:19] Ele manda.
[30:22 - 30:23] Manda da quarta?
[30:23 - 30:23] Não é?
[30:24 - 30:26] Se for relativo,
[30:26 - 30:27] ele manda.
[30:27 - 30:27] Entendeu ou não?
[30:28 - 30:29] Ele só não mandaria
[30:29 - 30:31] se você fixasse a data.
[30:33 - 30:33] Entendeu ou não?
[30:33 - 30:34] Então,
[30:34 - 30:35] é bom ficar atento,
[30:35 - 30:35] pessoal,
[30:35 - 30:35] porque,
[30:36 - 30:38] acho que foi ontem,
[30:38 - 30:39] anteontem,
[30:39 - 30:40] a Sara saiu já.
[30:40 - 30:41] Teve um cliente
[30:41 - 30:41] que aconteceu isso daí.
[30:42 - 30:43] Ele pausou uma campanha
[30:43 - 30:43] e a hora que ele ligou
[30:43 - 30:44] mandou tudo de novo pra ele.
[30:45 - 30:46] O Maltico pegou
[30:46 - 30:46] e disse,
[30:46 - 30:47] mandou o do dia,
[30:47 - 30:48] mandou o do dia anterior.
[30:49 - 30:50] Então, pessoal,
[30:50 - 30:51] fica muito atento,
[30:51 - 30:51] tá?
[30:51 - 30:52] Nessa questão aqui
[30:52 - 30:54] de você
[30:54 - 30:57] pausar a campanha.
[30:57 - 30:58] E eu recomendo
[30:58 - 30:59] que você,
[30:59 - 31:00] Aluísa,
[31:00 - 31:01] eu pausei a campanha.
[31:01 - 31:02] Lembra do esquema
[31:02 - 31:03] lá do
[31:03 - 31:05] modular?
[31:05 - 31:06] Vamos supor
[31:06 - 31:07] que ao invés
[31:07 - 31:07] de ter uma campanha
[31:07 - 31:08] que manda hoje,
[31:09 - 31:09] depois da manhã,
[31:09 - 31:09] depois da manhã,
[31:10 - 31:12] eu crio três campanhas.
[31:13 - 31:14] Então,
[31:14 - 31:15] eu poderia pausar essa,
[31:15 - 31:16] despausar as outras.
[31:17 - 31:17] Então,
[31:18 - 31:18] eu poderia pausar
[31:18 - 31:19] a primeira campanha
[31:19 - 31:20] pra que ela não
[31:20 - 31:21] mexesse mais em ninguém novo,
[31:22 - 31:23] mas as outras continuassem
[31:23 - 31:24] mandando pra quem
[31:24 - 31:25] já tinha entrado.
[31:26 - 31:26] Então,
[31:26 - 31:27] lembra da flexibilidade?
[31:28 - 31:29] Fica mais flexível, né?
[31:30 - 31:30] Então,
[31:30 - 31:31] até nessas casas
[31:31 - 31:31] que o Márcio falou, né?
[31:31 - 31:32] Ah, Aluísa,
[31:32 - 31:33] quinta-feira eu agendei.
[31:34 - 31:35] Eu poderia
[31:35 - 31:35] só agendar,
[31:36 - 31:37] só habilitar,
[31:37 - 31:38] só publicar
[31:38 - 31:39] a campanha da sexta
[31:39 - 31:40] pra rodar
[31:40 - 31:41] pra quem tava nela já.
[31:41 - 31:43] A campanha da segunda
[31:43 - 31:43] e da quarta
[31:43 - 31:44] e eu poderia
[31:44 - 31:45] deixar desabilitar de novo.
[31:46 - 31:46] Então,
[31:46 - 31:46] eu não quero que ninguém
[31:46 - 31:47] mais entre,
[31:47 - 31:48] mas quem já entrou,
[31:48 - 31:49] eu quero que rode, né?
[31:50 - 31:51] Montando campanhas
[31:51 - 31:52] independentes,
[31:52 - 31:53] você consegue fazer isso daí.
[31:54 - 31:55] Beleza, pessoal?
[31:55 - 31:55] Essa questão aqui?
[31:57 - 31:58] Tá aí um ponto,
[31:58 - 31:59] um ponto legal, né?
[31:59 - 32:00] De fazer.
[32:01 - 32:02] Então, vamos lá.
[32:02 - 32:03] Vamos abrir aqui
[32:03 - 32:04] o editor da campanha.
[32:05 - 32:05] Então,
[32:05 - 32:06] depois que você preencheu
[32:06 - 32:07] o que você precisa preencher,
[32:08 - 32:08] né?
[32:08 - 32:09] Você descreveu a campanha,
[32:09 - 32:10] colocou o nome,
[32:10 - 32:11] falou que todo mundo
[32:11 - 32:12] pode coisar.
[32:12 - 32:13] Aí, pessoal,
[32:13 - 32:13] o que eu recomendo?
[32:13 - 32:15] Deixa sempre despublicado.
[32:17 - 32:18] Você só vai publicar a campanha
[32:18 - 32:20] no dia que tiver certeza
[32:20 - 32:22] que a luz está pronta,
[32:22 - 32:23] 100% pronta.
[32:23 - 32:24] Verifiquei os e-mails,
[32:25 - 32:26] verifiquei tudo,
[32:26 - 32:26] tudo certinho.
[32:27 - 32:28] Então, nesse dia,
[32:28 - 32:29] você vai vir aqui
[32:29 - 32:29] e vai marcar assim.
[32:30 - 32:31] Até esse dia, pessoal,
[32:32 - 32:33] não marca esse não aqui.
[32:34 - 32:34] Por quê?
[32:34 - 32:35] Porque aqui, ó,
[32:36 - 32:38] aqui tem uma pegadinha, né?
[32:38 - 32:40] Eu posso usar
[32:40 - 32:41] duas origens
[32:41 - 32:42] pra uma campanha.
[32:42 - 32:43] Um formulário,
[32:43 - 32:44] lembra da aula
[32:44 - 32:45] do formulário
[32:45 - 32:45] que eu falei
[32:45 - 32:46] que tem um formulário
[32:46 - 32:46] de campanha?
[32:47 - 32:48] Assim que a pessoa
[32:48 - 32:49] preenche o formulário,
[32:49 - 32:49] ela já é
[32:49 - 32:51] injetada
[32:51 - 32:52] na campanha direto.
[32:53 - 32:54] E eu tenho o segmento.
[32:55 - 32:55] Então,
[32:56 - 32:56] eu vou aplicar
[32:56 - 32:58] uma tag no contato
[32:58 - 32:59] ou eu vou fazer
[32:59 - 32:59] um filtro.
[33:00 - 33:00] Assim que a pessoa
[33:00 - 33:02] entrar nesse segmento,
[33:02 - 33:03] ela também vai poder
[33:03 - 33:04] entrar aqui nessa campanha.
[33:04 - 33:05] Eu posso ter várias
[33:05 - 33:06] campanhas
[33:06 - 33:08] usando o mesmo segmento, né?
[33:09 - 33:09] Então,
[33:09 - 33:10] se a pessoa entrou
[33:10 - 33:11] no segmento,
[33:11 - 33:12] entraria em todas
[33:12 - 33:13] as campanhas,
[33:13 - 33:14] se a pessoa
[33:14 - 33:16] sair desse segmento,
[33:16 - 33:16] ela sai
[33:16 - 33:18] das outras campanhas.
[33:19 - 33:19] Só que tem um truque
[33:19 - 33:20] aqui, pessoal.
[33:20 - 33:21] Eu vejo muita gente
[33:21 - 33:22] fazer o seguinte,
[33:23 - 33:23] deixar aqui
[33:23 - 33:24] como publicado,
[33:26 - 33:26] vem aqui
[33:26 - 33:28] e monta aqui, ó.
[33:28 - 33:28] Monta aqui,
[33:29 - 33:29] pega um segmento
[33:29 - 33:31] qualquer, né?
[33:31 - 33:32] E começa a montar
[33:32 - 33:32] ali a campanha.
[33:32 - 33:33] Então, vem aqui,
[33:33 - 33:34] escolhe lá um segmento,
[33:35 - 33:36] contatos do Webner.
[33:37 - 33:38] A campanha
[33:38 - 33:39] está publicada.
[33:39 - 33:40] Vem aqui
[33:40 - 33:40] e fala assim,
[33:40 - 33:41] ah, Luiz,
[33:41 - 33:42] eu acho que eu vou mandar
[33:42 - 33:42] um e-mail aqui
[33:42 - 33:43] de boas-vindas.
[33:44 - 33:45] E fecha,
[33:45 - 33:46] salva.
[33:46 - 33:46] O que acontece,
[33:47 - 33:47] pessoal?
[33:47 - 33:48] Vai todo mundo
[33:48 - 33:49] entrar nessa campanha aí,
[33:49 - 33:50] porque ela está ligada,
[33:51 - 33:51] e só vai receber
[33:51 - 33:52] aquele e-mail.
[33:53 - 33:54] Aí acontece
[33:54 - 33:55] o caso clássico, né?
[33:55 - 33:55] Aí eu venho aqui,
[33:55 - 33:56] eu edito
[33:56 - 33:57] e mando mais um e-mail.
[33:58 - 33:59] E aí eu chamo
[33:59 - 33:59] no suporte.
[33:59 - 34:00] Fala, Luiz,
[34:00 - 34:00] minha campanha
[34:00 - 34:01] não está funcionando.
[34:02 - 34:04] está funcionando,
[34:04 - 34:04] eu entrei,
[34:04 - 34:05] eu recebi os dois e-mails.
[34:06 - 34:07] Não, mas tem uma galera
[34:07 - 34:08] que não recebeu o e-mail.
[34:08 - 34:08] Por quê, pessoal?
[34:09 - 34:10] Porque quando a pessoa
[34:10 - 34:11] entrou na campanha,
[34:12 - 34:13] só tinha um e-mail.
[34:14 - 34:15] Então,
[34:15 - 34:16] aquele segundo e-mail ali
[34:16 - 34:17] que você colocou
[34:17 - 34:18] vai ser só
[34:18 - 34:18] para quem entrar
[34:18 - 34:19] agora na campanha.
[34:20 - 34:21] Pegaram essa parte aqui,
[34:21 - 34:21] pessoal?
[34:23 - 34:26] Essa pegadinha aqui?
[34:26 - 34:26] Então,
[34:27 - 34:28] evitar, tá?
[34:28 - 34:28] De deixar
[34:28 - 34:29] a campanha
[34:29 - 34:31] publicada, tá bom?
[34:31 - 34:32] Só publicar mesmo
[34:32 - 34:34] quando tiver 100%
[34:34 - 34:34] certo ali,
[34:35 - 34:35] quando você tiver
[34:35 - 34:37] realmente certeza
[34:37 - 34:38] do que você está fazendo.
[34:39 - 34:40] Alguma pergunta
[34:40 - 34:41] em relação a isso daí?
[34:42 - 34:43] Deixa eu remover aqui.
[34:45 - 34:46] Outro ponto, pessoal,
[34:46 - 34:48] que é importante aqui,
[34:48 - 34:49] na campanha aqui,
[34:49 - 34:50] é em relação
[34:50 - 34:50] à fonte.
[34:51 - 34:52] Por que eu não sou
[34:52 - 34:53] partidário
[34:53 - 34:54] do formulário
[34:54 - 34:54] de campanha?
[34:55 - 34:55] Porque às vezes
[34:55 - 34:56] você vai montar
[34:56 - 34:56] uma campanha
[34:56 - 34:58] com quem vai se inscrever.
[34:59 - 35:00] e às vezes
[35:00 - 35:00] você quer pegar
[35:00 - 35:01] a mesma campanha
[35:01 - 35:02] e mandar
[35:02 - 35:03] também
[35:03 - 35:03] para quem
[35:03 - 35:04] já é escrito.
[35:05 - 35:05] Então,
[35:06 - 35:06] se eu usar
[35:06 - 35:07] um formulário
[35:07 - 35:08] de campanha,
[35:08 - 35:08] a opção
[35:08 - 35:09] que eu tenho
[35:09 - 35:10] é encaminhar
[35:10 - 35:11] todo mundo
[35:11 - 35:11] para a landing page
[35:11 - 35:12] e fazer o cara
[35:12 - 35:13] preencher o formulário
[35:13 - 35:14] para daí
[35:14 - 35:15] ele entrar aqui.
[35:16 - 35:17] Quando eu uso
[35:17 - 35:17] o segmento,
[35:17 - 35:17] não.
[35:17 - 35:18] Eu posso criar
[35:18 - 35:19] um segmento
[35:19 - 35:20] que fala assim,
[35:20 - 35:20] ó,
[35:20 - 35:21] pega todo mundo
[35:21 - 35:22] que tem a tag webinar,
[35:22 - 35:23] por exemplo.
[35:23 - 35:23] Vou pegar aqui, ó,
[35:23 - 35:25] contatos do webinar.
[35:25 - 35:26] Todo mundo
[35:26 - 35:27] tem a tag webinar.
[35:28 - 35:28] E aí,
[35:29 - 35:30] quem se inscrever
[35:30 - 35:31] agora e receber
[35:31 - 35:32] a tag vai entrar
[35:32 - 35:33] e quem já está
[35:33 - 35:34] na minha base
[35:34 - 35:35] e já tem essa tag
[35:35 - 35:37] também vai entrar.
[35:37 - 35:37] Então,
[35:37 - 35:38] eu consigo atender
[35:38 - 35:39] os dois públicos.
[35:39 - 35:39] Entendendo?
[35:40 - 35:40] Então,
[35:40 - 35:41] quem preencher
[35:41 - 35:41] agora o form
[35:41 - 35:42] vai ganhar a tag
[35:42 - 35:43] e vai entrar
[35:43 - 35:43] na campanha.
[35:44 - 35:44] Quem já está
[35:44 - 35:44] na base
[35:44 - 35:45] e tem a tag
[35:45 - 35:46] também vai entrar
[35:46 - 35:46] na campanha.
[35:48 - 35:48] Pegaram aqui,
[35:48 - 35:48] pessoal,
[35:48 - 35:49] essa parte aqui?
[35:51 - 35:51] da origem
[35:51 - 35:52] da campanha?
[35:55 - 35:56] Alguma pergunta aí?
[35:59 - 35:59] Agora,
[35:59 - 36:00] quando eu uso
[36:00 - 36:01] o formulário,
[36:01 - 36:02] já não é assim,
[36:03 - 36:03] né?
[36:04 - 36:04] Então,
[36:04 - 36:05] o formulário,
[36:05 - 36:06] a única maneira
[36:06 - 36:06] que eu tenho
[36:06 - 36:08] de fazer a pessoa
[36:08 - 36:09] entrar na campanha
[36:09 - 36:10] é justamente
[36:10 - 36:11] ir lá e pedir
[36:11 - 36:11] para ela
[36:11 - 36:11] preencher
[36:11 - 36:12] esse formulário aqui.
[36:13 - 36:13] Isso aqui também
[36:13 - 36:14] é uma questão
[36:14 - 36:15] lá da estratégia.
[36:15 - 36:16] Lembra de você
[36:16 - 36:17] pensar na campanha?
[36:18 - 36:19] Essa campanha
[36:19 - 36:19] aqui é para quem?
[36:20 - 36:21] é só para novos
[36:21 - 36:22] contatos?
[36:22 - 36:22] Aí,
[36:23 - 36:23] até tudo bem
[36:23 - 36:24] você usar
[36:24 - 36:25] um formulário
[36:25 - 36:25] de campanha
[36:25 - 36:26] e usar ele
[36:26 - 36:27] aqui na campanha.
[36:27 - 36:27] Aí,
[36:27 - 36:27] tudo bem,
[36:27 - 36:28] se for só
[36:28 - 36:29] para novos
[36:29 - 36:29] contatos.
[36:30 - 36:30] Ah,
[36:30 - 36:30] não,
[36:30 - 36:30] Luiz,
[36:30 - 36:31] aqui vai ser um mistão.
[36:31 - 36:33] Aqui eu vou fazer
[36:33 - 36:33] uma campanha
[36:33 - 36:34] para a minha base
[36:34 - 36:35] e eu vou fazer
[36:35 - 36:36] também uma campanha
[36:36 - 36:37] de redes sociais.
[36:37 - 36:37] Então,
[36:37 - 36:37] vai vir gente
[36:37 - 36:38] que eu tenho
[36:38 - 36:38] e gente
[36:38 - 36:39] que eu não tenho.
[36:39 - 36:40] Já recomendo
[36:40 - 36:41] que vocês usem
[36:41 - 36:42] o segmento,
[36:42 - 36:42] né?
[36:43 - 36:43] Aí,
[36:43 - 36:44] fica mais flexível
[36:44 - 36:45] para vocês.
[36:45 - 36:46] Beleza?
[36:46 - 36:46] Aqui,
[36:46 - 36:46] pessoal,
[36:47 - 36:48] essa parte
[36:48 - 36:48] que é do início
[36:48 - 36:49] da campanha?
[36:49 - 36:52] Estou com uma dúvida
[36:52 - 36:53] aqui,
[36:53 - 36:53] Luiz.
[36:53 - 36:54] O Zeca,
[36:54 - 36:54] entrei aqui.
[36:55 - 36:55] E Zeca?
[36:56 - 36:56] Tudo bom?
[36:57 - 36:57] Beleza.
[36:58 - 36:59] Eu tenho
[36:59 - 37:00] ajustado cada vez
[37:00 - 37:01] mais as minhas
[37:01 - 37:02] campanhas aqui,
[37:02 - 37:02] não são mais
[37:02 - 37:03] pequenininhas,
[37:03 - 37:04] já tomaram
[37:04 - 37:04] um corpinho
[37:04 - 37:06] e eu tenho
[37:06 - 37:06] essa dúvida
[37:06 - 37:07] do exemplo
[37:07 - 37:08] anterior.
[37:08 - 37:08] Como que eu
[37:08 - 37:09] atribuo a tag
[37:09 - 37:11] no formulário?
[37:12 - 37:13] Só por campanha,
[37:13 - 37:13] né?
[37:13 - 37:13] Porque o formulário
[37:13 - 37:15] não tem na action
[37:15 - 37:15] de tag,
[37:15 - 37:16] ele tem action
[37:16 - 37:18] de segmento.
[37:18 - 37:20] O form
[37:20 - 37:22] de campanha,
[37:22 - 37:22] né?
[37:23 - 37:23] O form
[37:23 - 37:24] de campanha.
[37:24 - 37:25] O form
[37:25 - 37:25] autônomo,
[37:25 - 37:26] ele tem
[37:26 - 37:27] várias opções
[37:27 - 37:27] lá.
[37:29 - 37:29] Aqui,
[37:29 - 37:30] eu vou criar
[37:30 - 37:30] um form
[37:30 - 37:30] autônomo.
[37:32 - 37:33] O de campanha,
[37:33 - 37:34] ele é bem limitado
[37:34 - 37:34] aqui,
[37:34 - 37:35] olha lá.
[37:35 - 37:36] É curtinho,
[37:36 - 37:36] isso mesmo.
[37:37 - 37:37] Agora,
[37:37 - 37:38] quando você escolhe
[37:38 - 37:39] um autônomo,
[37:39 - 37:40] ele te dá
[37:40 - 37:40] mais opções.
[37:41 - 37:41] Aqui,
[37:42 - 37:43] olha lá,
[37:43 - 37:44] alterar a etiqueta
[37:44 - 37:45] do contato,
[37:45 - 37:47] tá certo.
[37:47 - 37:48] Eu faço um autônomo,
[37:48 - 37:49] jogo ele
[37:49 - 37:50] para a etiqueta,
[37:50 - 37:51] aí já cai no segmento
[37:51 - 37:53] e engata a campanha.
[37:53 - 37:54] Nossa,
[37:54 - 37:54] maravilhoso.
[37:54 - 37:55] Às vezes,
[37:55 - 37:55] eu quero,
[37:55 - 37:56] numa campanha,
[37:56 - 37:57] colocar uma parte
[37:57 - 37:58] da base que eu já tenho,
[37:59 - 38:00] mas eu também quero
[38:00 - 38:00] que quem entrar ali
[38:00 - 38:01] também faça parte
[38:01 - 38:02] dessa campanha.
[38:02 - 38:03] E aí,
[38:03 - 38:04] eu uso a etiqueta
[38:04 - 38:04] como controle,
[38:04 - 38:04] né?
[38:05 - 38:05] Então,
[38:05 - 38:06] esse cara vai receber
[38:06 - 38:07] o mesmo controle
[38:07 - 38:08] que os outros já têm.
[38:09 - 38:10] E é esse controle
[38:10 - 38:10] que faz ele entrar
[38:10 - 38:11] na campanha.
[38:12 - 38:12] Show.
[38:12 - 38:14] Matou mesmo a dúvida
[38:14 - 38:14] aqui.
[38:14 - 38:15] Valeu,
[38:15 - 38:15] valeu.
[38:15 - 38:16] Porque senão
[38:16 - 38:17] eu tenho que fazer
[38:17 - 38:17] aquele caminho,
[38:17 - 38:17] né?
[38:17 - 38:18] Eu tenho que mandar
[38:18 - 38:19] um e-mail para o cara
[38:19 - 38:20] entrar na minha landing page
[38:20 - 38:22] para poder fazer
[38:22 - 38:23] parte da campanha.
[38:23 - 38:24] A gente conversou,
[38:24 - 38:25] acho que foi na aula retrasada,
[38:25 - 38:25] não sei,
[38:25 - 38:26] na aula passada,
[38:26 - 38:27] que o povo não curte.
[38:28 - 38:29] Até a Rosa
[38:29 - 38:30] não está aqui hoje,
[38:30 - 38:30] a Rosa falou,
[38:30 - 38:31] mas Luiz,
[38:31 - 38:31] eu já tenho o cara
[38:31 - 38:32] na base.
[38:33 - 38:34] Eu vou fazer ele de novo
[38:34 - 38:34] com o formulário?
[38:35 - 38:36] Um clique só,
[38:36 - 38:37] o cara está dentro
[38:37 - 38:37] e já era.
[38:37 - 38:38] Já era.
[38:38 - 38:38] Legal.
[38:39 - 38:39] Então,
[38:39 - 38:40] assim,
[38:40 - 38:40] aqui,
[38:40 - 38:40] pessoal,
[38:40 - 38:41] é uma,
[38:41 - 38:43] é uma maneira
[38:43 - 38:44] de você pensar a campanha.
[38:45 - 38:45] E é importante
[38:45 - 38:47] desde o começo
[38:47 - 38:47] pensar isso aqui
[38:47 - 38:48] para não começar errado.
[38:49 - 38:49] Porque eu falei,
[38:49 - 38:50] Luiz,
[38:50 - 38:50] é uma campanha
[38:50 - 38:51] que ela é exclusivamente
[38:51 - 38:53] para novos contatos.
[38:53 - 38:54] Imagina só,
[38:54 - 38:54] pessoal,
[38:54 - 38:55] uma campanha
[38:55 - 38:56] de formulário
[38:56 - 38:56] de contato,
[38:56 - 38:57] por exemplo.
[38:58 - 38:58] Beleza,
[38:58 - 38:59] você marcar aqui.
[39:00 - 39:00] Uma campanha
[39:00 - 39:01] de um e-book
[39:01 - 39:02] para receber o e-book.
[39:03 - 39:03] Beleza também
[39:03 - 39:04] você pôr
[39:04 - 39:04] um formulário
[39:04 - 39:05] de campanha.
[39:05 - 39:06] Porque daí vai ter que,
[39:06 - 39:07] a não ser que você
[39:07 - 39:07] que você queira mandar
[39:07 - 39:08] o e-book para a base,
[39:08 - 39:08] né?
[39:09 - 39:09] Mas daí você,
[39:09 - 39:10] é preferível
[39:10 - 39:11] você monta uma outra campanha,
[39:11 - 39:12] monta um outro e-mail, né?
[39:13 - 39:14] Mas aí tudo bem, né?
[39:14 - 39:14] Fazer esse caminho.
[39:15 - 39:17] Mas quando você quer misturar,
[39:17 - 39:18] não tem jeito,
[39:18 - 39:19] tem que ser o segmento.
[39:19 - 39:20] Você aplica um filtro,
[39:21 - 39:22] já põe uma galera ali,
[39:23 - 39:24] e quando a pessoa
[39:24 - 39:25] preencheu o formulário,
[39:26 - 39:27] ela também vai entrar
[39:27 - 39:28] ali nesse mesmo segmento
[39:28 - 39:29] e vai entrar
[39:29 - 39:29] na mesma campanha.
[39:31 - 39:32] Alguma dúvida aqui, pessoal?
[39:32 - 39:33] Nessa parte aqui
[39:33 - 39:36] da fonte aqui
[39:36 - 39:36] do contato?
[39:39 - 39:40] Deixa eu voltar aqui.
[39:41 - 39:43] Um outro ponto interessante
[39:43 - 39:43] aqui, pessoal,
[39:44 - 39:44] nessa,
[39:45 - 39:46] nas campanhas, né?
[39:46 - 39:47] O Malte
[39:47 - 39:47] tem uma opção aqui,
[39:47 - 39:48] ó,
[39:48 - 39:48] de clonar.
[39:49 - 39:49] Então,
[39:49 - 39:50] fui lá,
[39:50 - 39:51] montei a minha campanha,
[39:51 - 39:52] né?
[39:52 - 39:53] Já desenvolvi ela
[39:53 - 39:55] bonitamente aqui, né?
[39:55 - 39:56] Mandei a mensagem
[39:56 - 39:57] para ela aqui, ó.
[39:58 - 39:59] O Zeca faz
[39:59 - 40:00] campanha bonita lá, né,
[40:00 - 40:00] Zeca?
[40:00 - 40:01] Uma lógica dele.
[40:02 - 40:03] Melhorando,
[40:03 - 40:03] melhorando.
[40:04 - 40:05] O Zeca perdeu
[40:05 - 40:06] o comecinho da aula,
[40:06 - 40:06] o que eu falo
[40:06 - 40:07] para o pessoal
[40:07 - 40:08] poder quebrar
[40:08 - 40:09] a campanha em partes.
[40:10 - 40:11] Porque a hora
[40:11 - 40:12] que trava uma parte,
[40:12 - 40:12] até fica mais fácil
[40:12 - 40:13] para identificar
[40:13 - 40:14] que parte que travou,
[40:15 - 40:16] ou caso você queira
[40:16 - 40:17] modificar alguma coisa,
[40:17 - 40:18] fica mais flexível
[40:18 - 40:19] também para quem
[40:19 - 40:20] já está na campanha,
[40:20 - 40:21] entendeu?
[40:21 - 40:22] Boa.
[40:23 - 40:23] Aí, pessoal,
[40:23 - 40:24] aqui no clonar,
[40:24 - 40:25] o que acontece?
[40:25 - 40:27] Ele vai clonar tudo, né?
[40:27 - 40:28] O problema
[40:28 - 40:29] é que, assim,
[40:29 - 40:30] Ah, Luiz,
[40:30 - 40:31] eu mando o e-mail
[40:31 - 40:32] nessa campanha aqui,
[40:32 - 40:33] eu mando o e-mail 25.
[40:34 - 40:34] No clone,
[40:35 - 40:36] ele vai mandar
[40:36 - 40:38] o 25 também, né?
[40:38 - 40:38] Então,
[40:38 - 40:39] tem que ficar atento
[40:39 - 40:39] com isso.
[40:40 - 40:40] O que eu vejo
[40:40 - 40:41] de problema
[40:41 - 40:42] com o clonar,
[40:42 - 40:43] e tem sempre,
[40:44 - 40:45] é que o pessoal clona,
[40:45 - 40:45] e entenda assim,
[40:45 - 40:46] pessoal,
[40:46 - 40:46] o Malte
[40:46 - 40:47] vai controlar
[40:47 - 40:48] a participação
[40:48 - 40:49] numa campanha,
[40:49 - 40:51] não pelo nome dela,
[40:51 - 40:52] mas pelo ID dela,
[40:52 - 40:53] que é esse número aqui, ó.
[40:54 - 40:54] Então,
[40:54 - 40:55] se eu tenho agora
[40:55 - 40:55] mil leads
[40:55 - 40:56] nessa campanha aqui,
[40:56 - 40:57] o Zeca tem mil leads
[40:57 - 40:58] na campanha aqui,
[40:58 - 40:59] ele vem aqui e clona.
[41:01 - 41:02] Ele clona e publica.
[41:03 - 41:04] O que vai acontecer?
[41:05 - 41:06] Eu vou ter duas campanhas
[41:06 - 41:07] iguais, praticamente,
[41:07 - 41:07] aqui, né?
[41:08 - 41:09] O que vai acontecer aqui?
[41:10 - 41:10] Essa campanha aqui,
[41:10 - 41:11] a nova,
[41:11 - 41:12] que é a campanha 5,
[41:12 - 41:13] ela começa do zero.
[41:14 - 41:15] Então,
[41:15 - 41:15] como ela busca
[41:15 - 41:16] o mesmo segmento,
[41:17 - 41:17] ela é um clone,
[41:17 - 41:19] ela manda os mesmos e-mails,
[41:19 - 41:20] a campanha vai começar
[41:20 - 41:21] de novo pra todo mundo.
[41:22 - 41:22] Isso aqui, pessoal,
[41:23 - 41:23] chove
[41:23 - 41:26] desses casos
[41:26 - 41:26] aqui no suporte.
[41:27 - 41:27] Nossa,
[41:27 - 41:27] Luiz,
[41:27 - 41:29] eu clonei uma campanha
[41:29 - 41:30] e tá repetindo os e-mails.
[41:31 - 41:31] Eu sempre,
[41:31 - 41:31] cara,
[41:31 - 41:31] você clonou,
[41:32 - 41:32] né?
[41:32 - 41:33] Então,
[41:33 - 41:34] ela é igual, né?
[41:35 - 41:35] E aí,
[41:35 - 41:36] só que eu entendo
[41:36 - 41:37] que pra essa campanha 4 aqui,
[41:38 - 41:39] as pessoas estão no fim já,
[41:39 - 41:40] ela já acabou.
[41:40 - 41:41] Pra esse clone
[41:41 - 41:42] que tem um ID novo,
[41:42 - 41:43] a campanha tá no começo
[41:43 - 41:44] pra galera.
[41:44 - 41:45] Ele vai fazer direitinho,
[41:45 - 41:46] golzinho de novo.
[41:47 - 41:47] Então,
[41:47 - 41:48] fica muito atento, pessoal,
[41:48 - 41:49] pra quando fazer um clone
[41:49 - 41:50] de campanha,
[41:51 - 41:52] deixar desabilitado,
[41:52 - 41:53] né?
[41:53 - 41:54] Porque é um ID novo,
[41:55 - 41:56] é um novo item.
[41:56 - 41:57] O malte começa
[41:57 - 41:58] do zero.
[41:59 - 42:00] Pegou aqui,
[42:00 - 42:00] Tiago?
[42:00 - 42:01] Pegou também,
[42:01 - 42:02] ou Adonis?
[42:03 - 42:04] Essa parte
[42:04 - 42:05] de fazer o clone?
[42:05 - 42:06] Peguei, peguei, peguei.
[42:06 - 42:06] Peguei, sim.
[42:07 - 42:07] Porque isso aí acontece...
[42:07 - 42:09] Deixar despublicado,
[42:09 - 42:11] trocar segmento, né?
[42:11 - 42:12] Troca tudo, isso.
[42:13 - 42:15] E depois publicar de novo.
[42:15 - 42:16] É, cara,
[42:16 - 42:17] o que acontece
[42:17 - 42:18] disso aí, cara,
[42:18 - 42:19] no dia a dia aqui,
[42:19 - 42:20] a gente fica...
[42:20 - 42:21] E é mesmo, né?
[42:21 - 42:21] Porque, assim,
[42:21 - 42:22] é um ID novo, né?
[42:22 - 42:22] Então,
[42:22 - 42:24] vocês têm que ter essa noção aí, tá?
[42:24 - 42:26] Mesmo sendo um clone,
[42:26 - 42:27] o Maltico não sabe
[42:27 - 42:28] que o Zeca passou
[42:28 - 42:29] pela campanha 4.
[42:30 - 42:31] Na campanha 5,
[42:31 - 42:32] o Zeca não passou ainda.
[42:32 - 42:33] Ele vai mandar tudo de novo.
[42:34 - 42:35] Aí...
[42:35 - 42:35] É aquela história, né?
[42:36 - 42:37] de arquivo,
[42:37 - 42:38] de código, né?
[42:38 - 42:39] É uma cópia, né?
[42:39 - 42:40] Se você mandar rodar
[42:40 - 42:42] o 1 e o 2,
[42:42 - 42:43] tá a mesma coisa.
[42:43 - 42:44] Vamos entrar em conflito.
[42:44 - 42:45] E já aconteceu
[42:45 - 42:47] do cara clonar a campanha
[42:47 - 42:48] e não modificar nada
[42:48 - 42:49] e mandar no mesmo dia
[42:49 - 42:49] os e-mails.
[42:50 - 42:51] E manda, né?
[42:51 - 42:52] Pro Maltico,
[42:52 - 42:52] é assim mesmo.
[42:53 - 42:53] Entendeu?
[42:54 - 42:54] Então, assim,
[42:55 - 42:56] tem que ficar muito atento, pessoal.
[42:56 - 42:57] Porque quem for trabalhar
[42:57 - 42:58] com consultoria,
[42:58 - 42:59] pra quem trabalha
[42:59 - 43:00] com o próprio Maltico,
[43:00 - 43:01] até que não vai acontecer
[43:01 - 43:02] isso daí, né?
[43:02 - 43:03] Você já tem o seu controle.
[43:04 - 43:05] Mas, quando é consultoria,
[43:06 - 43:07] você pega esses casos
[43:07 - 43:08] que vem um problema pra você.
[43:08 - 43:09] O problema é
[43:09 - 43:11] o Maltico está duplicando e-mails.
[43:11 - 43:12] Primeira coisa que eu olho,
[43:12 - 43:13] campanha.
[43:13 - 43:15] Pra ver se não está duplicada a campanha
[43:15 - 43:16] e, às vezes,
[43:16 - 43:17] esquece de mudar
[43:17 - 43:18] um específico ali
[43:18 - 43:20] e recebe duplicado mesmo, né?
[43:21 - 43:21] Então, assim,
[43:21 - 43:23] nossa, isso aí é, assim,
[43:23 - 43:24] na minha listinha lá
[43:24 - 43:25] de comportamentos padrão.
[43:26 - 43:29] Ah, já tem a lista, né?
[43:29 - 43:30] É, clonar campanha
[43:30 - 43:31] é um item, né?
[43:31 - 43:32] Então, assim,
[43:32 - 43:33] o problema é
[43:33 - 43:34] e-mail duplicado,
[43:34 - 43:36] verificar campanha,
[43:36 - 43:36] tá?
[43:36 - 43:36] Assim,
[43:36 - 43:39] a listinha minha de...
[43:39 - 43:40] a minha listinha do suporte ali.
[43:41 - 43:41] Aí,
[43:41 - 43:43] nos contatos é
[43:43 - 43:44] i, né?
[43:44 - 43:45] Em vez de ou, né?
[43:45 - 43:46] Também lá,
[43:46 - 43:47] aquela dupla...
[43:47 - 43:48] Aquele também.
[43:49 - 43:50] Duplicou contatos,
[43:51 - 43:52] verifique se tem
[43:52 - 43:53] mais de uma chave
[43:53 - 43:53] no contato.
[43:54 - 43:55] 90% das vezes tem.
[43:56 - 43:58] E, Luiz,
[43:58 - 43:58] deixa eu aproveitar
[43:58 - 43:59] essa dúvida aí.
[43:59 - 44:01] Essa coisa de duplicou campanha,
[44:01 - 44:02] começa a mandar e-mail
[44:02 - 44:02] pra um monte de gente,
[44:03 - 44:04] é porque o gatilho
[44:04 - 44:05] é o segmento, né?
[44:05 - 44:06] Às vezes,
[44:06 - 44:07] é o mesmo segmento.
[44:07 - 44:07] Ah, tá aí.
[44:07 - 44:08] O segmento já tá popular,
[44:08 - 44:09] tem mil pessoas lá.
[44:09 - 44:10] Já tá popular.
[44:10 - 44:10] Começa a mandar e-mail e-mail,
[44:10 - 44:11] tá certo.
[44:11 - 44:12] É, no meu caso,
[44:12 - 44:12] eu tenho...
[44:12 - 44:14] Como eu tava fazendo por form,
[44:14 - 44:14] já aprendi
[44:14 - 44:16] não fazer mais agora,
[44:16 - 44:17] é...
[44:17 - 44:17] Aí não pode ser isso.
[44:17 - 44:18] Eu não tinha problema.
[44:18 - 44:19] É, eu duplicava
[44:19 - 44:19] e pronto.
[44:19 - 44:20] Dali pra frente
[44:20 - 44:21] que ele vai...
[44:21 - 44:22] Agora eu saquei.
[44:22 - 44:23] Então, bacana.
[44:23 - 44:24] E aí, como é que você resolve isso?
[44:24 - 44:25] Já tem mil pessoas,
[44:25 - 44:26] eu quero dali pra frente.
[44:26 - 44:27] O que você faz no segmento?
[44:27 - 44:28] Que eu vou ter esse problema
[44:28 - 44:29] daqui a pouco.
[44:30 - 44:31] Então, é o que eu falei pra eles, né?
[44:31 - 44:32] Assim,
[44:32 - 44:34] é...
[44:34 - 44:35] Por ser ideia diferente,
[44:35 - 44:36] não tem como controlar.
[44:37 - 44:38] O ideal seria
[44:38 - 44:40] você criar uma campanha
[44:40 - 44:41] com outro segmento.
[44:42 - 44:42] Isso.
[44:43 - 44:44] E verificar pela data
[44:44 - 44:45] que a pessoa entrou,
[44:45 - 44:45] por exemplo.
[44:46 - 44:46] Entendeu?
[44:46 - 44:47] Então,
[44:47 - 44:48] e aí, assim,
[44:48 - 44:48] vamos posicionar.
[44:49 - 44:49] A pessoa,
[44:50 - 44:50] por exemplo,
[44:50 - 44:51] a pessoa tem que ter entrado
[44:51 - 44:52] nessa semana,
[44:53 - 44:54] então você verifica
[44:54 - 44:54] pela data
[44:54 - 44:56] ou tem que ter
[44:56 - 44:58] uma tag específica.
[44:58 - 44:58] Então,
[44:58 - 44:59] quem entrar nessa semana
[44:59 - 45:00] vai entrar,
[45:00 - 45:01] mas quem tá na base
[45:01 - 45:02] tem uma tag específica
[45:02 - 45:03] também entra.
[45:03 - 45:03] Entendeu?
[45:05 - 45:07] Essa é a maneira...
[45:07 - 45:07] Geralmente,
[45:07 - 45:09] a gente duplica a campanha
[45:09 - 45:10] pra aproveitar
[45:10 - 45:11] a mesma estrutura dela.
[45:12 - 45:12] Mas,
[45:12 - 45:13] na maioria das vezes,
[45:13 - 45:13] eu tenho que trocar
[45:13 - 45:14] o segmento também,
[45:14 - 45:15] dependendo do caso.
[45:16 - 45:16] Entendeu?
[45:17 - 45:18] São controles
[45:18 - 45:20] de tag, né?
[45:20 - 45:20] Ou de segmento
[45:20 - 45:21] que você faz
[45:21 - 45:22] pra poder garantir isso.
[45:22 - 45:23] que eu falei pra eles,
[45:23 - 45:23] né?
[45:23 - 45:23] Que assim,
[45:24 - 45:25] a abordagem que a gente
[45:25 - 45:25] mais usa,
[45:25 - 45:26] ou que a gente sugere
[45:26 - 45:26] sempre,
[45:27 - 45:28] é pensar nas campanhas
[45:28 - 45:29] em pequenas partes.
[45:30 - 45:31] Porque pelo modo
[45:31 - 45:32] como o Maltic funciona,
[45:32 - 45:32] né?
[45:32 - 45:32] Então,
[45:33 - 45:33] a pessoa vai entrar
[45:33 - 45:34] na campanha,
[45:34 - 45:35] o Maltic vai criar
[45:35 - 45:36] um snapshot
[45:36 - 45:37] da campanha ali pra ela.
[45:38 - 45:38] Às vezes,
[45:38 - 45:39] você quer adicionar item,
[45:39 - 45:40] remover item,
[45:40 - 45:41] e se ela já estiver
[45:41 - 45:41] na campanha
[45:41 - 45:42] e já chegou
[45:42 - 45:43] naquele ponto ali,
[45:43 - 45:44] aquela adição
[45:44 - 45:45] que você fez
[45:45 - 45:45] não funciona pra ela.
[45:46 - 45:46] Só funciona
[45:46 - 45:47] pra quem entrar
[45:47 - 45:48] novo no contato.
[45:49 - 45:49] Agora,
[45:49 - 45:50] se você usar
[45:50 - 45:51] a abordagem
[45:51 - 45:51] de múltiplos campanhas,
[45:51 - 45:52] então imagina assim,
[45:52 - 45:52] imagina você ter
[45:52 - 45:53] um campo lá,
[45:53 - 45:54] campo etapa.
[45:55 - 45:56] Etapa campanha X,
[45:56 - 45:56] por exemplo.
[45:57 - 45:57] Então,
[45:58 - 45:59] eu entrei na campanha,
[46:00 - 46:01] no primeiro dia
[46:01 - 46:01] da minha campanha.
[46:02 - 46:02] Então,
[46:02 - 46:03] o campo etapa
[46:03 - 46:03] tá com valor 1.
[46:04 - 46:05] Aí você vai lá,
[46:05 - 46:06] manda um e-mail pra mim,
[46:06 - 46:06] tudo,
[46:06 - 46:08] esperou um dia
[46:08 - 46:09] ou uma hora,
[46:09 - 46:10] manda de novo,
[46:10 - 46:10] manda um SMS.
[46:11 - 46:12] A última açãozinha lá
[46:12 - 46:13] é assim,
[46:13 - 46:13] ó,
[46:13 - 46:14] espera um dia
[46:14 - 46:16] e muda o valor
[46:16 - 46:16] pra dois.
[46:17 - 46:18] Aí eu saio
[46:18 - 46:19] desse segmento
[46:19 - 46:20] que filtra eu como um,
[46:20 - 46:22] entro no segmento
[46:22 - 46:23] que filtra eu como dois,
[46:23 - 46:23] e aí começa a rodar
[46:23 - 46:24] isso aqui pra mim.
[46:25 - 46:25] Entendeu?
[46:25 - 46:26] O legal aqui,
[46:26 - 46:26] Zeca,
[46:26 - 46:27] se você mudar o 3,
[46:27 - 46:28] o 4,
[46:28 - 46:29] assim como eu tô aqui ainda,
[46:29 - 46:30] beleza,
[46:30 - 46:32] o problema é o dia
[46:32 - 46:34] que eu entrar na campanha 3,
[46:35 - 46:36] se você fizer uma alteração
[46:36 - 46:37] e eu já estiver nela,
[46:38 - 46:39] aí perde,
[46:39 - 46:40] entendeu?
[46:40 - 46:41] Mas assim,
[46:41 - 46:43] você ainda pode mexer na 4,
[46:43 - 46:44] pode mexer na 5 ainda,
[46:44 - 46:44] entendeu?
[46:44 - 46:45] Sim.
[46:45 - 46:46] E eu falei pra eles,
[46:46 - 46:47] às vezes você faz isso
[46:47 - 46:48] porque você quer mesmo
[46:48 - 46:49] pular etapas,
[46:49 - 46:49] né?
[46:50 - 46:50] Então eu falei assim,
[46:50 - 46:50] ah, Luiz,
[46:51 - 46:52] esses caras aqui
[46:52 - 46:53] já passaram pelo meu
[46:53 - 46:54] e-mail de boas-vindas,
[46:54 - 46:56] que é a minha etapa 1
[46:56 - 46:56] de uma outra campanha.
[46:57 - 46:58] Então,
[46:58 - 46:58] esses caras,
[46:58 - 46:59] eu vou verificar,
[46:59 - 47:00] o cara já recebeu
[47:00 - 47:01] tal e-mail
[47:01 - 47:02] ou participar de tal campanha,
[47:03 - 47:03] sim.
[47:03 - 47:05] Então eu vou colocar,
[47:05 - 47:05] eu já vou alterar
[47:05 - 47:06] o campinho dele
[47:06 - 47:07] pra 2.
[47:07 - 47:08] Então pula o dia 1 dele.
[47:09 - 47:10] Ele já começa no dia 2,
[47:10 - 47:10] entendeu?
[47:11 - 47:11] Boa.
[47:11 - 47:12] Então sim,
[47:12 - 47:13] é...
[47:13 - 47:14] Ponteiros.
[47:14 - 47:15] É,
[47:15 - 47:16] tipo ponteiro mesmo,
[47:16 - 47:17] fica mais modular,
[47:17 - 47:17] entendeu?
[47:18 - 47:19] Porque internamente
[47:19 - 47:20] o Malch não tem esse controle,
[47:21 - 47:21] ele vai executar aquilo ali
[47:21 - 47:22] e pronto,
[47:22 - 47:22] entendeu?
[47:23 - 47:24] Mas às vezes você fala
[47:24 - 47:24] pra ele,
[47:24 - 47:25] você quer parar também,
[47:25 - 47:25] você fala,
[47:25 - 47:25] Luiz,
[47:25 - 47:27] eu quero parar a campanha aqui.
[47:27 - 47:28] E você fala assim,
[47:28 - 47:30] eu quero parar a campanha 1
[47:30 - 47:31] pra que ninguém mais entre,
[47:31 - 47:32] mas eu posso deixar
[47:32 - 47:33] as outras ligadas
[47:33 - 47:34] pra que quem já tá
[47:34 - 47:34] termine,
[47:35 - 47:35] por exemplo.
[47:37 - 47:38] Ou então você fala assim,
[47:38 - 47:38] ah não,
[47:38 - 47:39] eu quero,
[47:39 - 47:40] eu vou modificar aqui
[47:40 - 47:42] a campanha 1,
[47:43 - 47:44] eu vou mandar eles
[47:44 - 47:45] pra outra sequência
[47:45 - 47:45] que eu fiz
[47:45 - 47:47] a partir de hoje,
[47:47 - 47:48] mas quem já estava,
[47:48 - 47:49] eu quero que chegue
[47:49 - 47:51] até a etapa 9
[47:51 - 47:52] da outra série,
[47:53 - 47:53] vamos dizer assim,
[47:53 - 47:53] sabe?
[47:54 - 47:56] Então fica bem mais flexível,
[47:56 - 47:56] sabe?
[47:56 - 47:57] Pra trabalhar, né?
[47:57 - 47:58] O problema é...
[47:58 - 47:59] Complexo o que você quiser, né?
[48:00 - 48:02] Pensar a cabeça sua
[48:02 - 48:02] e entender isso aí,
[48:02 - 48:03] porque eu falei
[48:03 - 48:04] pra eles anotarem,
[48:04 - 48:04] pessoal,
[48:04 - 48:05] vai no papel lá,
[48:05 - 48:06] escreve no papel...
[48:06 - 48:06] Desenha primeiro,
[48:06 - 48:08] depois você vai fazer.
[48:08 - 48:09] Aí você faz,
[48:09 - 48:09] porque senão,
[48:10 - 48:10] assim,
[48:10 - 48:11] no mundo do Maltic,
[48:12 - 48:13] alterar a campanha
[48:13 - 48:14] é um problema, né?
[48:14 - 48:14] Assim,
[48:14 - 48:16] eles ainda não chegaram
[48:16 - 48:17] num ponto legal
[48:17 - 48:18] de tratar isso.
[48:19 - 48:20] Então a gente tem que evitar
[48:20 - 48:21] acontecer isso,
[48:21 - 48:21] entendeu ou não?
[48:22 - 48:23] E como assim,
[48:23 - 48:24] eu falei pra eles, né?
[48:24 - 48:25] Ou você altera
[48:25 - 48:26] porque não projetou
[48:26 - 48:27] e deu errado
[48:27 - 48:28] e tá errado,
[48:28 - 48:29] ou você altera
[48:29 - 48:31] porque o negócio mudou mesmo, né?
[48:31 - 48:32] O Zeca que faz
[48:32 - 48:33] o lançamento de curso,
[48:33 - 48:33] ele sabe,
[48:34 - 48:35] ele planeja, né, Zeca?
[48:35 - 48:36] Mas na hora que foi pra rodar
[48:36 - 48:37] é outra história,
[48:37 - 48:38] entendeu ou não?
[48:39 - 48:40] Começa a quebrar tudo.
[48:40 - 48:42] Começa a quebrar as coisas,
[48:42 - 48:42] aí você tem que saber
[48:42 - 48:43] onde parou
[48:43 - 48:44] pra poder continuar,
[48:44 - 48:45] ou então você fala assim,
[48:45 - 48:46] nossa, cara,
[48:46 - 48:47] eu vou querer colocar
[48:47 - 48:48] mais alguns dias aqui,
[48:48 - 48:49] eu vou querer estender
[48:49 - 48:50] o meu lançamento.
[48:51 - 48:52] Mesma coisa,
[48:52 - 48:53] vai estender pra quem, né?
[48:54 - 48:55] E aí você vai poder ir lá
[48:55 - 48:55] pôr mais e-mails
[48:55 - 48:56] pro final dela,
[48:57 - 48:58] ou ele quer,
[48:58 - 48:58] ele percebeu
[48:58 - 48:59] que a copy dele
[48:59 - 49:00] do primeiro e-mail
[49:00 - 49:01] não tava legal,
[49:01 - 49:03] ele vai poder mudar também.
[49:03 - 49:04] Então assim,
[49:05 - 49:06] pensar em módulos
[49:06 - 49:07] fica melhor, né?
[49:09 - 49:09] Pessoal,
[49:09 - 49:10] alguma pergunta aqui
[49:10 - 49:11] em relação a isso daqui?
[49:14 - 49:14] Tá tranquilo?
[49:14 - 49:14] Tá tranquilo?
[49:18 - 49:20] A gente vai pausar então,
[49:20 - 49:21] aí a gente acessa
[49:21 - 49:22] a próxima aula
[49:22 - 49:22] nas três
[49:22 - 49:23] que eu vou mostrar
[49:23 - 49:25] aonde tá o coração aqui,
[49:25 - 49:26] como é que funciona
[49:26 - 49:26] esses treinos aqui
[49:26 - 49:28] das ações,
[49:28 - 49:29] a campanha,
[49:29 - 49:29] as decisões,
[49:29 - 49:30] as condições,
[49:31 - 49:31] aí, beleza?
[49:32 - 49:33] Aí a gente volta
[49:33 - 49:34] no outro link
[49:34 - 49:35] que eu vou pôr no grupo,
[49:35 - 49:35] tá bom?
[49:39 - 49:39] Tranquilo?
[49:40 - 49:40] Tiago?
[49:42 - 49:43] Beleza, Luiz.
[49:43 - 49:43] Beleza, até já.
[49:44 - 49:44] Cinco minutinhos
[49:44 - 49:45] e a gente já volta, tá?
[49:45 - 49:46] No próximo link lá.
[49:47 - 49:48] Beleza, então.
[49:48 - 49:48] Valeu.
[49:48 - 49:49] Um abraço, pessoal.

---

## 📄 Transcrição Integral Contínua

Então pessoal, hoje o assunto da aula hoje é campanha, e aqui hoje nessa aula eu vou mostrar para vocês, dar um overview da campanha, das ações da campanha, a gente vai ter mais aulas de campanha mais para frente, onde a gente vai usar ele na prática mesmo, hoje é só mesmo assim um manual da campanha ali, como é que a campanha do Mautico funciona, que é importantíssimo saber,
porque tem muita gente que sabe montar campanha do Mautico, mas não sabe mesmo como é que a campanha funciona, e tem uma série de pegadinhas ali, né, que a gente tem que ter sempre em mente.
Então deixa eu criar uma campanha aqui, eu vou deixar nessa tela para vocês verem. Primeira coisa, né pessoal, nomear a campanha, nomear a campanha é o padrão aí, né, que a gente tem que colocar, né, assim na...
Então a campanha é envia lead para integração, envia mensagens do WhatsApp, tentar o mais possível usar nomes desse tipo, né, e também deixar a descrição, pessoal, porque ainda mais para quem quiser, quem quiser trabalhar ali, né, vamos dizer assim, a...
Ah, Luiz, eu tenho aqui um profissional que faz a campanha para mim, alguém contratou ali o custódio, contratou o Tiago, uma dona, ele fala assim, ah, eu quero que ele trabalhe com as campanhas para mim.
É sempre bom vir aqui e colocar, né, é sempre bom vir aqui e descrever, né, é essa campanha, pega todos os contatos do segmento X, espera uma hora, envia para...
Descreve, descreve porque às vezes é mais fácil, mesmo você podendo olhar a campanha e ver ali, né, a campanha, aqui você vai ganhar tempo de ter que editar a campanha, ter que abrir campanha.
Escreva linhas, linhas gerais.
Isso aí, pessoal, é fundamental, né, ainda mais para quem quer trabalhar com consultor, porque você tem que entregar um trabalho bem feito, né, e as pessoas separam esses detalhes aí.
Para elas, pode até ser um simples detalhe, mas a gente sabe que isso aqui é uma maneira de documentar e organizar.
Então é sempre bom a gente estar trabalhando com essa ideia aí, né, de estar, como é que eu vou dizer assim,
Organizando melhor o Maltic, organizando melhor o tempo ali, né, organizando melhor o tempo seu de não ter que abrir e ficar abrindo e-mail para saber que e-mail que é.
Vem aqui e descreve, né, isso aqui é importante.
E aqui, pessoal, tem algumas coisas aqui, ó, que são pegadinhas e eu acho que a gente tem que saber desde o começo de como que funciona o Maltic.
A parte de categoria, a gente já falou, né, é bom você categorizar suas campanhas aí.
E tem, aqui vem um itemzinho que é um cara complicado de lidar.
Olha só, permite que os contatos reiniciem campanhas.
Essa opção aqui, pessoal, ela surgiu aí no Maltic 3 pra frente, ou foi no final do 2, não lembro?
E até então, né, o Maltic não deixava que o contato reiniciasse uma campanha.
Olha o que ele escreve aqui, ó.
Quando ativado, se um contato é removido da campanha, por qualquer razão, e depois adicionado de novo,
ele vai passar pela campanha de novo.
Passar por onde ele começou, né, desde o comecinho pela campanha.
Então, o que acontece?
Ah, Luiz, eu vou criar uma campanha aqui que todo mês, se o cara não pagou,
eu quero mandar uma campanha aqui pra poder fazer o cara pagar.
Eu quero reativar esse contato.
Então, acontece, pessoal, que tem mês que o cara vai entrar na campanha,
tem mês que ele não vai, daqui a pouco ele vai entrar na campanha de novo.
Então, é importante você vir aqui e marcar como sim.
E o importante é o que está escrito aqui, ó.
Quando o contato for removido.
Então, você pode remover um contato da campanha por API,
você pode remover um contato através de um segmento,
e você pode remover o contato através de outras campanhas também.
Luiz, como assim que eu removo através de segmento?
O cara entrou no segmento, ele entra na campanha.
Ele sai do segmento, ele sai da campanha.
Então, é bom ficar atento a isso, né.
A pessoa pode passar pela campanha mais de uma vez,
se você marcar por aqui,
mas é você que controla quando ela entra na campanha
e quando ela sai da campanha.
Se você não tirá-la da campanha,
explicitamente for lá e remover,
mesmo que você adicione a cara de novo,
ele não vai aceitar.
Vai dar um monte de pau na campanha aí, né.
O Mautica não trata isso.
Então, tem que ficar muito atento, tá, gente?
Se a pessoa, se você precisa que a pessoa realmente
participe várias vezes da mesma campanha,
sempre antes de adicionar,
dá o comandinho para remover.
Isso aí é fundamental aí para o funcionamento do Mautica.
E vocês têm que ter na cabeça isso daí.
Beleza, pessoal?
Essa parte aqui, então?
Luiz, mas em que situação, por exemplo,
a gente precisa que a pessoa volte na mesma campanha várias vezes?
Ah, eu falei para você, vamos pô,
e-mail de cobrança,
campanha de produto que você vende mais de uma vez,
entendeu?
Ou até mesmo, assim, essas campanhas de reativação.
Imagina que eu vou vender o curso aqui,
o Mautica.
Aí você entrou num check-out de carrinho abandonado.
Você pegou e entrou aqui.
Essa campanha aqui.
Essa campanha vai mandar alguns e-mails para você
para tentar fazer você comprar.
Mas, chegou no fim da campanha,
você não comprou.
Aí, eu tenho que remover você da campanha.
Eu tenho que ir lá e remover você da campanha.
Aí o que acontece?
A gente vai ver, né?
Mas, depois, como é que eu faço
para remover uma pessoa de uma campanha.
A própria campanha pode remover ele da campanha.
Aí acontece.
Uma pergunta.
Oi?
Se alguém terminar a campanha,
ele está removido também?
Ou tem que remover a mesma se terminou?
Isso.
Tem que remover.
Se só terminar, não vale.
Tem que remover da campanha.
Aí, assim,
aí o Thiago,
ele passou um mês,
o Thiago vai de novo no Hotmart lá
e começa de novo a fazer o check-out do curso.
e, de novo, não comprou.
Aí, Thiago,
de novo eu vou pôr você na campanha.
Entendeu?
Para mandar as mensagens para você.
Entendeu?
Então, pode ser que você faça isso todo mês
e nunca compre.
Ou faça toda semana e nunca compre.
Entendeu?
E tem outros casos também, né?
Download de e-book,
vídeo, né?
Então, às vezes,
a pessoa entra em uma campanha
para poder ganhar um e-book
e acaba que ela esquece
e depois ela vem de novo.
Eu mesmo,
vira e mexe,
eu pego o e-book de novo
pela terceira, quarta vez.
Aí eu vou no Gmail,
lá eu vejo que eu tenho
desde 2009
baixando o mesmo e-book do cara.
Baixei seis vezes o e-book do cara.
Então, assim,
é comum acontecer isso daí, né?
Mas aqui, pessoal,
tem um outro truque também.
No Maltic 3,
na série 3 do Maltic,
diminuiu muito o número de bugs, né?
Em relacionados a esse daqui.
No 4 também, né?
Eles estão quase que acertando.
Mas é sempre bom,
antes de começar uma campanha,
você já define isso daqui.
Então, antes de rodar a campanha,
já define se ele pode passar ou não.
Tá bom?
Luiz, eu posso mudar isso aqui
ao longo da campanha?
Poder?
Pode,
mas tem grande chance de dar errado.
Então, é bom a gente configurar tudo mesmo
antes de iniciar, né?
Alguma dúvida aqui, pessoal,
em relação a reiniciar a campanha?
Mas nesse caso aí que você deu o exemplo, Luiz,
o ideal é que o cara, de fato,
consiga retornar ao início da campanha, né?
Isso, o ideal é ele poder voltar.
Tem campanha, Tiago,
que você não quer que nunca volte,
vamos supor,
uma campanha de boas-vindas.
Só vai acontecer uma vez.
Então, você pode vir aqui
e marcar que você não quer
que a pessoa faça a sua campanha de novo,
mesmo que eu vou lá
e coloque ela na campanha de novo,
entendeu?
Tô no exemplo, né?
Entendi, entendi.
Mas tem campanha que você vai precisar
que não sei quantas vezes
a pessoa vai entrar,
mas ela vai passar por aqui
continuamente, entendeu?
Por isso que o ideal é que tudo
seja pensado antes
da pessoa partir para a operacional
aí na ferramenta, né, Luiz?
Isso, e aí que vai entrar
esse outro item aqui,
que é o publicado.
Aqui, pessoal,
eu vou ter que fazer um discursinho.
que é assim, ó,
isso que o Tiago falou.
O que eu mais vejo
em relação ao Maltic
de problemas com campanha,
né,
o Maltic poderia
tratar melhor?
Poderia.
Ele não faz isso,
entendeu?
Tem muito bugzinho ali
que poderia ser tratado, né,
a gente poderia
não ter que lidar com ele.
Mas não existe
ferramenta pessoal
perfeita, né,
não conheço,
mas eu não conheço.
Esse aqui você pode usar,
ele nunca vai dar um problema.
E eu não conheço.
Mas como o Maltic
é open source,
a gente conhece
os problemas dele.
O legal do open source
é isso.
Ele é bom
e você sabe
no que ele é bom
e no que ele tem problema,
você também consegue
descobrir
o que ele tem problema.
Vocês acham
que o MailChimp,
o RD,
o Lead Lovers
não tem bug?
Hoje eu descobri
um bug no Hotmart
aqui de manhã.
Mas aonde que eu vou lá ver
a galera reclamando
do bug?
Não tem.
É interno deles,
entendeu?
Então quando a gente
trabalha com a ferramenta
open source,
o pessoal fala assim,
ah, eu não gosto
de open source
porque dá muito erro.
Não, cara,
é que é transparente.
E quando é transparente,
ela é transparente
para o bem e para o mal.
A questão é,
você está vendo
que tem um problema?
Sim.
Eles estão resolvendo?
Sim.
Então, beleza.
O problema é ter um problema
e ninguém resolver, né?
E pode ser que aconteça
isso com uma ferramenta
proprietária.
Você sabe que tem um bug lá,
ele sabe que tem um bug lá
faz cinco anos
e ninguém se importou
em arrumar.
Entendeu ou não?
Então, assim,
quando vocês forem
pesquisar no Maltic,
vocês vão encontrar
muitos,
muitas issues
no GitHub
sobre campanha, né?
E eles vão,
com o tempo,
eles vão tratando.
É que, sim,
é que cada um
usa do jeito, né?
Mas eles estão, sim,
numa jornada
para tratar ele
mas tem muito erro
que não está tratado ainda.
Então,
isso que o Thiago falou,
eu acho que é fundamental.
Antes de começar a fazer,
põe no papel.
Nada é melhor do que o papel.
Luiz,
o que você recomenda
para poder começar
a fazer campanha?
Eu recomendo um papel,
uma caneta.
É para você pensar ali,
pessoal,
como que vai ser
meu landing page?
Como que vai ser
o meu fluxo,
a minha campanha?
O que eu preciso
que o Maltic tem?
O que eu preciso
buscar externamente?
o que eu vou colher
do contato?
Quais são os e-mails
que eu vou mandar?
Eu vejo muita gente,
pessoal,
ao longo da campanha,
trocando e-mail,
trocando copy de e-mail.
Então, você vê
que no começo
começou errado.
O cara já tinha
que pelo menos
ter a copy do e-mail
para começar uma campanha.
E aí você começa
a ver que começa
a tirar uma perninha
da campanha aqui,
põe uma perninha
da campanha ali
e aí o negócio desanda.
porque o Maltic
não foi feito assim.
Então, antes de apertar
esse botão publicar aqui,
eu acho que é importante
que vocês tenham
noção total
do que está acontecendo,
como está acontecendo,
se os seus e-mails
estão todos corretos,
se o tempo dos e-mails
estão todos acertados.
É importantíssimo isso,
porque o modo
como o Maltic
funciona é assim.
Assim que o lead
entra na campanha,
o Maltic
faz um snapshot dela.
Então, como assim?
Ele faz uma cópia,
vamos dizer,
dessa campanha
para esse cara.
Então, o custódio
entrou na campanha hoje,
a campanha mandava
dois e-mails.
E o custódio pegou
e foi até o final.
Amanhã,
eu ponho mais um e-mail
nessa campanha.
Eu continuo,
ponho mais ações
nessa campanha.
O custódio
que já terminou a campanha,
para ele,
essas ações a mais
não valem.
Para ele,
a campanha só tinha
aquelas duas.
Então,
depois que o lead
entrou,
eu tenho que saber
lidar com isso.
Eu tenho que planejar
antes.
Luiz,
então quer dizer
que se eu editar
uma campanha,
não vai valer
edição,
vai valer
para quem
entrar na campanha.
Para quem já está
na campanha
e já chegou
até naquele ponto
onde você editou,
não vale mais.
Então,
imagina, pessoal,
que eu entrei
na campanha hoje
e amanhã
está agendado
para vir um e-mail
para mim.
Então,
eu entrei hoje
e amanhã
eu vou ter uma ação
na campanha.
Eu terminei a campanha?
Não,
eu ainda estou na campanha.
Amanhã
tem um evento
para mim.
O custódio
fala assim,
nossa, Luiz,
comi bola aqui,
cara,
eu vou ter que
modificar
minha campanha.
antes daquele evento
de amanhã
acontecer,
se ele modificar
um pouquinho
mais a campanha,
ele vai acontecer
aquele evento
amanhã para mim
e eu posso
continuar a campanha
com ele.
Depois que passou
aquele evento,
o Luiz passou
daquela etapa,
eu adicionei
mais opções,
para mim
não vale mais.
Para mim,
a campanha
só tinha até ali.
Entendeu, pessoal?
Antes de rodar
um evento,
eu posso modificar
para aqueles contatos
que não rodaram
aquele evento ainda.
Mas depois
que rodou o evento,
não tem mais o que fazer.
Vocês entenderam
essa parte aqui?
Alguém tem alguma dúvida aí?
Tranquilo,
você não entende, Luiz.
Eu entendi também.
Isso aí é importante
porque assim,
mas o ideal mesmo
é você não ter
que modificar a campanha.
E uma outra questão também,
às vezes,
compensa
você quebrar
a sua campanha
em partes.
Justamente
para que você tenha
essa flexibilidade
de poder alterar ela.
Às vezes,
você não altera
porque está errado.
Às vezes,
você altera
porque você percebeu
coisas ali
que você não tinha
anteriormente,
você percebeu agora
e você fala,
nossa, cara,
que oportunidade,
eu vou editar aqui
e vou continuar.
Quando eu faço
uma campanha
muito grande,
eu vou perder
muita flexibilidade ali.
É aquela famosa
lei da física,
quanto maior o objeto,
mais força,
mais difícil
é para você poder mover ele.
quanto menor o objeto,
bem mais fácil.
Então,
assim,
é legal
a gente trabalhar
pensando nisso.
Ah, Luiz,
e como que eu poderia fazer?
Eu vou mostrar
para vocês
nas próximas aulas
de campanhas,
mas eu gosto
de marcar o contato
em cada etapa
que ele está.
Então,
na minha cabeça hoje,
quando eu vou pensar
numa campanha,
eu não penso
em uma campanha
com quatro,
cinco,
seis e-mails.
Eu penso
em três campanhas
com dois e-mails.
Então,
o custódio
entrou na campanha
hoje,
ele recebe
o e-mail um,
amanhã ele recebe
o e-mail dois,
eu pego ele
e mando ele
para outra campanha.
Aí lá,
continua o e-mail três,
o e-mail quatro.
Assim, pessoal,
enquanto eu estou
nessa campanha
que eu não entrei
na outra,
você pode mudar
a outra vontade.
Então, assim,
sempre pensar nisso.
vai marcando o contato
em etapas,
você pode pôr tag,
você pode criar campo,
cada um faz de um jeito,
né?
Mas sempre pensa assim,
eu vou criar,
eu vou pensar na campanha
em pequenas partes
e eu vou navegando
essas pequenas partes
até que chega
na campanha cinco,
lá, por exemplo,
ela é o fim
da minha campanha,
entendeu?
Então, assim,
modelar a nossa cabeça
para já pensar
desse jeito.
Vocês vão ganhar tempo,
vocês vão ganhar
flexibilidade,
né?
É lógico que vocês vão
ter um trabalhinho a mais
para poder montar
tudo isso daí,
não tem como negar isso,
como fugir disso,
né?
Mas vai ser melhor
para o futuro,
para daqui a seis meses,
para daqui a três meses
que vocês precisarem
remodelar a campanha,
modificar a campanha,
faz todo sentido.
Até mesmo, né?
A Sara vê.
Às vezes entra um,
dá um erro
numa campanha,
por exemplo,
você olha,
a campanha é gigante
para identificar um erro,
pessoal,
é praticamente impossível.
Ou é impossível,
ou vai horas e horas
e horas e horas ali
que às vezes nem vocês têm,
nem eu tenho,
para poder gastar
tudo aquilo de hora ali
para poder resolver.
se fossem unidades menores,
campanhas menores,
cada campanha fazendo
menos coisas,
ficaria muito mais flexível.
Até porque, pessoal,
acontece muito,
e a gente vê isso aqui
no dia a dia,
de quando você pensa
numa campanha,
nem sempre a pessoa
começa do começo.
Às vezes,
você já quer colocar
o cara no meio
da campanha.
Tendo uma campanha só,
não tem como fazer isso.
Então, você tendo
subcampanhas,
vamos dizer assim,
outras campanhas menores,
você pode alterar
o segmento,
você pode pegar uma campanha
e colocar o cara lá
na etapa 3,
por exemplo,
já,
para evitar a etapa 1 e 2,
ele continuar.
Então, assim,
quando for pensar
em campanha,
vocês primeiro
desenhem a campanha,
escrevam ali
as etapas da campanha
e depois vocês pensam
como que eu vou
dividir isso aqui agora?
Eu vou dividir por dia?
Luiz,
a minha campanha
são sete dias.
Então, sete dias,
um dia,
dois dias,
três dias.
Todo dia,
você vai mandar e-mail.
Eu optaria
por sete campanhas.
Cada dia,
isso é uma campanha
diferente.
Entendeu?
Eu falei para vocês,
eu vou ter flexibilidade,
eu posso pegar o custódio,
por exemplo,
e falar assim,
nossa,
eu tenho uma turma aqui,
que eu acho que eu não
preciso começar eles
no primeiro aqui.
Eu já posso colocar
esses caras no terceiro dia.
Porque o primeiro,
o segundo,
ele já fez com outro curso meu,
por exemplo,
então eu vou economizar
o tempo deles aí,
economizar o meu e o deles.
Então,
eu já monto a segmentação
ali do dia três,
para pegar quem está no dia três,
também para pegar
mais uma galera ali.
E aí,
todo mundo continua
do três para frente.
Então,
assim,
pessoal,
modelar a sua cabeça,
modelar a sua mente,
o mindset,
que o pessoal fala,
para que você possa pensar em campanhas,
em partes menores,
justamente para ter flexibilidade.
Alguém tem alguma dúvida,
pergunta,
colocação ou comentário?
Fala lá.
eu achei super interessante isso daí,
Luiz,
muito interessante mesmo.
Se eu não me engano,
eu já tinha visto algo parecido,
naquela ferramenta lá no Lead Lovers,
eles têm um processo lá que eles chamam máquina de alguma coisa,
eu não lembro agora qual o nome.
Se eu não me engano,
eles trabalham parecido com isso daí que você disse.
Pequenas automações.
Pequenas automações.
Você pode utilizar esse esquema de pequenas automações, né?
E eu, na verdade,
nunca tinha imaginado isso no Maltic, na verdade.
Você falando aqui agora,
eu casei as informações, as ideias,
e vi que faz todo sentido, de fato,
trabalhar dessa forma.
É porque, assim,
é por flexibilidade mesmo.
Antigamente, Thiago,
a gente montava coisa muito simples.
Se você for puxar aí há três anos atrás,
dificilmente você ia pôr uma integração no meio, né?
Era bem mais amarrada a coisa, né?
Então, acabava que, beleza,
uma campanha grande, ela tem dia, né?
Hoje, você percebe que, cara,
muda o tempo todo.
Muda porque muita gente não faz a lição de casa,
já começa o negócio errado.
Então, isso aí,
isso eu posso evitar,
se eu posso evitar melhor para mim,
eu economizo o meu tempo, né?
Quando a gente fala em produtividade, né?
Uma das coisas da produtividade
é você evitar a refação, né?
É você evitar ter que refazer as coisas da hora, né?
Então, você ganha tempo
porque você fez uma vez só, né?
E fez direitinho e funcionou.
E também tem a questão do dinamismo da coisa, né?
Você pensou na estratégia, montou a estratégia,
só que na hora que você foi rodar ela,
você percebeu que as coisas não...
Ou não estavam tão legais assim, acontece, né?
Ou então deu super certo e você quer continuar ali a comunicação.
Entendeu ou não?
Então, assim, é uma questão de você montar as suas automações,
montar as suas campanhas,
permitindo que elas sejam flexíveis e alteráveis,
entendendo esse modo como áudio que funciona.
Então, já que eu sei que é difícil eu ficar editando a campanha,
então eu vou criar algumas campanhas.
Enquanto o cara não entrar nela,
eu posso modificar aquela campanha ali à vontade.
Então, imagina que hoje,
hoje entrou no dia 1,
entrou numa campanha que vai mandar um e-mail hoje para o cara,
vai marcar uma tag nele,
vai mudar o estágio dele,
vai esperar ali uma ou duas horas se ele respondeu ou não,
vai mandar um WhatsApp para ele.
A campanha faz isso.
E no finalzinho, a última ação dela, o que que é?
é mudar um valor de um campo
que vai ser o que vai startar o cara em outra campanha.
Ou aplicar uma tag nele.
Campanha X, etapa 1.
Campanha X, etapa 2, por exemplo.
Aí, Tiago, eu vou lá e...
E hoje eu penso, nossa, cara,
eu acho que o dia amanhã
eu vou fazer um pouco diferente.
Eu acho que eu vou pôr mais um e-mail.
Eu acho que eu vou...
Está todo mundo na campanha de hoje ainda.
Você está totalmente livre, cara,
para você mudar a campanha de amanhã.
Porque as pessoas não entraram nela ainda.
Elas estão ainda na campanha de hoje.
Entendendo?
Então, isso aí, cara,
é uma flexibilidade tão grande,
tão grande,
que vale muito a pena
você ter ali diversas campanhas.
Entendendo?
Um tempo atrás, pessoal, a gente tinha
uma série chamada
60 dias, Maltic.
A gente vai voltar com ela,
mas a gente vai voltar com 30.
Porque mudou, né?
A galera hoje não tem mais paciência
de ficar nos 60.
Mas assim,
são 30 segmentos,
30 campanhas.
Por quê?
Porque
tinha gente que falava assim,
Luiz,
eu recebi o e-mail 15
e eu apaguei.
Não tem como você mandar de novo?
Eu ia lá,
editava o contato,
ele voltava para o 15
e mandava o e-mail para ele.
Tem uma parte de introdução ali
que a gente acabava...
Como é que eu vou dizer assim?
Se o cara já estava
algum tempo na minha base,
eu mandava um outro e-mail
para ele inicial
e falava assim,
Luiz, olha só,
a gente começou um termo aqui,
mas como você já tem
um conhecimento do Maltic,
eu vou começar com você
a partir do dia 10.
Então amanhã você vai receber
o dia 10.
Então amanhã o cara recebeu
a partir do décimo dia.
Por quê?
Eu não vou mandar para ele
10 dias de coisa
que ele já sabe, né?
Ele provavelmente
não ia ler ou não ia...
Até porque o e-mail
era grande, né?
Então assim,
se eu montasse uma campanha só,
era 0% de chance
de acontecer isso.
Eu ia ter que pôr o cara
na campanha
e ele ia ter que receber.
Não tem como se controlar
isso daí,
a campanha.
Então, Thiago,
você vai ter uma flexibilidade grande,
as suas campanhas
vai ter uma manutenção
muito mais fácil,
vocês vão ganhar tempo,
vai ser mais fácil
de debugar,
encontrar um buraco ali,
ou um problema,
ou uma nova oportunidade
de incrementar a campanha,
e também pode até
restartar a campanha
com as pessoas, né?
Você vai restartar o cara
num ponto específico.
Numa campanha do Maltic,
uma campanha só
que você faz tudo,
você só pode restartar
do começo, né?
Então,
nem sempre isso aí
vai ser aplicável
pra você.
E é sempre bom
ressaltar, né, gente?
Luiz,
eu quero montar uma só.
Beleza,
não tem problema.
Só que eu acho
que quando você for
montar uma campanha só,
você tem que estar
muito certo
do que você está fazendo.
A chance de você
modificar ela,
corrigir o rumo ali,
ter uma campanha só
era um pouco mais complexa.
Às vezes nem dá.
Então é sempre bom
ter essa cabeça,
tá, gente?
Assim,
essa dica, né?
Vai pensar em campanha?
Pensa nela em partes.
Primeiro,
pensa na campanha.
Pensa,
escreve,
anota.
Ó,
dia 1,
vou mandar esse e-mail.
Se ele não clicar no dia 1,
eu vou mandar um SMS
pra ele.
Faz um organograma.
Tem lá o Funeolíticos,
que é legal
pra você poder mexer.
Tem o Miro,
que também é legal
pra você poder montar isso daí.
Monta um mapa mental,
qual que seja.
Ou faz uma listinha
escrita mesmo assim.
Mas documenta,
projeta.
Depois que projetou,
aí sim você vai abrir aqui
e você vai ter
a campanha.
E por que eu falo pra você isso daí?
Porque a própria campanha do Maltic,
ela pede uma organização mínima.
Por exemplo,
não tem como você mandar um e-mail
se você não tiver o e-mail salvo.
Não tem como você verificar um segmento,
ou fazer alguma coisa com o segmento,
se você não tiver criado o segmento antes.
Então, assim,
a campanha do Maltic,
ela já pede alguns pré-requisitos.
Mas o principal pré-requisito aí
é realmente você fazer
o planejamento da sua campanha.
Pessoal, beleza até aqui?
Beleza.
Aí, ó,
vamos continuar aqui então.
Na próxima aula,
a gente vai ver as ações, né?
Mas eu tenho mais coisa
pra falar pra vocês aqui.
Então, pessoal,
antes de marcar o publicado,
é importante que vocês
reflitam sobre a campanha.
E pra daí, sim, começar.
E depois, né,
que vocês pensarem nisso,
também avalia.
As pessoas vão entrar mais de uma vez.
Um exemplo, Thiago,
um cupom.
Você pode falar assim,
ó,
eu dou um cupom de 20%
pra quem entrar na minha base.
Aqui, ó,
eu tenho um campinho de data aqui, ó.
desse dia 8 até dia 22.
Então,
eu montei uma campanha
pra todo mundo
que entrar na minha base,
novos leads, né,
a partir de agora.
Criei um segmento lá
pelo data identificado, né,
pra poder ver
quando que a pessoa,
se a pessoa entrou mesmo agora,
pra eu mandar isso aqui
pra contato antigo.
e vou falar assim, ó,
não vai reiniciar.
Quem passar por aqui,
passou, né,
vai passar uma vez só.
Porque eu vou dar um desconto
muito grande
e esse desconto
eu só vou dar uma vez.
Nas próximas vezes,
eu vou dar só 5% de desconto.
20% é só agora
porque eu quero converter
o cara agora.
Tô pegando ele
no embalo ali, né.
Entendeu, Thiago?
A opção de você não querer
não querer repetir a campanha?
Agora, tem aquele caso, né,
de você falar assim,
não, Luiz,
toda vez que eu fizer um webinar,
toda vez que eu fizer um webinar,
eu quero mandar um e-mail
pro cara com uma campanha,
com um cupom de desconto.
Então, se você faz um webinar
por semana,
teoricamente o cara vai passar
por aqui uma vez por semana.
Entendeu?
Então, assim,
vai da sua criatividade aí, né,
vai do seu objetivo
com a campanha,
E é importante
você ter uma noção, pessoal,
que quando você publicar
que marcar sim,
você pode definir
um horário
pra começar isso daqui
e uma hora pra acabar.
Isso aqui, Thiago,
também é muito usado,
muito usado.
Luiz, eu posso fazer
uma campanha infinita?
Pode,
mas geralmente não é.
Geralmente você define
uma janela
pra uma campanha.
Então, a campanha
do dia dos namorados,
ela vai ser eficaz
alguns dias antes
do dia dos namorados
até o dia dos namorados.
Então, naquele dia
passou o dia dos namorados,
a campanha tem que parar.
Por mais que entre
contatos na campanha,
por mais que entre
pessoas no segmento,
você tem que pôr um bloqueio ali.
Você tem que falar assim,
olha, vai vir até esse dia.
Nesse dia acabou.
Black Friday,
vai vir até o Black Friday.
Depois acabou.
Então, é importante, pessoal,
também no seu planejamento,
verificar se a campanha
tem uma data,
uma hora pra começar,
e verificar principalmente
se uma campanha
tem data e hora
pra fechar.
Agora que é meio de ano,
o pessoal monta
e-mail de Fez Junina.
E eu sempre recebo
em dezembro
e-mail de Fez Junina,
no meio do ano
e-mail de Natal.
Por quê?
Porque o pessoal
não configura uma janela.
Luiz, eu vou montar
uma campanha
que é pro final do ano.
Então, põe a janelinha
de datas ali.
Começa nesse dia
e acaba nesse dia.
Ah, mas depois
vai mudar a data.
Beleza, mas nessa rodada aqui,
põe aqui.
Depois que passou o prazo,
você for configurar
essa mesma campanha
pra uma nova rodada
aí de execução,
você vem aqui
e configura
uma nova janela pra ela.
Mas é sempre bom, tá, gente?
É uma dica
que eu sempre dou.
Sempre tente trabalhar
com a janela.
A janela que eu digo assim,
a data que ela começa,
a data que ela termina.
Beleza?
Alguma dúvida aqui
em relação à janela?
Só uma pergunta.
Se alguém já entrou
na campanha
e você para ela
daqui.
Aí ele para.
Para no meio da campanha, né?
Para no meio.
E o que acontece?
É boa pergunta, viu, Márcio?
Porque, olha só,
vamos supor
que hoje,
vamos supor,
na segunda-feira
o Márcio entrou na campanha
e eu agendei um e-mail
pra segunda,
pra quarta e pra sexta.
Então, ele entrou
na segunda-feira.
Aí,
na quarta-feira,
na terça-feira,
eu fui lá
e desabilitei a campanha.
Então, ele entrou
na segunda-feira,
recebi um e-mail,
na terça,
eu cancelei,
eu desisti.
Fui lá e despublikei
a campanha.
O Maltic já deixou
no esquema
o e-mail do quarto
e da sexta.
Está marcadinho ali
no tempo dele lá.
Fica agendado.
Só que,
como eu desabilitei
a campanha,
ele não vai executar
isso daí.
Entendeu?
Então,
ele parou a execução.
Aí,
eu pergunto,
na quinta-feira,
eu vou e ligo
a campanha de novo.
Ele vai mandar
o e-mail de quarta
ou não?
Alguém sabe?
Ah,
só vai mandar
da sexta.
Já passou?
Ele manda.
Manda da quarta?
Não é?
Se for relativo,
ele manda.
Entendeu ou não?
Ele só não mandaria
se você fixasse a data.
Entendeu ou não?
Então,
é bom ficar atento,
pessoal,
porque,
acho que foi ontem,
anteontem,
a Sara saiu já.
Teve um cliente
que aconteceu isso daí.
Ele pausou uma campanha
e a hora que ele ligou
mandou tudo de novo pra ele.
O Maltico pegou
e disse,
mandou o do dia,
mandou o do dia anterior.
Então, pessoal,
fica muito atento,
tá?
Nessa questão aqui
de você
pausar a campanha.
E eu recomendo
que você,
Aluísa,
eu pausei a campanha.
Lembra do esquema
lá do
modular?
Vamos supor
que ao invés
de ter uma campanha
que manda hoje,
depois da manhã,
depois da manhã,
eu crio três campanhas.
Então,
eu poderia pausar essa,
despausar as outras.
Então,
eu poderia pausar
a primeira campanha
pra que ela não
mexesse mais em ninguém novo,
mas as outras continuassem
mandando pra quem
já tinha entrado.
Então,
lembra da flexibilidade?
Fica mais flexível, né?
Então,
até nessas casas
que o Márcio falou, né?
Ah, Aluísa,
quinta-feira eu agendei.
Eu poderia
só agendar,
só habilitar,
só publicar
a campanha da sexta
pra rodar
pra quem tava nela já.
A campanha da segunda
e da quarta
e eu poderia
deixar desabilitar de novo.
Então,
eu não quero que ninguém
mais entre,
mas quem já entrou,
eu quero que rode, né?
Montando campanhas
independentes,
você consegue fazer isso daí.
Beleza, pessoal?
Essa questão aqui?
Tá aí um ponto,
um ponto legal, né?
De fazer.
Então, vamos lá.
Vamos abrir aqui
o editor da campanha.
Então,
depois que você preencheu
o que você precisa preencher,
né?
Você descreveu a campanha,
colocou o nome,
falou que todo mundo
pode coisar.
Aí, pessoal,
o que eu recomendo?
Deixa sempre despublicado.
Você só vai publicar a campanha
no dia que tiver certeza
que a luz está pronta,
100% pronta.
Verifiquei os e-mails,
verifiquei tudo,
tudo certinho.
Então, nesse dia,
você vai vir aqui
e vai marcar assim.
Até esse dia, pessoal,
não marca esse não aqui.
Por quê?
Porque aqui, ó,
aqui tem uma pegadinha, né?
Eu posso usar
duas origens
pra uma campanha.
Um formulário,
lembra da aula
do formulário
que eu falei
que tem um formulário
de campanha?
Assim que a pessoa
preenche o formulário,
ela já é
injetada
na campanha direto.
E eu tenho o segmento.
Então,
eu vou aplicar
uma tag no contato
ou eu vou fazer
um filtro.
Assim que a pessoa
entrar nesse segmento,
ela também vai poder
entrar aqui nessa campanha.
Eu posso ter várias
campanhas
usando o mesmo segmento, né?
Então,
se a pessoa entrou
no segmento,
entraria em todas
as campanhas,
se a pessoa
sair desse segmento,
ela sai
das outras campanhas.
Só que tem um truque
aqui, pessoal.
Eu vejo muita gente
fazer o seguinte,
deixar aqui
como publicado,
vem aqui
e monta aqui, ó.
Monta aqui,
pega um segmento
qualquer, né?
E começa a montar
ali a campanha.
Então, vem aqui,
escolhe lá um segmento,
contatos do Webner.
A campanha
está publicada.
Vem aqui
e fala assim,
ah, Luiz,
eu acho que eu vou mandar
um e-mail aqui
de boas-vindas.
E fecha,
salva.
O que acontece,
pessoal?
Vai todo mundo
entrar nessa campanha aí,
porque ela está ligada,
e só vai receber
aquele e-mail.
Aí acontece
o caso clássico, né?
Aí eu venho aqui,
eu edito
e mando mais um e-mail.
E aí eu chamo
no suporte.
Fala, Luiz,
minha campanha
não está funcionando.
está funcionando,
eu entrei,
eu recebi os dois e-mails.
Não, mas tem uma galera
que não recebeu o e-mail.
Por quê, pessoal?
Porque quando a pessoa
entrou na campanha,
só tinha um e-mail.
Então,
aquele segundo e-mail ali
que você colocou
vai ser só
para quem entrar
agora na campanha.
Pegaram essa parte aqui,
pessoal?
Essa pegadinha aqui?
Então,
evitar, tá?
De deixar
a campanha
publicada, tá bom?
Só publicar mesmo
quando tiver 100%
certo ali,
quando você tiver
realmente certeza
do que você está fazendo.
Alguma pergunta
em relação a isso daí?
Deixa eu remover aqui.
Outro ponto, pessoal,
que é importante aqui,
na campanha aqui,
é em relação
à fonte.
Por que eu não sou
partidário
do formulário
de campanha?
Porque às vezes
você vai montar
uma campanha
com quem vai se inscrever.
e às vezes
você quer pegar
a mesma campanha
e mandar
também
para quem
já é escrito.
Então,
se eu usar
um formulário
de campanha,
a opção
que eu tenho
é encaminhar
todo mundo
para a landing page
e fazer o cara
preencher o formulário
para daí
ele entrar aqui.
Quando eu uso
o segmento,
não.
Eu posso criar
um segmento
que fala assim,
ó,
pega todo mundo
que tem a tag webinar,
por exemplo.
Vou pegar aqui, ó,
contatos do webinar.
Todo mundo
tem a tag webinar.
E aí,
quem se inscrever
agora e receber
a tag vai entrar
e quem já está
na minha base
e já tem essa tag
também vai entrar.
Então,
eu consigo atender
os dois públicos.
Entendendo?
Então,
quem preencher
agora o form
vai ganhar a tag
e vai entrar
na campanha.
Quem já está
na base
e tem a tag
também vai entrar
na campanha.
Pegaram aqui,
pessoal,
essa parte aqui?
da origem
da campanha?
Alguma pergunta aí?
Agora,
quando eu uso
o formulário,
já não é assim,
né?
Então,
o formulário,
a única maneira
que eu tenho
de fazer a pessoa
entrar na campanha
é justamente
ir lá e pedir
para ela
preencher
esse formulário aqui.
Isso aqui também
é uma questão
lá da estratégia.
Lembra de você
pensar na campanha?
Essa campanha
aqui é para quem?
é só para novos
contatos?
Aí,
até tudo bem
você usar
um formulário
de campanha
e usar ele
aqui na campanha.
Aí,
tudo bem,
se for só
para novos
contatos.
Ah,
não,
Luiz,
aqui vai ser um mistão.
Aqui eu vou fazer
uma campanha
para a minha base
e eu vou fazer
também uma campanha
de redes sociais.
Então,
vai vir gente
que eu tenho
e gente
que eu não tenho.
Já recomendo
que vocês usem
o segmento,
né?
Aí,
fica mais flexível
para vocês.
Beleza?
Aqui,
pessoal,
essa parte
que é do início
da campanha?
Estou com uma dúvida
aqui,
Luiz.
O Zeca,
entrei aqui.
E Zeca?
Tudo bom?
Beleza.
Eu tenho
ajustado cada vez
mais as minhas
campanhas aqui,
não são mais
pequenininhas,
já tomaram
um corpinho
e eu tenho
essa dúvida
do exemplo
anterior.
Como que eu
atribuo a tag
no formulário?
Só por campanha,
né?
Porque o formulário
não tem na action
de tag,
ele tem action
de segmento.
O form
de campanha,
né?
O form
de campanha.
O form
autônomo,
ele tem
várias opções
lá.
Aqui,
eu vou criar
um form
autônomo.
O de campanha,
ele é bem limitado
aqui,
olha lá.
É curtinho,
isso mesmo.
Agora,
quando você escolhe
um autônomo,
ele te dá
mais opções.
Aqui,
olha lá,
alterar a etiqueta
do contato,
tá certo.
Eu faço um autônomo,
jogo ele
para a etiqueta,
aí já cai no segmento
e engata a campanha.
Nossa,
maravilhoso.
Às vezes,
eu quero,
numa campanha,
colocar uma parte
da base que eu já tenho,
mas eu também quero
que quem entrar ali
também faça parte
dessa campanha.
E aí,
eu uso a etiqueta
como controle,
né?
Então,
esse cara vai receber
o mesmo controle
que os outros já têm.
E é esse controle
que faz ele entrar
na campanha.
Show.
Matou mesmo a dúvida
aqui.
Valeu,
valeu.
Porque senão
eu tenho que fazer
aquele caminho,
né?
Eu tenho que mandar
um e-mail para o cara
entrar na minha landing page
para poder fazer
parte da campanha.
A gente conversou,
acho que foi na aula retrasada,
não sei,
na aula passada,
que o povo não curte.
Até a Rosa
não está aqui hoje,
a Rosa falou,
mas Luiz,
eu já tenho o cara
na base.
Eu vou fazer ele de novo
com o formulário?
Um clique só,
o cara está dentro
e já era.
Já era.
Legal.
Então,
assim,
aqui,
pessoal,
é uma,
é uma maneira
de você pensar a campanha.
E é importante
desde o começo
pensar isso aqui
para não começar errado.
Porque eu falei,
Luiz,
é uma campanha
que ela é exclusivamente
para novos contatos.
Imagina só,
pessoal,
uma campanha
de formulário
de contato,
por exemplo.
Beleza,
você marcar aqui.
Uma campanha
de um e-book
para receber o e-book.
Beleza também
você pôr
um formulário
de campanha.
Porque daí vai ter que,
a não ser que você
que você queira mandar
o e-book para a base,
né?
Mas daí você,
é preferível
você monta uma outra campanha,
monta um outro e-mail, né?
Mas aí tudo bem, né?
Fazer esse caminho.
Mas quando você quer misturar,
não tem jeito,
tem que ser o segmento.
Você aplica um filtro,
já põe uma galera ali,
e quando a pessoa
preencheu o formulário,
ela também vai entrar
ali nesse mesmo segmento
e vai entrar
na mesma campanha.
Alguma dúvida aqui, pessoal?
Nessa parte aqui
da fonte aqui
do contato?
Deixa eu voltar aqui.
Um outro ponto interessante
aqui, pessoal,
nessa,
nas campanhas, né?
O Malte
tem uma opção aqui,
ó,
de clonar.
Então,
fui lá,
montei a minha campanha,
né?
Já desenvolvi ela
bonitamente aqui, né?
Mandei a mensagem
para ela aqui, ó.
O Zeca faz
campanha bonita lá, né,
Zeca?
Uma lógica dele.
Melhorando,
melhorando.
O Zeca perdeu
o comecinho da aula,
o que eu falo
para o pessoal
poder quebrar
a campanha em partes.
Porque a hora
que trava uma parte,
até fica mais fácil
para identificar
que parte que travou,
ou caso você queira
modificar alguma coisa,
fica mais flexível
também para quem
já está na campanha,
entendeu?
Boa.
Aí, pessoal,
aqui no clonar,
o que acontece?
Ele vai clonar tudo, né?
O problema
é que, assim,
Ah, Luiz,
eu mando o e-mail
nessa campanha aqui,
eu mando o e-mail 25.
No clone,
ele vai mandar
o 25 também, né?
Então,
tem que ficar atento
com isso.
O que eu vejo
de problema
com o clonar,
e tem sempre,
é que o pessoal clona,
e entenda assim,
pessoal,
o Malte
vai controlar
a participação
numa campanha,
não pelo nome dela,
mas pelo ID dela,
que é esse número aqui, ó.
Então,
se eu tenho agora
mil leads
nessa campanha aqui,
o Zeca tem mil leads
na campanha aqui,
ele vem aqui e clona.
Ele clona e publica.
O que vai acontecer?
Eu vou ter duas campanhas
iguais, praticamente,
aqui, né?
O que vai acontecer aqui?
Essa campanha aqui,
a nova,
que é a campanha 5,
ela começa do zero.
Então,
como ela busca
o mesmo segmento,
ela é um clone,
ela manda os mesmos e-mails,
a campanha vai começar
de novo pra todo mundo.
Isso aqui, pessoal,
chove
desses casos
aqui no suporte.
Nossa,
Luiz,
eu clonei uma campanha
e tá repetindo os e-mails.
Eu sempre,
cara,
você clonou,
né?
Então,
ela é igual, né?
E aí,
só que eu entendo
que pra essa campanha 4 aqui,
as pessoas estão no fim já,
ela já acabou.
Pra esse clone
que tem um ID novo,
a campanha tá no começo
pra galera.
Ele vai fazer direitinho,
golzinho de novo.
Então,
fica muito atento, pessoal,
pra quando fazer um clone
de campanha,
deixar desabilitado,
né?
Porque é um ID novo,
é um novo item.
O malte começa
do zero.
Pegou aqui,
Tiago?
Pegou também,
ou Adonis?
Essa parte
de fazer o clone?
Peguei, peguei, peguei.
Peguei, sim.
Porque isso aí acontece...
Deixar despublicado,
trocar segmento, né?
Troca tudo, isso.
E depois publicar de novo.
É, cara,
o que acontece
disso aí, cara,
no dia a dia aqui,
a gente fica...
E é mesmo, né?
Porque, assim,
é um ID novo, né?
Então,
vocês têm que ter essa noção aí, tá?
Mesmo sendo um clone,
o Maltico não sabe
que o Zeca passou
pela campanha 4.
Na campanha 5,
o Zeca não passou ainda.
Ele vai mandar tudo de novo.
Aí...
É aquela história, né?
de arquivo,
de código, né?
É uma cópia, né?
Se você mandar rodar
o 1 e o 2,
tá a mesma coisa.
Vamos entrar em conflito.
E já aconteceu
do cara clonar a campanha
e não modificar nada
e mandar no mesmo dia
os e-mails.
E manda, né?
Pro Maltico,
é assim mesmo.
Entendeu?
Então, assim,
tem que ficar muito atento, pessoal.
Porque quem for trabalhar
com consultoria,
pra quem trabalha
com o próprio Maltico,
até que não vai acontecer
isso daí, né?
Você já tem o seu controle.
Mas, quando é consultoria,
você pega esses casos
que vem um problema pra você.
O problema é
o Maltico está duplicando e-mails.
Primeira coisa que eu olho,
campanha.
Pra ver se não está duplicada a campanha
e, às vezes,
esquece de mudar
um específico ali
e recebe duplicado mesmo, né?
Então, assim,
nossa, isso aí é, assim,
na minha listinha lá
de comportamentos padrão.
Ah, já tem a lista, né?
É, clonar campanha
é um item, né?
Então, assim,
o problema é
e-mail duplicado,
verificar campanha,
tá?
Assim,
a listinha minha de...
a minha listinha do suporte ali.
Aí,
nos contatos é
i, né?
Em vez de ou, né?
Também lá,
aquela dupla...
Aquele também.
Duplicou contatos,
verifique se tem
mais de uma chave
no contato.
90% das vezes tem.
E, Luiz,
deixa eu aproveitar
essa dúvida aí.
Essa coisa de duplicou campanha,
começa a mandar e-mail
pra um monte de gente,
é porque o gatilho
é o segmento, né?
Às vezes,
é o mesmo segmento.
Ah, tá aí.
O segmento já tá popular,
tem mil pessoas lá.
Já tá popular.
Começa a mandar e-mail e-mail,
tá certo.
É, no meu caso,
eu tenho...
Como eu tava fazendo por form,
já aprendi
não fazer mais agora,
é...
Aí não pode ser isso.
Eu não tinha problema.
É, eu duplicava
e pronto.
Dali pra frente
que ele vai...
Agora eu saquei.
Então, bacana.
E aí, como é que você resolve isso?
Já tem mil pessoas,
eu quero dali pra frente.
O que você faz no segmento?
Que eu vou ter esse problema
daqui a pouco.
Então, é o que eu falei pra eles, né?
Assim,
é...
Por ser ideia diferente,
não tem como controlar.
O ideal seria
você criar uma campanha
com outro segmento.
Isso.
E verificar pela data
que a pessoa entrou,
por exemplo.
Entendeu?
Então,
e aí, assim,
vamos posicionar.
A pessoa,
por exemplo,
a pessoa tem que ter entrado
nessa semana,
então você verifica
pela data
ou tem que ter
uma tag específica.
Então,
quem entrar nessa semana
vai entrar,
mas quem tá na base
tem uma tag específica
também entra.
Entendeu?
Essa é a maneira...
Geralmente,
a gente duplica a campanha
pra aproveitar
a mesma estrutura dela.
Mas,
na maioria das vezes,
eu tenho que trocar
o segmento também,
dependendo do caso.
Entendeu?
São controles
de tag, né?
Ou de segmento
que você faz
pra poder garantir isso.
que eu falei pra eles,
né?
Que assim,
a abordagem que a gente
mais usa,
ou que a gente sugere
sempre,
é pensar nas campanhas
em pequenas partes.
Porque pelo modo
como o Maltic funciona,
né?
Então,
a pessoa vai entrar
na campanha,
o Maltic vai criar
um snapshot
da campanha ali pra ela.
Às vezes,
você quer adicionar item,
remover item,
e se ela já estiver
na campanha
e já chegou
naquele ponto ali,
aquela adição
que você fez
não funciona pra ela.
Só funciona
pra quem entrar
novo no contato.
Agora,
se você usar
a abordagem
de múltiplos campanhas,
então imagina assim,
imagina você ter
um campo lá,
campo etapa.
Etapa campanha X,
por exemplo.
Então,
eu entrei na campanha,
no primeiro dia
da minha campanha.
Então,
o campo etapa
tá com valor 1.
Aí você vai lá,
manda um e-mail pra mim,
tudo,
esperou um dia
ou uma hora,
manda de novo,
manda um SMS.
A última açãozinha lá
é assim,
ó,
espera um dia
e muda o valor
pra dois.
Aí eu saio
desse segmento
que filtra eu como um,
entro no segmento
que filtra eu como dois,
e aí começa a rodar
isso aqui pra mim.
Entendeu?
O legal aqui,
Zeca,
se você mudar o 3,
o 4,
assim como eu tô aqui ainda,
beleza,
o problema é o dia
que eu entrar na campanha 3,
se você fizer uma alteração
e eu já estiver nela,
aí perde,
entendeu?
Mas assim,
você ainda pode mexer na 4,
pode mexer na 5 ainda,
entendeu?
Sim.
E eu falei pra eles,
às vezes você faz isso
porque você quer mesmo
pular etapas,
né?
Então eu falei assim,
ah, Luiz,
esses caras aqui
já passaram pelo meu
e-mail de boas-vindas,
que é a minha etapa 1
de uma outra campanha.
Então,
esses caras,
eu vou verificar,
o cara já recebeu
tal e-mail
ou participar de tal campanha,
sim.
Então eu vou colocar,
eu já vou alterar
o campinho dele
pra 2.
Então pula o dia 1 dele.
Ele já começa no dia 2,
entendeu?
Boa.
Então sim,
é...
Ponteiros.
É,
tipo ponteiro mesmo,
fica mais modular,
entendeu?
Porque internamente
o Malch não tem esse controle,
ele vai executar aquilo ali
e pronto,
entendeu?
Mas às vezes você fala
pra ele,
você quer parar também,
você fala,
Luiz,
eu quero parar a campanha aqui.
E você fala assim,
eu quero parar a campanha 1
pra que ninguém mais entre,
mas eu posso deixar
as outras ligadas
pra que quem já tá
termine,
por exemplo.
Ou então você fala assim,
ah não,
eu quero,
eu vou modificar aqui
a campanha 1,
eu vou mandar eles
pra outra sequência
que eu fiz
a partir de hoje,
mas quem já estava,
eu quero que chegue
até a etapa 9
da outra série,
vamos dizer assim,
sabe?
Então fica bem mais flexível,
sabe?
Pra trabalhar, né?
O problema é...
Complexo o que você quiser, né?
Pensar a cabeça sua
e entender isso aí,
porque eu falei
pra eles anotarem,
pessoal,
vai no papel lá,
escreve no papel...
Desenha primeiro,
depois você vai fazer.
Aí você faz,
porque senão,
assim,
no mundo do Maltic,
alterar a campanha
é um problema, né?
Assim,
eles ainda não chegaram
num ponto legal
de tratar isso.
Então a gente tem que evitar
acontecer isso,
entendeu ou não?
E como assim,
eu falei pra eles, né?
Ou você altera
porque não projetou
e deu errado
e tá errado,
ou você altera
porque o negócio mudou mesmo, né?
O Zeca que faz
o lançamento de curso,
ele sabe,
ele planeja, né, Zeca?
Mas na hora que foi pra rodar
é outra história,
entendeu ou não?
Começa a quebrar tudo.
Começa a quebrar as coisas,
aí você tem que saber
onde parou
pra poder continuar,
ou então você fala assim,
nossa, cara,
eu vou querer colocar
mais alguns dias aqui,
eu vou querer estender
o meu lançamento.
Mesma coisa,
vai estender pra quem, né?
E aí você vai poder ir lá
pôr mais e-mails
pro final dela,
ou ele quer,
ele percebeu
que a copy dele
do primeiro e-mail
não tava legal,
ele vai poder mudar também.
Então assim,
pensar em módulos
fica melhor, né?
Pessoal,
alguma pergunta aqui
em relação a isso daqui?
Tá tranquilo?
Tá tranquilo?
A gente vai pausar então,
aí a gente acessa
a próxima aula
nas três
que eu vou mostrar
aonde tá o coração aqui,
como é que funciona
esses treinos aqui
das ações,
a campanha,
as decisões,
as condições,
aí, beleza?
Aí a gente volta
no outro link
que eu vou pôr no grupo,
tá bom?
Tranquilo?
Tiago?
Beleza, Luiz.
Beleza, até já.
Cinco minutinhos
e a gente já volta, tá?
No próximo link lá.
Beleza, então.
Valeu.
Um abraço, pessoal.
