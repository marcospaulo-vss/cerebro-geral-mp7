---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F342"
message_id: 344
tamanho_mb: 97.66
atualizado: 2026-10-19
---

# #F342 210. Atualizando o N8N com Docker Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `97.66 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E aqui pessoal, o processo em si de update, ele é bem tranquilo, eu vou deixar para vocês aqui na aula, o link do Docker Hub do N8N, é aqui que vocês vão acompanhar os releases, então assim que sair um release do N8N, vai aparecer aqui, eu quero mostrar só uma coisa para vocês aqui pessoal, do N8N, que eu acho que é muito importante a gente falar sobre o N8N,
[00:29 - 00:59] e é uma questão, é um parabéns para eles, aqui pessoal, no GitHub deles, pode ver, eu estou aqui, hoje eu estou gravando essa aula aqui numa quarta-feira, se você acessar o GitHub deles e ver aqui em Actions, vocês vão ver aqui que cada vez que alguém faz um commit, cada vez que alguém faz uma pull request, cada vez que alguém lança um código para ele, passa por uma série de testes, esses testes
[00:59 - 01:01] aqui pessoal, é lógico que são
[01:01 - 01:04] testes unitários
[01:04 - 01:05] eles vão ver se funciona mesmo
[01:05 - 01:08] não funciona mesmo, eles vão testar, criar uma imagem do Docker
[01:08 - 01:10] eles vão fazer uma série de workflows
[01:10 - 01:11] aqui estão todos os workflows
[01:11 - 01:13] que eles fazem aqui
[01:13 - 01:16] então toda vez que alguém faz um commit
[01:16 - 01:18] para lá, ele primeiro passa por esse teste
[01:18 - 01:20] se falhar esse teste
[01:20 - 01:21] não tem release
[01:21 - 01:23] se passar nesses testes
[01:23 - 01:25] aí sim ele vai compilar aqui
[01:25 - 01:27] a versão e vai gerar aqui
[01:27 - 01:29] para a gente, tá bom? É importante notar
[01:29 - 01:31] pessoal, QNH é compatível com o AMD
[01:31 - 01:33] que são máquinas normais
[01:33 - 01:35] ARM e o ARM V7
[01:35 - 01:37] então ARM A4 e o ARM V7
[01:37 - 01:39] então é muito
[01:39 - 01:40] importante isso
[01:40 - 01:43] somente na latest
[01:43 - 01:46] pode ver que as outras, que nem todas elas
[01:46 - 01:47] eles dão suporte
[01:47 - 01:48] para todas as arquiteturas
[01:48 - 01:51] pode ver que as versões beta, as versões
[01:51 - 01:53] pré-release, só para
[01:53 - 01:55] AMD, só para máquina AMD Intel
[01:55 - 01:57] então é importante saber isso aqui
[01:57 - 01:59] pessoal, porque as vezes vocês querem rodar uma versão
[01:59 - 02:01] beta em uma máquina ARM e não dá
[02:01 - 02:03] porque eles não dão suporte para a máquina ARM
[02:03 - 02:05] para versões que não são versões oficiais
[02:05 - 02:05] tá bom?
[02:05 - 02:07] então esse aqui é o primeiro ponto
[02:07 - 02:08] que vocês tem que ficar atento aí
[02:08 - 02:10] segundo ponto pessoal
[02:10 - 02:11] a versão latest
[02:11 - 02:13] ela é considerada
[02:13 - 02:15] a última versão estável
[02:15 - 02:17] de todos os sistemas por aí
[02:17 - 02:18] do NATN é a mesma coisa
[02:18 - 02:19] então
[02:19 - 02:20] primeiro
[02:20 - 02:21] o NATN vai passar
[02:21 - 02:22] pelo Nightly
[02:22 - 02:23] tá lá
[02:23 - 02:24] então esse Nightly aqui pessoal
[02:24 - 02:25] esse aqui é o
[02:25 - 02:26] Chernobyl total
[02:26 - 02:27] esse cara aqui
[02:27 - 02:28] esse aqui ó
[02:28 - 02:29] não tem teste nenhum
[02:29 - 02:30] garantia nenhuma
[02:30 - 02:32] tem código pela metade nele
[02:32 - 02:34] a ideia é só testar mesmo
[02:34 - 02:36] muito a grosso modo
[02:36 - 02:38] se alguma ideia funciona
[02:38 - 02:39] aqui é perigoso pessoal
[02:39 - 02:40] porque eles estão
[02:40 - 02:42] as vezes mudam o node
[02:42 - 02:43] eles fazem testes
[02:43 - 02:45] depois eles desmudam
[02:45 - 02:46] eles voltam o node antigo
[02:46 - 02:47] então eu nunca posso usar esse cara
[02:47 - 02:48] em produção
[02:48 - 02:49] eu não tenho garantia nenhuma
[02:49 - 02:50] sobre ele
[02:50 - 02:51] é só mesmo
[02:51 - 02:52] para quem gosta
[02:52 - 02:54] de acompanhar o desenvolvimento
[02:54 - 02:55] para quem quer acompanhar mesmo
[02:55 - 02:56] usar o Nightly
[02:56 - 02:57] mas jamais
[02:57 - 02:58] poupa um cliente
[02:58 - 02:59] jamais vai em produção
[02:59 - 03:00] aí pessoal
[03:00 - 03:01] hoje em dia
[03:01 - 03:02] temos aqui
[03:02 - 03:03] o AI beta
[03:03 - 03:05] esse AI beta
[03:05 - 03:05] ele existe
[03:05 - 03:07] porque ele ainda não foi
[03:07 - 03:07] embedado
[03:07 - 03:09] 100% do NATN
[03:09 - 03:10] nas versões atuais
[03:10 - 03:11] do NATN
[03:11 - 03:12] na gravação desse vídeo
[03:12 - 03:13] aqui vocês vão poder
[03:13 - 03:14] acessar já
[03:14 - 03:15] o IA dentro do NATN
[03:15 - 03:16] mas ele não foi
[03:16 - 03:17] lançado oficialmente
[03:17 - 03:18] então enquanto
[03:18 - 03:19] não for oficial
[03:19 - 03:20] eu vou ter esse AI beta
[03:20 - 03:22] esse AI beta
[03:22 - 03:22] vai ter mais
[03:22 - 03:23] coisas de IA
[03:23 - 03:24] do que a versão
[03:24 - 03:25] Latest tende IA
[03:25 - 03:27] o dia que for lançada oficialmente
[03:27 - 03:28] a versão
[03:28 - 03:29] de IA
[03:29 - 03:30] no NATN
[03:30 - 03:31] esse AI beta
[03:31 - 03:31] vai sumir
[03:31 - 03:33] aí eu só vou usar mesmo
[03:33 - 03:34] a Latest
[03:34 - 03:35] temos aqui pessoal
[03:35 - 03:37] essa Next
[03:37 - 03:38] essa Next
[03:38 - 03:39] aqui é o último
[03:39 - 03:40] pré-release
[03:40 - 03:41] então
[03:41 - 03:41] só Luiz
[03:41 - 03:43] eu não quero ficar olhando lá
[03:43 - 03:44] o NATN às vezes lança
[03:44 - 03:44] um por semana
[03:44 - 03:45] dois por semana
[03:45 - 03:46] eu não quero ficar olhando
[03:46 - 03:47] que versão que é
[03:47 - 03:48] então é só você usar
[03:48 - 03:49] a tag Next
[03:49 - 03:51] é uma versão pré-release
[03:51 - 03:51] pessoal
[03:51 - 03:52] o que está aqui
[03:52 - 03:53] não vai sair
[03:53 - 03:54] tá bom
[03:54 - 03:55] é importante entender
[03:55 - 03:57] o que está no Nightly
[03:57 - 03:59] ou o que está na Branch Master
[03:59 - 03:59] vocês vão ver que também
[03:59 - 04:01] tem a Branch Master
[04:01 - 04:02] o que está aqui
[04:02 - 04:03] pode sair
[04:03 - 04:04] então não é garantia
[04:04 - 04:05] de que tem um Node novo lá
[04:05 - 04:06] e que ele vai ficar
[04:06 - 04:07] tá bom
[04:07 - 04:08] o que está na Next
[04:08 - 04:10] ou o que está em qualquer
[04:10 - 04:11] pré-release
[04:11 - 04:12] vai ficar
[04:12 - 04:13] o que eles estão testando
[04:13 - 04:15] é que se está estável
[04:15 - 04:16] então aqui pessoal
[04:16 - 04:18] você que é o consultor
[04:18 - 04:19] você que é o técnico
[04:19 - 04:21] você pode utilizar a Next
[04:21 - 04:23] aqui você vai ver
[04:23 - 04:24] se as migrations
[04:24 - 04:25] vão funcionar ok
[04:25 - 04:27] aqui vocês já vão ter acesso
[04:27 - 04:29] antecipado a alguns nodes
[04:29 - 04:31] antes que sejam lançados
[04:31 - 04:32] oficialmente na latest
[04:32 - 04:33] tá
[04:33 - 04:35] e também vocês vão ter aqui pessoal
[04:35 - 04:37] as tags de versões específicas
[04:37 - 04:39] 1.26.0
[04:39 - 04:40] 1.25.1
[04:40 - 04:42] 1.25.0
[04:42 - 04:45] que é para quem quer fixar uma versão
[04:45 - 04:47] e ficar sempre
[04:47 - 04:48] com aquela versão ali
[04:48 - 04:48] tá
[04:48 - 04:49] então pessoal
[04:49 - 04:50] recapitulando
[04:50 - 04:51] a latest
[04:51 - 04:54] é a última versão estável
[04:54 - 04:55] a nightly
[04:55 - 04:56] é a última versão
[04:56 - 04:58] sem garantia nenhuma
[04:58 - 05:00] bagunçado total
[05:00 - 05:01] tá
[05:01 - 05:02] o Branch Master
[05:02 - 05:03] é a mesma coisa
[05:03 - 05:05] só que vamos dizer pessoal
[05:05 - 05:06] que o Branch Master
[05:06 - 05:07] é um pouquinho mais estável
[05:07 - 05:09] do que a nightly
[05:09 - 05:10] por quê?
[05:10 - 05:11] porque aqui no Branch Master
[05:11 - 05:13] eu vou ter um release
[05:13 - 05:14] pela metade
[05:14 - 05:16] então eles vão testando
[05:16 - 05:17] o pré-release
[05:17 - 05:19] eles vão colocando
[05:19 - 05:20] esse pré-release
[05:20 - 05:21] o que funciona
[05:21 - 05:22] na Branch Master
[05:22 - 05:23] em algum momento
[05:23 - 05:24] eles pegam
[05:24 - 05:25] essa Branch Master
[05:25 - 05:26] e transformam
[05:26 - 05:27] num release mesmo
[05:27 - 05:29] então o Branch Master
[05:29 - 05:30] é um pouquinho mais estável
[05:30 - 05:32] do que o nightly
[05:32 - 05:32] tá bom?
[05:33 - 05:33] o next
[05:33 - 05:35] é a última versão
[05:35 - 05:36] de um pré-release
[05:36 - 05:38] então na gravação desse vídeo
[05:38 - 05:39] a última versão
[05:39 - 05:39] do NateChain
[05:39 - 05:40] como vocês podem ver aqui
[05:40 - 05:42] no próprio repositório dele
[05:42 - 05:45] a última versão estável
[05:45 - 05:46] que é a latest
[05:46 - 05:46] aqui
[05:46 - 05:48] é a 1.25.1
[05:48 - 05:49] essa daqui
[05:49 - 05:50] é a versão estável
[05:50 - 05:52] mas já temos aqui
[05:52 - 05:53] lançado hoje
[05:53 - 05:55] a 1.26.0
[05:55 - 05:56] que ela é como pré-release
[05:56 - 05:58] então se eu venho aqui
[05:58 - 06:00] e uso a 1.26.0
[06:00 - 06:01] ou uso a next
[06:01 - 06:02] pode ver
[06:02 - 06:03] que elas foram construídas
[06:03 - 06:04] no mesmo tempo
[06:04 - 06:06] então as duas aqui
[06:06 - 06:08] essa é a next
[06:08 - 06:09] e a 1.26.0
[06:09 - 06:10] é a mesma versão
[06:10 - 06:10] tá bom?
[06:11 - 06:11] então pessoal
[06:11 - 06:12] é importante saber disso
[06:12 - 06:13] porque vocês vão ter que controlar
[06:13 - 06:16] a minha dica para vocês é
[06:16 - 06:17] abrace uma versão
[06:17 - 06:19] vem aqui
[06:19 - 06:20] no seu cliente
[06:20 - 06:21] e fala assim
[06:21 - 06:24] eu vou usar a 1.25.1
[06:24 - 06:25] cliente
[06:25 - 06:26] eu homologuei
[06:26 - 06:27] essa versão para você
[06:27 - 06:28] é ela
[06:28 - 06:29] que eu vou recomendar para você
[06:29 - 06:30] é com ela
[06:30 - 06:32] que nós vamos ficar abraçado
[06:32 - 06:32] tá?
[06:33 - 06:33] eu não vou
[06:33 - 06:35] dar suporte para você
[06:35 - 06:36] para nenhuma outra versão
[06:36 - 06:38] só quando eu vier aqui mudar
[06:38 - 06:39] se você mudar
[06:39 - 06:41] é por sua conta e risco
[06:41 - 06:42] geralmente pessoal
[06:42 - 06:43] é assim que a gente faz
[06:43 - 06:44] tá?
[06:44 - 06:45] então a gente fica nessa versão aí
[06:45 - 06:48] você vai fazer o seu trabalhinho de casa
[06:48 - 06:49] de testar
[06:49 - 06:50] de fazer as versões
[06:50 - 06:52] e aí quando você sentir confiável
[06:52 - 06:53] com uma versão
[06:53 - 06:54] você vai lá e atualiza para o cara
[06:54 - 06:54] ah Luiz
[06:54 - 06:56] gostei cara
[06:56 - 06:57] dá 1.26.0
[06:57 - 06:59] eu criei aqui uma cópia do banco dele
[06:59 - 07:00] testei
[07:00 - 07:01] deu certinho cara
[07:01 - 07:02] aí vocês vão vir aqui ó
[07:02 - 07:03] e vão rodar
[07:03 - 07:05] a 1.26.0
[07:05 - 07:07] é importante
[07:07 - 07:08] vocês fazerem
[07:08 - 07:09] essa curadoria
[07:09 - 07:10] vocês fazerem
[07:10 - 07:11] esse controle
[07:11 - 07:12] para que não fique
[07:12 - 07:12] o negócio
[07:12 - 07:13] à toa
[07:13 - 07:14] para que não fique
[07:14 - 07:14] ali o negócio
[07:14 - 07:15] a esma
[07:15 - 07:16] qualquer versão
[07:16 - 07:17] que sair
[07:17 - 07:18] eu vou utilizar
[07:18 - 07:18] tá pessoal?
[07:19 - 07:19] olha
[07:19 - 07:21] mais da metade
[07:21 - 07:21] dos problemas
[07:21 - 07:22] que eu pego
[07:22 - 07:22] hoje em dia
[07:22 - 07:24] é porque a pessoa
[07:24 - 07:24] não tem um controle
[07:24 - 07:25] de versão
[07:25 - 07:26] ela simplesmente
[07:26 - 07:27] viu a versão nova
[07:27 - 07:27] foi lá e atualizou
[07:27 - 07:29] a maior parte
[07:29 - 07:29] dos problemas
[07:29 - 07:30] que vocês vão ver
[07:30 - 07:31] nos grupos
[07:31 - 07:32] na nossa comunidade
[07:32 - 07:34] os alunos da comunidade
[07:34 - 07:34] nem tanto
[07:34 - 07:35] porque eu sou chato
[07:35 - 07:36] muito chato
[07:36 - 07:36] com isso daí
[07:36 - 07:37] mas vocês vão ver
[07:37 - 07:38] muito por aí
[07:38 - 07:39] é gente com esse problema
[07:39 - 07:41] gente que não pensou
[07:41 - 07:42] atualizou
[07:42 - 07:43] e caiu do cavalo
[07:43 - 07:43] tá gente
[07:43 - 07:43] então
[07:43 - 07:44] olha só
[07:44 - 07:45] e o NHN pessoal
[07:45 - 07:46] ele ainda faz um trabalho
[07:46 - 07:47] maravilhoso para a gente
[07:47 - 07:48] de lançar
[07:48 - 07:48] de lançar
[07:48 - 07:49] pré-release
[07:49 - 07:50] então olha só
[07:50 - 07:51] antes de sair
[07:51 - 07:52] a 1.25.1
[07:52 - 07:54] eu tive um pré-release
[07:54 - 07:55] da 1.25.0
[07:55 - 07:57] eu tive um pré-release
[07:57 - 07:59] da 1.24.1
[07:59 - 07:59] olha lá
[07:59 - 08:01] eu tive um pré-release
[08:01 - 08:02] da 1.24
[08:02 - 08:05] eu tive um pré-release
[08:05 - 08:06] da 1.23
[08:06 - 08:07] olha só
[08:07 - 08:08] um pré-release
[08:08 - 08:10] da 1.22.3
[08:10 - 08:11] até sair
[08:11 - 08:13] a 25.1
[08:13 - 08:14] aqui estável
[08:14 - 08:16] então eles fazem um ótimo trabalho
[08:16 - 08:18] de lançar vários pré-releases
[08:18 - 08:20] para que você possa testar
[08:20 - 08:22] dar o feedback para eles
[08:22 - 08:23] nossa vai sair
[08:23 - 08:24] vai ter essa mudança
[08:24 - 08:26] esse node entrou
[08:26 - 08:27] esse node saiu
[08:27 - 08:27] tá
[08:27 - 08:29] para que você possa ter tempo
[08:29 - 08:30] para daí sim
[08:30 - 08:32] quando sair a 1.25.1
[08:32 - 08:33] você sabe
[08:33 - 08:34] o que mudou nela
[08:34 - 08:35] então pessoal
[08:35 - 08:36] é um trabalho de vocês
[08:36 - 08:38] é responsabilidade do técnico
[08:38 - 08:39] ter que fazer isso aí
[08:39 - 08:40] ou do consultor
[08:40 - 08:41] como você queira ser chamado
[08:41 - 08:42] tá gente
[08:42 - 08:42] mas
[08:42 - 08:44] é importantíssimo
[08:44 - 08:44] que vocês façam
[08:44 - 08:46] essa curadoria aí
[08:46 - 08:47] e na prática pessoal
[08:47 - 08:49] é só vir no stack
[08:49 - 08:50] e mudar aqui no stack
[08:50 - 08:52] salva o stack
[08:52 - 08:53] vai lá
[08:53 - 08:55] no seu stack aqui
[08:55 - 08:57] copia e cola para cá
[08:57 - 08:58] eu vou colar aqui
[08:58 - 08:59] por exemplo
[08:59 - 08:59] no meu editor
[08:59 - 09:01] Luiz
[09:01 - 09:02] eu posso mudar aqui
[09:02 - 09:03] ah
[09:03 - 09:04] se for só a versão
[09:04 - 09:04] até pode
[09:04 - 09:06] configuração pessoal
[09:06 - 09:07] eu prefiro que você salve
[09:07 - 09:08] local na sua máquina
[09:08 - 09:09] você tem uma cópia
[09:09 - 09:11] do arquivo original
[09:11 - 09:13] e a partir dessa cópia
[09:13 - 09:14] você cola aqui
[09:14 - 09:15] eu falei disso
[09:15 - 09:16] no curso docker
[09:16 - 09:17] eu falei disso
[09:17 - 09:17] no curso agora
[09:17 - 09:18] de devops
[09:18 - 09:18] do ntn
[09:18 - 09:20] e eu sou assim
[09:20 - 09:21] eu gosto desse jeito
[09:21 - 09:22] tá gente
[09:22 - 09:23] mas só a versão
[09:23 - 09:23] beleza
[09:23 - 09:24] você vir aqui
[09:24 - 09:25] e mudar aqui
[09:25 - 09:26] mudou a versão
[09:26 - 09:26] pessoal
[09:26 - 09:27] apertou deploy
[09:27 - 09:28] aqui
[09:28 - 09:29] update stack
[09:29 - 09:30] o ntn vai baixar
[09:30 - 09:31] a imagem para você
[09:31 - 09:32] e vai lançar
[09:32 - 09:33] a aplicação
[09:33 - 09:34] sempre pessoal
[09:34 - 09:36] primeiro atualiza
[09:36 - 09:37] o editor
[09:37 - 09:40] depois atualiza
[09:40 - 09:40] o worker
[09:40 - 09:41] e por último
[09:41 - 09:42] atualiza o webhook
[09:42 - 09:44] porque por último
[09:44 - 09:44] o webhook
[09:44 - 09:45] qualquer problema
[09:45 - 09:46] que aparecer
[09:46 - 09:46] pessoal
[09:46 - 09:47] é melhor que apareça
[09:47 - 09:48] no editor
[09:48 - 09:48] ou no worker
[09:48 - 09:49] do que no webhook
[09:49 - 09:51] porque o webhook
[09:51 - 09:52] é o que vai apitar
[09:52 - 09:52] fora
[09:52 - 09:53] que está fora
[09:53 - 09:54] é o webhook
[09:54 - 09:55] que vai fazer com que
[09:55 - 09:55] o hotmart
[09:55 - 09:56] não te mande
[09:56 - 09:57] um novo pedido
[09:57 - 09:57] de um cliente
[09:57 - 09:58] que você não receba
[09:58 - 09:59] uma notificação
[09:59 - 10:01] então ele é o mais importante
[10:01 - 10:02] ele fica por último
[10:02 - 10:03] a gente até fala
[10:03 - 10:04] quem aqui gosta
[10:04 - 10:07] daquela corrida espacial
[10:07 - 10:08] quando o cara
[10:08 - 10:09] foi para a lua
[10:09 - 10:10] quem desceu
[10:10 - 10:11] foi o mais descartável
[10:11 - 10:12] de todos
[10:12 - 10:13] porque se ele morresse
[10:13 - 10:13] beleza
[10:13 - 10:15] larga o cara lá
[10:15 - 10:16] vamos fazer um monumento
[10:16 - 10:16] fazer uma estátua
[10:16 - 10:17] para ele
[10:17 - 10:19] mas o cara mais importante
[10:19 - 10:20] ele ficou na nave
[10:20 - 10:20] ele não saiu
[10:20 - 10:21] que é o cara
[10:21 - 10:22] que sabia dirigir ela
[10:22 - 10:24] senão o trem não voltava
[10:24 - 10:25] então é assim
[10:25 - 10:26] mesma regra
[10:26 - 10:27] aqui para o ntn
[10:27 - 10:28] o mais importante
[10:28 - 10:28] é o webhook
[10:28 - 10:30] então ele fica por último
[10:30 - 10:31] se der um problema
[10:31 - 10:31] no editor
[10:31 - 10:32] já aborta
[10:32 - 10:33] se der um problema
[10:33 - 10:34] no worker
[10:34 - 10:35] já aborta
[10:35 - 10:37] no webhook
[10:37 - 10:37] pessoal
[10:37 - 10:38] não pode dar problema
[10:38 - 10:41] lembrando sempre também
[10:41 - 10:41] pessoal
[10:41 - 10:42] quando fizer o update
[10:42 - 10:43] do editor
[10:43 - 10:45] lembra que o ntn
[10:45 - 10:46] vai rodar as migrations
[10:46 - 10:47] eu falei sobre isso
[10:47 - 10:47] com vocês
[10:47 - 10:48] no curso de instalação
[10:48 - 10:50] os três containers
[10:50 - 10:51] podem rodar migration
[10:51 - 10:52] então eu recomendo
[10:52 - 10:53] que você primeiro
[10:53 - 10:54] faça o update
[10:54 - 10:55] do editor
[10:55 - 10:57] porque se demorar
[10:57 - 10:57] a migration
[10:57 - 10:59] o editor ficar fora
[10:59 - 11:00] não afeta você
[11:00 - 11:02] o worker ficar fora
[11:02 - 11:02] afeta você
[11:02 - 11:03] o webhook
[11:03 - 11:03] ficar fora
[11:03 - 11:04] afeta você
[11:04 - 11:05] o editor
[11:05 - 11:05] não afeta você
[11:05 - 11:07] então se demorar
[11:07 - 11:07] uma hora
[11:07 - 11:09] para rodar as migrations
[11:09 - 11:10] é muito melhor
[11:10 - 11:11] ficar uma hora
[11:11 - 11:12] esperando no editor
[11:12 - 11:14] que é só você
[11:14 - 11:15] ligar para o seu cliente
[11:15 - 11:15] e falar assim
[11:15 - 11:15] ó
[11:15 - 11:16] José
[11:16 - 11:17] segura a mão
[11:17 - 11:18] um pouquinho aí
[11:18 - 11:18] cara
[11:18 - 11:19] eu estou atualizando aqui
[11:19 - 11:20] na próxima hora
[11:20 - 11:21] não usa o ntn
[11:21 - 11:21] tá
[11:21 - 11:23] só o editor
[11:23 - 11:24] porque se ele rodar
[11:24 - 11:24] uma migration
[11:24 - 11:25] se for criar um índice
[11:25 - 11:26] se for criar um coluna
[11:26 - 11:27] do banco de dados
[11:27 - 11:27] e demorar
[11:27 - 11:28] beleza
[11:28 - 11:29] é muito
[11:29 - 11:30] muito melhor
[11:30 - 11:31] você fazer isso
[11:31 - 11:31] que você ligar
[11:31 - 11:32] para o cara
[11:32 - 11:32] e falar assim
[11:32 - 11:32] ô José
[11:32 - 11:33] tá fora do ar
[11:33 - 11:34] cara
[11:34 - 11:34] o webhook
[11:34 - 11:36] vamos torcer
[11:36 - 11:36] para não ter nenhum
[11:36 - 11:37] pedido novo aí
[11:37 - 11:38] porque senão
[11:38 - 11:39] não vai chegar
[11:39 - 11:40] tá pessoal
[11:40 - 11:41] então é importante
[11:41 - 11:42] ter esse fluxo
[11:42 - 11:42] tá
[11:42 - 11:43] primeiro o editor
[11:43 - 11:44] depois o worker
[11:44 - 11:45] depois o webhook
[11:45 - 11:45] tá
[11:45 - 11:47] e é bom
[11:47 - 11:48] primeiro pelo editor
[11:48 - 11:49] porque ele é o mais
[11:49 - 11:50] descartável
[11:50 - 11:51] de todos
[11:51 - 11:51] tá
[11:51 - 11:52] e através dele
[11:52 - 11:53] pessoal
[11:53 - 11:53] vocês vão conseguir
[11:53 - 11:54] identificar um erro
[11:54 - 11:57] e se precisar, fazer um downgrade.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, o processo em si de update, ele é bem tranquilo, eu vou deixar para vocês aqui na aula, o link do Docker Hub do N8N, é aqui que vocês vão acompanhar os releases, então assim que sair um release do N8N, vai aparecer aqui, eu quero mostrar só uma coisa para vocês aqui pessoal, do N8N, que eu acho que é muito importante a gente falar sobre o N8N,
e é uma questão, é um parabéns para eles, aqui pessoal, no GitHub deles, pode ver, eu estou aqui, hoje eu estou gravando essa aula aqui numa quarta-feira, se você acessar o GitHub deles e ver aqui em Actions, vocês vão ver aqui que cada vez que alguém faz um commit, cada vez que alguém faz uma pull request, cada vez que alguém lança um código para ele, passa por uma série de testes, esses testes
aqui pessoal, é lógico que são
testes unitários
eles vão ver se funciona mesmo
não funciona mesmo, eles vão testar, criar uma imagem do Docker
eles vão fazer uma série de workflows
aqui estão todos os workflows
que eles fazem aqui
então toda vez que alguém faz um commit
para lá, ele primeiro passa por esse teste
se falhar esse teste
não tem release
se passar nesses testes
aí sim ele vai compilar aqui
a versão e vai gerar aqui
para a gente, tá bom? É importante notar
pessoal, QNH é compatível com o AMD
que são máquinas normais
ARM e o ARM V7
então ARM A4 e o ARM V7
então é muito
importante isso
somente na latest
pode ver que as outras, que nem todas elas
eles dão suporte
para todas as arquiteturas
pode ver que as versões beta, as versões
pré-release, só para
AMD, só para máquina AMD Intel
então é importante saber isso aqui
pessoal, porque as vezes vocês querem rodar uma versão
beta em uma máquina ARM e não dá
porque eles não dão suporte para a máquina ARM
para versões que não são versões oficiais
tá bom?
então esse aqui é o primeiro ponto
que vocês tem que ficar atento aí
segundo ponto pessoal
a versão latest
ela é considerada
a última versão estável
de todos os sistemas por aí
do NATN é a mesma coisa
então
primeiro
o NATN vai passar
pelo Nightly
tá lá
então esse Nightly aqui pessoal
esse aqui é o
Chernobyl total
esse cara aqui
esse aqui ó
não tem teste nenhum
garantia nenhuma
tem código pela metade nele
a ideia é só testar mesmo
muito a grosso modo
se alguma ideia funciona
aqui é perigoso pessoal
porque eles estão
as vezes mudam o node
eles fazem testes
depois eles desmudam
eles voltam o node antigo
então eu nunca posso usar esse cara
em produção
eu não tenho garantia nenhuma
sobre ele
é só mesmo
para quem gosta
de acompanhar o desenvolvimento
para quem quer acompanhar mesmo
usar o Nightly
mas jamais
poupa um cliente
jamais vai em produção
aí pessoal
hoje em dia
temos aqui
o AI beta
esse AI beta
ele existe
porque ele ainda não foi
embedado
100% do NATN
nas versões atuais
do NATN
na gravação desse vídeo
aqui vocês vão poder
acessar já
o IA dentro do NATN
mas ele não foi
lançado oficialmente
então enquanto
não for oficial
eu vou ter esse AI beta
esse AI beta
vai ter mais
coisas de IA
do que a versão
Latest tende IA
o dia que for lançada oficialmente
a versão
de IA
no NATN
esse AI beta
vai sumir
aí eu só vou usar mesmo
a Latest
temos aqui pessoal
essa Next
essa Next
aqui é o último
pré-release
então
só Luiz
eu não quero ficar olhando lá
o NATN às vezes lança
um por semana
dois por semana
eu não quero ficar olhando
que versão que é
então é só você usar
a tag Next
é uma versão pré-release
pessoal
o que está aqui
não vai sair
tá bom
é importante entender
o que está no Nightly
ou o que está na Branch Master
vocês vão ver que também
tem a Branch Master
o que está aqui
pode sair
então não é garantia
de que tem um Node novo lá
e que ele vai ficar
tá bom
o que está na Next
ou o que está em qualquer
pré-release
vai ficar
o que eles estão testando
é que se está estável
então aqui pessoal
você que é o consultor
você que é o técnico
você pode utilizar a Next
aqui você vai ver
se as migrations
vão funcionar ok
aqui vocês já vão ter acesso
antecipado a alguns nodes
antes que sejam lançados
oficialmente na latest
tá
e também vocês vão ter aqui pessoal
as tags de versões específicas
1.26.0
1.25.1
1.25.0
que é para quem quer fixar uma versão
e ficar sempre
com aquela versão ali
tá
então pessoal
recapitulando
a latest
é a última versão estável
a nightly
é a última versão
sem garantia nenhuma
bagunçado total
tá
o Branch Master
é a mesma coisa
só que vamos dizer pessoal
que o Branch Master
é um pouquinho mais estável
do que a nightly
por quê?
porque aqui no Branch Master
eu vou ter um release
pela metade
então eles vão testando
o pré-release
eles vão colocando
esse pré-release
o que funciona
na Branch Master
em algum momento
eles pegam
essa Branch Master
e transformam
num release mesmo
então o Branch Master
é um pouquinho mais estável
do que o nightly
tá bom?
o next
é a última versão
de um pré-release
então na gravação desse vídeo
a última versão
do NateChain
como vocês podem ver aqui
no próprio repositório dele
a última versão estável
que é a latest
aqui
é a 1.25.1
essa daqui
é a versão estável
mas já temos aqui
lançado hoje
a 1.26.0
que ela é como pré-release
então se eu venho aqui
e uso a 1.26.0
ou uso a next
pode ver
que elas foram construídas
no mesmo tempo
então as duas aqui
essa é a next
e a 1.26.0
é a mesma versão
tá bom?
então pessoal
é importante saber disso
porque vocês vão ter que controlar
a minha dica para vocês é
abrace uma versão
vem aqui
no seu cliente
e fala assim
eu vou usar a 1.25.1
cliente
eu homologuei
essa versão para você
é ela
que eu vou recomendar para você
é com ela
que nós vamos ficar abraçado
tá?
eu não vou
dar suporte para você
para nenhuma outra versão
só quando eu vier aqui mudar
se você mudar
é por sua conta e risco
geralmente pessoal
é assim que a gente faz
tá?
então a gente fica nessa versão aí
você vai fazer o seu trabalhinho de casa
de testar
de fazer as versões
e aí quando você sentir confiável
com uma versão
você vai lá e atualiza para o cara
ah Luiz
gostei cara
dá 1.26.0
eu criei aqui uma cópia do banco dele
testei
deu certinho cara
aí vocês vão vir aqui ó
e vão rodar
a 1.26.0
é importante
vocês fazerem
essa curadoria
vocês fazerem
esse controle
para que não fique
o negócio
à toa
para que não fique
ali o negócio
a esma
qualquer versão
que sair
eu vou utilizar
tá pessoal?
olha
mais da metade
dos problemas
que eu pego
hoje em dia
é porque a pessoa
não tem um controle
de versão
ela simplesmente
viu a versão nova
foi lá e atualizou
a maior parte
dos problemas
que vocês vão ver
nos grupos
na nossa comunidade
os alunos da comunidade
nem tanto
porque eu sou chato
muito chato
com isso daí
mas vocês vão ver
muito por aí
é gente com esse problema
gente que não pensou
atualizou
e caiu do cavalo
tá gente
então
olha só
e o NHN pessoal
ele ainda faz um trabalho
maravilhoso para a gente
de lançar
de lançar
pré-release
então olha só
antes de sair
a 1.25.1
eu tive um pré-release
da 1.25.0
eu tive um pré-release
da 1.24.1
olha lá
eu tive um pré-release
da 1.24
eu tive um pré-release
da 1.23
olha só
um pré-release
da 1.22.3
até sair
a 25.1
aqui estável
então eles fazem um ótimo trabalho
de lançar vários pré-releases
para que você possa testar
dar o feedback para eles
nossa vai sair
vai ter essa mudança
esse node entrou
esse node saiu
tá
para que você possa ter tempo
para daí sim
quando sair a 1.25.1
você sabe
o que mudou nela
então pessoal
é um trabalho de vocês
é responsabilidade do técnico
ter que fazer isso aí
ou do consultor
como você queira ser chamado
tá gente
mas
é importantíssimo
que vocês façam
essa curadoria aí
e na prática pessoal
é só vir no stack
e mudar aqui no stack
salva o stack
vai lá
no seu stack aqui
copia e cola para cá
eu vou colar aqui
por exemplo
no meu editor
Luiz
eu posso mudar aqui
ah
se for só a versão
até pode
configuração pessoal
eu prefiro que você salve
local na sua máquina
você tem uma cópia
do arquivo original
e a partir dessa cópia
você cola aqui
eu falei disso
no curso docker
eu falei disso
no curso agora
de devops
do ntn
e eu sou assim
eu gosto desse jeito
tá gente
mas só a versão
beleza
você vir aqui
e mudar aqui
mudou a versão
pessoal
apertou deploy
aqui
update stack
o ntn vai baixar
a imagem para você
e vai lançar
a aplicação
sempre pessoal
primeiro atualiza
o editor
depois atualiza
o worker
e por último
atualiza o webhook
porque por último
o webhook
qualquer problema
que aparecer
pessoal
é melhor que apareça
no editor
ou no worker
do que no webhook
porque o webhook
é o que vai apitar
fora
que está fora
é o webhook
que vai fazer com que
o hotmart
não te mande
um novo pedido
de um cliente
que você não receba
uma notificação
então ele é o mais importante
ele fica por último
a gente até fala
quem aqui gosta
daquela corrida espacial
quando o cara
foi para a lua
quem desceu
foi o mais descartável
de todos
porque se ele morresse
beleza
larga o cara lá
vamos fazer um monumento
fazer uma estátua
para ele
mas o cara mais importante
ele ficou na nave
ele não saiu
que é o cara
que sabia dirigir ela
senão o trem não voltava
então é assim
mesma regra
aqui para o ntn
o mais importante
é o webhook
então ele fica por último
se der um problema
no editor
já aborta
se der um problema
no worker
já aborta
no webhook
pessoal
não pode dar problema
lembrando sempre também
pessoal
quando fizer o update
do editor
lembra que o ntn
vai rodar as migrations
eu falei sobre isso
com vocês
no curso de instalação
os três containers
podem rodar migration
então eu recomendo
que você primeiro
faça o update
do editor
porque se demorar
a migration
o editor ficar fora
não afeta você
o worker ficar fora
afeta você
o webhook
ficar fora
afeta você
o editor
não afeta você
então se demorar
uma hora
para rodar as migrations
é muito melhor
ficar uma hora
esperando no editor
que é só você
ligar para o seu cliente
e falar assim
ó
José
segura a mão
um pouquinho aí
cara
eu estou atualizando aqui
na próxima hora
não usa o ntn
tá
só o editor
porque se ele rodar
uma migration
se for criar um índice
se for criar um coluna
do banco de dados
e demorar
beleza
é muito
muito melhor
você fazer isso
que você ligar
para o cara
e falar assim
ô José
tá fora do ar
cara
o webhook
vamos torcer
para não ter nenhum
pedido novo aí
porque senão
não vai chegar
tá pessoal
então é importante
ter esse fluxo
tá
primeiro o editor
depois o worker
depois o webhook
tá
e é bom
primeiro pelo editor
porque ele é o mais
descartável
de todos
tá
e através dele
pessoal
vocês vão conseguir
identificar um erro
e se precisar, fazer um downgrade.
