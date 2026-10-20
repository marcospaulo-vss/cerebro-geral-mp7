---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F158"
message_id: 160
tamanho_mb: 177.97
atualizado: 2026-10-19
---

# #F158 18. Estruturas Condicionais com IF

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `177.97 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] Outro ponto muito importante do N8N, é um outro node, um outro core node, que é fundamental e vai fazer parte do seu dia a dia, é o node if, então você vai poder adicionar aí, pesquisar aqui por if, que é a famosa estrutura C da programação, tá?
[00:26 - 00:34] Esse node if, pessoal, eu tenho aqui esse node de exemplo, eu vou rodar esse workflow aqui, ele já tem aqui um input de exemplo, tá bom?
[00:36 - 00:50] Esse cara aqui, ele vai funcionar de uma maneira bem interessante para o seguinte, ele vai te dar dois outputs, um output caso as verificações que você faça sejam verdadeiras,
[00:50 - 00:56] E um outro output, caso as verificações sejam falsas, tá bom?
[00:56 - 00:57] Deem negativo
[00:57 - 01:01] Então você vai conseguir fazer uma bifurcação do seu workflow
[01:01 - 01:10] Pessoal, um dos pontos principais do N8N, se você for comparar ele visualmente com o Zapper, por exemplo, é que no Zapper não é tão intuitivo como é que funciona o if
[01:10 - 01:14] E no Zapper eu não posso rodar código no if, né?
[01:15 - 01:26] No make, para quem já usou o make, ou ainda usava o antigo integromate, ele ainda é um pouquinho mais poderoso do que o do Zapper, mas ele perde o poder de N8N também
[01:26 - 01:30] Pelo simples fato de eu poder rodar código aqui, a gente vai ver no próximo curso, né?
[01:31 - 01:34] Que é o curso de expressões, de extensões e expressões
[01:34 - 01:41] Vocês vão ver a quantidade de código, de uma linhazinha que você pode rodar ali e que resolve muito problema para a gente
[01:41 - 01:45] Então pessoal, esse node aqui, ele é fundamental
[01:45 - 01:48] Você vai usar if para fazer comparações de informação
[01:48 - 01:51] Dando um exemplo para vocês, tá gente?
[01:51 - 01:53] Vou dar um exemplo bem simples
[01:53 - 01:57] Muitos de vocês vão utilizar o N8N para mensageria
[01:57 - 01:58] O que é mensageria?
[01:58 - 02:01] É você poder enviar notificação para o usuário
[02:01 - 02:05] Você poder fazer um tipo de fila e enviar mensagem para as pessoas, tá?
[02:06 - 02:08] Então, Aloysio, eu vou enviar aqui uma notificação para o lead
[02:08 - 02:10] Pessoal, vou dar um exemplo para vocês, tá?
[02:10 - 02:12] Vamos supor que vocês estão usando o Maltic
[02:12 - 02:14] Então o Maltic vai enviar para cá
[02:14 - 02:16] Essa mensagem
[02:16 - 02:18] E o Maltic, ele tem um recurso que é o Lead Score
[02:18 - 02:21] Você pode dar uma pontuação para o contato
[02:21 - 02:23] Então você pode dizer assim, ó
[02:23 - 02:26] Se for um contato que tenha mais de 50 pontos
[02:26 - 02:27] Ou seja, um cara super quente
[02:27 - 02:32] Eu vou mandar para ele a notificação pela API oficial do WhatsApp
[02:32 - 02:33] Eu vou fazer um if aqui
[02:33 - 02:36] Eu vou comparar quantos pontos o cara tem
[02:36 - 02:37] Ele tem mais de 50?
[02:37 - 02:38] Sim
[02:38 - 02:40] Então ele vai para o true aqui, ó
[02:40 - 02:42] Vocês podem ver, pessoal, que ele vai ter um true aqui, ó
[02:42 - 02:45] Então esse true aqui significa que
[02:45 - 02:47] A comparação que eu fiz deu verdadeiro
[02:47 - 02:49] Então o meu workflow
[02:49 - 02:52] Ele vai continuar aqui para cima
[02:52 - 02:53] Do true para frente, ó
[02:53 - 02:55] Então eu vou bifurcar aqui o meu workflow
[02:55 - 02:58] Ah não, eu recebi aqui um lead que ele tem 30 pontos
[02:58 - 03:01] Então para esse cara
[03:01 - 03:03] Ele deu falso para ele então, né?
[03:03 - 03:05] Porque a condição que eu fiz é maior
[03:05 - 03:06] Maior igual a 50
[03:06 - 03:07] Deu falso
[03:07 - 03:09] Então eu vou enviar aqui pela Evolution, por exemplo
[03:09 - 03:13] Só dando um exemplo assim de lead score
[03:13 - 03:15] Simples para vocês entenderem, tá gente?
[03:15 - 03:19] Então vocês vão usar isso aqui muito no seu dia a dia
[03:19 - 03:21] Muito, muito, muito no seu dia a dia, tá gente?
[03:21 - 03:23] Esse node if, ele é bem simples
[03:23 - 03:25] Bem simples mesmo de entender
[03:25 - 03:28] Eu vou fazer para vocês aqui uma comparaçãozinha
[03:28 - 03:30] Bem simples, tá gente?
[03:30 - 03:31] Vocês me perdoem aí, tá?
[03:32 - 03:33] Mas só para vocês entenderem como é que ele funciona
[03:33 - 03:35] Então olha só
[03:35 - 03:35] Ele tem aqui, ó
[03:35 - 03:37] Valor 1 e valor 2
[03:37 - 03:39] E eu posso colocar, pessoal
[03:39 - 03:41] Mais de uma condição
[03:41 - 03:42] E colocar aqui, ó
[03:42 - 03:43] Essa condição
[03:43 - 03:44] Ela é e ou ou
[03:44 - 03:45] Tá?
[03:46 - 03:46] E, pessoal
[03:46 - 03:48] Quando você usa uma condição e
[03:48 - 03:50] Você está falando que
[03:50 - 03:51] Essa condição aqui
[03:51 - 03:52] Tem que ser verdadeira
[03:52 - 03:53] E essa também
[03:53 - 03:56] Se as duas forem verdadeiras
[03:56 - 03:57] Ele vem aqui para o verdadeiro
[03:57 - 03:59] Se uma das duas falhar
[03:59 - 04:01] Ele cai no falso
[04:01 - 04:03] Quando você usa ou
[04:03 - 04:04] Já é o contrário
[04:04 - 04:06] Qualquer uma das duas
[04:06 - 04:07] Que der verdadeiro
[04:07 - 04:08] Ele vem para o true
[04:08 - 04:10] Ele só vai para o falso
[04:10 - 04:11] Se as duas derem falso
[04:11 - 04:13] Então se as duas derem falso
[04:13 - 04:14] Vai para o falso
[04:14 - 04:15] Qualquer outra situação
[04:15 - 04:16] A primeira deu verdadeiro
[04:16 - 04:18] A segunda deu falso
[04:18 - 04:19] Vem para o true
[04:19 - 04:20] A primeira deu falso
[04:20 - 04:21] A segunda deu verdadeiro
[04:21 - 04:22] Vem para o true
[04:22 - 04:23] As duas dão verdadeiro
[04:23 - 04:24] Vem para o true
[04:24 - 04:24] Tá?
[04:24 - 04:26] Então é importante entender, pessoal
[04:26 - 04:27] Quando você usa o e
[04:27 - 04:28] O end aqui, ó
[04:28 - 04:30] Tudo que você colocar aqui, ó
[04:30 - 04:30] Tem que bater
[04:30 - 04:32] Tem que dar verdadeiro
[04:32 - 04:34] Só se tudo que tiver que bater
[04:34 - 04:36] Ele vem para branch e true
[04:36 - 04:38] Se qualquer um deles falhar
[04:38 - 04:39] Ele vai para falhar
[04:39 - 04:41] Luiz, eu coloquei 10 verificações
[04:41 - 04:42] 9 deu positivo
[04:42 - 04:43] Uma falhou
[04:43 - 04:44] Vai vir para o falso
[04:44 - 04:45] Porque o e
[04:45 - 04:47] Tudo tem que ser verdadeiro
[04:47 - 04:47] Tá?
[04:47 - 04:48] No or
[04:48 - 04:50] Qualquer um
[04:50 - 04:51] Um pelo menos
[04:51 - 04:52] Tem que dar verdadeiro
[04:52 - 04:53] Se um der verdadeiro
[04:53 - 04:55] Deu true
[04:55 - 04:57] Se todos derem falso
[04:57 - 04:58] Deu falso
[04:58 - 04:58] Tá bom, pessoal?
[04:58 - 04:58] Então
[04:58 - 05:00] Isso aqui é importante
[05:00 - 05:00] Ficar bem claro
[05:00 - 05:01] Para vocês
[05:01 - 05:03] De como que ele funciona
[05:03 - 05:03] Tá?
[05:03 - 05:04] Então aqui, por exemplo
[05:04 - 05:06] Eu vou fazer uma verificaçãozinha
[05:06 - 05:07] Bem, bem simples mesmo
[05:07 - 05:08] Para vocês
[05:08 - 05:09] Eu tenho aqui, ó
[05:09 - 05:10] Esse aqui é um webhook
[05:10 - 05:11] Do hotmart
[05:11 - 05:11] Tá?
[05:12 - 05:13] É um webhook bem simples
[05:13 - 05:14] Do hotmart
[05:14 - 05:17] É um evento aqui
[05:17 - 05:18] De purchase approved
[05:18 - 05:20] Então eu vou clicar aqui
[05:20 - 05:22] Eu vou arrastar para cá
[05:22 - 05:24] Então eu coloquei ali, ó
[05:24 - 05:25] O valor 1
[05:25 - 05:27] O valor 2, pessoal
[05:27 - 05:28] Eu quero comparar
[05:28 - 05:30] Se esse evento
[05:30 - 05:30] É o evento
[05:30 - 05:32] Purchase approved
[05:32 - 05:33] Pode ver, pessoal
[05:33 - 05:34] Então eu vou pegar esse valor
[05:34 - 05:36] E eu vou informar
[05:36 - 05:38] Através dessa condição aqui, ó
[05:38 - 05:39] E olha a quantidade
[05:39 - 05:40] De condições
[05:40 - 05:42] Que o Renate ainda dá para a gente
[05:42 - 05:44] Como eu estou trabalhando com texto
[05:44 - 05:45] Pode ver que ele é um texto, né?
[05:45 - 05:46] Tem um azinho ali
[05:46 - 05:46] Não tem, ó
[05:46 - 05:47] No meu esquema
[05:47 - 05:49] E eu gosto de ver os dados
[05:49 - 05:50] Pelo esquema
[05:50 - 05:51] Ou gosto de ver os dados
[05:51 - 05:51] Pelo JSON
[05:51 - 05:53] Porque eu consigo ver
[05:53 - 05:54] O tipo de dado dele
[05:54 - 05:54] Então pode ver
[05:54 - 05:55] O que está verdinho aqui
[05:55 - 05:56] É número
[05:56 - 05:57] O que está em azulzinho aqui
[05:57 - 05:59] É texto, tá?
[05:59 - 06:00] Então aqui no meu caso, né?
[06:00 - 06:01] Nesse esquema aqui
[06:01 - 06:03] Você pode ver que ele vai ter aqui
[06:03 - 06:04] Tudo
[06:04 - 06:04] Aqui, ó
[06:04 - 06:06] O create on date
[06:06 - 06:06] É um número
[06:06 - 06:07] Está com uma cerquinha ali
[06:07 - 06:09] O restante de tudo é texto, né?
[06:09 - 06:11] Então aqui, pessoal, ó
[06:11 - 06:12] Então como ele é texto
[06:12 - 06:13] Eu vou fazer uma comparação
[06:13 - 06:14] De texto com ele
[06:14 - 06:16] Lembra que no NETN
[06:16 - 06:17] Eles estão começando agora
[06:17 - 06:18] A implementar essa
[06:18 - 06:22] Esses glifzinhos aqui
[06:22 - 06:23] De imagem
[06:23 - 06:24] Então, ó
[06:24 - 06:25] Tudo que é A é texto
[06:25 - 06:25] Tudo que é hashtag
[06:25 - 06:26] É número
[06:26 - 06:27] Tudo que é calendário
[06:27 - 06:28] É data e hora
[06:28 - 06:29] Tudo que é checkbox
[06:29 - 06:29] É boleano
[06:29 - 06:30] Tudo que é listinha
[06:30 - 06:31] É array
[06:31 - 06:31] Tudo que é um quadradinho
[06:31 - 06:32] É um objeto
[06:32 - 06:33] Então aqui, ó
[06:33 - 06:35] Eu vou ter uma série
[06:35 - 06:36] De comparações
[06:36 - 06:37] Que eu posso fazer
[06:37 - 06:39] Com esses dados aqui
[06:39 - 06:40] No meu caso aqui, pessoal
[06:40 - 06:41] Eu vou usar o igual
[06:41 - 06:43] Então, se
[06:43 - 06:45] O campo
[06:45 - 06:46] Event
[06:46 - 06:47] Tiver com valor
[06:47 - 06:48] Por chase
[06:48 - 06:49] Approved
[06:49 - 06:50] Ele vem pro true
[06:50 - 06:51] Se não
[06:51 - 06:52] Ele vem pro false
[06:52 - 06:53] Pode ver
[06:53 - 06:53] Ele pintou aqui
[06:53 - 06:54] A linha do verdinho
[06:54 - 06:56] Significa que é true
[06:56 - 06:57] Vamos supor
[06:57 - 06:58] Que eu quero verificar
[06:58 - 06:58] Aqui, ó
[06:58 - 06:58] Não, beleza
[06:58 - 06:59] O aprovado
[06:59 - 07:00] Quando a pessoa compra
[07:00 - 07:01] Eu vou ter lá
[07:01 - 07:02] O completed
[07:02 - 07:04] Que é quando passou
[07:04 - 07:05] Lá uma semana
[07:05 - 07:06] Do período ali
[07:06 - 07:07] Por lei, né
[07:07 - 07:08] Que ela pode pedir
[07:08 - 07:09] Reembolso
[07:09 - 07:10] Tá, então
[07:10 - 07:10] Eu quero saber
[07:10 - 07:11] Se é um
[07:11 - 07:11] Por chase
[07:11 - 07:12] Completed
[07:12 - 07:13] Deu como falso, ó
[07:13 - 07:14] Por quê?
[07:14 - 07:15] Porque o valor
[07:15 - 07:15] Que está aqui
[07:15 - 07:16] É por chase
[07:16 - 07:16] Approved
[07:16 - 07:18] Então, são esses
[07:18 - 07:19] Pequenos ifzinhos
[07:19 - 07:19] Pessoal
[07:19 - 07:20] Essas pequenas
[07:20 - 07:21] Bifurcações
[07:21 - 07:22] Então, se fosse
[07:22 - 07:23] Por exemplo
[07:23 - 07:23] Um por chase
[07:23 - 07:24] Approved
[07:24 - 07:25] Eu vou
[07:25 - 07:25] Vim aqui
[07:25 - 07:26] Eu vou continuar
[07:26 - 07:27] Meu workflow
[07:27 - 07:28] Aqui, por exemplo
[07:28 - 07:29] Eu vou mandar
[07:29 - 07:29] Uma notificação
[07:29 - 07:30] Olá, José
[07:30 - 07:31] Bem-vindo aí
[07:31 - 07:33] A Promovweb
[07:33 - 07:33] Tá
[07:33 - 07:35] Se foi falso
[07:35 - 07:37] Ou seja
[07:37 - 07:38] A pessoa já comprou
[07:38 - 07:40] Ela passou o período
[07:40 - 07:40] Que ela poderia
[07:40 - 07:42] Pedir um reembolso
[07:42 - 07:43] Ela não pediu
[07:43 - 07:44] Um reembolso
[07:44 - 07:45] Então, eu posso
[07:45 - 07:46] Vim aqui no meu CRM
[07:46 - 07:47] E confirmar
[07:47 - 07:48] Por exemplo
[07:48 - 07:49] Que aquela compra
[07:49 - 07:51] Foi realmente efetivada
[07:51 - 07:51] No meu caso
[07:51 - 07:51] Aqui, pessoal
[07:51 - 07:52] Eu não considero
[07:52 - 07:53] Nesse período
[07:53 - 07:54] De sete dias
[07:54 - 07:55] Que as compras
[07:55 - 07:56] Feitas no período
[07:56 - 07:56] De reembolso
[07:56 - 07:57] São confirmadas
[07:57 - 07:58] Eu só confirmo
[07:58 - 07:59] Ela, só registro
[07:59 - 08:00] Ela depois
[08:00 - 08:00] Do período
[08:00 - 08:01] De sete dias
[08:01 - 08:02] Então, eu faço
[08:02 - 08:03] Esse por chase
[08:03 - 08:04] É a completed
[08:04 - 08:04] Aqui, né
[08:04 - 08:06] É o que eu mais uso
[08:06 - 08:06] Aqui pra poder fazer
[08:06 - 08:07] WebRug
[08:07 - 08:08] Da NateN
[08:08 - 08:09] Então, o cara comprou
[08:09 - 08:10] Eu não considero ainda
[08:10 - 08:12] Que eu vendi
[08:12 - 08:12] Eu vou esperar
[08:12 - 08:13] Uma semana
[08:13 - 08:14] Pra poder considerar
[08:14 - 08:15] Que eu vendi
[08:15 - 08:16] Porque senão
[08:16 - 08:16] Eu vou ter que lançar
[08:16 - 08:17] Um montão de coisa
[08:17 - 08:18] Ele pediu o reembolso
[08:18 - 08:19] Eu vou ter que ficar pagando
[08:19 - 08:19] Um monte de coisa
[08:19 - 08:21] Aí é muito trabalho
[08:21 - 08:23] Lembra do Jaimin carteiro
[08:23 - 08:24] Eu quero evitar a fadiga
[08:24 - 08:25] Eu vivo desse modo
[08:25 - 08:26] Então, assim
[08:26 - 08:28] A gente pode fazer assim
[08:28 - 08:29] Ainda que
[08:29 - 08:31] Nessa opção de string
[08:31 - 08:31] Olha só
[08:31 - 08:33] O existe
[08:33 - 08:35] O existe, pessoal
[08:35 - 08:36] É o seguinte
[08:36 - 08:36] Tá vendo que
[08:36 - 08:37] Esse campo event
[08:37 - 08:38] Aqui
[08:38 - 08:40] Esse campo event
[08:40 - 08:41] Ele tem um valor
[08:41 - 08:42] Nele
[08:42 - 08:43] Então
[08:43 - 08:45] Por ele ter um valor
[08:45 - 08:46] Esse campo existe
[08:46 - 08:48] Esse campo
[08:48 - 08:49] Poderia estar nulo
[08:49 - 08:51] Ele poderia ter um valor
[08:51 - 08:51] Nulo nele
[08:51 - 08:52] Só que
[08:52 - 08:53] Mesmo ele tendo
[08:53 - 08:54] Um valor nulo
[08:54 - 08:55] Ele ainda existe
[08:55 - 08:57] Agora
[08:57 - 08:57] Agora se eu venho aqui
[08:57 - 08:58] E crio o campo
[08:58 - 08:59] Event 5
[08:59 - 09:01] O campo event 5
[09:01 - 09:02] Não existe
[09:02 - 09:03] Tá
[09:03 - 09:03] Então
[09:03 - 09:04] Esse existes aqui
[09:04 - 09:06] Ele verifica
[09:06 - 09:07] Se o seu payload
[09:07 - 09:09] Tem aquele campo
[09:09 - 09:10] Independente do valor
[09:10 - 09:10] Que tem lá
[09:10 - 09:11] Ele pode existir
[09:11 - 09:12] Ele pode ser nulo
[09:12 - 09:13] Mas ele ainda existe
[09:13 - 09:14] Ele existe
[09:14 - 09:15] E não tem nada dentro dele
[09:15 - 09:16] Ele é um copo vazio
[09:16 - 09:17] Tá
[09:17 - 09:18] Eu estou verificando
[09:18 - 09:19] Se o copo existe
[09:19 - 09:20] Se ele existe
[09:20 - 09:21] Então isso aqui
[09:21 - 09:21] É muito legal, pessoal
[09:21 - 09:22] Para vocês poderem fazer
[09:22 - 09:23] Algumas validações
[09:23 - 09:25] Se a informação chegou
[09:25 - 09:25] Tá
[09:25 - 09:27] Eu tenho um existe
[09:27 - 09:28] E o não existe
[09:28 - 09:29] Eu vou ter o empty
[09:29 - 09:30] O vazio
[09:30 - 09:31] Ou seja
[09:31 - 09:32] Ele existe
[09:32 - 09:34] Mas não tem nenhuma informação
[09:34 - 09:35] Dentro dele
[09:35 - 09:36] Mas o campo está lá
[09:36 - 09:37] Ele foi declarado
[09:37 - 09:38] Ele está lá dentro
[09:38 - 09:39] Tá
[09:39 - 09:40] Então o existe
[09:40 - 09:42] Verifica se o campo está lá
[09:42 - 09:43] E o empty
[09:43 - 09:44] O empty empty
[09:44 - 09:46] Verifica se tem informação
[09:46 - 09:47] Dentro dele
[09:47 - 09:47] Tá
[09:47 - 09:48] Então são
[09:48 - 09:49] Comparações diferentes
[09:49 - 09:51] O igual
[09:51 - 09:52] Como o próprio nome diz
[09:52 - 09:53] Vai verificar se está igual
[09:53 - 09:53] Pessoal
[09:53 - 09:54] Esse igual aqui
[09:54 - 09:56] Ele é case sensitive
[09:56 - 09:57] Quer dizer o que
[09:57 - 09:57] Quer dizer
[09:57 - 09:58] Como no hotmart
[09:58 - 10:00] Ele me mandou a informação
[10:00 - 10:01] Tudo em maiúsculo
[10:01 - 10:04] Eu vou ter que fazer a verificação
[10:04 - 10:05] Perfeitamente como está lá
[10:05 - 10:06] Tudo em maiúsculo
[10:06 - 10:07] Tá bom
[10:07 - 10:08] Então esse igual aqui
[10:08 - 10:09] Ele é igual mesmo
[10:09 - 10:10] Inclusive
[10:10 - 10:11] Espaço em branco
[10:11 - 10:11] Acento
[10:11 - 10:12] Tudo
[10:12 - 10:12] Tá bom
[10:12 - 10:13] Não é igual
[10:13 - 10:14] Então é igual
[10:14 - 10:15] Ou não é igual
[10:15 - 10:16] Tá
[10:16 - 10:17] O contain
[10:17 - 10:18] O contain é legal
[10:18 - 10:20] Eu poderia vir aqui no contain
[10:20 - 10:21] Por exemplo
[10:21 - 10:21] E verificar
[10:21 - 10:23] Tem a palavrinha
[10:23 - 10:24] Purchase
[10:24 - 10:25] No evento
[10:25 - 10:27] Então eu vou ter
[10:27 - 10:27] Purchase
[10:27 - 10:28] Completed
[10:28 - 10:28] E eu vou ter
[10:28 - 10:29] Purchase
[10:29 - 10:30] Approved
[10:30 - 10:31] Então tem
[10:31 - 10:32] Tem a palavrinha
[10:32 - 10:32] Purchase
[10:32 - 10:32] Assim
[10:32 - 10:34] Dentro do evento
[10:34 - 10:34] Então ele vai
[10:34 - 10:35] Ele vai dar como true
[10:35 - 10:37] Ou o não contain
[10:37 - 10:38] Também é interessante
[10:38 - 10:39] Tá
[10:39 - 10:40] Por quê?
[10:40 - 10:41] Porque esse contain
[10:41 - 10:41] Pessoal
[10:41 - 10:43] Ele é independente
[10:43 - 10:44] De qual parte
[10:44 - 10:45] Que está essa palavra
[10:45 - 10:46] No meu caso
[10:46 - 10:46] Aqui
[10:46 - 10:47] O purchase
[10:47 - 10:47] Está no começo
[10:47 - 10:49] Mas poderia estar no fim
[10:49 - 10:51] Ele vai verificar
[10:51 - 10:52] Se existe lá
[10:52 - 10:53] Não aonde está
[10:53 - 10:53] Tá bom?
[10:54 - 10:55] Esse de baixo
[10:55 - 10:55] Aqui
[10:55 - 10:56] O start with
[10:56 - 10:57] Faz a mesma coisa
[10:57 - 10:59] Só que ele verifica
[10:59 - 10:59] Se está no começo
[10:59 - 11:00] Então
[11:00 - 11:01] A palavra
[11:01 - 11:02] Começa
[11:02 - 11:03] Como purchase
[11:03 - 11:03] No meu caso
[11:03 - 11:04] Aqui sim
[11:04 - 11:05] Ela começa
[11:05 - 11:06] Como purchase
[11:06 - 11:07] Então entraria
[11:07 - 11:08] Se ela tivesse
[11:08 - 11:08] Purchase
[11:08 - 11:09] No final dela
[11:09 - 11:10] Ele não entraria
[11:10 - 11:11] Nesse daqui
[11:11 - 11:12] Ela não
[11:12 - 11:13] Começa
[11:13 - 11:15] Com purchase
[11:15 - 11:16] No meu caso
[11:16 - 11:16] Aqui
[11:16 - 11:17] O ends
[11:17 - 11:20] Ela termina
[11:20 - 11:20] Com tal coisa
[11:20 - 11:21] Então a minha
[11:21 - 11:22] A minha frase
[11:22 - 11:23] Aqui é
[11:23 - 11:23] Purchase
[11:23 - 11:24] Approved
[11:24 - 11:26] Eu estou verificando
[11:26 - 11:26] Purchase
[11:26 - 11:27] Ela não termina
[11:27 - 11:28] Com purchase
[11:28 - 11:28] Ela termina
[11:28 - 11:29] Com Approved
[11:29 - 11:30] Então pessoal
[11:30 - 11:31] É muito comum
[11:31 - 11:32] Vocês usarem
[11:32 - 11:33] Esse tipo de validação
[11:33 - 11:34] Que é para trabalhar
[11:34 - 11:34] Com seus dados
[11:34 - 11:35] Nos seus workflows
[11:35 - 11:37] Um outro exemplo
[11:37 - 11:38] Bem legal pessoal
[11:38 - 11:39] Bem legal mesmo
[11:39 - 11:40] Que eu já fiz aqui
[11:40 - 11:42] Para quem não usa
[11:42 - 11:42] Maltic
[11:42 - 11:43] O Maltic
[11:43 - 11:43] Não tem como fazer
[11:43 - 11:44] Isso internamente dele
[11:44 - 11:46] Mas para quem
[11:46 - 11:47] Não usa Maltic
[11:47 - 11:48] E quer usar
[11:48 - 11:48] O Enet
[11:48 - 11:49] E tentar mandar e-mail
[11:49 - 11:50] Você pode falar
[11:50 - 11:50] Assim
[11:50 - 11:52] No meu caso
[11:52 - 11:52] Aqui eu uso
[11:52 - 11:53] Da Promoveb
[11:53 - 11:53] Eu uso
[11:53 - 11:54] O Google Workspace
[11:54 - 11:55] Então o e-mail
[11:55 - 11:56] Da pessoa
[11:56 - 11:57] Termina como
[11:57 - 11:57] Arroba
[11:57 - 11:57] Gmail
[11:57 - 11:58] .com
[11:58 - 11:59] Sim
[11:59 - 12:00] Então
[12:00 - 12:01] Endswitch
[12:01 - 12:02] Arroba
[12:02 - 12:02] Gmail
[12:02 - 12:03] .com
[12:03 - 12:05] Eu envio
[12:05 - 12:05] Do meu
[12:05 - 12:05] Node
[12:05 - 12:06] Gmail
[12:06 - 12:06] Porque daí
[12:06 - 12:07] Sai para o meu
[12:07 - 12:07] E-mail
[12:07 - 12:07] Aqui mesmo
[12:07 - 12:08] Minha taxa de entrega
[12:08 - 12:09] Vai ser muito maior
[12:09 - 12:11] Não termina
[12:11 - 12:11] Com
[12:11 - 12:12] Arroba
[12:12 - 12:12] Gmail
[12:12 - 12:13] Então eu envio
[12:13 - 12:14] Lá pelo meu
[12:14 - 12:15] Amazon SES
[12:15 - 12:16] Por exemplo
[12:16 - 12:17] Então você poderia
[12:17 - 12:18] Fazer essa
[12:18 - 12:19] Simples verificação
[12:19 - 12:21] Para aplicar um
[12:21 - 12:21] Hackzinho
[12:21 - 12:22] De entregabilidade
[12:22 - 12:23] Nos seus e-mails
[12:23 - 12:24] Então é bem interessante
[12:24 - 12:26] Trabalhar com esses strings
[12:26 - 12:27] Verificando essas informações
[12:27 - 12:29] E por fim
[12:29 - 12:30] Eu vou ter aqui
[12:30 - 12:31] O rejex
[12:31 - 12:32] Que você vai poder
[12:32 - 12:33] Aplicar uma expressão
[12:33 - 12:34] Regular
[12:34 - 12:35] Então você vai
[12:35 - 12:37] Você só escrever
[12:37 - 12:37] Aqui
[12:37 - 12:38] Você vem
[12:38 - 12:39] E aplica
[12:39 - 12:40] Uma expressão
[12:40 - 12:40] Regular
[12:40 - 12:42] Para ele poder
[12:42 - 12:43] Testar
[12:43 - 12:44] O seu texto
[12:44 - 12:45] Aqui
[12:45 - 12:45] Então
[12:45 - 12:46] Aqui eu estou verificando
[12:46 - 12:47] Se ele começa
[12:47 - 12:48] Com
[12:48 - 12:49] Purchase
[12:49 - 12:49] Então
[12:49 - 12:50] Deu como
[12:50 - 12:50] True
[12:50 - 12:51] Ele começa
[12:51 - 12:52] Como Purchase
[12:52 - 12:54] Então aqui no caso
[12:54 - 12:54] Por isso
[12:54 - 12:55] Você é Pur
[12:55 - 12:55] Por exemplo
[12:55 - 12:56] Aqui
[12:56 - 12:58] Começa com Pur
[12:58 - 12:58] Começa
[12:58 - 13:00] Então pessoal
[13:00 - 13:00] Isso aqui
[13:00 - 13:01] São todas as opções
[13:01 - 13:02] Que você pode fazer
[13:02 - 13:03] Com o NHN
[13:03 - 13:05] Só nessa parte
[13:05 - 13:06] De string
[13:06 - 13:07] Ainda aqui
[13:07 - 13:08] Deixa eu fazer
[13:08 - 13:08] Para vocês
[13:08 - 13:09] Um outro teste
[13:09 - 13:11] Deixa eu trocar
[13:11 - 13:12] Esse daqui
[13:12 - 13:14] Aqui no meu JSON
[13:14 - 13:15] Eu vou ter
[13:15 - 13:16] Número aqui também
[13:16 - 13:16] Quer ver
[13:16 - 13:17] Aqui
[13:17 - 13:17] Vou pegar esse cara
[13:17 - 13:18] Aqui
[13:18 - 13:22] Pode ver
[13:22 - 13:22] E aí pessoal
[13:22 - 13:23] Que eu arrastei
[13:23 - 13:23] Um campo
[13:23 - 13:24] Para cá
[13:24 - 13:25] Que ele é
[13:25 - 13:25] Um campo
[13:25 - 13:26] Numérico
[13:26 - 13:27] Esse value
[13:27 - 13:27] Aqui
[13:27 - 13:29] Está verdinho
[13:29 - 13:29] Certo
[13:29 - 13:30] A gente viu
[13:30 - 13:30] Normalização
[13:30 - 13:31] Você deveria
[13:31 - 13:32] Normalizar
[13:32 - 13:32] Os seus dados
[13:32 - 13:33] O Hotmart
[13:33 - 13:34] Já manda
[13:34 - 13:35] Normalizadinho
[13:35 - 13:35] Aqui para a gente
[13:35 - 13:36] Então
[13:36 - 13:36] Pode ver
[13:36 - 13:37] O boleano
[13:37 - 13:38] Aqui é falso
[13:38 - 13:38] O número
[13:38 - 13:39] É número
[13:39 - 13:40] O texto
[13:40 - 13:40] Está como texto
[13:40 - 13:42] Ele manda o texto
[13:42 - 13:43] Tudo como letra maiúscula
[13:43 - 13:43] Para vocês
[13:43 - 13:43] Para vocês
[13:43 - 13:45] Poderem sempre verificar
[13:45 - 13:46] Com letra maiúscula
[13:46 - 13:47] Para ficar padrãozinho
[13:47 - 13:48] O Hotmart
[13:48 - 13:48] Ele fala
[13:48 - 13:49] Um serviço
[13:49 - 13:49] Legal
[13:49 - 13:50] Para a gente
[13:50 - 13:51] Aqui nesse sentido
[13:51 - 13:52] Poderia dar melhorada
[13:52 - 13:53] Mas assim
[13:53 - 13:54] Já é interessante
[13:54 - 13:55] Pode ver que
[13:55 - 13:56] Assim que eu arrastei
[13:56 - 13:57] Esse campo
[13:57 - 13:58] Numérico
[13:58 - 13:59] Já ficou vermelho
[13:59 - 13:59] Aqui
[13:59 - 14:00] Porque
[14:00 - 14:01] Eu estou comparando
[14:01 - 14:02] Eu estou usando
[14:02 - 14:02] String
[14:02 - 14:03] Para comparar ele
[14:03 - 14:04] Eu não quero usar
[14:04 - 14:04] String
[14:04 - 14:05] Eu preciso usar
[14:05 - 14:05] Número
[14:05 - 14:05] Está vendo aqui
[14:05 - 14:07] Então pode ver
[14:07 - 14:07] Que eu vou ter
[14:07 - 14:09] Quase as mesmas informações
[14:09 - 14:10] Eu vou ter
[14:10 - 14:10] O existe
[14:10 - 14:12] Então eu quero verificar
[14:12 - 14:13] Se esse campo existe
[14:13 - 14:15] Esse campo existe
[14:15 - 14:16] Olha lá
[14:16 - 14:17] Então ele existe
[14:17 - 14:17] Certo
[14:17 - 14:18] Eu posso vir aqui
[14:18 - 14:19] Verificar se ele não existe
[14:19 - 14:20] Eu posso verificar
[14:20 - 14:21] Se ele é igual
[14:21 - 14:23] E aqui pessoal
[14:23 - 14:24] Tem um truquezinho
[14:24 - 14:25] Que eu acho que é importante
[14:25 - 14:26] De vocês
[14:26 - 14:28] Verificarem aqui
[14:28 - 14:30] Deixa eu pôr para vocês
[14:30 - 14:30] Verem aqui
[14:30 - 14:36] Pessoal é muito comum
[14:36 - 14:39] 149.5
[14:39 - 14:43] Hotmart
[14:43 - 14:44] Dá uma mordidinha boa
[14:44 - 14:44] No
[14:44 - 14:47] No dinheiro da gente
[14:47 - 14:49] Pessoal
[14:49 - 14:50] Até a versão 1
[14:50 - 14:50] Do NetN
[14:50 - 14:51] Era muito comum
[14:51 - 14:53] Você fazer comparação
[14:53 - 14:55] E ela cair no falso
[14:55 - 14:57] Então era batata
[14:57 - 14:57] Quem aqui já usa
[14:57 - 14:58] O NetN
[14:58 - 14:59] Mais há mais tempo
[14:59 - 15:00] Vai lembrar que
[15:00 - 15:01] No finalzinho
[15:01 - 15:02] Da versão 0
[15:02 - 15:03] No comecinho
[15:03 - 15:04] Da versão 1
[15:04 - 15:05] Teve muito problema
[15:05 - 15:06] Com o NoGIF
[15:06 - 15:07] Muito
[15:07 - 15:08] Porque eles mudaram
[15:08 - 15:08] Um ponto lá
[15:08 - 15:10] Aqui pessoal
[15:10 - 15:10] É o seguinte
[15:10 - 15:12] O NetN
[15:12 - 15:13] Agora
[15:13 - 15:15] Esse NoGIF
[15:15 - 15:16] Vocês podem ver
[15:16 - 15:17] Que até o visual
[15:17 - 15:18] Dele é diferente
[15:18 - 15:19] Ele é a segunda
[15:19 - 15:20] Versão do NoGIF
[15:20 - 15:21] O NoGIF
[15:21 - 15:22] V2
[15:22 - 15:23] No NoGIF
[15:23 - 15:24] V2
[15:24 - 15:25] Eu não preciso mais
[15:25 - 15:26] Usar as informações
[15:26 - 15:27] Aqui dentro
[15:27 - 15:28] Como uma expressão
[15:28 - 15:30] O NoGIF
[15:30 - 15:31] Versão 1
[15:31 - 15:31] Para quem tem
[15:31 - 15:32] O NetN
[15:32 - 15:32] Mais antigo
[15:32 - 15:33] Quando eu ia fazer
[15:33 - 15:34] Algum tipo de comparação
[15:34 - 15:35] Tinha que pôr
[15:35 - 15:36] Comparação aqui dentro
[15:36 - 15:36] Como expressão
[15:36 - 15:38] Agora ele é o número
[15:38 - 15:39] Então eu estou comparando
[15:39 - 15:39] Um número
[15:39 - 15:40] Com um número
[15:40 - 15:42] Na versão
[15:42 - 15:44] 1 do NetN
[15:44 - 15:45] Ele ficava
[15:45 - 15:46] Dessa maneira
[15:46 - 15:46] Aqui pessoal
[15:46 - 15:47] Ele fazia
[15:47 - 15:47] Essa sacanagem
[15:47 - 15:48] Com a gente
[15:48 - 15:48] De
[15:48 - 15:49] Isso aqui é número
[15:49 - 15:50] Isso aqui é texto
[15:50 - 15:52] Então nunca batia
[15:52 - 15:53] A comparação
[15:53 - 15:53] Que ele fazia
[15:53 - 15:55] Então na versão
[15:55 - 15:56] Você está começando agora
[15:56 - 15:58] Você se livrou
[15:58 - 15:59] Desse problema
[15:59 - 16:00] Quem é mais antigo
[16:00 - 16:00] Vai sempre
[16:00 - 16:01] Lembrar
[16:01 - 16:03] Desse problema
[16:03 - 16:03] Aqui
[16:03 - 16:03] Tá gente
[16:03 - 16:03] Então
[16:03 - 16:05] Só para ficar registrado
[16:05 - 16:05] Para vocês também
[16:05 - 16:06] Se tem um NetN
[16:06 - 16:07] Mais antigo
[16:07 - 16:07] Está trabalhando
[16:07 - 16:08] Pegou uma consultoria
[16:08 - 16:09] Que é um NetN
[16:09 - 16:09] Antigão
[16:09 - 16:11] Talvez você tenha que
[16:11 - 16:11] Quando for fazer
[16:11 - 16:12] Comparações
[16:12 - 16:12] Aqui
[16:12 - 16:14] Vim aqui na expressão
[16:14 - 16:15] E usar a informação
[16:15 - 16:16] Bem tipada
[16:16 - 16:18] Nessa versão agora
[16:18 - 16:19] O próprio NetN
[16:19 - 16:21] Vai tipar
[16:21 - 16:21] Para vocês
[16:21 - 16:21] Ali
[16:21 - 16:23] A informação
[16:23 - 16:23] Tá
[16:23 - 16:25] Aqui pode ver
[16:25 - 16:26] Como é um campo numérico
[16:26 - 16:27] Eu vou usar o number
[16:27 - 16:28] Eu posso verificar
[16:28 - 16:29] Se ele existe
[16:29 - 16:29] Não existe
[16:29 - 16:30] Se ele é igual
[16:30 - 16:30] Se ele não é igual
[16:30 - 16:32] Se ele é maior
[16:32 - 16:33] Se ele é menor
[16:33 - 16:34] Se ele é maior
[16:34 - 16:35] Ou igual
[16:35 - 16:36] Menor ou igual
[16:36 - 16:36] Pessoal
[16:36 - 16:37] É importante
[16:37 - 16:37] Colocar isso daqui
[16:37 - 16:39] O meu campo ali
[16:39 - 16:41] É 149.5
[16:41 - 16:43] Certo
[16:43 - 16:44] Se eu colocar
[16:44 - 16:45] Ele é maior
[16:45 - 16:46] Que
[16:46 - 16:49] 149
[16:49 - 16:51] Vai bater
[16:51 - 16:52] Tá
[16:52 - 16:54] Ele é maior
[16:54 - 16:55] Que 149
[16:55 - 16:57] Ele é maior
[16:57 - 16:57] Ou igual
[16:57 - 16:58] Quando você usa
[16:58 - 16:59] O maior
[16:59 - 16:59] Pessoal
[16:59 - 17:00] Ele não usa
[17:00 - 17:01] O próprio número
[17:01 - 17:02] Tá bom
[17:02 - 17:03] Quando você usa
[17:03 - 17:03] O maior ou igual
[17:03 - 17:04] Ele vai considerar
[17:04 - 17:05] O próprio número
[17:05 - 17:06] Então
[17:06 - 17:07] Maior ou igual
[17:07 - 17:08] A 149
[17:08 - 17:08] Vai bater
[17:08 - 17:09] Porque ele é maior
[17:09 - 17:10] Ou igual
[17:10 - 17:11] Tá
[17:11 - 17:12] Agora
[17:12 - 17:13] Se eu usar só maior
[17:13 - 17:14] E colocasse aqui
[17:14 - 17:15] Por exemplo
[17:15 - 17:16] Se ele fosse 149
[17:16 - 17:18] E eu colocasse 149 nele
[17:18 - 17:20] Ele ia dar falso
[17:20 - 17:21] Porque ele não é maior
[17:21 - 17:21] Ele é igual
[17:21 - 17:23] Então é importante
[17:23 - 17:23] Pessoal
[17:23 - 17:24] Sempre entender isso daí
[17:24 - 17:26] Quando você usa maior
[17:26 - 17:27] Aqui no meu caso
[17:27 - 17:30] Vou pegar pra vocês verem
[17:30 - 17:31] 149
[17:31 - 17:32] Pra ficar mais fácil
[17:32 - 17:33] Esse
[17:33 - 17:34] 149
[17:34 - 17:35] Se eu for comparar
[17:35 - 17:36] 149 com 149
[17:36 - 17:38] E eu usar o maior
[17:38 - 17:40] Ele dá como falso
[17:40 - 17:41] Porque ele é igual
[17:41 - 17:43] Por isso que eu vou ter
[17:43 - 17:44] O maior ou igual
[17:44 - 17:45] Tá
[17:45 - 17:45] Então
[17:45 - 17:46] Geralmente
[17:46 - 17:47] Vocês vão querer utilizar
[17:47 - 17:48] O maior ou igual
[17:48 - 17:49] Maior ou igual
[17:49 - 17:51] Pode ser o próprio número
[17:51 - 17:52] Ou qualquer outro número
[17:52 - 17:53] Maior do que ele
[17:53 - 17:54] Maior
[17:54 - 17:55] Só pode ser maior
[17:55 - 17:56] Do que ele
[17:56 - 17:57] Se for o próprio número
[17:57 - 17:58] Dá como falso
[17:58 - 17:59] Isso aí gera bastante
[17:59 - 17:59] Bastante
[17:59 - 18:02] Dificuldade pra galera ali
[18:02 - 18:03] De fazer essas comparações aqui
[18:03 - 18:05] São operações matemáticas
[18:05 - 18:06] Mas a gente
[18:06 - 18:09] Eu fugi da escola faz muito tempo
[18:09 - 18:11] Não lembro mais nada da escola
[18:11 - 18:12] A gente tem aquele branco
[18:12 - 18:13] Aquele lápis na cabeça da gente
[18:13 - 18:15] Outro ponto interessante
[18:15 - 18:15] Que pessoal
[18:15 - 18:16] É o seguinte
[18:16 - 18:17] Também acho que vale muito a pena
[18:17 - 18:19] De eu mostrar pra vocês
[18:19 - 18:19] É o seguinte
[18:19 - 18:22] Cadê aqui?
[18:25 - 18:26] Ah o Hotmart
[18:26 - 18:26] Acho que ele não tem
[18:26 - 18:28] É não tem
[18:28 - 18:30] Aqui são comparações com data
[18:30 - 18:31] Tá bom?
[18:31 - 18:31] Aqui ó
[18:31 - 18:32] Date e time
[18:32 - 18:34] O date e time pessoal
[18:34 - 18:36] Lembrando que a data
[18:36 - 18:37] Ela vai ser um texto
[18:37 - 18:38] Pra você ali
[18:38 - 18:41] O NHN vai converter
[18:41 - 18:41] Esse texto
[18:41 - 18:43] Pra um objeto data
[18:43 - 18:44] Do Javascript
[18:44 - 18:45] E vai trabalhar com ele
[18:45 - 18:47] Então você vai ter o existe
[18:47 - 18:48] Pra verificar se o campo existe
[18:48 - 18:50] Você vai poder verificar
[18:50 - 18:51] Se uma data é igual a outra
[18:51 - 18:53] Lembrando pessoal
[18:53 - 18:54] Se for só data
[18:54 - 18:56] Você tem que comparar data com data
[18:56 - 18:58] Data e hora com data e hora
[18:58 - 19:01] Se você for comparar data com data e hora
[19:01 - 19:02] Sempre dá negativo
[19:02 - 19:03] Tá bom?
[19:03 - 19:04] Então assim
[19:04 - 19:04] Luiz
[19:04 - 19:05] Eu tenho aqui uma data
[19:05 - 19:06] Que é
[19:06 - 19:07] Por exemplo
[19:07 - 19:10] Dia 20 de fevereiro de 2024
[19:10 - 19:12] 1532
[19:12 - 19:15] Você vai ter que comparar ela
[19:15 - 19:16] Com uma outra data e hora
[19:16 - 19:17] Se ela é igual
[19:17 - 19:19] Se ela é depois
[19:19 - 19:20] Se ela é antes
[19:20 - 19:23] Se ela é depois ou igual
[19:23 - 19:24] Ou antes ou igual
[19:24 - 19:25] Isso aqui pessoal
[19:25 - 19:26] É muito, muito, muito legal
[19:26 - 19:27] Pra gente trabalhar
[19:27 - 19:27] Tá bom?
[19:28 - 19:29] A gente vai ter aqui um curso
[19:29 - 19:31] Só falando sobre data e hora
[19:31 - 19:31] Do NHN
[19:31 - 19:33] A gente vai explorar mais
[19:33 - 19:34] Esse recurso
[19:34 - 19:35] De comparação de data e hora
[19:35 - 19:37] Mas é legal ver
[19:37 - 19:37] Que o NHN
[19:37 - 19:39] Quebrou esse galho pra gente
[19:39 - 19:40] Antes a gente não tinha isso daqui
[19:40 - 19:42] Antes eu não tinha
[19:42 - 19:43] Dessa maneira aqui
[19:43 - 19:44] O campo
[19:44 - 19:45] As comparações com data
[19:45 - 19:46] Antigamente
[19:46 - 19:47] Ele tinha dois campinhos
[19:47 - 19:47] De data ali
[19:47 - 19:48] Pra quem já usou
[19:48 - 19:49] O NHN mais antigo
[19:49 - 19:50] Vai lembrar tudo aí
[19:50 - 19:52] Eu tinha que usar como expressão
[19:52 - 19:53] Eu tinha que converter
[19:53 - 19:55] Era bem chatinho de fazer
[19:55 - 19:56] Nessa versão 2 aqui
[19:56 - 19:57] Eles criaram
[19:57 - 19:58] Uma camada de abstração
[19:58 - 20:00] Muito, muito boa
[20:00 - 20:00] Pra gente mesmo
[20:00 - 20:01] Tá gente?
[20:01 - 20:01] Então
[20:01 - 20:02] Você pode verificar
[20:02 - 20:03] Se o campo existe
[20:03 - 20:05] Se o campo é igual
[20:05 - 20:06] Ele é depois ou antes
[20:06 - 20:07] Depois ou igual
[20:07 - 20:08] Antes ou igual
[20:08 - 20:09] São as comparações
[20:09 - 20:10] Que geralmente você faz
[20:10 - 20:11] Com uma data mesmo
[20:11 - 20:11] Tá?
[20:12 - 20:13] O boleano, pessoal
[20:13 - 20:14] Eu acho que eu tenho um boleano
[20:14 - 20:15] Aqui no meu payload
[20:15 - 20:16] Do...
[20:16 - 20:16] Tem aqui, ó
[20:16 - 20:20] Se você vem aqui
[20:20 - 20:21] E põe como boleano
[20:21 - 20:24] Ele vai colocar aqui, ó
[20:24 - 20:25] Ele é um...
[20:25 - 20:26] Ele é um stru
[20:26 - 20:27] Olha lá
[20:27 - 20:29] Você pode vir aqui
[20:29 - 20:30] Colocar uma expressão
[20:30 - 20:31] E arrastar a expressão
[20:31 - 20:32] Pra cá
[20:32 - 20:34] Opa, ele juntou
[20:34 - 20:35] As expressões ali
[20:35 - 20:38] Ele é um stru
[20:38 - 20:38] Ou seja
[20:38 - 20:39] Ele é verdadeiro
[20:39 - 20:40] Ele é falso
[20:40 - 20:42] Tá vendo aqui, ó
[20:42 - 20:44] Tem algumas situações, pessoal
[20:44 - 20:45] Que o boleano
[20:45 - 20:47] Ele não vem como true ou falso
[20:47 - 20:48] Ele vem como 0 ou 1
[20:48 - 20:50] Então esse de baixo aqui
[20:50 - 20:51] Faz uma conversãozinha
[20:51 - 20:52] Pra vocês, tá bom?
[20:53 - 20:54] Então você pode verificar
[20:54 - 20:55] Se o campo existe
[20:55 - 20:56] Você pode verificar
[20:56 - 20:57] Se o campo tá como true
[20:57 - 20:59] Ou o campo tá como false, tá?
[21:00 - 21:02] Isso aqui ajuda também vocês aí
[21:02 - 21:03] Lembrando sempre, né?
[21:03 - 21:04] Que tem que tá tipado aqui, tá?
[21:04 - 21:05] Então lá na normalização
[21:05 - 21:07] Você teria que converter o dado ali
[21:07 - 21:09] Pro tipo boleano, tá bom?
[21:10 - 21:11] Então esse também é uma verificação
[21:11 - 21:12] Bem importante aí
[21:12 - 21:14] Aqui, pessoal
[21:14 - 21:15] Esse aqui
[21:15 - 21:17] Eu acho muito legal, tá?
[21:17 - 21:18] A gente vai ver mais pra frente
[21:18 - 21:20] Alguns casos mais práticos dele também
[21:20 - 21:22] Mas quando você vai trabalhar com Array
[21:22 - 21:23] Eu tenho aqui, por exemplo, ó
[21:23 - 21:25] Esse Array aqui
[21:25 - 21:26] Que é o commissions
[21:26 - 21:28] Olha lá
[21:28 - 21:31] Então esse Array commissions aqui
[21:31 - 21:33] Ele tem um, dois itens
[21:33 - 21:34] Então o commissions tem
[21:34 - 21:36] Qual que é a comissão minha
[21:36 - 21:37] Do produtor
[21:37 - 21:38] E qual que é a comissão
[21:38 - 21:40] Do marketplace do HubSpot, né?
[21:40 - 21:41] Esse payload, que é o seu nome
[21:41 - 21:42] É do meu curso
[21:42 - 21:42] É um payload
[21:42 - 21:44] Da documentação do Hotmart
[21:44 - 21:45] Então nesse caso aqui
[21:45 - 21:46] O cara ganhou
[21:46 - 21:47] O Hotmart
[21:47 - 21:49] Ficou com 149
[21:49 - 21:50] O cara ficou com 1350
[21:50 - 21:51] Tá?
[21:52 - 21:52] Então olha só
[21:52 - 21:54] Olha que legal que é isso daqui, pessoal
[21:54 - 21:55] É um Array
[21:55 - 21:56] Esse Array
[21:56 - 21:57] Ele tem dois itens
[21:57 - 21:59] Então ele tem esse item aqui
[21:59 - 22:00] E esse item aqui
[22:00 - 22:03] As comparações que eu posso fazer com Array é
[22:03 - 22:04] O Array existe
[22:04 - 22:07] Então o campo commissions existe
[22:07 - 22:09] O campo commissions existe sim
[22:09 - 22:10] Ele tá ali
[22:10 - 22:12] O campo commissions
[22:12 - 22:14] Esse Array tá vazio
[22:14 - 22:14] Ou seja
[22:14 - 22:16] Ele é um Array que não tem nada
[22:16 - 22:17] Eu acho que não tem nenhum Array que não tem nada aqui
[22:17 - 22:20] Mas você pode ter um Array vazio
[22:20 - 22:22] Ele pode ter um Array que não tem nada aqui
[22:22 - 22:23] Então você pode verificar isso daí
[22:23 - 22:25] Isso aqui, pessoal
[22:25 - 22:27] Geralmente você tinha que fazer um snippetzinho de código
[22:27 - 22:28] Pra trabalhar com isso daqui
[22:28 - 22:29] E o Enate
[22:29 - 22:31] Ele quebrou demais o nosso galho
[22:31 - 22:32] Colocando aqui
[22:32 - 22:33] Ele tá vazio?
[22:33 - 22:35] Ele não tá vazio?
[22:35 - 22:36] Ele contém um item
[22:36 - 22:37] Olha que legal
[22:37 - 22:40] O tamanho dele é igual a X
[22:40 - 22:42] Então esse length
[22:42 - 22:43] Por exemplo, pessoal
[22:43 - 22:45] O length dele
[22:45 - 22:47] Deixa eu ver
[22:47 - 22:47] Opa
[22:47 - 22:50] Aqui tem que colocar uma expressão
[22:50 - 22:51] Ele não converte pra gente, marvado
[22:51 - 22:56] Olha lá
[22:56 - 22:59] Esse daqui é um exemplo legal pra mostrar pra vocês
[22:59 - 23:02] O length dele é igual a
[23:02 - 23:03] No meu caso aqui
[23:03 - 23:04] Esse campo commissions
[23:04 - 23:06] o length, pessoal
[23:06 - 23:07] É o tamanho do Array
[23:07 - 23:09] O tamanho dele é 2
[23:09 - 23:10] Tem um item aqui
[23:10 - 23:11] Outro item aqui
[23:11 - 23:12] Se você ocultar aqui ele
[23:12 - 23:14] Ele mostra 2 itens
[23:14 - 23:16] Só que pode ver, pessoal
[23:16 - 23:17] O que o Enate fez pra gente
[23:17 - 23:18] Na comparação numérica
[23:18 - 23:20] Ele não fez aqui ainda
[23:20 - 23:21] Aqui eu tenho
[23:21 - 23:22] Se eu colocar só 2
[23:22 - 23:23] Vocês viram que dá erro
[23:23 - 23:24] Então se eu vim aqui
[23:24 - 23:26] E coloco o número 2 aqui
[23:26 - 23:27] Ele dá um erro
[23:27 - 23:28] Tá tentando comparar
[23:28 - 23:30] Uma string
[23:30 - 23:31] Com um número
[23:31 - 23:32] Então eu tenho que vir aqui
[23:32 - 23:34] E pôr esse número 2
[23:34 - 23:35] Como expressão
[23:35 - 23:36] Aí ele compara
[23:36 - 23:38] Esse length
[23:38 - 23:39] Que me retorna um número
[23:39 - 23:40] Com um número
[23:40 - 23:40] Tá bom?
[23:41 - 23:41] Então
[23:41 - 23:43] É bom ficar atento
[23:43 - 23:43] Se você ficar nos detalhes
[23:43 - 23:44] Do EnateChain
[23:44 - 23:45] Tá, gente?
[23:45 - 23:46] A guinda aqui
[23:46 - 23:46] No Array
[23:46 - 23:47] Eu vou ter
[23:47 - 23:48] O length maior igual
[23:48 - 23:50] Ou length menor igual
[23:50 - 23:51] Isso aqui, pessoal
[23:51 - 23:51] É muito legal
[23:51 - 23:53] Porque
[23:53 - 23:54] Pra quem vai trabalhar
[23:54 - 23:55] Com e-commerce, por exemplo
[23:55 - 23:57] Você quer verificar
[23:57 - 23:59] O pedido tem mais de 10 itens
[23:59 - 24:02] O pedido tem menos de x itens
[24:02 - 24:03] Às vezes você quer pegar
[24:03 - 24:04] Por exemplo
[24:04 - 24:05] Uma Evolution
[24:05 - 24:06] Que você pode ler lá
[24:06 - 24:07] O número de membros
[24:07 - 24:07] Do grupo
[24:07 - 24:09] E esse número de membros
[24:09 - 24:09] Do grupo
[24:09 - 24:10] Vem como um Array pra você
[24:10 - 24:12] Então você pode utilizar
[24:12 - 24:12] E falar
[24:12 - 24:14] Eu tenho mais de 100 pessoas
[24:14 - 24:14] No grupo
[24:14 - 24:16] Eu tenho menos de 100 pessoas
[24:16 - 24:16] No grupo
[24:16 - 24:18] Pra poder fazer algum roteamento
[24:18 - 24:18] Ali
[24:18 - 24:19] Então é muito legal
[24:19 - 24:20] Ter esse item aqui, pessoal
[24:20 - 24:21] Porque você consegue
[24:21 - 24:23] Sem ter que escrever código
[24:23 - 24:24] Utilizar
[24:24 - 24:25] Essas comparações
[24:25 - 24:26] Dentro de um Array
[24:26 - 24:28] Isso aqui é maravilhoso
[24:28 - 24:30] E aí eu tenho aqui
[24:30 - 24:31] Objeto
[24:31 - 24:31] Tá, pessoal?
[24:31 - 24:32] O objeto no Javascript
[24:32 - 24:34] Ele é um item mais simples
[24:34 - 24:35] Ele é um item
[24:35 - 24:37] Extremamente simples
[24:37 - 24:38] Então, por exemplo
[24:38 - 24:39] Esse meu body aqui
[24:39 - 24:40] Ele é um objeto
[24:40 - 24:42] Então se eu vir aqui
[24:42 - 24:42] Como objeto
[24:42 - 24:44] Ele existe
[24:44 - 24:45] Ele não existe
[24:45 - 24:47] Ele está vazio
[24:47 - 24:48] Ou não está vazio
[24:48 - 24:49] Eu só vou ter
[24:49 - 24:49] Essas comparações
[24:49 - 24:50] Com o objeto
[24:50 - 24:51] Isso daqui, pessoal
[24:51 - 24:52] Que você faz
[24:52 - 24:53] De verificar
[24:53 - 24:54] Se ele existe
[24:54 - 24:54] Ou não existe
[24:54 - 24:56] Ele ajuda você
[24:56 - 24:57] A verificar
[24:57 - 24:59] Se alguns campos
[24:59 - 25:00] Estão presentes ali
[25:00 - 25:01] Eu vou dar um exemplo
[25:01 - 25:02] Pessoal
[25:02 - 25:03] Bem simplório
[25:03 - 25:04] Aqui pra vocês mesmo
[25:04 - 25:04] Tá
[25:04 - 25:05] Bem simplório
[25:05 - 25:07] Aqui de uso
[25:07 - 25:07] Que é o seguinte
[25:07 - 25:09] O Hotmart
[25:09 - 25:09] Pessoal
[25:09 - 25:10] Depois a gente vai ver
[25:10 - 25:11] Uma maneira melhor
[25:11 - 25:12] De fazer isso
[25:12 - 25:12] Mas o Hotmart
[25:12 - 25:13] Ele manda pra mim
[25:13 - 25:15] Aqui
[25:15 - 25:17] Um campo
[25:17 - 25:20] No cabeçalho
[25:20 - 25:21] Que é esse campo
[25:21 - 25:21] Aqui
[25:21 - 25:23] X-Hotmart-tuc
[25:23 - 25:26] Então eu sei que
[25:26 - 25:27] Se foi o Hotmart
[25:27 - 25:29] Que mandou um webhook
[25:29 - 25:32] Ele vai mandar
[25:32 - 25:32] Pra mim
[25:32 - 25:33] Esse cabeçalho
[25:33 - 25:34] Então aqui
[25:34 - 25:35] Eu vou fazer um teste
[25:35 - 25:35] Bem simples
[25:35 - 25:37] Chegou um webhook
[25:37 - 25:37] Pra mim
[25:37 - 25:38] Eu vou vir aqui
[25:38 - 25:38] E vou verificar
[25:38 - 25:39] Usando o exists
[25:39 - 25:40] O exists
[25:40 - 25:41] Tem o campo
[25:41 - 25:43] X-Hotmart-tuc
[25:43 - 25:44] Tem
[25:44 - 25:45] Ou eu poderia
[25:45 - 25:46] Incrementar
[25:46 - 25:47] Essa minha
[25:47 - 25:49] Verificação
[25:49 - 25:50] E já verificar
[25:50 - 25:51] O valor
[25:51 - 25:55] Então eu poderia
[25:55 - 25:55] Vim aqui
[25:55 - 25:56] Ao invés de usar o exists
[25:56 - 25:57] Eu poderia usar o igual
[25:57 - 26:00] Beleza
[26:00 - 26:00] O campo
[26:00 - 26:02] X-Hotmart-tuc
[26:02 - 26:04] É igual a esse valor
[26:04 - 26:05] Que aparece no meu painel
[26:05 - 26:06] Porque pessoal
[26:06 - 26:07] No caso do Hotmart
[26:07 - 26:08] Quando cada webhook
[26:08 - 26:09] Que você cria nele
[26:09 - 26:10] Ele te dá esse token
[26:10 - 26:11] Então pessoal
[26:11 - 26:13] Quando eu mandar pra você
[26:13 - 26:14] Um webhook
[26:14 - 26:14] Verifica
[26:14 - 26:16] Se está com esse token aqui
[26:16 - 26:18] Se não tiver com esse token
[26:18 - 26:19] Que só você e eu
[26:19 - 26:20] Sabemos que existe
[26:20 - 26:21] É alguém que está injetando
[26:21 - 26:22] Alguma coisa
[26:22 - 26:23] No seu
[26:23 - 26:24] No seu sistema
[26:24 - 26:26] Então nesse caso aqui
[26:26 - 26:27] Eu poderia fazer um if
[26:27 - 26:28] O valor existe
[26:28 - 26:29] Sim
[26:29 - 26:30] É mais simples
[26:30 - 26:32] O valor é igual
[26:32 - 26:33] A esse
[26:33 - 26:34] É
[26:34 - 26:35] Então o meu workflow
[26:35 - 26:35] Continuaria
[26:35 - 26:36] Ah esse cara
[26:36 - 26:37] Que não existe
[26:37 - 26:38] Eu poderia fazer um falso
[26:38 - 26:38] Aqui
[26:38 - 26:39] E mandar algum alerta
[26:39 - 26:40] Uma notificação
[26:40 - 26:40] Ó
[26:40 - 26:42] Uma tentativa aqui
[26:42 - 26:44] De enviar um pedido
[26:44 - 26:44] Aí
[26:44 - 26:45] Pro
[26:45 - 26:46] Alguém descobriu lá
[26:46 - 26:47] A url
[26:47 - 26:48] Do seu NATN
[26:48 - 26:48] Enfim
[26:48 - 26:49] Então pessoal
[26:49 - 26:50] Vocês vão usar o if
[26:50 - 26:51] Para diversas situações
[26:51 - 26:52] Aqui no curso
[26:52 - 26:53] A gente vai usar bastante
[26:53 - 26:53] Esse load
[26:53 - 26:54] Mas
[26:54 - 26:55] É só importante
[26:55 - 26:55] Que vocês tenham
[26:55 - 26:56] Essa visão geral
[26:56 - 26:57] Da capacidade dele
[26:57 - 26:59] Da quantidade de opções
[26:59 - 26:59] Que hoje
[26:59 - 27:01] O node if
[27:01 - 27:02] Oferece
[27:02 - 27:03] Ele era muito mais simples
[27:03 - 27:04] Se vocês pegarem
[27:04 - 27:05] O nosso curso atual
[27:05 - 27:06] Do NATN
[27:06 - 27:06] Que está lá
[27:06 - 27:07] Que é o que vai ficar
[27:07 - 27:08] Como curso anterior
[27:08 - 27:10] Ele vai mostrar para você
[27:10 - 27:10] Que o node if
[27:10 - 27:11] É bem mais simples
[27:11 - 27:12] Do que é hoje
[27:12 - 27:13] E a gente tinha que usar
[27:13 - 27:14] Muito mais código nele
[27:14 - 27:15] Para poder fazer
[27:15 - 27:16] Algumas verificações
[27:16 - 27:17] Bem simples ainda
[27:17 - 27:19] Então ponto positivo demais
[27:19 - 27:20] Para o NATN
[27:20 - 27:21] De chegar nesse ponto aqui
[27:21 - 27:22] E deixar esse node
[27:22 - 27:24] Dessa maneira
[27:24 - 27:24] Para a gente
[27:24 - 27:25] Porque eu acho
[27:25 - 27:26] Que ficou profissional
[27:26 - 27:26] Demais
[27:26 - 27:27] Ficou perfeito
[27:27 - 27:27] Isso daqui
[27:27 - 27:28] De vocês poderem
[27:28 - 27:29] Trabalhar com ele
[27:29 - 27:32] Extrair mais
[27:32 - 27:33] Dessas verificações
[27:33 - 27:34] Que vão incrementar
[27:34 - 27:35] Cada vez mais
[27:35 - 27:36] Os seus workflows
[27:36 - 27:38] ali.

---

## 📄 Transcrição Integral Contínua

Outro ponto muito importante do N8N, é um outro node, um outro core node, que é fundamental e vai fazer parte do seu dia a dia, é o node if, então você vai poder adicionar aí, pesquisar aqui por if, que é a famosa estrutura C da programação, tá?
Esse node if, pessoal, eu tenho aqui esse node de exemplo, eu vou rodar esse workflow aqui, ele já tem aqui um input de exemplo, tá bom?
Esse cara aqui, ele vai funcionar de uma maneira bem interessante para o seguinte, ele vai te dar dois outputs, um output caso as verificações que você faça sejam verdadeiras,
E um outro output, caso as verificações sejam falsas, tá bom?
Deem negativo
Então você vai conseguir fazer uma bifurcação do seu workflow
Pessoal, um dos pontos principais do N8N, se você for comparar ele visualmente com o Zapper, por exemplo, é que no Zapper não é tão intuitivo como é que funciona o if
E no Zapper eu não posso rodar código no if, né?
No make, para quem já usou o make, ou ainda usava o antigo integromate, ele ainda é um pouquinho mais poderoso do que o do Zapper, mas ele perde o poder de N8N também
Pelo simples fato de eu poder rodar código aqui, a gente vai ver no próximo curso, né?
Que é o curso de expressões, de extensões e expressões
Vocês vão ver a quantidade de código, de uma linhazinha que você pode rodar ali e que resolve muito problema para a gente
Então pessoal, esse node aqui, ele é fundamental
Você vai usar if para fazer comparações de informação
Dando um exemplo para vocês, tá gente?
Vou dar um exemplo bem simples
Muitos de vocês vão utilizar o N8N para mensageria
O que é mensageria?
É você poder enviar notificação para o usuário
Você poder fazer um tipo de fila e enviar mensagem para as pessoas, tá?
Então, Aloysio, eu vou enviar aqui uma notificação para o lead
Pessoal, vou dar um exemplo para vocês, tá?
Vamos supor que vocês estão usando o Maltic
Então o Maltic vai enviar para cá
Essa mensagem
E o Maltic, ele tem um recurso que é o Lead Score
Você pode dar uma pontuação para o contato
Então você pode dizer assim, ó
Se for um contato que tenha mais de 50 pontos
Ou seja, um cara super quente
Eu vou mandar para ele a notificação pela API oficial do WhatsApp
Eu vou fazer um if aqui
Eu vou comparar quantos pontos o cara tem
Ele tem mais de 50?
Sim
Então ele vai para o true aqui, ó
Vocês podem ver, pessoal, que ele vai ter um true aqui, ó
Então esse true aqui significa que
A comparação que eu fiz deu verdadeiro
Então o meu workflow
Ele vai continuar aqui para cima
Do true para frente, ó
Então eu vou bifurcar aqui o meu workflow
Ah não, eu recebi aqui um lead que ele tem 30 pontos
Então para esse cara
Ele deu falso para ele então, né?
Porque a condição que eu fiz é maior
Maior igual a 50
Deu falso
Então eu vou enviar aqui pela Evolution, por exemplo
Só dando um exemplo assim de lead score
Simples para vocês entenderem, tá gente?
Então vocês vão usar isso aqui muito no seu dia a dia
Muito, muito, muito no seu dia a dia, tá gente?
Esse node if, ele é bem simples
Bem simples mesmo de entender
Eu vou fazer para vocês aqui uma comparaçãozinha
Bem simples, tá gente?
Vocês me perdoem aí, tá?
Mas só para vocês entenderem como é que ele funciona
Então olha só
Ele tem aqui, ó
Valor 1 e valor 2
E eu posso colocar, pessoal
Mais de uma condição
E colocar aqui, ó
Essa condição
Ela é e ou ou
Tá?
E, pessoal
Quando você usa uma condição e
Você está falando que
Essa condição aqui
Tem que ser verdadeira
E essa também
Se as duas forem verdadeiras
Ele vem aqui para o verdadeiro
Se uma das duas falhar
Ele cai no falso
Quando você usa ou
Já é o contrário
Qualquer uma das duas
Que der verdadeiro
Ele vem para o true
Ele só vai para o falso
Se as duas derem falso
Então se as duas derem falso
Vai para o falso
Qualquer outra situação
A primeira deu verdadeiro
A segunda deu falso
Vem para o true
A primeira deu falso
A segunda deu verdadeiro
Vem para o true
As duas dão verdadeiro
Vem para o true
Tá?
Então é importante entender, pessoal
Quando você usa o e
O end aqui, ó
Tudo que você colocar aqui, ó
Tem que bater
Tem que dar verdadeiro
Só se tudo que tiver que bater
Ele vem para branch e true
Se qualquer um deles falhar
Ele vai para falhar
Luiz, eu coloquei 10 verificações
9 deu positivo
Uma falhou
Vai vir para o falso
Porque o e
Tudo tem que ser verdadeiro
Tá?
No or
Qualquer um
Um pelo menos
Tem que dar verdadeiro
Se um der verdadeiro
Deu true
Se todos derem falso
Deu falso
Tá bom, pessoal?
Então
Isso aqui é importante
Ficar bem claro
Para vocês
De como que ele funciona
Tá?
Então aqui, por exemplo
Eu vou fazer uma verificaçãozinha
Bem, bem simples mesmo
Para vocês
Eu tenho aqui, ó
Esse aqui é um webhook
Do hotmart
Tá?
É um webhook bem simples
Do hotmart
É um evento aqui
De purchase approved
Então eu vou clicar aqui
Eu vou arrastar para cá
Então eu coloquei ali, ó
O valor 1
O valor 2, pessoal
Eu quero comparar
Se esse evento
É o evento
Purchase approved
Pode ver, pessoal
Então eu vou pegar esse valor
E eu vou informar
Através dessa condição aqui, ó
E olha a quantidade
De condições
Que o Renate ainda dá para a gente
Como eu estou trabalhando com texto
Pode ver que ele é um texto, né?
Tem um azinho ali
Não tem, ó
No meu esquema
E eu gosto de ver os dados
Pelo esquema
Ou gosto de ver os dados
Pelo JSON
Porque eu consigo ver
O tipo de dado dele
Então pode ver
O que está verdinho aqui
É número
O que está em azulzinho aqui
É texto, tá?
Então aqui no meu caso, né?
Nesse esquema aqui
Você pode ver que ele vai ter aqui
Tudo
Aqui, ó
O create on date
É um número
Está com uma cerquinha ali
O restante de tudo é texto, né?
Então aqui, pessoal, ó
Então como ele é texto
Eu vou fazer uma comparação
De texto com ele
Lembra que no NETN
Eles estão começando agora
A implementar essa
Esses glifzinhos aqui
De imagem
Então, ó
Tudo que é A é texto
Tudo que é hashtag
É número
Tudo que é calendário
É data e hora
Tudo que é checkbox
É boleano
Tudo que é listinha
É array
Tudo que é um quadradinho
É um objeto
Então aqui, ó
Eu vou ter uma série
De comparações
Que eu posso fazer
Com esses dados aqui
No meu caso aqui, pessoal
Eu vou usar o igual
Então, se
O campo
Event
Tiver com valor
Por chase
Approved
Ele vem pro true
Se não
Ele vem pro false
Pode ver
Ele pintou aqui
A linha do verdinho
Significa que é true
Vamos supor
Que eu quero verificar
Aqui, ó
Não, beleza
O aprovado
Quando a pessoa compra
Eu vou ter lá
O completed
Que é quando passou
Lá uma semana
Do período ali
Por lei, né
Que ela pode pedir
Reembolso
Tá, então
Eu quero saber
Se é um
Por chase
Completed
Deu como falso, ó
Por quê?
Porque o valor
Que está aqui
É por chase
Approved
Então, são esses
Pequenos ifzinhos
Pessoal
Essas pequenas
Bifurcações
Então, se fosse
Por exemplo
Um por chase
Approved
Eu vou
Vim aqui
Eu vou continuar
Meu workflow
Aqui, por exemplo
Eu vou mandar
Uma notificação
Olá, José
Bem-vindo aí
A Promovweb
Tá
Se foi falso
Ou seja
A pessoa já comprou
Ela passou o período
Que ela poderia
Pedir um reembolso
Ela não pediu
Um reembolso
Então, eu posso
Vim aqui no meu CRM
E confirmar
Por exemplo
Que aquela compra
Foi realmente efetivada
No meu caso
Aqui, pessoal
Eu não considero
Nesse período
De sete dias
Que as compras
Feitas no período
De reembolso
São confirmadas
Eu só confirmo
Ela, só registro
Ela depois
Do período
De sete dias
Então, eu faço
Esse por chase
É a completed
Aqui, né
É o que eu mais uso
Aqui pra poder fazer
WebRug
Da NateN
Então, o cara comprou
Eu não considero ainda
Que eu vendi
Eu vou esperar
Uma semana
Pra poder considerar
Que eu vendi
Porque senão
Eu vou ter que lançar
Um montão de coisa
Ele pediu o reembolso
Eu vou ter que ficar pagando
Um monte de coisa
Aí é muito trabalho
Lembra do Jaimin carteiro
Eu quero evitar a fadiga
Eu vivo desse modo
Então, assim
A gente pode fazer assim
Ainda que
Nessa opção de string
Olha só
O existe
O existe, pessoal
É o seguinte
Tá vendo que
Esse campo event
Aqui
Esse campo event
Ele tem um valor
Nele
Então
Por ele ter um valor
Esse campo existe
Esse campo
Poderia estar nulo
Ele poderia ter um valor
Nulo nele
Só que
Mesmo ele tendo
Um valor nulo
Ele ainda existe
Agora
Agora se eu venho aqui
E crio o campo
Event 5
O campo event 5
Não existe
Tá
Então
Esse existes aqui
Ele verifica
Se o seu payload
Tem aquele campo
Independente do valor
Que tem lá
Ele pode existir
Ele pode ser nulo
Mas ele ainda existe
Ele existe
E não tem nada dentro dele
Ele é um copo vazio
Tá
Eu estou verificando
Se o copo existe
Se ele existe
Então isso aqui
É muito legal, pessoal
Para vocês poderem fazer
Algumas validações
Se a informação chegou
Tá
Eu tenho um existe
E o não existe
Eu vou ter o empty
O vazio
Ou seja
Ele existe
Mas não tem nenhuma informação
Dentro dele
Mas o campo está lá
Ele foi declarado
Ele está lá dentro
Tá
Então o existe
Verifica se o campo está lá
E o empty
O empty empty
Verifica se tem informação
Dentro dele
Tá
Então são
Comparações diferentes
O igual
Como o próprio nome diz
Vai verificar se está igual
Pessoal
Esse igual aqui
Ele é case sensitive
Quer dizer o que
Quer dizer
Como no hotmart
Ele me mandou a informação
Tudo em maiúsculo
Eu vou ter que fazer a verificação
Perfeitamente como está lá
Tudo em maiúsculo
Tá bom
Então esse igual aqui
Ele é igual mesmo
Inclusive
Espaço em branco
Acento
Tudo
Tá bom
Não é igual
Então é igual
Ou não é igual
Tá
O contain
O contain é legal
Eu poderia vir aqui no contain
Por exemplo
E verificar
Tem a palavrinha
Purchase
No evento
Então eu vou ter
Purchase
Completed
E eu vou ter
Purchase
Approved
Então tem
Tem a palavrinha
Purchase
Assim
Dentro do evento
Então ele vai
Ele vai dar como true
Ou o não contain
Também é interessante
Tá
Por quê?
Porque esse contain
Pessoal
Ele é independente
De qual parte
Que está essa palavra
No meu caso
Aqui
O purchase
Está no começo
Mas poderia estar no fim
Ele vai verificar
Se existe lá
Não aonde está
Tá bom?
Esse de baixo
Aqui
O start with
Faz a mesma coisa
Só que ele verifica
Se está no começo
Então
A palavra
Começa
Como purchase
No meu caso
Aqui sim
Ela começa
Como purchase
Então entraria
Se ela tivesse
Purchase
No final dela
Ele não entraria
Nesse daqui
Ela não
Começa
Com purchase
No meu caso
Aqui
O ends
Ela termina
Com tal coisa
Então a minha
A minha frase
Aqui é
Purchase
Approved
Eu estou verificando
Purchase
Ela não termina
Com purchase
Ela termina
Com Approved
Então pessoal
É muito comum
Vocês usarem
Esse tipo de validação
Que é para trabalhar
Com seus dados
Nos seus workflows
Um outro exemplo
Bem legal pessoal
Bem legal mesmo
Que eu já fiz aqui
Para quem não usa
Maltic
O Maltic
Não tem como fazer
Isso internamente dele
Mas para quem
Não usa Maltic
E quer usar
O Enet
E tentar mandar e-mail
Você pode falar
Assim
No meu caso
Aqui eu uso
Da Promoveb
Eu uso
O Google Workspace
Então o e-mail
Da pessoa
Termina como
Arroba
Gmail
.com
Sim
Então
Endswitch
Arroba
Gmail
.com
Eu envio
Do meu
Node
Gmail
Porque daí
Sai para o meu
E-mail
Aqui mesmo
Minha taxa de entrega
Vai ser muito maior
Não termina
Com
Arroba
Gmail
Então eu envio
Lá pelo meu
Amazon SES
Por exemplo
Então você poderia
Fazer essa
Simples verificação
Para aplicar um
Hackzinho
De entregabilidade
Nos seus e-mails
Então é bem interessante
Trabalhar com esses strings
Verificando essas informações
E por fim
Eu vou ter aqui
O rejex
Que você vai poder
Aplicar uma expressão
Regular
Então você vai
Você só escrever
Aqui
Você vem
E aplica
Uma expressão
Regular
Para ele poder
Testar
O seu texto
Aqui
Então
Aqui eu estou verificando
Se ele começa
Com
Purchase
Então
Deu como
True
Ele começa
Como Purchase
Então aqui no caso
Por isso
Você é Pur
Por exemplo
Aqui
Começa com Pur
Começa
Então pessoal
Isso aqui
São todas as opções
Que você pode fazer
Com o NHN
Só nessa parte
De string
Ainda aqui
Deixa eu fazer
Para vocês
Um outro teste
Deixa eu trocar
Esse daqui
Aqui no meu JSON
Eu vou ter
Número aqui também
Quer ver
Aqui
Vou pegar esse cara
Aqui
Pode ver
E aí pessoal
Que eu arrastei
Um campo
Para cá
Que ele é
Um campo
Numérico
Esse value
Aqui
Está verdinho
Certo
A gente viu
Normalização
Você deveria
Normalizar
Os seus dados
O Hotmart
Já manda
Normalizadinho
Aqui para a gente
Então
Pode ver
O boleano
Aqui é falso
O número
É número
O texto
Está como texto
Ele manda o texto
Tudo como letra maiúscula
Para vocês
Para vocês
Poderem sempre verificar
Com letra maiúscula
Para ficar padrãozinho
O Hotmart
Ele fala
Um serviço
Legal
Para a gente
Aqui nesse sentido
Poderia dar melhorada
Mas assim
Já é interessante
Pode ver que
Assim que eu arrastei
Esse campo
Numérico
Já ficou vermelho
Aqui
Porque
Eu estou comparando
Eu estou usando
String
Para comparar ele
Eu não quero usar
String
Eu preciso usar
Número
Está vendo aqui
Então pode ver
Que eu vou ter
Quase as mesmas informações
Eu vou ter
O existe
Então eu quero verificar
Se esse campo existe
Esse campo existe
Olha lá
Então ele existe
Certo
Eu posso vir aqui
Verificar se ele não existe
Eu posso verificar
Se ele é igual
E aqui pessoal
Tem um truquezinho
Que eu acho que é importante
De vocês
Verificarem aqui
Deixa eu pôr para vocês
Verem aqui
Pessoal é muito comum
149.5
Hotmart
Dá uma mordidinha boa
No
No dinheiro da gente
Pessoal
Até a versão 1
Do NetN
Era muito comum
Você fazer comparação
E ela cair no falso
Então era batata
Quem aqui já usa
O NetN
Mais há mais tempo
Vai lembrar que
No finalzinho
Da versão 0
No comecinho
Da versão 1
Teve muito problema
Com o NoGIF
Muito
Porque eles mudaram
Um ponto lá
Aqui pessoal
É o seguinte
O NetN
Agora
Esse NoGIF
Vocês podem ver
Que até o visual
Dele é diferente
Ele é a segunda
Versão do NoGIF
O NoGIF
V2
No NoGIF
V2
Eu não preciso mais
Usar as informações
Aqui dentro
Como uma expressão
O NoGIF
Versão 1
Para quem tem
O NetN
Mais antigo
Quando eu ia fazer
Algum tipo de comparação
Tinha que pôr
Comparação aqui dentro
Como expressão
Agora ele é o número
Então eu estou comparando
Um número
Com um número
Na versão
1 do NetN
Ele ficava
Dessa maneira
Aqui pessoal
Ele fazia
Essa sacanagem
Com a gente
De
Isso aqui é número
Isso aqui é texto
Então nunca batia
A comparação
Que ele fazia
Então na versão
Você está começando agora
Você se livrou
Desse problema
Quem é mais antigo
Vai sempre
Lembrar
Desse problema
Aqui
Tá gente
Então
Só para ficar registrado
Para vocês também
Se tem um NetN
Mais antigo
Está trabalhando
Pegou uma consultoria
Que é um NetN
Antigão
Talvez você tenha que
Quando for fazer
Comparações
Aqui
Vim aqui na expressão
E usar a informação
Bem tipada
Nessa versão agora
O próprio NetN
Vai tipar
Para vocês
Ali
A informação
Tá
Aqui pode ver
Como é um campo numérico
Eu vou usar o number
Eu posso verificar
Se ele existe
Não existe
Se ele é igual
Se ele não é igual
Se ele é maior
Se ele é menor
Se ele é maior
Ou igual
Menor ou igual
Pessoal
É importante
Colocar isso daqui
O meu campo ali
É 149.5
Certo
Se eu colocar
Ele é maior
Que
149
Vai bater
Tá
Ele é maior
Que 149
Ele é maior
Ou igual
Quando você usa
O maior
Pessoal
Ele não usa
O próprio número
Tá bom
Quando você usa
O maior ou igual
Ele vai considerar
O próprio número
Então
Maior ou igual
A 149
Vai bater
Porque ele é maior
Ou igual
Tá
Agora
Se eu usar só maior
E colocasse aqui
Por exemplo
Se ele fosse 149
E eu colocasse 149 nele
Ele ia dar falso
Porque ele não é maior
Ele é igual
Então é importante
Pessoal
Sempre entender isso daí
Quando você usa maior
Aqui no meu caso
Vou pegar pra vocês verem
149
Pra ficar mais fácil
Esse
149
Se eu for comparar
149 com 149
E eu usar o maior
Ele dá como falso
Porque ele é igual
Por isso que eu vou ter
O maior ou igual
Tá
Então
Geralmente
Vocês vão querer utilizar
O maior ou igual
Maior ou igual
Pode ser o próprio número
Ou qualquer outro número
Maior do que ele
Maior
Só pode ser maior
Do que ele
Se for o próprio número
Dá como falso
Isso aí gera bastante
Bastante
Dificuldade pra galera ali
De fazer essas comparações aqui
São operações matemáticas
Mas a gente
Eu fugi da escola faz muito tempo
Não lembro mais nada da escola
A gente tem aquele branco
Aquele lápis na cabeça da gente
Outro ponto interessante
Que pessoal
É o seguinte
Também acho que vale muito a pena
De eu mostrar pra vocês
É o seguinte
Cadê aqui?
Ah o Hotmart
Acho que ele não tem
É não tem
Aqui são comparações com data
Tá bom?
Aqui ó
Date e time
O date e time pessoal
Lembrando que a data
Ela vai ser um texto
Pra você ali
O NHN vai converter
Esse texto
Pra um objeto data
Do Javascript
E vai trabalhar com ele
Então você vai ter o existe
Pra verificar se o campo existe
Você vai poder verificar
Se uma data é igual a outra
Lembrando pessoal
Se for só data
Você tem que comparar data com data
Data e hora com data e hora
Se você for comparar data com data e hora
Sempre dá negativo
Tá bom?
Então assim
Luiz
Eu tenho aqui uma data
Que é
Por exemplo
Dia 20 de fevereiro de 2024
1532
Você vai ter que comparar ela
Com uma outra data e hora
Se ela é igual
Se ela é depois
Se ela é antes
Se ela é depois ou igual
Ou antes ou igual
Isso aqui pessoal
É muito, muito, muito legal
Pra gente trabalhar
Tá bom?
A gente vai ter aqui um curso
Só falando sobre data e hora
Do NHN
A gente vai explorar mais
Esse recurso
De comparação de data e hora
Mas é legal ver
Que o NHN
Quebrou esse galho pra gente
Antes a gente não tinha isso daqui
Antes eu não tinha
Dessa maneira aqui
O campo
As comparações com data
Antigamente
Ele tinha dois campinhos
De data ali
Pra quem já usou
O NHN mais antigo
Vai lembrar tudo aí
Eu tinha que usar como expressão
Eu tinha que converter
Era bem chatinho de fazer
Nessa versão 2 aqui
Eles criaram
Uma camada de abstração
Muito, muito boa
Pra gente mesmo
Tá gente?
Então
Você pode verificar
Se o campo existe
Se o campo é igual
Ele é depois ou antes
Depois ou igual
Antes ou igual
São as comparações
Que geralmente você faz
Com uma data mesmo
Tá?
O boleano, pessoal
Eu acho que eu tenho um boleano
Aqui no meu payload
Do...
Tem aqui, ó
Se você vem aqui
E põe como boleano
Ele vai colocar aqui, ó
Ele é um...
Ele é um stru
Olha lá
Você pode vir aqui
Colocar uma expressão
E arrastar a expressão
Pra cá
Opa, ele juntou
As expressões ali
Ele é um stru
Ou seja
Ele é verdadeiro
Ele é falso
Tá vendo aqui, ó
Tem algumas situações, pessoal
Que o boleano
Ele não vem como true ou falso
Ele vem como 0 ou 1
Então esse de baixo aqui
Faz uma conversãozinha
Pra vocês, tá bom?
Então você pode verificar
Se o campo existe
Você pode verificar
Se o campo tá como true
Ou o campo tá como false, tá?
Isso aqui ajuda também vocês aí
Lembrando sempre, né?
Que tem que tá tipado aqui, tá?
Então lá na normalização
Você teria que converter o dado ali
Pro tipo boleano, tá bom?
Então esse também é uma verificação
Bem importante aí
Aqui, pessoal
Esse aqui
Eu acho muito legal, tá?
A gente vai ver mais pra frente
Alguns casos mais práticos dele também
Mas quando você vai trabalhar com Array
Eu tenho aqui, por exemplo, ó
Esse Array aqui
Que é o commissions
Olha lá
Então esse Array commissions aqui
Ele tem um, dois itens
Então o commissions tem
Qual que é a comissão minha
Do produtor
E qual que é a comissão
Do marketplace do HubSpot, né?
Esse payload, que é o seu nome
É do meu curso
É um payload
Da documentação do Hotmart
Então nesse caso aqui
O cara ganhou
O Hotmart
Ficou com 149
O cara ficou com 1350
Tá?
Então olha só
Olha que legal que é isso daqui, pessoal
É um Array
Esse Array
Ele tem dois itens
Então ele tem esse item aqui
E esse item aqui
As comparações que eu posso fazer com Array é
O Array existe
Então o campo commissions existe
O campo commissions existe sim
Ele tá ali
O campo commissions
Esse Array tá vazio
Ou seja
Ele é um Array que não tem nada
Eu acho que não tem nenhum Array que não tem nada aqui
Mas você pode ter um Array vazio
Ele pode ter um Array que não tem nada aqui
Então você pode verificar isso daí
Isso aqui, pessoal
Geralmente você tinha que fazer um snippetzinho de código
Pra trabalhar com isso daqui
E o Enate
Ele quebrou demais o nosso galho
Colocando aqui
Ele tá vazio?
Ele não tá vazio?
Ele contém um item
Olha que legal
O tamanho dele é igual a X
Então esse length
Por exemplo, pessoal
O length dele
Deixa eu ver
Opa
Aqui tem que colocar uma expressão
Ele não converte pra gente, marvado
Olha lá
Esse daqui é um exemplo legal pra mostrar pra vocês
O length dele é igual a
No meu caso aqui
Esse campo commissions
o length, pessoal
É o tamanho do Array
O tamanho dele é 2
Tem um item aqui
Outro item aqui
Se você ocultar aqui ele
Ele mostra 2 itens
Só que pode ver, pessoal
O que o Enate fez pra gente
Na comparação numérica
Ele não fez aqui ainda
Aqui eu tenho
Se eu colocar só 2
Vocês viram que dá erro
Então se eu vim aqui
E coloco o número 2 aqui
Ele dá um erro
Tá tentando comparar
Uma string
Com um número
Então eu tenho que vir aqui
E pôr esse número 2
Como expressão
Aí ele compara
Esse length
Que me retorna um número
Com um número
Tá bom?
Então
É bom ficar atento
Se você ficar nos detalhes
Do EnateChain
Tá, gente?
A guinda aqui
No Array
Eu vou ter
O length maior igual
Ou length menor igual
Isso aqui, pessoal
É muito legal
Porque
Pra quem vai trabalhar
Com e-commerce, por exemplo
Você quer verificar
O pedido tem mais de 10 itens
O pedido tem menos de x itens
Às vezes você quer pegar
Por exemplo
Uma Evolution
Que você pode ler lá
O número de membros
Do grupo
E esse número de membros
Do grupo
Vem como um Array pra você
Então você pode utilizar
E falar
Eu tenho mais de 100 pessoas
No grupo
Eu tenho menos de 100 pessoas
No grupo
Pra poder fazer algum roteamento
Ali
Então é muito legal
Ter esse item aqui, pessoal
Porque você consegue
Sem ter que escrever código
Utilizar
Essas comparações
Dentro de um Array
Isso aqui é maravilhoso
E aí eu tenho aqui
Objeto
Tá, pessoal?
O objeto no Javascript
Ele é um item mais simples
Ele é um item
Extremamente simples
Então, por exemplo
Esse meu body aqui
Ele é um objeto
Então se eu vir aqui
Como objeto
Ele existe
Ele não existe
Ele está vazio
Ou não está vazio
Eu só vou ter
Essas comparações
Com o objeto
Isso daqui, pessoal
Que você faz
De verificar
Se ele existe
Ou não existe
Ele ajuda você
A verificar
Se alguns campos
Estão presentes ali
Eu vou dar um exemplo
Pessoal
Bem simplório
Aqui pra vocês mesmo
Tá
Bem simplório
Aqui de uso
Que é o seguinte
O Hotmart
Pessoal
Depois a gente vai ver
Uma maneira melhor
De fazer isso
Mas o Hotmart
Ele manda pra mim
Aqui
Um campo
No cabeçalho
Que é esse campo
Aqui
X-Hotmart-tuc
Então eu sei que
Se foi o Hotmart
Que mandou um webhook
Ele vai mandar
Pra mim
Esse cabeçalho
Então aqui
Eu vou fazer um teste
Bem simples
Chegou um webhook
Pra mim
Eu vou vir aqui
E vou verificar
Usando o exists
O exists
Tem o campo
X-Hotmart-tuc
Tem
Ou eu poderia
Incrementar
Essa minha
Verificação
E já verificar
O valor
Então eu poderia
Vim aqui
Ao invés de usar o exists
Eu poderia usar o igual
Beleza
O campo
X-Hotmart-tuc
É igual a esse valor
Que aparece no meu painel
Porque pessoal
No caso do Hotmart
Quando cada webhook
Que você cria nele
Ele te dá esse token
Então pessoal
Quando eu mandar pra você
Um webhook
Verifica
Se está com esse token aqui
Se não tiver com esse token
Que só você e eu
Sabemos que existe
É alguém que está injetando
Alguma coisa
No seu
No seu sistema
Então nesse caso aqui
Eu poderia fazer um if
O valor existe
Sim
É mais simples
O valor é igual
A esse
É
Então o meu workflow
Continuaria
Ah esse cara
Que não existe
Eu poderia fazer um falso
Aqui
E mandar algum alerta
Uma notificação
Ó
Uma tentativa aqui
De enviar um pedido
Aí
Pro
Alguém descobriu lá
A url
Do seu NATN
Enfim
Então pessoal
Vocês vão usar o if
Para diversas situações
Aqui no curso
A gente vai usar bastante
Esse load
Mas
É só importante
Que vocês tenham
Essa visão geral
Da capacidade dele
Da quantidade de opções
Que hoje
O node if
Oferece
Ele era muito mais simples
Se vocês pegarem
O nosso curso atual
Do NATN
Que está lá
Que é o que vai ficar
Como curso anterior
Ele vai mostrar para você
Que o node if
É bem mais simples
Do que é hoje
E a gente tinha que usar
Muito mais código nele
Para poder fazer
Algumas verificações
Bem simples ainda
Então ponto positivo demais
Para o NATN
De chegar nesse ponto aqui
E deixar esse node
Dessa maneira
Para a gente
Porque eu acho
Que ficou profissional
Demais
Ficou perfeito
Isso daqui
De vocês poderem
Trabalhar com ele
Extrair mais
Dessas verificações
Que vão incrementar
Cada vez mais
Os seus workflows
ali.
