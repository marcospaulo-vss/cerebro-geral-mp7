---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F188"
message_id: 190
tamanho_mb: 55.04
atualizado: 2026-10-19
---

# #F188 48. Visão Geral da Sintaxe da Cron

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `55.04 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Pessoal, o segundo modo de vocês rodarem esse Node, então eu já mostrei para vocês aqui que vocês têm esse modo que você pode escolher na interface, mas tem esse cara aqui que é o poderosão, que é você utilizar ali a sintaxe de uma Chrome.
[00:23 - 00:41] Uma Chrome, pessoal, é o seguinte, ela consiste em 5 campos, então 1, 2, 3, 4, 5. O primeiro campo, e esses campos são separados por espaço em branco, então é uma informação, um espaço em branco é o delimitador de campos dele.
[00:41 - 01:00] O primeiro é o minuto, então quais são os minutos que eu vou querer rodar? O segundo são as horas, o terceiro são os dias do mês, então pode ver, o minuto vai de 0 às 59, a hora vai de 0 a 23, o dia do mês vai de 1 a 31, tá?
[01:00 - 01:18] O quarto item é o mês, então de 1 a 12 e o quinto item é o dia da semana, de 0 a 6, tá pessoal? 0 é domingo, 6 é sábado, tá? É um pouco diferente, né? Porque no modo normal 1 é o domingo, 7 é o sábado, mas aqui é 0 e 6, tá bom?
[01:19 - 01:25] Então com essa sintaxe aqui, pessoal, fica muito, muito, muito flexível da gente trabalhar.
[01:25 - 01:32] Aqui embaixo ainda tem aqui 4 opções, são 4 extras que vocês podem ter aqui na sintaxe do Chrome, tá?
[01:33 - 01:38] Então olha que legal, pessoal, eu vou poder pôr esse traço aqui, ó, que me informa um range.
[01:38 - 01:41] Então que nem ele colocou aqui, ó, segunda a sexta.
[01:41 - 01:54] Então ao invés de eu especificar segunda, vírgula, terça, vírgula, quarta, vírgula 5, ou então ao invés de eu colocar assim, ó, eu quero rodar no horário comercial 8,9, vírgula 10, que nem tá aqui embaixo, né, ó, separado por vírgula.
[01:54 - 02:00] Então eu quero rodar a 1, 2, 3, 4, 5, fica chato fazer, né?
[02:00 - 02:05] Você pode vir aqui pôr 1 traço 5, então ele vai rodar da 1 a 5, tá?
[02:05 - 02:12] Então esse tracinho aqui na expressão da Chrome significa um intervalo entre o primeiro número e o quarto número, rodando todos no meio, tá?
[02:13 - 02:19] Eu também vou ter aqui o asterisco, né, que informa tudo, todos, né, a gente vai ver daqui a pouco na prática.
[02:19 - 02:23] E aqui eu vou ter o que eles chamam de step values, que é você poder definir intervalos.
[02:23 - 02:27] Então esse asterisco .10 significa, por exemplo, a cada 10 minutos.
[02:27 - 02:31] Se ele estivesse aqui no minuto, seria a cada 10 minutos.
[02:31 - 02:35] Então se eu fosse asterisco 15, seria a cada 15 minutos.
[02:35 - 02:38] Asterisco barra 5, a cada 5 minutos.
[02:39 - 02:45] Então você pode criar esse step values, então a cada 5 minutos, ou você poderia, caso você tenha muito tempo disponível,
[02:46 - 02:51] vir aqui e colocar 0, 5, 10, 15, 20, 25, 35, 40, 45, 50, 45.
[02:52 - 02:55] Então assim, tem gente que tem esse tempo, pessoal, não sei vocês aí, eu não tenho não.
[02:56 - 03:00] Mas eu já venho aqui e ponho asterisco 10, asterisco 5, já sou assim, já, tá bom?
[03:01 - 03:16] Então o tracinho define o range, o asterisco barra define o intervalo de execução e você pode vir aqui especificamente rodar eles em horários, em minutos, em segundos, em dias do mês, dias da semana, muito específicos, separando por vírgula, tá bom?
[03:17 - 03:20] E aqui, pessoal, tem esse site aqui, ó, que eu também vou deixar o link dele pra vocês.
[03:21 - 03:23] Você pode vir aqui, ó, e pedir pra ele traduzir pra português.
[03:24 - 03:25] Traduzir pra português.
[03:25 - 03:27] Fica mais fácil pra vocês entenderem, hein, ó.
[03:27 - 03:33] Ele tem vários exemplos aqui, ó, de como que rodar, como que você pode configurar a Chrome, tá?
[03:33 - 03:38] Então vamos pegar aqui, ó, a cada duas horas.
[03:38 - 03:40] Eu vou clicar nesse daqui, ele vai mostrar aqui, ó, lá.
[03:41 - 03:44] Então o minuto aqui, ó, o minuto é zero.
[03:45 - 03:47] Eu posso vir aqui e colocar minuto 5, ó, lá.
[03:47 - 03:55] Então a cada duas horas, no minuto 5, todos os dias, todos os dias da semana, todos os meses, todos os dias da semana.
[03:56 - 04:01] Então, assim, então, isso aqui vai rodar de duas em duas horas, quando for minuto 5, tá?
[04:01 - 04:07] Então as duas e cinco, as quatro e cinco, as seis e cinco, as oito e cinco, as dez e cinco, e assim vai, tá bom?
[04:08 - 04:12] Também posso vir aqui, pessoal, ó, e definir um range que eu falei pra vocês, né?
[04:12 - 04:14] Então o primeiro aqui é minuto, né?
[04:14 - 04:15] Então eu quero minuto 10.
[04:16 - 04:20] Só que eu quero configurar aqui o famoso horário comercial 9 a 5.
[04:21 - 04:24] 9, traço, 17.
[04:25 - 04:25] Olha lá.
[04:26 - 04:34] Então eu quero que todo minuto 10, das 9 às 17, essa cron aqui vai rodar, o meu workflow vai rodar.
[04:34 - 04:36] Todos os dias da semana, tudo certinho.
[04:37 - 04:40] Luiz, eu queria pegar aqui, por exemplo, de segunda a sexta.
[04:40 - 04:42] Lembra que o day começa com zero?
[04:42 - 04:43] Zero é domingo?
[04:44 - 04:45] Então 1 é segunda.
[04:45 - 04:47] Então vai de 1 a 5.
[04:48 - 04:48] Olha lá.
[04:49 - 05:00] Então, essa cron aqui vai fazer o meu workflow rodar de segunda a sexta, das 9 às 5, das 9 às 17 horas.
[05:01 - 05:01] Tá?
[05:01 - 05:02] No minuto 10.
[05:02 - 05:10] Então quando for segunda-feira, 9 e 10, 10 e 10, 11 e 10, até 5 e 10.
[05:10 - 05:11] 5 e 10 ele para de rodar.
[05:12 - 05:13] Terça-feira.
[05:13 - 05:13] Como é de novo?
[05:14 - 05:16] Sábado, domingo, ele não roda.
[05:16 - 05:19] Então, pessoal, é muito poderoso essa sintaxe aqui, tá?
[05:20 - 05:25] Eu vou deixar para vocês essa imagem aqui que vai ficar bem explicativo para vocês o que vocês podem fazer aqui, tá bom?
[05:25 - 05:26] Mas assim fica muito fácil.
[05:27 - 05:29] Além do mais, pessoal, vocês poderiam vir aqui e falar assim,
[05:29 - 05:33] Luiz, isso aqui é uma fila de mensagens.
[05:33 - 05:34] Tá?
[05:34 - 05:37] Então, essa fila de mensagens, eu vou ter uma planilha aqui, eu vou ter um base row,
[05:38 - 05:45] eu vou ter um sistema onde eu vou, num intervalo aqui de tempo, buscar uma mensagem e enviar uma mensagem para o meu cliente.
[05:46 - 05:46] Tá?
[05:46 - 05:50] Então, aqui, pessoal, mas eu não queria mandar uma mensagem por hora, só no minuto 10.
[05:51 - 05:53] Eu queria bagunçar um pouquinho esse envio.
[05:54 - 06:09] Então, eu poderia vir aqui, ó, no 1, no 6, no 13, no 19, no 24, no 33, no 42, no 41, no 49.
[06:09 - 06:11] Parece que está descendo, né, pessoal?
[06:11 - 06:19] Então, ó, nesses minutos aqui, pessoal, ó, de segunda à sexta, das 9 às 17,
[06:20 - 06:28] Esses minutos aqui, ó, no 1, no 6, no 13, no 19, no 24, porque o WhatsApp tem essa questão de se dar uma embaralhadinha no tempo ali para enganar ele, né?
[06:29 - 06:30] Esse workflow vai rodar.
[06:30 - 06:33] Então, se eu copiar isso daqui, eu posso vir aqui nesse...
[06:33 - 06:38] Esse Contaburu é legal porque se ele escrever para você ali em cima, ele entendeu, tá certo.
[06:38 - 06:42] Se você vir aqui e errar, ele vai falar para você que está errado, entendeu?
[06:42 - 06:47] Então, eu errei aqui, ó, ele me informou que está errado, ó, ele não informou nada, né?
[06:47 - 06:50] Então, se ele não informar nada, ó, deu um espacinho a mais, ele falou, opa!
[06:50 - 06:55] Então, aqui ele é um validador também, ele mostra como é que você utilizou, né, ó?
[06:55 - 07:05] Então, nesse caso aqui, ó, eu vou de segunda à sexta, das 9 às 17, no minuto 1, 6, 3, 19, de 4, 30, 41, 49, 55,
[07:06 - 07:09] eu vou na minha planilha, eu vou pegar lá uma mensagem que eu tenho que mandar e vou mandar para o cliente.
[07:09 - 07:15] Então, eu sei que está o dia todo aqui rodando meu WhatsApp, cutucando o cliente, pegando o lead frio,
[07:15 - 07:20] perguntando se ele assistiu o meu último webinar, pegando aluno que faz seis meses que não acessa a plataforma e fala,
[07:20 - 07:25] Ô, José, você viu lá os novos cursos do NHN? Não sei o que eu coloquei na minha planilha.
[07:25 - 07:30] Eu sei que eu vou ter o meu dia todo de mensagens sendo enviados ali, eu vou dar uma enganadinha no WhatsApp, tá?
[07:31 - 07:34] Então, de uma maneira legal, pessoal, de vocês rodarem, né?
[07:34 - 07:43] Então, eu posso copiar isso daqui, ó, eu venho aqui no NHN e colo aqui, ó, ele vai respeitar esse meu schedule aqui, tá bom?
[07:43 - 07:49] Então, pessoal, é um negócio muito legal mesmo, eu acho que vale muito a pena vocês investirem um pouquinho do tempo de vocês
[07:49 - 07:52] e aprender a sintaxe do Chrome, tá?
[07:52 - 07:57] Porque vai resolver vários problemas com vocês, principalmente nesse sistema de agendamento aqui.
[07:57 - 08:00] Luiz, eu poderia fazer isso daqui no modo normal do NHN?
[08:00 - 08:03] Pode, mas você ia criar vários ali, né?
[08:03 - 08:05] Você ia criar vários, mas dá para fazer por lá, tá bom, pessoal?
[08:06 - 08:07] Não, não, não entendam isso.
[08:08 - 08:12] Mas eu, depois de um tempo, depois que vocês aprendem alguma coisa, ela fica mais fácil na cabeça de vocês, né?
[08:13 - 08:15] Aprender isso aqui, pessoal, eu acho que é crucial, tá?
[08:15 - 08:18] Para deixar mais flexível, principalmente quem trabalha com mensageria,
[08:18 - 08:22] quem trabalha com sistemas que ficam fazendo pulling o tempo inteiro em banco de dados,
[08:22 - 08:24] em outros sistemas, sincronizando informação.
[08:25 - 08:27] Isso daqui dá muita flexibilidade de horário, tá, gente?
[08:28 - 08:29] Um exemplo para vocês, tá?
[08:29 - 08:30] O que eu vou dizer para vocês.
[08:31 - 08:32] Aqui no meu caso, aqui, né?
[08:32 - 08:35] O meu ClickUp, eu tenho muita automação em cima dele.
[08:36 - 08:39] Então, eu vou no meu banco de dados, eu verifico algumas coisas no meu banco de dados.
[08:40 - 08:44] Se ele retornar registro para mim, eu vou criar algumas tarefinhas específicas nos meus ClickUp.
[08:45 - 08:51] Cliente que está há muito tempo sem falar, tickets que estão há mais de uma semana aberto e eu não sei se ele foi fechado ou não.
[08:52 - 08:54] Então, eu mando uma tarefa para um, mando uma tarefa para outro.
[08:54 - 08:57] Eu estou sempre roteando tarefas aqui, tá?
[08:57 - 09:00] E eu uso muito isso daqui para poder criar essas rotinas, né?
[09:00 - 09:05] Então, algumas coisas eu verifico nas terças, outras coisas eu verifico na quarta, outras eu verifico na quinta,
[09:05 - 09:07] outras eu verifico na sexta.
[09:07 - 09:09] Tem coisa que eu rodo no domingo.
[09:09 - 09:12] Geralmente, pessoal, o que eu rodo no domingo é o que vale para a minha semana inteira.
[09:13 - 09:16] Então, minhas rotinas de domingo, assim, eu não faço nada.
[09:16 - 09:17] É o NHN que faz para mim, né?
[09:17 - 09:19] Eu configurei aqui, ele trabalha sozinho.
[09:19 - 09:21] E eu estou em outro lugar com a família aqui.
[09:22 - 09:25] Mas eu sei que domingo é o dia que vai preencher a minha semana do ClickUp.
[09:26 - 09:30] Então, no domingo vai falar, ó, segunda-feira tem que fazer isso, terça tem que fazer isso, quarto tem que fazer isso.
[09:31 - 09:34] Então, é legal, pessoal, porque vocês, através desses pooling aqui,
[09:34 - 09:37] vocês conseguem incrementar o workflow de vocês,
[09:37 - 09:41] incrementar a produtividade de vocês, resolver bastante problema aí dos clientes.
[09:41 - 09:46] E nesse modo Chrome aqui eu tenho certeza que vocês vão ter muito, muito mais flexibilidade.
[09:47 - 09:47] Tem dúvida?
[09:48 - 09:50] Só perguntar lá no nosso Discord.

---

## 📄 Transcrição Integral Contínua

Pessoal, o segundo modo de vocês rodarem esse Node, então eu já mostrei para vocês aqui que vocês têm esse modo que você pode escolher na interface, mas tem esse cara aqui que é o poderosão, que é você utilizar ali a sintaxe de uma Chrome.
Uma Chrome, pessoal, é o seguinte, ela consiste em 5 campos, então 1, 2, 3, 4, 5. O primeiro campo, e esses campos são separados por espaço em branco, então é uma informação, um espaço em branco é o delimitador de campos dele.
O primeiro é o minuto, então quais são os minutos que eu vou querer rodar? O segundo são as horas, o terceiro são os dias do mês, então pode ver, o minuto vai de 0 às 59, a hora vai de 0 a 23, o dia do mês vai de 1 a 31, tá?
O quarto item é o mês, então de 1 a 12 e o quinto item é o dia da semana, de 0 a 6, tá pessoal? 0 é domingo, 6 é sábado, tá? É um pouco diferente, né? Porque no modo normal 1 é o domingo, 7 é o sábado, mas aqui é 0 e 6, tá bom?
Então com essa sintaxe aqui, pessoal, fica muito, muito, muito flexível da gente trabalhar.
Aqui embaixo ainda tem aqui 4 opções, são 4 extras que vocês podem ter aqui na sintaxe do Chrome, tá?
Então olha que legal, pessoal, eu vou poder pôr esse traço aqui, ó, que me informa um range.
Então que nem ele colocou aqui, ó, segunda a sexta.
Então ao invés de eu especificar segunda, vírgula, terça, vírgula, quarta, vírgula 5, ou então ao invés de eu colocar assim, ó, eu quero rodar no horário comercial 8,9, vírgula 10, que nem tá aqui embaixo, né, ó, separado por vírgula.
Então eu quero rodar a 1, 2, 3, 4, 5, fica chato fazer, né?
Você pode vir aqui pôr 1 traço 5, então ele vai rodar da 1 a 5, tá?
Então esse tracinho aqui na expressão da Chrome significa um intervalo entre o primeiro número e o quarto número, rodando todos no meio, tá?
Eu também vou ter aqui o asterisco, né, que informa tudo, todos, né, a gente vai ver daqui a pouco na prática.
E aqui eu vou ter o que eles chamam de step values, que é você poder definir intervalos.
Então esse asterisco .10 significa, por exemplo, a cada 10 minutos.
Se ele estivesse aqui no minuto, seria a cada 10 minutos.
Então se eu fosse asterisco 15, seria a cada 15 minutos.
Asterisco barra 5, a cada 5 minutos.
Então você pode criar esse step values, então a cada 5 minutos, ou você poderia, caso você tenha muito tempo disponível,
vir aqui e colocar 0, 5, 10, 15, 20, 25, 35, 40, 45, 50, 45.
Então assim, tem gente que tem esse tempo, pessoal, não sei vocês aí, eu não tenho não.
Mas eu já venho aqui e ponho asterisco 10, asterisco 5, já sou assim, já, tá bom?
Então o tracinho define o range, o asterisco barra define o intervalo de execução e você pode vir aqui especificamente rodar eles em horários, em minutos, em segundos, em dias do mês, dias da semana, muito específicos, separando por vírgula, tá bom?
E aqui, pessoal, tem esse site aqui, ó, que eu também vou deixar o link dele pra vocês.
Você pode vir aqui, ó, e pedir pra ele traduzir pra português.
Traduzir pra português.
Fica mais fácil pra vocês entenderem, hein, ó.
Ele tem vários exemplos aqui, ó, de como que rodar, como que você pode configurar a Chrome, tá?
Então vamos pegar aqui, ó, a cada duas horas.
Eu vou clicar nesse daqui, ele vai mostrar aqui, ó, lá.
Então o minuto aqui, ó, o minuto é zero.
Eu posso vir aqui e colocar minuto 5, ó, lá.
Então a cada duas horas, no minuto 5, todos os dias, todos os dias da semana, todos os meses, todos os dias da semana.
Então, assim, então, isso aqui vai rodar de duas em duas horas, quando for minuto 5, tá?
Então as duas e cinco, as quatro e cinco, as seis e cinco, as oito e cinco, as dez e cinco, e assim vai, tá bom?
Também posso vir aqui, pessoal, ó, e definir um range que eu falei pra vocês, né?
Então o primeiro aqui é minuto, né?
Então eu quero minuto 10.
Só que eu quero configurar aqui o famoso horário comercial 9 a 5.
9, traço, 17.
Olha lá.
Então eu quero que todo minuto 10, das 9 às 17, essa cron aqui vai rodar, o meu workflow vai rodar.
Todos os dias da semana, tudo certinho.
Luiz, eu queria pegar aqui, por exemplo, de segunda a sexta.
Lembra que o day começa com zero?
Zero é domingo?
Então 1 é segunda.
Então vai de 1 a 5.
Olha lá.
Então, essa cron aqui vai fazer o meu workflow rodar de segunda a sexta, das 9 às 5, das 9 às 17 horas.
Tá?
No minuto 10.
Então quando for segunda-feira, 9 e 10, 10 e 10, 11 e 10, até 5 e 10.
5 e 10 ele para de rodar.
Terça-feira.
Como é de novo?
Sábado, domingo, ele não roda.
Então, pessoal, é muito poderoso essa sintaxe aqui, tá?
Eu vou deixar para vocês essa imagem aqui que vai ficar bem explicativo para vocês o que vocês podem fazer aqui, tá bom?
Mas assim fica muito fácil.
Além do mais, pessoal, vocês poderiam vir aqui e falar assim,
Luiz, isso aqui é uma fila de mensagens.
Tá?
Então, essa fila de mensagens, eu vou ter uma planilha aqui, eu vou ter um base row,
eu vou ter um sistema onde eu vou, num intervalo aqui de tempo, buscar uma mensagem e enviar uma mensagem para o meu cliente.
Tá?
Então, aqui, pessoal, mas eu não queria mandar uma mensagem por hora, só no minuto 10.
Eu queria bagunçar um pouquinho esse envio.
Então, eu poderia vir aqui, ó, no 1, no 6, no 13, no 19, no 24, no 33, no 42, no 41, no 49.
Parece que está descendo, né, pessoal?
Então, ó, nesses minutos aqui, pessoal, ó, de segunda à sexta, das 9 às 17,
Esses minutos aqui, ó, no 1, no 6, no 13, no 19, no 24, porque o WhatsApp tem essa questão de se dar uma embaralhadinha no tempo ali para enganar ele, né?
Esse workflow vai rodar.
Então, se eu copiar isso daqui, eu posso vir aqui nesse...
Esse Contaburu é legal porque se ele escrever para você ali em cima, ele entendeu, tá certo.
Se você vir aqui e errar, ele vai falar para você que está errado, entendeu?
Então, eu errei aqui, ó, ele me informou que está errado, ó, ele não informou nada, né?
Então, se ele não informar nada, ó, deu um espacinho a mais, ele falou, opa!
Então, aqui ele é um validador também, ele mostra como é que você utilizou, né, ó?
Então, nesse caso aqui, ó, eu vou de segunda à sexta, das 9 às 17, no minuto 1, 6, 3, 19, de 4, 30, 41, 49, 55,
eu vou na minha planilha, eu vou pegar lá uma mensagem que eu tenho que mandar e vou mandar para o cliente.
Então, eu sei que está o dia todo aqui rodando meu WhatsApp, cutucando o cliente, pegando o lead frio,
perguntando se ele assistiu o meu último webinar, pegando aluno que faz seis meses que não acessa a plataforma e fala,
Ô, José, você viu lá os novos cursos do NHN? Não sei o que eu coloquei na minha planilha.
Eu sei que eu vou ter o meu dia todo de mensagens sendo enviados ali, eu vou dar uma enganadinha no WhatsApp, tá?
Então, de uma maneira legal, pessoal, de vocês rodarem, né?
Então, eu posso copiar isso daqui, ó, eu venho aqui no NHN e colo aqui, ó, ele vai respeitar esse meu schedule aqui, tá bom?
Então, pessoal, é um negócio muito legal mesmo, eu acho que vale muito a pena vocês investirem um pouquinho do tempo de vocês
e aprender a sintaxe do Chrome, tá?
Porque vai resolver vários problemas com vocês, principalmente nesse sistema de agendamento aqui.
Luiz, eu poderia fazer isso daqui no modo normal do NHN?
Pode, mas você ia criar vários ali, né?
Você ia criar vários, mas dá para fazer por lá, tá bom, pessoal?
Não, não, não entendam isso.
Mas eu, depois de um tempo, depois que vocês aprendem alguma coisa, ela fica mais fácil na cabeça de vocês, né?
Aprender isso aqui, pessoal, eu acho que é crucial, tá?
Para deixar mais flexível, principalmente quem trabalha com mensageria,
quem trabalha com sistemas que ficam fazendo pulling o tempo inteiro em banco de dados,
em outros sistemas, sincronizando informação.
Isso daqui dá muita flexibilidade de horário, tá, gente?
Um exemplo para vocês, tá?
O que eu vou dizer para vocês.
Aqui no meu caso, aqui, né?
O meu ClickUp, eu tenho muita automação em cima dele.
Então, eu vou no meu banco de dados, eu verifico algumas coisas no meu banco de dados.
Se ele retornar registro para mim, eu vou criar algumas tarefinhas específicas nos meus ClickUp.
Cliente que está há muito tempo sem falar, tickets que estão há mais de uma semana aberto e eu não sei se ele foi fechado ou não.
Então, eu mando uma tarefa para um, mando uma tarefa para outro.
Eu estou sempre roteando tarefas aqui, tá?
E eu uso muito isso daqui para poder criar essas rotinas, né?
Então, algumas coisas eu verifico nas terças, outras coisas eu verifico na quarta, outras eu verifico na quinta,
outras eu verifico na sexta.
Tem coisa que eu rodo no domingo.
Geralmente, pessoal, o que eu rodo no domingo é o que vale para a minha semana inteira.
Então, minhas rotinas de domingo, assim, eu não faço nada.
É o NHN que faz para mim, né?
Eu configurei aqui, ele trabalha sozinho.
E eu estou em outro lugar com a família aqui.
Mas eu sei que domingo é o dia que vai preencher a minha semana do ClickUp.
Então, no domingo vai falar, ó, segunda-feira tem que fazer isso, terça tem que fazer isso, quarto tem que fazer isso.
Então, é legal, pessoal, porque vocês, através desses pooling aqui,
vocês conseguem incrementar o workflow de vocês,
incrementar a produtividade de vocês, resolver bastante problema aí dos clientes.
E nesse modo Chrome aqui eu tenho certeza que vocês vão ter muito, muito mais flexibilidade.
Tem dúvida?
Só perguntar lá no nosso Discord.
