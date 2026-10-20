---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F252"
message_id: 254
tamanho_mb: 99.3
atualizado: 2026-10-19
---

# #F252 120. Incrementando Valores com o Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `99.3 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Uma outra utilização interessante do Redis que ele tem aqui é que você pode criar contadores. É interessante, pessoal, você notar que tem alguns sistemas, tem algumas integrações que você vai fazer que ele te dá uma cota diária, por exemplo. Então eu montei um workflow aqui que tem para seguir essa mesma linha de raciocínio. É só você baixar esse workflow e importar no seu Ntn. Então eu vou mostrar para vocês como é que funcionaria aqui essa questão do contador.
[00:28 - 00:44] Olha só, ao longo do dia você vai receber aqui requisições de uma API e você pode utilizar aqui, eu vou verificar o valor da minha chave contador e eu vou armazenar ela aqui no contador.
[00:45 - 00:54] Eu vou verificar se esse meu contador é menor ou igual a 5. Então vamos supor que por 24 horas eu só possa fazer 5 requisições de uma API.
[00:54 - 01:03] Isso aí é muito útil, gente. Órgãos do governo, tem alguns sistemas que não bloqueiam por hora, mas bloqueiam o limite diário e aí você tem que trabalhar com esse limite diário.
[01:03 - 01:12] Pega lá o WhatsApp, por exemplo, você colocou numa lista ali e você quer garantir que ele não vai enviar mais do que aquele limite, porque senão o sistema te penaliza.
[01:12 - 01:16] Às vezes nem é questão de cobrança, penaliza de cortar a sua conta fora, né?
[01:17 - 01:20] Então às vezes você precisa armazenar ao longo do dia uma contagem.
[01:21 - 01:25] Então ó, começou meia-noite, da meia-noite até agora eu já rodei isso aqui 50 vezes.
[01:25 - 01:28] Cheguei no meu limite, a partir de agora eu não posso rodar mais.
[01:28 - 01:37] Por mais que venha, você pode pôr num HEAD, numa fila do HEADMQ, você pode salvar no MongoDB, mas você não pode chamar mais uma API, né?
[01:38 - 01:41] Então nesse caso aqui é extremamente útil essa contagem do HEAD.
[01:41 - 01:43] A gente usa muito isso na programação.
[01:43 - 01:45] Quantas vezes você rodou aquilo ali, né?
[01:46 - 01:49] Então é legal, fica uma informação interessante aqui, né?
[01:49 - 01:51] E esse workflow é legal, deixa eu rodar pra vocês verem aqui, ó.
[01:52 - 01:59] Como eu não tenho nenhum valor nessa minha variável contador, ele vai rodar aqui, vai contar como 1 agora.
[02:00 - 02:05] Então eu vou rodar meu workflow de novo, ele vai vir aqui e vai contar como 2 agora.
[02:05 - 02:10] Porque eu tenho um comandinho no HEADS, que é o INCREMENT, é o INC, né?
[02:10 - 02:14] Esse comandinho do HEADS aqui, ó, você dá a chave, né?
[02:14 - 02:18] O contador, e você vai usar a operação INCREMENT.
[02:19 - 02:21] Ele vai salvar um valor lá, né?
[02:21 - 02:26] Ele vai, toda vez que você chamar esse INCREMENT, ele vai somar um valor de 1 nesse INCREMENT.
[02:26 - 02:29] Ele sempre vai salvar de 1 em 1, tá gente?
[02:29 - 02:35] Então aqui no meu caso, ó, eu tô rodando várias vezes o workflow, verificando se o valor é menor que 5.
[02:35 - 02:37] Então agora, ó, ele tá como 4, ó.
[02:38 - 02:41] A hora que ele chegar maior que 5, então ele vai rodar agora como 5.
[02:42 - 02:43] Certo?
[02:43 - 02:44] Olha lá, rodou como 5.
[02:44 - 02:47] Eu tô verificando aqui se ele é menor ou igual.
[02:48 - 02:49] Então ele vai rodar de novo, né?
[02:49 - 02:54] Então agora que o valor é 5, ele vai rodar de novo, vai pôr 6 no valor.
[02:54 - 02:56] Olha lá, agora o valor é 6.
[02:56 - 02:57] Agora ele não vai rodar mais.
[02:58 - 02:59] Se eu chamar aqui, ele vai cair aqui no ACABA.
[03:00 - 03:04] Porque agora o valor, né, ele não é mais menor do que 5.
[03:04 - 03:06] Então ele não, ele não continuou o meu fluxo pra cá.
[03:07 - 03:08] Ele continuou o meu fluxo pra cá, ó.
[03:09 - 03:14] Então, vamos dar um exemplo fictício que ao longo do dia eu só posso rodar 5 vezes isso daqui.
[03:14 - 03:16] Então ele vai ficar verificando isso daí.
[03:17 - 03:20] E aí eu criei aqui nesse mesmo workflow, só pra fim didático, né, ó.
[03:20 - 03:31] Eu criei aqui uma Chrome que vai, quando for meia noite, né, então eu vou rodar ali meia noite pro midnight, eu vou pegar essa variável e eu vou zerar ela.
[03:31 - 03:38] Então eu vou usar o 7 no contador e eu vou zerar essa minha variável aí que eu tô incrementando.
[03:38 - 03:47] Então, todo dia, meia noite, eu vou poder zerar ela e eu vou poder usar essa API aí, eu vou poder rodar esse workflow mais 5 vezes, por exemplo, né, ó.
[03:48 - 03:53] Então vocês vão enfrentar diversos casos de uso do NTN e é importante entender, né, ó.
[03:53 - 03:55] Você pode rodar isso aqui ao longo do dia.
[03:55 - 03:56] Onde você ia armazenar isso?
[03:56 - 04:02] Então o Heads tá ali com esse facilitador pra você poder armazenar esses valores aí.
[04:02 - 04:04] Então agora que ele zerou aqui, né, então eu vou pausar de novo ele aqui.
[04:07 - 04:10] Chegou meia noite, zerou aqui a minha contagem.
[04:10 - 04:13] Não sei, pode ser por hora também que vocês façam isso.
[04:14 - 04:16] Vocês vão adaptar ele pra sua realidade, né, ó.
[04:16 - 04:19] Então agora ele zerou, né, então agora voltou a ser 1 de novo, ó.
[04:19 - 04:22] Voltou a ser 1, vai rodar como 2, como 3.
[04:23 - 04:31] E aí você pode vir aqui, ah Luiz, eu quero criar aqui uma maneira de não rodar mais do que 10 vezes no período de 1 hora, né.
[04:31 - 04:35] Tem muitos sistemas de notificação, por exemplo, que você põe esses alertas, né.
[04:35 - 04:37] Você quer mandar alerta, não quer mandar muito, entendeu.
[04:38 - 04:39] Então você pode vir aqui e colocar.
[04:39 - 04:42] Então de hora em hora você zera o seu alerta, mas você vai contando.
[04:43 - 04:45] Enquanto não mandou mais do que 5, ele continua mandando.
[04:45 - 04:48] Chegou no 5, ele para de mandar, né.
[04:48 - 04:50] Então pessoal, o Redis, ele é muito interessante nesse sentido.
[04:50 - 04:55] Ele é um cachezinho que você vai lá armazena um pequeno fragmento de informação ali,
[04:55 - 04:58] para que você possa utilizar ele posteriormente, né.
[04:58 - 05:02] Então é uma dica pra vocês aí de avaliar também esse uso de contadores.

