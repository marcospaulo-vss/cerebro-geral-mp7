---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F380"
message_id: 382
tamanho_mb: 513.52
atualizado: 2026-10-19
---

# #F380 01. Fundamentos da Evolution API 2.0 - Visão Geral da Estrutura da Evolution API 2

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `513.52 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:06] É um papo, a gente bater papo para poder martirar na cabeça de vocês esses tópicos, até que vocês assimilem bem isso daí
[00:06 - 00:14] Pensar estrategicamente, tá? Tudo que for fácil, pessoal, na frente quebra, é assim, sempre foi assim, tudo vai ser assim
[00:14 - 00:19] Vocês têm que ir para o caminho que é mais seguro, mais estável, para que dê o menos trabalho para você
[00:19 - 00:24] E a gente ganha dinheiro em cima disso, enquanto menos a gente trabalha, né pessoal?
[00:24 - 00:28] Então aqui, pessoal, ó, pensar estrategicamente
[00:28 - 00:33] Aqui no curso, a gente vai usar um só, porque é um cenário simples que eu vou mostrar para vocês
[00:33 - 00:36] Mas, ó, Luiz, quero montar uma Evolution SaaS
[00:36 - 00:41] Beleza? Um Redis só para Evolution, um Postgre só para Evolution
[00:41 - 00:44] Luiz, eu vou ter um servidor, uma máquina dedicada
[00:44 - 00:46] Um para caro também
[00:46 - 00:51] Se você tem recurso, pessoal, se tem máquina disponível
[00:51 - 00:54] Separa mais as ferramentas
[00:54 - 00:56] Fica melhor, você fica mais independente
[00:56 - 00:57] Tá?
[00:58 - 01:01] Agora, se você tem menos recursos
[01:01 - 01:05] A máquina menor, pouca memória, pouca CPU
[01:05 - 01:07] Aí tudo bem você aglomerar mais
[01:07 - 01:11] Você compartilhar mais um Redis, um Postgreis entre as ferramentas
[01:11 - 01:13] A regra básica é essa
[01:13 - 01:15] É uma situação pequena? Usa um
[01:15 - 01:20] É uma situação que é grande ou pode ser grande? Usa mais
[01:20 - 01:22] É bem simples, pessoal, bem simples
[01:22 - 01:25] Banco não pode ser replicado
[01:25 - 01:27] Lá no curso do Docker vocês aprenderam a replicar sistema
[01:27 - 01:29] Banco não pode ser replicado
[01:29 - 01:32] Então eu tenho que realmente ter instalações independentes, tá?
[01:33 - 01:34] É bem simples a regrinha, tá, gente?
[01:34 - 01:37] Mas tenha isso em mente quando for pegar um cliente
[01:37 - 01:39] Na conversa, lá no briefing do cliente
[01:39 - 01:40] Já pergunta
[01:40 - 01:41] Ô fulano, ô José
[01:41 - 01:43] Você acha que vai
[01:43 - 01:45] Você acha que tem bastante mensagem no seu WhatsApp?
[01:46 - 01:46] Deixa eu dar uma olhadinha aí
[01:46 - 01:48] Você já viu lá?
[01:48 - 01:50] O cara tem 100, 200 mensagens por dia, pessoal?
[01:50 - 01:51] Você já falou
[01:51 - 01:53] Opa, eu já vou pegar uma maquinazinha com um pouco mais de memória
[01:53 - 01:56] Porque eu vou separar os heads aqui
[01:56 - 01:57] Cada um vai ter o seu
[01:57 - 01:58] Tá?
[01:59 - 02:00] Então acho que é importante, pessoal
[02:00 - 02:03] Vocês pensarem um pouco mais aqui
[02:03 - 02:05] Gastar um pouco mais de tempo aqui
[02:05 - 02:07] Porque vai ser um tempo muito bem investido
[02:07 - 02:09] Não diria nem gasto
[02:09 - 02:11] Vai ser um tempo muito bem investido, tá?
[02:12 - 02:12] E aqui, pessoal
[02:12 - 02:15] A gente fecha o que é obrigatório
[02:15 - 02:16] Então é obrigatório ter um heads
[02:16 - 02:18] É obrigatório ter um post-gree
[02:18 - 02:20] Esse cara aqui
[02:20 - 02:22] Já entra o que é opcional
[02:22 - 02:25] Eu pus como opcional, pessoal
[02:25 - 02:26] Porque ele realmente
[02:26 - 02:26] Vamos dizer assim
[02:26 - 02:27] Eu vou até
[02:27 - 02:29] Colocar ele pra baixo aqui, ó
[02:29 - 02:30] Eu fico tranquilo
[02:30 - 02:32] Que eu vou compartilhar o mapa com vocês, tá?
[02:32 - 02:33] Esse mapa mental com vocês aqui
[02:33 - 02:35] Mas é assim, pessoal
[02:35 - 02:35] Ele é opcional
[02:35 - 02:37] Aqui
[02:37 - 02:38] Porque realmente
[02:38 - 02:39] Eu posso viver
[02:39 - 02:41] Usar Evolution perfeitamente
[02:41 - 02:42] Nunca na minha vida
[02:42 - 02:43] Utilizar um webhook
[02:43 - 02:45] Utilizar nada desse tipo
[02:45 - 02:46] Ou um habit
[02:46 - 02:47] Ou uma fila
[02:47 - 02:50] Tudo bem eu trabalhar assim, né?
[02:50 - 02:52] Já no universo do NHN
[02:52 - 02:53] A gente tem que ter
[02:53 - 02:54] Esse habit, pessoal
[02:54 - 02:56] Ele tá aqui muito mais
[02:56 - 02:56] Pelo NHN
[02:56 - 02:57] Que também tá aqui
[02:57 - 02:59] Do que pela Evolution
[02:59 - 03:01] Mas você pode conectar um habit
[03:01 - 03:02] Na Evolution
[03:02 - 03:05] Então se você precisa
[03:05 - 03:06] Por exemplo
[03:06 - 03:07] Conectar o WhatsApp
[03:07 - 03:08] Pra poder buscar estatística
[03:08 - 03:10] Maravilhoso, pessoal
[03:10 - 03:11] Pela Evolution
[03:11 - 03:13] Você recebe ali pelo habit
[03:13 - 03:14] Ou pelo webhook
[03:14 - 03:15] Quem tá online
[03:15 - 03:16] Quem escreveu
[03:16 - 03:17] Quem entrou
[03:17 - 03:18] Quem saiu de um grupo
[03:18 - 03:19] Quem entrou num grupo
[03:19 - 03:20] Você sabe tudo
[03:20 - 03:21] Se a pessoa mandou áudio
[03:21 - 03:23] Se a pessoa respondeu
[03:23 - 03:24] Se a pessoa mandou
[03:24 - 03:24] Uma mensagem nova
[03:24 - 03:26] Você sabe tudo
[03:26 - 03:27] Se a pessoa falou
[03:27 - 03:28] Primeira vez com você
[03:28 - 03:30] Então tudo isso
[03:30 - 03:31] Pode virar estatística
[03:31 - 03:33] Você põe numa fila
[03:33 - 03:34] Pra poder processar
[03:34 - 03:34] Essa informação depois
[03:34 - 03:36] Então nesse cenário
[03:36 - 03:37] Eu acho ok
[03:37 - 03:38] Utilizar o habit
[03:38 - 03:40] Só que o habit
[03:40 - 03:40] Pessoal
[03:40 - 03:41] Ele já é um sistema
[03:41 - 03:42] Um pouco diferente
[03:42 - 03:43] Desses caras aqui
[03:43 - 03:46] Porque ele já é bruto mesmo
[03:46 - 03:47] O habit
[03:47 - 03:48] Aguenta uma carga enorme
[03:48 - 03:49] Gigante de trabalho
[03:49 - 03:50] Então
[03:50 - 03:53] Não precisaria ter um habit
[03:53 - 03:54] Pra cada
[03:54 - 03:55] Um habit só
[03:55 - 03:56] Dá conta
[03:56 - 03:58] De funcionar
[03:58 - 03:59] Até porque
[03:59 - 04:00] Dentro do habit
[04:00 - 04:02] Você tem um esquema
[04:02 - 04:03] De virtual hosts
[04:03 - 04:04] Você pode
[04:04 - 04:05] Dentro dele
[04:05 - 04:06] Logicamente
[04:06 - 04:07] De maneira lógica
[04:07 - 04:07] Quebrar
[04:07 - 04:09] A instalação em partes
[04:09 - 04:10] Então
[04:10 - 04:10] Aqui pessoal
[04:10 - 04:12] Poderia ter um habit só
[04:12 - 04:13] Então
[04:13 - 04:15] No curso
[04:15 - 04:15] A gente vai usar
[04:15 - 04:16] Eu tenho que mostrar
[04:16 - 04:17] Pra vocês
[04:17 - 04:18] Como é que funciona
[04:18 - 04:19] Mas já adianta pessoal
[04:19 - 04:20] Que ele é bem opcional mesmo
[04:20 - 04:22] É melhor
[04:22 - 04:23] Você pensar bem
[04:23 - 04:24] Antes de instalar ele
[04:24 - 04:24] Com o Evolution
[04:24 - 04:25] Por exemplo
[04:25 - 04:26] Porque pode ser
[04:26 - 04:26] Que você não use
[04:26 - 04:28] E já peguei
[04:28 - 04:29] Inúmeros casos
[04:29 - 04:29] De gente aqui
[04:29 - 04:31] Com problema no servidor
[04:31 - 04:32] Ocupando espaço
[04:32 - 04:33] Porque está usando o habit
[04:33 - 04:34] Está alimentando o habit
[04:34 - 04:35] Mas não usa pra nada
[04:35 - 04:37] Então
[04:37 - 04:38] Tem opção
[04:38 - 04:39] Que você vai utilizar
[04:39 - 04:40] Você tem que pensar
[04:40 - 04:42] Será que eu preciso?
[04:42 - 04:42] Preciso
[04:42 - 04:43] Então eu vou ensalar
[04:43 - 04:45] Não preciso
[04:45 - 04:46] A ferramenta funciona
[04:46 - 04:47] Normalmente
[04:47 - 04:47] Sem ele
[04:47 - 04:48] Tá
[04:48 - 04:49] E tem isso aqui pessoal
[04:49 - 04:50] Que é novo
[04:50 - 04:51] Isso aqui entrou na última versão
[04:51 - 04:53] Que é o Sentry
[04:53 - 04:54] Que é o seguinte pessoal
[04:54 - 04:55] Toda aplicação
[04:55 - 04:56] Toda
[04:56 - 04:57] Toda qualquer aplicação
[04:57 - 04:58] É
[04:58 - 05:00] É claro que no open source
[05:00 - 05:01] É mais difícil
[05:01 - 05:01] Tá
[05:01 - 05:02] Mas no mundo corporativo
[05:02 - 05:03] É 100% dos casos
[05:03 - 05:05] Você precisa
[05:05 - 05:06] Observar a aplicação
[05:06 - 05:08] Então até então
[05:08 - 05:10] Nesse nosso
[05:10 - 05:10] Open search
[05:10 - 05:11] De novo
[05:11 - 05:12] Ele peca muito nisso
[05:12 - 05:12] Mas até então
[05:12 - 05:14] Eu observo o servidor
[05:14 - 05:16] Então no curso
[05:16 - 05:16] Aqui tem um curso
[05:16 - 05:17] De monitoramento
[05:17 - 05:19] Você observa o servidor
[05:19 - 05:20] Você olha
[05:20 - 05:20] CPU
[05:20 - 05:21] Memória
[05:21 - 05:22] Disco
[05:22 - 05:23] Rede
[05:23 - 05:24] Você fica ali
[05:24 - 05:25] Monitorando o servidor
[05:25 - 05:26] Só que isso aí pessoal
[05:26 - 05:28] É pro cara da infra
[05:28 - 05:29] O cara da infra
[05:29 - 05:29] Tem que saber
[05:29 - 05:31] Essa casa
[05:31 - 05:32] Que eu montei
[05:32 - 05:34] Tá suportando as pessoas
[05:34 - 05:35] Que moram aqui
[05:35 - 05:36] Então esse cara
[05:36 - 05:37] É assim
[05:37 - 05:39] Ele gerencia a infra
[05:39 - 05:39] Tá
[05:39 - 05:41] O centre
[05:41 - 05:43] Gerencia a aplicação
[05:43 - 05:44] É como se fosse
[05:44 - 05:45] Um médico
[05:45 - 05:46] Monitorando as pessoas
[05:46 - 05:47] Que moram naquela casa
[05:47 - 05:47] Então
[05:47 - 05:48] O cara da infra
[05:48 - 05:49] Tem que monitorar o prédio
[05:49 - 05:49] A casa
[05:49 - 05:51] E o médico
[05:51 - 05:51] Tem que vir aqui
[05:51 - 05:52] Monitorar as pessoas
[05:52 - 05:53] As pessoas
[05:53 - 05:54] Tem que viver bem
[05:54 - 05:56] E a casa
[05:56 - 05:57] Tem que comportar elas
[05:57 - 05:59] Então com o centre
[05:59 - 06:00] Eu consigo saber
[06:00 - 06:01] Né
[06:01 - 06:02] Os erros
[06:02 - 06:03] Da aplicação
[06:03 - 06:04] Ele envia lá
[06:04 - 06:05] Para o painel dele
[06:05 - 06:05] Que tem um painel
[06:05 - 06:06] Maravilhoso
[06:06 - 06:07] Com o IA
[06:07 - 06:08] A conta free dele
[06:08 - 06:10] Atende muito bem a gente
[06:10 - 06:12] Mas é para uma situação
[06:12 - 06:12] Pessoal
[06:12 - 06:13] Para quem realmente
[06:13 - 06:15] Quer acompanhar
[06:15 - 06:16] Fazer um pente fino
[06:16 - 06:16] Na aplicação
[06:16 - 06:18] Então sempre que der um erro
[06:18 - 06:19] Ele vai registrar o erro
[06:19 - 06:20] No centre
[06:20 - 06:21] Sempre
[06:21 - 06:21] Na Revolution
[06:21 - 06:23] Qualquer tipo de exceção
[06:23 - 06:24] Que der ali
[06:24 - 06:25] Ele vai salvar lá
[06:25 - 06:27] Para quem quer isso daqui
[06:27 - 06:28] Para todo mundo
[06:28 - 06:28] Não
[06:28 - 06:30] É só para quem quer fazer
[06:30 - 06:32] Esse grau de acompanhamento
[06:32 - 06:34] Quem quer ter esse nível
[06:34 - 06:34] De acompanhamento
[06:34 - 06:35] Da aplicação
[06:35 - 06:36] Será que gerou erro?
[06:36 - 06:37] Gerou erro por quê?
[06:38 - 06:39] Gerou erro em qual linha?
[06:39 - 06:40] Gerou erro em qual mensagem?
[06:41 - 06:42] Gerou erro em qual hora?
[06:42 - 06:43] Será que foi um erro
[06:43 - 06:44] Na aplicação?
[06:44 - 06:44] Ou foi um erro
[06:44 - 06:45] Numa integração?
[06:46 - 06:47] Será que não foi o WhatsApp
[06:47 - 06:47] Da fora do ar?
[06:48 - 06:48] Erro pessoal
[06:48 - 06:49] Tem tudo isso
[06:49 - 06:50] A gente chama de trace
[06:50 - 06:51] Junto do erro
[06:51 - 06:52] Tem o trace
[06:52 - 06:54] O trace é o ambiente inteiro
[06:54 - 06:54] Dele ali
[06:54 - 06:56] Então assim pessoal
[06:56 - 06:57] Com o centre
[06:57 - 06:59] Eu consigo ter essa noção
[06:59 - 07:01] De tudo que gerar de exceção
[07:01 - 07:02] Tudo que gerar de erro
[07:02 - 07:03] Na aplicação
[07:03 - 07:05] Então não é um item
[07:05 - 07:07] Para 90% das pessoas
[07:07 - 07:08] Se preocuparem
[07:08 - 07:09] Mas se você
[07:09 - 07:10] É daquele
[07:10 - 07:11] Fala assim
[07:11 - 07:11] Luiz
[07:11 - 07:12] A minha presa
[07:12 - 07:13] A minha agência
[07:13 - 07:14] A minha urgência
[07:14 - 07:15] Ela trabalha
[07:15 - 07:16] Exclusivamente
[07:16 - 07:17] Com a Evolution
[07:17 - 07:18] O meu dia
[07:18 - 07:18] Cara
[07:18 - 07:19] É enviar mensagem
[07:19 - 07:20] Do WhatsApp
[07:20 - 07:20] O meu dia
[07:20 - 07:21] É montar bot
[07:21 - 07:22] O meu dia
[07:22 - 07:23] É trabalhar nesse mercado aí
[07:23 - 07:25] Eu já acho
[07:25 - 07:25] Que compensa
[07:25 - 07:26] Você investir um pouco
[07:26 - 07:27] Mais de tempo
[07:27 - 07:27] Para aprender isso daqui
[07:27 - 07:29] No curso agora
[07:29 - 07:30] A gente vai configurar
[07:30 - 07:30] Né
[07:30 - 07:30] Mas
[07:30 - 07:31] Ao longo desse curso
[07:31 - 07:32] Eu só vou configurar
[07:32 - 07:34] Mas tem muita coisa
[07:34 - 07:34] Para você aprender ali
[07:34 - 07:36] Por que pessoal?
[07:36 - 07:37] Porque ajuda você a entender
[07:37 - 07:38] Melhor a aplicação
[07:38 - 07:39] E também entender melhor o erro
[07:39 - 07:41] É um erro
[07:41 - 07:41] É um erro
[07:41 - 07:43] Da Evolution
[07:43 - 07:44] Ou é um erro
[07:44 - 07:45] Da minha infra
[07:45 - 07:45] Ou é um erro
[07:45 - 07:47] Da maneira que eu uso
[07:47 - 07:49] Então o erro pessoal
[07:49 - 07:50] No mundo da programação
[07:50 - 07:51] Ele ensina muito a gente
[07:51 - 07:52] A gente dá muito valor
[07:52 - 07:52] Para o erro
[07:52 - 07:53] Tanto é que existem
[07:53 - 07:54] Todas essas ferramentas aí
[07:54 - 07:55] Que trabalham
[07:55 - 07:56] Exclusivamente
[07:56 - 07:57] Analisando o erro
[07:57 - 07:58] Porque é através do erro
[07:58 - 07:59] Que eu cresço
[07:59 - 08:00] Que eu vejo
[08:00 - 08:00] Que é um bug
[08:00 - 08:02] Para poder reportar um bug
[08:02 - 08:02] Ou se eu vejo
[08:02 - 08:03] Se o bug é do lado de cá
[08:03 - 08:04] Será que foi um bug
[08:04 - 08:05] Que eu causei?
[08:06 - 08:06] Então pessoal
[08:06 - 08:07] De novo
[08:07 - 08:08] Para a grande maioria
[08:08 - 08:09] Não precisa
[08:09 - 08:11] Se preocupar com um centre
[08:11 - 08:12] Não precisa
[08:12 - 08:13] Tá?
[08:13 - 08:14] Mas entenda
[08:14 - 08:15] Que agora tem
[08:15 - 08:16] Eu queria pessoal
[08:16 - 08:17] Que todos tivessem
[08:17 - 08:18] O NHN também tem um centre
[08:18 - 08:20] Só que é interno
[08:20 - 08:21] Não é uma
[08:21 - 08:22] Uma variável de ambiente
[08:22 - 08:22] Que eu mudo
[08:22 - 08:23] E configuro para mim
[08:23 - 08:24] Deveria
[08:24 - 08:25] Nossa
[08:25 - 08:26] Como eu queria ter um centre
[08:26 - 08:27] No NHN também
[08:27 - 08:29] Mas se toda aplicação
[08:29 - 08:30] Fizesse isso daqui
[08:30 - 08:31] Ia ajudar muita gente
[08:31 - 08:32] Muito, muito, muito
[08:32 - 08:32] Muita gente
[08:32 - 08:34] Porque eu poderia ter
[08:34 - 08:34] Esse log
[08:34 - 08:35] De erro
[08:35 - 08:37] Sem ter que ir no Portainer
[08:37 - 08:38] E olhar o log
[08:38 - 08:38] De erro da aplicação
[08:38 - 08:39] Lá no Portainer
[08:39 - 08:40] Que é horrível de fazer
[08:40 - 08:41] Mas eu dou um painel
[08:41 - 08:42] Para poder acompanhar
[08:42 - 08:43] Ou ver estatísticas
[08:43 - 08:44] Ou poder observar o código
[08:44 - 08:46] Quais são os parâmetros
[08:46 - 08:47] Naquela mensagem
[08:47 - 08:48] O que que tinha ali
[08:48 - 08:49] Que deu problema
[08:49 - 08:51] É um estouro de memória
[08:51 - 08:51] Eu esperei
[08:51 - 08:53] Eu esperei X de memória
[08:53 - 08:54] E veio mais
[08:54 - 08:55] E faltou memória
[08:55 - 08:57] Tem uma série de fatores
[08:57 - 08:57] Pessoal
[08:57 - 08:58] Que ajudam o programador
[08:58 - 08:59] A entender isso daqui
[08:59 - 09:01] Então isso aqui
[09:01 - 09:02] É muito bem vindo
[09:02 - 09:03] Muito bem vindo mesmo
[09:03 - 09:03] Tá
[09:03 - 09:05] Então pessoal
[09:05 - 09:07] Recatulando
[09:07 - 09:08] Vive bem sem o Habit
[09:08 - 09:09] Tá
[09:09 - 09:11] Você só vai rodar o Habit
[09:11 - 09:12] Se você precisar mesmo
[09:12 - 09:13] Tá
[09:13 - 09:14] E já adianta você
[09:14 - 09:15] Que a maioria das pessoas
[09:15 - 09:16] Não precisa do Habit
[09:16 - 09:18] E também tem o Centre
[09:18 - 09:19] Que vai ajudar vocês
[09:19 - 09:21] A acompanhar
[09:21 - 09:23] Problemas na aplicação
[09:23 - 09:24] A gente até brinca
[09:24 - 09:26] No mundo do desenvolvimento
[09:26 - 09:27] Se tá dando certo
[09:27 - 09:28] Eu não olho
[09:28 - 09:29] A gente brinca
[09:29 - 09:31] O Centre também pode monitorar
[09:31 - 09:31] A aplicação
[09:31 - 09:33] Rodando normalmente
[09:33 - 09:34] Mas ficaria muito caro
[09:34 - 09:34] Rodar ele assim
[09:34 - 09:36] Geralmente você quer saber
[09:36 - 09:37] Dos problemas
[09:37 - 09:38] Eu quero saber
[09:38 - 09:38] Quando é o problema
[09:38 - 09:39] Eu quero registrar o problema
[09:39 - 09:40] Data, hora
[09:40 - 09:41] Quem foi que fez aquilo
[09:41 - 09:42] Eu uso aqui pessoal
[09:42 - 09:43] Do
[09:43 - 09:44] Na promo web
[09:44 - 09:46] Do Aravel
[09:46 - 09:47] Quando ele envia
[09:47 - 09:48] Para mim um erro
[09:48 - 09:48] Para lá
[09:48 - 09:49] Ele mostra tudo
[09:49 - 09:50] Quem é o usuário logado
[09:50 - 09:51] Qual foi data e hora
[09:51 - 09:52] Que fez isso
[09:52 - 09:53] O navegador da pessoa
[09:53 - 09:54] Ele pega umas informações
[09:54 - 09:55] Porque pode ser
[09:55 - 09:56] Que chegue um problema
[09:56 - 09:57] No Chrome
[09:57 - 09:58] E não no Firefox
[09:58 - 09:59] Então
[09:59 - 10:00] Tudo isso aí
[10:00 - 10:01] São informações
[10:01 - 10:02] Que eu uso
[10:02 - 10:03] Para poder validar
[10:03 - 10:03] A ferramenta
[10:03 - 10:04] Para poder testar
[10:04 - 10:04] A ferramenta
[10:04 - 10:05] Nossa cara
[10:05 - 10:06] Será que se eu fizer
[10:06 - 10:06] Esse ajuste aqui
[10:06 - 10:07] Não resolve
[10:07 - 10:08] Então é legal pessoal
[10:08 - 10:09] É um sistema
[10:09 - 10:11] Muito, muito, muito
[10:11 - 10:11] Bem-vindo
[10:11 - 10:12] Aqui para
[10:12 - 10:14] Para Evolution
[10:14 - 10:15] E por fim pessoal
[10:15 - 10:16] Nessa parte aqui de infra
[10:16 - 10:18] Eu vou ter aqui
[10:18 - 10:20] O recomendado
[10:20 - 10:21] Que é assim
[10:21 - 10:22] Isso aqui
[10:22 - 10:23] O obrigatório
[10:23 - 10:24] Eu não tenho Evolution
[10:24 - 10:25] Tá
[10:25 - 10:27] O recomendado pessoal
[10:27 - 10:27] É assim
[10:27 - 10:29] Você quer dormir bem
[10:29 - 10:31] Você quer viver bem
[10:31 - 10:31] Você quer falar assim
[10:31 - 10:32] Pô Luiz
[10:32 - 10:33] Eu quero ficar sossegado
[10:33 - 10:34] Eu quero evitar
[10:34 - 10:35] Boa parte dos problemas
[10:35 - 10:36] Esses dois
[10:36 - 10:38] Entram na jogada
[10:38 - 10:39] Que é o seguinte pessoal
[10:39 - 10:40] Eu vou ter então
[10:40 - 10:41] Um proxy
[10:41 - 10:42] E um storage
[10:42 - 10:44] O proxy pessoal
[10:44 - 10:45] É
[10:45 - 10:46] A gente vai usar aqui
[10:46 - 10:47] O web share
[10:47 - 10:47] Né
[10:47 - 10:48] Ele tem um papel
[10:48 - 10:50] De ser um intermediador
[10:50 - 10:51] Entre
[10:51 - 10:52] A sua aplicação
[10:52 - 10:53] E o envio
[10:53 - 10:54] Da mensagem
[10:54 - 10:55] Então imagina o seguinte
[10:55 - 10:56] Pessoal
[10:56 - 10:57] É
[10:57 - 10:58] Eu tenho aqui
[10:58 - 10:58] A minha
[10:58 - 10:59] Evolution
[10:59 - 11:01] Rodando no Digital Ocean
[11:01 - 11:02] Ou na Redner
[11:02 - 11:03] Lá nos Estados Unidos
[11:03 - 11:05] Eu posso pegar
[11:05 - 11:06] Essa conexão
[11:06 - 11:08] Eu poderia
[11:08 - 11:09] Rodando no Brasil
[11:09 - 11:10] Eu poderia
[11:10 - 11:12] Só que nem todos
[11:12 - 11:13] Os provedores
[11:13 - 11:14] Oferecem
[11:14 - 11:15] Máquina do Brasil
[11:15 - 11:16] Já é um problema
[11:16 - 11:18] Mesmo se eles oferecessem
[11:18 - 11:19] Uma máquina do Brasil
[11:19 - 11:22] A rede que vai estar
[11:22 - 11:23] É uma rede de provedor
[11:23 - 11:25] Então ainda assim
[11:25 - 11:26] É um problema
[11:26 - 11:27] O que o proxy faz?
[11:28 - 11:28] Esses caras
[11:28 - 11:29] Eles compram
[11:29 - 11:31] Alugam a casa
[11:31 - 11:31] Põem
[11:31 - 11:32] Modem
[11:32 - 11:33] Eles alugam
[11:33 - 11:34] Sala comercial
[11:34 - 11:34] E enche
[11:34 - 11:36] De roteador
[11:36 - 11:37] Quero fazer o que?
[11:38 - 11:39] Para que você possa
[11:39 - 11:40] A sua evolution
[11:40 - 11:41] Lá nos Estados Unidos
[11:41 - 11:43] Vai se comunicar
[11:43 - 11:44] Com esse proxy
[11:44 - 11:45] No Brasil
[11:45 - 11:45] Por exemplo
[11:45 - 11:48] E esse proxy
[11:48 - 11:49] Essa máquina
[11:49 - 11:50] É a que vai fazer
[11:50 - 11:50] A chamada da API
[11:50 - 11:51] Para o WhatsApp
[11:51 - 11:52] Então o que chega
[11:52 - 11:53] No WhatsApp
[11:53 - 11:55] Não é a origem
[11:55 - 11:56] Lá da Hatch
[11:56 - 11:57] Lá do DigitalOcean
[11:57 - 11:58] O que chega para o WhatsApp
[11:58 - 11:59] É a origem do proxy
[11:59 - 12:01] Então o WhatsApp
[12:01 - 12:02] Não consegue saber
[12:02 - 12:03] Que tem esse cara
[12:03 - 12:04] Aqui que está chamando ele
[12:04 - 12:06] Ele só enxerga
[12:06 - 12:06] Esse proxy
[12:06 - 12:07] Chamando ele
[12:07 - 12:09] Então é como se fosse
[12:09 - 12:09] Na sua casa
[12:09 - 12:10] Alguém chamando
[12:10 - 12:11] A API
[12:11 - 12:13] Então o proxy
[12:13 - 12:14] Pessoal
[12:14 - 12:14] Ele é fundamental
[12:14 - 12:15] Para uma série
[12:15 - 12:16] De sistemas
[12:16 - 12:17] Uma série de sistemas
[12:17 - 12:18] Usam proxy
[12:18 - 12:19] É muito comum
[12:19 - 12:20] O uso dessa ferramenta
[12:20 - 12:22] Mas para o universo
[12:22 - 12:23] Do WhatsApp
[12:23 - 12:24] Faz mais sentido ainda
[12:24 - 12:25] Lembrando
[12:25 - 12:26] Do chapeuzinho de alumínio
[12:26 - 12:28] Que a gente brinca
[12:28 - 12:29] Que tem a questão
[12:29 - 12:29] Do IP
[12:29 - 12:30] Do ISP
[12:30 - 12:31] E tudo isso daí
[12:31 - 12:32] Mas mesmo assim
[12:32 - 12:34] Mesmo se não existisse
[12:34 - 12:34] Eu ainda acho
[12:34 - 12:35] Que é bom
[12:35 - 12:36] Você usar um proxy
[12:36 - 12:37] Até para ter um controle
[12:37 - 12:38] Maior também
[12:38 - 12:39] Das suas requisições
[12:39 - 12:40] Tudo né
[12:40 - 12:41] Lembrando né pessoal
[12:41 - 12:42] Que na Evolution
[12:42 - 12:43] Caso você use ela
[12:43 - 12:45] Sem API oficial
[12:45 - 12:46] Ela é uma API
[12:46 - 12:47] Não oficial
[12:47 - 12:48] Então o uso dela
[12:48 - 12:50] Não é oficial
[12:50 - 12:51] Então eu acabo
[12:51 - 12:52] Usando esses mecanismos
[12:52 - 12:53] Aqui como proxy
[12:53 - 12:54] Para tentar
[12:54 - 12:56] Disfarçar mais ainda
[12:56 - 12:56] O uso dela
[12:56 - 12:57] Tá
[12:57 - 12:58] Então eu colocaria
[12:58 - 12:59] Pessoal
[12:59 - 12:59] E aqui no curso
[12:59 - 13:00] A gente vai configurar
[13:00 - 13:00] Mais para frente
[13:00 - 13:01] Um proxy
[13:01 - 13:03] Como recomendado
[13:03 - 13:05] Usar sempre que possível
[13:05 - 13:05] Um proxy
[13:05 - 13:06] Com a Evolution
[13:06 - 13:07] A gente vai criar
[13:07 - 13:08] Contra lá no WebShare
[13:08 - 13:08] Vou mostrar para vocês
[13:08 - 13:09] Como é que conecta
[13:09 - 13:10] É um negócio
[13:10 - 13:11] Que você faz em dois minutos
[13:11 - 13:12] Mas eu quero que vocês
[13:12 - 13:13] Entendam a importância dele
[13:13 - 13:15] Por que que tem que ter ele
[13:15 - 13:15] Tá gente
[13:15 - 13:16] Porque ele faz
[13:16 - 13:19] Esse intermediário
[13:19 - 13:21] Então não é a Evolution
[13:21 - 13:22] Direto para o WhatsApp
[13:22 - 13:23] É a Evolution
[13:23 - 13:24] Vindo para o proxy
[13:24 - 13:24] Do proxy
[13:24 - 13:26] Vai para o WhatsApp
[13:26 - 13:26] Tá
[13:26 - 13:28] E aqui pessoal
[13:28 - 13:29] Tem o que eu acho
[13:29 - 13:30] Que é um dos pontos
[13:30 - 13:31] Mais críticos
[13:31 - 13:32] De todos
[13:32 - 13:33] Que é o Storage
[13:33 - 13:35] Aqui no curso
[13:35 - 13:36] A gente vai usar o Minio
[13:36 - 13:37] Mas eu também vou mostrar
[13:37 - 13:37] Para vocês
[13:37 - 13:38] Vou gravar uma aula extra
[13:38 - 13:39] Mostrando para vocês
[13:39 - 13:40] O Backblaze
[13:40 - 13:42] Eu ia até mostrar
[13:42 - 13:43] O Digital OSI Spaces
[13:43 - 13:44] Mas eu acho que o Backblaze
[13:44 - 13:45] Vai suprir mais
[13:45 - 13:46] Para vocês a necessidade
[13:46 - 13:48] Mas qualquer um
[13:48 - 13:49] Desses stories
[13:49 - 13:50] Que são compatíveis
[13:50 - 13:50] Com o S3
[13:50 - 13:52] Funciona
[13:52 - 13:53] Que é o seguinte pessoal
[13:53 - 13:55] A Evolution
[13:55 - 13:56] O ChatWoot
[13:56 - 13:57] A Evolution
[13:57 - 13:58] O DeFi
[13:58 - 14:00] E o Typebot
[14:00 - 14:02] Eles tem uma característica
[14:02 - 14:04] Eles são sistemas
[14:04 - 14:05] Que se expandem
[14:05 - 14:07] Constantemente
[14:07 - 14:09] Então cada dia
[14:09 - 14:10] De uso do ChatWoot
[14:10 - 14:12] São mais mensagens
[14:12 - 14:13] Armazenadas
[14:13 - 14:15] Consequentemente
[14:15 - 14:17] Você vai usando
[14:17 - 14:17] Mais disco
[14:17 - 14:19] Você vai usando
[14:19 - 14:19] Mais do storage
[14:19 - 14:21] Da sua VPS
[14:21 - 14:23] Então quanto mais
[14:23 - 14:23] Se conversa
[14:23 - 14:24] No ChatWoot
[14:24 - 14:25] Mais log
[14:25 - 14:27] Mais mensagens
[14:27 - 14:28] São salvas
[14:28 - 14:28] Mais espaço
[14:28 - 14:29] Do banco de dados
[14:29 - 14:29] Usa
[14:29 - 14:31] Na Evolution
[14:31 - 14:31] Pessoal
[14:31 - 14:32] A mesma coisa
[14:32 - 14:33] Agora na Evolution
[14:33 - 14:34] Você pode salvar
[14:34 - 14:35] Praticamente tudo
[14:35 - 14:36] No banco de dados
[14:36 - 14:37] Dela
[14:37 - 14:37] Quando a gente for
[14:37 - 14:38] Configurar ela
[14:38 - 14:38] Eu vou passar
[14:38 - 14:39] Linha por linha
[14:39 - 14:40] Com vocês
[14:40 - 14:41] Para vocês verem
[14:41 - 14:42] Com mais atenção
[14:42 - 14:42] Isso daí
[14:42 - 14:43] Mas o que é importante
[14:43 - 14:44] Entender pessoal
[14:44 - 14:45] Agora mais do que nunca
[14:45 - 14:46] Tem que monitorar
[14:46 - 14:47] O disco
[14:47 - 14:48] Porque eu vou ter
[14:48 - 14:49] A Evolution
[14:49 - 14:51] Que pode encher o disco
[14:51 - 14:52] Eu vou ter ali
[14:52 - 14:53] O ChatWoot
[14:53 - 14:54] Que pode encher o disco
[14:54 - 14:55] Eu vou ter
[14:55 - 14:55] O DeFi
[14:55 - 14:56] Que pode encher o disco
[14:56 - 14:57] Eu vou ter
[14:57 - 14:58] O Minion
[14:58 - 14:59] Que pode encher o disco
[14:59 - 15:00] O Minion
[15:00 - 15:00] Na verdade
[15:00 - 15:01] Ele vai encher o disco
[15:01 - 15:02] Então
[15:02 - 15:03] É importante isso pessoal
[15:03 - 15:04] Mais do que nunca
[15:04 - 15:05] Ficou importante
[15:05 - 15:05] Para vocês
[15:05 - 15:07] Monitorarem
[15:07 - 15:07] O disco
[15:07 - 15:08] Tá
[15:08 - 15:10] E a ideia do storage
[15:10 - 15:11] É que você
[15:11 - 15:12] E o legal dele
[15:12 - 15:13] É que você pode
[15:13 - 15:14] Utilizar um serviço
[15:14 - 15:14] Externo
[15:14 - 15:16] Para fazer isso
[15:16 - 15:16] Que a ideia
[15:16 - 15:16] Que é a ideia
[15:16 - 15:17] Do Backblaze
[15:17 - 15:17] Por exemplo
[15:17 - 15:19] O Digital Osh Spaces
[15:19 - 15:20] O Amazon S3
[15:20 - 15:22] Por que?
[15:22 - 15:22] Porque daí
[15:22 - 15:23] Como eu sei
[15:23 - 15:23] Que isso aqui
[15:23 - 15:24] É um armazenamento
[15:24 - 15:25] Infinito
[15:25 - 15:26] Praticamente
[15:26 - 15:28] Eu só vou
[15:28 - 15:28] Literalmente
[15:28 - 15:29] Armazenar itens nele
[15:29 - 15:30] Ele tende
[15:30 - 15:32] só a expandir. O chat
[15:32 - 15:34] útil, pessoal, a não ser que você fique apagando
[15:34 - 15:36] mensagem, não veja muito sentido
[15:36 - 15:38] nisso, mas pode ser que seja esse
[15:38 - 15:40] o seu objetivo, ele
[15:40 - 15:43] só vai crescer. O DeFi,
[15:43 - 15:44] mesma coisa, vai gerar log,
[15:44 - 15:47] vai gerar histórico, o Typebot, todo mundo
[15:47 - 15:48] que fala com você no Typebot, ele salva
[15:48 - 15:50] um monte de registro no banco de dados
[15:50 - 15:52] para cada uma das respostas
[15:52 - 15:55] de cada um nodezinho de bot
[15:55 - 15:56] que tem lá. Então, pessoal,
[15:57 - 15:58] às vezes eu vejo os alunos meio assim
[15:58 - 16:00] nossa, Luiz, acabou o espaço
[16:00 - 16:01] em disco
[16:01 - 16:05] três meses depois, seis meses
[16:05 - 16:07] depois. Pessoal, é normal, vai acontecer isso o tempo inteiro.
[16:07 - 16:08] Cada versão nova do celular que
[16:08 - 16:10] sai, sai com cada vez mais espaço, porque a gente
[16:10 - 16:13] é um acumulador. Esses sistemas
[16:13 - 16:15] pessoal, eles são 100%
[16:15 - 16:16] acumuladores, 100%
[16:16 - 16:18] acumuladores. Então, é normal
[16:18 - 16:21] você se preparar, você se precaver
[16:21 - 16:22] para faltar espaço.
[16:23 - 16:25] Então, são estratégias que ao longo
[16:25 - 16:27] do curso eu passo para vocês,
[16:27 - 16:29] mas aqui de início, o que eu vou
[16:29 - 16:30] sugerir para vocês fazerem,
[16:31 - 16:33] e é a sugestão mesmo,
[16:33 - 16:35] se possível, nem usa o Minion,
[16:36 - 16:37] nem perde seu tempo com ele.
[16:38 - 16:38] Vai para o Backblaze,
[16:39 - 16:40] vai para o Digital Osh Space,
[16:40 - 16:42] o custo lá é muito pequeno,
[16:42 - 16:43] muito pequeno.
[16:44 - 16:45] Uma hora que você fica
[16:45 - 16:47] mexendo por mês no Minion,
[16:48 - 16:49] paga e, nossa,
[16:49 - 16:51] duas, três contas desse cara aqui.
[16:52 - 16:54] Então, a dica que eu dou para vocês ao longo do curso é
[16:54 - 16:55] stories de pessoal,
[16:55 - 16:57] que é um negócio que só tende a crescer,
[16:58 - 16:58] terceiriza.
[16:59 - 17:02] Terceiriza porque é fração de centavo de dólar
[17:02 - 17:03] que você paga,
[17:03 - 17:05] o giga é baratinho,
[17:06 - 17:08] e na VPS você vai ter que ficar monitorando,
[17:08 - 17:10] mantendo, verificando,
[17:10 - 17:11] e você fica, meu Deus do céu,
[17:11 - 17:12] vou ter que fazer um upgrade,
[17:12 - 17:14] o cliente não quer pagar o upgrade,
[17:14 - 17:15] e a máquina está acabando o disco.
[17:16 - 17:17] É um inferno, pessoal.
[17:17 - 17:18] Isso aqui, realmente,
[17:18 - 17:21] o disco é o cocanhar de Aquiles de VPS,
[17:21 - 17:22] porque ela limita para você.
[17:23 - 17:24] Memória, não é dar um jeito.
[17:25 - 17:26] CPU, não é dar um jeito.
[17:26 - 17:27] Disco, não tem como dar jeito.
[17:27 - 17:28] Não tem.
[17:28 - 17:30] Então, é um ponto importante
[17:30 - 17:33] de se observar ao longo do curso,
[17:33 - 17:35] quando a gente for configurar as ferramentas.
[17:35 - 17:36] Então, aqui, por exemplo,
[17:37 - 17:38] você pode pagar uma conta só
[17:38 - 17:39] e pôr ali o ChatUlt,
[17:39 - 17:41] TypeBot, DeFi,
[17:41 - 17:43] NHN e a Evolution.
[17:43 - 17:44] Todo mundo só vai no mesmo bucket.
[17:45 - 17:47] Você vai pagar ali centavos por mês.
[17:47 - 17:49] Isso, se for muito.
[17:49 - 17:50] Assim, então,
[17:51 - 17:52] de novo, pessoal,
[17:52 - 17:53] tem o Minio,
[17:53 - 17:54] eu vou mostrar o Minio,
[17:54 - 17:55] a gente vai usar o Minio,
[17:55 - 17:56] mas entenda,
[17:56 - 17:58] o problema no Minio não é técnico,
[17:58 - 18:00] é estratégico também.
[18:00 - 18:02] Aqui, eu pago muito pouco
[18:02 - 18:04] e viro as costas e esqueço.
[18:04 - 18:05] Aqui, eu não posso virar as costas.
[18:06 - 18:07] Aqui, eu tenho que olhar o tempo inteiro.
[18:07 - 18:09] É aqui que está o custo.
[18:09 - 18:10] É você ter que olhar o tempo inteiro.
[18:10 - 18:11] Tá, gente?
[18:11 - 18:13] Então, se você pode pagar pouquinho
[18:13 - 18:13] para não olhar,
[18:14 - 18:16] é melhor do que você não pagar nada
[18:16 - 18:16] e ficar olhando.
[18:16 - 18:18] A regra básica é essa, né?
[18:20 - 18:20] Então, aqui, pessoal,
[18:20 - 18:22] eu tenho essa estrutura
[18:22 - 18:23] da Evolution, né?
[18:23 - 18:25] Essa estrutura dela como um todo
[18:25 - 18:27] para vocês verem
[18:27 - 18:28] como é que ela funciona, né?
[18:28 - 18:30] Então, eu vou ter aqui
[18:30 - 18:31] o Redis,
[18:31 - 18:31] o Postgre,
[18:31 - 18:32] um Proxy,
[18:32 - 18:33] um Storage,
[18:33 - 18:34] um Habit,
[18:34 - 18:35] e um Sentry, né?
[18:35 - 18:36] Numa estradação normal,
[18:37 - 18:38] talvez eu não tenha o Habit,
[18:38 - 18:39] talvez eu não tenha o Sentry,
[18:40 - 18:41] mas pode ver, ó,
[18:41 - 18:43] que eu tenho várias ferramentinhas aqui, ó,
[18:43 - 18:45] que são extremamente necessárias
[18:45 - 18:46] para poder rodar a ferramenta.
[18:46 - 18:48] Então, aquela Evolution simplona
[18:48 - 18:49] que a gente conhecia,
[18:49 - 18:50] acabou, tá, gente?
[18:51 - 18:52] E aqui, por fim, pessoal,
[18:52 - 18:53] antes da gente finalizar aqui
[18:53 - 18:54] a gravação dessa aula,
[18:55 - 18:57] são as integrações, né?
[18:57 - 18:58] Porque agora,
[18:58 - 18:59] eu lembro de vocês,
[18:59 - 19:00] a Evolution,
[19:00 - 19:01] ela não roda sozinha.
[19:01 - 19:02] A Evolution sozinha, pessoal,
[19:02 - 19:03] não faz sentido.
[19:04 - 19:05] Eu preciso de algo
[19:05 - 19:06] acionando ela,
[19:06 - 19:07] ela é um intermediário,
[19:08 - 19:09] ela não é o fim, né?
[19:09 - 19:09] Então,
[19:10 - 19:11] eu tenho o WhatsApp,
[19:12 - 19:12] eu tenho a Evolution
[19:12 - 19:14] e eu tenho as minhas aplicações.
[19:15 - 19:16] Então, aqui, pessoal,
[19:16 - 19:18] vai entrar mais uma pancada
[19:18 - 19:19] de ferramentas
[19:19 - 19:20] para você monitorar.
[19:20 - 19:21] Um ChatWoot
[19:21 - 19:22] para você poder monitorar,
[19:23 - 19:23] um ChatWoot
[19:23 - 19:24] tem um Banco Postgre,
[19:24 - 19:25] tem o Redis
[19:25 - 19:26] e tem dois serviços.
[19:27 - 19:28] Eu vou ter um TypeBot
[19:28 - 19:29] que vai ter um Banco de Dados
[19:29 - 19:30] Postgre e vai ter
[19:30 - 19:32] outros dois serviços.
[19:32 - 19:33] Eu vou ter um DeFi
[19:33 - 19:34] que vai ter o DeFi
[19:34 - 19:35] que são dois,
[19:35 - 19:36] três serviços
[19:36 - 19:37] e vou ter mais uns
[19:37 - 19:38] três ou quatro containers
[19:38 - 19:39] rodando junto com ele.
[19:40 - 19:41] Então, aqui, pessoal,
[19:41 - 19:42] cada integração
[19:42 - 19:43] que você for colocar aqui
[19:43 - 19:44] do ChatWoot,
[19:44 - 19:45] TypeBot, DeFi,
[19:46 - 19:48] você vai acarretar
[19:48 - 19:48] para você
[19:48 - 19:50] mais gerenciamento,
[19:50 - 19:51] mais complexidade
[19:51 - 19:52] na sua infra.
[19:52 - 19:53] Então, quando você
[19:53 - 19:54] for negociar
[19:54 - 19:55] uma Evolution,
[19:56 - 19:57] quando você for
[19:57 - 19:58] oferecer um contrato,
[19:58 - 19:59] oferecer uma proposta
[19:59 - 20:00] para um cliente,
[20:00 - 20:02] vai ser necessário, pessoal,
[20:02 - 20:02] vocês colocarem
[20:02 - 20:03] manutenção nela.
[20:04 - 20:05] Eu arrisco dizer
[20:05 - 20:05] para vocês,
[20:05 - 20:06] pelo que eu ouvi,
[20:06 - 20:07] a gente está aí
[20:07 - 20:08] há quase dois meses
[20:08 - 20:09] usando a Evolution 2,
[20:10 - 20:11] quinzenal.
[20:11 - 20:12] Quinzenal seria
[20:12 - 20:14] um valor bom inicial
[20:14 - 20:15] para você poder olhar
[20:15 - 20:16] uma Evolution,
[20:16 - 20:17] olhar aqui os componentes,
[20:18 - 20:18] olhar disco,
[20:18 - 20:19] olhar memória,
[20:19 - 20:19] olhar CPU,
[20:20 - 20:20] olhar log,
[20:21 - 20:22] olhar se está tudo funcionando,
[20:22 - 20:23] quinzenalmente.
[20:23 - 20:24] então,
[20:24 - 20:25] abre,
[20:25 - 20:26] eu pus aqui
[20:26 - 20:27] no modelo de negócio,
[20:28 - 20:29] abre vaga
[20:29 - 20:30] para manutenção,
[20:31 - 20:31] de você
[20:31 - 20:33] ser um especialista
[20:33 - 20:34] e manter as coisas
[20:34 - 20:34] funcionando.
[20:34 - 20:35] A sua função
[20:35 - 20:36] é
[20:36 - 20:37] consertar
[20:37 - 20:37] sistemas.
[20:38 - 20:39] E aqui, pessoal,
[20:39 - 20:40] calculo por cima,
[20:40 - 20:42] são 12 ou 13 serviços
[20:42 - 20:44] que vocês vão
[20:44 - 20:45] ter que lidar
[20:45 - 20:46] num servidor
[20:46 - 20:47] ou dois servidores
[20:47 - 20:48] para ter tudo isso
[20:48 - 20:49] rodando.
[20:50 - 20:50] Então,
[20:50 - 20:51] não é mais
[20:51 - 20:52] uma integração
[20:52 - 20:53] simples,
[20:53 - 20:53] não é mais
[20:53 - 20:54] uma brincadeira
[20:54 - 20:54] simples.
[20:55 - 20:56] O negócio ficou
[20:56 - 20:56] complexo, pessoal,
[20:57 - 20:58] e ficou bem complexo,
[20:58 - 20:58] tá?
[20:59 - 20:59] Aqui eu coloquei,
[20:59 - 21:00] pessoal,
[21:00 - 21:00] para vocês também
[21:00 - 21:01] um pouco de modelo
[21:01 - 21:02] de negócio,
[21:02 - 21:02] que é o seguinte,
[21:02 - 21:03] eu vou falar um pouco
[21:03 - 21:03] no curso com vocês
[21:03 - 21:04] sobre isso também.
[21:05 - 21:05] Como que vocês
[21:05 - 21:06] podem oferecer
[21:06 - 21:08] serviços de Evolution,
[21:08 - 21:09] serviços
[21:09 - 21:10] para o cliente final,
[21:10 - 21:11] como que vocês
[21:11 - 21:12] podem oferecer
[21:12 - 21:13] manutenção de Evolution
[21:13 - 21:15] para quem hospeda
[21:15 - 21:16] e gerencia
[21:16 - 21:16] a Evolution
[21:16 - 21:17] e também,
[21:17 - 21:18] pessoal,
[21:18 - 21:19] nesse modelo
[21:19 - 21:19] que está aqui
[21:19 - 21:20] da Evolution
[21:20 - 21:20] hoje,
[21:21 - 21:21] essa Evolution
[21:21 - 21:22] 2 aqui,
[21:22 - 21:23] eu acho que
[21:23 - 21:23] é a Evolution
[21:23 - 21:25] mais SaaS
[21:25 - 21:25] de todas.
[21:27 - 21:27] Dá para ter
[21:27 - 21:28] um SaaS
[21:28 - 21:28] legal
[21:28 - 21:30] com a Evolution
[21:30 - 21:30] hoje,
[21:30 - 21:31] você oferecendo
[21:31 - 21:32] somente
[21:32 - 21:32] a API,
[21:33 - 21:33] já dá,
[21:34 - 21:34] ainda mais com
[21:34 - 21:35] a opção de proxy
[21:35 - 21:35] aqui,
[21:35 - 21:36] e o storage,
[21:37 - 21:37] dá para você
[21:37 - 21:38] manter um SaaS
[21:38 - 21:39] legal mesmo
[21:39 - 21:40] de Evolution.
[21:40 - 21:40] Quero ver quem
[21:40 - 21:41] vai ser o primeiro
[21:41 - 21:42] a montar isso daí,
[21:42 - 21:44] um grande SaaS
[21:44 - 21:45] de Evolution.
[21:45 - 21:46] SaaS,
[21:46 - 21:46] SaaS mesmo,
[21:46 - 21:46] aquele SaaS
[21:46 - 21:47] que você entra logo
[21:47 - 21:48] e está lá
[21:48 - 21:48] o usuário
[21:48 - 21:48] sempre
[21:48 - 21:49] para você
[21:49 - 21:49] poder utilizar,
[21:50 - 21:51] porque é um mercado
[21:51 - 21:51] que,
[21:52 - 21:54] desse modo
[21:54 - 21:54] que está aqui,
[21:54 - 21:54] pessoal,
[21:54 - 21:55] a estrutura dela,
[21:56 - 21:56] a infra dela,
[21:57 - 21:58] o projeto dela
[21:58 - 21:59] está perfeito
[21:59 - 22:01] para virar um SaaS,
[22:01 - 22:02] a Evolution.
[22:02 - 22:03] Então,
[22:03 - 22:03] eu acho que
[22:03 - 22:05] chegou na hora
[22:05 - 22:06] de começar a surgir
[22:06 - 22:07] esses micro SaaS
[22:07 - 22:08] que oferecem
[22:08 - 22:09] API,
[22:09 - 22:09] que oferecem
[22:09 - 22:10] sistemas menores,
[22:11 - 22:12] mais especializados,
[22:12 - 22:13] no caso da Evolution.
[22:14 - 22:14] Então,
[22:14 - 22:15] ficou legal,
[22:15 - 22:16] mas aqui na área
[22:16 - 22:17] de serviço
[22:17 - 22:17] e de manutenção,
[22:17 - 22:18] pessoal,
[22:18 - 22:18] tem muita,
[22:18 - 22:19] muita,
[22:19 - 22:20] muita coisa
[22:20 - 22:21] para a gente
[22:21 - 22:22] poder fazer aqui
[22:22 - 22:22] e que eu tenho certeza
[22:22 - 22:23] que vocês vão ser
[22:23 - 22:24] muito criativos
[22:24 - 22:25] aí na hora
[22:25 - 22:27] de lidar com isso daí,
[22:27 - 22:28] na hora de vocês
[22:28 - 22:29] fazerem as coisas
[22:29 - 22:30] acontecerem aqui
[22:30 - 22:30] com a Evolution,
[22:30 - 22:31] tá gente?
[22:31 - 22:31] Então,
[22:32 - 22:33] antes de fechar
[22:33 - 22:34] aqui o vídeo,
[22:34 - 22:34] tá?
[22:34 - 22:35] Das integrações,
[22:36 - 22:36] a gente vai cobrir
[22:36 - 22:37] todos no curso,
[22:38 - 22:38] ChatWood,
[22:38 - 22:39] TypeBot,
[22:39 - 22:39] OpenAI,
[22:40 - 22:40] DeFi,
[22:40 - 22:41] lembrando que o único
[22:41 - 22:42] que é externo aqui
[22:42 - 22:42] é o OpenAI,
[22:43 - 22:43] todos os outros
[22:43 - 22:44] também são
[22:44 - 22:45] auto-hospedados
[22:45 - 22:46] e também você
[22:46 - 22:47] vai ser o responsável
[22:47 - 22:48] por lidar.
[22:49 - 22:49] Então,
[22:49 - 22:49] de novo,
[22:49 - 22:49] pessoal,
[22:50 - 22:50] deu um problema
[22:50 - 22:51] na Evolution,
[22:51 - 22:52] atrapalha o DeFi.
[22:52 - 22:53] Deu um problema
[22:53 - 22:54] no TypeBot,
[22:54 - 22:55] atrapalha o menu
[22:55 - 22:56] seu da Evolution.
[22:56 - 22:57] Deu um problema
[22:57 - 22:58] no ChatWood,
[22:58 - 22:58] atrapalha tudo.
[22:59 - 22:59] Então,
[23:00 - 23:00] é importante entender,
[23:00 - 23:00] pessoal,
[23:01 - 23:01] que agora,
[23:01 - 23:02] nesse cenário,
[23:02 - 23:03] nesse setup
[23:03 - 23:03] que a Evolution
[23:03 - 23:04] chegou agora,
[23:05 - 23:06] vocês vão ter
[23:06 - 23:07] muito,
[23:07 - 23:07] muito,
[23:07 - 23:08] muito mais trabalho
[23:08 - 23:09] mesmo
[23:09 - 23:10] para poder lidar
[23:10 - 23:11] e isso é bom.
[23:11 - 23:12] Isso não é ruim,
[23:12 - 23:12] pessoal,
[23:12 - 23:12] isso é bom
[23:12 - 23:14] porque a Evolution
[23:14 - 23:14] deu um passo
[23:14 - 23:15] muito grande
[23:15 - 23:16] para frente,
[23:16 - 23:17] né?
[23:17 - 23:17] Ela mudou
[23:17 - 23:18] de prateleira,
[23:18 - 23:18] pessoal,
[23:18 - 23:19] mudou de prateleira.
[23:20 - 23:21] Em consequência,
[23:21 - 23:22] vocês que
[23:22 - 23:24] trabalham com ela
[23:24 - 23:25] têm que também
[23:25 - 23:27] acompanhar a prateleira,
[23:27 - 23:28] senão pode ficar
[23:28 - 23:28] para trás.
[23:29 - 23:30] o mercado é assim,
[23:30 - 23:30] pessoal,
[23:30 - 23:31] o mercado dita a regra.
[23:32 - 23:33] O NHN muda,
[23:33 - 23:34] DeFi muda.
[23:34 - 23:34] Estava todo mundo
[23:34 - 23:36] muito feliz com o Flowise
[23:36 - 23:37] até que chegou o DeFi.
[23:38 - 23:38] Deixou todo mundo
[23:38 - 23:39] do Flowise
[23:39 - 23:40] de calça curta.
[23:41 - 23:41] E assim vai,
[23:41 - 23:42] o NHN,
[23:43 - 23:43] daqui a pouco
[23:43 - 23:44] tem outro sistema
[23:44 - 23:45] que vem e cresce também.
[23:46 - 23:46] Então,
[23:46 - 23:47] é importantíssimo,
[23:47 - 23:47] gente,
[23:47 - 23:48] é importantíssimo
[23:48 - 23:50] vocês enxergarem
[23:50 - 23:51] isso como oportunidade,
[23:52 - 23:53] enxergarem isso
[23:53 - 23:53] como,
[23:53 - 23:53] nossa, Luiz,
[23:53 - 23:53] legal,
[23:54 - 23:55] eu não tinha pensado
[23:55 - 23:55] que eu vou ter
[23:55 - 23:56] tudo isso para manter.
[23:57 - 23:57] Então,
[23:57 - 23:58] aqui na minha propostinha
[23:58 - 23:59] que eu mando para os clientes,
[23:59 - 23:59] eu vou colocar lá
[23:59 - 24:02] um item lá
[24:02 - 24:03] no orçamento
[24:03 - 24:04] que é a manutenção recorrente,
[24:05 - 24:05] uma recorrência
[24:05 - 24:06] de manutenção
[24:06 - 24:07] da ferramenta.
[24:07 - 24:07] Pessoal,
[24:07 - 24:08] o cara vai ter
[24:08 - 24:08] IA,
[24:09 - 24:09] Typebot,
[24:10 - 24:10] DeFi,
[24:10 - 24:11] ChatWoot,
[24:11 - 24:12] ele tem que te pagar
[24:12 - 24:13] uma manutenção disso,
[24:13 - 24:14] não é possível,
[24:15 - 24:16] porque vai exigir
[24:16 - 24:17] manutenção.
[24:17 - 24:18] isso aqui não funciona
[24:18 - 24:19] sozinho,
[24:19 - 24:20] não se engane,
[24:20 - 24:20] tá?
[24:21 - 24:21] E também,
[24:21 - 24:21] assim,
[24:22 - 24:22] vocês vão ver no curso
[24:22 - 24:23] que é muito fácil
[24:23 - 24:23] instalar,
[24:24 - 24:25] o problema é manter,
[24:25 - 24:26] o problema é conectar
[24:26 - 24:28] e fazer as conexões
[24:28 - 24:29] funcionarem,
[24:29 - 24:30] é vocês fazerem
[24:30 - 24:31] o monitoramento
[24:31 - 24:32] das ferramentas,
[24:33 - 24:33] tá?
[24:33 - 24:34] Porque vai exigir,
[24:34 - 24:34] pessoal,
[24:34 - 24:35] não tem como não
[24:35 - 24:37] exigir,
[24:37 - 24:37] tá?
[24:37 - 24:37] Então,
[24:38 - 24:38] o objetivo da aula
[24:38 - 24:39] aqui é só passar
[24:39 - 24:40] com vocês mesmos,
[24:41 - 24:42] mesmo essa questão
[24:42 - 24:42] da Evolution,
[24:42 - 24:44] os principais pontos
[24:44 - 24:44] dela,
[24:45 - 24:46] os módulos dela,
[24:46 - 24:47] as possibilidades
[24:47 - 24:47] dela,
[24:48 - 24:49] e deixar bem claro
[24:49 - 24:49] para vocês aqui,
[24:49 - 24:50] já na primeira aula,
[24:50 - 24:51] no primeiro vídeo
[24:51 - 24:51] do curso,
[24:52 - 24:52] tá?
[24:52 - 24:54] Que vocês não vão
[24:54 - 24:55] poder virar para trás
[24:55 - 24:55] e falar assim,
[24:55 - 24:55] ah,
[24:56 - 24:57] deixei rodando lá,
[24:57 - 24:58] cai a Evolution,
[24:58 - 24:58] pessoal,
[24:59 - 25:00] não vai colar mais
[25:00 - 25:00] isso daí.
[25:00 - 25:01] Vocês vão ter que
[25:01 - 25:02] gerenciar do mesmo
[25:02 - 25:02] modo que gerencia
[25:02 - 25:03] um NHN,
[25:04 - 25:04] do mesmo modo
[25:04 - 25:05] que já gerenciava
[25:05 - 25:06] um ChatWoot,
[25:06 - 25:08] um Typebot ali,
[25:08 - 25:09] o DeFi também
[25:09 - 25:09] é bem chatinho
[25:09 - 25:10] de gerenciar,
[25:11 - 25:11] então,
[25:12 - 25:13] ficou mais complexo.
[25:13 - 25:14] Eu gosto,
[25:14 - 25:15] é a minha área,
[25:15 - 25:16] então eu fico muito feliz
[25:16 - 25:17] de ter a possibilidade
[25:17 - 25:18] de gravar curso disso,
[25:19 - 25:20] mas eu sei que para vocês aí
[25:20 - 25:20] que tem 10,
[25:20 - 25:21] 15 clientes,
[25:21 - 25:22] você é uma dor de cabeça
[25:22 - 25:22] muito grande
[25:22 - 25:24] gerenciar isso aí
[25:24 - 25:24] e fico alerta
[25:24 - 25:26] para vocês deixarem
[25:26 - 25:27] sempre no contrato
[25:27 - 25:27] de vocês,
[25:27 - 25:29] sempre essa cláusula
[25:29 - 25:29] falando assim,
[25:29 - 25:29] olha,
[25:29 - 25:31] vai ter manutenção
[25:31 - 25:31] recorrente.
[25:32 - 25:32] mesmo que o cliente
[25:32 - 25:33] cancele com você,
[25:33 - 25:34] ele vai ter que achar
[25:34 - 25:36] outro para fazer
[25:36 - 25:36] manutenção,
[25:36 - 25:37] pessoal,
[25:37 - 25:37] porque não dá
[25:37 - 25:38] para colocar isso aí
[25:38 - 25:38] para o cliente
[25:38 - 25:39] oferecer para ele
[25:39 - 25:40] como algo
[25:40 - 25:41] que se sustenta,
[25:41 - 25:42] ele não se sustenta,
[25:43 - 25:43] ele precisa
[25:43 - 25:45] de acompanhamento.
[25:46 - 25:46] Pessoal,
[25:46 - 25:47] obrigado pela aula aí,
[25:47 - 25:47] hein?
[25:48 - 25:48] Valeu,
[25:48 - 25:49] até a próxima aula.

---

## 📄 Transcrição Integral Contínua

É um papo, a gente bater papo para poder martirar na cabeça de vocês esses tópicos, até que vocês assimilem bem isso daí
Pensar estrategicamente, tá? Tudo que for fácil, pessoal, na frente quebra, é assim, sempre foi assim, tudo vai ser assim
Vocês têm que ir para o caminho que é mais seguro, mais estável, para que dê o menos trabalho para você
E a gente ganha dinheiro em cima disso, enquanto menos a gente trabalha, né pessoal?
Então aqui, pessoal, ó, pensar estrategicamente
Aqui no curso, a gente vai usar um só, porque é um cenário simples que eu vou mostrar para vocês
Mas, ó, Luiz, quero montar uma Evolution SaaS
Beleza? Um Redis só para Evolution, um Postgre só para Evolution
Luiz, eu vou ter um servidor, uma máquina dedicada
Um para caro também
Se você tem recurso, pessoal, se tem máquina disponível
Separa mais as ferramentas
Fica melhor, você fica mais independente
Tá?
Agora, se você tem menos recursos
A máquina menor, pouca memória, pouca CPU
Aí tudo bem você aglomerar mais
Você compartilhar mais um Redis, um Postgreis entre as ferramentas
A regra básica é essa
É uma situação pequena? Usa um
É uma situação que é grande ou pode ser grande? Usa mais
É bem simples, pessoal, bem simples
Banco não pode ser replicado
Lá no curso do Docker vocês aprenderam a replicar sistema
Banco não pode ser replicado
Então eu tenho que realmente ter instalações independentes, tá?
É bem simples a regrinha, tá, gente?
Mas tenha isso em mente quando for pegar um cliente
Na conversa, lá no briefing do cliente
Já pergunta
Ô fulano, ô José
Você acha que vai
Você acha que tem bastante mensagem no seu WhatsApp?
Deixa eu dar uma olhadinha aí
Você já viu lá?
O cara tem 100, 200 mensagens por dia, pessoal?
Você já falou
Opa, eu já vou pegar uma maquinazinha com um pouco mais de memória
Porque eu vou separar os heads aqui
Cada um vai ter o seu
Tá?
Então acho que é importante, pessoal
Vocês pensarem um pouco mais aqui
Gastar um pouco mais de tempo aqui
Porque vai ser um tempo muito bem investido
Não diria nem gasto
Vai ser um tempo muito bem investido, tá?
E aqui, pessoal
A gente fecha o que é obrigatório
Então é obrigatório ter um heads
É obrigatório ter um post-gree
Esse cara aqui
Já entra o que é opcional
Eu pus como opcional, pessoal
Porque ele realmente
Vamos dizer assim
Eu vou até
Colocar ele pra baixo aqui, ó
Eu fico tranquilo
Que eu vou compartilhar o mapa com vocês, tá?
Esse mapa mental com vocês aqui
Mas é assim, pessoal
Ele é opcional
Aqui
Porque realmente
Eu posso viver
Usar Evolution perfeitamente
Nunca na minha vida
Utilizar um webhook
Utilizar nada desse tipo
Ou um habit
Ou uma fila
Tudo bem eu trabalhar assim, né?
Já no universo do NHN
A gente tem que ter
Esse habit, pessoal
Ele tá aqui muito mais
Pelo NHN
Que também tá aqui
Do que pela Evolution
Mas você pode conectar um habit
Na Evolution
Então se você precisa
Por exemplo
Conectar o WhatsApp
Pra poder buscar estatística
Maravilhoso, pessoal
Pela Evolution
Você recebe ali pelo habit
Ou pelo webhook
Quem tá online
Quem escreveu
Quem entrou
Quem saiu de um grupo
Quem entrou num grupo
Você sabe tudo
Se a pessoa mandou áudio
Se a pessoa respondeu
Se a pessoa mandou
Uma mensagem nova
Você sabe tudo
Se a pessoa falou
Primeira vez com você
Então tudo isso
Pode virar estatística
Você põe numa fila
Pra poder processar
Essa informação depois
Então nesse cenário
Eu acho ok
Utilizar o habit
Só que o habit
Pessoal
Ele já é um sistema
Um pouco diferente
Desses caras aqui
Porque ele já é bruto mesmo
O habit
Aguenta uma carga enorme
Gigante de trabalho
Então
Não precisaria ter um habit
Pra cada
Um habit só
Dá conta
De funcionar
Até porque
Dentro do habit
Você tem um esquema
De virtual hosts
Você pode
Dentro dele
Logicamente
De maneira lógica
Quebrar
A instalação em partes
Então
Aqui pessoal
Poderia ter um habit só
Então
No curso
A gente vai usar
Eu tenho que mostrar
Pra vocês
Como é que funciona
Mas já adianta pessoal
Que ele é bem opcional mesmo
É melhor
Você pensar bem
Antes de instalar ele
Com o Evolution
Por exemplo
Porque pode ser
Que você não use
E já peguei
Inúmeros casos
De gente aqui
Com problema no servidor
Ocupando espaço
Porque está usando o habit
Está alimentando o habit
Mas não usa pra nada
Então
Tem opção
Que você vai utilizar
Você tem que pensar
Será que eu preciso?
Preciso
Então eu vou ensalar
Não preciso
A ferramenta funciona
Normalmente
Sem ele
Tá
E tem isso aqui pessoal
Que é novo
Isso aqui entrou na última versão
Que é o Sentry
Que é o seguinte pessoal
Toda aplicação
Toda
Toda qualquer aplicação
É
É claro que no open source
É mais difícil
Tá
Mas no mundo corporativo
É 100% dos casos
Você precisa
Observar a aplicação
Então até então
Nesse nosso
Open search
De novo
Ele peca muito nisso
Mas até então
Eu observo o servidor
Então no curso
Aqui tem um curso
De monitoramento
Você observa o servidor
Você olha
CPU
Memória
Disco
Rede
Você fica ali
Monitorando o servidor
Só que isso aí pessoal
É pro cara da infra
O cara da infra
Tem que saber
Essa casa
Que eu montei
Tá suportando as pessoas
Que moram aqui
Então esse cara
É assim
Ele gerencia a infra
Tá
O centre
Gerencia a aplicação
É como se fosse
Um médico
Monitorando as pessoas
Que moram naquela casa
Então
O cara da infra
Tem que monitorar o prédio
A casa
E o médico
Tem que vir aqui
Monitorar as pessoas
As pessoas
Tem que viver bem
E a casa
Tem que comportar elas
Então com o centre
Eu consigo saber
Né
Os erros
Da aplicação
Ele envia lá
Para o painel dele
Que tem um painel
Maravilhoso
Com o IA
A conta free dele
Atende muito bem a gente
Mas é para uma situação
Pessoal
Para quem realmente
Quer acompanhar
Fazer um pente fino
Na aplicação
Então sempre que der um erro
Ele vai registrar o erro
No centre
Sempre
Na Revolution
Qualquer tipo de exceção
Que der ali
Ele vai salvar lá
Para quem quer isso daqui
Para todo mundo
Não
É só para quem quer fazer
Esse grau de acompanhamento
Quem quer ter esse nível
De acompanhamento
Da aplicação
Será que gerou erro?
Gerou erro por quê?
Gerou erro em qual linha?
Gerou erro em qual mensagem?
Gerou erro em qual hora?
Será que foi um erro
Na aplicação?
Ou foi um erro
Numa integração?
Será que não foi o WhatsApp
Da fora do ar?
Erro pessoal
Tem tudo isso
A gente chama de trace
Junto do erro
Tem o trace
O trace é o ambiente inteiro
Dele ali
Então assim pessoal
Com o centre
Eu consigo ter essa noção
De tudo que gerar de exceção
Tudo que gerar de erro
Na aplicação
Então não é um item
Para 90% das pessoas
Se preocuparem
Mas se você
É daquele
Fala assim
Luiz
A minha presa
A minha agência
A minha urgência
Ela trabalha
Exclusivamente
Com a Evolution
O meu dia
Cara
É enviar mensagem
Do WhatsApp
O meu dia
É montar bot
O meu dia
É trabalhar nesse mercado aí
Eu já acho
Que compensa
Você investir um pouco
Mais de tempo
Para aprender isso daqui
No curso agora
A gente vai configurar
Né
Mas
Ao longo desse curso
Eu só vou configurar
Mas tem muita coisa
Para você aprender ali
Por que pessoal?
Porque ajuda você a entender
Melhor a aplicação
E também entender melhor o erro
É um erro
É um erro
Da Evolution
Ou é um erro
Da minha infra
Ou é um erro
Da maneira que eu uso
Então o erro pessoal
No mundo da programação
Ele ensina muito a gente
A gente dá muito valor
Para o erro
Tanto é que existem
Todas essas ferramentas aí
Que trabalham
Exclusivamente
Analisando o erro
Porque é através do erro
Que eu cresço
Que eu vejo
Que é um bug
Para poder reportar um bug
Ou se eu vejo
Se o bug é do lado de cá
Será que foi um bug
Que eu causei?
Então pessoal
De novo
Para a grande maioria
Não precisa
Se preocupar com um centre
Não precisa
Tá?
Mas entenda
Que agora tem
Eu queria pessoal
Que todos tivessem
O NHN também tem um centre
Só que é interno
Não é uma
Uma variável de ambiente
Que eu mudo
E configuro para mim
Deveria
Nossa
Como eu queria ter um centre
No NHN também
Mas se toda aplicação
Fizesse isso daqui
Ia ajudar muita gente
Muito, muito, muito
Muita gente
Porque eu poderia ter
Esse log
De erro
Sem ter que ir no Portainer
E olhar o log
De erro da aplicação
Lá no Portainer
Que é horrível de fazer
Mas eu dou um painel
Para poder acompanhar
Ou ver estatísticas
Ou poder observar o código
Quais são os parâmetros
Naquela mensagem
O que que tinha ali
Que deu problema
É um estouro de memória
Eu esperei
Eu esperei X de memória
E veio mais
E faltou memória
Tem uma série de fatores
Pessoal
Que ajudam o programador
A entender isso daqui
Então isso aqui
É muito bem vindo
Muito bem vindo mesmo
Tá
Então pessoal
Recatulando
Vive bem sem o Habit
Tá
Você só vai rodar o Habit
Se você precisar mesmo
Tá
E já adianta você
Que a maioria das pessoas
Não precisa do Habit
E também tem o Centre
Que vai ajudar vocês
A acompanhar
Problemas na aplicação
A gente até brinca
No mundo do desenvolvimento
Se tá dando certo
Eu não olho
A gente brinca
O Centre também pode monitorar
A aplicação
Rodando normalmente
Mas ficaria muito caro
Rodar ele assim
Geralmente você quer saber
Dos problemas
Eu quero saber
Quando é o problema
Eu quero registrar o problema
Data, hora
Quem foi que fez aquilo
Eu uso aqui pessoal
Do
Na promo web
Do Aravel
Quando ele envia
Para mim um erro
Para lá
Ele mostra tudo
Quem é o usuário logado
Qual foi data e hora
Que fez isso
O navegador da pessoa
Ele pega umas informações
Porque pode ser
Que chegue um problema
No Chrome
E não no Firefox
Então
Tudo isso aí
São informações
Que eu uso
Para poder validar
A ferramenta
Para poder testar
A ferramenta
Nossa cara
Será que se eu fizer
Esse ajuste aqui
Não resolve
Então é legal pessoal
É um sistema
Muito, muito, muito
Bem-vindo
Aqui para
Para Evolution
E por fim pessoal
Nessa parte aqui de infra
Eu vou ter aqui
O recomendado
Que é assim
Isso aqui
O obrigatório
Eu não tenho Evolution
Tá
O recomendado pessoal
É assim
Você quer dormir bem
Você quer viver bem
Você quer falar assim
Pô Luiz
Eu quero ficar sossegado
Eu quero evitar
Boa parte dos problemas
Esses dois
Entram na jogada
Que é o seguinte pessoal
Eu vou ter então
Um proxy
E um storage
O proxy pessoal
É
A gente vai usar aqui
O web share
Né
Ele tem um papel
De ser um intermediador
Entre
A sua aplicação
E o envio
Da mensagem
Então imagina o seguinte
Pessoal
É
Eu tenho aqui
A minha
Evolution
Rodando no Digital Ocean
Ou na Redner
Lá nos Estados Unidos
Eu posso pegar
Essa conexão
Eu poderia
Rodando no Brasil
Eu poderia
Só que nem todos
Os provedores
Oferecem
Máquina do Brasil
Já é um problema
Mesmo se eles oferecessem
Uma máquina do Brasil
A rede que vai estar
É uma rede de provedor
Então ainda assim
É um problema
O que o proxy faz?
Esses caras
Eles compram
Alugam a casa
Põem
Modem
Eles alugam
Sala comercial
E enche
De roteador
Quero fazer o que?
Para que você possa
A sua evolution
Lá nos Estados Unidos
Vai se comunicar
Com esse proxy
No Brasil
Por exemplo
E esse proxy
Essa máquina
É a que vai fazer
A chamada da API
Para o WhatsApp
Então o que chega
No WhatsApp
Não é a origem
Lá da Hatch
Lá do DigitalOcean
O que chega para o WhatsApp
É a origem do proxy
Então o WhatsApp
Não consegue saber
Que tem esse cara
Aqui que está chamando ele
Ele só enxerga
Esse proxy
Chamando ele
Então é como se fosse
Na sua casa
Alguém chamando
A API
Então o proxy
Pessoal
Ele é fundamental
Para uma série
De sistemas
Uma série de sistemas
Usam proxy
É muito comum
O uso dessa ferramenta
Mas para o universo
Do WhatsApp
Faz mais sentido ainda
Lembrando
Do chapeuzinho de alumínio
Que a gente brinca
Que tem a questão
Do IP
Do ISP
E tudo isso daí
Mas mesmo assim
Mesmo se não existisse
Eu ainda acho
Que é bom
Você usar um proxy
Até para ter um controle
Maior também
Das suas requisições
Tudo né
Lembrando né pessoal
Que na Evolution
Caso você use ela
Sem API oficial
Ela é uma API
Não oficial
Então o uso dela
Não é oficial
Então eu acabo
Usando esses mecanismos
Aqui como proxy
Para tentar
Disfarçar mais ainda
O uso dela
Tá
Então eu colocaria
Pessoal
E aqui no curso
A gente vai configurar
Mais para frente
Um proxy
Como recomendado
Usar sempre que possível
Um proxy
Com a Evolution
A gente vai criar
Contra lá no WebShare
Vou mostrar para vocês
Como é que conecta
É um negócio
Que você faz em dois minutos
Mas eu quero que vocês
Entendam a importância dele
Por que que tem que ter ele
Tá gente
Porque ele faz
Esse intermediário
Então não é a Evolution
Direto para o WhatsApp
É a Evolution
Vindo para o proxy
Do proxy
Vai para o WhatsApp
Tá
E aqui pessoal
Tem o que eu acho
Que é um dos pontos
Mais críticos
De todos
Que é o Storage
Aqui no curso
A gente vai usar o Minio
Mas eu também vou mostrar
Para vocês
Vou gravar uma aula extra
Mostrando para vocês
O Backblaze
Eu ia até mostrar
O Digital OSI Spaces
Mas eu acho que o Backblaze
Vai suprir mais
Para vocês a necessidade
Mas qualquer um
Desses stories
Que são compatíveis
Com o S3
Funciona
Que é o seguinte pessoal
A Evolution
O ChatWoot
A Evolution
O DeFi
E o Typebot
Eles tem uma característica
Eles são sistemas
Que se expandem
Constantemente
Então cada dia
De uso do ChatWoot
São mais mensagens
Armazenadas
Consequentemente
Você vai usando
Mais disco
Você vai usando
Mais do storage
Da sua VPS
Então quanto mais
Se conversa
No ChatWoot
Mais log
Mais mensagens
São salvas
Mais espaço
Do banco de dados
Usa
Na Evolution
Pessoal
A mesma coisa
Agora na Evolution
Você pode salvar
Praticamente tudo
No banco de dados
Dela
Quando a gente for
Configurar ela
Eu vou passar
Linha por linha
Com vocês
Para vocês verem
Com mais atenção
Isso daí
Mas o que é importante
Entender pessoal
Agora mais do que nunca
Tem que monitorar
O disco
Porque eu vou ter
A Evolution
Que pode encher o disco
Eu vou ter ali
O ChatWoot
Que pode encher o disco
Eu vou ter
O DeFi
Que pode encher o disco
Eu vou ter
O Minion
Que pode encher o disco
O Minion
Na verdade
Ele vai encher o disco
Então
É importante isso pessoal
Mais do que nunca
Ficou importante
Para vocês
Monitorarem
O disco
Tá
E a ideia do storage
É que você
E o legal dele
É que você pode
Utilizar um serviço
Externo
Para fazer isso
Que a ideia
Que é a ideia
Do Backblaze
Por exemplo
O Digital Osh Spaces
O Amazon S3
Por que?
Porque daí
Como eu sei
Que isso aqui
É um armazenamento
Infinito
Praticamente
Eu só vou
Literalmente
Armazenar itens nele
Ele tende
só a expandir. O chat
útil, pessoal, a não ser que você fique apagando
mensagem, não veja muito sentido
nisso, mas pode ser que seja esse
o seu objetivo, ele
só vai crescer. O DeFi,
mesma coisa, vai gerar log,
vai gerar histórico, o Typebot, todo mundo
que fala com você no Typebot, ele salva
um monte de registro no banco de dados
para cada uma das respostas
de cada um nodezinho de bot
que tem lá. Então, pessoal,
às vezes eu vejo os alunos meio assim
nossa, Luiz, acabou o espaço
em disco
três meses depois, seis meses
depois. Pessoal, é normal, vai acontecer isso o tempo inteiro.
Cada versão nova do celular que
sai, sai com cada vez mais espaço, porque a gente
é um acumulador. Esses sistemas
pessoal, eles são 100%
acumuladores, 100%
acumuladores. Então, é normal
você se preparar, você se precaver
para faltar espaço.
Então, são estratégias que ao longo
do curso eu passo para vocês,
mas aqui de início, o que eu vou
sugerir para vocês fazerem,
e é a sugestão mesmo,
se possível, nem usa o Minion,
nem perde seu tempo com ele.
Vai para o Backblaze,
vai para o Digital Osh Space,
o custo lá é muito pequeno,
muito pequeno.
Uma hora que você fica
mexendo por mês no Minion,
paga e, nossa,
duas, três contas desse cara aqui.
Então, a dica que eu dou para vocês ao longo do curso é
stories de pessoal,
que é um negócio que só tende a crescer,
terceiriza.
Terceiriza porque é fração de centavo de dólar
que você paga,
o giga é baratinho,
e na VPS você vai ter que ficar monitorando,
mantendo, verificando,
e você fica, meu Deus do céu,
vou ter que fazer um upgrade,
o cliente não quer pagar o upgrade,
e a máquina está acabando o disco.
É um inferno, pessoal.
Isso aqui, realmente,
o disco é o cocanhar de Aquiles de VPS,
porque ela limita para você.
Memória, não é dar um jeito.
CPU, não é dar um jeito.
Disco, não tem como dar jeito.
Não tem.
Então, é um ponto importante
de se observar ao longo do curso,
quando a gente for configurar as ferramentas.
Então, aqui, por exemplo,
você pode pagar uma conta só
e pôr ali o ChatUlt,
TypeBot, DeFi,
NHN e a Evolution.
Todo mundo só vai no mesmo bucket.
Você vai pagar ali centavos por mês.
Isso, se for muito.
Assim, então,
de novo, pessoal,
tem o Minio,
eu vou mostrar o Minio,
a gente vai usar o Minio,
mas entenda,
o problema no Minio não é técnico,
é estratégico também.
Aqui, eu pago muito pouco
e viro as costas e esqueço.
Aqui, eu não posso virar as costas.
Aqui, eu tenho que olhar o tempo inteiro.
É aqui que está o custo.
É você ter que olhar o tempo inteiro.
Tá, gente?
Então, se você pode pagar pouquinho
para não olhar,
é melhor do que você não pagar nada
e ficar olhando.
A regra básica é essa, né?
Então, aqui, pessoal,
eu tenho essa estrutura
da Evolution, né?
Essa estrutura dela como um todo
para vocês verem
como é que ela funciona, né?
Então, eu vou ter aqui
o Redis,
o Postgre,
um Proxy,
um Storage,
um Habit,
e um Sentry, né?
Numa estradação normal,
talvez eu não tenha o Habit,
talvez eu não tenha o Sentry,
mas pode ver, ó,
que eu tenho várias ferramentinhas aqui, ó,
que são extremamente necessárias
para poder rodar a ferramenta.
Então, aquela Evolution simplona
que a gente conhecia,
acabou, tá, gente?
E aqui, por fim, pessoal,
antes da gente finalizar aqui
a gravação dessa aula,
são as integrações, né?
Porque agora,
eu lembro de vocês,
a Evolution,
ela não roda sozinha.
A Evolution sozinha, pessoal,
não faz sentido.
Eu preciso de algo
acionando ela,
ela é um intermediário,
ela não é o fim, né?
Então,
eu tenho o WhatsApp,
eu tenho a Evolution
e eu tenho as minhas aplicações.
Então, aqui, pessoal,
vai entrar mais uma pancada
de ferramentas
para você monitorar.
Um ChatWoot
para você poder monitorar,
um ChatWoot
tem um Banco Postgre,
tem o Redis
e tem dois serviços.
Eu vou ter um TypeBot
que vai ter um Banco de Dados
Postgre e vai ter
outros dois serviços.
Eu vou ter um DeFi
que vai ter o DeFi
que são dois,
três serviços
e vou ter mais uns
três ou quatro containers
rodando junto com ele.
Então, aqui, pessoal,
cada integração
que você for colocar aqui
do ChatWoot,
TypeBot, DeFi,
você vai acarretar
para você
mais gerenciamento,
mais complexidade
na sua infra.
Então, quando você
for negociar
uma Evolution,
quando você for
oferecer um contrato,
oferecer uma proposta
para um cliente,
vai ser necessário, pessoal,
vocês colocarem
manutenção nela.
Eu arrisco dizer
para vocês,
pelo que eu ouvi,
a gente está aí
há quase dois meses
usando a Evolution 2,
quinzenal.
Quinzenal seria
um valor bom inicial
para você poder olhar
uma Evolution,
olhar aqui os componentes,
olhar disco,
olhar memória,
olhar CPU,
olhar log,
olhar se está tudo funcionando,
quinzenalmente.
então,
abre,
eu pus aqui
no modelo de negócio,
abre vaga
para manutenção,
de você
ser um especialista
e manter as coisas
funcionando.
A sua função
é
consertar
sistemas.
E aqui, pessoal,
calculo por cima,
são 12 ou 13 serviços
que vocês vão
ter que lidar
num servidor
ou dois servidores
para ter tudo isso
rodando.
Então,
não é mais
uma integração
simples,
não é mais
uma brincadeira
simples.
O negócio ficou
complexo, pessoal,
e ficou bem complexo,
tá?
Aqui eu coloquei,
pessoal,
para vocês também
um pouco de modelo
de negócio,
que é o seguinte,
eu vou falar um pouco
no curso com vocês
sobre isso também.
Como que vocês
podem oferecer
serviços de Evolution,
serviços
para o cliente final,
como que vocês
podem oferecer
manutenção de Evolution
para quem hospeda
e gerencia
a Evolution
e também,
pessoal,
nesse modelo
que está aqui
da Evolution
hoje,
essa Evolution
2 aqui,
eu acho que
é a Evolution
mais SaaS
de todas.
Dá para ter
um SaaS
legal
com a Evolution
hoje,
você oferecendo
somente
a API,
já dá,
ainda mais com
a opção de proxy
aqui,
e o storage,
dá para você
manter um SaaS
legal mesmo
de Evolution.
Quero ver quem
vai ser o primeiro
a montar isso daí,
um grande SaaS
de Evolution.
SaaS,
SaaS mesmo,
aquele SaaS
que você entra logo
e está lá
o usuário
sempre
para você
poder utilizar,
porque é um mercado
que,
desse modo
que está aqui,
pessoal,
a estrutura dela,
a infra dela,
o projeto dela
está perfeito
para virar um SaaS,
a Evolution.
Então,
eu acho que
chegou na hora
de começar a surgir
esses micro SaaS
que oferecem
API,
que oferecem
sistemas menores,
mais especializados,
no caso da Evolution.
Então,
ficou legal,
mas aqui na área
de serviço
e de manutenção,
pessoal,
tem muita,
muita,
muita coisa
para a gente
poder fazer aqui
e que eu tenho certeza
que vocês vão ser
muito criativos
aí na hora
de lidar com isso daí,
na hora de vocês
fazerem as coisas
acontecerem aqui
com a Evolution,
tá gente?
Então,
antes de fechar
aqui o vídeo,
tá?
Das integrações,
a gente vai cobrir
todos no curso,
ChatWood,
TypeBot,
OpenAI,
DeFi,
lembrando que o único
que é externo aqui
é o OpenAI,
todos os outros
também são
auto-hospedados
e também você
vai ser o responsável
por lidar.
Então,
de novo,
pessoal,
deu um problema
na Evolution,
atrapalha o DeFi.
Deu um problema
no TypeBot,
atrapalha o menu
seu da Evolution.
Deu um problema
no ChatWood,
atrapalha tudo.
Então,
é importante entender,
pessoal,
que agora,
nesse cenário,
nesse setup
que a Evolution
chegou agora,
vocês vão ter
muito,
muito,
muito mais trabalho
mesmo
para poder lidar
e isso é bom.
Isso não é ruim,
pessoal,
isso é bom
porque a Evolution
deu um passo
muito grande
para frente,
né?
Ela mudou
de prateleira,
pessoal,
mudou de prateleira.
Em consequência,
vocês que
trabalham com ela
têm que também
acompanhar a prateleira,
senão pode ficar
para trás.
o mercado é assim,
pessoal,
o mercado dita a regra.
O NHN muda,
DeFi muda.
Estava todo mundo
muito feliz com o Flowise
até que chegou o DeFi.
Deixou todo mundo
do Flowise
de calça curta.
E assim vai,
o NHN,
daqui a pouco
tem outro sistema
que vem e cresce também.
Então,
é importantíssimo,
gente,
é importantíssimo
vocês enxergarem
isso como oportunidade,
enxergarem isso
como,
nossa, Luiz,
legal,
eu não tinha pensado
que eu vou ter
tudo isso para manter.
Então,
aqui na minha propostinha
que eu mando para os clientes,
eu vou colocar lá
um item lá
no orçamento
que é a manutenção recorrente,
uma recorrência
de manutenção
da ferramenta.
Pessoal,
o cara vai ter
IA,
Typebot,
DeFi,
ChatWoot,
ele tem que te pagar
uma manutenção disso,
não é possível,
porque vai exigir
manutenção.
isso aqui não funciona
sozinho,
não se engane,
tá?
E também,
assim,
vocês vão ver no curso
que é muito fácil
instalar,
o problema é manter,
o problema é conectar
e fazer as conexões
funcionarem,
é vocês fazerem
o monitoramento
das ferramentas,
tá?
Porque vai exigir,
pessoal,
não tem como não
exigir,
tá?
Então,
o objetivo da aula
aqui é só passar
com vocês mesmos,
mesmo essa questão
da Evolution,
os principais pontos
dela,
os módulos dela,
as possibilidades
dela,
e deixar bem claro
para vocês aqui,
já na primeira aula,
no primeiro vídeo
do curso,
tá?
Que vocês não vão
poder virar para trás
e falar assim,
ah,
deixei rodando lá,
cai a Evolution,
pessoal,
não vai colar mais
isso daí.
Vocês vão ter que
gerenciar do mesmo
modo que gerencia
um NHN,
do mesmo modo
que já gerenciava
um ChatWoot,
um Typebot ali,
o DeFi também
é bem chatinho
de gerenciar,
então,
ficou mais complexo.
Eu gosto,
é a minha área,
então eu fico muito feliz
de ter a possibilidade
de gravar curso disso,
mas eu sei que para vocês aí
que tem 10,
15 clientes,
você é uma dor de cabeça
muito grande
gerenciar isso aí
e fico alerta
para vocês deixarem
sempre no contrato
de vocês,
sempre essa cláusula
falando assim,
olha,
vai ter manutenção
recorrente.
mesmo que o cliente
cancele com você,
ele vai ter que achar
outro para fazer
manutenção,
pessoal,
porque não dá
para colocar isso aí
para o cliente
oferecer para ele
como algo
que se sustenta,
ele não se sustenta,
ele precisa
de acompanhamento.
Pessoal,
obrigado pela aula aí,
hein?
Valeu,
até a próxima aula.
