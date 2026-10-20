---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F187"
message_id: 189
tamanho_mb: 85.32
atualizado: 2026-10-19
---

# #F187 47. Agendamento de Workflows com Schedule

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `85.32 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, o modo, eu acho que o mais comum para vocês trabalharem aí com o pooling é vocês utilizarem aqui essa opção de schedule, tá?
[00:19 - 00:29] Antigamente no N8N esse node era o Chrome, mas o Chrome, pessoal, é um termo muito técnico, né? O Chrome é um serviço do Linux que roda de tempos em tempos, né?
[00:29 - 00:33] Então eu acho que o schedule ficou o nome mais legal para esse node aqui, né?
[00:34 - 00:35] Um agendamento, né?
[00:36 - 00:39] Então esse cara aqui é o responsável geralmente por fazer o pooling para vocês aí
[00:39 - 00:45] Não é um node difícil, tá gente? Não é um node complexo de aprender, não é difícil de aprender ele, tá?
[00:45 - 00:49] Tenho certeza que vocês vão tirar de letra aí como que ele funciona, mas basicamente é o seguinte, ó
[00:49 - 00:52] Tem duas maneiras de operar ele, tá?
[00:52 - 00:58] Vocês vão poder operar ele através do que ele oferece para vocês aqui de opção, né?
[00:59 - 01:06] Intervalos de agendamento e tem um segundo modo de utilizar eles que é você utilizar mesmo aqui a sintaxe do Chrome
[01:06 - 01:10] Na próxima aula eu vou falar com vocês especificamente sobre isso daqui
[01:10 - 01:14] Mas basicamente, pessoal, quando vocês colocam esse node schedule aqui
[01:14 - 01:19] A primeira coisa que vocês têm que fazer é vir aqui nas configurações do N8N, nos settings, ó
[01:19 - 01:24] Desse workflow aqui e definir para ele qual que vai ser o time zone dele, tá?
[01:24 - 01:27] Então eu estou em São Paulo, eu vou colocar aqui como São Paulo
[01:27 - 01:30] Porque senão, pessoal, vocês vão mandar ele rodar uma hora da manhã
[01:30 - 01:34] Ele vai rodar uma hora da manhã em algum lugar por aí, não vai ser uma hora da manhã aqui de São Paulo
[01:34 - 01:37] Então eu tenho que vir aqui e definir
[01:37 - 01:41] O N8N vai sempre respeitar o que vocês definem no workflow
[01:41 - 01:46] Aqui no curso da Promoveb, no nosso curso de instalação, tanto no instalador quanto no Docker
[01:46 - 01:50] Já vem definido por padrão no sistema o horário de São Paulo, tá bom?
[01:51 - 01:54] Esse meu N8N aqui, ele é um N8N bem genérico mesmo
[01:54 - 02:00] Que é para mostrar para vocês ele errado, para que vocês possam arrumar, tá bom?
[02:00 - 02:04] Então vai usar o node schedule, primeira ação, pessoal
[02:04 - 02:05] Configurar o time zone
[02:05 - 02:07] Luiz, eu tenho um cliente que mora no norte
[02:07 - 02:09] E lá é outro fuso horário
[02:09 - 02:10] Eu acho que aqui em São Paulo é menos 3, né?
[02:10 - 02:12] E acho que em Maceió é menos 2
[02:12 - 02:14] Fortaleza, não sei
[02:14 - 02:17] Eu sei que no Brasil aqui a gente tem uns 2 ou 3 fuso horários, né?
[02:18 - 02:19] Pessoal, já cansei de ver problema com isso daí
[02:19 - 02:22] Do cara arrumar para o fuso horário dele
[02:22 - 02:23] E falar assim
[02:23 - 02:24] Luiz, aqui para mim é 9h da manhã
[02:24 - 02:26] Mas para o cliente lá saindo no horário errado
[02:26 - 02:29] Então, pessoal, vai construir um workflow para alguém
[02:29 - 02:33] E esse workflow, ele é voltado para data e hora
[02:33 - 02:35] Ele é um pooling aqui para data e hora
[02:35 - 02:37] Pergunta para o pessoal onde ela mora, qual é o fuso horário dela, tá?
[02:38 - 02:42] Porque isso aqui, pessoal, é campeão de tickets no suporte
[02:42 - 02:43] Esse cara aqui, tá bom?
[02:44 - 02:47] Uma vez que você definiu aqui, pessoal, esse schedule
[02:47 - 02:48] Vocês vão vir aqui, ó
[02:48 - 02:49] Eu vou apagar o que ele tem aqui, né?
[02:49 - 02:51] Que são os trigger rules aqui, ó
[02:51 - 02:55] Que é onde você vai definir quais são as regras que você quer
[02:55 - 02:57] Para que ele funcione
[02:57 - 02:59] O padrão dele, pessoal, é vir assim, ó
[02:59 - 03:00] Todo dia
[03:00 - 03:02] Então, o intervalo
[03:02 - 03:03] Dias
[03:03 - 03:07] Dias entre os intervalos de dia
[03:07 - 03:07] 1
[03:07 - 03:09] Então, aqui eu estou informando o seguinte para ele
[03:09 - 03:14] Ele é diário e eu quero que ele rode no intervalo de um dia
[03:14 - 03:15] Ou seja, todo dia
[03:15 - 03:15] Ou seja, todo dia
[03:15 - 03:17] Então, eu estou usando o intervalo de dias
[03:17 - 03:18] Então, ele vai rodar todo dia
[03:18 - 03:19] Que hora?
[03:20 - 03:20] Meia-noite
[03:20 - 03:22] E que minuto?
[03:22 - 03:23] Zero minuto
[03:23 - 03:25] Então, esse workflow aqui
[03:25 - 03:26] Se eu venho aqui nele agora
[03:26 - 03:28] E ativo ele
[03:28 - 03:29] Ativei ele
[03:29 - 03:31] Quando for meia-noite
[03:31 - 03:31] Agora
[03:31 - 03:33] Vai chegar esse dia aqui
[03:33 - 03:34] Vai chegar 11h59
[03:34 - 03:35] Quando for meia-noite
[03:35 - 03:36] Ele vai funcionar
[03:36 - 03:37] Tá bom?
[03:37 - 03:39] Meia-noite aqui do meu fuso horário de São Paulo
[03:39 - 03:39] Tá?
[03:40 - 03:41] Então, pessoal
[03:41 - 03:43] Uma regrinha básica também para vocês
[03:43 - 03:44] É evitar ao máximo
[03:44 - 03:46] Colocar aí
[03:46 - 03:47] Vários workflows
[03:47 - 03:48] Rodando no mesmo momento
[03:48 - 03:50] Caso vocês tenham muitos triggers
[03:50 - 03:52] Aí de schedule
[03:52 - 03:52] Tá bom?
[03:52 - 03:53] Então, Luiz
[03:53 - 03:54] Eu tenho aqui 5 workflows
[03:54 - 03:57] Não coloca eles para rodar no mesmo minuto, pessoal
[03:57 - 03:58] Vem aqui
[03:58 - 04:00] Dá um intervalo de 5 minutos para ele
[04:00 - 04:01] Então, ó
[04:01 - 04:02] Esse aqui roda meia-noite
[04:02 - 04:04] O outro vai rodar meia-noite 5
[04:04 - 04:06] O outro vai rodar meia-noite 10
[04:06 - 04:07] O outro vai rodar meia-noite 15
[04:07 - 04:09] Então, pelo menos você sabe
[04:09 - 04:10] Que todos vão rodar meia-noite
[04:10 - 04:12] Mas não vão rodar junto
[04:12 - 04:13] Para não sobrecarregar
[04:13 - 04:14] O seu NHN
[04:14 - 04:15] Tá, pessoal?
[04:15 - 04:16] Então, eu acho que é importante
[04:16 - 04:17] Falar isso
[04:17 - 04:18] Outro ponto, pessoal
[04:18 - 04:20] Além desse trabalho de dias
[04:20 - 04:20] Você pode vir aqui e falar
[04:20 - 04:21] Ah, não, Luiz
[04:21 - 04:22] Eu quero que ele rode
[04:22 - 04:23] Às 8 horas da manhã
[04:23 - 04:25] 8 e 15
[04:25 - 04:27] Então, quando for 8 e 15
[04:27 - 04:28] No intervalo de dia
[04:28 - 04:30] Um dia é entre uma execução e outra
[04:30 - 04:31] Ou seja, ele é diário
[04:31 - 04:33] Às 8 a.m, né?
[04:33 - 04:34] Às 8 da manhã
[04:34 - 04:36] Quando chegar às 8 e 15
[04:36 - 04:38] Esse workflow aqui
[04:38 - 04:40] Ele vai ser executado
[04:40 - 04:40] Tá bom?
[04:41 - 04:41] Então, pessoal
[04:41 - 04:42] Acho que é importante
[04:42 - 04:44] Definir bem isso
[04:44 - 04:46] Agora que eu estou gravando aqui a aula
[04:46 - 04:49] São 2 e 37
[04:49 - 04:51] Então, eu vou pôr aqui 2 e 40
[04:51 - 04:52] Só para exemplificar para vocês
[04:52 - 04:53] Tá bom?
[04:53 - 04:55] Eu recomendo, pessoal
[04:55 - 04:56] Não é obrigatório
[04:56 - 04:57] Mas é uma recomendação
[04:57 - 04:59] Sempre que vocês mudarem aqui
[04:59 - 05:02] Vocês vêm aqui e desabilita e habilita de novo
[05:02 - 05:03] Então, ah, Luiz
[05:03 - 05:04] Eu mudei o horário do meu Chrome
[05:04 - 05:06] Desabilita e habilita de novo
[05:06 - 05:07] Por quê?
[05:07 - 05:07] Porque, pessoal?
[05:07 - 05:09] Eu já conversei com vocês
[05:09 - 05:11] Na aula de escalabilidade
[05:11 - 05:14] E também já conversei com vocês em outros momentos aqui
[05:14 - 05:16] Que o NHN tem um TIC
[05:16 - 05:18] É um sistema interno dele
[05:18 - 05:19] Uma rotina interna dele
[05:19 - 05:21] Que é o que vai ativar aqui
[05:21 - 05:22] O Node Wait
[05:22 - 05:24] Então, quando vocês colocarem o Node Wait
[05:24 - 05:25] Esse Node Wait
[05:25 - 05:26] Vai ter um intervalo
[05:26 - 05:28] Que ele vai pausar o Workflow
[05:28 - 05:29] Esse TIC
[05:29 - 05:30] É o que vai ficar verificando
[05:30 - 05:32] E esse TIC roda no editor
[05:32 - 05:34] E o Node Schedule também
[05:34 - 05:36] Esse Node aqui, pessoal
[05:36 - 05:37] Ele roda no editor
[05:37 - 05:39] Esse Node, né?
[05:39 - 05:41] O restante do seu Workflow
[05:41 - 05:44] Vai rodar lá nos Worker do NHN
[05:44 - 05:45] Mas esse cara aqui
[05:45 - 05:47] Ele roda no seu editor
[05:47 - 05:50] Se você remover o serviço do editor do seu NHN
[05:50 - 05:52] Os seus Schedules param de funcionar
[05:52 - 05:52] Tá bom?
[05:53 - 05:53] Por quê?
[05:53 - 05:53] Porque o seu Node
[05:53 - 05:54] O seu editor
[05:54 - 05:56] Você vai ter sempre um item só
[05:56 - 05:58] E o TIC dele não pode repetir
[05:58 - 06:00] Geralmente eu não posso escalar
[06:00 - 06:02] Eu não posso criar réplicas
[06:02 - 06:03] Do editor do NHN
[06:03 - 06:05] Porque vai atrapalhar o TIC
[06:05 - 06:06] Cada réplica vai ter o seu TIC
[06:06 - 06:08] Então em algum momento
[06:08 - 06:10] Ele vai rodar várias vezes
[06:10 - 06:10] O mesmo Workflow
[06:10 - 06:11] Porque cada um deles
[06:11 - 06:12] Tem o próprio TIC
[06:12 - 06:13] Tá bom?
[06:13 - 06:15] Então é uma rotina interna do NHN
[06:15 - 06:17] Que fica ali segundo a segundo
[06:17 - 06:18] Verificando as coisas, tá?
[06:19 - 06:21] E é ele que vai startar
[06:21 - 06:22] O seu Trigger aqui, tá?
[06:23 - 06:25] Então quando você habilita
[06:25 - 06:25] E desabilita o Workflow
[06:25 - 06:27] Você reinicia esse TIC
[06:27 - 06:29] Desse Workflow aqui
[06:29 - 06:30] Por isso eu gosto de fazer isso, tá?
[06:30 - 06:31] Não é obrigatório
[06:31 - 06:32] Mas eu acho que seria
[06:32 - 06:33] Uma boa prática
[06:33 - 06:34] Vocês fazerem isso daí
[06:34 - 06:35] Luiz, eu posso vir aqui
[06:35 - 06:37] E adicionar mais regras?
[06:37 - 06:38] Eu quero que ele rode as duas
[06:38 - 06:40] E quero que ele rode as três também
[06:40 - 06:42] Pode, ó
[06:42 - 06:43] Ele é diário
[06:43 - 06:44] Um dia
[06:44 - 06:46] Entre uma execução e outra
[06:46 - 06:48] Aqui então ele vai ser
[06:48 - 06:49] As três pm
[06:49 - 06:51] As três e quinze pm
[06:51 - 06:54] Luiz, tem que rodar sempre as três e quinze?
[06:54 - 06:55] Não, pessoal
[06:55 - 06:56] Você pode rodar ele as duas e quarenta
[06:56 - 06:57] As três e quinze
[06:57 - 06:59] As cinco e vinte
[06:59 - 07:00] Você pode colocar ele
[07:00 - 07:01] Você pode vir aqui
[07:01 - 07:02] Adicionar várias regras
[07:02 - 07:04] Então quando chegar as duas e quarenta
[07:04 - 07:04] Ele vai rodar
[07:04 - 07:06] Quando chegar as três e quinze
[07:06 - 07:07] Ele vai rodar
[07:07 - 07:08] E você vai vir aqui
[07:08 - 07:09] E vai adicionar mais regras
[07:09 - 07:12] Também pode vir aqui, pessoal
[07:12 - 07:13] E fazer um mistão de regras, tá?
[07:14 - 07:14] Então, por exemplo
[07:14 - 07:15] Esse meu aqui
[07:15 - 07:17] Ele vai rodar as duas e quarenta
[07:17 - 07:19] Mas eu poderia vir aqui, ó
[07:19 - 07:21] E colocar para rodar também ele
[07:21 - 07:24] De hora em hora
[07:24 - 07:24] Tá bom?
[07:24 - 07:27] Então ele vai rodar as duas e quarenta
[07:27 - 07:29] Mas ele vai rodar também de hora em hora
[07:29 - 07:30] Quando no intervalo de uma hora
[07:30 - 07:32] Entre uma execução e outra
[07:32 - 07:33] No minuto quinze
[07:33 - 07:34] Tá bom?
[07:34 - 07:36] Então ele vai rodar as duas e quinze
[07:36 - 07:37] Três e quinze
[07:37 - 07:38] Quatro e quinze
[07:38 - 07:39] Cinco e quinze
[07:39 - 07:40] Vai rodar uma e quinze
[07:40 - 07:42] Só que também vai rodar as duas e quarenta
[07:42 - 07:44] Que eu coloquei essa regrinha a mais também
[07:44 - 07:45] Então ele vai rodar
[07:45 - 07:46] Ele vai seguir essa regra de baixo
[07:46 - 07:47] E também vai seguir
[07:47 - 07:49] Essa regra de cima
[07:49 - 07:50] Não tem, pessoal
[07:50 - 07:51] Um limite mínimo
[07:51 - 07:53] Não tem um certo ou errado aqui
[07:53 - 07:54] Isso
[07:54 - 07:55] O certo aqui
[07:55 - 07:56] É ele resolver o seu problema
[07:56 - 07:58] Então se o seu problema, pessoal
[07:58 - 07:59] É que ele
[07:59 - 08:02] Funciona
[08:02 - 08:02] Olha lá, pessoal
[08:02 - 08:02] Aqui, ó
[08:02 - 08:04] Já é duas e quarenta, né?
[08:04 - 08:06] Ele não tem a marcaçãozinha
[08:06 - 08:07] Aqui de teste
[08:07 - 08:08] Então ele rodou mesmo
[08:08 - 08:08] Em produção
[08:08 - 08:09] Porque eu marquei
[08:09 - 08:10] O fuso horário correto lá
[08:10 - 08:12] Então ele respeitou
[08:12 - 08:12] Aqui, ó
[08:12 - 08:14] Duas e quarenta, zero, zero
[08:14 - 08:15] Olha como é que o ticket do Unity
[08:15 - 08:16] Ele é muito bom
[08:16 - 08:17] Ele roda segundo a segundo
[08:17 - 08:18] Quando foi
[08:18 - 08:19] Duas e quarenta e zero
[08:19 - 08:20] Ele rodou
[08:20 - 08:21] Então ele vai iniciar
[08:21 - 08:22] Esse workflow aqui
[08:22 - 08:23] Então, pessoal
[08:23 - 08:24] O certo ou errado ali
[08:24 - 08:25] É ele resolver o seu problema
[08:25 - 08:28] Eu tenho situações aqui, pessoal
[08:28 - 08:29] Onde eu verifico
[08:29 - 08:30] Eu recebo o webhook
[08:30 - 08:30] De vários sistemas
[08:30 - 08:32] Mas eu também vou lá
[08:32 - 08:33] E verifico informações
[08:33 - 08:34] Nas APIs
[08:34 - 08:36] Eu faço isso de hora em hora
[08:36 - 08:37] Por exemplo
[08:37 - 08:38] Vocês navegam
[08:38 - 08:39] No site
[08:39 - 08:39] No sistema
[08:39 - 08:40] Da Promovweb
[08:40 - 08:42] E a cada 15 minutos
[08:42 - 08:43] Eu verifico
[08:43 - 08:44] No meu banco de dados
[08:44 - 08:45] Para o meu web
[08:45 - 08:46] Se tem novos usuários
[08:46 - 08:47] Se tem novos leads
[08:47 - 08:48] Que se cadastraram
[08:48 - 08:49] Ali no modelo free
[08:49 - 08:50] Tá?
[08:50 - 08:51] E se tiver
[08:51 - 08:51] Eu já sincronizo
[08:51 - 08:52] Com o meu Maltic
[08:52 - 08:54] Sincronizo com o meu HubSpot
[08:54 - 08:55] Com o meu CRM
[08:55 - 08:56] Eu jogo numa planilha
[08:56 - 08:58] Que eu tenho de controle aqui
[08:58 - 08:58] Mando um e-mail
[08:58 - 08:59] De boas-vindas
[08:59 - 09:00] Então eu fico
[09:00 - 09:01] De tempos em tempos
[09:01 - 09:02] Verificando
[09:02 - 09:03] Informação
[09:03 - 09:04] Luiz
[09:04 - 09:05] Tem um limite mínimo?
[09:05 - 09:06] Eu acho que não, pessoal
[09:06 - 09:09] A regra principal é assim
[09:09 - 09:10] É não sobrecarregar
[09:10 - 09:12] Eu tive um professor
[09:12 - 09:13] Olha, pessoal
[09:13 - 09:14] A gente tinha
[09:14 - 09:15] Antes de existir
[09:15 - 09:16] Eu fiz faculdade
[09:16 - 09:17] Antes de existir o webhook
[09:17 - 09:19] A gente só tinha pulling
[09:19 - 09:20] Então a gente tinha
[09:20 - 09:21] Várias técnicas de pulling
[09:21 - 09:22] Que a gente aprendia
[09:22 - 09:23] Eu tinha um professor
[09:23 - 09:24] Que falava assim
[09:24 - 09:25] O professor Igor
[09:25 - 09:26] Não esqueça dele
[09:26 - 09:27] Ele falava assim
[09:27 - 09:30] O melhor intervalo
[09:30 - 09:30] Você tem que pensar
[09:30 - 09:31] Se fosse você ali
[09:31 - 09:33] Como que você se sentiria
[09:33 - 09:34] Se ficasse alguém
[09:34 - 09:35] Aqui do seu lado
[09:35 - 09:35] Assim ó
[09:35 - 09:36] Chegou?
[09:37 - 09:37] Chegou?
[09:37 - 09:38] O famoso burrinho do Shrek
[09:38 - 09:39] Chegou?
[09:40 - 09:40] Chegou?
[09:41 - 09:41] Então assim
[09:41 - 09:42] Não seja esse cara
[09:42 - 09:43] Com os sistemas também
[09:43 - 09:44] Tá, pessoal?
[09:44 - 09:45] Tem sistemas
[09:45 - 09:46] Que tem rate limit
[09:46 - 09:48] A gente já falou sobre isso
[09:48 - 09:50] Eles dão pra você
[09:50 - 09:51] Uma quantidade
[09:51 - 09:52] De informação
[09:52 - 09:53] Que você pode pesquisar
[09:53 - 09:54] Num intervalo de tempo
[09:54 - 09:55] É sempre bom
[09:55 - 09:56] Respeitar isso
[09:56 - 09:58] Caso você use um sistema
[09:58 - 09:58] Que tenha isso
[09:58 - 09:59] Tá bom?
[09:59 - 10:00] E evitar a sobrecarga
[10:00 - 10:01] Pessoal
[10:01 - 10:02] A sobrecarga
[10:02 - 10:03] É a quantidade
[10:03 - 10:04] De informações
[10:04 - 10:05] Que vocês processam
[10:05 - 10:07] Num intervalo de tempo
[10:07 - 10:08] Então eu vou dar um exemplo
[10:08 - 10:09] Pra vocês
[10:09 - 10:10] Eu vou no meu
[10:10 - 10:11] Hotmart
[10:11 - 10:11] Eu vou no meu
[10:11 - 10:12] Banco de dados
[10:12 - 10:12] Hoje
[10:12 - 10:14] Eu pesquiso em torno
[10:14 - 10:15] De 1200 usuários
[10:15 - 10:17] No meu banco de dados
[10:17 - 10:18] Eu faço isso
[10:18 - 10:19] De 15 em 15 minutos
[10:19 - 10:22] 1200 usuários
[10:22 - 10:23] Eu consigo processar
[10:23 - 10:24] Em 15 minutos
[10:24 - 10:25] Entendeu?
[10:25 - 10:26] Se eu tivesse
[10:26 - 10:27] 2000 usuários
[10:27 - 10:29] Talvez eu não conseguiria
[10:29 - 10:30] Processar em 15 minutos
[10:30 - 10:31] Aí eu ia
[10:31 - 10:32] Pôr uma sobrecarga
[10:32 - 10:33] No meu sistema
[10:33 - 10:34] Então é sempre bom
[10:34 - 10:35] Você pensar assim
[10:35 - 10:36] Eu estou puxando
[10:36 - 10:37] Informação suficiente
[10:37 - 10:38] E eu tenho
[10:38 - 10:40] Tempo suficiente
[10:40 - 10:41] Pra processar ela
[10:41 - 10:42] Até eu vir
[10:42 - 10:43] E buscar de novo
[10:43 - 10:44] Essa é a regra
[10:44 - 10:45] De ouro do pulling
[10:45 - 10:46] Tá pessoal?
[10:46 - 10:46] Então
[10:46 - 10:48] Em 10, 15 minutos
[10:48 - 10:49] Dá pra rodar
[10:49 - 10:49] 1200?
[10:50 - 10:50] Dá
[10:50 - 10:51] Então eu vou rodar
[10:51 - 10:51] 1200
[10:51 - 10:53] 1500 dá pra rodar
[10:53 - 10:54] Em 15 minutos?
[10:54 - 10:55] Não
[10:55 - 10:56] Eu preciso de 20 minutos
[10:56 - 10:57] Então você vai aumentar
[10:57 - 10:58] Aqui o seu intervalo
[10:58 - 10:59] Ou você vai diminuir
[10:59 - 11:00] A quantidade de informação
[11:00 - 11:01] Que você busca
[11:01 - 11:02] Então não tem certo
[11:02 - 11:03] Ou errado
[11:03 - 11:03] Mas tem essa regrinha
[11:03 - 11:04] De ouro
[11:04 - 11:04] Que é assim
[11:04 - 11:06] Busca o que você
[11:06 - 11:07] Consegue processar
[11:07 - 11:08] E se você está
[11:08 - 11:09] Criando aqui um intervalo
[11:09 - 11:10] Por exemplo
[11:10 - 11:10] Eu venho aqui
[11:10 - 11:11] Minutos
[11:11 - 11:12] Eu ponho aqui
[11:12 - 11:13] 15
[11:13 - 11:15] Então a cada 15 minutos
[11:15 - 11:16] Esse workflow
[11:16 - 11:17] Vai rodar
[11:17 - 11:18] Você vai conseguir
[11:18 - 11:19] Processar
[11:19 - 11:20] As informações
[11:20 - 11:21] Que você buscou
[11:21 - 11:22] Nesse intervalo
[11:22 - 11:23] De 15 minutos
[11:23 - 11:23] Luiz
[11:23 - 11:24] Consigo
[11:24 - 11:25] Porque ele roda
[11:25 - 11:26] Em 5 minutinhos
[11:26 - 11:27] Tudo
[11:27 - 11:27] Beleza
[11:27 - 11:27] Então
[11:27 - 11:29] Você vai rodar
[11:29 - 11:29] 5 minutinhos
[11:29 - 11:31] Vai ter um intervalo
[11:31 - 11:31] De 10
[11:31 - 11:32] Até que ele
[11:32 - 11:33] Roda de novo
[11:33 - 11:33] E assim vai
[11:33 - 11:35] Então fixa essa regra
[11:35 - 11:36] Põe no espelho
[11:36 - 11:37] Sendo banheiro
[11:37 - 11:39] Sempre buscar informações
[11:39 - 11:41] Que você consegue processar
[11:41 - 11:43] Então essa é a regrinha
[11:43 - 11:44] De ouro do pulling
[11:44 - 11:45] E esse node
[11:45 - 11:45] Aqui pessoal
[11:45 - 11:47] Ele é super simples
[11:47 - 11:48] Aqui vocês vão ter
[11:48 - 11:50] Praticamente todos os recursos
[11:50 - 11:51] Que vocês precisam
[11:51 - 11:52] Então olha só
[11:52 - 11:53] Segundos
[11:53 - 11:54] Eu posso vir aqui
[11:54 - 11:55] E pedir para ele
[11:55 - 11:55] Rodar
[11:55 - 11:57] Segundo a segundo
[11:57 - 11:58] Aí eu acho
[11:58 - 11:59] Um pouquinho demais
[11:59 - 12:00] Pessoal
[12:00 - 12:02] Rodar um node
[12:02 - 12:03] Rodar um workflow
[12:03 - 12:04] Segundo a segundo
[12:04 - 12:05] Não sei
[12:05 - 12:06] Eu não faria
[12:06 - 12:07] Eu não gosto
[12:07 - 12:07] De muita ideia não
[12:07 - 12:10] Mas pode vir
[12:10 - 12:10] Até para listar
[12:10 - 12:11] Que demora um pouquinho
[12:11 - 12:12] Então eu coloquei
[12:12 - 12:12] Ele para rodar
[12:12 - 12:13] Segundo a segunda
[12:13 - 12:13] Roda
[12:13 - 12:13] 28
[12:13 - 12:15] 29
[12:15 - 12:15] 30
[12:15 - 12:15] 31
[12:15 - 12:15] 32
[12:15 - 12:16] 33
[12:16 - 12:16] 34
[12:16 - 12:16] 56
[12:16 - 12:17] 37
[12:17 - 12:18] Ele chega
[12:18 - 12:18] A rodar
[12:18 - 12:19] Segundo a segundo
[12:19 - 12:20] O tique do net
[12:20 - 12:21] É bem poderoso
[12:21 - 12:22] Tá gente
[12:22 - 12:23] Mas não sei
[12:23 - 12:23] Se eu chegaria
[12:23 - 12:24] Nesse
[12:24 - 12:25] Nesse caso aqui
[12:25 - 12:27] Se você for rodar
[12:27 - 12:28] Algo em segundos
[12:28 - 12:29] Você tem que ter
[12:29 - 12:30] Uma infra muito boa
[12:30 - 12:31] Para poder aguentar
[12:31 - 12:32] Essa pancara de informação
[12:32 - 12:33] Tá bom
[12:33 - 12:34] Minutos
[12:34 - 12:35] Beleza
[12:35 - 12:35] Tá
[12:35 - 12:36] Pessoal
[12:36 - 12:36] Intervalo assim
[12:36 - 12:37] De minuto
[12:37 - 12:38] É claro que depende
[12:38 - 12:39] Muito da regra de negócio
[12:39 - 12:41] Mas 5 em 5 minutos
[12:41 - 12:42] É um bom intervalo
[12:42 - 12:43] 10 em 10 minutos
[12:43 - 12:44] É um bom intervalo
[12:44 - 12:44] Tá bom
[12:44 - 12:45] A não ser que realmente
[12:45 - 12:46] Você precise de algo
[12:46 - 12:47] De 1 em 1 minuto
[12:47 - 12:49] Mas é difícil também
[12:49 - 12:49] Hoje
[12:49 - 12:50] Hoje não é tão assim
[12:50 - 12:51] Também mais
[12:51 - 12:52] Horas
[12:52 - 12:52] Beleza
[12:52 - 12:53] O legal do hora
[12:53 - 12:54] Você pode colocar aqui
[12:54 - 12:56] Eu quero que ele rode
[12:56 - 12:57] No intervalo de 2 horas
[12:57 - 13:00] E rode no minuto 22
[13:00 - 13:02] Então a cada 2 horas
[13:02 - 13:03] Horas pares
[13:03 - 13:03] Por exemplo
[13:03 - 13:04] E vai rodar no minuto 22
[13:04 - 13:05] Tá bom
[13:05 - 13:06] Dias
[13:06 - 13:07] A mesma regra
[13:07 - 13:08] Você pode vir aqui
[13:08 - 13:09] E definir
[13:09 - 13:09] A quantidade
[13:09 - 13:11] O intervalo de dias
[13:11 - 13:12] De uma execução a outra
[13:12 - 13:13] Qual que é o horário
[13:13 - 13:14] Que você quer executar
[13:14 - 13:15] E qual que é o minuto
[13:15 - 13:17] Que você quer executar
[13:17 - 13:18] Semanas
[13:18 - 13:19] Intervalos
[13:19 - 13:20] Entre uma semana
[13:20 - 13:22] Você pode vir aqui
[13:22 - 13:24] E escolher os dias da semana
[13:24 - 13:25] Que você quer rodar
[13:25 - 13:26] Então só Luiz
[13:26 - 13:27] Eu queria rodar um workflow
[13:27 - 13:29] Segunda, quarta e sexta
[13:29 - 13:29] Então Monday
[13:29 - 13:30] Wednesday
[13:30 - 13:31] E Friday
[13:31 - 13:33] Então segunda e quarta e sexta
[13:33 - 13:34] As
[13:34 - 13:34] Sei lá
[13:34 - 13:37] 9h22 da manhã
[13:37 - 13:38] Então toda segunda e quarta e sexta
[13:38 - 13:39] As 9h22
[13:39 - 13:40] Esse workflow aqui
[13:40 - 13:41] Ele vai rodar
[13:41 - 13:41] Ele vai pegar lá
[13:41 - 13:42] Novos leads
[13:42 - 13:43] De algum sistema
[13:43 - 13:45] Vai mandar um bom dia
[13:45 - 13:45] Para ele
[13:45 - 13:46] Então eu vou
[13:46 - 13:48] Verificar uma sincronização
[13:48 - 13:49] De se foi bem feita
[13:49 - 13:50] Enfim
[13:50 - 13:51] Mas você consegue vir aqui
[13:51 - 13:52] E trabalhar também
[13:52 - 13:53] No intervalo de semanas
[13:53 - 13:53] Tá bom
[13:53 - 13:55] E meses
[13:55 - 13:56] Você pode colocar
[13:56 - 13:57] Um intervalo
[13:57 - 13:58] Dos meses
[13:58 - 14:00] O dia do mês
[14:00 - 14:01] Que você quer rodar
[14:01 - 14:03] Então aquele famoso item
[14:03 - 14:04] Que eu tenho aqui
[14:04 - 14:05] Na minha
[14:05 - 14:06] Na PowerDick
[14:06 - 14:06] Que é
[14:06 - 14:07] Todo dia 1
[14:07 - 14:09] Então todo dia 1
[14:09 - 14:09] Aqui
[14:09 - 14:12] É mensal
[14:12 - 14:13] O intervalo
[14:13 - 14:14] De um mês
[14:14 - 14:14] Entre um e outro
[14:14 - 14:16] No dia do mês 1
[14:16 - 14:18] Às 7h da manhã
[14:18 - 14:19] Às 7h exato da manhã
[14:19 - 14:21] Eu vou rodar aqui
[14:21 - 14:22] Todas as notinhas fiscais
[14:22 - 14:23] Que eu tenho que fazer nesse mês
[14:23 - 14:24] Eu já vou popular
[14:24 - 14:25] Um click up
[14:25 - 14:26] Aqui
[14:26 - 14:26] Que já me dá
[14:26 - 14:27] Assim
[14:27 - 14:28] Todo dia 1
[14:28 - 14:29] Eu alimento esse click up
[14:29 - 14:30] Com os dias corretos
[14:30 - 14:31] Que os clientes pedem
[14:31 - 14:32] Para receber a nota fiscal
[14:32 - 14:33] Para poder receber
[14:33 - 14:35] Ali a fatura deles
[14:35 - 14:35] Tá pessoal
[14:35 - 14:36] Então eu já tenho
[14:36 - 14:38] Uma planilha cadastrada
[14:38 - 14:38] Isso daí
[14:38 - 14:40] Todo dia 1
[14:40 - 14:41] Eu leio essa planilha
[14:41 - 14:41] E replico ela
[14:41 - 14:43] Lá no meu click up
[14:43 - 14:43] Para poder criar
[14:43 - 14:44] Já o mês inteiro
[14:44 - 14:45] Do financeiro ali
[14:45 - 14:46] De cobrança
[14:46 - 14:47] Então é legal pessoal
[14:47 - 14:48] Que vocês resolvem
[14:48 - 14:49] Vários problemas
[14:49 - 14:50] Com um node
[14:50 - 14:51] Bem simples
[14:51 - 14:51] Tá
[14:51 - 14:52] Se tiver alguma dúvida
[14:52 - 14:53] Pessoal
[14:53 - 14:54] É só chamar ali
[14:54 - 14:54] No discord
[14:54 - 14:55] Tá
[14:55 - 14:56] Mas a regra é
[14:56 - 14:56] Primeiro
[14:56 - 14:58] Configura o time zone
[14:58 - 14:58] Vem aqui
[14:58 - 14:59] E configura
[14:59 - 15:00] Os seus horários
[15:00 - 15:01] Os intervalos
[15:01 - 15:02] Lembrando sempre
[15:02 - 15:04] Que você pode vir aqui
[15:04 - 15:05] E colocar mais de um
[15:05 - 15:05] Você pode colocar
[15:05 - 15:06] Quanto você precisar aqui
[15:06 - 15:07] E o NHN
[15:07 - 15:08] Vai respeitar
[15:08 - 15:09] Todos esses intervalos
[15:09 - 15:11] Que vocês colocam
[15:11 - 15:12] E o legal também
[15:12 - 15:12] Aqui pessoal
[15:12 - 15:13] É que
[15:13 - 15:14] Quando ele roda
[15:14 - 15:15] Ele tem um payload
[15:15 - 15:15] Também
[15:15 - 15:16] Então ele mostra
[15:16 - 15:17] A hora
[15:17 - 15:18] O time stamp
[15:18 - 15:19] É a hora agora
[15:19 - 15:20] Ele rodou
[15:20 - 15:22] Nesse momento
[15:22 - 15:24] Isso aqui é muito legal
[15:24 - 15:25] Para você poder enviar
[15:25 - 15:26] Uma notificação
[15:26 - 15:29] A data de leitura
[15:29 - 15:30] Uma maneira
[15:30 - 15:31] Que você possa ler
[15:31 - 15:31] A data
[15:31 - 15:33] Então 22 de fevereiro de 2024
[15:33 - 15:35] 2h44 da tarde
[15:35 - 15:36] A hora
[15:36 - 15:37] Só a hora
[15:37 - 15:37] Separado
[15:37 - 15:38] Dia da semana
[15:38 - 15:38] O ano
[15:38 - 15:39] Mês
[15:39 - 15:39] O dia
[15:39 - 15:40] Hora
[15:40 - 15:40] Minuto
[15:40 - 15:40] Segundo
[15:40 - 15:41] Time zone
[15:41 - 15:43] Então tem bastante informação
[15:43 - 15:44] Aqui que você pode
[15:44 - 15:44] Em alguma situação
[15:44 - 15:46] Utilizar ao longo
[15:46 - 15:47] Do seu workflow
[15:47 - 15:47] Também
[15:47 - 15:48] Tá pessoal
[15:48 - 15:49] Então bem legal
[15:49 - 15:50] É um node simples
[15:50 - 15:51] Eu tenho certeza
[15:51 - 15:52] Que vai ajudar bastante
[15:52 - 15:52] Vocês aí

---

## 📄 Transcrição Integral Contínua

Pessoal, o modo, eu acho que o mais comum para vocês trabalharem aí com o pooling é vocês utilizarem aqui essa opção de schedule, tá?
Antigamente no N8N esse node era o Chrome, mas o Chrome, pessoal, é um termo muito técnico, né? O Chrome é um serviço do Linux que roda de tempos em tempos, né?
Então eu acho que o schedule ficou o nome mais legal para esse node aqui, né?
Um agendamento, né?
Então esse cara aqui é o responsável geralmente por fazer o pooling para vocês aí
Não é um node difícil, tá gente? Não é um node complexo de aprender, não é difícil de aprender ele, tá?
Tenho certeza que vocês vão tirar de letra aí como que ele funciona, mas basicamente é o seguinte, ó
Tem duas maneiras de operar ele, tá?
Vocês vão poder operar ele através do que ele oferece para vocês aqui de opção, né?
Intervalos de agendamento e tem um segundo modo de utilizar eles que é você utilizar mesmo aqui a sintaxe do Chrome
Na próxima aula eu vou falar com vocês especificamente sobre isso daqui
Mas basicamente, pessoal, quando vocês colocam esse node schedule aqui
A primeira coisa que vocês têm que fazer é vir aqui nas configurações do N8N, nos settings, ó
Desse workflow aqui e definir para ele qual que vai ser o time zone dele, tá?
Então eu estou em São Paulo, eu vou colocar aqui como São Paulo
Porque senão, pessoal, vocês vão mandar ele rodar uma hora da manhã
Ele vai rodar uma hora da manhã em algum lugar por aí, não vai ser uma hora da manhã aqui de São Paulo
Então eu tenho que vir aqui e definir
O N8N vai sempre respeitar o que vocês definem no workflow
Aqui no curso da Promoveb, no nosso curso de instalação, tanto no instalador quanto no Docker
Já vem definido por padrão no sistema o horário de São Paulo, tá bom?
Esse meu N8N aqui, ele é um N8N bem genérico mesmo
Que é para mostrar para vocês ele errado, para que vocês possam arrumar, tá bom?
Então vai usar o node schedule, primeira ação, pessoal
Configurar o time zone
Luiz, eu tenho um cliente que mora no norte
E lá é outro fuso horário
Eu acho que aqui em São Paulo é menos 3, né?
E acho que em Maceió é menos 2
Fortaleza, não sei
Eu sei que no Brasil aqui a gente tem uns 2 ou 3 fuso horários, né?
Pessoal, já cansei de ver problema com isso daí
Do cara arrumar para o fuso horário dele
E falar assim
Luiz, aqui para mim é 9h da manhã
Mas para o cliente lá saindo no horário errado
Então, pessoal, vai construir um workflow para alguém
E esse workflow, ele é voltado para data e hora
Ele é um pooling aqui para data e hora
Pergunta para o pessoal onde ela mora, qual é o fuso horário dela, tá?
Porque isso aqui, pessoal, é campeão de tickets no suporte
Esse cara aqui, tá bom?
Uma vez que você definiu aqui, pessoal, esse schedule
Vocês vão vir aqui, ó
Eu vou apagar o que ele tem aqui, né?
Que são os trigger rules aqui, ó
Que é onde você vai definir quais são as regras que você quer
Para que ele funcione
O padrão dele, pessoal, é vir assim, ó
Todo dia
Então, o intervalo
Dias
Dias entre os intervalos de dia
1
Então, aqui eu estou informando o seguinte para ele
Ele é diário e eu quero que ele rode no intervalo de um dia
Ou seja, todo dia
Ou seja, todo dia
Então, eu estou usando o intervalo de dias
Então, ele vai rodar todo dia
Que hora?
Meia-noite
E que minuto?
Zero minuto
Então, esse workflow aqui
Se eu venho aqui nele agora
E ativo ele
Ativei ele
Quando for meia-noite
Agora
Vai chegar esse dia aqui
Vai chegar 11h59
Quando for meia-noite
Ele vai funcionar
Tá bom?
Meia-noite aqui do meu fuso horário de São Paulo
Tá?
Então, pessoal
Uma regrinha básica também para vocês
É evitar ao máximo
Colocar aí
Vários workflows
Rodando no mesmo momento
Caso vocês tenham muitos triggers
Aí de schedule
Tá bom?
Então, Luiz
Eu tenho aqui 5 workflows
Não coloca eles para rodar no mesmo minuto, pessoal
Vem aqui
Dá um intervalo de 5 minutos para ele
Então, ó
Esse aqui roda meia-noite
O outro vai rodar meia-noite 5
O outro vai rodar meia-noite 10
O outro vai rodar meia-noite 15
Então, pelo menos você sabe
Que todos vão rodar meia-noite
Mas não vão rodar junto
Para não sobrecarregar
O seu NHN
Tá, pessoal?
Então, eu acho que é importante
Falar isso
Outro ponto, pessoal
Além desse trabalho de dias
Você pode vir aqui e falar
Ah, não, Luiz
Eu quero que ele rode
Às 8 horas da manhã
8 e 15
Então, quando for 8 e 15
No intervalo de dia
Um dia é entre uma execução e outra
Ou seja, ele é diário
Às 8 a.m, né?
Às 8 da manhã
Quando chegar às 8 e 15
Esse workflow aqui
Ele vai ser executado
Tá bom?
Então, pessoal
Acho que é importante
Definir bem isso
Agora que eu estou gravando aqui a aula
São 2 e 37
Então, eu vou pôr aqui 2 e 40
Só para exemplificar para vocês
Tá bom?
Eu recomendo, pessoal
Não é obrigatório
Mas é uma recomendação
Sempre que vocês mudarem aqui
Vocês vêm aqui e desabilita e habilita de novo
Então, ah, Luiz
Eu mudei o horário do meu Chrome
Desabilita e habilita de novo
Por quê?
Porque, pessoal?
Eu já conversei com vocês
Na aula de escalabilidade
E também já conversei com vocês em outros momentos aqui
Que o NHN tem um TIC
É um sistema interno dele
Uma rotina interna dele
Que é o que vai ativar aqui
O Node Wait
Então, quando vocês colocarem o Node Wait
Esse Node Wait
Vai ter um intervalo
Que ele vai pausar o Workflow
Esse TIC
É o que vai ficar verificando
E esse TIC roda no editor
E o Node Schedule também
Esse Node aqui, pessoal
Ele roda no editor
Esse Node, né?
O restante do seu Workflow
Vai rodar lá nos Worker do NHN
Mas esse cara aqui
Ele roda no seu editor
Se você remover o serviço do editor do seu NHN
Os seus Schedules param de funcionar
Tá bom?
Por quê?
Porque o seu Node
O seu editor
Você vai ter sempre um item só
E o TIC dele não pode repetir
Geralmente eu não posso escalar
Eu não posso criar réplicas
Do editor do NHN
Porque vai atrapalhar o TIC
Cada réplica vai ter o seu TIC
Então em algum momento
Ele vai rodar várias vezes
O mesmo Workflow
Porque cada um deles
Tem o próprio TIC
Tá bom?
Então é uma rotina interna do NHN
Que fica ali segundo a segundo
Verificando as coisas, tá?
E é ele que vai startar
O seu Trigger aqui, tá?
Então quando você habilita
E desabilita o Workflow
Você reinicia esse TIC
Desse Workflow aqui
Por isso eu gosto de fazer isso, tá?
Não é obrigatório
Mas eu acho que seria
Uma boa prática
Vocês fazerem isso daí
Luiz, eu posso vir aqui
E adicionar mais regras?
Eu quero que ele rode as duas
E quero que ele rode as três também
Pode, ó
Ele é diário
Um dia
Entre uma execução e outra
Aqui então ele vai ser
As três pm
As três e quinze pm
Luiz, tem que rodar sempre as três e quinze?
Não, pessoal
Você pode rodar ele as duas e quarenta
As três e quinze
As cinco e vinte
Você pode colocar ele
Você pode vir aqui
Adicionar várias regras
Então quando chegar as duas e quarenta
Ele vai rodar
Quando chegar as três e quinze
Ele vai rodar
E você vai vir aqui
E vai adicionar mais regras
Também pode vir aqui, pessoal
E fazer um mistão de regras, tá?
Então, por exemplo
Esse meu aqui
Ele vai rodar as duas e quarenta
Mas eu poderia vir aqui, ó
E colocar para rodar também ele
De hora em hora
Tá bom?
Então ele vai rodar as duas e quarenta
Mas ele vai rodar também de hora em hora
Quando no intervalo de uma hora
Entre uma execução e outra
No minuto quinze
Tá bom?
Então ele vai rodar as duas e quinze
Três e quinze
Quatro e quinze
Cinco e quinze
Vai rodar uma e quinze
Só que também vai rodar as duas e quarenta
Que eu coloquei essa regrinha a mais também
Então ele vai rodar
Ele vai seguir essa regra de baixo
E também vai seguir
Essa regra de cima
Não tem, pessoal
Um limite mínimo
Não tem um certo ou errado aqui
Isso
O certo aqui
É ele resolver o seu problema
Então se o seu problema, pessoal
É que ele
Funciona
Olha lá, pessoal
Aqui, ó
Já é duas e quarenta, né?
Ele não tem a marcaçãozinha
Aqui de teste
Então ele rodou mesmo
Em produção
Porque eu marquei
O fuso horário correto lá
Então ele respeitou
Aqui, ó
Duas e quarenta, zero, zero
Olha como é que o ticket do Unity
Ele é muito bom
Ele roda segundo a segundo
Quando foi
Duas e quarenta e zero
Ele rodou
Então ele vai iniciar
Esse workflow aqui
Então, pessoal
O certo ou errado ali
É ele resolver o seu problema
Eu tenho situações aqui, pessoal
Onde eu verifico
Eu recebo o webhook
De vários sistemas
Mas eu também vou lá
E verifico informações
Nas APIs
Eu faço isso de hora em hora
Por exemplo
Vocês navegam
No site
No sistema
Da Promovweb
E a cada 15 minutos
Eu verifico
No meu banco de dados
Para o meu web
Se tem novos usuários
Se tem novos leads
Que se cadastraram
Ali no modelo free
Tá?
E se tiver
Eu já sincronizo
Com o meu Maltic
Sincronizo com o meu HubSpot
Com o meu CRM
Eu jogo numa planilha
Que eu tenho de controle aqui
Mando um e-mail
De boas-vindas
Então eu fico
De tempos em tempos
Verificando
Informação
Luiz
Tem um limite mínimo?
Eu acho que não, pessoal
A regra principal é assim
É não sobrecarregar
Eu tive um professor
Olha, pessoal
A gente tinha
Antes de existir
Eu fiz faculdade
Antes de existir o webhook
A gente só tinha pulling
Então a gente tinha
Várias técnicas de pulling
Que a gente aprendia
Eu tinha um professor
Que falava assim
O professor Igor
Não esqueça dele
Ele falava assim
O melhor intervalo
Você tem que pensar
Se fosse você ali
Como que você se sentiria
Se ficasse alguém
Aqui do seu lado
Assim ó
Chegou?
Chegou?
O famoso burrinho do Shrek
Chegou?
Chegou?
Então assim
Não seja esse cara
Com os sistemas também
Tá, pessoal?
Tem sistemas
Que tem rate limit
A gente já falou sobre isso
Eles dão pra você
Uma quantidade
De informação
Que você pode pesquisar
Num intervalo de tempo
É sempre bom
Respeitar isso
Caso você use um sistema
Que tenha isso
Tá bom?
E evitar a sobrecarga
Pessoal
A sobrecarga
É a quantidade
De informações
Que vocês processam
Num intervalo de tempo
Então eu vou dar um exemplo
Pra vocês
Eu vou no meu
Hotmart
Eu vou no meu
Banco de dados
Hoje
Eu pesquiso em torno
De 1200 usuários
No meu banco de dados
Eu faço isso
De 15 em 15 minutos
1200 usuários
Eu consigo processar
Em 15 minutos
Entendeu?
Se eu tivesse
2000 usuários
Talvez eu não conseguiria
Processar em 15 minutos
Aí eu ia
Pôr uma sobrecarga
No meu sistema
Então é sempre bom
Você pensar assim
Eu estou puxando
Informação suficiente
E eu tenho
Tempo suficiente
Pra processar ela
Até eu vir
E buscar de novo
Essa é a regra
De ouro do pulling
Tá pessoal?
Então
Em 10, 15 minutos
Dá pra rodar
1200?
Dá
Então eu vou rodar
1200
1500 dá pra rodar
Em 15 minutos?
Não
Eu preciso de 20 minutos
Então você vai aumentar
Aqui o seu intervalo
Ou você vai diminuir
A quantidade de informação
Que você busca
Então não tem certo
Ou errado
Mas tem essa regrinha
De ouro
Que é assim
Busca o que você
Consegue processar
E se você está
Criando aqui um intervalo
Por exemplo
Eu venho aqui
Minutos
Eu ponho aqui
15
Então a cada 15 minutos
Esse workflow
Vai rodar
Você vai conseguir
Processar
As informações
Que você buscou
Nesse intervalo
De 15 minutos
Luiz
Consigo
Porque ele roda
Em 5 minutinhos
Tudo
Beleza
Então
Você vai rodar
5 minutinhos
Vai ter um intervalo
De 10
Até que ele
Roda de novo
E assim vai
Então fixa essa regra
Põe no espelho
Sendo banheiro
Sempre buscar informações
Que você consegue processar
Então essa é a regrinha
De ouro do pulling
E esse node
Aqui pessoal
Ele é super simples
Aqui vocês vão ter
Praticamente todos os recursos
Que vocês precisam
Então olha só
Segundos
Eu posso vir aqui
E pedir para ele
Rodar
Segundo a segundo
Aí eu acho
Um pouquinho demais
Pessoal
Rodar um node
Rodar um workflow
Segundo a segundo
Não sei
Eu não faria
Eu não gosto
De muita ideia não
Mas pode vir
Até para listar
Que demora um pouquinho
Então eu coloquei
Ele para rodar
Segundo a segunda
Roda
28
29
30
31
32
33
34
56
37
Ele chega
A rodar
Segundo a segundo
O tique do net
É bem poderoso
Tá gente
Mas não sei
Se eu chegaria
Nesse
Nesse caso aqui
Se você for rodar
Algo em segundos
Você tem que ter
Uma infra muito boa
Para poder aguentar
Essa pancara de informação
Tá bom
Minutos
Beleza
Tá
Pessoal
Intervalo assim
De minuto
É claro que depende
Muito da regra de negócio
Mas 5 em 5 minutos
É um bom intervalo
10 em 10 minutos
É um bom intervalo
Tá bom
A não ser que realmente
Você precise de algo
De 1 em 1 minuto
Mas é difícil também
Hoje
Hoje não é tão assim
Também mais
Horas
Beleza
O legal do hora
Você pode colocar aqui
Eu quero que ele rode
No intervalo de 2 horas
E rode no minuto 22
Então a cada 2 horas
Horas pares
Por exemplo
E vai rodar no minuto 22
Tá bom
Dias
A mesma regra
Você pode vir aqui
E definir
A quantidade
O intervalo de dias
De uma execução a outra
Qual que é o horário
Que você quer executar
E qual que é o minuto
Que você quer executar
Semanas
Intervalos
Entre uma semana
Você pode vir aqui
E escolher os dias da semana
Que você quer rodar
Então só Luiz
Eu queria rodar um workflow
Segunda, quarta e sexta
Então Monday
Wednesday
E Friday
Então segunda e quarta e sexta
As
Sei lá
9h22 da manhã
Então toda segunda e quarta e sexta
As 9h22
Esse workflow aqui
Ele vai rodar
Ele vai pegar lá
Novos leads
De algum sistema
Vai mandar um bom dia
Para ele
Então eu vou
Verificar uma sincronização
De se foi bem feita
Enfim
Mas você consegue vir aqui
E trabalhar também
No intervalo de semanas
Tá bom
E meses
Você pode colocar
Um intervalo
Dos meses
O dia do mês
Que você quer rodar
Então aquele famoso item
Que eu tenho aqui
Na minha
Na PowerDick
Que é
Todo dia 1
Então todo dia 1
Aqui
É mensal
O intervalo
De um mês
Entre um e outro
No dia do mês 1
Às 7h da manhã
Às 7h exato da manhã
Eu vou rodar aqui
Todas as notinhas fiscais
Que eu tenho que fazer nesse mês
Eu já vou popular
Um click up
Aqui
Que já me dá
Assim
Todo dia 1
Eu alimento esse click up
Com os dias corretos
Que os clientes pedem
Para receber a nota fiscal
Para poder receber
Ali a fatura deles
Tá pessoal
Então eu já tenho
Uma planilha cadastrada
Isso daí
Todo dia 1
Eu leio essa planilha
E replico ela
Lá no meu click up
Para poder criar
Já o mês inteiro
Do financeiro ali
De cobrança
Então é legal pessoal
Que vocês resolvem
Vários problemas
Com um node
Bem simples
Tá
Se tiver alguma dúvida
Pessoal
É só chamar ali
No discord
Tá
Mas a regra é
Primeiro
Configura o time zone
Vem aqui
E configura
Os seus horários
Os intervalos
Lembrando sempre
Que você pode vir aqui
E colocar mais de um
Você pode colocar
Quanto você precisar aqui
E o NHN
Vai respeitar
Todos esses intervalos
Que vocês colocam
E o legal também
Aqui pessoal
É que
Quando ele roda
Ele tem um payload
Também
Então ele mostra
A hora
O time stamp
É a hora agora
Ele rodou
Nesse momento
Isso aqui é muito legal
Para você poder enviar
Uma notificação
A data de leitura
Uma maneira
Que você possa ler
A data
Então 22 de fevereiro de 2024
2h44 da tarde
A hora
Só a hora
Separado
Dia da semana
O ano
Mês
O dia
Hora
Minuto
Segundo
Time zone
Então tem bastante informação
Aqui que você pode
Em alguma situação
Utilizar ao longo
Do seu workflow
Também
Tá pessoal
Então bem legal
É um node simples
Eu tenho certeza
Que vai ajudar bastante
Vocês aí
