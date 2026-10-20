---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F259"
message_id: 261
tamanho_mb: 44.77
atualizado: 2026-10-19
---

# #F259 127. Integração das Filas do RabbitMQ com N8N (Módulo Intermediário) - Introdução ao RabbitMQ

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `44.77 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] E aí pessoal, tudo joia? Aqui é o Luiz. Nesse vídeo eu vou fazer aqui uma introdução ao RabbitMQ. O RabbitMQ que é um sistema de gerenciamento de fila. Então o Rabbit é um servidor open search, ele é de código aberto, que ele implementa um protocolo chamado AMQP.
[00:27 - 00:45] Esse aí é o protocolo mais popular de gerenciamento de filas, de troca de mensagem, de mensageria. E o Rabbit possibilita que você lide com um tráfego de mensagens grande, de forma rápida e confiável.
[00:45 - 00:56] Aqui já começa o nosso primeiro ponto. Além de ser compatível com diversas linguagens de programação e também ter uma interface de admin pela web.
[00:57 - 01:07] Quem já programou em Laravel, em Rails, em Node, já se deparou com o Rabbit. Ele é muito popular, muito popular mesmo nesse meio da programação.
[01:08 - 01:14] E esses sistemas integradores, eles também acabam fazendo uso extensivo do Rabbit.
[01:15 - 01:25] As aplicações que você pode ter com o Rabbit, você consegue ter, trabalhar com diversas aplicações de modo assíncrono.
[01:25 - 01:31] Então eu não preciso enviar uma mensagem e esperar o outro responder. Eu envio, ele recebe e ele processa assim que der.
[01:32 - 01:44] Você diminui o acoplamento entre aplicações. Então eu não preciso mais ficar lidando com diversas bibliotecas, pensando, nossa, como é que eu vou integrar um sistema feito em Rails com um sistema feito em Laravel, por exemplo.
[01:45 - 01:57] Você consegue distribuir as mensagens no sentido de você conseguir fazer uma mensagem em diversas filas diferentes e trabalhar esses jobs em background.
[01:58 - 02:03] Você vai processar toda essa informação em segundo plano. Você desafoga o seu sistema.
[02:05 - 02:14] E aqui é interessante, eu marquei aqui, onde usar o RabbitMQ, você pode utilizar ele sempre que você precisar fazer a comunicação entre duas aplicações.
[02:14 - 02:16] E aí entra o nosso amigo, o NTN.
[02:16 - 02:23] Então, para quem usa o NTN, é fantástico, cai como uma luva. Parece que um foi feito para o outro.
[02:23 - 02:27] E o RabbitMQ, ele é extremamente rápido, olha só.
[02:28 - 02:29] Ele é rápido e seguro.
[02:30 - 02:32] A gente vai falar sobre isso mais para frente, sobre segurança.
[02:33 - 02:44] E eu vou citar para vocês aqui dois casos que eu considero que é onde o sistema de fila, e mais especificamente o RabbitMQ, ele brilha.
[02:45 - 02:48] É quando você não precisa de uma resposta imediata.
[02:49 - 02:53] Então eu gerei um pedido em uma loja e eu tenho que cadastrar esse cara no meu sistema.
[02:53 - 02:55] Não precisa ter em tempo real.
[02:55 - 02:58] Se demorar um segundo, dois segundos, três segundos, beleza.
[02:59 - 03:09] Então, no caso de requisições assíncronas, essas operações como enviar um e-mail, enviar um SMS, cadastrar a pessoa em uma plataforma, enviar uma confirmação para ela.
[03:10 - 03:16] E você precisa saber que aquele trabalho tem que ser feito, independente de quando ele aconteceu.
[03:16 - 03:20] Se demorou um minuto, demorou dez minutos, a pessoa tem que receber a mensagem.
[03:20 - 03:22] Ali se encaixa perfeitamente o Rabbit.
[03:23 - 03:29] E quando você precisa processar, o que você quer processar vai demorar muito.
[03:30 - 03:32] Ou, né, você entende que tem que ter um delay.
[03:33 - 03:41] Então eu vou pegar uma fila, vou processar uma fila de contatos, e eu não quero sobrecarregar uma áudica, eu não quero sobrecarregar a API do HubSpot.
[03:42 - 03:43] Eu tenho ali um rate limit.
[03:44 - 03:52] Então eu vou ter que colocar um controlador ali, um wait, para ficar esperando alguns segundos, para que a fila possa andar em passos um pouco mais lento, né.
[03:52 - 04:00] Então não só demorar de tempo de trabalho, mas quando você, de propósito, mesmo coloca um wait ali, para poder fazer a fila andar aos poucos.
[04:01 - 04:03] A gente vai ver tudo isso daqui, nesse curso, tá.
[04:04 - 04:09] E tudo que você puder deixar esperando, você pode utilizar com o Rabbit, né.
[04:09 - 04:12] Então, dá para esperar jogar o contato numa áudica? Dá.
[04:12 - 04:14] Dá para esperar mandar o SMS? Dá.
[04:14 - 04:18] E aqui eu estou falando de esperar segundos, no máximo minutos, né.
[04:19 - 04:21] Mas não precisa processar na hora.
[04:21 - 04:26] O problema dos sistemas hoje, o problema da carga em sistemas hoje, é o processamento em tempo real.
[04:27 - 04:30] Quando você cai ali para um processamento em fila, é outro mundo, né.
[04:31 - 04:37] E aqui eu dou um porquê, né, que você vai utilizar o Rabbit, né, nesse sentido, né.
[04:37 - 04:40] O porquê que você usaria o Rabbit.
[04:41 - 04:46] Eu tenho aqui uma, um exemplo bem simples mesmo, de como que você pode utilizar.
[04:46 - 04:50] E eu dou aqui o meu próprio exemplo da Promove Web para vocês, né.
[04:51 - 04:58] Assim que gera um pedido na Promove Web, né, assim que o Hotmart gera um pedido, eu recebo o webhook dele, né.
[04:58 - 05:00] O webhook de pedido aprovado.
[05:00 - 05:07] E aí, esse payload, né, essas informações do webhook, elas caem em diversas filas que eu tenho aqui.
[05:07 - 05:11] E eu tenho diversos workflows que executam tarefas diferentes.
[05:11 - 05:15] Mas eu tenho que ter certeza absoluta que ele executou aquela tarefa, né.
[05:15 - 05:20] Então, por exemplo, assim que a pessoa compra, né, eu libero o acesso para ela no sistema.
[05:20 - 05:22] É a primeira coisa que eu faço, né.
[05:23 - 05:27] Se não liberar o acesso para ela no sistema, não tem como ele continuar para os próximos passos.
[05:28 - 05:32] Então, eu coloco numa fila de novos alunos.
[05:32 - 05:40] Se, se processou corretamente, né, o meu workflow, eu coloco numa outra fila para enviar a senha.
[05:40 - 05:44] Depois, eu coloco numa outra fila que vai cadastrar a pessoa no Maltic.
[05:44 - 05:46] Depois, uma outra fila no HubSpot.
[05:46 - 05:49] Uma outra fila que coloco na minha planilha do financeiro.
[05:49 - 05:52] Depois, uma outra fila que salvo no meu MongoDB.
[05:52 - 05:57] E assim, eu tenho uma série de operações que, se uma falhar, eu não posso executar a outra.
[05:58 - 06:01] Se falhou a primeira, não tem como continuar as próximas.
[06:02 - 06:05] E o mais importante, se falhar em alguma etapa, eu não perco informação.
[06:06 - 06:08] O item continua naquela fila, né.
[06:08 - 06:13] Só vai receber aqui um alerta de notificação que travou o meu workflow e segue o jogo, né.
[06:13 - 06:14] Olha que legal, né.
[06:14 - 06:18] Então, isso aqui me dá confiança, me dá segurança de que eu não vou perder a informação.
[06:19 - 06:21] É um processo longo, né.
[06:21 - 06:26] Envolve aí, pelo menos, acho que uns 10 workflows diferentes, executando tarefas diferentes, né.
[06:26 - 06:28] Mas eu tenho um controle total sobre eles.
[06:29 - 06:31] E se um falhar, eu tenho certeza que o próximo não continuou.
[06:32 - 06:34] A hora que eu arrumar aquele workflow, a hora que eu resolver aquele problema,
[06:35 - 06:41] Esse cara aqui, ele vai continuar a jornadinha dele, de jogar no sistema, jogar na planilha, jogar no Maltic.
[06:41 - 06:47] Então, eu consigo ter um controle de como que a informação trafega, do que está sendo processado,
[06:47 - 06:52] o que não foi processado, o que gerou um erro, o que pode ser que gerou aquele erro.
[06:52 - 06:57] Até mesmo que eu possa tratar isso aí no workflow, gerar ali um node code, ou fazer um if,
[06:58 - 07:00] para que aquele problema não aconteça de novo, né.
[07:01 - 07:07] Então, interessante essa abordagem do Habit, de permitir que você trabalhe com informação em etapas, né.
[07:08 - 07:09] Isso que a gente chama de fila, né.
[07:09 - 07:13] E cada item acima é adicionado em uma fila separada, né.
[07:14 - 07:17] E processado aí em workflows separados do N2N, né.
[07:17 - 07:19] Então, eu não tenho um workflow que roda tudo.
[07:20 - 07:24] Eu tenho um workflow que roda uma coisa, põe numa fila, outro workflow pega daquela fila, processa,
[07:24 - 07:27] joga numa outra fila, e por aí vai, né.
[07:27 - 07:30] Eu crio essa minha, esse meu passo a passo aí.
[07:31 - 07:36] E se o workflow travar por algum motivo, os outros vão seguir o rumo sem maiores problemas, né.
[07:37 - 07:40] Nesse esquema, a gente chama de esquema horizontal, né.
[07:41 - 07:45] Eu consigo ter um trabalho assíncrono, ou síncrono, no meu caso, ele é síncrono.
[07:45 - 07:50] Eu preciso que um execute, para que o próximo continue, mas poderia ser assíncrono, né.
[07:51 - 07:54] Então, eu poderia rodar tudo, independente do que aconteceu na etapa anterior.
[07:54 - 07:56] E aí você consegue ter controle.
[07:56 - 07:59] Hoje, sem o Habit, você não tem controle com o N2N.
[08:00 - 08:05] Muita gente usa, o Habit, usa o N2N, sem um sistema de controle de fila,
[08:05 - 08:06] e está ali processando o seu workflow.
[08:06 - 08:09] Se um Node travar, você perdeu, né.
[08:09 - 08:11] Você não sabe se travou ou não.
[08:11 - 08:14] Não tem como restartar isso daí, de uma maneira automatizada.
[08:15 - 08:17] E aí a informação fica para trás.
[08:17 - 08:19] Com o Habit não, você tem controle sobre isso.
[08:20 - 08:23] E o objetivo desse curso é mostrar tudo isso para vocês, tá bom.
[08:24 - 08:25] Obrigado, pessoal. Até a próxima aula.

---

## 📄 Transcrição Integral Contínua

E aí pessoal, tudo joia? Aqui é o Luiz. Nesse vídeo eu vou fazer aqui uma introdução ao RabbitMQ. O RabbitMQ que é um sistema de gerenciamento de fila. Então o Rabbit é um servidor open search, ele é de código aberto, que ele implementa um protocolo chamado AMQP.
Esse aí é o protocolo mais popular de gerenciamento de filas, de troca de mensagem, de mensageria. E o Rabbit possibilita que você lide com um tráfego de mensagens grande, de forma rápida e confiável.
Aqui já começa o nosso primeiro ponto. Além de ser compatível com diversas linguagens de programação e também ter uma interface de admin pela web.
Quem já programou em Laravel, em Rails, em Node, já se deparou com o Rabbit. Ele é muito popular, muito popular mesmo nesse meio da programação.
E esses sistemas integradores, eles também acabam fazendo uso extensivo do Rabbit.
As aplicações que você pode ter com o Rabbit, você consegue ter, trabalhar com diversas aplicações de modo assíncrono.
Então eu não preciso enviar uma mensagem e esperar o outro responder. Eu envio, ele recebe e ele processa assim que der.
Você diminui o acoplamento entre aplicações. Então eu não preciso mais ficar lidando com diversas bibliotecas, pensando, nossa, como é que eu vou integrar um sistema feito em Rails com um sistema feito em Laravel, por exemplo.
Você consegue distribuir as mensagens no sentido de você conseguir fazer uma mensagem em diversas filas diferentes e trabalhar esses jobs em background.
Você vai processar toda essa informação em segundo plano. Você desafoga o seu sistema.
E aqui é interessante, eu marquei aqui, onde usar o RabbitMQ, você pode utilizar ele sempre que você precisar fazer a comunicação entre duas aplicações.
E aí entra o nosso amigo, o NTN.
Então, para quem usa o NTN, é fantástico, cai como uma luva. Parece que um foi feito para o outro.
E o RabbitMQ, ele é extremamente rápido, olha só.
Ele é rápido e seguro.
A gente vai falar sobre isso mais para frente, sobre segurança.
E eu vou citar para vocês aqui dois casos que eu considero que é onde o sistema de fila, e mais especificamente o RabbitMQ, ele brilha.
É quando você não precisa de uma resposta imediata.
Então eu gerei um pedido em uma loja e eu tenho que cadastrar esse cara no meu sistema.
Não precisa ter em tempo real.
Se demorar um segundo, dois segundos, três segundos, beleza.
Então, no caso de requisições assíncronas, essas operações como enviar um e-mail, enviar um SMS, cadastrar a pessoa em uma plataforma, enviar uma confirmação para ela.
E você precisa saber que aquele trabalho tem que ser feito, independente de quando ele aconteceu.
Se demorou um minuto, demorou dez minutos, a pessoa tem que receber a mensagem.
Ali se encaixa perfeitamente o Rabbit.
E quando você precisa processar, o que você quer processar vai demorar muito.
Ou, né, você entende que tem que ter um delay.
Então eu vou pegar uma fila, vou processar uma fila de contatos, e eu não quero sobrecarregar uma áudica, eu não quero sobrecarregar a API do HubSpot.
Eu tenho ali um rate limit.
Então eu vou ter que colocar um controlador ali, um wait, para ficar esperando alguns segundos, para que a fila possa andar em passos um pouco mais lento, né.
Então não só demorar de tempo de trabalho, mas quando você, de propósito, mesmo coloca um wait ali, para poder fazer a fila andar aos poucos.
A gente vai ver tudo isso daqui, nesse curso, tá.
E tudo que você puder deixar esperando, você pode utilizar com o Rabbit, né.
Então, dá para esperar jogar o contato numa áudica? Dá.
Dá para esperar mandar o SMS? Dá.
E aqui eu estou falando de esperar segundos, no máximo minutos, né.
Mas não precisa processar na hora.
O problema dos sistemas hoje, o problema da carga em sistemas hoje, é o processamento em tempo real.
Quando você cai ali para um processamento em fila, é outro mundo, né.
E aqui eu dou um porquê, né, que você vai utilizar o Rabbit, né, nesse sentido, né.
O porquê que você usaria o Rabbit.
Eu tenho aqui uma, um exemplo bem simples mesmo, de como que você pode utilizar.
E eu dou aqui o meu próprio exemplo da Promove Web para vocês, né.
Assim que gera um pedido na Promove Web, né, assim que o Hotmart gera um pedido, eu recebo o webhook dele, né.
O webhook de pedido aprovado.
E aí, esse payload, né, essas informações do webhook, elas caem em diversas filas que eu tenho aqui.
E eu tenho diversos workflows que executam tarefas diferentes.
Mas eu tenho que ter certeza absoluta que ele executou aquela tarefa, né.
Então, por exemplo, assim que a pessoa compra, né, eu libero o acesso para ela no sistema.
É a primeira coisa que eu faço, né.
Se não liberar o acesso para ela no sistema, não tem como ele continuar para os próximos passos.
Então, eu coloco numa fila de novos alunos.
Se, se processou corretamente, né, o meu workflow, eu coloco numa outra fila para enviar a senha.
Depois, eu coloco numa outra fila que vai cadastrar a pessoa no Maltic.
Depois, uma outra fila no HubSpot.
Uma outra fila que coloco na minha planilha do financeiro.
Depois, uma outra fila que salvo no meu MongoDB.
E assim, eu tenho uma série de operações que, se uma falhar, eu não posso executar a outra.
Se falhou a primeira, não tem como continuar as próximas.
E o mais importante, se falhar em alguma etapa, eu não perco informação.
O item continua naquela fila, né.
Só vai receber aqui um alerta de notificação que travou o meu workflow e segue o jogo, né.
Olha que legal, né.
Então, isso aqui me dá confiança, me dá segurança de que eu não vou perder a informação.
É um processo longo, né.
Envolve aí, pelo menos, acho que uns 10 workflows diferentes, executando tarefas diferentes, né.
Mas eu tenho um controle total sobre eles.
E se um falhar, eu tenho certeza que o próximo não continuou.
A hora que eu arrumar aquele workflow, a hora que eu resolver aquele problema,
Esse cara aqui, ele vai continuar a jornadinha dele, de jogar no sistema, jogar na planilha, jogar no Maltic.
Então, eu consigo ter um controle de como que a informação trafega, do que está sendo processado,
o que não foi processado, o que gerou um erro, o que pode ser que gerou aquele erro.
Até mesmo que eu possa tratar isso aí no workflow, gerar ali um node code, ou fazer um if,
para que aquele problema não aconteça de novo, né.
Então, interessante essa abordagem do Habit, de permitir que você trabalhe com informação em etapas, né.
Isso que a gente chama de fila, né.
E cada item acima é adicionado em uma fila separada, né.
E processado aí em workflows separados do N2N, né.
Então, eu não tenho um workflow que roda tudo.
Eu tenho um workflow que roda uma coisa, põe numa fila, outro workflow pega daquela fila, processa,
joga numa outra fila, e por aí vai, né.
Eu crio essa minha, esse meu passo a passo aí.
E se o workflow travar por algum motivo, os outros vão seguir o rumo sem maiores problemas, né.
Nesse esquema, a gente chama de esquema horizontal, né.
Eu consigo ter um trabalho assíncrono, ou síncrono, no meu caso, ele é síncrono.
Eu preciso que um execute, para que o próximo continue, mas poderia ser assíncrono, né.
Então, eu poderia rodar tudo, independente do que aconteceu na etapa anterior.
E aí você consegue ter controle.
Hoje, sem o Habit, você não tem controle com o N2N.
Muita gente usa, o Habit, usa o N2N, sem um sistema de controle de fila,
e está ali processando o seu workflow.
Se um Node travar, você perdeu, né.
Você não sabe se travou ou não.
Não tem como restartar isso daí, de uma maneira automatizada.
E aí a informação fica para trás.
Com o Habit não, você tem controle sobre isso.
E o objetivo desse curso é mostrar tudo isso para vocês, tá bom.
Obrigado, pessoal. Até a próxima aula.