---

## 📄 Transcrição Integral Contínua

Uma outra utilização interessante do Redis que ele tem aqui é que você pode criar contadores. É interessante, pessoal, você notar que tem alguns sistemas, tem algumas integrações que você vai fazer que ele te dá uma cota diária, por exemplo. Então eu montei um workflow aqui que tem para seguir essa mesma linha de raciocínio. É só você baixar esse workflow e importar no seu Ntn. Então eu vou mostrar para vocês como é que funcionaria aqui essa questão do contador.
Olha só, ao longo do dia você vai receber aqui requisições de uma API e você pode utilizar aqui, eu vou verificar o valor da minha chave contador e eu vou armazenar ela aqui no contador.
Eu vou verificar se esse meu contador é menor ou igual a 5. Então vamos supor que por 24 horas eu só possa fazer 5 requisições de uma API.
Isso aí é muito útil, gente. Órgãos do governo, tem alguns sistemas que não bloqueiam por hora, mas bloqueiam o limite diário e aí você tem que trabalhar com esse limite diário.
Pega lá o WhatsApp, por exemplo, você colocou numa lista ali e você quer garantir que ele não vai enviar mais do que aquele limite, porque senão o sistema te penaliza.
Às vezes nem é questão de cobrança, penaliza de cortar a sua conta fora, né?
Então às vezes você precisa armazenar ao longo do dia uma contagem.
Então ó, começou meia-noite, da meia-noite até agora eu já rodei isso aqui 50 vezes.
Cheguei no meu limite, a partir de agora eu não posso rodar mais.
Por mais que venha, você pode pôr num HEAD, numa fila do HEADMQ, você pode salvar no MongoDB, mas você não pode chamar mais uma API, né?
Então nesse caso aqui é extremamente útil essa contagem do HEAD.
A gente usa muito isso na programação.
Quantas vezes você rodou aquilo ali, né?
Então é legal, fica uma informação interessante aqui, né?
E esse workflow é legal, deixa eu rodar pra vocês verem aqui, ó.
Como eu não tenho nenhum valor nessa minha variável contador, ele vai rodar aqui, vai contar como 1 agora.
Então eu vou rodar meu workflow de novo, ele vai vir aqui e vai contar como 2 agora.
Porque eu tenho um comandinho no HEADS, que é o INCREMENT, é o INC, né?
Esse comandinho do HEADS aqui, ó, você dá a chave, né?
O contador, e você vai usar a operação INCREMENT.
Ele vai salvar um valor lá, né?
Ele vai, toda vez que você chamar esse INCREMENT, ele vai somar um valor de 1 nesse INCREMENT.
Ele sempre vai salvar de 1 em 1, tá gente?
Então aqui no meu caso, ó, eu tô rodando várias vezes o workflow, verificando se o valor é menor que 5.
Então agora, ó, ele tá como 4, ó.
A hora que ele chegar maior que 5, então ele vai rodar agora como 5.
Certo?
Olha lá, rodou como 5.
Eu tô verificando aqui se ele é menor ou igual.
Então ele vai rodar de novo, né?
Então agora que o valor é 5, ele vai rodar de novo, vai pôr 6 no valor.
Olha lá, agora o valor é 6.
Agora ele não vai rodar mais.
Se eu chamar aqui, ele vai cair aqui no ACABA.
Porque agora o valor, né, ele não é mais menor do que 5.
Então ele não, ele não continuou o meu fluxo pra cá.
Ele continuou o meu fluxo pra cá, ó.
Então, vamos dar um exemplo fictício que ao longo do dia eu só posso rodar 5 vezes isso daqui.
Então ele vai ficar verificando isso daí.
E aí eu criei aqui nesse mesmo workflow, só pra fim didático, né, ó.
Eu criei aqui uma Chrome que vai, quando for meia noite, né, então eu vou rodar ali meia noite pro midnight, eu vou pegar essa variável e eu vou zerar ela.
Então eu vou usar o 7 no contador e eu vou zerar essa minha variável aí que eu tô incrementando.
Então, todo dia, meia noite, eu vou poder zerar ela e eu vou poder usar essa API aí, eu vou poder rodar esse workflow mais 5 vezes, por exemplo, né, ó.
Então vocês vão enfrentar diversos casos de uso do NTN e é importante entender, né, ó.
Você pode rodar isso aqui ao longo do dia.
Onde você ia armazenar isso?
Então o Heads tá ali com esse facilitador pra você poder armazenar esses valores aí.
Então agora que ele zerou aqui, né, então eu vou pausar de novo ele aqui.
Chegou meia noite, zerou aqui a minha contagem.
Não sei, pode ser por hora também que vocês façam isso.
Vocês vão adaptar ele pra sua realidade, né, ó.
Então agora ele zerou, né, então agora voltou a ser 1 de novo, ó.
Voltou a ser 1, vai rodar como 2, como 3.
E aí você pode vir aqui, ah Luiz, eu quero criar aqui uma maneira de não rodar mais do que 10 vezes no período de 1 hora, né.
Tem muitos sistemas de notificação, por exemplo, que você põe esses alertas, né.
Você quer mandar alerta, não quer mandar muito, entendeu.
Então você pode vir aqui e colocar.
Então de hora em hora você zera o seu alerta, mas você vai contando.
Enquanto não mandou mais do que 5, ele continua mandando.
Chegou no 5, ele para de mandar, né.
Então pessoal, o Redis, ele é muito interessante nesse sentido.
Ele é um cachezinho que você vai lá armazena um pequeno fragmento de informação ali,
para que você possa utilizar ele posteriormente, né.
Então é uma dica pra vocês aí de avaliar também esse uso de contadores.
