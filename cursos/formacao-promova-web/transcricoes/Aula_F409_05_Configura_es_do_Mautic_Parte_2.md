---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.01 - Configurações do Mautic"
tag: "#F409"
message_id: 411
tamanho_mb: 325.4
atualizado: 2026-10-19
---

# #F409 05. Configurações do Mautic (Parte 2)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.01 - Configurações do Mautic`
- **Tamanho do Arquivo Original:** `325.4 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Então beleza, então vamos continuar aqui a nossa aula de configurações do Malte, então na aula anterior a gente passou aqui pelas opções que o Malte oferece de configurações, né, e aí eu tenho aqui a opção de configuração mesmo do Malte, que ela é, também ela é, é importante a gente entender as opções que a gente tem aqui, né, nessa, nessa, nessa questão aqui da, da,
[00:30 - 00:51] configurações, né, então por exemplo, ó, eu tenho aqui na, na aba configurações do sistema, alguns itens que passam despercebidos para a maioria das pessoas, e que causa bastante transtorno, né, o principal é isso aqui, gente, ó, URL do site, o meu Malte, que vocês podem ver, ó, malte.luizof.dev, certo?
[00:53 - 01:09] É, tem gente que vem aqui e põe uma barra no final, tem gente que vem aqui e põe aqui, ó, index.php. Qual que é o problema nisso daqui? Todas as URLs que o Malte quer gerar, então quando você monta o e-mail, não vai ter lá o tracking, ele usa essa URL como, como base.
[01:09 - 01:19] Quando você montar um formulário, ele usa como base, né, é, quando você disparar um e-mail e a pessoa clicar em um link do e-mail, ele usa isso como base.
[01:19 - 01:26] Então é importante que esteja perfeitamente combinado, então se esse aqui é o endereço mesmo do seu Malte, que beleza.
[01:27 - 01:32] Ah, Luiz, o meu servidor web aqui, ele vai, ele precisa ter um index.php na frente.
[01:33 - 01:41] Beleza, né, se tá configurado assim, não tem problema, mas eu tenho que vir aqui e colocar do modo que ele, que ele fala, entendeu?
[01:42 - 01:55] Porque senão, gente, dá muito problema, é e-mail que é aberto, não registra, é, a pessoa clica num link, cai, não vai pra lugar nenhum, né, geralmente é por problema de configuração do endereço do Malte.
[01:55 - 01:58] Então é muito importante ficar atento isso daqui.
[01:58 - 02:12] Tem sistema que, que, que precisa, né, que você use um endereço diferente, mas tem que refletir, tá, o endereço que tá no navegador tem que ser o mesmo que tá no, no, aqui nas configurações, tá.
[02:12 - 02:21] Então é importante ver, porque eu vejo muito Malte que tá errado e às vezes o cara marca uma consultoria só isso, é só isso, assim, ó, o endereço tá errado, por isso que não tá registrando abertura,
[02:21 - 02:26] por isso que ele clica no link e dá erro, né, porque tá mandando ele pra um lugar que não existe, entendeu?
[02:27 - 02:32] Então é importante, tá, gente, assim, assim que instalar o Malte, que vem aqui e vê se tá tudo certinho.
[02:34 - 02:41] Outra, outra opção importante aqui nessa tela de configuração, aqui do Malte, que são esses caminhos aqui, né, ó.
[02:41 - 02:47] Então eu tenho um caminho do log, eu tenho um caminho do cache e eu tenho um caminho da imagem.
[02:48 - 02:56] No Docker, esses caminhos já vêm configurados automaticamente, né, então assim, agora caso você não use Docker,
[02:56 - 03:04] ah, Luiz, eu tô usando aqui uma instalação que um amigo meu fez, é, tem que ver com ele, tá, gente, se esses caminhos estão corretos aqui.
[03:05 - 03:10] Então se é pra salvar o log mesmo aqui na pastinha log, se é pra salvar o cache na pastinha cache.
[03:11 - 03:21] Como eu falei pra vocês, a partir do momento que vocês não usam o Docker, quem não usar o Docker, tem que ficar atento a todos os parâmetros de configuração.
[03:21 - 03:24] A ideia do Docker é padronizar isso aí, porque eu não tenho que me preocupar.
[03:25 - 03:35] Mas se eu não uso o Docker, eu tenho que me preocupar, né, então é bom ficar atento, tá, gente, assim, nesses são pequenos detalhes, detalhes muito simples, muito bobo,
[03:36 - 03:38] mas que faz diferença, tá, no dia a dia aí.
[03:39 - 03:41] Se o seu mouse tá funcionando, então tá tudo certinho.
[03:42 - 03:48] Mas se o seu mouse não tá, por exemplo, toda hora quebra cache, ele dá aquele robozinho na tela, então pode ser cache.
[03:49 - 03:54] Se a sua pasta log, se você vem no log do mouse, que tá sempre vazio, pode ser que ele não tá conseguindo escrever.
[03:55 - 03:59] Então é bom ficar atento aqui, tá, gente, nesses parâmetros que...
[03:59 - 04:02] Geralmente quem vai configurar pra vocês daqui é quem instalou o seu mouse.
[04:04 - 04:08] Alguma dúvida aqui, nessa questão do endereço das pastas?
[04:09 - 04:14] Só que, gente, assim, é difícil, tá, o cara não configurar pra vocês, é muito difícil mesmo.
[04:15 - 04:17] Mas pode ser, né, a gente tem que falar, né.
[04:18 - 04:20] A segunda opção aqui, pessoal, ainda aqui na parte...
[04:20 - 04:25] Ô Luiz, só voltando nessa primeira etapa aí, esses espaços que ficam em branco,
[04:25 - 04:28] de fato não precisa inserir nada aí.
[04:31 - 04:33] Não, onde? Aqui? Aqui no... Esses dois aqui?
[04:33 - 04:33] É.
[04:34 - 04:37] É, aqui, assim, é...
[04:37 - 04:39] Se você deixar em branco, vamos supor, assim, o raiz do mouse,
[04:39 - 04:42] que assim que a pessoa logar, ela cai no dashboard.
[04:43 - 04:46] Mas você pode vir aqui e criar uma landing page, criar alguma outra página,
[04:47 - 04:48] pra que ela possa acessar, entendeu?
[04:48 - 04:51] Geralmente a gente não preenche isso aqui não, isso aqui vai ficar assim mesmo, entendeu?
[04:53 - 04:57] E aqui é a página de 404, né, você pode criar uma landing page,
[04:58 - 05:01] pra quando alguém for acessar uma landing page sobre a landing page não existir,
[05:02 - 05:05] você customiza pra que sempre mostre uma outra landing page específica.
[05:06 - 05:09] Mas como na maioria dos casos a gente não usa a landing page do Maltic,
[05:09 - 05:11] então também não precisa preencher, entendeu?
[05:12 - 05:14] Então são dois casos, assim, tem aqui, mas o...
[05:14 - 05:17] Assim, dificilmente você vai mexer, vai alterar isso daqui.
[05:18 - 05:20] Ainda não vi um caso, assim, de...
[05:20 - 05:22] Que compensou mudar isso daqui, não.
[05:24 - 05:29] Mas ele tem a opção, né, assim, algumas coisas nele que ele dá a opção pra gente.
[05:31 - 05:33] Aí, pessoal, além dessa parte geral aqui, né,
[05:34 - 05:35] a gente tem esses padrões aqui,
[05:36 - 05:37] que também são importantes.
[05:37 - 05:38] Então, olha só.
[05:40 - 05:42] O Malt tem aqui a paginação, né,
[05:42 - 05:43] deixa eu abrir aqui a tela de contato,
[05:43 - 05:45] você vai ter uma paginação aqui, ó.
[05:48 - 05:49] Aqui ele tá...
[05:49 - 05:50] Tá vendo que ele mostra sempre de 30 em 30?
[05:51 - 05:51] Eu não tenho nem 30,
[05:51 - 05:53] eu tenho 20 contatos nesse Maltic aqui, ó.
[05:53 - 05:54] Então ele mostra de 30.
[05:55 - 05:58] Eu vou configurar quantos que eu quero por página aqui.
[05:59 - 06:00] Isso aqui é importante por quê?
[06:01 - 06:03] Tem gente que gosta de ver página grande.
[06:03 - 06:05] Tem gente que gosta de ver página pequena.
[06:06 - 06:07] Então o Maltic permite que customize.
[06:08 - 06:09] Isso aqui, pessoal, é importante
[06:09 - 06:12] porque irrita a pessoa que usa, né.
[06:12 - 06:14] Então, assim, o cara fala assim,
[06:14 - 06:17] eu tô com 200 contatos no Maltic.
[06:17 - 06:19] Se eu vier aqui e pôr 10,
[06:20 - 06:21] vai ter 20 páginas.
[06:22 - 06:23] Se eu vier aqui e pôr 100,
[06:23 - 06:24] vai ter duas páginas.
[06:25 - 06:26] Depende de como que ele vai querer usar.
[06:26 - 06:28] Então isso aqui é comum de mexer, tá.
[06:28 - 06:29] Tem gente que gosta mesmo
[06:29 - 06:31] de uma página mais longa de contatos
[06:31 - 06:32] que olhar muito por vez.
[06:33 - 06:35] Tem gente que já gosta de olhar pouquinho, né.
[06:35 - 06:37] Então o Maltic tem essa opção
[06:37 - 06:41] e é legal vocês customizar nesse sentido, né.
[06:41 - 06:44] Eu uso 30, o nosso Maltic,
[06:44 - 06:45] que vem como 30 como padrão,
[06:45 - 06:46] mas eu vejo que o pessoal muda bastante isso daqui.
[06:47 - 06:50] Outra questão importante, pessoal,
[06:50 - 06:51] é o fuso horário.
[06:52 - 06:53] E aqui é o seguinte.
[06:54 - 06:55] A gente mora no Brasil,
[06:55 - 06:56] um país grande.
[06:56 - 06:57] E aqui no Brasil, a gente tem,
[06:57 - 06:59] acho que o custódio vai me corrigir.
[06:59 - 07:01] Não sei se são dois ou três fuso horários, né,
[07:01 - 07:02] que a gente tem.
[07:02 - 07:03] Então, de Brasília,
[07:03 - 07:05] tem um que é uma hora a menos
[07:05 - 07:07] e tem um que é uma hora pra frente, né.
[07:07 - 07:07] Uma coisa assim.
[07:08 - 07:08] Acho que Noronha, né.
[07:08 - 07:09] Tem um de Noronha
[07:09 - 07:11] e tem um de Manaus, né.
[07:12 - 07:13] Que eu acho que é uma hora pra trás, né.
[07:14 - 07:14] Então, assim,
[07:16 - 07:17] é importante vocês entenderem
[07:17 - 07:18] que o Maltic,
[07:18 - 07:18] ele vai salvar
[07:18 - 07:21] a informação no Banco de Dados
[07:21 - 07:23] no que a gente chama de UTC,
[07:23 - 07:25] que é a hora do Meridiano, né.
[07:25 - 07:26] Então,
[07:26 - 07:27] agora no UTC,
[07:28 - 07:30] são três horas pra frente.
[07:30 - 07:30] Então, agora são
[07:30 - 07:33] 18 horas no UTC.
[07:34 - 07:35] O Maltic vai salvar
[07:35 - 07:35] no Banco de Dados
[07:35 - 07:36] como 18,
[07:36 - 07:38] 18 e 19 agora, né.
[07:38 - 07:40] Pra gente agora aqui é 15 e 19.
[07:41 - 07:41] Então, assim,
[07:41 - 07:43] o que o Maltic vai fazer?
[07:44 - 07:45] Ele salva como 18,
[07:46 - 07:47] mas a hora que ele vê aqui
[07:47 - 07:48] que eu tô no funcionário de São Paulo,
[07:48 - 07:50] ele tira três horas da hora
[07:50 - 07:52] e exibe no Maltic pra mim.
[07:53 - 07:53] Então,
[07:53 - 07:55] é importante vocês entenderem
[07:55 - 07:57] que o que tá salvo no banco
[07:57 - 07:58] tá numa hora.
[07:59 - 08:00] O que vai ser exibido
[08:00 - 08:02] vai ser de acordo
[08:02 - 08:02] com o fuso horário
[08:02 - 08:03] que vocês colocam.
[08:04 - 08:06] Pegaram essa parte aqui, pessoal,
[08:06 - 08:06] do fuso horário?
[08:07 - 08:08] Então, assim,
[08:08 - 08:09] ele não vai salvar no Banco
[08:09 - 08:11] como agora ser no 3 e 20.
[08:12 - 08:13] Ele vai salvar no Banco
[08:13 - 08:14] como ser no 18 e 20,
[08:14 - 08:15] que ele vai salvar sempre no UTC.
[08:16 - 08:17] O UTC é a hora global,
[08:17 - 08:19] ele é a hora no zero, né.
[08:19 - 08:20] A gente tá menos três
[08:20 - 08:22] de fuso horário do UTC.
[08:23 - 08:24] O Brasil possui
[08:24 - 08:25] quatro fuso horários, né.
[08:25 - 08:25] Quatro.
[08:26 - 08:26] Ai, que beleza.
[08:26 - 08:27] Pra atrapalhar,
[08:27 - 08:28] pra atrapalhar a mesma gente.
[08:30 - 08:32] Então, assim,
[08:32 - 08:34] é importante configurar isso aqui,
[08:34 - 08:35] porque, vamos supor,
[08:35 - 08:36] um cara de Manaus
[08:36 - 08:36] que estiver olhando
[08:36 - 08:38] configurado como São Paulo,
[08:38 - 08:39] ele vai ter uma diferença
[08:39 - 08:40] de hora ali.
[08:40 - 08:41] Se ele agendar o e-mail
[08:41 - 08:42] pras 10,
[08:42 - 08:43] vai sair depois
[08:43 - 08:44] o e-mail dele, né.
[08:44 - 08:45] Então, assim,
[08:45 - 08:45] tem que ficar atento
[08:45 - 08:46] ao seu fuso horário, né.
[08:46 - 08:47] Colocar no seu fuso horário
[08:47 - 08:48] pra que o Maltic
[08:48 - 08:49] funcione desse jeito.
[08:50 - 08:51] sempre lembrando, né,
[08:51 - 08:52] que lá no banco de dados
[08:52 - 08:53] tá salvo
[08:53 - 08:55] no fuso horário zero, né,
[08:55 - 08:56] no UTC.
[08:57 - 08:58] Que no nosso caso aqui
[08:58 - 08:59] é três horas pra frente,
[08:59 - 09:00] pra quem mora em São Paulo.
[09:02 - 09:03] O idioma também, tá, gente.
[09:03 - 09:04] O idioma aqui,
[09:04 - 09:05] você pode vir aqui
[09:05 - 09:06] e mudar o idioma.
[09:06 - 09:07] Então, o meu Maltic
[09:07 - 09:08] tá em português,
[09:08 - 09:08] o Brasil.
[09:09 - 09:10] O Maltic não é totalmente
[09:10 - 09:12] traduzido, né,
[09:12 - 09:13] vamos dizer assim,
[09:13 - 09:14] não é totalmente
[09:14 - 09:15] coberto por tradução.
[09:15 - 09:18] eu tenho que fazer
[09:18 - 09:19] umas campanhas aí
[09:19 - 09:19] porque eu sou o gerente
[09:19 - 09:20] de tradução
[09:20 - 09:21] pra português do Brasil.
[09:22 - 09:22] Tenho que começar
[09:22 - 09:23] a fazer umas campanhas
[09:23 - 09:24] pra poder trazer a galera
[09:24 - 09:25] pra traduzir o Maltic.
[09:25 - 09:26] Mas eu,
[09:26 - 09:28] eu particularmente
[09:28 - 09:28] gosto de deixar o Maltic
[09:28 - 09:29] em inglês.
[09:29 - 09:30] Eu me sinto mais à vontade.
[09:30 - 09:30] Até porque são
[09:30 - 09:31] pequenos termos
[09:31 - 09:32] que eles escrevem
[09:32 - 09:32] na tela ali
[09:32 - 09:33] e geralmente
[09:33 - 09:34] são uns termos
[09:34 - 09:34] que a gente usa mesmo, né.
[09:35 - 09:35] Lead,
[09:36 - 09:37] e-mail,
[09:37 - 09:38] isso aí é tudo em inglês, né.
[09:39 - 09:40] Quem gosta de deixar
[09:40 - 09:41] em português
[09:41 - 09:42] não tem problema nenhum,
[09:42 - 09:43] mas entenda que
[09:43 - 09:44] nem tudo vai ser
[09:44 - 09:45] traduzido, tá.
[09:45 - 09:47] E aí, pessoal,
[09:47 - 09:47] tem uma opção interessante
[09:47 - 09:48] que é essa daqui, ó.
[09:49 - 09:50] Tempo limite
[09:50 - 09:51] dos dados em cache.
[09:51 - 09:53] Pra quem tem servidor
[09:53 - 09:55] mas com pouco recurso,
[09:55 - 09:56] uma máquina com 1 giga,
[09:56 - 09:57] com 2 giga,
[09:57 - 09:58] é legal trabalhar
[09:58 - 10:00] essa questão do cache aqui, ó.
[10:02 - 10:03] Olha o que ele escreve ali, ó.
[10:03 - 10:03] Alguns dados
[10:03 - 10:04] de gráficos e tabelas
[10:04 - 10:06] foram armazenados em cache
[10:06 - 10:08] pra acelerar a carga, né.
[10:08 - 10:09] Devido à frequência
[10:09 - 10:09] com o cache,
[10:10 - 10:11] é...
[10:11 - 10:12] Devido à frequência
[10:12 - 10:12] com o condense
[10:12 - 10:13] de expirar,
[10:13 - 10:14] atualizar a partir,
[10:14 - 10:14] isso aqui é em minutos.
[10:15 - 10:16] Então, eu tô marcando aqui
[10:16 - 10:16] cada 10 minutos.
[10:16 - 10:18] Então, de 10 a 10 minutos,
[10:18 - 10:19] ele vai atualizar
[10:19 - 10:20] os meus gráficos.
[10:21 - 10:21] Ah, Luiz,
[10:21 - 10:23] eu tenho um Mautic
[10:23 - 10:23] que tá com
[10:23 - 10:26] 1 giga de memória
[10:26 - 10:26] e uma CPU,
[10:27 - 10:28] 2 gigas e uma CPU.
[10:29 - 10:29] Seria bom
[10:29 - 10:30] você vir aqui
[10:30 - 10:31] e colocar 30,
[10:31 - 10:32] 60,
[10:32 - 10:33] deixar uma hora
[10:33 - 10:33] no cache.
[10:34 - 10:35] Porque quando você
[10:35 - 10:35] for navegando
[10:35 - 10:36] no Mautic,
[10:36 - 10:36] ele vai ficar um pouco
[10:36 - 10:37] mais rápido,
[10:37 - 10:37] porque ele não vai ficar
[10:37 - 10:38] toda hora contando
[10:38 - 10:39] as informações pra você.
[10:40 - 10:41] Então, você sabe
[10:41 - 10:42] que tá de hora em hora
[10:42 - 10:43] ele atualizando.
[10:43 - 10:44] Então, você sabe
[10:44 - 10:45] que quando for 4 horas,
[10:45 - 10:46] ele vai atualizar
[10:46 - 10:47] os gráficos pra você.
[10:48 - 10:48] Assim, isso aqui
[10:48 - 10:49] também é importante,
[10:49 - 10:50] gente, nessa questão
[10:50 - 10:50] de desempenho.
[10:51 - 10:52] Quanto mais tempo
[10:52 - 10:53] ficar em cache os dados,
[10:54 - 10:55] mais rápido
[10:55 - 10:56] fica o seu Mautic.
[10:56 - 10:57] Porque você vai estar
[10:57 - 10:58] evitando ele
[10:58 - 10:59] ficar toda hora
[10:59 - 10:59] sobrecarregando
[10:59 - 11:00] o seu banco de dados
[11:00 - 11:01] ali só pra fazer
[11:01 - 11:02] contagem, né?
[11:03 - 11:04] Então, é importante
[11:04 - 11:06] ter esse valor aqui.
[11:07 - 11:07] 10 minutos
[11:07 - 11:08] é um valor legal.
[11:09 - 11:09] Mas o cara
[11:09 - 11:10] quer, né?
[11:10 - 11:10] Ah, Luiz,
[11:10 - 11:10] eu tô achando
[11:10 - 11:11] o meu Mautic lento.
[11:12 - 11:12] Antes de ir lá
[11:12 - 11:14] e apertar um upgrade lá,
[11:14 - 11:15] vem aqui e põe 30
[11:15 - 11:15] pra ver.
[11:16 - 11:17] Vê como é que o Mautic
[11:17 - 11:18] vai se comportar, né?
[11:18 - 11:18] Lógico que você vai
[11:18 - 11:19] ter que usar ele
[11:19 - 11:20] pra ele poder
[11:20 - 11:21] refazer esses caches aí.
[11:22 - 11:23] Mas você percebe
[11:23 - 11:24] que ele fica mais rápido, né?
[11:25 - 11:25] Muito do que
[11:25 - 11:27] sobrecarrega o Mautic
[11:27 - 11:28] é justamente
[11:28 - 11:28] essas contagens,
[11:29 - 11:29] esses gráficos
[11:29 - 11:30] que ele mostra.
[11:30 - 11:31] Aquilo ali
[11:31 - 11:32] é o grande vilão
[11:32 - 11:33] de performance
[11:33 - 11:34] no Mautic.
[11:36 - 11:37] Aqui temos, né,
[11:37 - 11:38] a opção de filtro
[11:38 - 11:39] de intervalo de data
[11:39 - 11:40] que é esse filtro
[11:40 - 11:41] aqui de cima,
[11:41 - 11:41] quer ver?
[11:42 - 11:43] Deixa eu abrir aqui.
[11:43 - 11:44] Ele sempre vai mostrar
[11:44 - 11:44] um mês aqui, ó.
[11:45 - 11:46] Então, esse gráfico aqui,
[11:46 - 11:46] ó, ele tá mostrando
[11:46 - 11:47] um mês,
[11:47 - 11:48] de 29 a 29,
[11:48 - 11:48] tá vendo?
[11:49 - 11:50] Você pode configurar
[11:50 - 11:51] o quanto que você quer aqui.
[11:51 - 11:52] De novo,
[11:52 - 11:53] quanto mais longo
[11:53 - 11:54] for esse filtro,
[11:54 - 11:55] um mês, né,
[11:55 - 11:55] vai buscar
[11:55 - 11:57] bastante informação aí.
[11:57 - 11:58] Se você vier aqui
[11:58 - 11:59] e colocar 24 horas,
[11:59 - 12:00] por exemplo,
[12:01 - 12:02] últimas 24 horas,
[12:02 - 12:03] a pesquisa
[12:03 - 12:03] que o Mautic
[12:03 - 12:05] faz é menor.
[12:06 - 12:06] Então, provavelmente,
[12:06 - 12:07] ele vai carregar
[12:07 - 12:08] esses dados aqui.
[12:08 - 12:09] Você só vai ver
[12:09 - 12:10] um dia aqui, né,
[12:10 - 12:11] nesses gráficos,
[12:11 - 12:11] vai mostrar ali
[12:11 - 12:12] a hora,
[12:13 - 12:14] mas você vai carregar
[12:14 - 12:15] muito mais rápido também.
[12:16 - 12:17] Então, é mais um fator aí
[12:17 - 12:17] que é interessante
[12:17 - 12:19] de vocês customizarem
[12:19 - 12:19] de acordo
[12:19 - 12:19] com o Mautic
[12:19 - 12:20] de vocês aí.
[12:20 - 12:21] O tempo
[12:21 - 12:22] que vai ficar em cache
[12:22 - 12:23] e o quanto
[12:23 - 12:24] que vocês querem ver
[12:24 - 12:25] o gráfico.
[12:25 - 12:26] Será que é importante
[12:26 - 12:27] mesmo ver
[12:27 - 12:28] um mês
[12:28 - 12:28] no gráfico?
[12:29 - 12:30] Será que não é importante
[12:30 - 12:31] ver só uma semana
[12:31 - 12:31] no gráfico?
[12:32 - 12:32] Então, assim,
[12:33 - 12:33] cair naquela, né?
[12:34 - 12:34] Tentar usar
[12:34 - 12:35] o máximo possível
[12:35 - 12:36] só o que você precisa.
[12:37 - 12:38] Você vai estar
[12:38 - 12:39] otimizando o seu Mautic.
[12:40 - 12:41] No meu caso,
[12:41 - 12:41] por exemplo,
[12:41 - 12:41] um mês pra mim
[12:41 - 12:42] é muito tempo.
[12:43 - 12:43] Eu gosto de olhar
[12:43 - 12:44] uma semana,
[12:44 - 12:45] duas semanas no máximo, né?
[12:45 - 12:45] Então,
[12:45 - 12:46] você pode ajustar
[12:46 - 12:46] isso daí
[12:46 - 12:47] pra ele poder...
[12:47 - 12:48] Aqui, né?
[12:49 - 12:50] Uma semana,
[12:50 - 12:50] duas semanas, né?
[12:50 - 12:51] Pra poder ele
[12:51 - 12:52] puxar esse gráfico
[12:52 - 12:53] pra você.
[12:53 - 12:55] Aqui é o formato
[12:55 - 12:55] da data.
[12:56 - 12:57] Recomendo que vocês
[12:57 - 12:57] não mexam
[12:57 - 12:58] nisso daqui,
[12:58 - 12:59] a não ser que vocês
[12:59 - 13:00] entendam muito bem
[13:00 - 13:00] o que vocês estão fazendo,
[13:01 - 13:01] porque vocês estão
[13:01 - 13:02] passando parâmetro
[13:02 - 13:04] pro PHP, né?
[13:04 - 13:04] Como é que o PHP
[13:04 - 13:06] vai exibir as datas.
[13:06 - 13:06] Então,
[13:06 - 13:06] ah, Luiz,
[13:06 - 13:07] eu mexo com programação,
[13:07 - 13:08] eu mexo com PHP.
[13:08 - 13:09] Beleza.
[13:09 - 13:10] Mas se não mexe,
[13:10 - 13:11] não mexe aqui,
[13:11 - 13:11] porque você pode
[13:11 - 13:12] quebrar totalmente
[13:12 - 13:13] as datas
[13:13 - 13:14] e os valores
[13:14 - 13:15] de data
[13:15 - 13:15] do seu Mautic.
[13:15 - 13:16] Então,
[13:16 - 13:16] isso aqui ele
[13:16 - 13:17] tem aqui,
[13:18 - 13:18] mas é um
[13:18 - 13:20] bombinho isso daqui,
[13:20 - 13:20] tá, gente?
[13:20 - 13:21] Ficar bem atento
[13:21 - 13:22] com isso daqui, tá?
[13:22 - 13:24] Pessoal,
[13:24 - 13:24] alguém tem alguma dúvida
[13:24 - 13:25] aqui nessa questão
[13:25 - 13:26] dos caches aqui,
[13:26 - 13:27] dos gráficos,
[13:27 - 13:27] tudo?
[13:28 - 13:28] Do idioma,
[13:29 - 13:30] do fuso horário?
[13:30 - 13:31] Posso avançar?
[13:34 - 13:34] Beleza.
[13:35 - 13:35] Aí, pessoal,
[13:36 - 13:36] temos aqui
[13:36 - 13:37] o nosso querido
[13:37 - 13:38] CORS, né?
[13:39 - 13:39] Que são os
[13:39 - 13:40] domínios restritos.
[13:40 - 13:41] Ele até escreve ali, né?
[13:42 - 13:44] Gostaria de restringir
[13:44 - 13:45] domínios que podem
[13:45 - 13:46] enviar solicitações
[13:46 - 13:47] CORS
[13:47 - 13:48] para o seu Mautic.
[13:48 - 13:49] E aqui você vai
[13:49 - 13:50] colocar, né?
[13:50 - 13:51] Digite os domínios.
[13:51 - 13:52] Ele mostra,
[13:52 - 13:53] htp
[13:53 - 13:53] dois ponto
[13:53 - 13:54] barra barra
[13:54 - 13:55] domínio.com
[13:55 - 13:56] um por linha
[13:56 - 13:57] para o qual você
[13:57 - 13:58] gostaria de restringir
[13:58 - 13:59] as solicitações.
[13:59 - 14:00] Como é que funciona,
[14:00 - 14:01] pessoal?
[14:01 - 14:02] A gente não tem
[14:02 - 14:03] o tracking do Mautic.
[14:03 - 14:04] É um script que eu vou
[14:04 - 14:05] lá e pôr no meu site.
[14:05 - 14:06] Lá no meu
[14:06 - 14:07] luisof.dev
[14:07 - 14:08] eu tenho lá o meu
[14:08 - 14:09] o tracking desse Mautic
[14:09 - 14:10] aqui naquele site lá.
[14:11 - 14:12] Só que o Thiago,
[14:12 - 14:13] o Thiago pode falar assim,
[14:13 - 14:13] ó,
[14:14 - 14:15] vou sacanear com o Luiz.
[14:16 - 14:17] Eu vou pegar o tracking
[14:17 - 14:17] do Luiz
[14:17 - 14:18] e vou pôr no meu site também.
[14:19 - 14:19] Então,
[14:19 - 14:21] eu vou começar a receber
[14:21 - 14:21] requisições de quem
[14:21 - 14:22] visita o meu site
[14:22 - 14:23] e de quem
[14:23 - 14:24] visita o site do Thiago.
[14:25 - 14:26] E isso aí pode me atrapalhar.
[14:27 - 14:27] De alguma maneira,
[14:27 - 14:28] vamos supor,
[14:28 - 14:29] pode me atrapalhar.
[14:29 - 14:31] Pode sobrecarregar o meu Mautic.
[14:31 - 14:32] Enfim,
[14:32 - 14:33] pode acontecer alguma coisa.
[14:33 - 14:34] Nem sempre, tá, gente?
[14:34 - 14:35] vai ser de sacanagem assim.
[14:35 - 14:36] Às vezes acontece
[14:36 - 14:36] se a gente errar mesmo,
[14:37 - 14:37] entendeu?
[14:38 - 14:38] E o que acontece?
[14:38 - 14:39] Eu posso vir aqui
[14:39 - 14:40] e falar assim, ó,
[14:40 - 14:40] beleza,
[14:40 - 14:41] eu tô recebendo requisições
[14:41 - 14:42] de outros sites
[14:42 - 14:43] que eu não quero.
[14:44 - 14:44] Então,
[14:44 - 14:46] por boa vontade
[14:46 - 14:47] ou por sacanagem,
[14:48 - 14:49] alguém está fazendo isso comigo.
[14:49 - 14:49] Então,
[14:49 - 14:50] eu posso vir aqui
[14:50 - 14:51] e colocar, ó,
[14:52 - 14:53] luisof.dev.
[14:55 - 14:56] O que eu tô falando
[14:56 - 14:56] pro Mautic aqui?
[14:57 - 14:58] Quando o tracking
[14:58 - 14:59] recebeu uma informação,
[15:00 - 15:01] se não tiver vindo
[15:01 - 15:03] do luisof.dev
[15:03 - 15:04] é pro Mautic ignorar.
[15:05 - 15:05] Então,
[15:05 - 15:05] ou seja,
[15:06 - 15:06] esse tracking
[15:06 - 15:07] que o Thiago
[15:07 - 15:08] pôs no site dele,
[15:08 - 15:09] o Mautic vai parar
[15:09 - 15:10] de registrar.
[15:11 - 15:11] Entendeu?
[15:11 - 15:12] Então, assim,
[15:12 - 15:12] é uma maneira
[15:12 - 15:13] que você tem
[15:13 - 15:15] de eliminar
[15:15 - 15:16] que outros sites
[15:16 - 15:17] estejam
[15:17 - 15:19] sacaneando com você aí, né?
[15:20 - 15:21] É muito pouco usado,
[15:21 - 15:22] tá, gente?
[15:22 - 15:23] Essa questão do Cores aqui,
[15:23 - 15:25] muito pouco usado mesmo, né?
[15:25 - 15:26] Mas,
[15:26 - 15:27] entenda que o Mautic
[15:27 - 15:28] tem esse recurso.
[15:28 - 15:29] Eu não gosto
[15:29 - 15:29] de usar o Cores,
[15:30 - 15:30] eu prefiro
[15:30 - 15:31] utilizar
[15:31 - 15:32] outras maneiras
[15:32 - 15:33] de fazer esse bloqueio,
[15:33 - 15:34] lá no Cloudflare,
[15:34 - 15:34] em algum outro lugar, assim.
[15:35 - 15:36] Mas, entenda que você
[15:36 - 15:36] pode vir aqui
[15:36 - 15:37] e bloquear, né?
[15:37 - 15:37] Então,
[15:38 - 15:39] se alguém colocar o tracking
[15:39 - 15:40] em qualquer outro lugar,
[15:40 - 15:40] em qualquer outro site
[15:40 - 15:41] da internet,
[15:41 - 15:43] que não seja esse site aqui,
[15:43 - 15:43] ó,
[15:43 - 15:44] o Mautic não vai receber
[15:44 - 15:45] requisição.
[15:46 - 15:46] Beleza?
[15:46 - 15:47] Luiz.
[15:47 - 15:47] Oi?
[15:48 - 15:49] Mas, e por que
[15:49 - 15:50] que é muito usado,
[15:50 - 15:52] visto que é algo importante
[15:52 - 15:53] pelo que eu entendi
[15:53 - 15:53] do que você falou?
[15:54 - 15:55] E qual a diferença
[15:55 - 15:57] de usar esse recurso aí
[15:57 - 15:58] direto pelo Mautic
[15:58 - 16:00] e usar o Cloudflare
[16:00 - 16:01] como você disse que usa aí?
[16:01 - 16:02] É que, assim,
[16:02 - 16:03] até hoje eu não vi
[16:03 - 16:04] nenhum caso, assim,
[16:04 - 16:05] de alguém que tenha
[16:05 - 16:06] pego o script
[16:06 - 16:07] posto em outro site,
[16:07 - 16:07] você não?
[16:08 - 16:08] Assim,
[16:08 - 16:09] não lidei.
[16:10 - 16:11] Mas, quando tem
[16:11 - 16:11] um problema desse,
[16:12 - 16:12] assim,
[16:12 - 16:12] de alguém,
[16:13 - 16:15] vamos dizer assim,
[16:15 - 16:16] sacaneando você
[16:16 - 16:17] nesse nível,
[16:18 - 16:18] lá no Cloudflare
[16:18 - 16:19] eu posso criar
[16:19 - 16:20] um firewall,
[16:20 - 16:21] eu posso bloquear
[16:21 - 16:22] até outras coisas
[16:22 - 16:22] que não sejam
[16:22 - 16:23] o Mautic.
[16:24 - 16:25] Aquela história, assim,
[16:25 - 16:25] ó,
[16:25 - 16:26] se alguém tá fazendo isso,
[16:26 - 16:27] o Mautic
[16:27 - 16:27] é o menor
[16:27 - 16:28] dos meus problemas.
[16:28 - 16:29] pode ser que o meu próprio site
[16:29 - 16:30] esteja sofrendo
[16:30 - 16:32] uma carga muito grande
[16:32 - 16:33] de algum robô,
[16:33 - 16:34] por exemplo,
[16:34 - 16:34] alguma requisição
[16:34 - 16:35] de algum robô,
[16:36 - 16:36] entendeu?
[16:36 - 16:37] Mas, assim,
[16:37 - 16:38] ele tem,
[16:38 - 16:39] porque esse aqui,
[16:39 - 16:39] Tiago,
[16:39 - 16:40] ele tem porque
[16:40 - 16:40] ele tem que ter.
[16:41 - 16:42] As ferramentas de marca,
[16:42 - 16:42] elas têm que ter
[16:42 - 16:43] esse controle.
[16:44 - 16:45] Mas, assim,
[16:45 - 16:47] se um dia eu identificar
[16:47 - 16:48] que eu tô com esse problema
[16:48 - 16:48] aqui,
[16:49 - 16:50] eu prefiro resolver
[16:50 - 16:50] em outro lugar,
[16:51 - 16:51] entendeu?
[16:51 - 16:52] Esse problema, assim,
[16:52 - 16:53] de estar...
[16:53 - 16:54] Quem trabalha muito
[16:54 - 16:55] com SEO
[16:55 - 16:57] tem lá os ghosts,
[16:57 - 16:58] ghost axes,
[16:59 - 16:59] uma coisa assim, né?
[17:00 - 17:01] Que são os robozinhos
[17:01 - 17:02] que ficam o tempo inteiro
[17:02 - 17:03] acessando o site
[17:03 - 17:04] e você acha
[17:04 - 17:05] que são pessoas
[17:05 - 17:05] que estão acessando,
[17:05 - 17:06] mas, na verdade,
[17:06 - 17:06] são bots.
[17:07 - 17:08] Então, assim,
[17:08 - 17:09] é mais ou menos
[17:09 - 17:10] essa ideia.
[17:11 - 17:13] Mas eu prefiro bloquear
[17:13 - 17:14] ele no Cloudflare,
[17:14 - 17:15] vamos dizer assim.
[17:15 - 17:15] Lá no Cloudflare
[17:15 - 17:16] tem uma opção lá
[17:16 - 17:17] que você pode bloquear tudo.
[17:18 - 17:19] Preciso bloquear lá
[17:19 - 17:19] porque daí não acessa
[17:19 - 17:20] nem o mouse
[17:20 - 17:21] que nem outra coisa,
[17:21 - 17:21] entendeu?
[17:22 - 17:22] Eu já bloqueio ele
[17:22 - 17:23] globalmente,
[17:23 - 17:24] vamos dizer assim.
[17:25 - 17:25] Mas, assim,
[17:25 - 17:26] tem essa opção aqui, né?
[17:26 - 17:28] É uma opção mais fácil essa
[17:28 - 17:29] de você vir aqui
[17:29 - 17:30] e pôr o solomínio.
[17:30 - 17:30] É mais fácil.
[17:31 - 17:31] Mas,
[17:32 - 17:33] geralmente,
[17:33 - 17:33] quando você tá com
[17:33 - 17:34] um problema desse,
[17:35 - 17:35] esse cara tá mexendo
[17:35 - 17:36] em outros lugares também,
[17:37 - 17:37] entendeu?
[17:37 - 17:38] Então, aí,
[17:38 - 17:39] aí já tem que passar a bola
[17:39 - 17:41] pra um setor técnico, né?
[17:41 - 17:41] E falar assim,
[17:41 - 17:42] olha,
[17:42 - 17:43] eu tô sofrendo um ataque
[17:43 - 17:43] de bot aqui.
[17:44 - 17:46] Aí é melhor você...
[17:46 - 17:46] Porque, assim,
[17:47 - 17:48] a regra é assim, Tiago.
[17:49 - 17:51] É melhor eu não deixar
[17:51 - 17:53] o cara entrar na minha casa
[17:53 - 17:55] do que eu deixar ele entrar
[17:55 - 17:57] e eu pegar ele lá dentro.
[17:58 - 17:58] Entendeu, né?
[17:59 - 17:59] Certeza.
[17:59 - 18:00] Então, assim,
[18:00 - 18:02] nesse caso aqui,
[18:02 - 18:03] ele entrou
[18:03 - 18:04] e eu tô esperando
[18:04 - 18:05] ele dentro de casa.
[18:05 - 18:05] Entendeu?
[18:06 - 18:07] Lá no Cloudflare,
[18:07 - 18:08] eu já tranquei o portão.
[18:08 - 18:09] ele nem entrou
[18:09 - 18:09] pelo portão.
[18:10 - 18:11] Entendeu?
[18:11 - 18:12] Então, assim,
[18:12 - 18:14] é essa analogia,
[18:15 - 18:15] vamos dizer assim, né?
[18:16 - 18:18] Eu prefiro que não...
[18:18 - 18:19] Nesse caso aí,
[18:19 - 18:20] por exemplo,
[18:20 - 18:21] quando você colocou
[18:21 - 18:21] o link aí,
[18:21 - 18:22] se você deixa ali
[18:22 - 18:23] na opção sim,
[18:24 - 18:25] você já bloqueou
[18:25 - 18:25] que o cara
[18:25 - 18:26] entra dentro de casa,
[18:26 - 18:26] no caso, né?
[18:27 - 18:27] Já bloqueei.
[18:28 - 18:28] Não,
[18:28 - 18:30] aqui você tá bloqueando
[18:30 - 18:30] o que ele...
[18:30 - 18:31] Aqui você tá deixando
[18:31 - 18:31] o que ele...
[18:31 - 18:32] Aqui o Maltz
[18:32 - 18:33] que vai receber
[18:33 - 18:34] a requisição ainda
[18:34 - 18:36] e vai falar assim,
[18:36 - 18:37] Ah, esse cara
[18:37 - 18:38] não pode salvar.
[18:39 - 18:39] E aí ele trava.
[18:40 - 18:41] O problema
[18:41 - 18:42] é que eu tô usando
[18:42 - 18:43] o recurso do meu Maltz
[18:43 - 18:43] pra isso.
[18:44 - 18:44] Entendeu?
[18:45 - 18:45] Então, assim,
[18:45 - 18:46] o meu Maltz
[18:46 - 18:47] tá processando
[18:47 - 18:48] as coisas válidas
[18:48 - 18:50] e esses inválidos também.
[18:50 - 18:50] Entendeu?
[18:51 - 18:51] Então, ele tá
[18:51 - 18:52] sobrecarregando
[18:52 - 18:52] o meu Maltz.
[18:53 - 18:54] Quando você usa
[18:54 - 18:54] o Cloudflare
[18:54 - 18:55] e você bloqueia
[18:55 - 18:56] no Cloudflare,
[18:56 - 18:57] ele nem chega
[18:57 - 18:58] a vir pro Maltz.
[18:58 - 18:59] Ele já para lá
[18:59 - 18:59] no Cloudflare.
[19:00 - 19:01] Então, eu torcerizei
[19:01 - 19:02] o problema.
[19:02 - 19:02] Entendeu?
[19:03 - 19:03] Fáculo de Player.
[19:04 - 19:05] Se vira pra bloquear
[19:05 - 19:06] o Thiago aí.
[19:06 - 19:06] Entendeu?
[19:06 - 19:06] Não.
[19:06 - 19:07] Eu não quero receber
[19:07 - 19:08] nada aqui.
[19:08 - 19:09] Então, meu Maltz
[19:09 - 19:11] vai ficar menos carregado.
[19:11 - 19:12] Num cenário
[19:12 - 19:13] de ataque
[19:13 - 19:14] de alguém mesmo,
[19:14 - 19:14] assim,
[19:14 - 19:15] tem ramo
[19:15 - 19:15] que o pessoal
[19:15 - 19:17] é difícil mesmo.
[19:17 - 19:18] Assim, sabe?
[19:18 - 19:19] Seguradora.
[19:19 - 19:20] A gente tem
[19:20 - 19:20] alguns clientes
[19:20 - 19:21] de seguradora
[19:21 - 19:23] que o site
[19:23 - 19:23] do cara
[19:23 - 19:24] é inteirinho blindado,
[19:24 - 19:24] cara.
[19:24 - 19:25] Porque o pessoal
[19:25 - 19:26] fica o tempo inteiro
[19:26 - 19:27] querendo sacanear com ele.
[19:27 - 19:27] Entendeu?
[19:28 - 19:28] Então, assim,
[19:29 - 19:29] é a internet.
[19:30 - 19:31] A internet é uma guerra, né?
[19:32 - 19:32] Sim, sim.
[19:33 - 19:33] Mas, assim,
[19:33 - 19:34] entenda que a ciência
[19:34 - 19:35] aqui é uma opção,
[19:36 - 19:37] mas eu vou perder tempo
[19:37 - 19:38] aqui.
[19:38 - 19:39] Eu vou perder processamento.
[19:40 - 19:40] O meu Maltz
[19:40 - 19:41] vai sofrer um pouco
[19:41 - 19:43] pra negar a requisição.
[19:43 - 19:44] O ideal é que ela
[19:44 - 19:45] nem chegue no Maltz.
[19:46 - 19:47] A mesma coisa
[19:47 - 19:49] com um bot.
[19:49 - 19:50] Com um bot de...
[19:50 - 19:51] Sabe esses bot
[19:51 - 19:51] que injeta
[19:51 - 19:54] e-mail inválido
[19:54 - 19:55] em formulário?
[19:56 - 19:56] Sim.
[19:56 - 19:57] Então, assim,
[19:57 - 19:58] um recurso
[19:58 - 19:58] que a gente tem
[19:58 - 19:59] é o Captcha.
[20:00 - 20:01] Tem o Captcha
[20:01 - 20:02] e tem o ReCaptcha.
[20:03 - 20:03] Então, assim,
[20:03 - 20:06] o problema do Captcha
[20:06 - 20:07] e do ReCaptcha
[20:07 - 20:07] é o seguinte.
[20:07 - 20:08] Eu ainda vou ter que
[20:08 - 20:09] processar esse cara
[20:09 - 20:11] pra negar
[20:11 - 20:12] a requisição dele.
[20:13 - 20:14] O ideal
[20:14 - 20:15] seria esse bot
[20:15 - 20:16] nem conseguir
[20:16 - 20:17] acessar o meu site.
[20:18 - 20:19] Então, assim,
[20:19 - 20:20] eu deixei ele acessar,
[20:21 - 20:22] ele pegou
[20:22 - 20:23] o que ele quis,
[20:23 - 20:24] achou um formulário,
[20:25 - 20:25] aí eu falo,
[20:25 - 20:26] opa,
[20:26 - 20:27] o formulário não.
[20:27 - 20:28] entendeu não?
[20:28 - 20:29] Assim,
[20:29 - 20:31] essa é a ideia
[20:31 - 20:32] do ReCaptcha.
[20:32 - 20:33] Eu ainda estou
[20:33 - 20:34] permitindo
[20:34 - 20:34] que esse cara
[20:34 - 20:35] tenha acesso,
[20:35 - 20:35] entendeu?
[20:36 - 20:37] Eu só estou bloqueando
[20:37 - 20:37] ele de enviar.
[20:38 - 20:39] Quando você usa
[20:39 - 20:39] o Cloudflare
[20:39 - 20:40] ou algum outro
[20:40 - 20:40] provedor
[20:40 - 20:41] que tem esse
[20:41 - 20:42] firewall,
[20:42 - 20:42] vamos dizer assim,
[20:43 - 20:43] você já não deixa
[20:43 - 20:44] nem o cara acessar.
[20:45 - 20:45] Então,
[20:45 - 20:46] eu não preciso
[20:46 - 20:48] pôr o Captcha
[20:48 - 20:48] no meu formulário,
[20:48 - 20:50] porque se identificou
[20:50 - 20:50] que é um bot,
[20:50 - 20:52] ele bloqueia na hora.
[20:53 - 20:53] Entendeu?
[20:53 - 20:54] No caso do Cloudflare,
[20:54 - 20:54] sim.
[20:55 - 20:56] Então, assim,
[20:56 - 20:58] entendeu, né?
[20:58 - 21:00] São duas ideias
[21:00 - 21:01] de como você faz
[21:01 - 21:01] a segurança, né?
[21:02 - 21:03] Ou você tranca o portão,
[21:04 - 21:05] ou você bate o martelo
[21:05 - 21:05] na cabeça do cara
[21:05 - 21:06] depois que ele entrou
[21:06 - 21:07] na sua casa,
[21:07 - 21:07] entendeu?
[21:08 - 21:08] Entendi.
[21:08 - 21:10] As duas...
[21:10 - 21:11] O Cloudflare
[21:11 - 21:12] seria a melhor opção.
[21:12 - 21:13] A minha próxima pergunta
[21:13 - 21:15] seria se poderia
[21:15 - 21:16] usar as duas opções,
[21:16 - 21:16] o Cloudflare
[21:16 - 21:17] e essa opção
[21:17 - 21:18] do Maltic, né?
[21:18 - 21:20] Mas, pelo que você
[21:20 - 21:20] disse aí,
[21:21 - 21:21] o Cloudflare,
[21:22 - 21:22] o CIS só seria
[21:22 - 21:23] a melhor opção
[21:23 - 21:24] e já resolveria
[21:24 - 21:24] o problema, né?
[21:24 - 21:25] Já resolveria o problema.
[21:26 - 21:26] Esse problema
[21:26 - 21:28] de tracking,
[21:28 - 21:29] o do bot também
[21:29 - 21:30] já resolve,
[21:30 - 21:31] porque o Cloudflare,
[21:31 - 21:32] ele tem uma rede
[21:32 - 21:34] de controle de bot.
[21:34 - 21:35] Então, assim,
[21:35 - 21:36] ele mesmo
[21:36 - 21:37] entende
[21:37 - 21:38] os IPs
[21:38 - 21:38] que são bot
[21:38 - 21:40] e a própria comunidade,
[21:40 - 21:41] a própria galera
[21:41 - 21:41] que usa o Cloudflare,
[21:42 - 21:42] quando vai lá
[21:42 - 21:43] e bloqueia um IP,
[21:44 - 21:45] também passa,
[21:45 - 21:46] depois de uma porcentagem
[21:46 - 21:46] de pessoas
[21:46 - 21:47] que bloquearam o mesmo IP,
[21:48 - 21:49] passa que todo mundo
[21:49 - 21:50] recebe esse bloqueio também.
[21:51 - 21:51] Então, assim,
[21:51 - 21:53] às vezes o cara
[21:53 - 21:54] que acessou o seu site,
[21:54 - 21:55] o do Vinícius,
[21:55 - 21:56] o da Rose,
[21:56 - 21:57] sei lá,
[21:57 - 21:57] o décimo cara
[21:57 - 21:59] que bloqueou aquele cara,
[21:59 - 22:00] ele passa a ser bloqueado
[22:00 - 22:01] em toda a rede
[22:01 - 22:02] do Cloudflare.
[22:02 - 22:03] Então, o meu site,
[22:03 - 22:04] a hora que ele vier
[22:04 - 22:04] para o meu site,
[22:05 - 22:06] já está bloqueado.
[22:06 - 22:07] Entendeu?
[22:07 - 22:08] Então, assim,
[22:08 - 22:09] uma das vantagens
[22:09 - 22:10] do Cloudflare
[22:10 - 22:10] é isso aí,
[22:10 - 22:11] o que ele não consegue,
[22:11 - 22:12] ele tenta identificar.
[22:13 - 22:14] O que ele não consegue
[22:14 - 22:14] identificar,
[22:15 - 22:16] a comunidade pode ir lá
[22:16 - 22:17] e colocar para ele,
[22:17 - 22:17] entendeu?
[22:18 - 22:23] É, porque eu coloquei,
[22:23 - 22:24] o meu site
[22:24 - 22:25] estava com esse problema aí,
[22:25 - 22:26] daí eu coloquei
[22:26 - 22:27] Cloudflare, né,
[22:28 - 22:29] e coloquei o,
[22:29 - 22:31] fez o plugin lá,
[22:32 - 22:33] o WordFence.
[22:33 - 22:34] Isso, o WordFence também.
[22:35 - 22:36] Exatamente.
[22:36 - 22:38] Isso que você fala, né?
[22:38 - 22:39] Então, não tem necessidade
[22:39 - 22:40] de deixar restrito aqui.
[22:41 - 22:42] É, o WordFence é bom,
[22:42 - 22:43] é que assim,
[22:43 - 22:44] o WordFence é bom
[22:44 - 22:46] porque ele vai,
[22:46 - 22:47] ele vai não só evitar
[22:47 - 22:48] que a galera
[22:48 - 22:49] tenta invadir o seu site,
[22:50 - 22:51] mas os próprios plugins
[22:51 - 22:52] que você tem,
[22:53 - 22:53] que também
[22:53 - 22:55] faça alguma coisa,
[22:55 - 22:55] entendeu?
[22:56 - 22:57] mas assim,
[22:57 - 22:59] o Cloudflare faz metade
[22:59 - 23:00] do que faz o WordFence,
[23:00 - 23:00] vamos dizer,
[23:01 - 23:01] essa parte de bloqueio.
[23:02 - 23:04] O bom de você bloquear
[23:04 - 23:04] no Cloudflare
[23:04 - 23:06] é que você não usa
[23:06 - 23:08] recurso do seu Wordpress
[23:08 - 23:09] para fazer o bloqueio,
[23:09 - 23:10] você usou recurso
[23:10 - 23:11] do próprio Cloudflare.
[23:11 - 23:11] Aí assim,
[23:12 - 23:12] azar dele,
[23:12 - 23:12] entendeu?
[23:13 - 23:14] Imagina que tem um bot
[23:14 - 23:15] fazendo um milhão
[23:15 - 23:16] de requisições.
[23:16 - 23:17] Se eu não tenho
[23:17 - 23:18] o Cloudflare,
[23:18 - 23:19] eu vou ter que,
[23:19 - 23:20] o seu WordFence
[23:20 - 23:20] vai ter que processar
[23:20 - 23:21] um milhão de requisições.
[23:22 - 23:23] Ele vai abrir a boca,
[23:23 - 23:24] ele vai cair
[23:24 - 23:25] o seu servidor.
[23:26 - 23:26] Então,
[23:26 - 23:28] ele vai bloquear todas,
[23:28 - 23:29] mas ele vai cair
[23:29 - 23:29] porque vai acabar
[23:29 - 23:30] a memória dele,
[23:30 - 23:31] vai acabar a CPU dele,
[23:31 - 23:32] ele vai ter que trabalhar
[23:32 - 23:32] aquilo ali.
[23:33 - 23:33] Quando você usa
[23:33 - 23:34] o Cloudflare,
[23:35 - 23:36] essa requisição
[23:36 - 23:36] nem chega
[23:36 - 23:37] no seu Wordpress.
[23:37 - 23:39] O próprio bloqueia
[23:39 - 23:39] lá no Cloudflare,
[23:39 - 23:40] entendeu?
[23:41 - 23:41] Então, assim,
[23:41 - 23:43] eu estou usando
[23:43 - 23:43] os dois,
[23:43 - 23:44] na verdade.
[23:44 - 23:45] Pode deixar o WordFence
[23:45 - 23:46] e é fantástico.
[23:46 - 23:46] Eu gosto dele.
[23:47 - 23:47] Então,
[23:47 - 23:48] o WordFence
[23:48 - 23:48] sempre aparece
[23:48 - 23:50] o relatório lá,
[23:50 - 23:51] os IPs,
[23:51 - 23:52] os países.
[23:52 - 23:53] Os IPs que ele bloqueia.
[23:54 - 23:54] É.
[23:55 - 23:56] Então,
[23:56 - 23:56] aqui,
[23:56 - 23:56] aqui,
[23:57 - 23:58] deixa o não.
[23:58 - 23:59] Deixa os dois.
[24:00 - 24:00] É,
[24:01 - 24:01] aqui,
[24:01 - 24:02] eu particularmente
[24:02 - 24:02] deixo o não
[24:02 - 24:03] porque eu já bloqueei
[24:03 - 24:04] no Cloudflare.
[24:05 - 24:05] Ah, Luísa,
[24:05 - 24:06] eu não uso o Cloudflare.
[24:07 - 24:08] Aí é bom você deixar
[24:08 - 24:09] assim e colocar aqui.
[24:09 - 24:10] Né,
[24:10 - 24:10] mas assim,
[24:10 - 24:10] é,
[24:12 - 24:13] eu conheço uma pessoa
[24:13 - 24:14] quando eu não gosto do Cloudflare
[24:14 - 24:15] estar aqui
[24:15 - 24:17] nessa live de hoje.
[24:17 - 24:17] Né,
[24:17 - 24:18] só, Vinícius.
[24:18 - 24:19] Liga a câmera aí,
[24:19 - 24:19] Vinícius.
[24:21 - 24:22] O Vinícius,
[24:22 - 24:22] ele usa outro.
[24:25 - 24:26] Ele usa outro, né,
[24:26 - 24:26] Vinícius?
[24:26 - 24:27] Ele usa o,
[24:27 - 24:27] como é que chama?
[24:28 - 24:28] Go,
[24:28 - 24:29] Go,
[24:30 - 24:32] GoCash.
[24:32 - 24:33] GoCash.
[24:33 - 24:34] Mas, na verdade,
[24:34 - 24:35] o Cloudflare é muito bom,
[24:35 - 24:35] assim,
[24:35 - 24:36] Luísa.
[24:36 - 24:36] É porque,
[24:37 - 24:38] é que no caso
[24:38 - 24:39] da nossa aplicação,
[24:39 - 24:39] cara,
[24:39 - 24:39] tem um...
[24:39 - 24:40] Ele precisa de outra coisa, né?
[24:41 - 24:41] É,
[24:41 - 24:42] uma coisa que,
[24:42 - 24:42] assim,
[24:43 - 24:43] eu não posso usar
[24:43 - 24:44] o que todos os sites
[24:44 - 24:45] utilizam,
[24:45 - 24:46] mas ele também tem
[24:46 - 24:47] todas, assim,
[24:47 - 24:47] umas camadas
[24:47 - 24:48] bem parecidas
[24:48 - 24:49] com o que o Cloudflare
[24:49 - 24:50] entrega e tal,
[24:50 - 24:51] e é muito bom,
[24:51 - 24:51] cara.
[24:51 - 24:52] Recentemente,
[24:52 - 24:53] a gente estava recebendo
[24:53 - 24:54] um ataque da Rússia,
[24:54 - 24:55] a gente identificou,
[24:55 - 24:56] começou a mitigar isso,
[24:56 - 24:57] bloqueou todo mundo
[24:57 - 24:58] da Rússia,
[24:58 - 24:59] nada contra a guerra lá,
[24:59 - 25:00] claro,
[25:00 - 25:01] guerra não é legal,
[25:01 - 25:02] mas a gente já fez
[25:02 - 25:03] todo o bloqueio ali,
[25:03 - 25:05] então já realmente resolveu.
[25:05 - 25:07] CDN faz todo o sentido sim,
[25:07 - 25:07] cara.
[25:07 - 25:09] O meu bloqueia a Rússia também,
[25:09 - 25:10] porque estava vindo...
[25:10 - 25:10] Cara,
[25:10 - 25:12] eu cheguei a ter num dia
[25:12 - 25:13] um milhão e meio
[25:13 - 25:14] de requisições da Rússia,
[25:14 - 25:16] de botzinho.
[25:16 - 25:18] Aí o Cloudflare bloqueia,
[25:18 - 25:18] né?
[25:18 - 25:19] O Cloudflare bloqueia
[25:19 - 25:20] e manda o e-mail.
[25:20 - 25:20] Ele falou,
[25:20 - 25:20] olha,
[25:21 - 25:22] bloqueamos temporariamente,
[25:23 - 25:24] daí eu fui lá e marquei
[25:24 - 25:25] como bloquear mesmo lá,
[25:25 - 25:25] sabe?
[25:26 - 25:27] Porque daí eles vão aproveitar
[25:27 - 25:28] para poder estar
[25:28 - 25:29] saindo com todo mundo agora,
[25:29 - 25:29] né?
[25:29 - 25:30] É o...
[25:30 - 25:33] Aqui em Malemã em inglês,
[25:33 - 25:34] o pessoal vai atender
[25:34 - 25:34] os clientes,
[25:34 - 25:35] imagina em Rússia.
[25:35 - 25:35] Então eu falo,
[25:35 - 25:36] ah,
[25:36 - 25:36] Rússia por enquanto
[25:36 - 25:37] eu não quero atender não.
[25:38 - 25:38] Não dá.
[25:40 - 25:40] Mas assim...
[25:40 - 25:42] Eu tive esse problema
[25:42 - 25:42] com os russos
[25:42 - 25:44] há uns três ou quatro anos
[25:44 - 25:44] atrás,
[25:45 - 25:45] mais ou menos,
[25:45 - 25:47] e já foi uma enxurrada
[25:47 - 25:50] de tentativa de acesso.
[25:52 - 25:54] E a Ucrânia também.
[25:54 - 25:57] A Ucrânia eu já tinha bloqueado
[25:57 - 25:58] há muito tempo atrás.
[25:59 - 26:00] Também tinha muita requisição.
[26:01 - 26:02] Assim, de...
[26:02 - 26:03] Eu não sei se alguma lei
[26:03 - 26:05] do país que não tenha,
[26:05 - 26:05] porque vamos supor,
[26:05 - 26:06] tem países que não pode ter, né?
[26:06 - 26:07] Assim,
[26:07 - 26:08] os próprios provedores
[26:08 - 26:09] de serviço,
[26:09 - 26:10] eles criam as...
[26:10 - 26:11] as infras dele
[26:11 - 26:12] em lugares
[26:12 - 26:13] que tem uma...
[26:13 - 26:14] uma lei rígida de dados,
[26:15 - 26:16] de uma série de coisas, né?
[26:16 - 26:17] Eles têm a lei
[26:17 - 26:19] para defender eles mesmos, né?
[26:20 - 26:20] Mas eu não sei
[26:20 - 26:21] como é que funciona lá.
[26:21 - 26:21] Mas assim,
[26:22 - 26:22] nesse caso aqui,
[26:22 - 26:25] só para o Thiago entender,
[26:26 - 26:26] para a Rosa entender,
[26:27 - 26:29] como o Cloudflare bloqueou,
[26:29 - 26:31] eu não sofri nada com isso.
[26:32 - 26:32] Não veio nada
[26:32 - 26:33] para o meu servidor.
[26:33 - 26:34] Ele já cortou
[26:34 - 26:36] o acesso lá.
[26:36 - 26:37] Se eu não tivesse
[26:37 - 26:38] o Cloudflare,
[26:38 - 26:39] o meu servidor
[26:39 - 26:40] ia ter que lidar
[26:40 - 26:40] com tudo isso daí.
[26:41 - 26:42] Aí, qual que é o problema?
[26:42 - 26:42] Eu estou tendo
[26:42 - 26:43] um montão de bot
[26:43 - 26:44] e eu estou usando
[26:44 - 26:45] a minha CPU,
[26:45 - 26:46] a minha memória
[26:46 - 26:46] da máquina
[26:46 - 26:48] para bloquear a bot
[26:48 - 26:50] e o Vinicius,
[26:50 - 26:51] o custódico,
[26:51 - 26:51] que quer mesmo
[26:51 - 26:52] acessar o meu site,
[26:52 - 26:53] não vai conseguir
[26:53 - 26:54] porque já não tem
[26:54 - 26:55] mais espaço.
[26:55 - 26:56] Caiu tudo, né?
[26:57 - 26:58] Então, a vantagem
[26:58 - 27:00] de você bloquear
[27:00 - 27:00] na origem
[27:00 - 27:01] é justamente
[27:01 - 27:04] você liberar
[27:04 - 27:04] o espaço
[27:04 - 27:05] para os usuários
[27:05 - 27:06] mesmo, né?
[27:06 - 27:07] E aí, os bot
[27:07 - 27:08] ficam todos de fora, né?
[27:10 - 27:11] Pegar, pessoal,
[27:11 - 27:11] essa parte então
[27:11 - 27:12] do Cores, né?
[27:12 - 27:14] Que quem quiser marcar
[27:14 - 27:15] pode marcar,
[27:15 - 27:16] mas o ideal
[27:16 - 27:16] é marcar lá,
[27:17 - 27:17] tá bom?
[27:18 - 27:18] Vocês fiquem à vontade.
[27:18 - 27:19] Beleza.
[27:20 - 27:20] Aqui, pessoal,
[27:21 - 27:22] quem usa Docker
[27:22 - 27:24] tem que marcar
[27:24 - 27:24] essa opção aqui,
[27:25 - 27:26] de proxias confiáveis,
[27:27 - 27:27] porque assim,
[27:27 - 27:28] a requisição
[27:28 - 27:29] passa por um proxy
[27:29 - 27:30] e depois ela vem
[27:30 - 27:31] para o servidor do Maltic.
[27:31 - 27:32] Quem não usa Docker
[27:32 - 27:33] não precisa,
[27:33 - 27:35] é um item muito específico,
[27:35 - 27:35] né?
[27:35 - 27:36] Mas só para constar aqui
[27:36 - 27:37] que se alguém instala
[27:37 - 27:38] pelo Docker,
[27:38 - 27:39] tem que marcar isso daqui,
[27:39 - 27:39] tá?
[27:39 - 27:40] Eu já peguei,
[27:40 - 27:41] senão o Maltic
[27:41 - 27:42] não loga,
[27:42 - 27:42] ele não,
[27:43 - 27:44] ele fica no loop infinito.
[27:44 - 27:46] então vira e mexe
[27:46 - 27:47] aparece a consultoria aqui,
[27:47 - 27:47] Luiz,
[27:47 - 27:48] aconteceu com o meu Maltic,
[27:48 - 27:49] você põe o endereço
[27:49 - 27:50] no navegador,
[27:50 - 27:51] o Chrome escreve assim,
[27:51 - 27:54] ele dá um erro lá
[27:54 - 27:56] e fala que o sistema
[27:56 - 27:57] está em loop infinito,
[27:57 - 27:58] ele não consegue
[27:58 - 27:59] entrar em nada,
[27:59 - 28:00] ele fica redirecionando
[28:00 - 28:01] infinitamente.
[28:01 - 28:02] Aí é só você vir aqui
[28:02 - 28:03] e colocar essa opção
[28:03 - 28:04] que ele resolve.
[28:06 - 28:06] Pessoal,
[28:06 - 28:07] ontem eu falei para você,
[28:07 - 28:07] pode falar,
[28:07 - 28:08] o Rosi.
[28:09 - 28:10] Como é que a gente vai saber
[28:10 - 28:12] para poder pôr isso aí?
[28:13 - 28:13] Se é Docker,
[28:13 - 28:14] eu acho que é Docker, né?
[28:16 - 28:16] É,
[28:16 - 28:17] se você está com o Docker,
[28:17 - 28:18] tem que pôr,
[28:18 - 28:18] assim,
[28:19 - 28:20] quando você instala pelo Docker,
[28:21 - 28:22] ele já põe automaticamente
[28:22 - 28:22] para você,
[28:23 - 28:23] entendeu não?
[28:24 - 28:24] Agora assim,
[28:24 - 28:26] se você está usando o Maltic
[28:26 - 28:26] e não tem,
[28:26 - 28:27] então quer dizer que não tem
[28:27 - 28:28] um proxy na frente.
[28:29 - 28:30] É só mesmo nesses casos
[28:30 - 28:31] muito específicos,
[28:31 - 28:31] entendeu não?
[28:31 - 28:32] De quem vai ter um proxy.
[28:33 - 28:35] Você até pode ter o Docker
[28:35 - 28:37] e não ter o proxy.
[28:37 - 28:38] é muito difícil acontecer isso,
[28:38 - 28:39] mas pode acontecer.
[28:40 - 28:40] Mas geralmente,
[28:40 - 28:41] se você tem o Docker,
[28:41 - 28:42] tem um proxy,
[28:42 - 28:43] um NGNX,
[28:43 - 28:43] uma coisa na frente,
[28:43 - 28:45] você vai ter que pôr isso aqui.
[28:45 - 28:46] Isso aqui é uma coisa
[28:46 - 28:47] do Symfony, né?
[28:47 - 28:48] Nem do Maltic, sabe?
[28:49 - 28:50] Mas se você loga
[28:50 - 28:50] no seu Maltic
[28:50 - 28:51] e está funcionando normal
[28:51 - 28:52] e não está preenchido,
[28:53 - 28:53] então não precisa.
[28:54 - 28:56] Se precisasse,
[28:56 - 28:57] você não ia nem entrar
[28:57 - 28:57] no seu Maltic.
[28:58 - 28:59] Então é importante saber.
[28:59 - 29:00] Isso aqui, pessoal,
[29:00 - 29:01] o pessoal apaga.
[29:01 - 29:01] Nossa,
[29:01 - 29:02] o que eu tenho de gente
[29:02 - 29:03] que apaga isso aqui
[29:03 - 29:03] de cliente meu
[29:03 - 29:04] como os meus precisam.
[29:05 - 29:06] Então assim,
[29:06 - 29:06] eu já salvo
[29:06 - 29:07] o backupzinho
[29:07 - 29:09] do arquivo de configuração,
[29:09 - 29:09] porque vira e mexe,
[29:09 - 29:10] alguém vem aqui,
[29:10 - 29:10] olha lá,
[29:10 - 29:11] zero, zero, zero,
[29:12 - 29:12] apaga,
[29:12 - 29:13] eu ponho outra coisa aqui.
[29:13 - 29:14] Aí o Maltic
[29:14 - 29:15] não abre mais.
[29:16 - 29:17] Mas se o seu Maltic
[29:17 - 29:17] está abrindo,
[29:18 - 29:18] não mexe nele, tá?
[29:19 - 29:19] Não mexe.
[29:19 - 29:20] Deixa ele quietinho lá.
[29:22 - 29:23] O meu está normal.
[29:23 - 29:24] Mas não tem nada aqui.
[29:24 - 29:24] E não tem.
[29:25 - 29:26] Então não mexe.
[29:30 - 29:30] Aí, pessoal,
[29:31 - 29:31] aqui, ó,
[29:31 - 29:32] eu falei com vocês,
[29:32 - 29:33] acho que foi ontem também,
[29:34 - 29:36] do...
[29:36 - 29:36] Aqui, ó,
[29:36 - 29:37] cadê?
[29:39 - 29:39] MaxMind aqui, né?
[29:40 - 29:41] É assim, ó,
[29:41 - 29:42] quando uma pessoa
[29:42 - 29:43] abre o e-mail,
[29:43 - 29:44] ela preencha um formulário,
[29:44 - 29:45] ela acessa o seu site,
[29:45 - 29:47] o Maltic vai pegar aí
[29:47 - 29:47] o IP dela
[29:47 - 29:49] e vai num banquinho
[29:49 - 29:50] de dados de IP
[29:50 - 29:51] e fala assim, ó,
[29:51 - 29:53] da onde que é esse IP aqui?
[29:53 - 29:54] Ah, esse IP aqui
[29:54 - 29:55] é de Pindamonha Gaba,
[29:55 - 29:55] São Paulo.
[29:56 - 29:57] Ele vai e salva
[29:57 - 29:58] isso no contato.
[29:58 - 29:59] Então você...
[29:59 - 30:01] Se eu abrir aqui a...
[30:01 - 30:02] A home do meu,
[30:02 - 30:02] deixa eu ver.
[30:03 - 30:04] Vou aumentar o meu aqui.
[30:05 - 30:05] Aparece bastante
[30:05 - 30:07] bandeirinha de país lá.
[30:08 - 30:08] Ou eu tirei do meu,
[30:08 - 30:09] deixa eu ver.
[30:09 - 30:10] Então, assim,
[30:10 - 30:11] quando a gente faz...
[30:11 - 30:12] Ele tem que buscar
[30:12 - 30:13] isso de um banco de dados.
[30:15 - 30:15] Antigamente,
[30:15 - 30:16] a gente usava muito
[30:16 - 30:17] esse cara aqui, ó,
[30:17 - 30:17] MaxMind.
[30:19 - 30:19] Não,
[30:19 - 30:20] esse MaxMind...
[30:21 - 30:22] Só que esse MaxMind aqui,
[30:22 - 30:23] o problema dele
[30:23 - 30:24] é que ele é muito defasado.
[30:25 - 30:26] Demora uma semana
[30:26 - 30:27] para atualizar ele.
[30:27 - 30:28] Então, hoje em dia,
[30:29 - 30:29] tem esse cara aqui, ó,
[30:30 - 30:30] IPStack.
[30:31 - 30:32] Deixa eu acessar para você ver.
[30:32 - 30:33] IPStack.com
[30:33 - 30:34] Tem um artigo
[30:34 - 30:35] no blog da PowerT
[30:35 - 30:36] que ensina a instalar,
[30:36 - 30:37] a configurar ele.
[30:38 - 30:38] Aqui, ó.
[30:38 - 30:39] Você vai se cadastrar
[30:39 - 30:40] gratuitamente nele.
[30:41 - 30:42] Ele vai te dar uma...
[30:42 - 30:44] Uma chavezinha.
[30:44 - 30:45] É um tokenzinho
[30:45 - 30:46] que você vai vir aqui
[30:46 - 30:47] e colar aqui, ó.
[30:47 - 30:48] Esse tokenzinho.
[30:48 - 30:49] Tem indicação aqui, ó.
[30:49 - 30:50] Você vai clicar aqui
[30:50 - 30:50] e vai colar o token dele.
[30:51 - 30:52] A partir daí,
[30:52 - 30:53] sempre que o Malte
[30:53 - 30:53] pegar um IP
[30:53 - 30:55] e ver em que cidade
[30:55 - 30:56] que é aquele IP,
[30:56 - 30:58] ele usa o IPStack.
[30:58 - 31:00] A vantagem do IPStack
[31:00 - 31:00] é que ele é atualizado
[31:00 - 31:01] em tempo real.
[31:02 - 31:02] Então, assim,
[31:02 - 31:03] é muito difícil
[31:03 - 31:04] dele errar.
[31:05 - 31:05] Ó, no meu caso,
[31:05 - 31:06] por exemplo,
[31:06 - 31:06] ó,
[31:06 - 31:07] eu estou em Pindamangaba,
[31:07 - 31:08] certinho, ó.
[31:08 - 31:08] Pindamangaba,
[31:09 - 31:10] pegou aqui, ó,
[31:10 - 31:10] o meu CEP
[31:10 - 31:12] que ele pegou na cidade, né?
[31:12 - 31:12] Não pegou o meu CEP
[31:12 - 31:13] da minha rua
[31:13 - 31:13] porque ele não chega nesse...
[31:14 - 31:15] Mas ele pega tudo aqui, ó.
[31:17 - 31:17] Então, assim,
[31:17 - 31:19] para quem usa Malte,
[31:19 - 31:21] quem quer usar o recurso
[31:21 - 31:22] de geolocalização,
[31:23 - 31:25] esse IPStack.com
[31:25 - 31:26] aqui é uma solução boa.
[31:27 - 31:27] Ele permite
[31:27 - 31:29] 10 mil requisições
[31:29 - 31:30] gratuitas por mês,
[31:30 - 31:31] o que atende
[31:31 - 31:32] muita gente aí, né?
[31:33 - 31:33] Muita mesmo.
[31:33 - 31:34] O pessoal não me atende.
[31:35 - 31:37] 10 mil gratuitas por mês.
[31:37 - 31:38] Então, assim,
[31:38 - 31:39] eu prefiro muito mais
[31:39 - 31:39] usar ele
[31:39 - 31:40] do que usar o MaxMind.
[31:41 - 31:42] Porque o MaxMind,
[31:42 - 31:42] daqui a pouco,
[31:42 - 31:43] ele está falando
[31:43 - 31:43] que eu estou em um lugar,
[31:44 - 31:45] estou em outro, né?
[31:45 - 31:45] Porque vai defasando
[31:45 - 31:46] o banco de dados dele.
[31:47 - 31:48] Então, lá no nosso blog
[31:48 - 31:49] tem um artigo, né?
[31:49 - 31:50] Se você colocar lá
[31:50 - 31:50] no PowerTick,
[31:50 - 31:51] é PowerTick,
[31:51 - 31:52] bate no Google PowerTick,
[31:52 - 31:53] PayStack,
[31:53 - 31:54] vai ter esse artigo
[31:54 - 31:54] de como é que eu configuro
[31:54 - 31:55] isso daqui.
[31:55 - 31:56] É facinho,
[31:56 - 31:57] é só criar a conta gratuita aqui.
[32:02 - 32:03] Get Free Key aqui, né?
[32:03 - 32:04] Você vai preencher aqui
[32:04 - 32:04] um cadastro dele,
[32:04 - 32:05] tem lá o...
[32:05 - 32:06] o...
[32:06 - 32:08] o tokenzinho
[32:08 - 32:09] que ele te dá
[32:09 - 32:10] e você consegue
[32:10 - 32:11] fazer a geolocalização.
[32:12 - 32:13] Para quem não usa
[32:13 - 32:13] geolocalização,
[32:14 - 32:14] não precisa, tá?
[32:15 - 32:16] Tem gente que não
[32:16 - 32:17] não precisa,
[32:17 - 32:18] que não gosta de...
[32:18 - 32:20] de fazer isso daí, né?
[32:21 - 32:22] Aqui, pessoal,
[32:22 - 32:23] então a gente tem aqui
[32:23 - 32:25] até aqui na parte.
[32:25 - 32:25] Oi?
[32:27 - 32:27] O gratuito
[32:27 - 32:29] é 100 solicitações
[32:29 - 32:29] por mês.
[32:30 - 32:30] Ah, 100?
[32:30 - 32:31] Deixa eu ver.
[32:31 - 32:31] Aonde?
[32:32 - 32:33] Nossa!
[32:34 - 32:35] Era 10 mil?
[32:35 - 32:36] Agora tem que pagar agora.
[32:36 - 32:37] Caramba!
[32:37 - 32:38] Caramba!
[32:38 - 32:39] 95 dólar!
[32:39 - 32:40] Deixa quieto!
[32:43 - 32:44] Fica sem geolocalização mesmo.
[32:45 - 32:46] Esse aqui até hoje
[32:46 - 32:47] foi o melhor serviço
[32:47 - 32:48] que eu usei.
[32:48 - 32:48] Assim,
[32:48 - 32:49] eu não sei se a minha conta
[32:49 - 32:50] ainda está com 10 mil.
[32:53 - 32:54] Está me ouvindo?
[32:58 - 32:58] Hã?
[32:58 - 32:58] Não,
[32:58 - 32:59] travou para mim.
[33:01 - 33:01] Eu estou ouvindo
[33:01 - 33:02] normal aqui, Luiz.
[33:02 - 33:03] Está vendo aí?
[33:03 - 33:03] Tá.
[33:04 - 33:05] Agora está.
[33:06 - 33:06] Nossa, gente,
[33:06 - 33:07] aqui mesmo, né?
[33:07 - 33:07] Olha lá,
[33:07 - 33:08] ele não...
[33:08 - 33:10] Ele liberou 100 mesmo agora.
[33:11 - 33:11] Caramba!
[33:12 - 33:13] Era 10...
[33:13 - 33:14] Era 10k isso aqui.
[33:16 - 33:17] É.
[33:17 - 33:18] Mas assim,
[33:19 - 33:19] mas para quem...
[33:19 - 33:21] Aqui é 9 dólar por mês, né?
[33:21 - 33:21] Está vendo aqui,
[33:21 - 33:23] é 9 dólar por mês.
[33:23 - 33:24] Ainda é caro.
[33:24 - 33:24] É a inflação mundial.
[33:25 - 33:26] É a inflação mundial por isso.
[33:27 - 33:29] Ainda é caro, né?
[33:29 - 33:31] Tem 5 e 90, né?
[33:32 - 33:32] Ô, Luiz,
[33:33 - 33:33] vamos particionar
[33:33 - 33:34] todo mundo aí
[33:34 - 33:35] e ficar barato.
[33:37 - 33:37] Aqui, ó,
[33:37 - 33:39] 2 milhões de requisições aqui, ó.
[33:40 - 33:41] Dá para pagar 1 dólar
[33:41 - 33:42] cada um por mês, aí.
[33:44 - 33:44] Mas assim,
[33:45 - 33:45] esse aqui,
[33:46 - 33:46] para quem gosta
[33:46 - 33:48] da geolocalização...
[33:48 - 33:48] Deixa eu ver como está
[33:48 - 33:49] a minha home aqui.
[33:52 - 33:52] Olha lá,
[33:52 - 33:52] ele mostra, né?
[33:53 - 33:54] Os locais aqui, né?
[33:55 - 33:55] Osasco,
[33:55 - 33:55] Ferraz,
[33:56 - 33:56] Vasconcelos,
[33:56 - 33:58] Goiânia...
[33:58 - 33:59] Eu gosto de ver, assim,
[33:59 - 33:59] sabe?
[33:59 - 34:00] Essas questões aqui
[34:00 - 34:02] de localização, né?
[34:03 - 34:03] Mas assim,
[34:04 - 34:05] compensa muito, sabe, gente?
[34:05 - 34:06] Para quem precisa, né?
[34:06 - 34:06] Quem não precisa,
[34:06 - 34:07] não vai precisar
[34:07 - 34:08] contratar nada, né?
[34:09 - 34:10] Mas 100 eu acho
[34:10 - 34:11] que é muito pouco.
[34:12 - 34:12] 100, assim,
[34:13 - 34:14] muito pouco mesmo, assim,
[34:14 - 34:15] para poder valer a pena
[34:15 - 34:16] utilizar, né?
[34:16 - 34:16] É uma pena, né?
[34:16 - 34:17] Nossa, na minha cabeça
[34:17 - 34:18] eu tinha que acesse
[34:18 - 34:19] os 10K ainda.
[34:19 - 34:21] E eu uso ele há muito tempo,
[34:21 - 34:21] esse cara aqui,
[34:21 - 34:22] há muito tempo.
[34:24 - 34:25] Escanagem, né?
[34:25 - 34:25] Ele não tem essa...
[34:27 - 34:28] E aí não tem
[34:28 - 34:29] nenhum outro, né?
[34:29 - 34:29] Para substituir.
[34:31 - 34:32] daqui, sim,
[34:32 - 34:33] que eu tenha testado,
[34:33 - 34:35] quando eu fiz a minha pesquisa
[34:35 - 34:36] e compensou,
[34:36 - 34:37] ele foi o único.
[34:37 - 34:38] Todos esses são...
[34:38 - 34:39] Sim, funciona, né?
[34:39 - 34:40] Mas esse PSTEC
[34:40 - 34:41] foi o único
[34:41 - 34:42] que acertou-se mesmo, sabe?
[34:43 - 34:44] No meu caso aqui,
[34:44 - 34:44] Rosy,
[34:44 - 34:45] que é uma rede complicada
[34:45 - 34:46] mora no interior.
[34:46 - 34:47] Então ele acertou o meu,
[34:48 - 34:50] que para mim já é...
[34:50 - 34:51] Ele acertou o meu,
[34:51 - 34:53] acerta qualquer um.
[34:53 - 34:54] É.
[34:54 - 34:56] A minha nem tem papo.
[34:57 - 34:58] Se você abrir aí,
[34:58 - 34:59] ele aparece o quê?
[34:59 - 35:00] Quando você abre a home,
[35:00 - 35:01] ele mostra?
[35:02 - 35:02] No...
[35:02 - 35:03] PSTEC?
[35:03 - 35:03] Aqui, ó.
[35:03 - 35:04] Abri a home dele, ó.
[35:04 - 35:05] IPSTEC.com.
[35:06 - 35:07] Vê se ele vai mostrar aqui
[35:07 - 35:08] o site certinho, aí, ó.
[35:08 - 35:10] Quem mais quiser colocar aí.
[35:20 - 35:20] Deixa eu ver.
[35:24 - 35:25] Ah, não sei onde ver.
[35:26 - 35:26] Aqui, ó.
[35:27 - 35:29] Se acessa o IPSTEC.com,
[35:29 - 35:30] tem esse quadradinho
[35:30 - 35:31] na minha tela.
[35:31 - 35:32] Está vendo na minha tela aí?
[35:32 - 35:35] O meu aqui, Luiz,
[35:35 - 35:36] ele mostrou
[35:36 - 35:37] que eu estou em São Paulo, né?
[35:38 - 35:40] Para mim também.
[35:40 - 35:41] Ele está mostrando
[35:41 - 35:42] que eu estou em São Paulo.
[35:42 - 35:43] Está errado ele.
[35:43 - 35:44] Não pegou?
[35:44 - 35:46] É, eu estou em Santo André,
[35:46 - 35:46] na verdade, né?
[35:46 - 35:48] Que é a região metropolitana
[35:48 - 35:48] de São Paulo, né?
[35:48 - 35:50] Ele não foi específico.
[35:50 - 35:52] Mas vocês usam...
[35:52 - 35:55] A conexão de vocês
[35:55 - 35:56] é no endereço de vocês?
[35:58 - 35:59] No meu caso, é.
[36:00 - 36:00] No meu caso, é.
[36:01 - 36:02] Aqui hoje eu estou...
[36:02 - 36:02] Tem a esquerda também,
[36:03 - 36:03] mas o meu apareceu
[36:03 - 36:04] Ourinhos.
[36:05 - 36:05] Eu estou usando...
[36:05 - 36:06] Eu estou na região de Ourinhos.
[36:07 - 36:08] É outra cidade.
[36:08 - 36:09] É, porque ele pega
[36:09 - 36:11] por quem que é o dono do IP.
[36:12 - 36:12] Entendeu?
[36:13 - 36:13] Então, vamos supor assim,
[36:14 - 36:15] a empresa que é dona do IP.
[36:17 - 36:18] Aqui na minha cidade,
[36:18 - 36:18] acontece assim,
[36:18 - 36:20] eu uso um provedor
[36:20 - 36:22] que é local aqui,
[36:22 - 36:24] só que o endereço deles
[36:24 - 36:24] é na cidade vizinha.
[36:25 - 36:27] Então, eles são de pinda,
[36:27 - 36:28] mas eles não estão em pinda.
[36:30 - 36:31] Onde está o servidor?
[36:32 - 36:32] Entendeu?
[36:34 - 36:35] Aí eu uso o vivo aqui.
[36:35 - 36:37] A minha aqui.
[36:38 - 36:39] Aí ele pega assim,
[36:39 - 36:40] às vezes ele pega pinda,
[36:40 - 36:41] às vezes ele pega tabaté.
[36:41 - 36:43] Por causa dessa questão minha, sabe?
[36:44 - 36:44] Mas assim,
[36:45 - 36:47] é bem próximo, né?
[36:47 - 36:47] Acho que não sei também
[36:47 - 36:49] se ele pega por latitude
[36:49 - 36:50] onde estou também aqui, né?
[36:50 - 36:51] Mas assim,
[36:52 - 36:53] o que mais acertou até hoje
[36:53 - 36:54] foi esse cara aqui.
[36:54 - 36:56] Esse do IP stack aqui, sabe?
[36:56 - 36:57] Até do que eu usei.
[36:58 - 37:00] E até porque no mount aqui, né?
[37:00 - 37:01] Deixa eu abrir de novo
[37:01 - 37:02] para vocês verem aqui.
[37:06 - 37:07] Pode ver que tem um...
[37:07 - 37:08] Está com 100, né?
[37:08 - 37:09] Porque tem um monte de gente
[37:09 - 37:10] que ele não pega, né?
[37:10 - 37:11] Tô sacanagem isso aqui, hein?
[37:13 - 37:14] De ele não pegar isso aqui, ó.
[37:15 - 37:16] Tem alguns, tem bastante aqui.
[37:16 - 37:17] Tem esses buracos aqui.
[37:17 - 37:18] Já é gente que ele foi tentar
[37:18 - 37:19] fazer a requisição lá
[37:19 - 37:20] e já estava
[37:20 - 37:21] ultrapassado já.
[37:23 - 37:24] É, eu entendo, né?
[37:24 - 37:25] Sacanagem.
[37:25 - 37:26] Ah, mas poucos tem, né?
[37:28 - 37:28] Eu acho que estava
[37:28 - 37:30] os 50 reais por mês.
[37:30 - 37:31] Caramba, cara.
[37:31 - 37:32] E faz tempo
[37:32 - 37:33] que ele mudou para 100, viu?
[37:34 - 37:35] Porque já tem uns dois anos
[37:35 - 37:37] que eu testei ele
[37:37 - 37:39] e eu parei de usar ele
[37:39 - 37:40] justamente por causa disso.
[37:42 - 37:43] É, no começo do ano,
[37:43 - 37:44] custódio,
[37:44 - 37:45] eu fiz uma consultoria
[37:45 - 37:45] e a gente usou
[37:45 - 37:46] pelo N2N, sabe?
[37:47 - 37:48] E tinha lá
[37:48 - 37:50] 10 mil de requisições.
[37:51 - 37:53] É, só se eles voltarem
[37:53 - 37:54] e depois tirarem de novo.
[37:54 - 37:55] Porque eu lembro
[37:55 - 37:55] quando você falou isso.
[37:56 - 37:56] Mas ruim, né, cara?
[37:56 - 37:57] Isso aqui, né?
[37:57 - 37:59] Porque eu acho muito pouco, assim.
[37:59 - 38:00] É pouco aqui,
[38:00 - 38:01] eu não sei, assim.
[38:02 - 38:03] Eu não pagaria 10 dólares
[38:03 - 38:04] para poder já localizar
[38:04 - 38:05] as pessoas, né?
[38:05 - 38:06] Porque eu gosto de ver,
[38:06 - 38:07] eu não uso para nada,
[38:07 - 38:08] mas eu gosto de olhar ali
[38:08 - 38:08] e ver, sabe,
[38:08 - 38:10] onde está a cidade das pessoas, né?
[38:10 - 38:11] Mas, sei lá,
[38:11 - 38:12] talvez para quem
[38:12 - 38:14] precisa da informação, né?
[38:14 - 38:14] Compensa, né?
[38:16 - 38:17] Imagina,
[38:17 - 38:17] para pagar
[38:17 - 38:19] 50 mil requisições por mês.
[38:21 - 38:22] Ó, Luiz,
[38:22 - 38:23] aqui eu estou usando
[38:23 - 38:23] o MaxMind.
[38:24 - 38:25] Eu configurei ele.
[38:26 - 38:27] Eu parei de usar
[38:27 - 38:29] exatamente esse IP stack
[38:29 - 38:30] por causa da limitação de 100,
[38:30 - 38:31] que eu cheguei a usar
[38:31 - 38:32] quando era 10 mil.
[38:32 - 38:33] E aí a gente,
[38:33 - 38:34] o nosso tráfego
[38:34 - 38:35] começou também a aumentar
[38:35 - 38:37] mais que 10 mil ali
[38:37 - 38:37] mensais.
[38:37 - 38:38] E eu falei, poxa,
[38:38 - 38:39] aí eu busquei esse outro
[38:39 - 38:40] e até eu fiz um teste.
[38:40 - 38:41] É esse aqui?
[38:41 - 38:42] O Light 2?
[38:42 - 38:44] Já o Light 2 Siri.
[38:44 - 38:45] Isso, esse mesmo.
[38:45 - 38:45] Isso aqui, né?
[38:45 - 38:45] Esse mesmo.
[38:46 - 38:47] Você gera um pouco também
[38:47 - 38:47] para ele, né?
[38:48 - 38:49] Isso, depois eu...
[38:49 - 38:50] Mas aí você vai entender
[38:50 - 38:51] mais que eu,
[38:51 - 38:51] mas...
[38:51 - 38:52] Aqui eu acabei de fazer
[38:52 - 38:53] um teste pelo site,
[38:53 - 38:54] eu coloquei o endereço IP,
[38:54 - 38:55] eu uso vivo também,
[38:55 - 38:56] fibra,
[38:56 - 38:57] ele deu Arasatuba certinho
[38:57 - 38:58] que é interior de São Paulo
[38:58 - 38:59] onde eu estou, né?
[38:59 - 39:00] Já o outro,
[39:00 - 39:01] o IP stack,
[39:01 - 39:02] ele deu...
[39:02 - 39:04] Itacoaco...
[39:04 - 39:05] Ixi, vai treinar
[39:05 - 39:06] a minha dicção aqui.
[39:07 - 39:08] Itacoaco...
[39:08 - 39:09] Itacoaco, Setúba.
[39:10 - 39:10] Tá mais perto.
[39:11 - 39:12] Pi da manhã gaba,
[39:12 - 39:13] você já vai saber falar.
[39:13 - 39:14] Tá mais perto de mim
[39:14 - 39:15] aqui do que perto de você aí.
[39:16 - 39:17] Então, cara...
[39:17 - 39:18] Mas o meu,
[39:18 - 39:19] mas o meu,
[39:19 - 39:20] eu sei que ele faz isso,
[39:20 - 39:21] ele faz pelo local
[39:21 - 39:22] de onde está o IP.
[39:23 - 39:23] Entendeu?
[39:23 - 39:24] Por exemplo, assim,
[39:24 - 39:25] ó, quem usa
[39:25 - 39:26] conexão de celular
[39:26 - 39:28] também é um problema,
[39:29 - 39:29] né?
[39:29 - 39:29] Porque daí vai ficar
[39:29 - 39:30] mudando toda hora, né?
[39:30 - 39:31] Tem que não estar à toa,
[39:31 - 39:31] entendeu?
[39:32 - 39:34] Mas o Geolite aqui,
[39:34 - 39:34] pessoal,
[39:34 - 39:35] que o Vinícius falou
[39:35 - 39:35] que ele usa,
[39:35 - 39:36] quem for usar o MaxMind
[39:36 - 39:38] tem que gerar uma senha
[39:38 - 39:38] também para ele, né?
[39:38 - 39:39] O Vinícius,
[39:39 - 39:40] ele não é mais aberto, né?
[39:41 - 39:41] Você vai pôr aqui
[39:41 - 39:43] uma senhazinha para ele, né?
[39:44 - 39:44] Exatamente.
[39:44 - 39:45] Eu também estou usando
[39:45 - 39:46] ele faz tempo já.
[39:46 - 39:48] É que vai dar erro
[39:48 - 39:48] que não tem aqui,
[39:48 - 39:50] não tem o...
[39:50 - 39:51] o...
[39:51 - 39:53] o tokenzinho aqui.
[39:53 - 39:54] E é gratuito também, né?
[39:56 - 39:57] Ele é de grátis.
[39:57 - 39:58] É.
[39:58 - 39:59] Aí, assim,
[39:59 - 40:00] ele tem esse delay
[40:00 - 40:01] de uma semana aí
[40:01 - 40:02] de uso, né?
[40:02 - 40:04] Mas já que o IPI stack
[40:04 - 40:06] está com graça,
[40:06 - 40:07] vamos para o MaxMind
[40:07 - 40:07] de novo, então.
[40:07 - 40:08] Vou ter que mudar
[40:08 - 40:08] o meu discurso.
[40:09 - 40:10] Exatamente.
[40:10 - 40:11] Porque nove dólares
[40:11 - 40:12] é melhor você esperar
[40:12 - 40:13] uma semana, né?
[40:13 - 40:15] Vocês me ajudam aí, gente.
[40:15 - 40:17] assim, eu acho caro
[40:17 - 40:18] dez, nove dólares
[40:18 - 40:20] para poder localizar, assim.
[40:20 - 40:20] Eu acho que é muito.
[40:21 - 40:21] Ou então
[40:21 - 40:22] que fosse sob demanda, né?
[40:23 - 40:24] Faz um preço sob demanda.
[40:24 - 40:25] Usou mil,
[40:25 - 40:26] cobra mil meu, né?
[40:26 - 40:27] Sei lá, um dólar e pouco.
[40:28 - 40:29] Mas, assim,
[40:29 - 40:29] eu achei muito, assim,
[40:29 - 40:31] não...
[40:31 - 40:31] Eu prefiro pegar
[40:31 - 40:32] esses dez aí
[40:32 - 40:33] e jogar no centro de grito
[40:33 - 40:34] lá para entregar meus e-mails.
[40:36 - 40:36] Não é verdade?
[40:37 - 40:37] Tá.
[40:38 - 40:38] Muito bem.
[40:38 - 40:39] É um upgrade na máquina
[40:39 - 40:40] que você faz, Rosa?
[40:40 - 40:41] Desses nove dólares
[40:41 - 40:43] que você faz mais um upgradezinho
[40:43 - 40:43] na sua máquina, né?
[40:44 - 40:45] Eu ia falar,
[40:45 - 40:46] uma PPS é um pouquinho maior.
[40:47 - 40:48] Hoje, a cabeça nossa
[40:48 - 40:48] é assim, né?
[40:49 - 40:50] Muita gente que usa
[40:50 - 40:51] ou vem usar o N20
[40:51 - 40:53] porque fala assim,
[40:53 - 40:54] Luiz, eu vou montar
[40:54 - 40:55] as minhas coisas no Zapier
[40:55 - 40:57] e eu fico escolhendo
[40:57 - 40:58] muito bem
[40:58 - 40:58] o que eu coloco lá
[40:58 - 41:00] porque cada caixinha
[41:00 - 41:01] é cobrada, né?
[41:01 - 41:02] Um crédito, né?
[41:03 - 41:03] Aí, quando o cara
[41:03 - 41:04] vem para o N20
[41:04 - 41:06] ele vai colocando,
[41:06 - 41:06] vai colocando,
[41:06 - 41:07] vai colocando,
[41:07 - 41:07] vai colocando e fala,
[41:07 - 41:08] cara, rodou aquilo ali
[41:08 - 41:09] e em lugar nenhum
[41:09 - 41:10] diminuir o crédito,
[41:11 - 41:12] nossa, a cabeça do cara
[41:12 - 41:13] fica assim, né?
[41:13 - 41:14] E assim,
[41:14 - 41:15] e a grande maioria
[41:15 - 41:17] eu tenho que começar
[41:17 - 41:18] a fazer cupom das coisas
[41:18 - 41:20] porque a grande maioria
[41:20 - 41:20] fala assim,
[41:20 - 41:21] cara, troca para o SendGrid.
[41:22 - 41:22] Esse dinheiro
[41:22 - 41:24] que você gastava no Zapier
[41:24 - 41:25] agora você não gasta
[41:25 - 41:25] bem menos no N20.
[41:26 - 41:27] Vai usar o SendGrid
[41:27 - 41:28] ou então vai usar
[41:28 - 41:31] um Spark Post,
[41:31 - 41:32] um Elastic E-mail, né?
[41:32 - 41:33] Porque assim,
[41:33 - 41:35] o Amazon Cs
[41:35 - 41:36] ele é o mais barato
[41:36 - 41:36] de todos,
[41:37 - 41:38] mas o único probleminha
[41:38 - 41:39] dele é que ele não tem
[41:39 - 41:40] um painel, né?
[41:40 - 41:41] Para você poder acompanhar
[41:41 - 41:41] como é que está rodando
[41:41 - 41:42] as coisas nele, né?
[41:43 - 41:43] Então assim,
[41:43 - 41:44] para quem não é muito técnico
[41:44 - 41:45] acaba que é um problema.
[41:46 - 41:46] Então você fala assim,
[41:46 - 41:47] beleza,
[41:47 - 41:48] apesar de a gente fazer
[41:48 - 41:48] muita propaganda
[41:48 - 41:49] no Amazon Cs,
[41:49 - 41:50] ele tem a falta do painel.
[41:51 - 41:53] Se você quer ver o painel,
[41:53 - 41:54] vai para o Elastic E-mail,
[41:54 - 41:56] para o SendGrid,
[41:56 - 41:57] para o Spark Post,
[41:57 - 41:57] vai ter um painel lá
[41:57 - 41:58] de bounce,
[41:58 - 41:59] quem é bounce,
[41:59 - 42:00] quem falhou,
[42:00 - 42:01] você pode baixar a lista.
[42:02 - 42:02] Então assim,
[42:02 - 42:04] eu estou convertendo a galera.
[42:04 - 42:05] Fala assim,
[42:05 - 42:05] sai daqui
[42:05 - 42:06] e joga o dinheiro
[42:06 - 42:07] do seu para lá.
[42:09 - 42:09] Vou fazer isso
[42:09 - 42:10] com o MaxMind também,
[42:10 - 42:12] vou remover o meu artigo
[42:12 - 42:12] do blog,
[42:12 - 42:13] do IPStack com a gente.
[42:14 - 42:15] Tem um novo artigo aqui
[42:15 - 42:17] que fala do MaxMind.
[42:19 - 42:19] Aí pessoal,
[42:19 - 42:21] aqui nessa parte ainda,
[42:21 - 42:22] tem uma,
[42:22 - 42:23] o Maltic ele mantém
[42:23 - 42:24] uma lista aqui,
[42:25 - 42:26] que são bots,
[42:27 - 42:28] que por ventura,
[42:29 - 42:30] eles acessarem
[42:30 - 42:31] o tracking do seu site,
[42:32 - 42:33] o Maltic bloqueia ele.
[42:34 - 42:34] De novo,
[42:35 - 42:37] isso também poderia ser feito
[42:37 - 42:38] no Cloudflare.
[42:38 - 42:40] Só que nesse caso aqui,
[42:40 - 42:41] como a lista é muito grande,
[42:42 - 42:43] convém mais o Maltic
[42:43 - 42:44] deixar aqui.
[42:45 - 42:46] Então, por exemplo,
[42:46 - 42:47] aqui por exemplo,
[42:47 - 42:48] o Baidu,
[42:48 - 42:50] o Baidu está acessando
[42:50 - 42:51] o seu Maltic.
[42:52 - 42:54] Talvez ele esteja acessando
[42:54 - 42:55] o seu site para indexar,
[42:55 - 42:57] e nessa dele acessar
[42:57 - 42:58] o seu site para indexar,
[42:58 - 43:00] ele também está carregando
[43:00 - 43:00] o seu tracking.
[43:01 - 43:02] E aí o Maltic vem aqui
[43:02 - 43:02] e fala,
[43:02 - 43:03] Baidu, sinto muito,
[43:04 - 43:05] mas o Luiz colocou aqui
[43:05 - 43:07] que não quer que você,
[43:09 - 43:10] não quer saber
[43:10 - 43:11] de realização sua aqui não.
[43:11 - 43:12] Então,
[43:12 - 43:13] essa lista aqui pessoal,
[43:13 - 43:14] eu nunca vi também um caso
[43:14 - 43:15] de uma pessoa vir aqui
[43:15 - 43:16] e lançar um manualmente aqui.
[43:17 - 43:17] Mas toda vez que tem
[43:17 - 43:18] um update no Maltic,
[43:19 - 43:20] alguma coisinha a mais,
[43:20 - 43:21] eles põem essa listinha aqui.
[43:22 - 43:22] Então é legal saber
[43:22 - 43:23] que é uma listinha
[43:23 - 43:24] que eles mantém, tá?
[43:24 - 43:25] Essa listinha de bots
[43:25 - 43:25] que eles,
[43:26 - 43:26] que geralmente o pessoal
[43:26 - 43:27] reclama que está gerando
[43:27 - 43:28] tráfego no Maltic.
[43:29 - 43:29] E aqui,
[43:29 - 43:30] eu posso colocar
[43:30 - 43:31] alguns IPs.
[43:32 - 43:33] Só que nesse caso
[43:33 - 43:33] do IP,
[43:34 - 43:34] de novo,
[43:34 - 43:35] é assim,
[43:36 - 43:37] se eu não quero
[43:37 - 43:38] que o IP acesse
[43:38 - 43:38] o meu site,
[43:38 - 43:39] eu bloqueio
[43:39 - 43:39] o Cloudflare.
[43:40 - 43:41] Se eu não quero,
[43:41 - 43:42] se eu quero que ele
[43:42 - 43:43] acesse o meu site,
[43:43 - 43:43] mas eu não quero
[43:43 - 43:44] registrar aquele IP,
[43:45 - 43:47] eu venho aqui no Maltic
[43:47 - 43:48] e coloco o IP aqui.
[43:48 - 43:48] Então,
[43:48 - 43:50] algum IP específico
[43:50 - 43:51] aí de alguma rede,
[43:51 - 43:52] alguma coisa desse tipo
[43:52 - 43:53] assim,
[43:53 - 43:55] você não quer registrar,
[43:56 - 43:56] né?
[43:57 - 43:58] Uma única vez
[43:58 - 43:59] que eu usei
[43:59 - 44:00] essa caixinha aqui,
[44:00 - 44:00] pessoal,
[44:00 - 44:01] uma única vez
[44:01 - 44:02] que eu usei,
[44:02 - 44:03] tem uns três anos,
[44:03 - 44:03] foi ano da pandemia.
[44:04 - 44:05] Uma consultoria
[44:05 - 44:06] que eu fiz com um banco,
[44:06 - 44:06] que o cara falou assim,
[44:06 - 44:07] Luiz,
[44:07 - 44:08] aquele banco ali,
[44:08 - 44:08] eu não quero
[44:08 - 44:09] monitorar nada dele.
[44:10 - 44:10] Então,
[44:11 - 44:12] como o banco usava
[44:12 - 44:12] o IP fixo
[44:12 - 44:14] para fazer a navegação,
[44:14 - 44:14] foi fácil,
[44:14 - 44:15] veio aqui e monitorou.
[44:16 - 44:17] Foi a única vez
[44:17 - 44:18] que eu vi aquilo,
[44:18 - 44:19] isso aqui desse jeito.
[44:19 - 44:20] Então,
[44:20 - 44:21] as pessoas acessavam
[44:21 - 44:22] o normal site,
[44:22 - 44:23] mas ele não queria
[44:23 - 44:25] que registrasse
[44:25 - 44:26] o que as pessoas
[44:26 - 44:27] naquela rede lá
[44:27 - 44:28] fizessem.
[44:28 - 44:29] Foi só essa vez.
[44:30 - 44:31] Mas o Maltic
[44:31 - 44:31] também tem essa opção,
[44:31 - 44:32] tá gente?
[44:32 - 44:32] De vocês virem ali
[44:32 - 44:33] e mudar,
[44:33 - 44:33] tá bom?
[44:36 - 44:36] Avançando aqui,
[44:37 - 44:38] na confusão do tema,
[44:39 - 44:39] a gente viu lá
[44:39 - 44:40] que o Maltic
[44:40 - 44:41] tem tema.
[44:41 - 44:42] O que você pode fazer aqui
[44:42 - 44:44] é configurar o tema padrão
[44:44 - 44:45] para quando você for
[44:45 - 44:46] criar um e-mail,
[44:46 - 44:47] uma landing page,
[44:48 - 44:49] ele mais para o tema padrão.
[44:49 - 44:51] O padrão do Maltic
[44:51 - 44:52] é o tema blank,
[44:52 - 44:52] que é aquele tema
[44:52 - 44:53] que não tem nada,
[44:53 - 44:54] ele é totalmente branco.
[44:55 - 44:56] E aqui você pode,
[44:56 - 44:57] por questão de segurança,
[44:57 - 44:59] isso aqui já vem padrão também,
[44:59 - 45:01] especificar quais arquivos
[45:01 - 45:02] que os temas podem ter.
[45:03 - 45:04] Então,
[45:04 - 45:05] vamos supor que o Vinicius,
[45:05 - 45:06] que é muito esperto,
[45:07 - 45:08] colocou um arquivinho
[45:08 - 45:09] .sh
[45:09 - 45:11] no tema,
[45:11 - 45:12] um arquivinho shell.
[45:13 - 45:14] Por que ele quis fazer isso,
[45:14 - 45:14] eu não sei,
[45:15 - 45:16] mas ele foi lá e colocou,
[45:16 - 45:17] um arquivinho .sh.
[45:18 - 45:19] Se não tiver aqui
[45:19 - 45:20] a extensão sh,
[45:22 - 45:23] o Maltic não deixa subir o tema.
[45:24 - 45:25] Ele vai falar assim,
[45:25 - 45:25] opa,
[45:25 - 45:26] o Luiz só quer saber
[45:26 - 45:27] de imagens,
[45:28 - 45:28] HTML,
[45:29 - 45:29] JavaScript,
[45:30 - 45:30] CSS,
[45:31 - 45:32] não tem nada de SH aqui não.
[45:33 - 45:33] Então,
[45:33 - 45:34] o Maltic vai bloquear,
[45:34 - 45:36] é uma questão de segurança dele.
[45:36 - 45:36] Então,
[45:36 - 45:37] por padrão,
[45:37 - 45:37] já vem,
[45:38 - 45:39] 99% dos casos
[45:39 - 45:40] vão ter esses arquivos
[45:40 - 45:41] aqui no seu tema,
[45:42 - 45:42] que se você quiser
[45:42 - 45:43] colocar um vídeo,
[45:43 - 45:44] olha Luiz,
[45:44 - 45:44] eu quero pôr um vídeo
[45:44 - 45:45] no meu tema,
[45:45 - 45:45] tem que vir aqui,
[45:46 - 45:46] pô,
[45:46 - 45:47] MP4,
[45:48 - 45:48] MOV,
[45:48 - 45:49] sei lá que tipo de vídeo que é,
[45:50 - 45:51] senão ele não deixa subir também,
[45:51 - 45:51] tá bom?
[45:52 - 45:53] Só pra saber disso aqui.
[45:54 - 45:55] E aí pessoal,
[45:55 - 45:56] tem uma opção aqui,
[45:56 - 45:57] que ela é muito importante
[45:57 - 45:58] também em relação
[45:58 - 45:59] à API do Maltic.
[46:01 - 46:01] Lembrando que o Maltic
[46:01 - 46:02] tem dois tipos
[46:02 - 46:04] de conexão por API.
[46:04 - 46:05] A API básica,
[46:06 - 46:06] que ele chama aqui,
[46:06 - 46:07] é o Basic Alt,
[46:08 - 46:09] que ele vai usar
[46:09 - 46:10] um usuário e senha
[46:10 - 46:11] de um usuário do Maltic
[46:11 - 46:12] pra se conectar.
[46:13 - 46:13] Então,
[46:13 - 46:14] eu vou lá no N2N,
[46:14 - 46:15] eu vou no Maltic,
[46:15 - 46:17] crio um usuário N2N,
[46:17 - 46:18] dou uma senha pra ele
[46:18 - 46:19] e uso isso
[46:19 - 46:20] pra fazer o login.
[46:21 - 46:22] Esse método,
[46:22 - 46:22] ele,
[46:24 - 46:25] em alguns provedores,
[46:25 - 46:26] não usam mais
[46:26 - 46:27] esse tipo de login,
[46:27 - 46:28] eles vão usar o Oalt.
[46:29 - 46:30] Só que o Oalt
[46:30 - 46:32] tem uma questão,
[46:32 - 46:33] os tokens,
[46:33 - 46:34] eles expiram,
[46:35 - 46:36] eles têm um tempo de vida.
[46:37 - 46:37] Então assim,
[46:37 - 46:39] a coisa mais comum,
[46:40 - 46:41] mais comum
[46:41 - 46:42] que eu vejo
[46:42 - 46:43] de gente reclamando
[46:43 - 46:44] de API do Maltic
[46:44 - 46:44] é o seguinte,
[46:45 - 46:45] Luiz,
[46:45 - 46:46] eu configurei API
[46:46 - 46:47] e funcionou.
[46:48 - 46:49] Duas semanas.
[46:49 - 46:51] depois ela parou.
[46:52 - 46:52] Assim,
[46:52 - 46:54] esse aí é o discurso
[46:54 - 46:54] padrão
[46:54 - 46:56] de API do Maltic.
[46:57 - 46:57] E por que
[46:57 - 46:58] que acontece isso?
[46:58 - 46:59] Porque por padrão,
[47:00 - 47:01] a API do Maltic,
[47:01 - 47:01] ela vem aqui,
[47:02 - 47:06] e ela expira depois de 14 dias
[47:06 - 47:07] por padrão.
[47:09 - 47:09] Então assim,
[47:10 - 47:11] qual que é o truco que a gente faz?
[47:12 - 47:13] Eu venho aqui,
[47:13 - 47:14] eu ponho um monte de nove,
[47:14 - 47:15] eu ponho um, dois,
[47:15 - 47:16] eu ponho sete noves aqui
[47:16 - 47:18] e eu ponho sete noves embaixo.
[47:19 - 47:20] Então eu não estou nem mais vivo
[47:20 - 47:22] o dia que essa API aqui estourar,
[47:22 - 47:23] ela expirar.
[47:24 - 47:24] Então assim,
[47:25 - 47:27] se você for nos grupos por aí,
[47:27 - 47:28] você vai sempre ver alguém reclamando,
[47:28 - 47:29] gente,
[47:29 - 47:31] configurei aqui o meu Maltic na API,
[47:32 - 47:33] do nada ele parou de funcionar.
[47:34 - 47:34] É isso aqui.
[47:35 - 47:35] Eu falo,
[47:35 - 47:35] amigo,
[47:36 - 47:37] por um acaso,
[47:37 - 47:38] durou duas semanas?
[47:38 - 47:39] Durou,
[47:39 - 47:41] porque estava quase 14 dias lá.
[47:41 - 47:42] Então você criou hoje,
[47:42 - 47:43] na quarta-feira,
[47:44 - 47:45] na próxima quarta-feira,
[47:45 - 47:46] daqui a duas quarta-feiras,
[47:46 - 47:47] ele para de funcionar.
[47:47 - 47:49] Agora se você for nove, nove, nove, nove, nove,
[47:49 - 47:51] vai dar um tempão de dias aqui
[47:51 - 47:53] até que essa API expire.
[47:53 - 47:56] Então essa é a recomendação, tá gente?
[47:56 - 47:59] Sempre que você for usar o Alt,
[47:59 - 48:02] vem aqui nesse tempo de acesso aqui,
[48:02 - 48:04] e coloca um valor grande aqui.
[48:05 - 48:07] E aí você vai ter que gerar uma nova chave
[48:07 - 48:11] para poder se aplicar aqui essa data nela, tá bom?
[48:11 - 48:14] Ela não vai valer para chaves que já estão existentes, tá?
[48:15 - 48:17] Mas assim, isso aqui é batalha.
[48:18 - 48:19] Chegou a gente aqui,
[48:19 - 48:20] Luiz, a API não está funcionando.
[48:21 - 48:21] Olha aqui.
[48:22 - 48:23] Se aqui tiver não,
[48:24 - 48:26] a API não funciona.
[48:26 - 48:27] Então se você marcar aqui,
[48:27 - 48:29] a API está habilitada?
[48:29 - 48:29] Não.
[48:30 - 48:32] Então não a conecta nem por Basic Out,
[48:32 - 48:32] nem por Out.
[48:32 - 48:34] Tem que marcar aqui sim.
[48:35 - 48:36] E aí você vai vir aqui
[48:36 - 48:37] e vai falar assim,
[48:37 - 48:39] você quer usar o Basic Out?
[48:39 - 48:39] Não.
[48:39 - 48:41] Eu só quero usar o Out.
[48:41 - 48:43] E aí você prende aqui embaixo isso aqui.
[48:43 - 48:45] Pegaram, pessoal, essa parte aqui?
[48:45 - 48:46] De que a API vai expirar.
[48:46 - 48:49] É só você vir aqui e aumentar o tempo, né?
[48:50 - 48:52] Aumenta por mais do que os 14 dias aí,
[48:52 - 48:53] que realmente é muito pouco, né?
[48:53 - 48:55] Senão de 12 semanas,
[48:55 - 48:56] você vai ter que ir lá no Out,
[48:56 - 48:57] gerar um novo token,
[48:57 - 48:59] de novo atualizar a sua integração,
[48:59 - 49:00] pausar um novo token,
[49:00 - 49:01] e aí vira um inferno da sua vida.
[49:02 - 49:03] Ô Luiz.
[49:03 - 49:03] Oi.
[49:04 - 49:08] Esse HTTP básico aí é o mesmo Out?
[49:08 - 49:09] Não, ele é o Basic Out.
[49:11 - 49:12] É o Basic Out.
[49:15 - 49:18] Ele, você usa o seu usuário sem do Maltic mesmo
[49:18 - 49:20] para poder acessar a API do Maltic.
[49:21 - 49:22] Quando você usa o Out,
[49:23 - 49:24] você vai vir aqui na casa ali
[49:24 - 49:26] que a gente mostrou na outra aula, né?
[49:26 - 49:27] Na credenciais de API aqui, né?
[49:28 - 49:30] A gente vai fazer isso no N2N, né?
[49:30 - 49:31] A gente vai conectar no Maltic pelo Out.
[49:33 - 49:34] Então, para poder ativar a API,
[49:35 - 49:35] geralmente,
[49:35 - 49:37] geralmente o pessoal vem aqui
[49:37 - 49:39] e tira, né?
[49:39 - 49:40] O Basic Out,
[49:40 - 49:41] que marca esse de baixo como não,
[49:42 - 49:43] e põe aqui.
[49:43 - 49:43] Então, assim,
[49:43 - 49:44] eu estou...
[49:45 - 49:46] O Out,
[49:46 - 49:47] ela é padrão.
[49:48 - 49:49] Não tem como desabilitar ela, né?
[49:49 - 49:51] A não ser que eu desabilite aqui em cima, né?
[49:51 - 49:53] Mas eu posso desabilitar o Basic Out.
[49:54 - 49:55] Tem muita gente que chama...
[49:55 - 49:58] Considera que o Basic Out já é inseguro.
[49:58 - 50:01] Porque eu estou usando o mesmo usuário sem
[50:01 - 50:03] que eu uso para acessar o painel do Maltic.
[50:03 - 50:04] Né?
[50:04 - 50:04] Então, assim,
[50:05 - 50:05] se...
[50:05 - 50:06] Vamos supor,
[50:06 - 50:08] se por algum motivo vazar isso daí,
[50:08 - 50:10] vai vazar um usuário sem
[50:10 - 50:12] que a pessoa pode vir acessar o seu Maltic com ele.
[50:12 - 50:13] Logar no Maltic com ele.
[50:14 - 50:15] Quando você usa o Out,
[50:16 - 50:18] não acontece isso, né?
[50:18 - 50:19] Você está usando um token
[50:19 - 50:20] que você pode vir aqui
[50:20 - 50:21] e expirar esse token para o que você quiser.
[50:21 - 50:23] Apagar o token e a pessoa aperte.
[50:23 - 50:24] Então, por mais que vaze,
[50:25 - 50:26] você vem ali e remove
[50:26 - 50:26] e não tem mais o que fazer.
[50:27 - 50:28] A pessoa não consegue mais acessar.
[50:29 - 50:29] Né?
[50:29 - 50:30] Então, assim, é...
[50:30 - 50:31] Mas, é...
[50:31 - 50:33] Na maioria dos casos, né?
[50:33 - 50:33] Que eu vejo assim, né?
[50:33 - 50:34] É tudo ligado aqui
[50:34 - 50:36] e esse número aqui é muito grande.
[50:36 - 50:38] Você vai resolver os seus problemas aí
[50:38 - 50:40] de conexão com o API.
[50:41 - 50:44] Mas o ideal é que esse básico aí
[50:44 - 50:45] fique desabilitado, então?
[50:45 - 50:47] É, se você não vai usar ele,
[50:47 - 50:48] você tira ele.
[50:49 - 50:49] Né?
[50:49 - 50:50] Você não vai usar ele.
[50:51 - 50:52] Ah, Luiz, eu só vou usar o Out.
[50:52 - 50:53] Então, você pode vir aqui
[50:53 - 50:54] e desabilitar o básico.
[50:55 - 50:55] Entendeu?
[50:55 - 50:57] Agora, se você não quiser usar o Out
[50:57 - 50:58] e quiser usar o básico,
[50:59 - 51:00] aí tem que vir aqui
[51:00 - 51:01] e marcar ele.
[51:02 - 51:02] Mas qual que...
[51:02 - 51:03] O mais recomendado,
[51:03 - 51:04] o mais seguro
[51:04 - 51:05] pelo que você está falando,
[51:05 - 51:05] então, seria o Out.
[51:06 - 51:07] O mais seguro é o Out.
[51:09 - 51:10] Lembrando que tem que...
[51:10 - 51:11] Lembrando que tem que...
[51:11 - 51:13] Se você usar o básico,
[51:13 - 51:14] nunca expira, né?
[51:14 - 51:15] O seu login.
[51:15 - 51:15] Entendeu?
[51:16 - 51:17] Mas se você usar o Out,
[51:17 - 51:18] tem que marcar isso aqui
[51:18 - 51:19] aqui embaixo.
[51:19 - 51:20] Se você não marcar isso aqui
[51:20 - 51:20] aqui embaixo,
[51:20 - 51:21] esse monte de 9 aqui,
[51:22 - 51:24] pô lá, 600, pô um mil,
[51:24 - 51:25] pô alguma coisa desse tipo assim,
[51:25 - 51:27] ele vai expirar rapidinho
[51:27 - 51:28] essa conexão sua,
[51:29 - 51:29] entendeu?
[51:30 - 51:31] É só esse truque mesmo.
[51:31 - 51:31] Mas assim,
[51:31 - 51:34] eu recomendaria que você usasse o Out
[51:34 - 51:35] e aumentasse aqui
[51:35 - 51:36] e desabilitasse
[51:36 - 51:37] por questão de segurança.
[51:38 - 51:38] Entendeu?
[51:39 - 51:40] Desabilita aqui...
[51:40 - 51:41] O meu não é assim.
[51:41 - 51:43] O meu eu uso mais o Basic Out.
[51:44 - 51:45] Eu já vivo no limite.
[51:47 - 51:47] Mas assim,
[51:48 - 51:49] mas realmente,
[51:50 - 51:51] se você for seguir uma boa prática,
[51:52 - 51:54] é você desabilitar o Basic Out
[51:54 - 51:55] e só usar o Out.
[51:55 - 51:58] Não tem necessidade
[51:58 - 51:59] de habilitar os dois no caso, né?
[52:00 - 52:00] Não.
[52:00 - 52:01] Aí não precisa.
[52:03 - 52:03] Beleza.
[52:04 - 52:05] Não precisa.
[52:06 - 52:06] Aí aqui,
[52:06 - 52:08] na parte de ativos,
[52:08 - 52:09] as conforções de ativos,
[52:09 - 52:10] não é uma coisa.
[52:10 - 52:11] Ativos são uns...
[52:11 - 52:12] A gente vai ver mais pra frente
[52:12 - 52:12] o ativo, né?
[52:12 - 52:14] Eu coloquei no Telegram lá
[52:14 - 52:14] um ativo
[52:14 - 52:16] pra vocês poderem acessar a sala.
[52:16 - 52:17] Então, assim que vocês
[52:17 - 52:18] clicam naquele link,
[52:18 - 52:19] ele passa no mouse
[52:19 - 52:21] que registra que vocês clicaram
[52:21 - 52:22] e manda vocês pro Zoom.
[52:23 - 52:24] Então, eu tenho um controle aqui
[52:24 - 52:25] de quem acessou as aulas
[52:25 - 52:27] pra depois eu poder mandar e-mail.
[52:27 - 52:27] Então,
[52:27 - 52:28] ah, eu tenho aqui,
[52:29 - 52:30] é...
[52:30 - 52:31] X pessoas no grupo
[52:31 - 52:32] e eu sei que teve 20
[52:32 - 52:33] que acessaram,
[52:34 - 52:35] então o restante das pessoas
[52:35 - 52:36] eu consigo mandar um e-mail
[52:36 - 52:37] pra elas depois, né?
[52:38 - 52:39] E aqui no ativo,
[52:39 - 52:39] a mesma coisa, né?
[52:40 - 52:40] No meu caso,
[52:41 - 52:42] aqui nos ativos,
[52:42 - 52:44] eu sempre uso um ativo
[52:44 - 52:45] que eles chamam de remoto.
[52:45 - 52:46] Ou seja,
[52:46 - 52:47] eu vou encaminhar a pessoa
[52:47 - 52:48] pra uma outra URL.
[52:49 - 52:50] Quando você quer enviar
[52:50 - 52:51] um arquivo pro Maltic,
[52:52 - 52:53] você pode vir aqui também,
[52:53 - 52:53] ó,
[52:53 - 52:55] e permitir que só determinados
[52:55 - 52:56] tipos de arquivo
[52:56 - 52:58] sejam enviados
[52:58 - 52:59] também por questão
[52:59 - 52:59] de segurança.
[53:00 - 53:01] O Maltic já põe
[53:01 - 53:02] uma listona grande
[53:02 - 53:02] aqui, né,
[53:02 - 53:03] de arquivos
[53:03 - 53:04] que geralmente
[53:04 - 53:05] não tem problema,
[53:06 - 53:07] mas como eu falei pra vocês,
[53:07 - 53:08] um arquivinho SH,
[53:08 - 53:09] que é um arquivinho
[53:09 - 53:10] que pode ser
[53:10 - 53:11] um aplicativozinho
[53:11 - 53:12] pra manipular o Linux.
[53:12 - 53:13] Não tá aqui.
[53:13 - 53:14] Se eu for tentar subir
[53:14 - 53:15] um arquivo SH
[53:15 - 53:15] pro Maltic,
[53:16 - 53:16] ele rejeita.
[53:16 - 53:16] Ele vai falar,
[53:16 - 53:17] opa,
[53:17 - 53:19] esse arquivo não tá listado
[53:19 - 53:21] nos tipos de arquivos
[53:21 - 53:21] permitidos.
[53:22 - 53:22] Então é,
[53:23 - 53:23] é,
[53:23 - 53:24] isso aqui, gente,
[53:24 - 53:24] assim,
[53:24 - 53:25] nunca mexi também
[53:25 - 53:26] nisso daqui.
[53:26 - 53:27] Mas vai que vocês
[53:27 - 53:28] precisam,
[53:28 - 53:29] eu acho que eu mexi
[53:29 - 53:30] uma vez, sim.
[53:31 - 53:31] O cara precisava mandar
[53:31 - 53:32] arquivo do AutoCAD.
[53:33 - 53:34] Nem lembra que extensão
[53:34 - 53:34] que é.
[53:34 - 53:34] Qual que é a extensão
[53:34 - 53:35] do AutoCAD mesmo?
[53:36 - 53:37] Deve ser CAD,
[53:37 - 53:37] sei lá,
[53:37 - 53:38] uma coisa do tipo assim.
[53:38 - 53:40] Ele queria dar um template
[53:40 - 53:40] pros alunos desses,
[53:40 - 53:41] sabe?
[53:41 - 53:41] e não tinha aqui.
[53:42 - 53:43] Aí ele veio aqui
[53:43 - 53:43] e colocou a extensão
[53:43 - 53:44] do AutoCAD dele lá.
[53:45 - 53:45] Mas é,
[53:45 - 53:47] senão não deixava
[53:47 - 53:47] subir o arquivo,
[53:48 - 53:48] sabe?
[53:48 - 53:49] Mas assim,
[53:49 - 53:49] é aquela também, né?
[53:50 - 53:51] Eu particularmente
[53:51 - 53:52] prefiro oferecer
[53:52 - 53:54] um arquivo zip, né?
[53:54 - 53:55] Eu ocupo espaço,
[53:55 - 53:56] eu ocupo menos espaço
[53:56 - 53:57] no meu servidor,
[53:58 - 53:58] né?
[53:58 - 53:58] E eu dou um,
[53:59 - 53:59] acho que é mais fácil,
[53:59 - 54:00] né?
[54:00 - 54:00] Do que dar um arquivo,
[54:00 - 54:02] imagina dar um vídeo
[54:02 - 54:03] pra baixar.
[54:03 - 54:04] Dez pessoas baixando
[54:04 - 54:05] um vídeo do seu Maltic,
[54:05 - 54:07] aí você tá lascado.
[54:08 - 54:08] É melhor,
[54:09 - 54:09] ou põe remoto
[54:09 - 54:10] ou compacta, né?
[54:10 - 54:13] Então ele permite, né?
[54:13 - 54:14] O tamanho máximo
[54:14 - 54:15] que você permite
[54:15 - 54:17] que um arquivo tenha,
[54:17 - 54:17] né?
[54:17 - 54:19] Que nem a Rose falou, né?
[54:19 - 54:19] Que ela tem um rapaz
[54:19 - 54:21] que você tá ajudando ela
[54:21 - 54:22] a mexer no Maltic dela.
[54:22 - 54:23] Vamos supor que a Rose
[54:23 - 54:25] quer subir um vídeo
[54:25 - 54:25] pro Maltic.
[54:26 - 54:27] E aí o vídeo
[54:27 - 54:27] tem dez mega,
[54:28 - 54:28] não vai subir.
[54:29 - 54:30] Tem aqui a extensão
[54:30 - 54:31] pro vídeo, né?
[54:31 - 54:32] O MPG,
[54:32 - 54:33] MPG,
[54:33 - 54:34] é permitido
[54:34 - 54:34] que suba
[54:34 - 54:36] pela extensão do vídeo,
[54:36 - 54:37] mas não é permitido
[54:37 - 54:38] porque o vídeo dela
[54:38 - 54:38] tem dez megas,
[54:39 - 54:40] aqui permite no máximo seis.
[54:41 - 54:42] Então também é um bloqueiozinho
[54:42 - 54:43] que você faz aqui
[54:43 - 54:44] pra impedir
[54:44 - 54:45] que suba arquivos
[54:45 - 54:46] muito grande no Maltic.
[54:47 - 54:47] Beleza, pessoal?
[54:47 - 54:49] Isso aqui é importante.
[54:49 - 54:50] O ideal,
[54:50 - 54:51] eu sei que o Tiago
[54:51 - 54:52] vai perguntar
[54:52 - 54:52] qual que é o ideal.
[54:54 - 54:54] Não, não,
[54:54 - 54:55] eu ia perguntar o seguinte,
[54:55 - 54:56] dentro do ativo
[54:56 - 54:57] tem um link, né?
[54:58 - 54:58] Isso.
[54:58 - 54:58] Esse link
[54:58 - 55:00] ele fica fixo
[55:00 - 55:02] pelo motor da vida
[55:02 - 55:03] ou você precisa
[55:03 - 55:04] mudar ele
[55:04 - 55:04] de tempo em tempo
[55:04 - 55:05] se for necessário?
[55:06 - 55:07] Aí, Tiago,
[55:08 - 55:08] assim,
[55:08 - 55:09] você pode modificar
[55:09 - 55:09] ele se você quiser.
[55:10 - 55:11] Aí cai naquela,
[55:11 - 55:12] assim, por exemplo,
[55:12 - 55:12] assim,
[55:12 - 55:13] eu gosto de deixar
[55:13 - 55:15] o link fixo
[55:15 - 55:16] pra que eu possa
[55:16 - 55:17] modificar ele
[55:17 - 55:17] ao longo do tempo.
[55:17 - 55:19] Eu não modifico o link,
[55:19 - 55:19] eu modifico
[55:19 - 55:20] pra onde eu mando
[55:20 - 55:21] a pessoa.
[55:22 - 55:22] Entendeu ou não?
[55:24 - 55:25] Não, não entendi, Luiz.
[55:26 - 55:28] Porque a ideia
[55:28 - 55:28] do ativo...
[55:28 - 55:29] Eu entendi, mas não entendi.
[55:29 - 55:30] Vou dar um exemplo
[55:30 - 55:31] pra vocês.
[55:31 - 55:32] Ontem eu não coloquei
[55:32 - 55:33] um ativo no Telegram
[55:33 - 55:34] pra assistir a aula.
[55:34 - 55:35] Sim.
[55:35 - 55:36] Foi pra sala do Zoom
[55:36 - 55:37] de ontem.
[55:37 - 55:38] Hoje de manhã
[55:38 - 55:40] eu abri o mesmo ativo
[55:40 - 55:41] e eu mudei
[55:41 - 55:42] o link do Zoom.
[55:43 - 55:44] Vocês clicaram
[55:44 - 55:45] no mesmo link,
[55:45 - 55:45] mas ele encaminhou
[55:45 - 55:47] você pra outro lugar,
[55:47 - 55:48] pra outra sala do Zoom.
[55:48 - 55:48] Ah, sim.
[55:48 - 55:49] O...
[55:49 - 55:53] Você entendeu ou não?
[55:54 - 55:56] O link que você muda,
[55:56 - 55:56] então,
[55:56 - 55:57] não é o link do ativo,
[55:57 - 55:58] é o link
[55:58 - 55:59] original
[55:59 - 56:00] pra onde a pessoa
[56:00 - 56:01] vai acessar.
[56:01 - 56:02] Isso.
[56:03 - 56:05] Esse que é o legal
[56:05 - 56:06] do ativo.
[56:06 - 56:06] Entendeu ou não?
[56:07 - 56:08] Então, imagina assim,
[56:08 - 56:08] vamos supor assim,
[56:08 - 56:09] vai chegar um dia
[56:09 - 56:09] que vai acabar
[56:09 - 56:10] a aula ao vivo,
[56:10 - 56:11] por exemplo.
[56:11 - 56:12] Mas eu vou deixar
[56:12 - 56:13] no grupo lá
[56:13 - 56:14] aquele ativo
[56:14 - 56:14] que tá ali,
[56:14 - 56:15] que vocês estão usando
[56:15 - 56:15] pra poder acessar
[56:15 - 56:16] a aula das duas
[56:16 - 56:16] e das três.
[56:17 - 56:17] O dia que eu não tiver
[56:17 - 56:18] mais aula ao vivo,
[56:18 - 56:19] eu posso modificar
[56:19 - 56:20] esses dois ativos aí
[56:20 - 56:22] pra ele encaminhar você
[56:22 - 56:23] lá pra gravação
[56:23 - 56:23] do curso.
[56:24 - 56:25] Entendeu ou não?
[56:25 - 56:25] Então,
[56:25 - 56:26] a pessoa do futuro
[56:26 - 56:27] que acessar o grupo,
[56:27 - 56:28] ela vai ver lá,
[56:28 - 56:29] hoje vocês clicam
[56:29 - 56:30] naquele link
[56:30 - 56:30] e ele manda vocês
[56:30 - 56:31] pro Zoom.
[56:31 - 56:32] A pessoa do futuro
[56:32 - 56:33] vai clicar
[56:33 - 56:33] e vai cair
[56:33 - 56:34] no meu site
[56:34 - 56:35] lá pra gravação.
[56:36 - 56:36] Então, assim,
[56:36 - 56:38] o legal do ativo
[56:38 - 56:38] é isso,
[56:38 - 56:39] é um link eterno,
[56:39 - 56:40] vamos dizer pra quem clica,
[56:41 - 56:42] mas eu aqui posso
[56:42 - 56:43] modificar o comportamento
[56:43 - 56:43] dele,
[56:43 - 56:44] pra onde que ele
[56:44 - 56:45] encaminha a pessoa.
[56:49 - 56:49] Aí, pessoal,
[56:49 - 56:50] aqui na campanha
[56:50 - 56:51] tem um item
[56:51 - 56:51] importante também
[56:51 - 56:52] que é o seguinte,
[56:54 - 56:55] o Mount,
[56:55 - 56:55] que ele tem
[56:55 - 56:57] um mecanismo dele
[56:57 - 56:58] que quando ele vai
[56:58 - 56:59] executar uma ação,
[56:59 - 57:00] imagina que o Vinicius
[57:00 - 57:01] montou uma campanha
[57:01 - 57:03] que vai mudar
[57:03 - 57:04] o cara de estágio,
[57:04 - 57:04] por exemplo.
[57:04 - 57:05] Então, vai pegar o Luiz
[57:05 - 57:06] do estágio lead
[57:06 - 57:08] e vai avançar
[57:08 - 57:09] um estágio com o Luiz.
[57:10 - 57:11] Não tem ele lá,
[57:11 - 57:11] por exemplo,
[57:11 - 57:12] cliente.
[57:12 - 57:13] Sai do lead
[57:13 - 57:14] e vai pra cliente.
[57:15 - 57:16] Por algum motivo,
[57:16 - 57:17] por qualquer motivo,
[57:17 - 57:19] tava naquela hora
[57:19 - 57:19] que rodou,
[57:19 - 57:20] tava rodando um backup
[57:20 - 57:21] no banco,
[57:21 - 57:21] por exemplo.
[57:22 - 57:23] Travou.
[57:23 - 57:24] Não foi possível
[57:24 - 57:25] o Mount
[57:25 - 57:26] executar aquela tarefa.
[57:27 - 57:28] Ou,
[57:28 - 57:28] vamos supor
[57:28 - 57:30] que o Vinicius
[57:30 - 57:31] vai mandar um e-mail
[57:31 - 57:31] pra Rose.
[57:32 - 57:33] Naquela hora
[57:33 - 57:33] que ele mandou
[57:33 - 57:34] o e-mail pra Rose,
[57:34 - 57:35] acabou o crédito
[57:35 - 57:36] dele lá
[57:36 - 57:36] no centro de grid.
[57:37 - 57:37] Então,
[57:37 - 57:39] você estourou
[57:39 - 57:40] o seu plano,
[57:40 - 57:41] não é mais possível
[57:41 - 57:43] você mandar e-mail.
[57:44 - 57:45] Nessa hora aí,
[57:45 - 57:45] o Mount
[57:45 - 57:46] gerou um erro.
[57:46 - 57:47] Ele vai falar assim,
[57:47 - 57:47] opa,
[57:47 - 57:48] tentei executar
[57:48 - 57:49] uma ação de campanha
[57:49 - 57:51] e não foi possível.
[57:52 - 57:53] Acontece muito
[57:53 - 57:53] com integração,
[57:54 - 57:55] acontece muito
[57:55 - 57:55] com isso daí.
[57:56 - 57:56] Aí,
[57:56 - 57:57] o que acontece?
[57:58 - 57:59] Você pode vir aqui
[57:59 - 58:00] nas configurações
[58:00 - 58:01] da campanha
[58:01 - 58:02] e colocar
[58:02 - 58:03] espere um tempo
[58:03 - 58:05] antes de repetir
[58:05 - 58:06] uma ação que falhou.
[58:07 - 58:07] Então,
[58:07 - 58:08] agora,
[58:08 - 58:09] 4h10,
[58:09 - 58:10] o Vinicius
[58:10 - 58:10] tentou mandar
[58:10 - 58:11] o e-mail
[58:11 - 58:11] pra Rose
[58:11 - 58:12] e não deu.
[58:13 - 58:14] Quando for 5h10,
[58:15 - 58:15] eu pus uma hora ali,
[58:16 - 58:17] o Mount
[58:17 - 58:18] de novo
[58:18 - 58:18] vai tentar mandar
[58:18 - 58:19] e-mail pra Rose.
[58:19 - 58:19] Não deu
[58:19 - 58:20] porque ele não tem crédito ainda.
[58:21 - 58:21] Aí,
[58:21 - 58:22] o Vinicius foi lá
[58:22 - 58:22] e viu,
[58:22 - 58:22] falou,
[58:22 - 58:23] putz,
[58:23 - 58:23] acabou o crédito
[58:23 - 58:24] do centro de grid.
[58:24 - 58:24] Ele vai lá
[58:24 - 58:25] e recarga lá,
[58:25 - 58:26] recarrega o centro de grid dele.
[58:27 - 58:28] Aí,
[58:28 - 58:29] quando for 6h10,
[58:29 - 58:30] o Mount
[58:30 - 58:30] vai de novo
[58:30 - 58:31] tentar e-mail pra Rose.
[58:31 - 58:32] Aí,
[58:32 - 58:32] ele consegue.
[58:32 - 58:33] Aí,
[58:33 - 58:33] vida que segue.
[58:34 - 58:34] Então,
[58:34 - 58:35] assim,
[58:35 - 58:35] o problema,
[58:35 - 58:36] pessoal,
[58:36 - 58:36] é que,
[58:37 - 58:38] vamos supor
[58:38 - 58:38] que o Vinicius
[58:38 - 58:39] não tem o hábito
[58:39 - 58:40] de ficar olhando
[58:40 - 58:41] o centro de grid dele.
[58:41 - 58:42] Não tem o hábito.
[58:43 - 58:45] E tem 10 mil pessoas
[58:45 - 58:45] na campanha.
[58:47 - 58:47] Então,
[58:47 - 58:48] ou seja,
[58:48 - 58:49] vai ter 10 mil pessoas
[58:49 - 58:50] que vão ficar ali
[58:50 - 58:51] até uma semana,
[58:52 - 58:53] de hora em hora,
[58:53 - 58:54] tentando fazer a mesma coisa.
[58:55 - 58:56] Vai sobrecarregar
[58:56 - 58:56] o Mount
[58:56 - 58:56] dele.
[58:57 - 58:58] Enquanto ele não arrumar
[58:58 - 58:59] lá o centro de grid,
[58:59 - 59:00] o Mount
[59:00 - 59:01] aqui não para também.
[59:01 - 59:02] Não para
[59:02 - 59:02] de tentar mandar.
[59:03 - 59:03] Entendeu?
[59:04 - 59:04] Então,
[59:04 - 59:04] assim,
[59:05 - 59:06] ao mesmo tempo
[59:06 - 59:07] que esse recurso é legal,
[59:07 - 59:10] porque pode ser que fale,
[59:10 - 59:11] mas ele vai tentar
[59:11 - 59:12] executar aquilo de novo
[59:12 - 59:13] depois,
[59:13 - 59:14] depois de um tempo
[59:14 - 59:15] que você especificar ali,
[59:15 - 59:17] se vocês não têm o hábito
[59:17 - 59:19] de olhar esse sininho aqui,
[59:19 - 59:21] quando falhar uma campanha,
[59:21 - 59:21] pessoal,
[59:21 - 59:22] esse sininho aqui,
[59:22 - 59:24] ele vai escrever aqui.
[59:24 - 59:25] Não foi possível
[59:25 - 59:26] enviar o lead
[59:26 - 59:27] para a integração.
[59:27 - 59:28] Não foi possível
[59:28 - 59:29] executar uma ação
[59:29 - 59:30] de campanha.
[59:30 - 59:31] Se você logar no Maltic,
[59:32 - 59:32] olha nesse sininho aqui.
[59:33 - 59:35] se tiver coisa errada aqui,
[59:36 - 59:37] você vai ter que ir lá e arrumar,
[59:37 - 59:38] porque senão ele vai ficar,
[59:38 - 59:39] ele vai estar no loop.
[59:39 - 59:39] Então,
[59:40 - 59:40] toda hora,
[59:40 - 59:41] ele vai gerar mais erro.
[59:42 - 59:42] De hora em hora,
[59:42 - 59:43] vai gerar erro
[59:43 - 59:44] para executar aquilo ali.
[59:45 - 59:45] Então,
[59:46 - 59:47] eu conheço gente
[59:47 - 59:47] que vem aqui
[59:47 - 59:49] e marca nunca,
[59:50 - 59:50] ou seja,
[59:51 - 59:52] tentou mandar o e-mail,
[59:52 - 59:52] não deu,
[59:53 - 59:54] desiste,
[59:54 - 59:56] para esse lead aqui.
[59:56 - 59:56] Beleza.
[59:57 - 59:58] Por mais que depois
[59:58 - 59:58] o Vinicius venha
[59:58 - 59:59] e recarregue
[59:59 - 59:59] o sininho dele,
[59:59 - 01:00:01] para aquele cara ali,
[01:00:01 - 01:00:02] o Maltic não rola de novo,
[01:00:02 - 01:00:03] para os próximos,
[01:00:03 - 01:00:04] ele roda.
[01:00:04 - 01:00:04] Entendeu?
[01:00:05 - 01:00:06] Ou tem gente
[01:00:06 - 01:00:06] que vem aqui
[01:00:06 - 01:00:06] e fala,
[01:00:06 - 01:00:07] Luiz,
[01:00:07 - 01:00:08] demora um dia aí,
[01:00:08 - 01:00:08] pelo menos,
[01:00:09 - 01:00:10] três dias,
[01:00:10 - 01:00:10] uma semana.
[01:00:11 - 01:00:11] Então,
[01:00:12 - 01:00:12] vai,
[01:00:12 - 01:00:13] ou tentou mandar hoje.
[01:00:14 - 01:00:15] O e-mail não conseguiu,
[01:00:16 - 01:00:17] o Maltic não vai desistir.
[01:00:17 - 01:00:19] Na semana que vem,
[01:00:19 - 01:00:20] na quarta-feira que vem,
[01:00:20 - 01:00:21] às 14h12,
[01:00:22 - 01:00:23] ele vai tentar de novo
[01:00:23 - 01:00:23] mandar um e-mail
[01:00:23 - 01:00:24] para o Vinicius.
[01:00:24 - 01:00:25] Entendeu?
[01:00:25 - 01:00:26] Mas e se for um e-mail
[01:00:26 - 01:00:27] de broadcast,
[01:00:27 - 01:00:28] por exemplo,
[01:00:28 - 01:00:28] Luiz?
[01:00:29 - 01:00:30] Aqui não,
[01:00:30 - 01:00:30] aqui é só campanha.
[01:00:31 - 01:00:32] Broadcast não entra aqui.
[01:00:32 - 01:00:32] Só campanha.
[01:00:32 - 01:00:33] Só campanha.
[01:00:33 - 01:00:34] Para executar ações de campanha.
[01:00:35 - 01:00:35] Entendeu?
[01:00:35 - 01:00:36] Qualquer tipo de ação de campanha,
[01:00:37 - 01:00:37] mandar e-mail,
[01:00:37 - 01:00:38] mudar estágio,
[01:00:39 - 01:00:40] mandar um webhook,
[01:00:40 - 01:00:41] qualquer coisa que falhar
[01:00:41 - 01:00:42] no Maltic,
[01:00:42 - 01:00:43] na campanha,
[01:00:43 - 01:00:44] ele vai tentar mandar de novo.
[01:00:45 - 01:00:45] Entendeu?
[01:00:45 - 01:00:47] Mas e se for uma campanha,
[01:00:47 - 01:00:47] por exemplo,
[01:00:47 - 01:00:48] que tem um limite,
[01:00:48 - 01:00:49] sei lá,
[01:00:49 - 01:00:50] de...
[01:00:50 - 01:00:51] 24 horas,
[01:00:51 - 01:00:51] por exemplo,
[01:00:52 - 01:00:53] e você coloca o prazo
[01:00:53 - 01:00:54] aí de uma semana...
[01:00:56 - 01:00:58] Ele vai respeitar
[01:00:58 - 01:00:59] esse prazo aí
[01:00:59 - 01:01:00] de 24 horas.
[01:01:00 - 01:01:02] Ele não vai tentar
[01:01:02 - 01:01:02] mandar de novo
[01:01:02 - 01:01:03] para esse cara.
[01:01:04 - 01:01:04] Entendeu?
[01:01:04 - 01:01:04] Entendi.
[01:01:05 - 01:01:06] O Maltic faz esse bloqueio.
[01:01:07 - 01:01:07] Por isso que,
[01:01:08 - 01:01:08] geralmente,
[01:01:09 - 01:01:09] é uma hora, né?
[01:01:09 - 01:01:10] Você vai vir
[01:01:10 - 01:01:10] que vai pôr uma hora.
[01:01:11 - 01:01:12] O meu Maltic,
[01:01:12 - 01:01:13] está como nunca.
[01:01:13 - 01:01:13] O meu Maltic,
[01:01:13 - 01:01:14] que eu não...
[01:01:14 - 01:01:14] Deu erro,
[01:01:15 - 01:01:16] eu prefiro que não mande mesmo.
[01:01:16 - 01:01:16] Entendeu?
[01:01:17 - 01:01:17] Assim,
[01:01:17 - 01:01:18] para não correr risco
[01:01:18 - 01:01:20] de ir em hora errada,
[01:01:20 - 01:01:21] ou em...
[01:01:21 - 01:01:21] Entendeu?
[01:01:22 - 01:01:22] Mas, assim,
[01:01:22 - 01:01:23] falhou fazer o quê?
[01:01:23 - 01:01:24] Segue o jogo.
[01:01:24 - 01:01:25] No meu caso aqui.
[01:01:25 - 01:01:25] Entendeu?
[01:01:26 - 01:01:27] Mas você pode pôr
[01:01:27 - 01:01:28] de hora em hora.
[01:01:28 - 01:01:29] Ele vai ficar de hora em hora
[01:01:29 - 01:01:29] tentando,
[01:01:29 - 01:01:30] até o problema
[01:01:30 - 01:01:31] ser corrigido.
[01:01:31 - 01:01:31] Entendeu?
[01:01:32 - 01:01:32] Então, assim...
[01:01:32 - 01:01:33] Então, na verdade,
[01:01:33 - 01:01:34] esse tempo aí,
[01:01:34 - 01:01:35] ele respeita...
[01:01:35 - 01:01:36] Ele está, digamos assim,
[01:01:36 - 01:01:37] abaixo do tempo
[01:01:37 - 01:01:38] da campanha, né?
[01:01:38 - 01:01:39] Abaixo do tempo da campanha.
[01:01:39 - 01:01:40] Abaixo da campanha.
[01:01:41 - 01:01:41] Entendi.
[01:01:42 - 01:01:43] E esses erros aí,
[01:01:43 - 01:01:45] eles só aparecem no sininho
[01:01:45 - 01:01:45] ou ele...
[01:01:45 - 01:01:46] Só no sininho.
[01:01:47 - 01:01:48] No log.
[01:01:48 - 01:01:49] Só no sininho.
[01:01:50 - 01:01:51] No log,
[01:01:51 - 01:01:51] às vezes,
[01:01:51 - 01:01:51] também aparece.
[01:01:52 - 01:01:53] Dependendo do erro que for,
[01:01:53 - 01:01:53] aparece no log também.
[01:01:54 - 01:01:55] Mas no sininho
[01:01:55 - 01:01:56] que também aparece.
[01:01:57 - 01:01:58] Beleza.
[01:01:59 - 01:02:00] Mas qual o problema
[01:02:00 - 01:02:01] que pode dar, Luiz?
[01:02:02 - 01:02:03] Tipo, você põe uma hora.
[01:02:03 - 01:02:03] Qual o problema
[01:02:03 - 01:02:04] que você pode dar
[01:02:04 - 01:02:05] que você coloca nunca?
[01:02:07 - 01:02:08] Ah, assim...
[01:02:08 - 01:02:11] Dele ficar infinitamente
[01:02:11 - 01:02:12] dando problema ali,
[01:02:12 - 01:02:12] entendeu?
[01:02:12 - 01:02:14] Vai sobrecarregar o Malte.
[01:02:15 - 01:02:16] Então, imagina assim.
[01:02:16 - 01:02:16] Imagina o Vinícius
[01:02:16 - 01:02:17] só de férias, por exemplo.
[01:02:17 - 01:02:18] O Vinícius só de férias
[01:02:18 - 01:02:18] e é só o Vinícius
[01:02:18 - 01:02:19] que olha o sininho de gris dele.
[01:02:19 - 01:02:20] Vai ficar um mês fora.
[01:02:21 - 01:02:22] O Vinícius vai para Bahamas,
[01:02:22 - 01:02:22] o Vinícius.
[01:02:23 - 01:02:25] Aí, de hora em hora,
[01:02:25 - 01:02:26] vamos supor,
[01:02:26 - 01:02:27] o Malte tentou mandar
[01:02:27 - 01:02:28] 10 mil e-mails.
[01:02:28 - 01:02:29] De hora em hora,
[01:02:29 - 01:02:30] ele vai ficar
[01:02:30 - 01:02:31] nesse um mês inteirinho
[01:02:31 - 01:02:33] tentando mandar
[01:02:33 - 01:02:34] esses 10 mil e-mails.
[01:02:34 - 01:02:35] Esses 10 mil e-mails aí.
[01:02:36 - 01:02:37] Até o Vinícius chegar

---

## 📄 Transcrição Integral Contínua

Então beleza, então vamos continuar aqui a nossa aula de configurações do Malte, então na aula anterior a gente passou aqui pelas opções que o Malte oferece de configurações, né, e aí eu tenho aqui a opção de configuração mesmo do Malte, que ela é, também ela é, é importante a gente entender as opções que a gente tem aqui, né, nessa, nessa, nessa questão aqui da, da,
configurações, né, então por exemplo, ó, eu tenho aqui na, na aba configurações do sistema, alguns itens que passam despercebidos para a maioria das pessoas, e que causa bastante transtorno, né, o principal é isso aqui, gente, ó, URL do site, o meu Malte, que vocês podem ver, ó, malte.luizof.dev, certo?
É, tem gente que vem aqui e põe uma barra no final, tem gente que vem aqui e põe aqui, ó, index.php. Qual que é o problema nisso daqui? Todas as URLs que o Malte quer gerar, então quando você monta o e-mail, não vai ter lá o tracking, ele usa essa URL como, como base.
Quando você montar um formulário, ele usa como base, né, é, quando você disparar um e-mail e a pessoa clicar em um link do e-mail, ele usa isso como base.
Então é importante que esteja perfeitamente combinado, então se esse aqui é o endereço mesmo do seu Malte, que beleza.
Ah, Luiz, o meu servidor web aqui, ele vai, ele precisa ter um index.php na frente.
Beleza, né, se tá configurado assim, não tem problema, mas eu tenho que vir aqui e colocar do modo que ele, que ele fala, entendeu?
Porque senão, gente, dá muito problema, é e-mail que é aberto, não registra, é, a pessoa clica num link, cai, não vai pra lugar nenhum, né, geralmente é por problema de configuração do endereço do Malte.
Então é muito importante ficar atento isso daqui.
Tem sistema que, que, que precisa, né, que você use um endereço diferente, mas tem que refletir, tá, o endereço que tá no navegador tem que ser o mesmo que tá no, no, aqui nas configurações, tá.
Então é importante ver, porque eu vejo muito Malte que tá errado e às vezes o cara marca uma consultoria só isso, é só isso, assim, ó, o endereço tá errado, por isso que não tá registrando abertura,
por isso que ele clica no link e dá erro, né, porque tá mandando ele pra um lugar que não existe, entendeu?
Então é importante, tá, gente, assim, assim que instalar o Malte, que vem aqui e vê se tá tudo certinho.
Outra, outra opção importante aqui nessa tela de configuração, aqui do Malte, que são esses caminhos aqui, né, ó.
Então eu tenho um caminho do log, eu tenho um caminho do cache e eu tenho um caminho da imagem.
No Docker, esses caminhos já vêm configurados automaticamente, né, então assim, agora caso você não use Docker,
ah, Luiz, eu tô usando aqui uma instalação que um amigo meu fez, é, tem que ver com ele, tá, gente, se esses caminhos estão corretos aqui.
Então se é pra salvar o log mesmo aqui na pastinha log, se é pra salvar o cache na pastinha cache.
Como eu falei pra vocês, a partir do momento que vocês não usam o Docker, quem não usar o Docker, tem que ficar atento a todos os parâmetros de configuração.
A ideia do Docker é padronizar isso aí, porque eu não tenho que me preocupar.
Mas se eu não uso o Docker, eu tenho que me preocupar, né, então é bom ficar atento, tá, gente, assim, nesses são pequenos detalhes, detalhes muito simples, muito bobo,
mas que faz diferença, tá, no dia a dia aí.
Se o seu mouse tá funcionando, então tá tudo certinho.
Mas se o seu mouse não tá, por exemplo, toda hora quebra cache, ele dá aquele robozinho na tela, então pode ser cache.
Se a sua pasta log, se você vem no log do mouse, que tá sempre vazio, pode ser que ele não tá conseguindo escrever.
Então é bom ficar atento aqui, tá, gente, nesses parâmetros que...
Geralmente quem vai configurar pra vocês daqui é quem instalou o seu mouse.
Alguma dúvida aqui, nessa questão do endereço das pastas?
Só que, gente, assim, é difícil, tá, o cara não configurar pra vocês, é muito difícil mesmo.
Mas pode ser, né, a gente tem que falar, né.
A segunda opção aqui, pessoal, ainda aqui na parte...
Ô Luiz, só voltando nessa primeira etapa aí, esses espaços que ficam em branco,
de fato não precisa inserir nada aí.
Não, onde? Aqui? Aqui no... Esses dois aqui?
É.
É, aqui, assim, é...
Se você deixar em branco, vamos supor, assim, o raiz do mouse,
que assim que a pessoa logar, ela cai no dashboard.
Mas você pode vir aqui e criar uma landing page, criar alguma outra página,
pra que ela possa acessar, entendeu?
Geralmente a gente não preenche isso aqui não, isso aqui vai ficar assim mesmo, entendeu?
E aqui é a página de 404, né, você pode criar uma landing page,
pra quando alguém for acessar uma landing page sobre a landing page não existir,
você customiza pra que sempre mostre uma outra landing page específica.
Mas como na maioria dos casos a gente não usa a landing page do Maltic,
então também não precisa preencher, entendeu?
Então são dois casos, assim, tem aqui, mas o...
Assim, dificilmente você vai mexer, vai alterar isso daqui.
Ainda não vi um caso, assim, de...
Que compensou mudar isso daqui, não.
Mas ele tem a opção, né, assim, algumas coisas nele que ele dá a opção pra gente.
Aí, pessoal, além dessa parte geral aqui, né,
a gente tem esses padrões aqui,
que também são importantes.
Então, olha só.
O Malt tem aqui a paginação, né,
deixa eu abrir aqui a tela de contato,
você vai ter uma paginação aqui, ó.
Aqui ele tá...
Tá vendo que ele mostra sempre de 30 em 30?
Eu não tenho nem 30,
eu tenho 20 contatos nesse Maltic aqui, ó.
Então ele mostra de 30.
Eu vou configurar quantos que eu quero por página aqui.
Isso aqui é importante por quê?
Tem gente que gosta de ver página grande.
Tem gente que gosta de ver página pequena.
Então o Maltic permite que customize.
Isso aqui, pessoal, é importante
porque irrita a pessoa que usa, né.
Então, assim, o cara fala assim,
eu tô com 200 contatos no Maltic.
Se eu vier aqui e pôr 10,
vai ter 20 páginas.
Se eu vier aqui e pôr 100,
vai ter duas páginas.
Depende de como que ele vai querer usar.
Então isso aqui é comum de mexer, tá.
Tem gente que gosta mesmo
de uma página mais longa de contatos
que olhar muito por vez.
Tem gente que já gosta de olhar pouquinho, né.
Então o Maltic tem essa opção
e é legal vocês customizar nesse sentido, né.
Eu uso 30, o nosso Maltic,
que vem como 30 como padrão,
mas eu vejo que o pessoal muda bastante isso daqui.
Outra questão importante, pessoal,
é o fuso horário.
E aqui é o seguinte.
A gente mora no Brasil,
um país grande.
E aqui no Brasil, a gente tem,
acho que o custódio vai me corrigir.
Não sei se são dois ou três fuso horários, né,
que a gente tem.
Então, de Brasília,
tem um que é uma hora a menos
e tem um que é uma hora pra frente, né.
Uma coisa assim.
Acho que Noronha, né.
Tem um de Noronha
e tem um de Manaus, né.
Que eu acho que é uma hora pra trás, né.
Então, assim,
é importante vocês entenderem
que o Maltic,
ele vai salvar
a informação no Banco de Dados
no que a gente chama de UTC,
que é a hora do Meridiano, né.
Então,
agora no UTC,
são três horas pra frente.
Então, agora são
18 horas no UTC.
O Maltic vai salvar
no Banco de Dados
como 18,
18 e 19 agora, né.
Pra gente agora aqui é 15 e 19.
Então, assim,
o que o Maltic vai fazer?
Ele salva como 18,
mas a hora que ele vê aqui
que eu tô no funcionário de São Paulo,
ele tira três horas da hora
e exibe no Maltic pra mim.
Então,
é importante vocês entenderem
que o que tá salvo no banco
tá numa hora.
O que vai ser exibido
vai ser de acordo
com o fuso horário
que vocês colocam.
Pegaram essa parte aqui, pessoal,
do fuso horário?
Então, assim,
ele não vai salvar no Banco
como agora ser no 3 e 20.
Ele vai salvar no Banco
como ser no 18 e 20,
que ele vai salvar sempre no UTC.
O UTC é a hora global,
ele é a hora no zero, né.
A gente tá menos três
de fuso horário do UTC.
O Brasil possui
quatro fuso horários, né.
Quatro.
Ai, que beleza.
Pra atrapalhar,
pra atrapalhar a mesma gente.
Então, assim,
é importante configurar isso aqui,
porque, vamos supor,
um cara de Manaus
que estiver olhando
configurado como São Paulo,
ele vai ter uma diferença
de hora ali.
Se ele agendar o e-mail
pras 10,
vai sair depois
o e-mail dele, né.
Então, assim,
tem que ficar atento
ao seu fuso horário, né.
Colocar no seu fuso horário
pra que o Maltic
funcione desse jeito.
sempre lembrando, né,
que lá no banco de dados
tá salvo
no fuso horário zero, né,
no UTC.
Que no nosso caso aqui
é três horas pra frente,
pra quem mora em São Paulo.
O idioma também, tá, gente.
O idioma aqui,
você pode vir aqui
e mudar o idioma.
Então, o meu Maltic
tá em português,
o Brasil.
O Maltic não é totalmente
traduzido, né,
vamos dizer assim,
não é totalmente
coberto por tradução.
eu tenho que fazer
umas campanhas aí
porque eu sou o gerente
de tradução
pra português do Brasil.
Tenho que começar
a fazer umas campanhas
pra poder trazer a galera
pra traduzir o Maltic.
Mas eu,
eu particularmente
gosto de deixar o Maltic
em inglês.
Eu me sinto mais à vontade.
Até porque são
pequenos termos
que eles escrevem
na tela ali
e geralmente
são uns termos
que a gente usa mesmo, né.
Lead,
e-mail,
isso aí é tudo em inglês, né.
Quem gosta de deixar
em português
não tem problema nenhum,
mas entenda que
nem tudo vai ser
traduzido, tá.
E aí, pessoal,
tem uma opção interessante
que é essa daqui, ó.
Tempo limite
dos dados em cache.
Pra quem tem servidor
mas com pouco recurso,
uma máquina com 1 giga,
com 2 giga,
é legal trabalhar
essa questão do cache aqui, ó.
Olha o que ele escreve ali, ó.
Alguns dados
de gráficos e tabelas
foram armazenados em cache
pra acelerar a carga, né.
Devido à frequência
com o cache,
é...
Devido à frequência
com o condense
de expirar,
atualizar a partir,
isso aqui é em minutos.
Então, eu tô marcando aqui
cada 10 minutos.
Então, de 10 a 10 minutos,
ele vai atualizar
os meus gráficos.
Ah, Luiz,
eu tenho um Mautic
que tá com
1 giga de memória
e uma CPU,
2 gigas e uma CPU.
Seria bom
você vir aqui
e colocar 30,
60,
deixar uma hora
no cache.
Porque quando você
for navegando
no Mautic,
ele vai ficar um pouco
mais rápido,
porque ele não vai ficar
toda hora contando
as informações pra você.
Então, você sabe
que tá de hora em hora
ele atualizando.
Então, você sabe
que quando for 4 horas,
ele vai atualizar
os gráficos pra você.
Assim, isso aqui
também é importante,
gente, nessa questão
de desempenho.
Quanto mais tempo
ficar em cache os dados,
mais rápido
fica o seu Mautic.
Porque você vai estar
evitando ele
ficar toda hora
sobrecarregando
o seu banco de dados
ali só pra fazer
contagem, né?
Então, é importante
ter esse valor aqui.
10 minutos
é um valor legal.
Mas o cara
quer, né?
Ah, Luiz,
eu tô achando
o meu Mautic lento.
Antes de ir lá
e apertar um upgrade lá,
vem aqui e põe 30
pra ver.
Vê como é que o Mautic
vai se comportar, né?
Lógico que você vai
ter que usar ele
pra ele poder
refazer esses caches aí.
Mas você percebe
que ele fica mais rápido, né?
Muito do que
sobrecarrega o Mautic
é justamente
essas contagens,
esses gráficos
que ele mostra.
Aquilo ali
é o grande vilão
de performance
no Mautic.
Aqui temos, né,
a opção de filtro
de intervalo de data
que é esse filtro
aqui de cima,
quer ver?
Deixa eu abrir aqui.
Ele sempre vai mostrar
um mês aqui, ó.
Então, esse gráfico aqui,
ó, ele tá mostrando
um mês,
de 29 a 29,
tá vendo?
Você pode configurar
o quanto que você quer aqui.
De novo,
quanto mais longo
for esse filtro,
um mês, né,
vai buscar
bastante informação aí.
Se você vier aqui
e colocar 24 horas,
por exemplo,
últimas 24 horas,
a pesquisa
que o Mautic
faz é menor.
Então, provavelmente,
ele vai carregar
esses dados aqui.
Você só vai ver
um dia aqui, né,
nesses gráficos,
vai mostrar ali
a hora,
mas você vai carregar
muito mais rápido também.
Então, é mais um fator aí
que é interessante
de vocês customizarem
de acordo
com o Mautic
de vocês aí.
O tempo
que vai ficar em cache
e o quanto
que vocês querem ver
o gráfico.
Será que é importante
mesmo ver
um mês
no gráfico?
Será que não é importante
ver só uma semana
no gráfico?
Então, assim,
cair naquela, né?
Tentar usar
o máximo possível
só o que você precisa.
Você vai estar
otimizando o seu Mautic.
No meu caso,
por exemplo,
um mês pra mim
é muito tempo.
Eu gosto de olhar
uma semana,
duas semanas no máximo, né?
Então,
você pode ajustar
isso daí
pra ele poder...
Aqui, né?
Uma semana,
duas semanas, né?
Pra poder ele
puxar esse gráfico
pra você.
Aqui é o formato
da data.
Recomendo que vocês
não mexam
nisso daqui,
a não ser que vocês
entendam muito bem
o que vocês estão fazendo,
porque vocês estão
passando parâmetro
pro PHP, né?
Como é que o PHP
vai exibir as datas.
Então,
ah, Luiz,
eu mexo com programação,
eu mexo com PHP.
Beleza.
Mas se não mexe,
não mexe aqui,
porque você pode
quebrar totalmente
as datas
e os valores
de data
do seu Mautic.
Então,
isso aqui ele
tem aqui,
mas é um
bombinho isso daqui,
tá, gente?
Ficar bem atento
com isso daqui, tá?
Pessoal,
alguém tem alguma dúvida
aqui nessa questão
dos caches aqui,
dos gráficos,
tudo?
Do idioma,
do fuso horário?
Posso avançar?
Beleza.
Aí, pessoal,
temos aqui
o nosso querido
CORS, né?
Que são os
domínios restritos.
Ele até escreve ali, né?
Gostaria de restringir
domínios que podem
enviar solicitações
CORS
para o seu Mautic.
E aqui você vai
colocar, né?
Digite os domínios.
Ele mostra,
htp
dois ponto
barra barra
domínio.com
um por linha
para o qual você
gostaria de restringir
as solicitações.
Como é que funciona,
pessoal?
A gente não tem
o tracking do Mautic.
É um script que eu vou
lá e pôr no meu site.
Lá no meu
luisof.dev
eu tenho lá o meu
o tracking desse Mautic
aqui naquele site lá.
Só que o Thiago,
o Thiago pode falar assim,
ó,
vou sacanear com o Luiz.
Eu vou pegar o tracking
do Luiz
e vou pôr no meu site também.
Então,
eu vou começar a receber
requisições de quem
visita o meu site
e de quem
visita o site do Thiago.
E isso aí pode me atrapalhar.
De alguma maneira,
vamos supor,
pode me atrapalhar.
Pode sobrecarregar o meu Mautic.
Enfim,
pode acontecer alguma coisa.
Nem sempre, tá, gente?
vai ser de sacanagem assim.
Às vezes acontece
se a gente errar mesmo,
entendeu?
E o que acontece?
Eu posso vir aqui
e falar assim, ó,
beleza,
eu tô recebendo requisições
de outros sites
que eu não quero.
Então,
por boa vontade
ou por sacanagem,
alguém está fazendo isso comigo.
Então,
eu posso vir aqui
e colocar, ó,
luisof.dev.
O que eu tô falando
pro Mautic aqui?
Quando o tracking
recebeu uma informação,
se não tiver vindo
do luisof.dev
é pro Mautic ignorar.
Então,
ou seja,
esse tracking
que o Thiago
pôs no site dele,
o Mautic vai parar
de registrar.
Entendeu?
Então, assim,
é uma maneira
que você tem
de eliminar
que outros sites
estejam
sacaneando com você aí, né?
É muito pouco usado,
tá, gente?
Essa questão do Cores aqui,
muito pouco usado mesmo, né?
Mas,
entenda que o Mautic
tem esse recurso.
Eu não gosto
de usar o Cores,
eu prefiro
utilizar
outras maneiras
de fazer esse bloqueio,
lá no Cloudflare,
em algum outro lugar, assim.
Mas, entenda que você
pode vir aqui
e bloquear, né?
Então,
se alguém colocar o tracking
em qualquer outro lugar,
em qualquer outro site
da internet,
que não seja esse site aqui,
ó,
o Mautic não vai receber
requisição.
Beleza?
Luiz.
Oi?
Mas, e por que
que é muito usado,
visto que é algo importante
pelo que eu entendi
do que você falou?
E qual a diferença
de usar esse recurso aí
direto pelo Mautic
e usar o Cloudflare
como você disse que usa aí?
É que, assim,
até hoje eu não vi
nenhum caso, assim,
de alguém que tenha
pego o script
posto em outro site,
você não?
Assim,
não lidei.
Mas, quando tem
um problema desse,
assim,
de alguém,
vamos dizer assim,
sacaneando você
nesse nível,
lá no Cloudflare
eu posso criar
um firewall,
eu posso bloquear
até outras coisas
que não sejam
o Mautic.
Aquela história, assim,
ó,
se alguém tá fazendo isso,
o Mautic
é o menor
dos meus problemas.
pode ser que o meu próprio site
esteja sofrendo
uma carga muito grande
de algum robô,
por exemplo,
alguma requisição
de algum robô,
entendeu?
Mas, assim,
ele tem,
porque esse aqui,
Tiago,
ele tem porque
ele tem que ter.
As ferramentas de marca,
elas têm que ter
esse controle.
Mas, assim,
se um dia eu identificar
que eu tô com esse problema
aqui,
eu prefiro resolver
em outro lugar,
entendeu?
Esse problema, assim,
de estar...
Quem trabalha muito
com SEO
tem lá os ghosts,
ghost axes,
uma coisa assim, né?
Que são os robozinhos
que ficam o tempo inteiro
acessando o site
e você acha
que são pessoas
que estão acessando,
mas, na verdade,
são bots.
Então, assim,
é mais ou menos
essa ideia.
Mas eu prefiro bloquear
ele no Cloudflare,
vamos dizer assim.
Lá no Cloudflare
tem uma opção lá
que você pode bloquear tudo.
Preciso bloquear lá
porque daí não acessa
nem o mouse
que nem outra coisa,
entendeu?
Eu já bloqueio ele
globalmente,
vamos dizer assim.
Mas, assim,
tem essa opção aqui, né?
É uma opção mais fácil essa
de você vir aqui
e pôr o solomínio.
É mais fácil.
Mas,
geralmente,
quando você tá com
um problema desse,
esse cara tá mexendo
em outros lugares também,
entendeu?
Então, aí,
aí já tem que passar a bola
pra um setor técnico, né?
E falar assim,
olha,
eu tô sofrendo um ataque
de bot aqui.
Aí é melhor você...
Porque, assim,
a regra é assim, Tiago.
É melhor eu não deixar
o cara entrar na minha casa
do que eu deixar ele entrar
e eu pegar ele lá dentro.
Entendeu, né?
Certeza.
Então, assim,
nesse caso aqui,
ele entrou
e eu tô esperando
ele dentro de casa.
Entendeu?
Lá no Cloudflare,
eu já tranquei o portão.
ele nem entrou
pelo portão.
Entendeu?
Então, assim,
é essa analogia,
vamos dizer assim, né?
Eu prefiro que não...
Nesse caso aí,
por exemplo,
quando você colocou
o link aí,
se você deixa ali
na opção sim,
você já bloqueou
que o cara
entra dentro de casa,
no caso, né?
Já bloqueei.
Não,
aqui você tá bloqueando
o que ele...
Aqui você tá deixando
o que ele...
Aqui o Maltz
que vai receber
a requisição ainda
e vai falar assim,
Ah, esse cara
não pode salvar.
E aí ele trava.
O problema
é que eu tô usando
o recurso do meu Maltz
pra isso.
Entendeu?
Então, assim,
o meu Maltz
tá processando
as coisas válidas
e esses inválidos também.
Entendeu?
Então, ele tá
sobrecarregando
o meu Maltz.
Quando você usa
o Cloudflare
e você bloqueia
no Cloudflare,
ele nem chega
a vir pro Maltz.
Ele já para lá
no Cloudflare.
Então, eu torcerizei
o problema.
Entendeu?
Fáculo de Player.
Se vira pra bloquear
o Thiago aí.
Entendeu?
Não.
Eu não quero receber
nada aqui.
Então, meu Maltz
vai ficar menos carregado.
Num cenário
de ataque
de alguém mesmo,
assim,
tem ramo
que o pessoal
é difícil mesmo.
Assim, sabe?
Seguradora.
A gente tem
alguns clientes
de seguradora
que o site
do cara
é inteirinho blindado,
cara.
Porque o pessoal
fica o tempo inteiro
querendo sacanear com ele.
Entendeu?
Então, assim,
é a internet.
A internet é uma guerra, né?
Sim, sim.
Mas, assim,
entenda que a ciência
aqui é uma opção,
mas eu vou perder tempo
aqui.
Eu vou perder processamento.
O meu Maltz
vai sofrer um pouco
pra negar a requisição.
O ideal é que ela
nem chegue no Maltz.
A mesma coisa
com um bot.
Com um bot de...
Sabe esses bot
que injeta
e-mail inválido
em formulário?
Sim.
Então, assim,
um recurso
que a gente tem
é o Captcha.
Tem o Captcha
e tem o ReCaptcha.
Então, assim,
o problema do Captcha
e do ReCaptcha
é o seguinte.
Eu ainda vou ter que
processar esse cara
pra negar
a requisição dele.
O ideal
seria esse bot
nem conseguir
acessar o meu site.
Então, assim,
eu deixei ele acessar,
ele pegou
o que ele quis,
achou um formulário,
aí eu falo,
opa,
o formulário não.
entendeu não?
Assim,
essa é a ideia
do ReCaptcha.
Eu ainda estou
permitindo
que esse cara
tenha acesso,
entendeu?
Eu só estou bloqueando
ele de enviar.
Quando você usa
o Cloudflare
ou algum outro
provedor
que tem esse
firewall,
vamos dizer assim,
você já não deixa
nem o cara acessar.
Então,
eu não preciso
pôr o Captcha
no meu formulário,
porque se identificou
que é um bot,
ele bloqueia na hora.
Entendeu?
No caso do Cloudflare,
sim.
Então, assim,
entendeu, né?
São duas ideias
de como você faz
a segurança, né?
Ou você tranca o portão,
ou você bate o martelo
na cabeça do cara
depois que ele entrou
na sua casa,
entendeu?
Entendi.
As duas...
O Cloudflare
seria a melhor opção.
A minha próxima pergunta
seria se poderia
usar as duas opções,
o Cloudflare
e essa opção
do Maltic, né?
Mas, pelo que você
disse aí,
o Cloudflare,
o CIS só seria
a melhor opção
e já resolveria
o problema, né?
Já resolveria o problema.
Esse problema
de tracking,
o do bot também
já resolve,
porque o Cloudflare,
ele tem uma rede
de controle de bot.
Então, assim,
ele mesmo
entende
os IPs
que são bot
e a própria comunidade,
a própria galera
que usa o Cloudflare,
quando vai lá
e bloqueia um IP,
também passa,
depois de uma porcentagem
de pessoas
que bloquearam o mesmo IP,
passa que todo mundo
recebe esse bloqueio também.
Então, assim,
às vezes o cara
que acessou o seu site,
o do Vinícius,
o da Rose,
sei lá,
o décimo cara
que bloqueou aquele cara,
ele passa a ser bloqueado
em toda a rede
do Cloudflare.
Então, o meu site,
a hora que ele vier
para o meu site,
já está bloqueado.
Entendeu?
Então, assim,
uma das vantagens
do Cloudflare
é isso aí,
o que ele não consegue,
ele tenta identificar.
O que ele não consegue
identificar,
a comunidade pode ir lá
e colocar para ele,
entendeu?
É, porque eu coloquei,
o meu site
estava com esse problema aí,
daí eu coloquei
Cloudflare, né,
e coloquei o,
fez o plugin lá,
o WordFence.
Isso, o WordFence também.
Exatamente.
Isso que você fala, né?
Então, não tem necessidade
de deixar restrito aqui.
É, o WordFence é bom,
é que assim,
o WordFence é bom
porque ele vai,
ele vai não só evitar
que a galera
tenta invadir o seu site,
mas os próprios plugins
que você tem,
que também
faça alguma coisa,
entendeu?
mas assim,
o Cloudflare faz metade
do que faz o WordFence,
vamos dizer,
essa parte de bloqueio.
O bom de você bloquear
no Cloudflare
é que você não usa
recurso do seu Wordpress
para fazer o bloqueio,
você usou recurso
do próprio Cloudflare.
Aí assim,
azar dele,
entendeu?
Imagina que tem um bot
fazendo um milhão
de requisições.
Se eu não tenho
o Cloudflare,
eu vou ter que,
o seu WordFence
vai ter que processar
um milhão de requisições.
Ele vai abrir a boca,
ele vai cair
o seu servidor.
Então,
ele vai bloquear todas,
mas ele vai cair
porque vai acabar
a memória dele,
vai acabar a CPU dele,
ele vai ter que trabalhar
aquilo ali.
Quando você usa
o Cloudflare,
essa requisição
nem chega
no seu Wordpress.
O próprio bloqueia
lá no Cloudflare,
entendeu?
Então, assim,
eu estou usando
os dois,
na verdade.
Pode deixar o WordFence
e é fantástico.
Eu gosto dele.
Então,
o WordFence
sempre aparece
o relatório lá,
os IPs,
os países.
Os IPs que ele bloqueia.
É.
Então,
aqui,
aqui,
deixa o não.
Deixa os dois.
É,
aqui,
eu particularmente
deixo o não
porque eu já bloqueei
no Cloudflare.
Ah, Luísa,
eu não uso o Cloudflare.
Aí é bom você deixar
assim e colocar aqui.
Né,
mas assim,
é,
eu conheço uma pessoa
quando eu não gosto do Cloudflare
estar aqui
nessa live de hoje.
Né,
só, Vinícius.
Liga a câmera aí,
Vinícius.
O Vinícius,
ele usa outro.
Ele usa outro, né,
Vinícius?
Ele usa o,
como é que chama?
Go,
Go,
GoCash.
GoCash.
Mas, na verdade,
o Cloudflare é muito bom,
assim,
Luísa.
É porque,
é que no caso
da nossa aplicação,
cara,
tem um...
Ele precisa de outra coisa, né?
É,
uma coisa que,
assim,
eu não posso usar
o que todos os sites
utilizam,
mas ele também tem
todas, assim,
umas camadas
bem parecidas
com o que o Cloudflare
entrega e tal,
e é muito bom,
cara.
Recentemente,
a gente estava recebendo
um ataque da Rússia,
a gente identificou,
começou a mitigar isso,
bloqueou todo mundo
da Rússia,
nada contra a guerra lá,
claro,
guerra não é legal,
mas a gente já fez
todo o bloqueio ali,
então já realmente resolveu.
CDN faz todo o sentido sim,
cara.
O meu bloqueia a Rússia também,
porque estava vindo...
Cara,
eu cheguei a ter num dia
um milhão e meio
de requisições da Rússia,
de botzinho.
Aí o Cloudflare bloqueia,
né?
O Cloudflare bloqueia
e manda o e-mail.
Ele falou,
olha,
bloqueamos temporariamente,
daí eu fui lá e marquei
como bloquear mesmo lá,
sabe?
Porque daí eles vão aproveitar
para poder estar
saindo com todo mundo agora,
né?
É o...
Aqui em Malemã em inglês,
o pessoal vai atender
os clientes,
imagina em Rússia.
Então eu falo,
ah,
Rússia por enquanto
eu não quero atender não.
Não dá.
Mas assim...
Eu tive esse problema
com os russos
há uns três ou quatro anos
atrás,
mais ou menos,
e já foi uma enxurrada
de tentativa de acesso.
E a Ucrânia também.
A Ucrânia eu já tinha bloqueado
há muito tempo atrás.
Também tinha muita requisição.
Assim, de...
Eu não sei se alguma lei
do país que não tenha,
porque vamos supor,
tem países que não pode ter, né?
Assim,
os próprios provedores
de serviço,
eles criam as...
as infras dele
em lugares
que tem uma...
uma lei rígida de dados,
de uma série de coisas, né?
Eles têm a lei
para defender eles mesmos, né?
Mas eu não sei
como é que funciona lá.
Mas assim,
nesse caso aqui,
só para o Thiago entender,
para a Rosa entender,
como o Cloudflare bloqueou,
eu não sofri nada com isso.
Não veio nada
para o meu servidor.
Ele já cortou
o acesso lá.
Se eu não tivesse
o Cloudflare,
o meu servidor
ia ter que lidar
com tudo isso daí.
Aí, qual que é o problema?
Eu estou tendo
um montão de bot
e eu estou usando
a minha CPU,
a minha memória
da máquina
para bloquear a bot
e o Vinicius,
o custódico,
que quer mesmo
acessar o meu site,
não vai conseguir
porque já não tem
mais espaço.
Caiu tudo, né?
Então, a vantagem
de você bloquear
na origem
é justamente
você liberar
o espaço
para os usuários
mesmo, né?
E aí, os bot
ficam todos de fora, né?
Pegar, pessoal,
essa parte então
do Cores, né?
Que quem quiser marcar
pode marcar,
mas o ideal
é marcar lá,
tá bom?
Vocês fiquem à vontade.
Beleza.
Aqui, pessoal,
quem usa Docker
tem que marcar
essa opção aqui,
de proxias confiáveis,
porque assim,
a requisição
passa por um proxy
e depois ela vem
para o servidor do Maltic.
Quem não usa Docker
não precisa,
é um item muito específico,
né?
Mas só para constar aqui
que se alguém instala
pelo Docker,
tem que marcar isso daqui,
tá?
Eu já peguei,
senão o Maltic
não loga,
ele não,
ele fica no loop infinito.
então vira e mexe
aparece a consultoria aqui,
Luiz,
aconteceu com o meu Maltic,
você põe o endereço
no navegador,
o Chrome escreve assim,
ele dá um erro lá
e fala que o sistema
está em loop infinito,
ele não consegue
entrar em nada,
ele fica redirecionando
infinitamente.
Aí é só você vir aqui
e colocar essa opção
que ele resolve.
Pessoal,
ontem eu falei para você,
pode falar,
o Rosi.
Como é que a gente vai saber
para poder pôr isso aí?
Se é Docker,
eu acho que é Docker, né?
É,
se você está com o Docker,
tem que pôr,
assim,
quando você instala pelo Docker,
ele já põe automaticamente
para você,
entendeu não?
Agora assim,
se você está usando o Maltic
e não tem,
então quer dizer que não tem
um proxy na frente.
É só mesmo nesses casos
muito específicos,
entendeu não?
De quem vai ter um proxy.
Você até pode ter o Docker
e não ter o proxy.
é muito difícil acontecer isso,
mas pode acontecer.
Mas geralmente,
se você tem o Docker,
tem um proxy,
um NGNX,
uma coisa na frente,
você vai ter que pôr isso aqui.
Isso aqui é uma coisa
do Symfony, né?
Nem do Maltic, sabe?
Mas se você loga
no seu Maltic
e está funcionando normal
e não está preenchido,
então não precisa.
Se precisasse,
você não ia nem entrar
no seu Maltic.
Então é importante saber.
Isso aqui, pessoal,
o pessoal apaga.
Nossa,
o que eu tenho de gente
que apaga isso aqui
de cliente meu
como os meus precisam.
Então assim,
eu já salvo
o backupzinho
do arquivo de configuração,
porque vira e mexe,
alguém vem aqui,
olha lá,
zero, zero, zero,
apaga,
eu ponho outra coisa aqui.
Aí o Maltic
não abre mais.
Mas se o seu Maltic
está abrindo,
não mexe nele, tá?
Não mexe.
Deixa ele quietinho lá.
O meu está normal.
Mas não tem nada aqui.
E não tem.
Então não mexe.
Aí, pessoal,
aqui, ó,
eu falei com vocês,
acho que foi ontem também,
do...
Aqui, ó,
cadê?
MaxMind aqui, né?
É assim, ó,
quando uma pessoa
abre o e-mail,
ela preencha um formulário,
ela acessa o seu site,
o Maltic vai pegar aí
o IP dela
e vai num banquinho
de dados de IP
e fala assim, ó,
da onde que é esse IP aqui?
Ah, esse IP aqui
é de Pindamonha Gaba,
São Paulo.
Ele vai e salva
isso no contato.
Então você...
Se eu abrir aqui a...
A home do meu,
deixa eu ver.
Vou aumentar o meu aqui.
Aparece bastante
bandeirinha de país lá.
Ou eu tirei do meu,
deixa eu ver.
Então, assim,
quando a gente faz...
Ele tem que buscar
isso de um banco de dados.
Antigamente,
a gente usava muito
esse cara aqui, ó,
MaxMind.
Não,
esse MaxMind...
Só que esse MaxMind aqui,
o problema dele
é que ele é muito defasado.
Demora uma semana
para atualizar ele.
Então, hoje em dia,
tem esse cara aqui, ó,
IPStack.
Deixa eu acessar para você ver.
IPStack.com
Tem um artigo
no blog da PowerT
que ensina a instalar,
a configurar ele.
Aqui, ó.
Você vai se cadastrar
gratuitamente nele.
Ele vai te dar uma...
Uma chavezinha.
É um tokenzinho
que você vai vir aqui
e colar aqui, ó.
Esse tokenzinho.
Tem indicação aqui, ó.
Você vai clicar aqui
e vai colar o token dele.
A partir daí,
sempre que o Malte
pegar um IP
e ver em que cidade
que é aquele IP,
ele usa o IPStack.
A vantagem do IPStack
é que ele é atualizado
em tempo real.
Então, assim,
é muito difícil
dele errar.
Ó, no meu caso,
por exemplo,
ó,
eu estou em Pindamangaba,
certinho, ó.
Pindamangaba,
pegou aqui, ó,
o meu CEP
que ele pegou na cidade, né?
Não pegou o meu CEP
da minha rua
porque ele não chega nesse...
Mas ele pega tudo aqui, ó.
Então, assim,
para quem usa Malte,
quem quer usar o recurso
de geolocalização,
esse IPStack.com
aqui é uma solução boa.
Ele permite
10 mil requisições
gratuitas por mês,
o que atende
muita gente aí, né?
Muita mesmo.
O pessoal não me atende.
10 mil gratuitas por mês.
Então, assim,
eu prefiro muito mais
usar ele
do que usar o MaxMind.
Porque o MaxMind,
daqui a pouco,
ele está falando
que eu estou em um lugar,
estou em outro, né?
Porque vai defasando
o banco de dados dele.
Então, lá no nosso blog
tem um artigo, né?
Se você colocar lá
no PowerTick,
é PowerTick,
bate no Google PowerTick,
PayStack,
vai ter esse artigo
de como é que eu configuro
isso daqui.
É facinho,
é só criar a conta gratuita aqui.
Get Free Key aqui, né?
Você vai preencher aqui
um cadastro dele,
tem lá o...
o...
o tokenzinho
que ele te dá
e você consegue
fazer a geolocalização.
Para quem não usa
geolocalização,
não precisa, tá?
Tem gente que não
não precisa,
que não gosta de...
de fazer isso daí, né?
Aqui, pessoal,
então a gente tem aqui
até aqui na parte.
Oi?
O gratuito
é 100 solicitações
por mês.
Ah, 100?
Deixa eu ver.
Aonde?
Nossa!
Era 10 mil?
Agora tem que pagar agora.
Caramba!
Caramba!
95 dólar!
Deixa quieto!
Fica sem geolocalização mesmo.
Esse aqui até hoje
foi o melhor serviço
que eu usei.
Assim,
eu não sei se a minha conta
ainda está com 10 mil.
Está me ouvindo?
Hã?
Não,
travou para mim.
Eu estou ouvindo
normal aqui, Luiz.
Está vendo aí?
Tá.
Agora está.
Nossa, gente,
aqui mesmo, né?
Olha lá,
ele não...
Ele liberou 100 mesmo agora.
Caramba!
Era 10...
Era 10k isso aqui.
É.
Mas assim,
mas para quem...
Aqui é 9 dólar por mês, né?
Está vendo aqui,
é 9 dólar por mês.
Ainda é caro.
É a inflação mundial.
É a inflação mundial por isso.
Ainda é caro, né?
Tem 5 e 90, né?
Ô, Luiz,
vamos particionar
todo mundo aí
e ficar barato.
Aqui, ó,
2 milhões de requisições aqui, ó.
Dá para pagar 1 dólar
cada um por mês, aí.
Mas assim,
esse aqui,
para quem gosta
da geolocalização...
Deixa eu ver como está
a minha home aqui.
Olha lá,
ele mostra, né?
Os locais aqui, né?
Osasco,
Ferraz,
Vasconcelos,
Goiânia...
Eu gosto de ver, assim,
sabe?
Essas questões aqui
de localização, né?
Mas assim,
compensa muito, sabe, gente?
Para quem precisa, né?
Quem não precisa,
não vai precisar
contratar nada, né?
Mas 100 eu acho
que é muito pouco.
100, assim,
muito pouco mesmo, assim,
para poder valer a pena
utilizar, né?
É uma pena, né?
Nossa, na minha cabeça
eu tinha que acesse
os 10K ainda.
E eu uso ele há muito tempo,
esse cara aqui,
há muito tempo.
Escanagem, né?
Ele não tem essa...
E aí não tem
nenhum outro, né?
Para substituir.
daqui, sim,
que eu tenha testado,
quando eu fiz a minha pesquisa
e compensou,
ele foi o único.
Todos esses são...
Sim, funciona, né?
Mas esse PSTEC
foi o único
que acertou-se mesmo, sabe?
No meu caso aqui,
Rosy,
que é uma rede complicada
mora no interior.
Então ele acertou o meu,
que para mim já é...
Ele acertou o meu,
acerta qualquer um.
É.
A minha nem tem papo.
Se você abrir aí,
ele aparece o quê?
Quando você abre a home,
ele mostra?
No...
PSTEC?
Aqui, ó.
Abri a home dele, ó.
IPSTEC.com.
Vê se ele vai mostrar aqui
o site certinho, aí, ó.
Quem mais quiser colocar aí.
Deixa eu ver.
Ah, não sei onde ver.
Aqui, ó.
Se acessa o IPSTEC.com,
tem esse quadradinho
na minha tela.
Está vendo na minha tela aí?
O meu aqui, Luiz,
ele mostrou
que eu estou em São Paulo, né?
Para mim também.
Ele está mostrando
que eu estou em São Paulo.
Está errado ele.
Não pegou?
É, eu estou em Santo André,
na verdade, né?
Que é a região metropolitana
de São Paulo, né?
Ele não foi específico.
Mas vocês usam...
A conexão de vocês
é no endereço de vocês?
No meu caso, é.
No meu caso, é.
Aqui hoje eu estou...
Tem a esquerda também,
mas o meu apareceu
Ourinhos.
Eu estou usando...
Eu estou na região de Ourinhos.
É outra cidade.
É, porque ele pega
por quem que é o dono do IP.
Entendeu?
Então, vamos supor assim,
a empresa que é dona do IP.
Aqui na minha cidade,
acontece assim,
eu uso um provedor
que é local aqui,
só que o endereço deles
é na cidade vizinha.
Então, eles são de pinda,
mas eles não estão em pinda.
Onde está o servidor?
Entendeu?
Aí eu uso o vivo aqui.
A minha aqui.
Aí ele pega assim,
às vezes ele pega pinda,
às vezes ele pega tabaté.
Por causa dessa questão minha, sabe?
Mas assim,
é bem próximo, né?
Acho que não sei também
se ele pega por latitude
onde estou também aqui, né?
Mas assim,
o que mais acertou até hoje
foi esse cara aqui.
Esse do IP stack aqui, sabe?
Até do que eu usei.
E até porque no mount aqui, né?
Deixa eu abrir de novo
para vocês verem aqui.
Pode ver que tem um...
Está com 100, né?
Porque tem um monte de gente
que ele não pega, né?
Tô sacanagem isso aqui, hein?
De ele não pegar isso aqui, ó.
Tem alguns, tem bastante aqui.
Tem esses buracos aqui.
Já é gente que ele foi tentar
fazer a requisição lá
e já estava
ultrapassado já.
É, eu entendo, né?
Sacanagem.
Ah, mas poucos tem, né?
Eu acho que estava
os 50 reais por mês.
Caramba, cara.
E faz tempo
que ele mudou para 100, viu?
Porque já tem uns dois anos
que eu testei ele
e eu parei de usar ele
justamente por causa disso.
É, no começo do ano,
custódio,
eu fiz uma consultoria
e a gente usou
pelo N2N, sabe?
E tinha lá
10 mil de requisições.
É, só se eles voltarem
e depois tirarem de novo.
Porque eu lembro
quando você falou isso.
Mas ruim, né, cara?
Isso aqui, né?
Porque eu acho muito pouco, assim.
É pouco aqui,
eu não sei, assim.
Eu não pagaria 10 dólares
para poder já localizar
as pessoas, né?
Porque eu gosto de ver,
eu não uso para nada,
mas eu gosto de olhar ali
e ver, sabe,
onde está a cidade das pessoas, né?
Mas, sei lá,
talvez para quem
precisa da informação, né?
Compensa, né?
Imagina,
para pagar
50 mil requisições por mês.
Ó, Luiz,
aqui eu estou usando
o MaxMind.
Eu configurei ele.
Eu parei de usar
exatamente esse IP stack
por causa da limitação de 100,
que eu cheguei a usar
quando era 10 mil.
E aí a gente,
o nosso tráfego
começou também a aumentar
mais que 10 mil ali
mensais.
E eu falei, poxa,
aí eu busquei esse outro
e até eu fiz um teste.
É esse aqui?
O Light 2?
Já o Light 2 Siri.
Isso, esse mesmo.
Isso aqui, né?
Esse mesmo.
Você gera um pouco também
para ele, né?
Isso, depois eu...
Mas aí você vai entender
mais que eu,
mas...
Aqui eu acabei de fazer
um teste pelo site,
eu coloquei o endereço IP,
eu uso vivo também,
fibra,
ele deu Arasatuba certinho
que é interior de São Paulo
onde eu estou, né?
Já o outro,
o IP stack,
ele deu...
Itacoaco...
Ixi, vai treinar
a minha dicção aqui.
Itacoaco...
Itacoaco, Setúba.
Tá mais perto.
Pi da manhã gaba,
você já vai saber falar.
Tá mais perto de mim
aqui do que perto de você aí.
Então, cara...
Mas o meu,
mas o meu,
eu sei que ele faz isso,
ele faz pelo local
de onde está o IP.
Entendeu?
Por exemplo, assim,
ó, quem usa
conexão de celular
também é um problema,
né?
Porque daí vai ficar
mudando toda hora, né?
Tem que não estar à toa,
entendeu?
Mas o Geolite aqui,
pessoal,
que o Vinícius falou
que ele usa,
quem for usar o MaxMind
tem que gerar uma senha
também para ele, né?
O Vinícius,
ele não é mais aberto, né?
Você vai pôr aqui
uma senhazinha para ele, né?
Exatamente.
Eu também estou usando
ele faz tempo já.
É que vai dar erro
que não tem aqui,
não tem o...
o...
o tokenzinho aqui.
E é gratuito também, né?
Ele é de grátis.
É.
Aí, assim,
ele tem esse delay
de uma semana aí
de uso, né?
Mas já que o IPI stack
está com graça,
vamos para o MaxMind
de novo, então.
Vou ter que mudar
o meu discurso.
Exatamente.
Porque nove dólares
é melhor você esperar
uma semana, né?
Vocês me ajudam aí, gente.
assim, eu acho caro
dez, nove dólares
para poder localizar, assim.
Eu acho que é muito.
Ou então
que fosse sob demanda, né?
Faz um preço sob demanda.
Usou mil,
cobra mil meu, né?
Sei lá, um dólar e pouco.
Mas, assim,
eu achei muito, assim,
não...
Eu prefiro pegar
esses dez aí
e jogar no centro de grito
lá para entregar meus e-mails.
Não é verdade?
Tá.
Muito bem.
É um upgrade na máquina
que você faz, Rosa?
Desses nove dólares
que você faz mais um upgradezinho
na sua máquina, né?
Eu ia falar,
uma PPS é um pouquinho maior.
Hoje, a cabeça nossa
é assim, né?
Muita gente que usa
ou vem usar o N20
porque fala assim,
Luiz, eu vou montar
as minhas coisas no Zapier
e eu fico escolhendo
muito bem
o que eu coloco lá
porque cada caixinha
é cobrada, né?
Um crédito, né?
Aí, quando o cara
vem para o N20
ele vai colocando,
vai colocando,
vai colocando,
vai colocando e fala,
cara, rodou aquilo ali
e em lugar nenhum
diminuir o crédito,
nossa, a cabeça do cara
fica assim, né?
E assim,
e a grande maioria
eu tenho que começar
a fazer cupom das coisas
porque a grande maioria
fala assim,
cara, troca para o SendGrid.
Esse dinheiro
que você gastava no Zapier
agora você não gasta
bem menos no N20.
Vai usar o SendGrid
ou então vai usar
um Spark Post,
um Elastic E-mail, né?
Porque assim,
o Amazon Cs
ele é o mais barato
de todos,
mas o único probleminha
dele é que ele não tem
um painel, né?
Para você poder acompanhar
como é que está rodando
as coisas nele, né?
Então assim,
para quem não é muito técnico
acaba que é um problema.
Então você fala assim,
beleza,
apesar de a gente fazer
muita propaganda
no Amazon Cs,
ele tem a falta do painel.
Se você quer ver o painel,
vai para o Elastic E-mail,
para o SendGrid,
para o Spark Post,
vai ter um painel lá
de bounce,
quem é bounce,
quem falhou,
você pode baixar a lista.
Então assim,
eu estou convertendo a galera.
Fala assim,
sai daqui
e joga o dinheiro
do seu para lá.
Vou fazer isso
com o MaxMind também,
vou remover o meu artigo
do blog,
do IPStack com a gente.
Tem um novo artigo aqui
que fala do MaxMind.
Aí pessoal,
aqui nessa parte ainda,
tem uma,
o Maltic ele mantém
uma lista aqui,
que são bots,
que por ventura,
eles acessarem
o tracking do seu site,
o Maltic bloqueia ele.
De novo,
isso também poderia ser feito
no Cloudflare.
Só que nesse caso aqui,
como a lista é muito grande,
convém mais o Maltic
deixar aqui.
Então, por exemplo,
aqui por exemplo,
o Baidu,
o Baidu está acessando
o seu Maltic.
Talvez ele esteja acessando
o seu site para indexar,
e nessa dele acessar
o seu site para indexar,
ele também está carregando
o seu tracking.
E aí o Maltic vem aqui
e fala,
Baidu, sinto muito,
mas o Luiz colocou aqui
que não quer que você,
não quer saber
de realização sua aqui não.
Então,
essa lista aqui pessoal,
eu nunca vi também um caso
de uma pessoa vir aqui
e lançar um manualmente aqui.
Mas toda vez que tem
um update no Maltic,
alguma coisinha a mais,
eles põem essa listinha aqui.
Então é legal saber
que é uma listinha
que eles mantém, tá?
Essa listinha de bots
que eles,
que geralmente o pessoal
reclama que está gerando
tráfego no Maltic.
E aqui,
eu posso colocar
alguns IPs.
Só que nesse caso
do IP,
de novo,
é assim,
se eu não quero
que o IP acesse
o meu site,
eu bloqueio
o Cloudflare.
Se eu não quero,
se eu quero que ele
acesse o meu site,
mas eu não quero
registrar aquele IP,
eu venho aqui no Maltic
e coloco o IP aqui.
Então,
algum IP específico
aí de alguma rede,
alguma coisa desse tipo
assim,
você não quer registrar,
né?
Uma única vez
que eu usei
essa caixinha aqui,
pessoal,
uma única vez
que eu usei,
tem uns três anos,
foi ano da pandemia.
Uma consultoria
que eu fiz com um banco,
que o cara falou assim,
Luiz,
aquele banco ali,
eu não quero
monitorar nada dele.
Então,
como o banco usava
o IP fixo
para fazer a navegação,
foi fácil,
veio aqui e monitorou.
Foi a única vez
que eu vi aquilo,
isso aqui desse jeito.
Então,
as pessoas acessavam
o normal site,
mas ele não queria
que registrasse
o que as pessoas
naquela rede lá
fizessem.
Foi só essa vez.
Mas o Maltic
também tem essa opção,
tá gente?
De vocês virem ali
e mudar,
tá bom?
Avançando aqui,
na confusão do tema,
a gente viu lá
que o Maltic
tem tema.
O que você pode fazer aqui
é configurar o tema padrão
para quando você for
criar um e-mail,
uma landing page,
ele mais para o tema padrão.
O padrão do Maltic
é o tema blank,
que é aquele tema
que não tem nada,
ele é totalmente branco.
E aqui você pode,
por questão de segurança,
isso aqui já vem padrão também,
especificar quais arquivos
que os temas podem ter.
Então,
vamos supor que o Vinicius,
que é muito esperto,
colocou um arquivinho
.sh
no tema,
um arquivinho shell.
Por que ele quis fazer isso,
eu não sei,
mas ele foi lá e colocou,
um arquivinho .sh.
Se não tiver aqui
a extensão sh,
o Maltic não deixa subir o tema.
Ele vai falar assim,
opa,
o Luiz só quer saber
de imagens,
HTML,
JavaScript,
CSS,
não tem nada de SH aqui não.
Então,
o Maltic vai bloquear,
é uma questão de segurança dele.
Então,
por padrão,
já vem,
99% dos casos
vão ter esses arquivos
aqui no seu tema,
que se você quiser
colocar um vídeo,
olha Luiz,
eu quero pôr um vídeo
no meu tema,
tem que vir aqui,
pô,
MP4,
MOV,
sei lá que tipo de vídeo que é,
senão ele não deixa subir também,
tá bom?
Só pra saber disso aqui.
E aí pessoal,
tem uma opção aqui,
que ela é muito importante
também em relação
à API do Maltic.
Lembrando que o Maltic
tem dois tipos
de conexão por API.
A API básica,
que ele chama aqui,
é o Basic Alt,
que ele vai usar
um usuário e senha
de um usuário do Maltic
pra se conectar.
Então,
eu vou lá no N2N,
eu vou no Maltic,
crio um usuário N2N,
dou uma senha pra ele
e uso isso
pra fazer o login.
Esse método,
ele,
em alguns provedores,
não usam mais
esse tipo de login,
eles vão usar o Oalt.
Só que o Oalt
tem uma questão,
os tokens,
eles expiram,
eles têm um tempo de vida.
Então assim,
a coisa mais comum,
mais comum
que eu vejo
de gente reclamando
de API do Maltic
é o seguinte,
Luiz,
eu configurei API
e funcionou.
Duas semanas.
depois ela parou.
Assim,
esse aí é o discurso
padrão
de API do Maltic.
E por que
que acontece isso?
Porque por padrão,
a API do Maltic,
ela vem aqui,
e ela expira depois de 14 dias
por padrão.
Então assim,
qual que é o truco que a gente faz?
Eu venho aqui,
eu ponho um monte de nove,
eu ponho um, dois,
eu ponho sete noves aqui
e eu ponho sete noves embaixo.
Então eu não estou nem mais vivo
o dia que essa API aqui estourar,
ela expirar.
Então assim,
se você for nos grupos por aí,
você vai sempre ver alguém reclamando,
gente,
configurei aqui o meu Maltic na API,
do nada ele parou de funcionar.
É isso aqui.
Eu falo,
amigo,
por um acaso,
durou duas semanas?
Durou,
porque estava quase 14 dias lá.
Então você criou hoje,
na quarta-feira,
na próxima quarta-feira,
daqui a duas quarta-feiras,
ele para de funcionar.
Agora se você for nove, nove, nove, nove, nove,
vai dar um tempão de dias aqui
até que essa API expire.
Então essa é a recomendação, tá gente?
Sempre que você for usar o Alt,
vem aqui nesse tempo de acesso aqui,
e coloca um valor grande aqui.
E aí você vai ter que gerar uma nova chave
para poder se aplicar aqui essa data nela, tá bom?
Ela não vai valer para chaves que já estão existentes, tá?
Mas assim, isso aqui é batalha.
Chegou a gente aqui,
Luiz, a API não está funcionando.
Olha aqui.
Se aqui tiver não,
a API não funciona.
Então se você marcar aqui,
a API está habilitada?
Não.
Então não a conecta nem por Basic Out,
nem por Out.
Tem que marcar aqui sim.
E aí você vai vir aqui
e vai falar assim,
você quer usar o Basic Out?
Não.
Eu só quero usar o Out.
E aí você prende aqui embaixo isso aqui.
Pegaram, pessoal, essa parte aqui?
De que a API vai expirar.
É só você vir aqui e aumentar o tempo, né?
Aumenta por mais do que os 14 dias aí,
que realmente é muito pouco, né?
Senão de 12 semanas,
você vai ter que ir lá no Out,
gerar um novo token,
de novo atualizar a sua integração,
pausar um novo token,
e aí vira um inferno da sua vida.
Ô Luiz.
Oi.
Esse HTTP básico aí é o mesmo Out?
Não, ele é o Basic Out.
É o Basic Out.
Ele, você usa o seu usuário sem do Maltic mesmo
para poder acessar a API do Maltic.
Quando você usa o Out,
você vai vir aqui na casa ali
que a gente mostrou na outra aula, né?
Na credenciais de API aqui, né?
A gente vai fazer isso no N2N, né?
A gente vai conectar no Maltic pelo Out.
Então, para poder ativar a API,
geralmente,
geralmente o pessoal vem aqui
e tira, né?
O Basic Out,
que marca esse de baixo como não,
e põe aqui.
Então, assim,
eu estou...
O Out,
ela é padrão.
Não tem como desabilitar ela, né?
A não ser que eu desabilite aqui em cima, né?
Mas eu posso desabilitar o Basic Out.
Tem muita gente que chama...
Considera que o Basic Out já é inseguro.
Porque eu estou usando o mesmo usuário sem
que eu uso para acessar o painel do Maltic.
Né?
Então, assim,
se...
Vamos supor,
se por algum motivo vazar isso daí,
vai vazar um usuário sem
que a pessoa pode vir acessar o seu Maltic com ele.
Logar no Maltic com ele.
Quando você usa o Out,
não acontece isso, né?
Você está usando um token
que você pode vir aqui
e expirar esse token para o que você quiser.
Apagar o token e a pessoa aperte.
Então, por mais que vaze,
você vem ali e remove
e não tem mais o que fazer.
A pessoa não consegue mais acessar.
Né?
Então, assim, é...
Mas, é...
Na maioria dos casos, né?
Que eu vejo assim, né?
É tudo ligado aqui
e esse número aqui é muito grande.
Você vai resolver os seus problemas aí
de conexão com o API.
Mas o ideal é que esse básico aí
fique desabilitado, então?
É, se você não vai usar ele,
você tira ele.
Né?
Você não vai usar ele.
Ah, Luiz, eu só vou usar o Out.
Então, você pode vir aqui
e desabilitar o básico.
Entendeu?
Agora, se você não quiser usar o Out
e quiser usar o básico,
aí tem que vir aqui
e marcar ele.
Mas qual que...
O mais recomendado,
o mais seguro
pelo que você está falando,
então, seria o Out.
O mais seguro é o Out.
Lembrando que tem que...
Lembrando que tem que...
Se você usar o básico,
nunca expira, né?
O seu login.
Entendeu?
Mas se você usar o Out,
tem que marcar isso aqui
aqui embaixo.
Se você não marcar isso aqui
aqui embaixo,
esse monte de 9 aqui,
pô lá, 600, pô um mil,
pô alguma coisa desse tipo assim,
ele vai expirar rapidinho
essa conexão sua,
entendeu?
É só esse truque mesmo.
Mas assim,
eu recomendaria que você usasse o Out
e aumentasse aqui
e desabilitasse
por questão de segurança.
Entendeu?
Desabilita aqui...
O meu não é assim.
O meu eu uso mais o Basic Out.
Eu já vivo no limite.
Mas assim,
mas realmente,
se você for seguir uma boa prática,
é você desabilitar o Basic Out
e só usar o Out.
Não tem necessidade
de habilitar os dois no caso, né?
Não.
Aí não precisa.
Beleza.
Não precisa.
Aí aqui,
na parte de ativos,
as conforções de ativos,
não é uma coisa.
Ativos são uns...
A gente vai ver mais pra frente
o ativo, né?
Eu coloquei no Telegram lá
um ativo
pra vocês poderem acessar a sala.
Então, assim que vocês
clicam naquele link,
ele passa no mouse
que registra que vocês clicaram
e manda vocês pro Zoom.
Então, eu tenho um controle aqui
de quem acessou as aulas
pra depois eu poder mandar e-mail.
Então,
ah, eu tenho aqui,
é...
X pessoas no grupo
e eu sei que teve 20
que acessaram,
então o restante das pessoas
eu consigo mandar um e-mail
pra elas depois, né?
E aqui no ativo,
a mesma coisa, né?
No meu caso,
aqui nos ativos,
eu sempre uso um ativo
que eles chamam de remoto.
Ou seja,
eu vou encaminhar a pessoa
pra uma outra URL.
Quando você quer enviar
um arquivo pro Maltic,
você pode vir aqui também,
ó,
e permitir que só determinados
tipos de arquivo
sejam enviados
também por questão
de segurança.
O Maltic já põe
uma listona grande
aqui, né,
de arquivos
que geralmente
não tem problema,
mas como eu falei pra vocês,
um arquivinho SH,
que é um arquivinho
que pode ser
um aplicativozinho
pra manipular o Linux.
Não tá aqui.
Se eu for tentar subir
um arquivo SH
pro Maltic,
ele rejeita.
Ele vai falar,
opa,
esse arquivo não tá listado
nos tipos de arquivos
permitidos.
Então é,
é,
isso aqui, gente,
assim,
nunca mexi também
nisso daqui.
Mas vai que vocês
precisam,
eu acho que eu mexi
uma vez, sim.
O cara precisava mandar
arquivo do AutoCAD.
Nem lembra que extensão
que é.
Qual que é a extensão
do AutoCAD mesmo?
Deve ser CAD,
sei lá,
uma coisa do tipo assim.
Ele queria dar um template
pros alunos desses,
sabe?
e não tinha aqui.
Aí ele veio aqui
e colocou a extensão
do AutoCAD dele lá.
Mas é,
senão não deixava
subir o arquivo,
sabe?
Mas assim,
é aquela também, né?
Eu particularmente
prefiro oferecer
um arquivo zip, né?
Eu ocupo espaço,
eu ocupo menos espaço
no meu servidor,
né?
E eu dou um,
acho que é mais fácil,
né?
Do que dar um arquivo,
imagina dar um vídeo
pra baixar.
Dez pessoas baixando
um vídeo do seu Maltic,
aí você tá lascado.
É melhor,
ou põe remoto
ou compacta, né?
Então ele permite, né?
O tamanho máximo
que você permite
que um arquivo tenha,
né?
Que nem a Rose falou, né?
Que ela tem um rapaz
que você tá ajudando ela
a mexer no Maltic dela.
Vamos supor que a Rose
quer subir um vídeo
pro Maltic.
E aí o vídeo
tem dez mega,
não vai subir.
Tem aqui a extensão
pro vídeo, né?
O MPG,
MPG,
é permitido
que suba
pela extensão do vídeo,
mas não é permitido
porque o vídeo dela
tem dez megas,
aqui permite no máximo seis.
Então também é um bloqueiozinho
que você faz aqui
pra impedir
que suba arquivos
muito grande no Maltic.
Beleza, pessoal?
Isso aqui é importante.
O ideal,
eu sei que o Tiago
vai perguntar
qual que é o ideal.
Não, não,
eu ia perguntar o seguinte,
dentro do ativo
tem um link, né?
Isso.
Esse link
ele fica fixo
pelo motor da vida
ou você precisa
mudar ele
de tempo em tempo
se for necessário?
Aí, Tiago,
assim,
você pode modificar
ele se você quiser.
Aí cai naquela,
assim, por exemplo,
assim,
eu gosto de deixar
o link fixo
pra que eu possa
modificar ele
ao longo do tempo.
Eu não modifico o link,
eu modifico
pra onde eu mando
a pessoa.
Entendeu ou não?
Não, não entendi, Luiz.
Porque a ideia
do ativo...
Eu entendi, mas não entendi.
Vou dar um exemplo
pra vocês.
Ontem eu não coloquei
um ativo no Telegram
pra assistir a aula.
Sim.
Foi pra sala do Zoom
de ontem.
Hoje de manhã
eu abri o mesmo ativo
e eu mudei
o link do Zoom.
Vocês clicaram
no mesmo link,
mas ele encaminhou
você pra outro lugar,
pra outra sala do Zoom.
Ah, sim.
O...
Você entendeu ou não?
O link que você muda,
então,
não é o link do ativo,
é o link
original
pra onde a pessoa
vai acessar.
Isso.
Esse que é o legal
do ativo.
Entendeu ou não?
Então, imagina assim,
vamos supor assim,
vai chegar um dia
que vai acabar
a aula ao vivo,
por exemplo.
Mas eu vou deixar
no grupo lá
aquele ativo
que tá ali,
que vocês estão usando
pra poder acessar
a aula das duas
e das três.
O dia que eu não tiver
mais aula ao vivo,
eu posso modificar
esses dois ativos aí
pra ele encaminhar você
lá pra gravação
do curso.
Entendeu ou não?
Então,
a pessoa do futuro
que acessar o grupo,
ela vai ver lá,
hoje vocês clicam
naquele link
e ele manda vocês
pro Zoom.
A pessoa do futuro
vai clicar
e vai cair
no meu site
lá pra gravação.
Então, assim,
o legal do ativo
é isso,
é um link eterno,
vamos dizer pra quem clica,
mas eu aqui posso
modificar o comportamento
dele,
pra onde que ele
encaminha a pessoa.
Aí, pessoal,
aqui na campanha
tem um item
importante também
que é o seguinte,
o Mount,
que ele tem
um mecanismo dele
que quando ele vai
executar uma ação,
imagina que o Vinicius
montou uma campanha
que vai mudar
o cara de estágio,
por exemplo.
Então, vai pegar o Luiz
do estágio lead
e vai avançar
um estágio com o Luiz.
Não tem ele lá,
por exemplo,
cliente.
Sai do lead
e vai pra cliente.
Por algum motivo,
por qualquer motivo,
tava naquela hora
que rodou,
tava rodando um backup
no banco,
por exemplo.
Travou.
Não foi possível
o Mount
executar aquela tarefa.
Ou,
vamos supor
que o Vinicius
vai mandar um e-mail
pra Rose.
Naquela hora
que ele mandou
o e-mail pra Rose,
acabou o crédito
dele lá
no centro de grid.
Então,
você estourou
o seu plano,
não é mais possível
você mandar e-mail.
Nessa hora aí,
o Mount
gerou um erro.
Ele vai falar assim,
opa,
tentei executar
uma ação de campanha
e não foi possível.
Acontece muito
com integração,
acontece muito
com isso daí.
Aí,
o que acontece?
Você pode vir aqui
nas configurações
da campanha
e colocar
espere um tempo
antes de repetir
uma ação que falhou.
Então,
agora,
4h10,
o Vinicius
tentou mandar
o e-mail
pra Rose
e não deu.
Quando for 5h10,
eu pus uma hora ali,
o Mount
de novo
vai tentar mandar
e-mail pra Rose.
Não deu
porque ele não tem crédito ainda.
Aí,
o Vinicius foi lá
e viu,
falou,
putz,
acabou o crédito
do centro de grid.
Ele vai lá
e recarga lá,
recarrega o centro de grid dele.
Aí,
quando for 6h10,
o Mount
vai de novo
tentar e-mail pra Rose.
Aí,
ele consegue.
Aí,
vida que segue.
Então,
assim,
o problema,
pessoal,
é que,
vamos supor
que o Vinicius
não tem o hábito
de ficar olhando
o centro de grid dele.
Não tem o hábito.
E tem 10 mil pessoas
na campanha.
Então,
ou seja,
vai ter 10 mil pessoas
que vão ficar ali
até uma semana,
de hora em hora,
tentando fazer a mesma coisa.
Vai sobrecarregar
o Mount
dele.
Enquanto ele não arrumar
lá o centro de grid,
o Mount
aqui não para também.
Não para
de tentar mandar.
Entendeu?
Então,
assim,
ao mesmo tempo
que esse recurso é legal,
porque pode ser que fale,
mas ele vai tentar
executar aquilo de novo
depois,
depois de um tempo
que você especificar ali,
se vocês não têm o hábito
de olhar esse sininho aqui,
quando falhar uma campanha,
pessoal,
esse sininho aqui,
ele vai escrever aqui.
Não foi possível
enviar o lead
para a integração.
Não foi possível
executar uma ação
de campanha.
Se você logar no Maltic,
olha nesse sininho aqui.
se tiver coisa errada aqui,
você vai ter que ir lá e arrumar,
porque senão ele vai ficar,
ele vai estar no loop.
Então,
toda hora,
ele vai gerar mais erro.
De hora em hora,
vai gerar erro
para executar aquilo ali.
Então,
eu conheço gente
que vem aqui
e marca nunca,
ou seja,
tentou mandar o e-mail,
não deu,
desiste,
para esse lead aqui.
Beleza.
Por mais que depois
o Vinicius venha
e recarregue
o sininho dele,
para aquele cara ali,
o Maltic não rola de novo,
para os próximos,
ele roda.
Entendeu?
Ou tem gente
que vem aqui
e fala,
Luiz,
demora um dia aí,
pelo menos,
três dias,
uma semana.
Então,
vai,
ou tentou mandar hoje.
O e-mail não conseguiu,
o Maltic não vai desistir.
Na semana que vem,
na quarta-feira que vem,
às 14h12,
ele vai tentar de novo
mandar um e-mail
para o Vinicius.
Entendeu?
Mas e se for um e-mail
de broadcast,
por exemplo,
Luiz?
Aqui não,
aqui é só campanha.
Broadcast não entra aqui.
Só campanha.
Só campanha.
Para executar ações de campanha.
Entendeu?
Qualquer tipo de ação de campanha,
mandar e-mail,
mudar estágio,
mandar um webhook,
qualquer coisa que falhar
no Maltic,
na campanha,
ele vai tentar mandar de novo.
Entendeu?
Mas e se for uma campanha,
por exemplo,
que tem um limite,
sei lá,
de...
24 horas,
por exemplo,
e você coloca o prazo
aí de uma semana...
Ele vai respeitar
esse prazo aí
de 24 horas.
Ele não vai tentar
mandar de novo
para esse cara.
Entendeu?
Entendi.
O Maltic faz esse bloqueio.
Por isso que,
geralmente,
é uma hora, né?
Você vai vir
que vai pôr uma hora.
O meu Maltic,
está como nunca.
O meu Maltic,
que eu não...
Deu erro,
eu prefiro que não mande mesmo.
Entendeu?
Assim,
para não correr risco
de ir em hora errada,
ou em...
Entendeu?
Mas, assim,
falhou fazer o quê?
Segue o jogo.
No meu caso aqui.
Entendeu?
Mas você pode pôr
de hora em hora.
Ele vai ficar de hora em hora
tentando,
até o problema
ser corrigido.
Entendeu?
Então, assim...
Então, na verdade,
esse tempo aí,
ele respeita...
Ele está, digamos assim,
abaixo do tempo
da campanha, né?
Abaixo do tempo da campanha.
Abaixo da campanha.
Entendi.
E esses erros aí,
eles só aparecem no sininho
ou ele...
Só no sininho.
No log.
Só no sininho.
No log,
às vezes,
também aparece.
Dependendo do erro que for,
aparece no log também.
Mas no sininho
que também aparece.
Beleza.
Mas qual o problema
que pode dar, Luiz?
Tipo, você põe uma hora.
Qual o problema
que você pode dar
que você coloca nunca?
Ah, assim...
Dele ficar infinitamente
dando problema ali,
entendeu?
Vai sobrecarregar o Malte.
Então, imagina assim.
Imagina o Vinícius
só de férias, por exemplo.
O Vinícius só de férias
e é só o Vinícius
que olha o sininho de gris dele.
Vai ficar um mês fora.
O Vinícius vai para Bahamas,
o Vinícius.
Aí, de hora em hora,
vamos supor,
o Malte tentou mandar
10 mil e-mails.
De hora em hora,
ele vai ficar
nesse um mês inteirinho
tentando mandar
esses 10 mil e-mails.
Esses 10 mil e-mails aí.
Até o Vinícius chegar
