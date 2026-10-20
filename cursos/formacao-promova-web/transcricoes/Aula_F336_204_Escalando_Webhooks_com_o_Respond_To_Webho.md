---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "15 Configurações de Escalabilidade do N8N (Devops)"
tag: "#F336"
message_id: 338
tamanho_mb: 57.89
atualizado: 2026-10-19
---

# #F336 204. Escalando Webhooks com o Respond To Webhookv

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `15 Configurações de Escalabilidade do N8N (Devops)`
- **Tamanho do Arquivo Original:** `57.89 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Então vocês viram que o Webhook roda esse primeiro Node, no container do Webhook, aquilo ali acabou, ele rodou o primeiro, salvou, acabou, o restante continua em outro container, só que tem uma situação no N8N pessoal, que é uma grande armadilha, e quem é aluno da PromovWeb não vai cair nessa armadilha,
[00:29 - 00:31] Porque vocês vão aprender isso aqui agora
[00:31 - 00:35] O Webhook pessoal, ele tem dois modos de funcionar
[00:35 - 00:40] Então você tem aqui, o modo de ele responder de imediato
[00:40 - 00:43] E ele pode responder tardio
[00:43 - 00:46] Esse responder tardio pode ser o que?
[00:46 - 00:49] Você utilizar aqui o Node responde to Webhook
[00:49 - 00:53] Ou você responder só quando o último Node completar
[00:53 - 00:57] Nesse caso aqui pessoal, por ele estar como imediato
[00:57 - 00:59] Vai acontecer aquela magia da aula anterior
[00:59 - 01:03] De você poder receber o Webhook sem o Worker estar funcionando
[01:03 - 01:11] Então ele vai receber aquilo ali, ele vai salvar no banco, ele vai colocar no HEADS na fila e ele vai responder
[01:11 - 01:14] Um 200 aqui, ele vai responder para mim isso daqui ó
[01:14 - 01:16] Workflow was started
[01:16 - 01:16] O que significa?
[01:16 - 01:16] O que significa?
[01:16 - 01:17] O que significa?
[01:17 - 01:20] Ah Luiz, fiz o que eu tinha que fazer e ok tá?
[01:20 - 01:28] É uma resposta que ele dá para uma API, para algum sistema para informar que olha, deu tudo certo da minha parte, entendeu?
[01:28 - 01:34] O que não vai dar certo depois é a parte do Worker rodar, mas pelo menos a parte do Webhook funcionou
[01:34 - 01:37] Porque eu configurei para responder de imediato
[01:37 - 01:41] Se eu venho aqui pessoal, e coloco usando o responde to Webhook
[01:41 - 01:43] Eu vou colocar um para vocês verem aqui ó
[01:43 - 01:47] Responde to Webhook
[01:47 - 01:51] Então eu vou configurar ele aqui simplão mesmo, eu vou pôr um
[01:51 - 01:55] Para ele responder um texto aqui, é um agora vai, famoso agora vai
[01:55 - 01:58] Pessoal, você sabe que é uma regra da vida né?
[01:58 - 02:02] Tudo que tem que funcionar, vocês vão na esperança do agora vai, né?
[02:02 - 02:03] Tem que ter um agora vai ali
[02:03 - 02:10] Que vocês não tem noção de como é que aparece agora vai em comentário de código, de stack, de tudo
[02:10 - 02:13] Todo mundo tem uma versão agora vai de alguma coisa aí
[02:13 - 02:15] Então pessoal, o que vai acontecer aqui?
[02:16 - 02:18] Eu vou receber a requisição aqui no Webhook
[02:18 - 02:24] Ele vai jogar esse node set lá para o Worker
[02:24 - 02:26] O Worker vai começar a processar o meu workflow
[02:26 - 02:31] Ele vai pegar, ele vai processar esse último node aqui
[02:31 - 02:36] Ele vai informar para o Webhook que olha, terminei de processar
[02:36 - 02:41] O Webhook vai voltar o processamento para o container do Webhook
[02:41 - 02:46] Ele vai pegar o conteúdo agora vai que está aqui e vai responder para mim
[02:46 - 02:48] Então olha só, se eu vim aqui e rodo
[02:48 - 02:53] Ele retornou para mim um agora vai
[02:53 - 02:53] Está vendo aqui ó
[02:53 - 02:55] Então funcionou
[02:55 - 02:58] Vocês podem ver lá em cima no navegador que não está rodando
[02:58 - 03:02] Agora se eu vier aqui e matar o meu Worker
[03:02 - 03:02] Olha só
[03:02 - 03:05] Ele não vai pegar aquele set que está ali
[03:05 - 03:07] Ele vai pegar esse set aqui ó
[03:07 - 03:09] Esse aqui no Webhook
[03:09 - 03:11] Esses dois no Worker
[03:11 - 03:15] Quando terminar ele vai pegar o conteúdo desse último aqui
[03:15 - 03:18] E o container do Webhook vai responder
[03:18 - 03:21] Então eu fui lá e matei o meu Worker aqui
[03:21 - 03:22] Se eu rodar agora
[03:22 - 03:25] Pode ver pessoal que lá em cima está rodando
[03:25 - 03:26] Não sei se vocês conseguem ver ali
[03:26 - 03:27] Mas ele não respondeu para mim ainda
[03:27 - 03:29] Lá em cima está rodando ainda
[03:29 - 03:30] Por que pessoal?
[03:30 - 03:33] Porque o Node Webhook ele recebeu a requisição
[03:33 - 03:35] E esse cara aqui não continua
[03:35 - 03:37] Ele está ali empacando o processo
[03:37 - 03:38] Então ele recebeu
[03:38 - 03:40] Ele jogou para a fila
[03:40 - 03:42] Para algum Worker poder pegar
[03:42 - 03:43] E não tem nenhum Worker para pegar
[03:43 - 03:44] Eu matei o Worker
[03:44 - 03:46] Então ele vai ficar ali ó
[03:46 - 03:47] Ele fica ali pensando
[03:47 - 03:48] Vai ficar ali pensando
[03:48 - 03:49] Ele vai
[03:49 - 03:51] Ele criou a execução aqui ó
[03:51 - 03:51] Pode ver
[03:51 - 03:52] Ele está como running aqui
[03:52 - 03:54] Então ele está rodando
[03:54 - 03:56] Na cabeça dele está rodando
[03:56 - 03:56] Está lá
[03:56 - 03:57] 30 segundos rodando
[03:57 - 03:59] Se eu venho agora aqui
[03:59 - 04:01] E crio o meu Worker de novo
[04:01 - 04:02] Eu vou vir aqui ó
[04:02 - 04:03] Eu vou recriar o meu Worker
[04:03 - 04:08] Eu vou rodar aqui o meu stack do Worker
[04:08 - 04:11] Vocês vão ver que aí
[04:11 - 04:12] Ele vai começar a rodar
[04:12 - 04:13] E lá em cima
[04:13 - 04:13] Olha lá
[04:13 - 04:14] Terminou ó
[04:14 - 04:15] Respondeu de novo para mim
[04:15 - 04:15] Agora vai
[04:15 - 04:16] Está vendo ó
[04:16 - 04:17] E aí aqui ele vai marcar
[04:17 - 04:18] Daqui a pouquinho ele marca
[04:18 - 04:19] Como executado também
[04:19 - 04:21] É que essa telinha dele
[04:21 - 04:22] Não é síncrona né
[04:22 - 04:23] Então eu tenho que recarregar
[04:23 - 04:23] Para mostrar
[04:23 - 04:24] Agora rodou
[04:24 - 04:26] Demorou 50 segundos para rodar
[04:26 - 04:26] Está vendo
[04:26 - 04:27] Mas ele pegou esse cara
[04:27 - 04:29] No Webhook
[04:29 - 04:30] Jogou esse cara para o Worker
[04:30 - 04:32] O Worker processou esse
[04:32 - 04:33] Processou esse
[04:33 - 04:35] O Webhook ficou amarrado
[04:35 - 04:35] Segurando
[04:35 - 04:37] O Webhook está esperando
[04:37 - 04:38] O Worker terminar
[04:38 - 04:39] A hora que o Worker terminar
[04:39 - 04:41] O Webhook vai pegar
[04:41 - 04:42] O conteúdo do Responde
[04:42 - 04:43] Do Webhook
[04:43 - 04:45] E vai responder a requisição
[04:45 - 04:46] Isso aqui é perigoso pessoal
[04:46 - 04:47] Pelo seguinte
[04:47 - 04:49] Todo sistema
[04:49 - 04:50] Vai ter um limite ali
[04:50 - 04:52] Então vocês viram aqui
[04:52 - 04:52] Por exemplo
[04:52 - 04:54] A gente configurou aqui
[04:54 - 04:55] Deixa eu abrir para vocês verem aqui
[04:55 - 04:57] O meu esqueminha
[04:57 - 05:00] Esse meu esqueminha aqui ó
[05:00 - 05:01] Que eu vou ter uma réplica
[05:01 - 05:02] Que vai aguentar
[05:02 - 05:04] Uma quantidade de requisições
[05:04 - 05:06] Então vamos chutar aqui
[05:06 - 05:07] Aqui eu estou supondo
[05:07 - 05:07] Tá pessoal
[05:07 - 05:08] Aqui é muito relativo
[05:08 - 05:10] Não tem como medir exatamente isso
[05:10 - 05:11] Mas vamos dizer
[05:11 - 05:13] Que cada Webhook meu
[05:13 - 05:13] Aguenta
[05:13 - 05:15] 20 requisições
[05:15 - 05:16] Paralelas
[05:16 - 05:18] Então esse cara aqui
[05:18 - 05:19] Vocês viram
[05:19 - 05:20] Quando eu matei o Worker
[05:20 - 05:21] Ele ficou pensando
[05:21 - 05:23] Se chegar uma outra requisição
[05:23 - 05:26] Eu vou ter duas pensando
[05:26 - 05:27] Vai chegar outra
[05:27 - 05:29] Eu vou ter três pensando
[05:29 - 05:30] A hora que chegar
[05:30 - 05:33] A vigésima requisição
[05:33 - 05:34] Vamos supor que ele vai aguentar 20
[05:34 - 05:37] Chegou a vigésima requisição
[05:37 - 05:38] Ele vai ficar esperando
[05:38 - 05:39] A vigésima primeira
[05:39 - 05:41] Ele vai negar
[05:41 - 05:42] Então ele vai falar assim
[05:42 - 05:43] Olha
[05:43 - 05:44] O seu servidor web
[05:44 - 05:44] Eu falo assim
[05:44 - 05:46] Não consigo mais
[05:46 - 05:46] Cara
[05:46 - 05:47] Para mim já deu
[05:47 - 05:47] Entendeu?
[05:47 - 05:50] Eu tenho tanto processo
[05:50 - 05:50] Rodando
[05:50 - 05:52] Porque o servidor web
[05:52 - 05:52] Pessoal
[05:52 - 05:53] Foi feito para processar
[05:53 - 05:54] Responder
[05:54 - 05:54] Acabou
[05:54 - 05:55] Processou
[05:55 - 05:55] Respondeu
[05:55 - 05:56] Acabou
[05:56 - 05:56] Aqui não
[05:56 - 05:57] Aqui ele recebeu
[05:57 - 05:59] Ele está processando
[05:59 - 06:00] Ele não respondeu ainda
[06:00 - 06:01] Porque ele vai esperar
[06:01 - 06:02] O Worker trabalhar
[06:02 - 06:03] Para daí ele pegar
[06:03 - 06:04] O que o Worker trabalhou
[06:04 - 06:06] E poder responder
[06:06 - 06:07] Então quem trabalha
[06:07 - 06:09] Com o Responde to Webhook
[06:09 - 06:10] Tem que escalar
[06:10 - 06:10] Pessoal
[06:10 - 06:11] Tem que criar a réplica
[06:11 - 06:13] De preferência
[06:13 - 06:15] Criar nesse modelo
[06:15 - 06:16] Aqui que vocês viram
[06:16 - 06:17] Então a Luiz
[06:17 - 06:17] Eu tenho aqui
[06:17 - 06:19] Um ou dois endpoints
[06:19 - 06:19] Meu
[06:19 - 06:20] Que eu vou utilizar
[06:20 - 06:22] O Responde to Webhook nele
[06:22 - 06:23] Pessoal
[06:23 - 06:23] Eu aconselho
[06:23 - 06:24] Que você venha aqui
[06:24 - 06:26] E faça esse modelo
[06:26 - 06:28] De escalabilidade
[06:28 - 06:28] Tá bom?
[06:28 - 06:29] Você pode fazer
[06:29 - 06:30] O mais genérico
[06:30 - 06:31] Que é só criar a réplica
[06:31 - 06:32] Pode
[06:32 - 06:33] Só que se você
[06:33 - 06:34] For um cara
[06:34 - 06:35] Muito azarado
[06:35 - 06:36] Pode ser que ele
[06:36 - 06:37] Consuma todas as suas réplicas
[06:37 - 06:38] Também
[06:38 - 06:39] Então é muito melhor
[06:39 - 06:41] Você isolar o problema
[06:41 - 06:41] Então pessoal
[06:41 - 06:42] Luiz
[06:42 - 06:42] Eu tenho esse cara aqui
[06:42 - 06:43] Cara
[06:43 - 06:44] E ele fica um minuto
[06:44 - 06:45] Processando ali
[06:45 - 06:45] Pessoal
[06:45 - 06:47] Um minuto processando
[06:47 - 06:48] Você recebendo vários
[06:48 - 06:50] Qualquer outro
[06:50 - 06:50] Webhook que chegar
[06:50 - 06:51] Ele nega
[06:51 - 06:52] Ele perde
[06:52 - 06:53] Então é muito comum
[06:53 - 06:54] Em consultoria
[06:54 - 06:54] Pessoal
[06:54 - 06:55] Eu pegar esse cenário
[06:55 - 06:56] De o pessoal
[06:56 - 06:57] Usar o Responde to Webhook
[06:57 - 06:59] Porque tem APIs
[06:59 - 06:59] Que elas precisam
[06:59 - 07:01] De uma resposta específica
[07:01 - 07:03] As vezes vocês usam ele
[07:03 - 07:04] Para gerar API
[07:04 - 07:05] Para o AppSmith
[07:05 - 07:06] Para o Tooljet
[07:06 - 07:07] Para o Flutter Flow
[07:07 - 07:07] Então você vai usar o
[07:07 - 07:08] Então você vai usar o
[07:08 - 07:08] Então você vai usar o
[07:08 - 07:09] Responde to Webhook
[07:09 - 07:11] Para poder formatar melhor
[07:11 - 07:13] A resposta da requisição
[07:13 - 07:15] Está ok em fazer isso
[07:15 - 07:17] Só nunca esqueça
[07:17 - 07:19] Desse modo de operação dele
[07:19 - 07:20] Que enquanto ele não responde
[07:20 - 07:22] Ele segura o processo
[07:22 - 07:23] E o seu NHN
[07:23 - 07:25] Vai ter um limite de processo
[07:25 - 07:27] Pode ser que não sobe o processo
[07:27 - 07:29] Para outras execuções dele
[07:29 - 07:30] A primeira regra é
[07:30 - 07:32] Criar réplicas
[07:32 - 07:33] A segunda regra
[07:33 - 07:34] E é a que eu mais recomendo
[07:34 - 07:35] Para vocês é
[07:35 - 07:36] Cria um serviço
[07:36 - 07:38] Específico
[07:38 - 07:39] Para esses endpoints
[07:39 - 07:39] Seus aí
[07:39 - 07:40] Para essas APIs
[07:40 - 07:42] Que vão trabalhar
[07:42 - 07:42] Dessa maneira
[07:42 - 07:43] De ficar usando
[07:43 - 07:44] O Responde to Webhook
[07:44 - 07:45] Isso aqui pessoal
[07:45 - 07:46] É o campeão
[07:46 - 07:47] De afogamento
[07:47 - 07:48] De NHN
[07:48 - 07:49] De você falar
[07:49 - 07:49] São Luiz
[07:49 - 07:50] Chega uma hora do dia
[07:50 - 07:52] Que trava
[07:52 - 07:53] Trava o meu Webhook
[07:53 - 07:54] Você vai olhar pessoal
[07:54 - 07:54] Está lá
[07:54 - 07:56] 4, 5 workflows
[07:56 - 07:57] Com Responde to Webhook
[07:57 - 07:58] Somando eles
[07:58 - 07:59] Eles estão
[07:59 - 08:00] Recebendo requisições
[08:00 - 08:01] E não sobra espaço
[08:01 - 08:02] Para mais ninguém
[08:02 - 08:03] Então fica a dica
[08:03 - 08:04] Para vocês pessoal
[08:04 - 08:05] Esse aqui é um grande
[08:05 - 08:06] Gargalo do NHN
[08:06 - 08:08] Vocês viram que o Swarm
[08:08 - 08:09] Ajuda a gente
[08:09 - 08:10] A resolver esse gargalo
[08:10 - 08:11] É uma maneira
[08:11 - 08:12] Que o NHN tem
[08:12 - 08:13] De você poder montar
[08:13 - 08:14] Uma API no code
[08:14 - 08:15] E eu acho isso muito legal
[08:15 - 08:16] Mas tem que saber
[08:16 - 08:18] Da contrapartida
[08:18 - 08:18] Tem que saber
[08:18 - 08:19] Do que acontece
[08:19 - 08:20] Para você
[08:20 - 08:21] Não só de benefício
[08:21 - 08:22] Mas de prejuízo
[08:22 - 08:22] Para você ali
[08:22 - 08:24] Então é importante
[08:24 - 08:25] Ter sempre isso em mente
[08:25 - 08:27] Vá usar o Responde to Webhook
[08:27 - 08:29] É um NHN grande
[08:29 - 08:30] Vai ser um endereço
[08:30 - 08:31] Que vai receber
[08:31 - 08:32] Muita requisição
[08:32 - 08:34] E você vai ter que colocar
[08:34 - 08:35] O Responde to nele
[08:35 - 08:36] Então agora vocês vão ter
[08:36 - 08:37] Aqui esse workflow
[08:37 - 08:38] Para você vir aqui
[08:38 - 08:39] E criar um servicinho
[08:39 - 08:40] Específico para ele
[08:40 - 08:41] Falar assim
[08:41 - 08:41] Luiz
[08:41 - 08:42] Eu estou isolando
[08:42 - 08:43] Esse cara aqui
[08:43 - 08:44] Para que ele não crie problema
[08:44 - 08:46] Se der algum problema
[08:46 - 08:46] Pelo menos
[08:46 - 08:47] Deu problema
[08:47 - 08:48] Só com ele
[08:48 - 08:49] Não deu problema
[08:49 - 08:49] Com os meus outros
[08:49 - 08:50] Webhooks
[08:50 - 08:51] Que eu também não posso parar
[08:51 - 08:53] Então a regra geral
[08:53 - 08:53] Pessoal
[08:53 - 08:54] De escalar o Webhook
[08:54 - 08:55] Do NHN
[08:55 - 08:57] É criar réplicas
[08:57 - 08:59] E se possível
[08:59 - 09:00] Isolar os casos
[09:00 - 09:00] Tá bom
[09:00 - 09:03] Essa é a chave
[09:03 - 09:03] Para poder escalar
[09:03 - 09:04] O Webhook
[09:04 - 09:05] Do NHN

---

## 📄 Transcrição Integral Contínua

Então vocês viram que o Webhook roda esse primeiro Node, no container do Webhook, aquilo ali acabou, ele rodou o primeiro, salvou, acabou, o restante continua em outro container, só que tem uma situação no N8N pessoal, que é uma grande armadilha, e quem é aluno da PromovWeb não vai cair nessa armadilha,
Porque vocês vão aprender isso aqui agora
O Webhook pessoal, ele tem dois modos de funcionar
Então você tem aqui, o modo de ele responder de imediato
E ele pode responder tardio
Esse responder tardio pode ser o que?
Você utilizar aqui o Node responde to Webhook
Ou você responder só quando o último Node completar
Nesse caso aqui pessoal, por ele estar como imediato
Vai acontecer aquela magia da aula anterior
De você poder receber o Webhook sem o Worker estar funcionando
Então ele vai receber aquilo ali, ele vai salvar no banco, ele vai colocar no HEADS na fila e ele vai responder
Um 200 aqui, ele vai responder para mim isso daqui ó
Workflow was started
O que significa?
O que significa?
O que significa?
Ah Luiz, fiz o que eu tinha que fazer e ok tá?
É uma resposta que ele dá para uma API, para algum sistema para informar que olha, deu tudo certo da minha parte, entendeu?
O que não vai dar certo depois é a parte do Worker rodar, mas pelo menos a parte do Webhook funcionou
Porque eu configurei para responder de imediato
Se eu venho aqui pessoal, e coloco usando o responde to Webhook
Eu vou colocar um para vocês verem aqui ó
Responde to Webhook
Então eu vou configurar ele aqui simplão mesmo, eu vou pôr um
Para ele responder um texto aqui, é um agora vai, famoso agora vai
Pessoal, você sabe que é uma regra da vida né?
Tudo que tem que funcionar, vocês vão na esperança do agora vai, né?
Tem que ter um agora vai ali
Que vocês não tem noção de como é que aparece agora vai em comentário de código, de stack, de tudo
Todo mundo tem uma versão agora vai de alguma coisa aí
Então pessoal, o que vai acontecer aqui?
Eu vou receber a requisição aqui no Webhook
Ele vai jogar esse node set lá para o Worker
O Worker vai começar a processar o meu workflow
Ele vai pegar, ele vai processar esse último node aqui
Ele vai informar para o Webhook que olha, terminei de processar
O Webhook vai voltar o processamento para o container do Webhook
Ele vai pegar o conteúdo agora vai que está aqui e vai responder para mim
Então olha só, se eu vim aqui e rodo
Ele retornou para mim um agora vai
Está vendo aqui ó
Então funcionou
Vocês podem ver lá em cima no navegador que não está rodando
Agora se eu vier aqui e matar o meu Worker
Olha só
Ele não vai pegar aquele set que está ali
Ele vai pegar esse set aqui ó
Esse aqui no Webhook
Esses dois no Worker
Quando terminar ele vai pegar o conteúdo desse último aqui
E o container do Webhook vai responder
Então eu fui lá e matei o meu Worker aqui
Se eu rodar agora
Pode ver pessoal que lá em cima está rodando
Não sei se vocês conseguem ver ali
Mas ele não respondeu para mim ainda
Lá em cima está rodando ainda
Por que pessoal?
Porque o Node Webhook ele recebeu a requisição
E esse cara aqui não continua
Ele está ali empacando o processo
Então ele recebeu
Ele jogou para a fila
Para algum Worker poder pegar
E não tem nenhum Worker para pegar
Eu matei o Worker
Então ele vai ficar ali ó
Ele fica ali pensando
Vai ficar ali pensando
Ele vai
Ele criou a execução aqui ó
Pode ver
Ele está como running aqui
Então ele está rodando
Na cabeça dele está rodando
Está lá
30 segundos rodando
Se eu venho agora aqui
E crio o meu Worker de novo
Eu vou vir aqui ó
Eu vou recriar o meu Worker
Eu vou rodar aqui o meu stack do Worker
Vocês vão ver que aí
Ele vai começar a rodar
E lá em cima
Olha lá
Terminou ó
Respondeu de novo para mim
Agora vai
Está vendo ó
E aí aqui ele vai marcar
Daqui a pouquinho ele marca
Como executado também
É que essa telinha dele
Não é síncrona né
Então eu tenho que recarregar
Para mostrar
Agora rodou
Demorou 50 segundos para rodar
Está vendo
Mas ele pegou esse cara
No Webhook
Jogou esse cara para o Worker
O Worker processou esse
Processou esse
O Webhook ficou amarrado
Segurando
O Webhook está esperando
O Worker terminar
A hora que o Worker terminar
O Webhook vai pegar
O conteúdo do Responde
Do Webhook
E vai responder a requisição
Isso aqui é perigoso pessoal
Pelo seguinte
Todo sistema
Vai ter um limite ali
Então vocês viram aqui
Por exemplo
A gente configurou aqui
Deixa eu abrir para vocês verem aqui
O meu esqueminha
Esse meu esqueminha aqui ó
Que eu vou ter uma réplica
Que vai aguentar
Uma quantidade de requisições
Então vamos chutar aqui
Aqui eu estou supondo
Tá pessoal
Aqui é muito relativo
Não tem como medir exatamente isso
Mas vamos dizer
Que cada Webhook meu
Aguenta
20 requisições
Paralelas
Então esse cara aqui
Vocês viram
Quando eu matei o Worker
Ele ficou pensando
Se chegar uma outra requisição
Eu vou ter duas pensando
Vai chegar outra
Eu vou ter três pensando
A hora que chegar
A vigésima requisição
Vamos supor que ele vai aguentar 20
Chegou a vigésima requisição
Ele vai ficar esperando
A vigésima primeira
Ele vai negar
Então ele vai falar assim
Olha
O seu servidor web
Eu falo assim
Não consigo mais
Cara
Para mim já deu
Entendeu?
Eu tenho tanto processo
Rodando
Porque o servidor web
Pessoal
Foi feito para processar
Responder
Acabou
Processou
Respondeu
Acabou
Aqui não
Aqui ele recebeu
Ele está processando
Ele não respondeu ainda
Porque ele vai esperar
O Worker trabalhar
Para daí ele pegar
O que o Worker trabalhou
E poder responder
Então quem trabalha
Com o Responde to Webhook
Tem que escalar
Pessoal
Tem que criar a réplica
De preferência
Criar nesse modelo
Aqui que vocês viram
Então a Luiz
Eu tenho aqui
Um ou dois endpoints
Meu
Que eu vou utilizar
O Responde to Webhook nele
Pessoal
Eu aconselho
Que você venha aqui
E faça esse modelo
De escalabilidade
Tá bom?
Você pode fazer
O mais genérico
Que é só criar a réplica
Pode
Só que se você
For um cara
Muito azarado
Pode ser que ele
Consuma todas as suas réplicas
Também
Então é muito melhor
Você isolar o problema
Então pessoal
Luiz
Eu tenho esse cara aqui
Cara
E ele fica um minuto
Processando ali
Pessoal
Um minuto processando
Você recebendo vários
Qualquer outro
Webhook que chegar
Ele nega
Ele perde
Então é muito comum
Em consultoria
Pessoal
Eu pegar esse cenário
De o pessoal
Usar o Responde to Webhook
Porque tem APIs
Que elas precisam
De uma resposta específica
As vezes vocês usam ele
Para gerar API
Para o AppSmith
Para o Tooljet
Para o Flutter Flow
Então você vai usar o
Então você vai usar o
Então você vai usar o
Responde to Webhook
Para poder formatar melhor
A resposta da requisição
Está ok em fazer isso
Só nunca esqueça
Desse modo de operação dele
Que enquanto ele não responde
Ele segura o processo
E o seu NHN
Vai ter um limite de processo
Pode ser que não sobe o processo
Para outras execuções dele
A primeira regra é
Criar réplicas
A segunda regra
E é a que eu mais recomendo
Para vocês é
Cria um serviço
Específico
Para esses endpoints
Seus aí
Para essas APIs
Que vão trabalhar
Dessa maneira
De ficar usando
O Responde to Webhook
Isso aqui pessoal
É o campeão
De afogamento
De NHN
De você falar
São Luiz
Chega uma hora do dia
Que trava
Trava o meu Webhook
Você vai olhar pessoal
Está lá
4, 5 workflows
Com Responde to Webhook
Somando eles
Eles estão
Recebendo requisições
E não sobra espaço
Para mais ninguém
Então fica a dica
Para vocês pessoal
Esse aqui é um grande
Gargalo do NHN
Vocês viram que o Swarm
Ajuda a gente
A resolver esse gargalo
É uma maneira
Que o NHN tem
De você poder montar
Uma API no code
E eu acho isso muito legal
Mas tem que saber
Da contrapartida
Tem que saber
Do que acontece
Para você
Não só de benefício
Mas de prejuízo
Para você ali
Então é importante
Ter sempre isso em mente
Vá usar o Responde to Webhook
É um NHN grande
Vai ser um endereço
Que vai receber
Muita requisição
E você vai ter que colocar
O Responde to nele
Então agora vocês vão ter
Aqui esse workflow
Para você vir aqui
E criar um servicinho
Específico para ele
Falar assim
Luiz
Eu estou isolando
Esse cara aqui
Para que ele não crie problema
Se der algum problema
Pelo menos
Deu problema
Só com ele
Não deu problema
Com os meus outros
Webhooks
Que eu também não posso parar
Então a regra geral
Pessoal
De escalar o Webhook
Do NHN
É criar réplicas
E se possível
Isolar os casos
Tá bom
Essa é a chave
Para poder escalar
O Webhook
Do NHN
