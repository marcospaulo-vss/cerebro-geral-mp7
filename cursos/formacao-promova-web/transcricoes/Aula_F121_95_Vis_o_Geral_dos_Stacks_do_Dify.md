---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F121"
message_id: 123
tamanho_mb: 140.77
atualizado: 2026-10-19
---

# #F121 95. Visão Geral dos Stacks do Dify

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `140.77 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, deixei pra vocês que na aula, os stacks do DeFi, só quero explicar pra vocês aqui como é que eu configurei que é o seguinte
[00:09 - 00:18] O DeFi então precisa de um PostGree e de um Redis, se você seguir aqui o curso, você já tem um Redis e um PostGree na sua máquina, tá bom?
[00:18 - 00:24] E aqui pessoal, eu tenho que fazer uma observação pra vocês, eu até pus como zero aqui, porque isso aqui é opcional
[00:24 - 00:28] E eu quero deixar muito bem explicado pra vocês que é a mesma coisa da Evolution lá
[00:28 - 00:34] Seguinte pessoal, o DeFi, ele é um sisteminha um pouco mais carregado, tá?
[00:34 - 00:40] Ele realmente é um sisteminha um pouco mais carregado, que usa bastante o cache, ele usa bastante o Redis, tá?
[00:41 - 00:45] Já o PostGree, nem tanto, tá? Ele vai usar muito mais o PgVector, né?
[00:45 - 00:47] Mas o PostGree não é tão carregado assim
[00:47 - 00:52] Então, fica a seu critério, tá? E eu vou dar pra vocês a ideia
[00:52 - 00:58] De que por enquanto, vamos fazer essas primeiras versões, vamos colocar pros primeiros clientes
[00:58 - 00:59] Vamos colocar junto
[00:59 - 01:05] Eu dei pra vocês a dica na aula do NHN, que é pra separar só o NHN
[01:05 - 01:08] Vamos separar o NHN, todos os outros vamos usar junto, tá?
[01:09 - 01:10] Agora, a regra é
[01:10 - 01:18] Se for um cliente, Luiz, é um cliente que ele realmente vai ter uma carga grande de trabalho
[01:18 - 01:23] Aí sim, você pode criar um PostGree só pra ele, um Redis só pra ele
[01:23 - 01:26] Isso vale pra qualquer sistema
[01:26 - 01:30] Nossa, Luiz, é um cliente que eu vou ter que montar umas 20 bases de conhecimento pra ele
[01:30 - 01:31] Aí sim
[01:31 - 01:35] Fora isso, pessoal, não precisa
[01:35 - 01:37] Então, vamos começar assim
[01:37 - 01:38] Que é pra gente ter uma base
[01:38 - 01:40] Como a ideia nossa aqui é ter comunidade
[01:40 - 01:42] A gente tá uma comunidade bem ativa
[01:42 - 01:44] Hoje são mais de mil pessoas ativas na comunidade
[01:44 - 01:47] A gente vai com um tempo ajustando
[01:47 - 01:48] É igual o carro
[01:48 - 01:50] Ninguém anda com o carro com o volante parado
[01:50 - 01:51] Você fica ali, ó
[01:51 - 01:51] Né?
[01:52 - 01:53] Então, a ideia é essa
[01:53 - 01:55] Vamos partir de um princípio
[01:55 - 01:56] O princípio que é
[01:56 - 01:57] Vai trabalhar
[01:57 - 01:58] Vai testar
[01:58 - 01:59] Testa
[01:59 - 02:01] Um PostGree só pra todo mundo
[02:01 - 02:02] Um NHN pra todo mundo
[02:02 - 02:03] Seu objetivo é testar
[02:03 - 02:05] Luiz, eu vou pôr em produção
[02:05 - 02:07] Mas é um negócio pequeno
[02:07 - 02:08] O que é um negócio pequeno, pessoal?
[02:09 - 02:09] Não é lá
[02:09 - 02:11] Não vou ter 20 bases de conhecimento
[02:11 - 02:13] Não vou ter 20 fluxos de trabalho
[02:13 - 02:15] Ali no DeFi
[02:15 - 02:16] Sendo assim, pessoal
[02:16 - 02:17] Continua
[02:17 - 02:19] Um PostGree só
[02:19 - 02:20] E um Redis só
[02:20 - 02:22] Luiz, é um sistema muito maior, cara
[02:22 - 02:24] É um especialista aqui
[02:24 - 02:26] Que tem 10 mil alunos
[02:26 - 02:28] É uma situação aqui
[02:28 - 02:30] É uma empresa que vai ter, sei lá
[02:30 - 02:32] 20 mil clientes consultando essa IA aí
[02:32 - 02:33] Aí, pessoal
[02:33 - 02:35] Cada um com o seu
[02:35 - 02:37] É uma regra básica
[02:37 - 02:38] Pra gente partir de um princípio
[02:38 - 02:39] E a gente não complicar muito
[02:39 - 02:41] Tem muito mais coisa
[02:41 - 02:42] Pra trabalhar em cima disso
[02:42 - 02:43] Nossa, tem muito mais coisa
[02:43 - 02:44] Pra trabalhar em cima disso
[02:44 - 02:45] Mas vamos aos poucos
[02:45 - 02:46] Porque senão, pessoal
[02:46 - 02:47] Vira um boné velho
[02:47 - 02:48] Vamos dizer assim
[02:48 - 02:49] Vira uma bagunça
[02:49 - 02:51] Então a dica aqui é essa
[02:51 - 02:52] Vamos, todo mundo
[02:52 - 02:54] A partir do princípio
[02:54 - 02:56] De utilizar o mesmo PostGree
[02:56 - 02:57] E o mesmo Redis
[02:57 - 02:57] Aqui
[02:57 - 02:58] No nosso DeFi
[02:58 - 03:00] Com o tempo
[03:00 - 03:01] Vamos ver o que o tempo
[03:01 - 03:02] Vai dizer pra gente
[03:02 - 03:04] Vamos montar uma reuniãozinha
[03:04 - 03:05] A gente vai atualizando o curso também
[03:05 - 03:07] A gente vai mudando
[03:07 - 03:08] Porque os sistemas, pessoal
[03:08 - 03:10] Os sistemas mudam
[03:10 - 03:12] É importante ter isso em mente
[03:12 - 03:14] Nada que vocês fizerem
[03:14 - 03:15] É fixo
[03:15 - 03:16] A ideia é essa
[03:16 - 03:17] É não ser fixo
[03:17 - 03:17] Tá bom?
[03:18 - 03:19] Outro ponto importante
[03:19 - 03:20] Pessoal aqui
[03:20 - 03:22] É que o Redis
[03:22 - 03:24] Ele vai ser sempre efêmero
[03:24 - 03:25] É que ele é um cache
[03:25 - 03:27] Então esse Redis
[03:27 - 03:27] Ah Luiz
[03:27 - 03:29] Perdi o meu Redis
[03:29 - 03:29] Beleza
[03:29 - 03:31] A hora que subir a aplicação
[03:31 - 03:32] Ele constrói o Redis de novo
[03:32 - 03:33] O PostGree não
[03:33 - 03:35] Se você perder o seu PostGree
[03:35 - 03:36] Você perde os seus dados
[03:36 - 03:37] Você perde lá o seu banco de dados
[03:37 - 03:38] Seus workflows
[03:38 - 03:39] Você perde tudo
[03:39 - 03:40] Tá?
[03:40 - 03:43] Então é uma regra importante
[03:43 - 03:44] Eu pus como zero aqui
[03:44 - 03:46] Só pra ficar opcional
[03:46 - 03:47] Pra vocês mesmo
[03:47 - 03:47] Tá?
[03:48 - 03:48] Aí, pessoal
[03:48 - 03:49] A gente tem aqui
[03:49 - 03:50] O pré-requisito
[03:50 - 03:51] O primeiro pré-requisito
[03:51 - 03:53] Que é o VectorStore
[03:53 - 03:54] Tá?
[03:54 - 03:54] Então aqui
[03:54 - 03:55] Eu coloquei pra vocês
[03:55 - 03:56] O PgVector
[03:56 - 03:58] O EV8
[03:58 - 03:59] E o Quadrante
[03:59 - 04:00] Então nesse stack
[04:00 - 04:01] Do PgVector
[04:01 - 04:03] Vocês vão ter aqui
[04:03 - 04:04] Todas as variáveis dele
[04:04 - 04:04] Tá?
[04:05 - 04:05] Daqui a pouquinho
[04:05 - 04:06] Eu instalo ele
[04:06 - 04:07] A gente vai instalar ele
[04:07 - 04:08] Pra vocês verem
[04:08 - 04:09] Mas é o mesmo stack
[04:09 - 04:10] Do PostGree
[04:10 - 04:11] Mesmo stack
[04:11 - 04:12] Do PostGree
[04:12 - 04:12] Até porque
[04:12 - 04:13] O PgVector
[04:13 - 04:14] Ele é um PostGree
[04:14 - 04:16] Porém
[04:16 - 04:17] Com uma extensão
[04:17 - 04:18] Habilitada
[04:18 - 04:19] Que é a extensão
[04:19 - 04:20] PgVector
[04:20 - 04:20] Tá?
[04:20 - 04:21] Então ele é um banco
[04:21 - 04:22] Normal PostGrees
[04:22 - 04:24] Que tem esse tipo
[04:24 - 04:24] De tabela
[04:24 - 04:25] Que é um tipo
[04:25 - 04:26] De vetor
[04:26 - 04:26] Tá?
[04:27 - 04:28] Aqui tem o stack
[04:28 - 04:29] Do EV8
[04:29 - 04:30] A gente não vai abordar
[04:30 - 04:31] No curso
[04:31 - 04:31] Mas eu vou deixar
[04:31 - 04:32] Pra vocês aqui
[04:32 - 04:32] Tá?
[04:32 - 04:33] O stack
[04:33 - 04:34] Do EV8
[04:34 - 04:35] E também
[04:35 - 04:36] O do Quadrante
[04:36 - 04:37] Aqui, pessoal
[04:37 - 04:38] Em relação
[04:38 - 04:38] Ao Quadrante
[04:38 - 04:39] E ao EV8
[04:39 - 04:40] É importante o seguinte
[04:40 - 04:42] Nas versões
[04:42 - 04:44] O EV8 não
[04:44 - 04:45] Mas o Quadrante sim
[04:45 - 04:47] Ele não tem acesso web
[04:47 - 04:49] Eu não coloquei acesso web nele
[04:49 - 04:50] Por que, pessoal?
[04:50 - 04:50] Porque eles tem
[04:50 - 04:51] Uma autenticação fraca
[04:51 - 04:54] Então nesse caso aqui
[04:54 - 04:55] Se você rodar o EV8
[04:55 - 04:56] Ou se você rodar
[04:56 - 04:57] O Quadrante
[04:57 - 05:00] Ele vai ser acessível
[05:00 - 05:00] Somente
[05:00 - 05:01] Unicamente
[05:01 - 05:03] Pela rede interna
[05:03 - 05:03] Do Docker
[05:03 - 05:05] Então você não vai acessar
[05:05 - 05:07] Ele pela web
[05:07 - 05:09] Existem stacks
[05:09 - 05:10] Da comunidade
[05:10 - 05:11] Outras empresas
[05:11 - 05:12] Que oferecem
[05:12 - 05:13] Ou Quadrante
[05:13 - 05:14] Ou EV8
[05:14 - 05:15] Com uma interface web
[05:15 - 05:17] Mas, de novo
[05:17 - 05:18] É uma coisa a mais
[05:18 - 05:18] Pra gerenciar
[05:18 - 05:20] No caso do Quadrante
[05:20 - 05:21] É uma autenticação a mais
[05:21 - 05:22] Que você tem que fazer
[05:22 - 05:24] Sendo que não é necessário
[05:24 - 05:24] Por quê?
[05:24 - 05:25] Porque o próprio
[05:25 - 05:26] DeFi
[05:26 - 05:28] Gerencia ele pra mim
[05:28 - 05:29] Então eu não
[05:29 - 05:30] Eu não coloquei
[05:30 - 05:31] Eu não coloquei
[05:31 - 05:31] Nesse stack
[05:31 - 05:32] Porque realmente não precisa
[05:32 - 05:33] É um risco
[05:33 - 05:34] Que não vale a pena
[05:34 - 05:35] Vocês correrem
[05:35 - 05:36] Pelo DeFi
[05:36 - 05:38] Gerenciar
[05:38 - 05:38] Tá bom?
[05:39 - 05:40] Agora o PgVector
[05:40 - 05:42] Não tem interface web mesmo
[05:42 - 05:42] Pra ele
[05:42 - 05:43] Ele é um banco de dados
[05:43 - 05:44] Ele não é um sistema
[05:44 - 05:44] Tá?
[05:45 - 05:46] Então aqui, pessoal
[05:46 - 05:46] A gente vai usar
[05:46 - 05:48] O PgVector
[05:48 - 05:49] Pra fazer isso daqui
[05:49 - 05:50] E aqui, pessoal
[05:50 - 05:50] No DeFi
[05:50 - 05:51] Nós temos
[05:51 - 05:53] Quatro serviços
[05:53 - 05:53] Tá?
[05:54 - 05:54] Esse sandbox
[05:54 - 05:55] Pessoal
[05:55 - 05:56] Ele é bem
[05:56 - 05:56] Opcional
[05:56 - 05:57] Tá bom?
[05:58 - 05:58] Daqui a pouquinho
[05:58 - 05:59] A gente vai falar um pouco mais
[05:59 - 06:00] Sobre ele também
[06:00 - 06:01] Quando a gente for instalar ele
[06:01 - 06:03] Mas basicamente a aplicação
[06:03 - 06:05] São esses três stacks aqui
[06:05 - 06:07] Então aqui nessa pastinha
[06:07 - 06:08] Que vocês vão poder fazer o download
[06:08 - 06:09] Tá tudinho
[06:09 - 06:10] Tudinho comentado
[06:10 - 06:11] Daquele jeitinho
[06:11 - 06:12] Que eu sei que vocês gostam
[06:12 - 06:14] De pegar ali o stack
[06:14 - 06:15] Pra poder comentar
[06:15 - 06:16] Pra ficar mais fácil pra vocês
[06:16 - 06:17] E ao longo dos vídeos aqui
[06:17 - 06:19] Eu vou explicando pra vocês
[06:19 - 06:20] Esse daí
[06:20 - 06:21] Só lembrando, tá gente?
[06:22 - 06:23] Postgre e Red
[06:23 - 06:23] Está aqui
[06:23 - 06:25] Mas você não precisa dele
[06:25 - 06:25] Tá?
[06:26 - 06:27] E vocês vão ter que escolher
[06:27 - 06:27] Um desses três aqui
[06:27 - 06:28] Tá?
[06:28 - 06:29] Eu vou escolher esse daqui
[06:29 - 06:30] Mas você é livre
[06:30 - 06:32] Pra rodar o seu EV8
[06:32 - 06:33] Você é livre pra rodar
[06:33 - 06:34] O seu Quadrant
[06:34 - 06:34] Tá?
[06:34 - 06:36] Então fica à vontade aí
[06:36 - 06:37] E o sandbox
[06:37 - 06:38] Também ele é bem opcional
[06:38 - 06:40] A gente vai colocar ele aqui
[06:40 - 06:41] Mas ele não é obrigatório
[06:41 - 06:41] De rodar
[06:41 - 06:42] Depende muito
[06:42 - 06:44] Como é que você vai rodar
[06:44 - 06:45] O seu DeFi
[06:45 - 06:45] Tá?
[06:45 - 06:46] Então aqui tem tudinho
[06:46 - 06:47] Nove stacks
[06:47 - 06:49] Pra você poder rodar
[06:49 - 06:50] O seu DeFi

---

## 📄 Transcrição Integral Contínua

Pessoal, deixei pra vocês que na aula, os stacks do DeFi, só quero explicar pra vocês aqui como é que eu configurei que é o seguinte
O DeFi então precisa de um PostGree e de um Redis, se você seguir aqui o curso, você já tem um Redis e um PostGree na sua máquina, tá bom?
E aqui pessoal, eu tenho que fazer uma observação pra vocês, eu até pus como zero aqui, porque isso aqui é opcional
E eu quero deixar muito bem explicado pra vocês que é a mesma coisa da Evolution lá
Seguinte pessoal, o DeFi, ele é um sisteminha um pouco mais carregado, tá?
Ele realmente é um sisteminha um pouco mais carregado, que usa bastante o cache, ele usa bastante o Redis, tá?
Já o PostGree, nem tanto, tá? Ele vai usar muito mais o PgVector, né?
Mas o PostGree não é tão carregado assim
Então, fica a seu critério, tá? E eu vou dar pra vocês a ideia
De que por enquanto, vamos fazer essas primeiras versões, vamos colocar pros primeiros clientes
Vamos colocar junto
Eu dei pra vocês a dica na aula do NHN, que é pra separar só o NHN
Vamos separar o NHN, todos os outros vamos usar junto, tá?
Agora, a regra é
Se for um cliente, Luiz, é um cliente que ele realmente vai ter uma carga grande de trabalho
Aí sim, você pode criar um PostGree só pra ele, um Redis só pra ele
Isso vale pra qualquer sistema
Nossa, Luiz, é um cliente que eu vou ter que montar umas 20 bases de conhecimento pra ele
Aí sim
Fora isso, pessoal, não precisa
Então, vamos começar assim
Que é pra gente ter uma base
Como a ideia nossa aqui é ter comunidade
A gente tá uma comunidade bem ativa
Hoje são mais de mil pessoas ativas na comunidade
A gente vai com um tempo ajustando
É igual o carro
Ninguém anda com o carro com o volante parado
Você fica ali, ó
Né?
Então, a ideia é essa
Vamos partir de um princípio
O princípio que é
Vai trabalhar
Vai testar
Testa
Um PostGree só pra todo mundo
Um NHN pra todo mundo
Seu objetivo é testar
Luiz, eu vou pôr em produção
Mas é um negócio pequeno
O que é um negócio pequeno, pessoal?
Não é lá
Não vou ter 20 bases de conhecimento
Não vou ter 20 fluxos de trabalho
Ali no DeFi
Sendo assim, pessoal
Continua
Um PostGree só
E um Redis só
Luiz, é um sistema muito maior, cara
É um especialista aqui
Que tem 10 mil alunos
É uma situação aqui
É uma empresa que vai ter, sei lá
20 mil clientes consultando essa IA aí
Aí, pessoal
Cada um com o seu
É uma regra básica
Pra gente partir de um princípio
E a gente não complicar muito
Tem muito mais coisa
Pra trabalhar em cima disso
Nossa, tem muito mais coisa
Pra trabalhar em cima disso
Mas vamos aos poucos
Porque senão, pessoal
Vira um boné velho
Vamos dizer assim
Vira uma bagunça
Então a dica aqui é essa
Vamos, todo mundo
A partir do princípio
De utilizar o mesmo PostGree
E o mesmo Redis
Aqui
No nosso DeFi
Com o tempo
Vamos ver o que o tempo
Vai dizer pra gente
Vamos montar uma reuniãozinha
A gente vai atualizando o curso também
A gente vai mudando
Porque os sistemas, pessoal
Os sistemas mudam
É importante ter isso em mente
Nada que vocês fizerem
É fixo
A ideia é essa
É não ser fixo
Tá bom?
Outro ponto importante
Pessoal aqui
É que o Redis
Ele vai ser sempre efêmero
É que ele é um cache
Então esse Redis
Ah Luiz
Perdi o meu Redis
Beleza
A hora que subir a aplicação
Ele constrói o Redis de novo
O PostGree não
Se você perder o seu PostGree
Você perde os seus dados
Você perde lá o seu banco de dados
Seus workflows
Você perde tudo
Tá?
Então é uma regra importante
Eu pus como zero aqui
Só pra ficar opcional
Pra vocês mesmo
Tá?
Aí, pessoal
A gente tem aqui
O pré-requisito
O primeiro pré-requisito
Que é o VectorStore
Tá?
Então aqui
Eu coloquei pra vocês
O PgVector
O EV8
E o Quadrante
Então nesse stack
Do PgVector
Vocês vão ter aqui
Todas as variáveis dele
Tá?
Daqui a pouquinho
Eu instalo ele
A gente vai instalar ele
Pra vocês verem
Mas é o mesmo stack
Do PostGree
Mesmo stack
Do PostGree
Até porque
O PgVector
Ele é um PostGree
Porém
Com uma extensão
Habilitada
Que é a extensão
PgVector
Tá?
Então ele é um banco
Normal PostGrees
Que tem esse tipo
De tabela
Que é um tipo
De vetor
Tá?
Aqui tem o stack
Do EV8
A gente não vai abordar
No curso
Mas eu vou deixar
Pra vocês aqui
Tá?
O stack
Do EV8
E também
O do Quadrante
Aqui, pessoal
Em relação
Ao Quadrante
E ao EV8
É importante o seguinte
Nas versões
O EV8 não
Mas o Quadrante sim
Ele não tem acesso web
Eu não coloquei acesso web nele
Por que, pessoal?
Porque eles tem
Uma autenticação fraca
Então nesse caso aqui
Se você rodar o EV8
Ou se você rodar
O Quadrante
Ele vai ser acessível
Somente
Unicamente
Pela rede interna
Do Docker
Então você não vai acessar
Ele pela web
Existem stacks
Da comunidade
Outras empresas
Que oferecem
Ou Quadrante
Ou EV8
Com uma interface web
Mas, de novo
É uma coisa a mais
Pra gerenciar
No caso do Quadrante
É uma autenticação a mais
Que você tem que fazer
Sendo que não é necessário
Por quê?
Porque o próprio
DeFi
Gerencia ele pra mim
Então eu não
Eu não coloquei
Eu não coloquei
Nesse stack
Porque realmente não precisa
É um risco
Que não vale a pena
Vocês correrem
Pelo DeFi
Gerenciar
Tá bom?
Agora o PgVector
Não tem interface web mesmo
Pra ele
Ele é um banco de dados
Ele não é um sistema
Tá?
Então aqui, pessoal
A gente vai usar
O PgVector
Pra fazer isso daqui
E aqui, pessoal
No DeFi
Nós temos
Quatro serviços
Tá?
Esse sandbox
Pessoal
Ele é bem
Opcional
Tá bom?
Daqui a pouquinho
A gente vai falar um pouco mais
Sobre ele também
Quando a gente for instalar ele
Mas basicamente a aplicação
São esses três stacks aqui
Então aqui nessa pastinha
Que vocês vão poder fazer o download
Tá tudinho
Tudinho comentado
Daquele jeitinho
Que eu sei que vocês gostam
De pegar ali o stack
Pra poder comentar
Pra ficar mais fácil pra vocês
E ao longo dos vídeos aqui
Eu vou explicando pra vocês
Esse daí
Só lembrando, tá gente?
Postgre e Red
Está aqui
Mas você não precisa dele
Tá?
E vocês vão ter que escolher
Um desses três aqui
Tá?
Eu vou escolher esse daqui
Mas você é livre
Pra rodar o seu EV8
Você é livre pra rodar
O seu Quadrant
Tá?
Então fica à vontade aí
E o sandbox
Também ele é bem opcional
A gente vai colocar ele aqui
Mas ele não é obrigatório
De rodar
Depende muito
Como é que você vai rodar
O seu DeFi
Tá?
Então aqui tem tudinho
Nove stacks
Pra você poder rodar
O seu DeFi
