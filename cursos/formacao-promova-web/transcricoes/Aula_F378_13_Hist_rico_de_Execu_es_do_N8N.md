---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F378"
message_id: 380
tamanho_mb: 68.53
atualizado: 2026-10-19
---

# #F378 13. Histórico de Execuções do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `68.53 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Pessoal, então aqui eu fui rodando aqui o meu workflow nessa aula, só para poder gerar, na aula passada, só para poder gerar um histórico ali, mas em algum momento você tem que vir aqui e colocar o seu workflow em produção, então quer dizer o que?
[00:24 - 00:35] quer dizer que você foi desenvolvendo o seu workflow, aí você fala, Luiz, beleza, rodei aqui, apertei o botãozinho, ele funcionou, mas agora eu preciso pôr ele para rodar de verdade
[00:35 - 00:44] o N8N pessoal, ele tem o modo desenvolvimento, que é quando o seu workflow está aqui nativo, então ele vai funcionar quando eu aperto aqui
[00:44 - 00:54] e ele tem o modo ativo aqui, que é o que a gente chama de modo produção, que é quando ele vai funcionar sozinho, vai funcionar conforme as coisas vão acontecer
[00:54 - 01:05] dependendo do que? A gente já viu isso aqui no comecinho do curso, do seu trigger, o node manual, esse cara, essa setinha aqui, ele não permite que eu coloque um workflow em produção
[01:05 - 01:14] então eu vou remover ele aqui, e eu vou usar algum outro qualquer aqui de exemplo, por exemplo, a webhook, a gente vai ter aqui o curso só de webhook
[01:14 - 01:16] é só um exemplo para vocês vejam
[01:16 - 01:20] o webhook é um trigger que permite que eu coloque ele em produção
[01:20 - 01:25] então olha só, agora eu posso vir aqui e ativar o meu workflow
[01:25 - 01:27] então agora
[01:27 - 01:31] esse workflow está realmente funcionando no mundo real
[01:31 - 01:34] eu não sei qual que é o trigger que vocês vão utilizar
[01:34 - 01:36] a grande maioria vai usar o webhook
[01:36 - 01:40] mas agora eu não vou mais apertar aqui
[01:40 - 01:41] esse botão, se eu apertar esse botão ele roda
[01:41 - 01:46] tranquilamente, mas agora algum outro sistema vai se comunicar com o meu webhook
[01:46 - 01:49] e o workflow vai rodar sozinho
[01:49 - 01:52] e como que você sabe que ele rodou sozinho?
[01:53 - 01:54] porque você vai vir aqui em execuções
[01:54 - 01:57] ele vai ter todo esse histórico
[01:57 - 01:59] das execuções
[01:59 - 02:02] pode ver pessoal, que essa marcaçãozinha que ele tem aqui
[02:02 - 02:04] ele fala que é uma execução em teste
[02:04 - 02:06] se eu for clicando aqui pessoal
[02:06 - 02:08] eu vou poder puxar o histórico para trás
[02:08 - 02:12] então hoje eu estava mexendo no workflow antes de gravar a aula
[02:12 - 02:14] então hoje às 9h20 da manhã
[02:14 - 02:16] ele rodou isso daqui
[02:16 - 02:20] eu posso clicar aqui e ver quais são os dados que passou aqui
[02:20 - 02:22] vamos supor que gerou algum erro
[02:22 - 02:24] eu vou poder vir no node que gerou erro
[02:24 - 02:25] eu vou poder clicar nele
[02:25 - 02:28] e ver quais são os dados que estão nele
[02:28 - 02:29] e qual foi o erro que deu
[02:29 - 02:33] isso aqui pessoal é maravilhoso no NNHN
[02:33 - 02:34] no mundo da integração
[02:34 - 02:36] nesse universo da integração
[02:36 - 02:38] que vocês estão entrando agora
[02:38 - 02:40] um ponto muito importante
[02:40 - 02:42] é a observabilidade
[02:42 - 02:45] é você poder vir aqui e olhar
[02:45 - 02:47] porque pessoal
[02:47 - 02:49] está rodando sozinho
[02:49 - 02:50] você não está vendo
[02:50 - 02:52] você sabe
[02:52 - 02:53] que eu sei
[02:53 - 02:56] que se algum aluno comprar o curso agora
[02:56 - 02:58] o Hotmart vai mandar para o meu NNHN
[02:58 - 03:01] o meu NNHN vai rodar uma série de workflows ali
[03:01 - 03:02] que vai liberar o acesso para ele
[03:02 - 03:03] e tudo
[03:03 - 03:05] eu acredito
[03:05 - 03:06] que esteja funcionando
[03:06 - 03:09] então se 100 alunos
[03:09 - 03:10] comprarem o curso
[03:10 - 03:13] vai rodar 100 vezes o meu workflow
[03:13 - 03:15] mas eu não garanto pessoal
[03:15 - 03:17] eu abro todos os dias
[03:17 - 03:19] os meus principais workflows
[03:19 - 03:20] eu venho aqui
[03:20 - 03:21] e olha
[03:21 - 03:22] tem algum vermelhinho
[03:22 - 03:23] vai ficar um vermelhinho na frente
[03:23 - 03:24] se ele der erro
[03:24 - 03:25] ah não tem nenhum vermelhinho
[03:25 - 03:27] significa que tudo rodou bonitinho
[03:27 - 03:29] além disso pessoal
[03:29 - 03:30] acontece
[03:30 - 03:31] e assim
[03:31 - 03:32] eu trabalhei muito tempo
[03:32 - 03:34] com site
[03:34 - 03:34] já contei para vocês
[03:34 - 03:36] que eu trabalhei muito com site
[03:36 - 03:37] e na época
[03:37 - 03:38] a gente faz a integração
[03:38 - 03:39] de webhook
[03:39 - 03:40] webhook ele existe há muito tempo
[03:40 - 03:42] muito antes de existir
[03:42 - 03:42] esses sistemas
[03:42 - 03:44] que trabalham bonitinho com ele
[03:44 - 03:45] e um dos problemas pessoal
[03:45 - 03:47] é que o webhook mudava
[03:47 - 03:48] o marvado lá e lá
[03:48 - 03:49] e mudava o webhook
[03:49 - 03:50] hoje
[03:50 - 03:52] a programação evoluiu
[03:52 - 03:53] eu tenho
[03:53 - 03:54] versionamento de API
[03:54 - 03:56] eu tenho uma série
[03:56 - 03:57] de técnicas
[03:57 - 03:57] hoje
[03:57 - 03:59] que a gente não tinha lá atrás
[03:59 - 04:00] então eu estava lá
[04:00 - 04:01] recebendo
[04:01 - 04:02] um webhook
[04:02 - 04:03] lá da monetize
[04:03 - 04:03] que eu usava
[04:03 - 04:04] muito tempo atrás
[04:04 - 04:05] edus
[04:05 - 04:06] muito tempo atrás
[04:06 - 04:08] e os caras mudavam
[04:08 - 04:09] o payload
[04:09 - 04:09] eles mudavam
[04:09 - 04:10] o nome do campo
[04:10 - 04:11] eles mudavam
[04:11 - 04:11] alguns campos
[04:11 - 04:13] então eu montava
[04:13 - 04:14] um script em PHP
[04:14 - 04:15] que recebia esses dados
[04:15 - 04:17] e o script em PHP
[04:17 - 04:18] dava erro
[04:18 - 04:19] porque mudou os dados
[04:19 - 04:20] que estavam entrando ali
[04:20 - 04:21] eu esperava uma informação
[04:21 - 04:22] e está chegando outra
[04:22 - 04:22] para mim agora
[04:22 - 04:23] pessoal
[04:23 - 04:24] quando que eu descobria
[04:24 - 04:26] que tinha erro
[04:26 - 04:28] quando o cliente reclamava
[04:28 - 04:30] pô Luiz
[04:30 - 04:31] não está entrando pedido
[04:31 - 04:31] aqui na loja
[04:31 - 04:32] mas está rodando
[04:32 - 04:33] aí você ia lá
[04:33 - 04:35] até que você descobria
[04:35 - 04:35] lá que o bonito
[04:35 - 04:36] mudou
[04:36 - 04:38] o payload da informação
[04:38 - 04:39] por quê?
[04:39 - 04:39] porque eu não tinha
[04:39 - 04:40] essa tela aqui pessoal
[04:40 - 04:43] cada uma das execuções
[04:43 - 04:43] Luiz
[04:43 - 04:45] rodou 100 mil vezes
[04:45 - 04:46] boa sorte
[04:46 - 04:47] mas você vai conseguir
[04:47 - 04:48] olhar os 100 mil aqui
[04:48 - 04:49] você vai clicar
[04:49 - 04:50] um por um deles
[04:50 - 04:51] e aqui pessoal
[04:51 - 04:52] está falando aqui
[04:52 - 04:52] rodou
[04:52 - 04:55] dia 19 de fevereiro
[04:55 - 04:57] às 11h26
[04:57 - 04:58] e durou
[04:58 - 04:58] 0
[04:58 - 05:00] durou 3 segundos
[05:00 - 05:02] 0.3 segundos
[05:02 - 05:04] então você sabe
[05:04 - 05:04] quanto tempo demorou
[05:04 - 05:05] e que hora que ele rodou
[05:05 - 05:07] e se rodou com sucesso
[05:07 - 05:08] ou não foi com sucesso
[05:08 - 05:09] é o verdinho
[05:09 - 05:10] e o vermelhinho
[05:10 - 05:11] então isso aqui pessoal
[05:11 - 05:13] é maravilhoso
[05:13 - 05:14] para a gente poder utilizar
[05:14 - 05:16] é essa observabilidade
[05:16 - 05:17] que é você poder
[05:17 - 05:18] acompanhar as coisas
[05:18 - 05:20] as coisas que não são manuais
[05:20 - 05:22] você faz
[05:22 - 05:24] as coisas que são automáticas
[05:24 - 05:25] você acompanha
[05:25 - 05:26] tá gente
[05:26 - 05:28] então é muito importante
[05:28 - 05:29] muito muito importante
[05:29 - 05:30] é igual descer a serra
[05:30 - 05:31] no carro automático
[05:31 - 05:32] você põe no drive
[05:32 - 05:34] você vai parar onde
[05:34 - 05:35] se você descer a serra
[05:35 - 05:36] no carro automático
[05:36 - 05:37] você vai parar
[05:37 - 05:38] na primeira ribanceira
[05:38 - 05:39] que você achar
[05:39 - 05:40] por quê?
[05:40 - 05:41] porque ele está no automático
[05:41 - 05:43] ele quer acelerar
[05:43 - 05:44] o carro quer andar
[05:44 - 05:45] o carro já é acelerado
[05:45 - 05:46] se você não acelerar ele
[05:46 - 05:47] ele já anda sozinho
[05:47 - 05:48] então ele só vai embora
[05:48 - 05:49] você tem que fazer o quê?
[05:50 - 05:50] você tem que colocar
[05:50 - 05:51] no modo manual
[05:51 - 05:52] você puxa a alavanquinha
[05:52 - 05:53] para o lado ali
[05:53 - 05:54] aí você vê que margem
[05:54 - 05:55] que você está
[05:55 - 05:56] aí você consegue controlar
[05:56 - 05:57] aumentar ou diminuir
[05:57 - 05:59] é a mesma coisa aqui pessoal
[05:59 - 06:00] quando voltar no manual
[06:00 - 06:02] você sabe o que está acontecendo
[06:02 - 06:03] você está ali fazendo
[06:03 - 06:04] então imagina que
[06:04 - 06:05] por exemplo
[06:05 - 06:07] toda vez que eu for
[06:07 - 06:08] eu vou sincronizar
[06:08 - 06:09] os pedidos do Hotmart
[06:09 - 06:10] com a Promove Web
[06:10 - 06:11] então o Luizão
[06:11 - 06:12] tem que vir aqui
[06:12 - 06:13] 10 vezes por dia
[06:13 - 06:14] e apertar esse botão aqui
[06:14 - 06:16] isso não é vida pessoal
[06:16 - 06:17] isso não existe
[06:17 - 06:19] então você vai fazer o quê?
[06:20 - 06:21] ele vai funcionar no automático
[06:21 - 06:22] pingou o aluno lá
[06:22 - 06:23] recebi aqui
[06:23 - 06:24] joguei no sistema
[06:24 - 06:26] mas
[06:26 - 06:27] eu tenho que olhar aqui
[06:27 - 06:28] e acompanhar
[06:28 - 06:30] então eu falei para vocês
[06:30 - 06:31] que é isso aqui
[06:31 - 06:33] é esse cara aqui
[06:33 - 06:34] que é salvar a execução
[06:34 - 06:35] com sucesso
[06:35 - 06:38] então rodou com sucesso
[06:38 - 06:38] está salvando
[06:38 - 06:39] eu
[06:39 - 06:41] por um tempo
[06:41 - 06:42] eu deixo rodando
[06:42 - 06:43] isso aqui umas duas semanas
[06:43 - 06:44] pelo menos
[06:44 - 06:45] quando eu faço
[06:45 - 06:46] uma integração com o cliente
[06:46 - 06:46] quando eu monto
[06:46 - 06:47] alguma coisa minha
[06:47 - 06:49] mas cada vez que você apertar
[06:49 - 06:50] esse botão aqui
[06:50 - 06:50] pessoal
[06:50 - 06:52] ele vai criar um lixinho
[06:52 - 06:53] no seu banco de dados
[06:53 - 06:53] vai criar um registro
[06:53 - 06:54] no seu banco de dados
[06:54 - 06:56] e o net
[06:56 - 06:58] ele vai limpar automaticamente
[06:58 - 06:59] mas isso aqui
[06:59 - 07:00] vai ocupar espaço
[07:00 - 07:00] vai acumulando
[07:00 - 07:01] ao longo do tempo
[07:01 - 07:01] ele vai limpando
[07:01 - 07:04] mas é muito importante ter
[07:04 - 07:04] pessoal
[07:04 - 07:05] é muito muito
[07:05 - 07:06] muito importante
[07:06 - 07:07] ter esse log aqui
[07:07 - 07:08] para que vocês acompanhem
[07:08 - 07:09] então
[07:09 - 07:10] coloca no espelho
[07:10 - 07:10] de vocês assim
[07:10 - 07:12] o que é manual
[07:12 - 07:13] eu estou vendo na hora
[07:13 - 07:15] o que é automático
[07:15 - 07:16] eu tenho que acompanhar
[07:16 - 07:17] então assim
[07:17 - 07:18] é importantíssimo
[07:18 - 07:18] pessoal
[07:18 - 07:19] porque não
[07:19 - 07:20] não dá para rodar
[07:20 - 07:20] um workflow
[07:20 - 07:21] e abandonar ele
[07:21 - 07:22] você tem que olhar
[07:22 - 07:23] infelizmente
[07:23 - 07:24] tem que olhar
[07:24 - 07:25] mas é muito melhor
[07:25 - 07:25] olhar
[07:25 - 07:27] você só vem aqui
[07:27 - 07:28] de novo
[07:28 - 07:28] põe a musiquinha
[07:28 - 07:29] eu ouço muito
[07:29 - 07:30] Rosas do Saron
[07:30 - 07:31] eu ponho lá
[07:31 - 07:32] o Rosas do Saron
[07:32 - 07:32] para me ouvir
[07:32 - 07:33] eu venho aqui
[07:33 - 07:34] aperto a execução
[07:34 - 07:34] eu tenho que abrir
[07:34 - 07:36] uns 50 workflows
[07:36 - 07:36] por dia
[07:36 - 07:38] mas eu abro
[07:38 - 07:39] eu vou lá e abro
[07:39 - 07:41] e aí você fica livre
[07:41 - 07:42] você fica muito mais
[07:42 - 07:43] muito mais solto
[07:43 - 07:44] para poder trabalhar
[07:44 - 07:45] você economiza muito tempo
[07:45 - 07:46] então é muito melhor
[07:46 - 07:47] a gente observar
[07:47 - 07:47] as coisas
[07:47 - 07:48] que a gente tem que manipular
[07:48 - 07:48] as coisas
[07:48 - 07:50] e isso aqui é um exemplo
[07:50 - 07:51] então essa abinha
[07:51 - 07:52] executions aqui
[07:52 - 07:53] eu estou dentro
[07:53 - 07:54] de um workflow
[07:54 - 07:56] então esse executions
[07:56 - 07:56] ele mostra
[07:56 - 07:57] só os dados
[07:57 - 07:58] desse workflow
[07:58 - 07:59] mas eu posso vir aqui
[07:59 - 08:00] na minha barra lateral
[08:00 - 08:02] e vai ter esse ícone
[08:02 - 08:02] aqui
[08:02 - 08:03] all executions
[08:03 - 08:04] aqui ele vai mostrar
[08:04 - 08:05] tudo para mim
[08:05 - 08:06] você pode vir aqui
[08:06 - 08:07] aplicar um filtro
[08:07 - 08:08] você pode escolher
[08:08 - 08:09] um workflow específico
[08:09 - 08:11] você pode rodar
[08:11 - 08:11] aqui algum
[08:11 - 08:12] que falhou
[08:12 - 08:13] então por exemplo
[08:13 - 08:14] esse aqui teve erro
[08:14 - 08:16] vamos ver ele
[08:16 - 08:17] opa
[08:17 - 08:17] aqui
[08:17 - 08:18] viu
[08:18 - 08:20] vamos ver ele
[08:20 - 08:22] está vermelhinho aqui
[08:22 - 08:22] esse aqui ele falhou
[08:22 - 08:24] é um exemplo
[08:24 - 08:25] de uma aula que a gente vai ter
[08:25 - 08:26] ele falhou
[08:26 - 08:27] então ele fica
[08:27 - 08:27] com esse file
[08:27 - 08:28] ele fica vermelhinho
[08:28 - 08:29] eu posso vir aqui
[08:29 - 08:30] dar um retrai nele
[08:30 - 08:31] para ele rodar de novo
[08:31 - 08:33] a gente vai ver mais para frente
[08:33 - 08:33] no curso de
[08:33 - 08:35] resolução dos problemas
[08:35 - 08:35] do NITN
[08:35 - 08:37] mas eu também
[08:37 - 08:38] tenho essa listagem global
[08:38 - 08:39] que eu posso vir aqui
[08:39 - 08:40] e filtrar
[08:40 - 08:41] esse auto refresh
[08:41 - 08:42] aqui
[08:42 - 08:43] ele também acontece
[08:43 - 08:44] quando você vê
[08:44 - 08:45] um workflow individualmente
[08:45 - 08:46] que conforme for chegando
[08:46 - 08:47] informação
[08:47 - 08:48] ele já vai automaticamente
[08:48 - 08:49] listando para você aqui
[08:49 - 08:50] ele fica em tempo real
[08:50 - 08:50] listando
[08:50 - 08:51] tá gente
[08:51 - 08:51] então
[08:51 - 08:52] é interessante
[08:52 - 08:53] é muito interessante
[08:53 - 08:55] de vocês fazerem
[08:55 - 08:56] esse
[08:56 - 08:58] fazerem essas
[08:58 - 09:00] essas observações
[09:00 - 09:00] aqui
[09:00 - 09:01] de vocês acompanharem
[09:01 - 09:02] esses workflows
[09:02 - 09:03] aqui
[09:03 - 09:04] isso aqui é muito importante
[09:04 - 09:05] a gente vai ver no curso também
[09:05 - 09:06] na aula de erro
[09:06 - 09:08] como é que vocês enviam
[09:08 - 09:09] notificação para vocês mesmo
[09:09 - 09:10] para que vocês possam
[09:10 - 09:11] acompanhar isso daí
[09:11 - 09:12] mas nada supera
[09:12 - 09:13] você vir aqui
[09:13 - 09:14] e bater o olho
[09:14 - 09:17] nos seus workflows e ver como é que está funcionando, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui eu fui rodando aqui o meu workflow nessa aula, só para poder gerar, na aula passada, só para poder gerar um histórico ali, mas em algum momento você tem que vir aqui e colocar o seu workflow em produção, então quer dizer o que?
quer dizer que você foi desenvolvendo o seu workflow, aí você fala, Luiz, beleza, rodei aqui, apertei o botãozinho, ele funcionou, mas agora eu preciso pôr ele para rodar de verdade
o N8N pessoal, ele tem o modo desenvolvimento, que é quando o seu workflow está aqui nativo, então ele vai funcionar quando eu aperto aqui
e ele tem o modo ativo aqui, que é o que a gente chama de modo produção, que é quando ele vai funcionar sozinho, vai funcionar conforme as coisas vão acontecer
dependendo do que? A gente já viu isso aqui no comecinho do curso, do seu trigger, o node manual, esse cara, essa setinha aqui, ele não permite que eu coloque um workflow em produção
então eu vou remover ele aqui, e eu vou usar algum outro qualquer aqui de exemplo, por exemplo, a webhook, a gente vai ter aqui o curso só de webhook
é só um exemplo para vocês vejam
o webhook é um trigger que permite que eu coloque ele em produção
então olha só, agora eu posso vir aqui e ativar o meu workflow
então agora
esse workflow está realmente funcionando no mundo real
eu não sei qual que é o trigger que vocês vão utilizar
a grande maioria vai usar o webhook
mas agora eu não vou mais apertar aqui
esse botão, se eu apertar esse botão ele roda
tranquilamente, mas agora algum outro sistema vai se comunicar com o meu webhook
e o workflow vai rodar sozinho
e como que você sabe que ele rodou sozinho?
porque você vai vir aqui em execuções
ele vai ter todo esse histórico
das execuções
pode ver pessoal, que essa marcaçãozinha que ele tem aqui
ele fala que é uma execução em teste
se eu for clicando aqui pessoal
eu vou poder puxar o histórico para trás
então hoje eu estava mexendo no workflow antes de gravar a aula
então hoje às 9h20 da manhã
ele rodou isso daqui
eu posso clicar aqui e ver quais são os dados que passou aqui
vamos supor que gerou algum erro
eu vou poder vir no node que gerou erro
eu vou poder clicar nele
e ver quais são os dados que estão nele
e qual foi o erro que deu
isso aqui pessoal é maravilhoso no NNHN
no mundo da integração
nesse universo da integração
que vocês estão entrando agora
um ponto muito importante
é a observabilidade
é você poder vir aqui e olhar
porque pessoal
está rodando sozinho
você não está vendo
você sabe
que eu sei
que se algum aluno comprar o curso agora
o Hotmart vai mandar para o meu NNHN
o meu NNHN vai rodar uma série de workflows ali
que vai liberar o acesso para ele
e tudo
eu acredito
que esteja funcionando
então se 100 alunos
comprarem o curso
vai rodar 100 vezes o meu workflow
mas eu não garanto pessoal
eu abro todos os dias
os meus principais workflows
eu venho aqui
e olha
tem algum vermelhinho
vai ficar um vermelhinho na frente
se ele der erro
ah não tem nenhum vermelhinho
significa que tudo rodou bonitinho
além disso pessoal
acontece
e assim
eu trabalhei muito tempo
com site
já contei para vocês
que eu trabalhei muito com site
e na época
a gente faz a integração
de webhook
webhook ele existe há muito tempo
muito antes de existir
esses sistemas
que trabalham bonitinho com ele
e um dos problemas pessoal
é que o webhook mudava
o marvado lá e lá
e mudava o webhook
hoje
a programação evoluiu
eu tenho
versionamento de API
eu tenho uma série
de técnicas
hoje
que a gente não tinha lá atrás
então eu estava lá
recebendo
um webhook
lá da monetize
que eu usava
muito tempo atrás
edus
muito tempo atrás
e os caras mudavam
o payload
eles mudavam
o nome do campo
eles mudavam
alguns campos
então eu montava
um script em PHP
que recebia esses dados
e o script em PHP
dava erro
porque mudou os dados
que estavam entrando ali
eu esperava uma informação
e está chegando outra
para mim agora
pessoal
quando que eu descobria
que tinha erro
quando o cliente reclamava
pô Luiz
não está entrando pedido
aqui na loja
mas está rodando
aí você ia lá
até que você descobria
lá que o bonito
mudou
o payload da informação
por quê?
porque eu não tinha
essa tela aqui pessoal
cada uma das execuções
Luiz
rodou 100 mil vezes
boa sorte
mas você vai conseguir
olhar os 100 mil aqui
você vai clicar
um por um deles
e aqui pessoal
está falando aqui
rodou
dia 19 de fevereiro
às 11h26
e durou
0
durou 3 segundos
0.3 segundos
então você sabe
quanto tempo demorou
e que hora que ele rodou
e se rodou com sucesso
ou não foi com sucesso
é o verdinho
e o vermelhinho
então isso aqui pessoal
é maravilhoso
para a gente poder utilizar
é essa observabilidade
que é você poder
acompanhar as coisas
as coisas que não são manuais
você faz
as coisas que são automáticas
você acompanha
tá gente
então é muito importante
muito muito importante
é igual descer a serra
no carro automático
você põe no drive
você vai parar onde
se você descer a serra
no carro automático
você vai parar
na primeira ribanceira
que você achar
por quê?
porque ele está no automático
ele quer acelerar
o carro quer andar
o carro já é acelerado
se você não acelerar ele
ele já anda sozinho
então ele só vai embora
você tem que fazer o quê?
você tem que colocar
no modo manual
você puxa a alavanquinha
para o lado ali
aí você vê que margem
que você está
aí você consegue controlar
aumentar ou diminuir
é a mesma coisa aqui pessoal
quando voltar no manual
você sabe o que está acontecendo
você está ali fazendo
então imagina que
por exemplo
toda vez que eu for
eu vou sincronizar
os pedidos do Hotmart
com a Promove Web
então o Luizão
tem que vir aqui
10 vezes por dia
e apertar esse botão aqui
isso não é vida pessoal
isso não existe
então você vai fazer o quê?
ele vai funcionar no automático
pingou o aluno lá
recebi aqui
joguei no sistema
mas
eu tenho que olhar aqui
e acompanhar
então eu falei para vocês
que é isso aqui
é esse cara aqui
que é salvar a execução
com sucesso
então rodou com sucesso
está salvando
eu
por um tempo
eu deixo rodando
isso aqui umas duas semanas
pelo menos
quando eu faço
uma integração com o cliente
quando eu monto
alguma coisa minha
mas cada vez que você apertar
esse botão aqui
pessoal
ele vai criar um lixinho
no seu banco de dados
vai criar um registro
no seu banco de dados
e o net
ele vai limpar automaticamente
mas isso aqui
vai ocupar espaço
vai acumulando
ao longo do tempo
ele vai limpando
mas é muito importante ter
pessoal
é muito muito
muito importante
ter esse log aqui
para que vocês acompanhem
então
coloca no espelho
de vocês assim
o que é manual
eu estou vendo na hora
o que é automático
eu tenho que acompanhar
então assim
é importantíssimo
pessoal
porque não
não dá para rodar
um workflow
e abandonar ele
você tem que olhar
infelizmente
tem que olhar
mas é muito melhor
olhar
você só vem aqui
de novo
põe a musiquinha
eu ouço muito
Rosas do Saron
eu ponho lá
o Rosas do Saron
para me ouvir
eu venho aqui
aperto a execução
eu tenho que abrir
uns 50 workflows
por dia
mas eu abro
eu vou lá e abro
e aí você fica livre
você fica muito mais
muito mais solto
para poder trabalhar
você economiza muito tempo
então é muito melhor
a gente observar
as coisas
que a gente tem que manipular
as coisas
e isso aqui é um exemplo
então essa abinha
executions aqui
eu estou dentro
de um workflow
então esse executions
ele mostra
só os dados
desse workflow
mas eu posso vir aqui
na minha barra lateral
e vai ter esse ícone
aqui
all executions
aqui ele vai mostrar
tudo para mim
você pode vir aqui
aplicar um filtro
você pode escolher
um workflow específico
você pode rodar
aqui algum
que falhou
então por exemplo
esse aqui teve erro
vamos ver ele
opa
aqui
viu
vamos ver ele
está vermelhinho aqui
esse aqui ele falhou
é um exemplo
de uma aula que a gente vai ter
ele falhou
então ele fica
com esse file
ele fica vermelhinho
eu posso vir aqui
dar um retrai nele
para ele rodar de novo
a gente vai ver mais para frente
no curso de
resolução dos problemas
do NITN
mas eu também
tenho essa listagem global
que eu posso vir aqui
e filtrar
esse auto refresh
aqui
ele também acontece
quando você vê
um workflow individualmente
que conforme for chegando
informação
ele já vai automaticamente
listando para você aqui
ele fica em tempo real
listando
tá gente
então
é interessante
é muito interessante
de vocês fazerem
esse
fazerem essas
essas observações
aqui
de vocês acompanharem
esses workflows
aqui
isso aqui é muito importante
a gente vai ver no curso também
na aula de erro
como é que vocês enviam
notificação para vocês mesmo
para que vocês possam
acompanhar isso daí
mas nada supera
você vir aqui
e bater o olho
nos seus workflows e ver como é que está funcionando, tá bom?
